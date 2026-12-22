# Workshop study: what the full transcript changes in the plans

Studied 2026-12-22. Source: `FULL-TRANSCRIPT-38f14vHSCFo.md` (5,764 caption lines, 0:34:41 to 5:51:58), read in full.
Evidence with times: [WORKSHOP-REFERENCE-TABLE.md](WORKSHOP-REFERENCE-TABLE.md). Plan discussed: [UPGRADE-PLAN.md](UPGRADE-PLAN.md).
Film-Ai's part is in [its own study](https://github.com/YoussTech-Gn/Ys-Film-Ai/blob/main/docs/WORKSHOP-STUDY.md).

## Verdict

The plans' direction stands. Five changes are needed before anyone writes code. The first is a design error in our plan, not a missing tip.

**About the file.** It holds automatic captions, with recognition errors ("Cance", "Cream"), cut to start at 0:34:41. The previous audit had read captions from 0:09. So this file adds no new footage. What is new comes from reading it against the plans, shot by shot.

## The five changes

### 1. One paid job is not one take of one shot

**In the workshop:** one request produced one 18-second clip with **seven shots** (4:23:19). He then built the scene from two such clips, choosing the better version of each shot (4:28:18 to 4:32:42).

**In the plan:** `take-log.csv` has one row per `shot_id` + `take_id`, with `cost` on that row. Film-Ai adds `job_id` and treats a row as a paid job.

**What breaks:** a seven-shot job needs seven verdicts, so seven rows. If each carries the cost, an 18-credit job is counted as 126. If only one row carries it, cost per shot is wrong and one `verdict` cannot say "shot 3 good, shot 4 rejected".

**Change:** split the two ideas.

| File | One row is | Holds |
| - | - | - |
| `job-log.csv` (new) | one paid request | `job_id`, `provider_job_id`, `status`, `model_version`, `settings`, `prompt_path`, `input_refs`, `seconds`, `setup_seconds`, `cost`, `currency`, `expires_at`, `output_path` |
| `take-log.csv` | one shot inside one result | `shot_id`, `take_id`, `job_id`, `src_start_frame`, `src_end_frame`, `verdict`, `failure_class`, `root_cause`, `next_action` |

Existing v4 columns stay. When `job_id` is set, `cost` in `take-log.csv` stays empty, and the validator fails if both files hold a cost.
**Test:** one 18-credit job with seven shots totals 18, with seven independent verdicts.

### 2. Add "story order" to the logic check

In take one the monsters are already visible outside the dust, then the next shot reveals them coming out of it (4:24:00). Every frame is clean and every object is consistent. The story is still broken.

The same reveal shot worked in take two, because the shot before it was different (4:28:18). **A shot cannot be approved alone.** It has to be checked beside its neighbours in the timeline.

**Change:** in `take-audit.md`, the logic step asks: *what does the viewer know before this shot, and does the shot depend on them not knowing it?* `entry_state` records what is still hidden. A verdict has two stages: `usable` (alone), then `selected` (in the cut).

### 3. Severity needs impact, not only class

The plan says a lower class cannot be excused by a higher one. In practice he accepted the wrong hand in both takes, because the story did not depend on it (4:23:35), and rejected the reveal shot in take one, although it looked good.

**Change:** keep the order for *diagnosis* and use impact for the *decision*. An adherence miss is a blocker only if a later shot, a product claim or the story depends on it. Anything accepted gets a written reason. He also shipped a mountain that did not match, knowingly, for lack of time (5:27:50). That is a waiver and should be recorded as one.

### 4. Editing starts after the first result

He puts each result on the timeline at once, to see what is missing (4:25:23). That is how he learned the scene did not explain its geography, and added an establishing shot that was never in the shot list (4:34:47). The contest winners work the same way (3:23:01).

**Change:** the loop is *generate, place in cut, find the gap, write the next shot*. `shot-plan.csv` must accept shots added later, with stable IDs that are not renumbered. Order comes from the frame range, never from the ID.
Sound is the exception. It broke whenever takes were mixed (4:34:47) and was redone after picture changes (5:26:47), so the final mix waits for picture lock.

### 5. Setup seconds are paid for and thrown away

The two-second wide "contact shot" fixes who stands where, then gets cut (1:07:21).

**Change:** those frames belong to the job, not the story. Keep them out of `shot-plan.csv` frame ranges. Add `setup_seconds` to the job and count it against the model limit and cost. A 30-second scene plus 2 seconds of setup does not fit a 30-second model.

## Smaller additions for Director

| Add | Where | Evidence |
| - | - | - |
| A shot with an empty size, angle, action or duration is not ready | contract validator, WARN | 0:57:09 |
| Location check: motivated light, one clear anchor object, three-quarter angle, back view | `cinematography.md` | 0:43:26, 0:45:28 |
| Write the geography (what is on each side) before the shots | `cinematography.md` | 3:59:05 |
| Let an action trigger the next shot, and cut the dead time between them | `narrative.md` | 4:01:49, 4:26:56 |
| Map each scene to exact asset versions, using `reference_ids` | contract guidance | 2:50:10 |
| One named person makes the final choice | `approval` column guidance | 3:20:18 |

## Weak evidence. Do not turn these into rules

- **"70% of quality comes from images"** (0:38:02). A spoken estimate. Useful as a priority, not a number.
- **"No link between spend and winning"** (5:37:16). Three winners, spending $320, $1,600 and $1,400. It shows a small budget *can* win, nothing more.
- **"Purple previs lines caused the mismatch"** (5:10:25). His explanation, never retested.
- **"A film in a day"** (1:13:32), **"scene in an hour and a half"** (5:29:09). The scene used characters, locations and a LUT that already existed.
- **Clay plus swatches** (2:35:52). Introduced as something he wants to see work.

## The deeper point

Generating was rarely the hard part. The useful moments were decisions: choosing one face from 100, rejecting a good-looking shot, seeing that the geography was unclear. The winners say it directly: deciding is what takes time (3:21:39).

So the skill's value is **making decisions fast, visible and reversible**: which version, chosen by whom, why, and what it was compared with. Prompt text ages with each model. He says so himself about his Seedance lessons (2:30:01).

## Limits

- Captions only. The picture was not watched, so what a shot looked like comes from his words.
- The skills he pinned in the chat (3:51:43) are not in the transcript.
- No media was generated and no code was changed. Changes 1 to 5 were then written into `UPGRADE-PLAN.md` and built in 5.0.0.
