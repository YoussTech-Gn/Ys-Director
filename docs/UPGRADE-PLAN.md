# Upgrade plan: Ys-Director v4.0.0 to v5.0.0

**Status:** proposal. No code has been changed. Implementation starts after owner approval.
**Evidence:** [AUDIT.md](AUDIT.md). **Order:** Director first, then Film-Ai v2.0.0.

## 1. Deliverable

One installable skill, `ys-director/`, that directs narrative and commercial work, writes a versioned production contract, and checks finished media locally. It runs without Film-Ai and without any AI vendor.

**Out of scope:** calling generation tools, model names, prices, prompt grammar. Those belong to Film-Ai.

## 2. Decisions

| Decision | Reason | Cost |
| - | - | - |
| Director owns the contract schema. Film-Ai carries a pinned copy. | One place to change it | A schema change needs two releases |
| Frames are the only stored time. | v4 already uses integer frame ranges | People need a derived seconds view |
| Contract links to delivery profiles. | `qc_media.py` already validates them | One more file to resolve |
| Standard library only. | v4 runs without packages (Pillow only for contact sheets) | The validator supports a small schema subset |
| Craft rules warn. Broken references fail. | Taste should not block a release | Warnings need a human reader |

## 3. Files

**Add**

| Path in `ys-director/` | Purpose |
| - | - |
| `references/narrative.md` | Story, scene turn, subtext, dialogue timing |
| `references/take-audit.md` | Failure classes and one-change repair loop |
| `assets/production-contract.schema.json` | Contract definition |
| `assets/production-contract.example.json` | Valid example |
| `scripts/validate_contract.py` | Structure and cross-file checks |
| `tests/test_contract.py` | Tests for the above |

**Change:** `SKILL.md`, `references/generation-direction.md`, `references/quality-control.md`, `references/cinematography.md`, `references/research.md`, `assets/shot-plan.csv`, `assets/take-log.csv`, `scripts/qc_media.py`, and the root `README.md` and `VALIDATION.md`.

**Remove last:** `references/higgsfield.md`, once Film-Ai v2 has its replacement.

