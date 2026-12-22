import copy
import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
SCRIPT = ROOT / "scripts" / "validate_contract.py"
sys.path.insert(0, str(ROOT / "scripts"))

import validate_contract  # noqa: E402

V4_SHOTS = ("shot_id,story_purpose,start_frame,end_frame,source_pts,reference_ids,entry_state,action,"
            "exit_state,camera,lighting,audio_hit,method,risk,approval,evidence").split(",")
V4_TAKES = ("shot_id,take_id,model_version,input_refs,prompt_path,settings,seed_if_supported,output_path,"
            "cost,currency,verdict,defect,next_action").split(",")
NEW_SHOTS = ["dialogue", "dialogue_lang", "spatial_control"]
NEW_TAKES = ["job_id", "src_start_frame", "src_end_frame", "failure_class", "root_cause", "waiver_reason"]
JOBS = ("job_id,provider_job_id,status,model_version,settings,prompt_path,input_refs,seconds,setup_seconds,"
        "cost,currency,expires_at,output_path").split(",")


def shot(name, start, end, **extra):
    return {"shot_id": name, "start_frame": start, "end_frame": end, "camera": "Static wide",
            "action": "Lead enters", **extra}


class ContractCase(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.contract = {
            "schema_version": "1.0.0", "project_id": "test-film", "mode": "narrative", "fps": "24",
            "shot_plan": "shots.csv", "take_log": "takes.csv", "job_log": "jobs.csv",
            "elements": [{"id": "@Lead", "kind": "character", "rights": "synthetic"}],
            "deliveries": [{"id": "main", "profile": "profile.json"}],
        }
        self.profile = {"width": 1920, "height": 1080, "fps": "24"}
        self.shots = [shot("S1", 0, 48, reference_ids="@Lead"), shot("S2", 48, 96)]
        self.takes = [{"shot_id": "S1", "take_id": "T1", "job_id": "J1", "verdict": "selected",
                       "src_start_frame": 0, "src_end_frame": 48}]
        self.jobs = [{"job_id": "J1", "status": "completed", "cost": 10, "currency": "credits"}]
        self.shot_columns = V4_SHOTS + NEW_SHOTS
        self.take_columns = V4_TAKES + NEW_TAKES

    def write_csv(self, name, columns, rows):
        with (self.root / name).open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, columns)
            writer.writeheader()
            writer.writerows(rows)

    def write(self):
        self.write_csv("shots.csv", self.shot_columns, self.shots)
        self.write_csv("takes.csv", self.take_columns, self.takes)
        self.write_csv("jobs.csv", JOBS, self.jobs)
        (self.root / "profile.json").write_text(json.dumps(self.profile), encoding="utf-8")
        path = self.root / "contract.json"
        path.write_text(json.dumps(self.contract), encoding="utf-8")
        return path

    def call(self, path, *options):
        result = subprocess.run([sys.executable, str(SCRIPT), str(path), *options],
                                capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.stderr, "")
        return json.loads(result.stdout), result.returncode

    def check(self, code, *expected, options=()):
        """Run the CLI and require exactly these non-passing results: (status, check, text in reason)."""
        output, actual = self.call(self.write(), *options)
        found = [(item["status"], item["check"], item["reason"]) for item in output["checks"]]
        self.assertEqual(actual, code, found)
        self.assertEqual(len(found), len(expected), found)
        for (status, check, text), item in zip(expected, found):
            self.assertEqual((status, check), item[:2])
            self.assertIn(text, item[2])
        return output


