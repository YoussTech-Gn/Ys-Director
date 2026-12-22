#!/usr/bin/env python3
"""Check a production contract and the files it names. Exit 0 pass, 1 fail, 2 unverified."""

import argparse
import csv
import json
import math
import re
import sys
from collections import Counter
from decimal import Decimal, InvalidOperation
from fractions import Fraction
from pathlib import Path, PurePosixPath, PureWindowsPath

from qc_media import validate_profile


SCHEMA_PATH = Path(__file__).resolve().parents[1] / "assets" / "production-contract.schema.json"
ANNOTATIONS = {"$schema", "title"}
KEYWORDS = ANNOTATIONS | {
    "type", "const", "enum", "pattern", "minLength", "minimum", "exclusiveMinimum",
    "required", "properties", "additionalProperties", "items", "minItems",
}
TYPES = {
    "object": lambda value: isinstance(value, dict),
    "array": lambda value: isinstance(value, list),
    "string": lambda value: isinstance(value, str),
    "number": lambda value: type(value) in (int, float) and math.isfinite(value),
}
VALUES = {
    "verdict": {"rejected", "usable", "selected", "waived"},
    "failure_class": {"integrity", "adherence", "logic", "cinema"},
    "root_cause": {"asset", "prompt", "previs", "continuity", "model"},
    "spatial_control": {"none", "contact_frame", "map", "previs"},
    "status": {"quoted", "reserved", "submitted", "completed", "failed", "unknown"},
}
# Scripts written without spaces between words, where a whitespace count means nothing.
UNSPACED = re.compile("[\u0e00-\u0eff\u1000-\u109f\u1780-\u17ff\u3040-\u30ff\u3400-\u9fff\uf900-\ufaff]")


class SchemaError(ValueError):
    """The schema itself uses something this validator does not support."""


def check_schema(schema, where="schema"):
    """Reject unsupported keywords anywhere, including branches the contract never reaches."""
    if not isinstance(schema, dict):
        raise SchemaError(f"{where} must be an object")
    unknown = set(schema) - KEYWORDS
    if unknown:
        raise SchemaError(f"{where} uses unsupported keywords: " + ", ".join(sorted(unknown)))
    if "type" in schema and (not isinstance(schema["type"], str) or schema["type"] not in TYPES):
        raise SchemaError(f"{where} uses unsupported type: {schema['type']!r}")
    for name, child in schema.get("properties", {}).items():
        check_schema(child, f"{where}.properties.{name}")
    if "items" in schema:
        check_schema(schema["items"], f"{where}.items")
    if not isinstance(schema.get("additionalProperties", True), bool):
        check_schema(schema["additionalProperties"], f"{where}.additionalProperties")


def same(left, right):
    return left == right and isinstance(left, bool) == isinstance(right, bool)


def schema_errors(value, schema, where="contract"):
    """Return the violations of `value`. Call check_schema on the schema first."""
    if "type" in schema and not TYPES[schema["type"]](value):
        return [f"{where} must be of type {schema['type']}"]
    errors = []
    if "const" in schema and not same(value, schema["const"]):
        errors.append(f"{where} must be {schema['const']!r}")
    if "enum" in schema and not any(same(value, option) for option in schema["enum"]):
        errors.append(f"{where} must be one of: " + ", ".join(map(str, schema["enum"])))
    if isinstance(value, str):
        # In JSON Schema `$` is the end of the text. In Python it also allows a final newline.
        pattern = re.sub(r"(?<!\\)\$$", r"\\Z", schema.get("pattern", ""))
        if not re.search(pattern, value):
            errors.append(f"{where} does not match {schema['pattern']}")
        if len(value) < schema.get("minLength", 0):
            errors.append(f"{where} is too short")
    if TYPES["number"](value):
        if "minimum" in schema and value < schema["minimum"]:
            errors.append(f"{where} must be at least {schema['minimum']}")
        if "exclusiveMinimum" in schema and value <= schema["exclusiveMinimum"]:
            errors.append(f"{where} must be greater than {schema['exclusiveMinimum']}")
    if isinstance(value, dict):
        properties = schema.get("properties", {})
        extra = schema.get("additionalProperties", True)
        errors += [f"{where} is missing {name}" for name in schema.get("required", []) if name not in value]
        for name, item in value.items():
            if name in properties:
                errors += schema_errors(item, properties[name], f"{where}.{name}")
            elif extra is False:
                errors.append(f"{where} has an unknown field: {name}")
            elif isinstance(extra, dict):
                errors += schema_errors(item, extra, f"{where}.{name}")
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            errors.append(f"{where} needs at least {schema['minItems']} item(s)")
        if "items" in schema:
            for index, item in enumerate(value):
                errors += schema_errors(item, schema["items"], f"{where}[{index}]")
    return errors


