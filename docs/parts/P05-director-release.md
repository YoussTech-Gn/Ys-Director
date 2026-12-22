# P5: Director router and v5.0.0

Round 2. Repo: Ys-Director. Plan: Phase 3.

## Goal

An agent that opens the skill finds the new contract, story and take-audit work from `SKILL.md`, and the release record is true.

## Ready check

These exist on the base branch: `ys-director/scripts/validate_contract.py` (P2), `ys-director/references/take-audit.md` (P3), and `--report` in `ys-director/scripts/qc_media.py` (P1).

## Owns

- `ys-director/SKILL.md`
- `README.md`
- `VALIDATION.md`

## Do

1. Widen the description to narrative and hybrid work without triggering on unrelated video tasks. Set the version to `5.0.0`.
2. Route to `narrative.md` for story work and `take-audit.md` for judging takes. Keep the existing "smallest complete task" table and its tone.
3. Add the contract to "Templates and local checks", with the `validate_contract.py` and `--report` commands copied from the real `--help` output. Say that it is optional, and that single repairs and reviews do not need it.
4. Add two short points of guidance: each scene names the exact asset versions in `reference_ids`, and one named person makes the final choice in `approval`.
5. Keep the link to `higgsfield.md`. P10 removes it.
6. Rewrite `VALIDATION.md` for 5.0.0 with output you ran. Do not carry the 4.0.0 Windows and host results forward as if they were new.
7. Open the part's pull request first. After the owner merges it, a second pull request from the base branch into `main` releases v5.0.0. Open that one and leave the merge to the owner.

## Accept

- `SKILL.md` is under 500 lines, the description is at most 1,024 characters, and the folder name matches `name`.
- Every relative link in the package resolves. Show the check.
- Every command in `SKILL.md` runs as written from the skill folder, given its input files.
- The full test suite passes, with FFmpeg and Python versions recorded.
- Three activation prompts that should trigger the skill and three that should not are listed with the expected result. Mark them UNVERIFIED if no host was available.