class PassingTests(ContractCase):
    def test_example_passes_as_shipped(self):
        for options in ((), ("--release",)):
            output, code = self.call(ASSETS / "production-contract.example.json", *options)
            self.assertEqual((code, output["status"], output["checks"]), (0, "PASS", []))

    def test_asset_headers(self):
        for name, columns in (("shot-plan", V4_SHOTS + NEW_SHOTS), ("take-log", V4_TAKES + NEW_TAKES), ("job-log", JOBS)):
            self.assertEqual((ASSETS / f"{name}.csv").read_text(encoding="utf-8"), ",".join(columns) + "\n")

    def test_filled_project_passes(self):
        self.check(0)

    def test_one_job_with_seven_shots(self):
        verdicts = ["selected", "usable", "rejected", "selected", "waived", "usable", "rejected"]
        self.shots = [shot(f"S{n}", n * 24, n * 24 + 24) for n in range(7)]
        self.jobs = [{"job_id": "J1", "status": "completed", "cost": 18, "currency": "credits"}]
        self.takes = [{"shot_id": f"S{n}", "take_id": "T1", "job_id": "J1", "verdict": verdict,
                       "src_start_frame": n * 24, "src_end_frame": n * 24 + 24,
                       "waiver_reason": "Soft focus suits the memory" if verdict == "waived" else ""}
                      for n, verdict in enumerate(verdicts)]
        output = self.check(0)
        self.assertEqual(output["cost_total"], {"credits": 18})
        self.assertEqual([take["verdict"] for take in output["takes"]], verdicts)

    def test_inserted_shot_keeps_ids_and_order_follows_start_frame(self):
        self.shots = [shot("S1", 24, 72), shot("S2", 72, 120), shot("S9", 0, 24)]
        output = self.check(0)
        self.assertEqual(output["shot_order"], ["S9", "S1", "S2"])

    def test_v4_project(self):
        self.shot_columns, self.take_columns = V4_SHOTS, V4_TAKES
        del self.contract["job_log"]
        self.takes = [
            {"shot_id": "S1", "take_id": "T1", "cost": "2.5", "currency": "USD", "verdict": "good, keep it"},
            {"shot_id": "S2", "take_id": "T1", "cost": "1.5", "currency": "USD", "verdict": "waived"},
        ]
        output = self.check(0, ("WARN", "verdict", "good, keep it"), ("WARN", "waiver", "waiver_reason"))
        self.assertEqual(output["cost_total"], {"USD": 4})

    def test_quotes_stay_out_of_the_total(self):
        self.jobs.append({"job_id": "J2", "status": "quoted", "cost": "7.5", "currency": "credits"})
        output = self.check(0)
        self.assertEqual((output["cost_total"], output["cost_quoted_only"]), ({"credits": 10}, {"credits": 7.5}))

    def test_equal_fps_written_differently(self):
        self.contract["fps"], self.profile["fps"] = "24/1", 24.0
        self.check(0)

    def test_utf8_bom_from_a_spreadsheet(self):
        path = self.write()
        shots = self.root / "shots.csv"
        shots.write_bytes(b"\xef\xbb\xbf" + shots.read_bytes())
        self.assertEqual(self.call(path)[1], 0)


