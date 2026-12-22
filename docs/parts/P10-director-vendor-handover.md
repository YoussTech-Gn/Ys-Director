# P10: Remove the vendor file from Director

Round 4. Repo: Ys-Director. Plan: Phase 4.

## Goal

Director stands on its own without a vendor. Generation tools belong to Film-Ai.

## Ready check

- Director's `ys-director/SKILL.md` says version `5.0.0` (P5).
- On Ys-Film-Ai's base branch, or `main` if released, `ys-film-ai/SKILL.md` says version `2.0.0` and `ys-film-ai/references/prompt-grammars.md` exists (P7, P9).

## Owns

- `ys-director/references/higgsfield.md` (delete)
- `ys-director/references/generation-direction.md`
- `ys-director/references/research.md`
- `ys-director/SKILL.md`
- `VALIDATION.md`

## Do

1. List every rule in `higgsfield.md` as neutral, vendor-specific or already covered. Put this table in the pull request.
2. Move the neutral rules that are not yet covered into `generation-direction.md`, reworded without vendor names. Likely ones: confirm attachments separately from intended references, approve start and end anchors, one shot per take when contact or geometry matters, pilot one hard take and one join.
3. Check that Film-Ai covers the vendor-specific rules. List any gap under "For later parts". Do not edit Film-Ai from here.
4. Remove the links in `SKILL.md` and `generation-direction.md`, and the vendor examples in `generation-direction.md`. Point to Ys-Film-Ai for running generation tools.
5. Keep vendor names in `research.md` only, as dated sources. Delete `higgsfield.md`. Set the version to `5.0.1`.
6. After the owner merges the part, open the pull request that releases it to `main`.

## Accept

- No broken relative links.
- A search for `higgsfield`, `seedance`, `runway` and `veo` finds hits only in `research.md` and in `SKILL.md`'s single pointer, if it needs one.
- No neutral rule is lost, shown by the table from step 1.
- The full test suite passes.