def load_json(path):
    def reject(name):
        raise ValueError(f"{name} is not valid JSON")

    return json.loads(path.read_text(encoding="utf-8-sig"), parse_constant=reject)


def split_ids(text):
    return [part.strip() for part in text.split(";") if part.strip()]


def plain_number(value):
    return int(value) if value == value.to_integral_value() else float(value)


class Audit:
    def __init__(self, root, contract, release):
        self.root, self.contract, self.release = root, contract, release
        self.fps = Fraction(contract["fps"])
        self.checks = []

    def note(self, status, check, where, reason):
        self.checks.append({"check": check, "where": where, "status": status, "reason": reason})

    def resolve(self, name, where, folder_ok=False):
        if PurePosixPath(name).is_absolute() or PureWindowsPath(name).is_absolute():
            self.note("FAIL", "file", where, f"Path must be relative to the contract: {name}")
            return None
        path = self.root / name
        if path.is_file() or (folder_ok and path.is_dir()):
            return path
        self.note("FAIL", "file", where, f"Missing file: {name}")
        return None

    def read_csv(self, field, id_column):
        """Return (rows, columns), or (None, columns) when the file cannot be read reliably."""
        name = self.contract[field]
        path = self.resolve(name, field)
        if path is None:
            return None, set()
        try:
            with path.open(encoding="utf-8-sig", newline="") as handle:
                reader = csv.reader(handle, strict=True)
                header = [column.strip() for column in next(reader, [])]
                if id_column not in header:
                    raise ValueError(f"no {id_column} column in the comma-separated header")
                if len(set(header)) != len(header):
                    raise ValueError("a column name is repeated in the header")
                rows = []
                for cells in reader:
                    cells = [cell.strip() for cell in cells]
                    if not any(cells):
                        continue
                    if any(cells[len(header):]):
                        raise ValueError(f"line {reader.line_num} has more cells than the header; quote text that contains commas")
                    cells += [""] * (len(header) - len(cells))
                    row = dict(zip(header, cells))
                    row["_where"] = f"{name}:{reader.line_num}"
                    rows.append(row)
        except (OSError, ValueError, csv.Error) as error:
            self.note("FAIL", "csv", name, f"Cannot read CSV: {error}")
            return None, set()
        for row in rows:
            for column, allowed in VALUES.items():
                value = row.get(column, "")
                if value and value not in allowed:
                    self.note("WARN", column, row["_where"],
                              f"{value!r} is not one of: {', '.join(sorted(allowed))}. Kept as text")
        return rows, set(header)

    def unique_ids(self, rows, column):
        """Fail on empty and repeated IDs. Return the set of IDs found."""
        seen = set()
        for row in rows:
            value = row[column]
            if not value:
                self.note("FAIL", column, row["_where"], f"Empty {column}")
            elif value in seen:
                self.note("FAIL", column, row["_where"], f"Duplicate {column}: {value}")
            seen.add(value)
        return seen - {""}

    def frame_range(self, row, start_column, end_column):
        """Return (start, end) for a valid range, "empty" when a value is absent, None when invalid."""
        texts = row.get(start_column, ""), row.get(end_column, "")
        filled = [text for text in texts if text]
        if any(not re.fullmatch("[0-9]+", text) for text in filled):
            self.note("FAIL", "frame range", row["_where"],
                      f"{start_column} and {end_column} must be whole frame numbers from 0")
            return None
        if len(filled) < 2:
            return "empty"
        start, end = map(int, texts)
        if end <= start:
            self.note("FAIL", "frame range", row["_where"],
                      f"{end_column} ({end}) must be greater than {start_column} ({start})")
            return None
        return start, end

    def check_deliveries(self):
        for delivery in self.contract["deliveries"]:
            where = f"delivery {delivery['id']}"
            path = self.resolve(delivery["profile"], where)
            if path is None:
                continue
            try:
                profile = load_json(path)
                validate_profile(profile)
                fps = Fraction(str(profile["fps"])) if "fps" in profile else None
            except (OSError, ValueError, TypeError, ArithmeticError) as error:
                self.note("FAIL", "delivery profile", where, f"Profile rejected: {error}")
                continue
            if fps is not None and fps != self.fps:
                self.note("FAIL", "delivery fps", where, f"Profile fps {fps} differs from contract fps {self.fps}")

    def check_elements(self):
        seen = set()
        for element in self.contract["elements"]:
            name = element["id"]
            if name in seen:
                self.note("FAIL", "element id", name, "Duplicate element ID")
            seen.add(name)
            if element.get("reference"):
                self.resolve(element["reference"], name, folder_ok=True)
            if element["rights"] == "unknown":
                self.note("FAIL" if self.release else "WARN", "rights", name, "Rights are unknown")

    def check_shots(self, rows):
        declared = {element["id"] for element in self.contract["elements"]}
        uses = Counter()
        placed, unplaced = [], []
        for row in rows:
            where = row["_where"]
            references = set(split_ids(row.get("reference_ids", "")))
            uses.update(references)
            for name in sorted(references - declared):
                self.note("FAIL", "reference_ids", where, f"Undeclared element: {name}")
            for column in ("camera", "action"):
                if not row.get(column):
                    self.note("WARN", column, where, f"Shot has an empty {column}")
            frames = self.frame_range(row, "start_frame", "end_frame")
            if frames == "empty":
                self.note("WARN", "frame range", where, "Shot has an empty frame range")
            if isinstance(frames, tuple):
                placed.append((frames[0], row["shot_id"]))
            else:
                unplaced.append(row["shot_id"])
            if row.get("dialogue"):
                self.check_dialogue(row, frames)
        for element in self.contract["elements"]:
            count = uses[element["id"]]
            if element["kind"] in ("prop", "product") and count >= 3 and not element.get("reference"):
                self.note("WARN", "element reference", element["id"], f"Used in {count} shots with no reference path")
        placed.sort(key=lambda item: item[0])
        return [shot for _, shot in placed], unplaced

    def check_dialogue(self, row, frames):
        where, text, language = row["_where"], row["dialogue"], row.get("dialogue_lang", "")
        if frames is None:
            return  # The range already failed.
        rate = self.contract.get("speech_rates", {}).get(language)
        if rate is None:
            reason = f"No measured speech rate for language: {language or '(dialogue_lang is empty)'}"
        elif frames == "empty":
            reason = "Dialogue needs a frame range"
        elif UNSPACED.search(text):
            reason = "Words cannot be counted by spaces in this script; time it by reading aloud"
        else:
            words = sum(any(char.isalnum() for char in token) for token in text.split())
            spoken = words * self.fps / (frames[1] - frames[0])
            if spoken > Fraction(str(rate)):
                self.note("WARN", "dialogue rate", where,
                          f"{float(spoken):.2f} words/s is faster than the measured {rate} for {language}")
            return
        self.note("UNVERIFIED", "dialogue rate", where, reason)

    def check_takes(self, rows, columns, shots, jobs):
        chosen = set()
        for row in rows:
            where, shot, job, verdict = row["_where"], row["shot_id"], row.get("job_id", ""), row.get("verdict", "")
            if shots is not None and shot not in shots:
                self.note("WARN", "take shot_id", where, f"Shot is not in the shot plan: {shot or '(empty)'}")
            if job:
                if "job_log" not in self.contract:
                    self.note("FAIL", "take job_id", where, f"Take names job {job} but the contract has no job_log")
                elif jobs is not None and job not in jobs:
                    self.note("FAIL", "take job_id", where, f"Job is not in the job log: {job}")
                if row.get("cost"):
                    self.note("FAIL", "take cost", where, "A take with a job_id must leave cost empty")
            if self.frame_range(row, "src_start_frame", "src_end_frame") == "empty" and (
                    row.get("src_start_frame") or row.get("src_end_frame")):
                self.note("WARN", "frame range", where, "Only one of src_start_frame and src_end_frame is set")
            if verdict in ("selected", "waived") and shot:
                if shot in chosen:
                    self.note("FAIL", "chosen take", where, f"More than one selected or waived take for shot {shot}")
                chosen.add(shot)
            if verdict == "waived" and not row.get("waiver_reason"):
                # A v4 log has no column to hold the reason, so its age alone must not fail it.
                self.note("FAIL" if "waiver_reason" in columns else "WARN", "waiver", where,
                          "Verdict is waived with no waiver_reason")

    def total_costs(self, takes, jobs):
        """Sum each paid request once. Quotes that were never sent stay apart from the total."""
        totals, quoted = {}, {}
        for row in jobs + [take for take in takes if not take.get("job_id")]:
            text = row.get("cost", "")
            if not text:
                if row.get("job_id"):
                    self.note("WARN", "cost", row["_where"], "Job has no cost, so the total is incomplete")
                continue
            try:
                cost = Decimal(text)
                if not cost.is_finite() or cost < 0:
                    raise InvalidOperation
            except InvalidOperation:
                self.note("WARN", "cost", row["_where"], f"Cost is not a number and is left out of the total: {text}")
                continue
            target = quoted if row.get("status") == "quoted" else totals
            currency = row.get("currency") or "unspecified"
            target[currency] = target.get(currency, Decimal(0)) + cost
        return tuple({name: plain_number(value) for name, value in group.items()} for group in (totals, quoted))

    def run(self):
        self.check_deliveries()
        self.check_elements()
        shots, _ = self.read_csv("shot_plan", "shot_id")
        takes, take_columns = self.read_csv("take_log", "shot_id")
        jobs = self.read_csv("job_log", "job_id")[0] if "job_log" in self.contract else []
        shot_ids = None if shots is None else self.unique_ids(shots, "shot_id")
        job_ids = None if jobs is None else self.unique_ids(jobs, "job_id")
        order, unplaced = self.check_shots(shots or [])
        self.check_takes(takes or [], take_columns, shot_ids, job_ids)
        totals, quoted = self.total_costs(takes or [], jobs or [])
        return {
            "shot_order": order,
            "shots_without_range": unplaced,
            "takes": [{key: take.get(key, "") for key in ("shot_id", "take_id", "job_id", "verdict")}
                      for take in takes or []],
            "cost_total": totals,
            "cost_quoted_only": quoted,
        }


