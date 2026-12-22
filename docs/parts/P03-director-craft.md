# P3: Story and take-audit craft

Round 1. Repo: Ys-Director. Plan: section 5 and Phase 2. Evidence: `../WORKSHOP-STUDY.md`, `../WORKSHOP-REFERENCE-TABLE.md`.

## Goal

Director can guide a narrative scene and judge a generated take by what it does to the story, not only by how clean it looks.

## Ready check

None. Start at once. Use the column names and values in `SHARED-INTERFACES.md`.

## Owns

- `ys-director/references/narrative.md` (new)
- `ys-director/references/take-audit.md` (new)
- `ys-director/references/cinematography.md`
- `ys-director/tests/scenarios.md`

## Do

1. `take-audit.md`: write the four diagnosis steps in order (integrity, adherence, logic, cinema), the decision by impact, the two judgements (`usable` alone, then `selected` in the cut), waivers with a reason, the edit-from-first-result loop, and the one-change repair loop with its limit of two repeats. Include the rule about left and right hands.
2. Use the severity names BLOCKER, MAJOR, MINOR, NOTE. P1 defines them in `quality-control.md`. Link to that file and do not repeat the definitions.
3. `narrative.md`: beats, scene turn, subtext, filmable prose, opening and closing image, an action that triggers the next shot, and dead time cut between shots. Give each rule a grade: `tested`, `observed`, `hypothesis` or `craft`. Dialogue is timed by reading it aloud in its own language.
4. A scene whose value does not change is a question for the writer, not a failure.
5. `cinematography.md`: add move versus pivot versus zoom without repeating the existing dolly, zoom and pan text; one main move per shot; when to go from words to a contact frame, a map or previs; the location check (motivated light, one anchor object, three-quarter angle, back view); and writing the geography before the shots. State that previs guides a take and does not guarantee it.
6. `scenarios.md`: add the five scenarios named in Phase 2 of the plan, in the existing table format.
7. Respect the "Weak evidence" list in `WORKSHOP-STUDY.md`. None of it becomes a rule. Do not credit the workshop with ideas it did not contain (`../AUDIT.md` section 2, rows 6 and 7).

## Accept

- Each of the five scenarios is walked through by hand against the new text. The pull request states the expected answer and the passage that gives it.
- Every rule in `narrative.md` has a grade. Every `observed` rule has a timestamp.
- No vendor or model names appear in the new files. All relative links resolve.
- New files are not linked from `SKILL.md` yet. P5 does that.
