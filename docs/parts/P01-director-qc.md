# P1: Trustworthy QC and review rules

Round 1. Repo: Ys-Director. Plan: section 6, Phase 0, plus `--report` from Phase 1. Evidence: `../AUDIT.md` sections 1 and 4.

## Goal

`qc_media.py` stops rejecting valid files, and Director holds the review rules that exist today only in Ys-Film-Ai's old root skill.

## Ready check

None. Start at once.

## Owns

- `ys-director/scripts/qc_media.py`
- `ys-director/tests/test_delivery_regressions.py`
- `ys-director/references/quality-control.md`
- `ys-director/references/finishing.md` (severity sentence near the end only)
- `ys-director/assets/release-checklist.md`

## Do

1. In the "full A/V decode" check, write to `-f hash -` instead of `-f null -`. Leave the loudness command as it is, because it does not treat stderr text as an error.
2. Add two tests: a valid MKV with video and audio passes the decode check, and a corrupted copy fails it. Build both in the test.
3. Add `--report PATH`. It writes the same JSON that is printed, as UTF-8, and leaves stdout and exit codes unchanged. It must refuse to overwrite the media file or the profile. A write failure is reported and exits `2`.
4. Port from the root of Ys-Film-Ai into `quality-control.md`: the G0 to G6 table (`SKILL.md` section 3), the severity ladder (`references/quality-control.md`), and the constraint order (`SKILL.md` section 1, "Resolve precedence").
5. Use one vocabulary: BLOCKER, MAJOR, MINOR, NOTE. Replace the current critical, major and cosmetic wording in `quality-control.md` and `finishing.md`. Keep v4's release verdicts: READY FOR DELIVERY, REVIEW ONLY, NOT READY. The old root skill says READY.
6. Update the bare FFmpeg decode example in `quality-control.md` to match step 1.
7. Make `release-checklist.md` agree with the ported gates, without a second full copy of the table.

## Accept

- All tests pass on FFmpeg 6.1.1. Baseline before this part: 9 run, 2 fail (`test_expected_audio_streams_are_measured_individually`, `test_picture_duration_does_not_include_audio_tail`). With step 1 applied to a scratch copy, all 9 pass and a corrupted MKV still fails.
- The corrupted-file test fails if the decode check is removed.
- Each gate, severity level and precedence step of the old root skill can be found in Director. List them in the pull request, because P9 deletes the originals.
- Windows with the owner's FFmpeg is an open check. Give the owner the one command to run.