## 4. Contract

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "YS production contract",
  "type": "object",
  "additionalProperties": false,
  "required": ["schema_version", "project_id", "mode", "fps", "shot_plan", "take_log", "elements", "deliveries"],
  "properties": {
    "schema_version": { "const": "1.0.0" },
    "project_id": { "type": "string", "pattern": "^[a-z0-9][a-z0-9-]{0,63}$" },
    "mode": { "enum": ["narrative", "commercial", "hybrid"] },
    "fps": { "type": "string", "pattern": "^[1-9][0-9]*(/[1-9][0-9]*)?$" },
    "shot_plan": { "type": "string", "minLength": 1 },
    "take_log": { "type": "string", "minLength": 1 },
    "elements": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["id", "kind", "rights"],
        "properties": {
          "id": { "type": "string", "pattern": "^@[A-Za-z0-9_]+$" },
          "kind": { "enum": ["character", "location", "prop", "product", "voice"] },
          "state": { "type": "string" },
          "reference": { "type": "string" },
          "rights": { "enum": ["owned", "licensed", "consented", "synthetic", "unknown"] },
          "rights_ref": { "type": "string" }
        }
      }
    },
    "deliveries": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["id", "profile"],
        "properties": {
          "id": { "type": "string", "minLength": 1 },
          "profile": { "type": "string", "minLength": 1 }
        }
      }
    },
    "speech_rates": {
      "type": "object",
      "additionalProperties": { "type": "number", "exclusiveMinimum": 0 }
    },
    "credit_cap": { "type": "number", "minimum": 0 }
  }
}
```

`speech_rates` maps a language code to the words per second measured from a read-aloud. `credit_cap` is the owner's approved limit, and Film-Ai enforces it.

### Cross-file checks

| Check | Result |
| - | - |
| Schema violation, missing file, duplicate `shot_id` or element ID | FAIL |
| `reference_ids` names an undeclared element | FAIL |
| `end_frame` is not greater than `start_frame` | FAIL |
| Delivery profile rejected by `validate_profile`, or its `fps` differs from the contract | FAIL |
| Element has `rights: unknown` | FAIL at release, WARN in planning |
| Prop or product used in 3 or more shots with no `reference` path | WARN |
| Dialogue faster than the project's measured rate | WARN |
| Dialogue with no measured rate for its language | UNVERIFIED |

Exit codes match `qc_media.py`: 0 pass, 1 fail, 2 unverified. Warnings do not change the exit code.

### CSV columns, added at the end

- `shot-plan.csv`: `dialogue`, `dialogue_lang`, `spatial_control` (`none`, `contact_frame`, `map`, `previs`).
- `take-log.csv`: `job_id`, `status`, `failure_class`, `root_cause`, `expires_at`.

Reuse `reference_ids`, `entry_state`, `exit_state`, `cost`, `currency` and `verdict` as they are.

## 5. Craft modules

### `take-audit.md`

Check in this order. A lower class cannot be excused by a higher one.

1. **Integrity:** broken bodies, morphing, clipping, duplicates.
2. **Adherence:** does the take do what the shot asked? Check hand, side, direction, count, contact and camera position against the shot row.
3. **Logic:** cause and effect, state and prop continuity across the cut.
4. **Cinema:** light, depth, texture, performance, framing.

Repair loop: name the time and defect, choose one root cause (`asset`, `prompt`, `previs`, `continuity`, `model`), change one thing, compare. After two repeats of the same defect, change the method: simplify the action, change the angle, edit locally or change the model.

**Design rule:** avoid making a story point depend on left or right hand. If it must, make it a reject criterion before generation.

### `narrative.md`

- Short-film beats, scene turn, subtext, filmable prose, opening and closing image.
- Each rule states its evidence grade: `tested`, `observed`, `hypothesis`, `craft`.
- The value-change check is a question for the writer. A held value needs one written reason.
- Dialogue is timed by reading it aloud in the target language.

### `cinematography.md`

Add: move versus pivot versus zoom, one main move per shot, and when to escalate from words to a contact frame, a map or previs. Previs guides a take. It does not guarantee it.

## 6. Phases

**Phase 0. Make QC trustworthy**
- Change the decode check to `-f hash -`. Add one valid MKV test and one corrupted-file test.
- Move the G0 to G6 table, severity ladder and constraint order from Film-Ai root v1 into `quality-control.md`.
- *Accept:* tests pass on Windows with the installed FFmpeg and on FFmpeg 6.1.1. The corrupted file fails.

**Phase 1. Contract**
- Add the schema, example, validator, columns and tests.
- Add `--report PATH` to `qc_media.py`, writing the JSON it already prints as UTF-8.
- *Accept:* one passing example, and one failing test for each FAIL row in section 4. v4 profiles still work unchanged.

**Phase 2. Craft**
- Add `narrative.md` and `take-audit.md`. Update cinematography and quality control.
- *Accept:* add scenarios to `tests/scenarios.md` for a short film with no product, an Arabic dialogue scene, a clean take that uses the wrong hand, and a commercial with no story turn. Review each by hand.

**Phase 3. Router and release**
- Widen the `SKILL.md` description to narrative work. Version 5.0.0. Update README and VALIDATION with real test output.
- *Accept:* `SKILL.md` is under 500 lines, the description is at most 1,024 characters, and every relative link resolves.

**Phase 4. Vendor handover, after Film-Ai v2 ships**
- Move neutral rules from `higgsfield.md` into `generation-direction.md`, fix the links, then delete the file.
- *Accept:* no broken links. Vendor names remain only in `research.md` as dated sources.

## 7. Risks

| Risk | Early sign | Response |
| - | - | - |
| Broader scope makes the skill trigger on unrelated video tasks | Wrong activation in scenario tests | Tighten the description |
| Small schema validator misses a keyword | Schema uses an unsupported keyword | Validator fails on unknown keywords |
| Contract feels heavy for small jobs | Users skip it | It is optional. Single repairs and reviews never need it |
| Old project CSVs lack new columns | Validator errors on v4 projects | Missing new columns read as empty |

## 8. First step

Do Phase 0 alone. It fixes a real false failure, touches one line of production code plus tests, and has value even if nothing else is approved.

## 9. Owner decisions

1. Approve Phase 0 now, or the whole plan?
2. Keep `higgsfield.md` until Film-Ai v2 ships? Recommended: yes.