class FailingTests(ContractCase):
    def test_schema_violation(self):
        self.contract["mode"] = "vlog"
        self.contract["surprise"] = 1
        self.check(1, ("FAIL", "schema", "mode"), ("FAIL", "schema", "surprise"))

    def test_contract_is_not_json(self):
        path = self.write()
        path.write_text("{", encoding="utf-8")
        self.assertEqual(self.call(path)[1], 1)

    def test_missing_files(self):
        for field in ("shot_plan", "take_log", "job_log"):
            with self.subTest(field):
                original = self.contract[field]
                self.contract[field] = "absent.csv"
                self.check(1, ("FAIL", "file", "absent.csv"))
                self.contract[field] = original
        self.contract["deliveries"][0]["profile"] = "absent.json"
        self.contract["elements"][0]["reference"] = "absent.png"
        self.check(1, ("FAIL", "file", "absent.json"), ("FAIL", "file", "absent.png"))

    def test_absolute_path(self):
        for name in ("/films/shots.csv", "D:\\films\\shots.csv"):
            with self.subTest(name):
                self.contract["shot_plan"] = name
                self.takes = []
                self.check(1, ("FAIL", "file", "relative"))

    def test_duplicate_shot_id(self):
        self.shots[1]["shot_id"] = "S1"
        self.check(1, ("FAIL", "shot_id", "Duplicate"))

    def test_duplicate_element_id(self):
        self.contract["elements"] *= 2
        self.check(1, ("FAIL", "element id", "Duplicate"))

    def test_undeclared_reference(self):
        self.shots[0]["reference_ids"] = "@Lead; @Ghost"
        self.check(1, ("FAIL", "reference_ids", "@Ghost"))

    def test_shot_range_not_increasing(self):
        for end in (0, 48):
            with self.subTest(end):
                self.shots[1]["end_frame"] = end
                self.check(1, ("FAIL", "frame range", "end_frame"))

    def test_shot_range_not_a_frame_number(self):
        self.shots[1]["end_frame"] = "00:04"
        self.check(1, ("FAIL", "frame range", "whole frame numbers"))

    def test_job_id_without_job_log(self):
        del self.contract["job_log"]
        self.check(1, ("FAIL", "take job_id", "no job_log"))

    def test_job_id_not_in_job_log(self):
        self.takes[0]["job_id"] = "J9"
        self.check(1, ("FAIL", "take job_id", "J9"))

    def test_duplicate_job_id(self):
        self.jobs *= 2
        self.check(1, ("FAIL", "job_id", "Duplicate"))

    def test_take_with_job_and_cost(self):
        self.takes[0]["cost"] = 0
        self.check(1, ("FAIL", "take cost", "empty"))

    def test_source_range_not_increasing(self):
        self.takes[0]["src_end_frame"] = 0
        self.check(1, ("FAIL", "frame range", "src_end_frame"))

    def test_two_chosen_takes(self):
        for verdict in ("selected", "waived"):
            with self.subTest(verdict):
                self.takes = [self.takes[0], {"shot_id": "S1", "take_id": "T2", "verdict": verdict, "waiver_reason": "x"}]
                self.check(1, ("FAIL", "chosen take", "S1"))

    def test_waived_without_reason(self):
        self.takes[0]["verdict"] = "waived"
        self.check(1, ("FAIL", "waiver", "waiver_reason"))

    def test_rejected_profile(self):
        for profile in ({"colour": "red"}, {"fps": "0/0"}, []):
            with self.subTest(profile):
                self.profile = profile
                self.check(1, ("FAIL", "delivery profile", "rejected"))

    def test_profile_fps_differs(self):
        self.contract["fps"] = "24000/1001"
        self.check(1, ("FAIL", "delivery fps", "24000/1001"))

    def test_unknown_rights(self):
        self.contract["elements"][0]["rights"] = "unknown"
        self.check(0, ("WARN", "rights", "unknown"))
        self.check(1, ("FAIL", "rights", "unknown"), options=("--release",))

    def test_unquoted_comma_does_not_shift_columns(self):
        path = self.write()
        with (self.root / "shots.csv").open("a", encoding="utf-8") as handle:
            handle.write("S3" + "," * 18 + "none,extra\n")
        output, code = self.call(path)
        self.assertEqual((code, output["checks"][0]["check"]), (1, "csv"))


