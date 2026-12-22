# P2: Production contract

Round 1. Repo: Ys-Director. Plan: section 4 in full and Phase 1. Evidence: `../AUDIT.md` section 2, `../WORKSHOP-STUDY.md` changes 1, 4 and 5.

## Goal

A project can describe its shots, elements, takes, paid jobs and deliveries in files that one local command can check.

## Ready check

None. Start at once. `validate_profile` already exists in `scripts/qc_media.py`.

## Owns

- `ys-director/assets/production-contract.schema.json` (new)
- `ys-director/assets/production-contract.example.json` (new)
- `ys-director/assets/job-log.csv` (new)
- `ys-director/assets/shot-plan.csv`
- `ys-director/assets/take-log.csv`
- `ys-director/scripts/validate_contract.py` (new)
- `ys-director/tests/test_contract.py` (new)

## Do

1. Copy the schema from plan section 4 as written. Set the three CSV headers from `SHARED-INTERFACES.md`.
2. Write `validate_contract.py CONTRACT [--release]`. It supports only the schema keywords in use and fails on any keyword it does not know. `--release` turns `rights: unknown` from a warning into a failure.
3. Implement every row of the plan's "Cross-file checks" table. Import `validate_profile` from `qc_media.py`. Compare `fps` values as fractions.
4. The asset CSVs are header-only templates. The example contract must still pass as shipped, so it uses them and `social-vertical.json`. Tests build the filled projects.
5. Read v4 projects: missing new columns are empty, free-text verdicts give a warning, and a row without `job_id` may keep its own `cost`.
6. A dialogue warning needs the words, the frame range and a measured rate for its language. With no rate, report UNVERIFIED for that check. Do not add a default rate.

## Accept

- The example passes. Every FAIL row in the table has its own failing test.
- One 18-credit job with seven shots totals 18 and keeps seven separate verdicts.
- A shot inserted before shot 1 keeps every existing ID, and order follows `start_frame`.
- A v4 project (old headers, text verdicts, no jobs) does not fail because of its age.
- An unknown schema keyword fails.
- `social-vertical.json` is unchanged. Failures of the two known tests in P1 are not yours to fix.
