# Take audit

Use this to judge a generated or filmed take, choose it for the cut, or decide how to repair it. A take can look perfect and still tell the wrong story, so check what it does before how good it looks.

Have the shot row, the approved references and the neighboring shots open. Watch once at normal speed before stepping through frames.

## 1. Diagnose in this order

Finish all four steps. Record the first one that fails as `failure_class`, because polishing a later step is wasted while an earlier one is broken.

| Step | `failure_class` | Ask |
|---|---|---|
| 1. Integrity | `integrity` | Are bodies, objects and space whole through the full range? Look for broken anatomy, morphing, clipping, duplicates and stray frames. |
| 2. Adherence | `adherence` | Did the take do what the shot row asked? Check hand, side, direction, count, contact and camera position one by one. |
| 3. Logic | `logic` | Does cause come before effect? Do state and props match across the cut? Does the viewer learn things in the right order? |
| 4. Cinema | `cinema` | Do light, depth, texture, performance and framing serve the shot? |

For the logic step, answer two questions every time:

1. What does the viewer already know before this shot?
2. Does this shot depend on the viewer not knowing something yet?

Write anything still hidden in `entry_state`, for example "the figures in the dust have not been seen". Then check that no earlier shot in the cut shows it.

## 2. Decide by impact

The step says where the defect is. It does not say how much it matters. Use the severity names BLOCKER, MAJOR, MINOR and NOTE as defined in [review and release evidence](quality-control.md).

Ask what depends on the defect. It is a BLOCKER when the story, a later shot, a product claim, safety or rights depend on it. This holds even when the picture is clean.

**Same defect, two decisions.** The row asks for the left hand, the take uses the right, and the picture is clean. Both are `adherence`.

| Situation | Decision |
|---|---|
| She lifts a cup. Nothing later refers to the hand, and it matches the neighboring shots. | Harmless. Keep the take as `usable` with the defect noted. If it is chosen for the cut, mark it `waived` with a reason. |
| Her left hand carries the scar that identifies her two shots later. | BLOCKER. `rejected`. The later shot depends on it. |

### Waivers

A waiver is a choice to use a take with a known defect. Set the verdict to `waived` and fill `waiver_reason` with what is wrong, why the film survives it and who accepted it: "Right hand instead of left. No later shot refers to it. Accepted by the director."

A take can be waived only when no BLOCKER remains. The waiver does not lower the defect's severity, and the release rules in [review and release evidence](quality-control.md) still apply. A deadline explains a waiver but does not make a broken story, a false claim, a safety problem or missing rights acceptable.

## 3. Judge twice

| Pass | Where | Verdict |
|---|---|---|
| First | The take alone | `usable` or `rejected` |
| Second | In the timeline, between its neighbors, at normal speed | `selected`, `waived`, or left as `usable` |

`usable` means the take could work. It does not approve it. The same shot can fail after one neighbor and work after another, so a `usable` take that loses its place stays in the log as a backup.

Each shot has at most one `selected` or `waived` take. When one clip holds several shots, give each shot its own row, its own range (`src_start_frame`, `src_end_frame`) and its own verdict. The final scene may combine shots from different clips.

**A clean shot that spoils a reveal.** Shot 3 reveals figures stepping out of the dust. In shot 2 they are already standing in clear air. Shot 2 passes integrity and may pass alone as `usable`. In the cut it fails logic, because shot 3 depends on the viewer not having seen them. That is a BLOCKER for this order. Try the cheapest repair first: trim shot 2 before they appear, use another `usable` take, or change the order. Replace the shot only if none of these restores the reveal.

## 4. Edit from the first result

Do not wait for every shot before cutting.

1. Generate or film one shot or group.
2. Place it in the cut beside what exists.
3. Watch from a few shots earlier and name what is missing: geography, a reaction, a cause, time to read.
4. Write the next shot to fill that gap.

A shot added this way gets a new `shot_id`. Never renumber the others. Story order comes from `start_frame`, so a new first shot moves the frame ranges and leaves every ID alone.

Use scratch sound while the picture is changing. Sound recorded inside different takes will not match across cuts, so the final mix waits for picture lock.

## 5. Repair one thing at a time

1. **Name it.** Write the time and the visible defect in `defect`: "frame 38, cup passes through the table". "Looks wrong" cannot be repaired.
2. **Choose one `root_cause`.**

| `root_cause` | Suspect it when |
|---|---|
| `asset` | The same flaw is already in the reference, or the reference does not show that side or state |
| `prompt` | The instruction is missing, vague or contradicts itself |
| `previs` | The take follows a layout or camera path that was wrong |
| `continuity` | The shot was given the wrong incoming state, or its place in the order is wrong |
| `model` | References and instructions are right, and a simpler version of the action still fails |

3. **Change one thing.** Keep every other input the same and write the change in `next_action`.
4. **Compare** old and new at the same moment, then run all four steps again. A repair can break something else.

**Limit: two repeats.** If the same defect returns in two retries after the first failure, stop retrying that way. Change the method: simplify the action, change the angle, edit locally, use another model, or film it. An agreed budget can stop the loop sooner. See [retries and spend](generation-direction.md).

## Left and right hands

Avoid making a story point depend on which hand is used. Move the scar, ring or weapon to something harder to confuse, or let the framing show only one hand.

If the story must depend on it, write it as a reject criterion in the shot's `risk` before generating: "Reject if the scarred hand is not her own left hand." Say whose left you mean, because a character facing the camera has their left hand on screen right.

Mirroring the picture swaps the hand, but it also reverses text, logos, faces, product geometry and screen direction. Use it only after checking all of them against the neighboring shots.

## Where this comes from

The clean wrong-hand takes (4:23:35, 4:24:56), the spoiled reveal (4:24:00), the same shot working after a different neighbor (4:28:18), cutting after the first result (4:25:23) and sound breaking between takes (4:34:47) were `observed` in the captions of one [workshop recording](https://www.youtube.com/live/38f14vHSCFo). The two-repeat limit, the severity test and the waiver rules are `craft`. The grades are explained in [narrative scenes](narrative.md).