class WarningTests(ContractCase):
    def test_empty_shot_fields(self):
        self.shots[1] = {"shot_id": "S2"}
        output = self.check(0, ("WARN", "camera", ""), ("WARN", "action", ""), ("WARN", "frame range", "empty"))
        self.assertEqual(output["shots_without_range"], ["S2"])

    def test_repeated_prop_needs_reference(self):
        self.contract["elements"].append({"id": "@Lamp", "kind": "prop", "rights": "owned"})
        self.shots = [shot(f"S{n}", n * 24, n * 24 + 24, reference_ids="@Lamp") for n in range(1, 3)]
        self.check(0)
        self.shots.append(shot("S3", 72, 96, reference_ids="@Lamp"))
        self.check(0, ("WARN", "element reference", "3 shots"))
        (self.root / "lamp.png").write_bytes(b"x")
        self.contract["elements"][1]["reference"] = "lamp.png"
        self.check(0)

    def test_take_for_a_shot_no_longer_planned(self):
        self.takes.append({"shot_id": "S7", "take_id": "T1", "verdict": "rejected"})
        self.check(0, ("WARN", "take shot_id", "S7"))

    def test_dialogue_rate(self):
        self.contract["speech_rates"] = {"ar": 2}
        # Two seconds at 2 words/s holds four words. A lone dash is not a word.
        self.shots[0].update(dialogue="أين كنت — طوال الليل؟", dialogue_lang="ar")
        self.check(0)
        self.shots[0]["dialogue"] += " أجبني"
        self.check(0, ("WARN", "dialogue rate", "2.50 words/s"))

    def test_dialogue_unverified(self):
        self.shots[0].update(dialogue="Where were you?", dialogue_lang="en")
        self.check(2, ("UNVERIFIED", "dialogue rate", "en"))
        self.contract["speech_rates"] = {"en": 2, "ja": 2}
        self.shots[0]["dialogue_lang"] = ""
        self.check(2, ("UNVERIFIED", "dialogue rate", "dialogue_lang is empty"))
        self.shots[0].update(dialogue="どこにいたの", dialogue_lang="ja")
        self.check(2, ("UNVERIFIED", "dialogue rate", "spaces"))

    def test_failure_wins_over_unverified(self):
        self.shots[0].update(dialogue="Where were you?", dialogue_lang="en")
        self.takes[0]["job_id"] = "J9"
        self.check(1, ("UNVERIFIED", "dialogue rate", "en"), ("FAIL", "take job_id", "J9"))

    def test_absent_contract_is_unverified(self):
        output, code = self.call(self.root / "absent.json")
        self.assertEqual((code, output["status"]), (2, "UNVERIFIED"))


class SchemaTests(ContractCase):
    def setUp(self):
        super().setUp()
        self.schema = validate_contract.load_json(validate_contract.SCHEMA_PATH)

    def test_unknown_keyword_fails_even_where_the_contract_does_not_reach(self):
        for place in (self.schema, self.schema["properties"]["credit_cap"],
                      self.schema["properties"]["elements"]["items"]["properties"]["state"],
                      self.schema["properties"]["speech_rates"]["additionalProperties"]):
            with self.subTest(sorted(place)):
                place["maximum"] = 5
                output, code = validate_contract.audit(self.write(), schema=copy.deepcopy(self.schema))
                del place["maximum"]
                self.assertEqual((code, output["status"]), (1, "FAIL"))
                self.assertIn("maximum", output["checks"][0]["reason"])

    def test_each_keyword_is_enforced(self):
        element = {"id": "@A", "kind": "prop", "rights": "owned"}
        for change in (
            {"schema_version": "2.0.0"}, {"project_id": "Upper"}, {"project_id": "film\n"}, {"mode": "vlog"},
            {"fps": 24}, {"fps": "23.976"}, {"shot_plan": ""}, {"deliveries": []}, {"elements": {}},
            {"elements": [{**element, "id": "A"}]}, {"elements": [{**element, "colour": "red"}]},
            {"elements": [{"id": "@A", "kind": "prop"}]}, {"speech_rates": {"ar": 0}},
            {"speech_rates": {"ar": "2"}}, {"credit_cap": -1}, {"credit_cap": True},
        ):
            with self.subTest(change):
                self.assertEqual(len(validate_contract.schema_errors({**self.contract, **change}, self.schema)), 1)
        self.assertEqual(validate_contract.schema_errors({**self.contract, "credit_cap": 0}, self.schema), [])


if __name__ == "__main__":
    unittest.main()
