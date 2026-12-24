# Audit: Ys-Director upgrade plan (v4.0.0 to v5.0.0)

Audited 2026-12-22 against commit `db9e0e6`. Companion file: [UPGRADE-PLAN.md](UPGRADE-PLAN.md).
The video and vendor evidence is in [the audit of YS Film AI](https://github.com/YoussTech-Gn/Ys-Film-Ai/blob/main/docs/archive/AUDIT.md).

Labels: **[RUN]** executed here. **[CODE]** read in the repo. **[DOC]** official source. **[VIDEO]** workshop captions. **[INFER]** my reasoning. **[UNVERIFIED]** no evidence found.

## Verdict

The direction is right: Director owns story, direction and QC, and Film-Ai owns generation. Seven details would break or weaken the current code if a coding agent followed them literally. One real bug in the current code was not in the plan.

## 1. Bug the original plan missed

`scripts/qc_media.py` can reject a valid file, depending on the FFmpeg version. **[RUN]**

| Setup | Existing test suite |
| - | - |
| FFmpeg 6.1.1, Python 3.13, Linux | 9 run, **2 fail** |
| FFmpeg 9.0.2 build, same machine, system ffprobe | 9 pass |
| Scratch copy using `-f hash`, FFmpeg 6.1.1 and 9.0.2 | 9 pass on both |

- Failing tests: `test_expected_audio_streams_are_measured_individually`, `test_picture_duration_does_not_include_audio_tail`.
- Mechanism: the "full A/V decode" check treats any stderr text as a decode error. With MKV containing video and audio, the 6.1.1 `null` muxer prints "non monotonically increasing dts". That is an output timestamp warning, not a damaged input.
- Candidate fix: write to `-f hash -` instead of `-f null -`. On a deliberately corrupted MKV it still reported the AAC decode error. `-enc_time_base demux` also removed the warning on both versions.
- Not tested: Windows, and other FFmpeg versions. `VALIDATION.md` claims 9 passes on Windows with FFmpeg 9.1. Nothing here contradicts that.

## 2. Errors in the original plan

| # | Original plan | What is true | Change |
| - | - | - | - |
| 1 | `production-contract.schema.json` body | It is a sample object with strings like `"a \| b"`, not a JSON Schema. It validates nothing. **[CODE]** | Real JSON Schema plus a separate example |
| 2 | `qc_requirements` with `allow_vfr`, `max_lufs`, `min_resolution`, `require_10bit_check` | `qc_media.py` rejects all four: `Unknown profile keys`, status UNVERIFIED. **[RUN]** A ceiling also cannot replace target, tolerance and true peak. | Contract points to existing delivery profile files |
| 3 | `target_fps: "23.976"` | A real 24000/1001 file **fails** against `"23.976"` and passes against `"24000/1001"`. **[RUN]** | Rational strings only |
| 4 | Add `time_start_s`, `time_end_s` | The shot plan already has integer `start_frame`, `end_frame`. Two sources of time will drift. **[CODE]** | Derive seconds, never store them |
| 5 | Add `active_elements`, `state_change_tag`, `credits_spent`, `qc_status` | Already covered by `reference_ids`, `entry_state`/`exit_state`, `cost`+`currency`, `verdict`. **[CODE]** | Reuse them. Add only missing fields |
| 6 | Hard fail on an unchanged scene value | This is one school of story craft. Montage, mood and product films can hold a value on purpose. **[INFER]** | Warning with a written reason |
| 7 | 2.5 / 3.0 words per second for all dialogue | No source given, and it is not in the workshop captions. **[VIDEO]** Word counts do not compare across languages. | Rate measured per project and language |
| 8 | Prop used in more than 2 shots, from `appears_in_shots` | A self-declared number can be wrong and still pass. **[INFER]** | Count from `reference_ids` |
| 9 | `ys-director/README.md`, `ys-director/VALIDATION.md` | Both are at the repo root. **[CODE]** | Paths corrected |
| 10 | Keep CSV compatible with `check_kit.py` and `test_tools.py` | No script or test reads the CSV files. **[CODE]** | Compatibility matters to users' existing projects, so new columns go last |
| 11 | Delete `higgsfield.md` because it hardcodes a decaying product | Partly fair. The file already tells the reader to check current capability. The better reason is ownership. `SKILL.md` and `generation-direction.md` link to it, and `research.md` lists the vendor sources. **[CODE]** | Move it after its neutral rules are kept and links are fixed |

## 3. Claims that hold up

- Single installable folder, four local scripts, evidence labels, brand-swap test, rights register and take log exist. **[CODE]**
- G0 to G6 exist, but only in `assets/release-checklist.md`. **[CODE]**
- The skill is commercial only, by its own description. **[CODE]**
- No slop taxonomy and no handoff contract exist. **[CODE]**

## 4. Gaps the original plan did not cover

1. **Instruction adherence is a separate failure class.** In the workshop, a prompt asked for the left hand and both takes used the right (4:23:35, 4:24:56). The image was clean, so an integrity, logic and cinema audit would pass it. **[VIDEO]**
2. **Useful review rules sit only in the old Film-Ai root v1.0.0:** the full G0 to G6 table, the BLOCKER/MAJOR/MINOR/NOTE ladder and the constraint order. Film-Ai's cleanup deletes them. Director must take them first. **[CODE]**
3. **No evidence level on rules.** Several "laws" in the notes were experiments or remarks. The plan needs a grade on each rule.
4. **No owner for the contract.** Two editable copies would drift.
5. **Rights.** The contract had no consent field for a real face or voice.

## 5. Limits of this audit

- The video was read in full as YouTube auto-captions (0:09 to 5:51:58). The picture was not watched, so on-screen-only details may be missing.
- Windows was not tested.
- McKee's scene method is named in the original notes. I did not check it against the book.

## 6. Sources

- Repo commit `db9e0e6` (2026-12-13).
- Agent Skills specification, read 2026-12-22: https://agentskills.io/specification.md (allowed frontmatter, name must match folder, body under 500 lines).
- Workshop video, published 2026-12-16 (Pacific): https://www.youtube.com/live/38f14vHSCFo
