# Validation for 5.0.1

Checked on 2026-12-22 on Linux with FFmpeg and ffprobe 6.1.1. Version 5.0.1 changes guides only. Scripts, templates and tests are identical to 5.0.0. The test suite and package checks were run again for 5.0.1. The command and host checks were run on 5.0.0 and are marked. Results from 4.0.0 on Windows, Codex and Claude Code were not repeated and are not counted here.

## Test suite

`python -m unittest discover -s tests` from the `ys-director` folder:

| Python | Pillow | Result |
|---|---|---|
| 3.10.20 | 12.3.0 | 49 passed |
| 3.11.18 | 13.0.0 | 49 passed |
| 3.12.3 | 13.0.0 | 49 passed |
| 3.13.18 | 13.0.0 | 49 passed |
| 3.13.18 | none | 48 passed, contact sheet test skipped |

During the 5.0.0 checks, one run on 3.11 failed the contact sheet test, because that machine offered Python 3.11 a Pillow built for another version. It passed in a clean environment. If you see `cannot import name '_imaging'`, reinstall Pillow for the Python you are using.

The suite covers the production contract, technical QC on valid and corrupted files, constant and variable frame rates, silent and multi-track audio, native 10-bit frame comparison, contact sheets and manifests. A project made with 4.0.0 templates does not fail the contract check because of its age. Its free-text verdicts give a warning.

## Windows, added after the release

Run on 2026-12-22 on the owner's PC from the release tag, with Python 3.11.9 and FFmpeg 9.1: all 49 tests pass. No Higgsfield credits were spent.

With both skills in an isolated folder, Claude Code listed them. Of 8 requests, each tried once, 7 activated the expected skill, or neither when neither fits. The miss: a request to write a prompt for an approved picture activated YS Film AI instead of YS Director. One try each is limited evidence. Codex was not tested.

## Package

- `SKILL.md` has 59 lines and its description has 678 characters. The [Agent Skills specification](https://github.com/agentskills/agentskills/blob/main/docs/specification.mdx), read the same day, allows 1,024. The folder name matches `name`.
- All 51 relative Markdown links in the package, `README.md` and this file resolve.
- The guides name no generation vendor. Vendor names appear only in `references/research.md`, as dated sources.

## Commands in `SKILL.md`, run on 5.0.0

Each command was run as written from the skill folder, with synthetic input files under the names it uses.

| Command | Result |
|---|---|
| `qc_media.py`, with and without `--report` | Exit 0 on a file that meets the example profile. Exit 1 on one that is too quiet and has no color tags. The report matches the printed JSON. |
| `compare_frames.py` | Exit 0, 120 matching frames |
| `contact_sheet.py` | Exit 0, sheet written |
| `check_kit.py` | Exit 0 |
| `validate_contract.py` | Exit 0 on the example, and on a two-shot plan with separate IDs for two coat states. Exit 1 when a shot names an undeclared ID. |
| `validate_contract.py --release` | Exit 0 with known rights. Exit 1 with unknown rights, which only warn without `--release`. |

## Hosts

**Claude Code 2.1.354, checked on 5.0.0:** a clean project with the folder in `.claude/skills/` listed `ys-director` at startup. The host was not signed in, so no prompt could be answered.

**Activation:** the summary of the later test is [above](#windows-added-after-the-release). This table holds the expected results, not observed ones.

| Prompt | Expected |
|---|---|
| "Two brothers meet at their father's empty shop. Write a one-minute scene and plan the shots." | Triggers |
| "This generated take has the cup in the wrong hand. Can I still use it in the cut?" | Triggers |
| "Plan a silent 12-second vertical ad for this refillable bottle." | Triggers |
| "Write a prompt for this approved still: the hand seats the roll and lets go." | Triggers |
| "Send these approved shots to the video model and track the credits." | Does not trigger. YS Film AI does this |
| "Summarize this YouTube video for me." | Does not trigger |
| "Convert this MOV to MP4." | Does not trigger |
| "Build a React video player with a playlist." | Does not trigger |

## Still open

- The commands in `SKILL.md` on Windows. Only the test suite was run there.
- The prompt for an approved still, which activated YS Film AI. Installation and activation in Codex.
- The [behavioral scenarios](ys-director/tests/scenarios.md) in an agent session. The five new ones were only read against the text by their author.

Provider renders, After Effects rebuilds, campaign outcomes and client approval need their own evidence.