def audit(path, release=False, schema=None):
    schema = load_json(SCHEMA_PATH) if schema is None else schema
    # Read before any judgement: an absent contract is unverified, not failed.
    path.read_bytes()
    out = {"contract": str(path.resolve()), "mode": "release" if release else "planning"}
    try:
        check_schema(schema)
        contract = load_json(path)
        problems = schema_errors(contract, schema)
    except ValueError as error:
        problems = [str(error)]
    if problems:
        out["checks"] = [{"check": "schema", "where": path.name, "status": "FAIL", "reason": reason}
                         for reason in problems]
        out["note"] = "Cross-file checks were not run. Fix the schema failures first."
    else:
        run = Audit(path.resolve().parent, contract, release)
        out.update(run.run())
        out["checks"] = run.checks
    states = Counter(item["status"] for item in out["checks"])
    status = "FAIL" if states["FAIL"] else "UNVERIFIED" if states["UNVERIFIED"] else "PASS"
    out["counts"] = {name: states[name] for name in ("FAIL", "UNVERIFIED", "WARN")}
    out["status"] = status
    return out, {"PASS": 0, "FAIL": 1, "UNVERIFIED": 2}[status]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("contract", type=Path)
    parser.add_argument("--release", action="store_true", help="fail when any element has unknown rights")
    args = parser.parse_args()
    try:
        output, code = audit(args.contract, args.release)
    except (OSError, ValueError) as error:
        output, code = {"status": "UNVERIFIED", "error": str(error)}, 2
    print(json.dumps(output, indent=2, allow_nan=False))
    return code


if __name__ == "__main__":
    sys.exit(main())
