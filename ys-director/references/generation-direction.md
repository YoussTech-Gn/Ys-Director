# Generation and camera direction

## Shot card
For each shot: ID, story purpose, start/end frame, subject and action, environment, product state, camera position/height/angle/lens intent, motion, lighting, composition, entry/exit state, reference IDs, audio cue, risk and acceptance evidence. Maintain screen direction, geography, eye lines, wardrobe, prop positions, hand grip, packaging open/closed state, liquid level, reflections and contact shadows for continuous action. For POV explicitly map actor position, view direction, hands, surface and what the camera can see. Break continuity deliberately only if story allows and record why.

## Select method per shot
| Shot | Prefer | Fallback |
|---|---|---|
| Exact hero logo/label/geometry | real photo/video, verified CGI, tracked label | image-to-video with locked reference + post |
| Character or location continuity | reference-conditioned generation / reusable elements | approved keyframes and controlled compositing |
| Hand interaction / liquid / complex physics | practical footage, rigged CGI, constrained short action | reference animation with inspection; simplify angle/action |
| Background or abstract element | text-to-video or procedural | stock with rights |
| End card, title, chart or map | vector, text layers, deterministic layout, see [motion graphics](motion-graphics.md) | high-res flat PNG and editable typography |

Read provider docs for actual model capabilities. Reusable elements, camera controls, motion prompts and start or end frames are features of particular providers, not universal APIs (R5–R7 in the [research record](research.md)). Verify model version, plan, input formats, output resolution, duration, watermark, seed support, usage rights, costs, region and confidentiality before sending assets. Never pretend a seed guarantees reproducibility across model changes.

## Prompt compilation
Keep reference image responsible for appearance when image-to-video supports it. Describe motion in concrete positive language: action, direction, speed, camera movement, environmental response and end state. Avoid contradictory camera cues and motion baked into a still. Use model-specific syntax only if documented. Separate generation intent from editor-only instructions. Start with one primary action for hard interactions; use multiple beats only when the model and shot support them. Choose clip length according to action and model, including handles. Do not hardcode 3–5s or one camera move across all projects.

Approve critical keyframes before costly animation. For hand shots verify grip, fingers, contact, force, occlusion and anatomy. For liquid verify gravity, flow, volume plausibility, cap state and spill continuity. For POV, compare entry/exit frames to location and preceding action. Vary one causal parameter per retry, preserve accepted references, log input/prompt/model/settings/output/rejection reason/cost. Review at speed and frame-by-frame around risk events. A repeated defect is a routing problem: change source, method, camera, timing or compositor rather than blind prompt escalation. Stop at agreed budget; if none, do not spend paid credits. Use only authorized job execution and local polling within available runtime; do not promise asynchronous results.

## Use a neutral shot record

**AI footage.** Check the actual model/endpoint, available controls, reference upload acceptance, duration/ratio, output cadence/resolution, native audio, provenance marks, restrictions, price and queue state. Compile the approved neutral shot record into supported controls. For I2V use the still for appearance and prompt relative motion, contact and finishing pose. For T2V supply subject, staging, environment, action and motivated camera. Attach required images separately through the actual interface. First/last frames, reference elements, negatives, seeds and audio instructions depend on the endpoint. Preserve the neutral card if a provider changes. A suggested provider setting is provisional until verified.

**Example I2V prompt for an approved still of the paper-roll setup:** “The right hand lowers the roll into the open cradle. Both ends settle onto the spindle. The fingers release, then leave the frame to the right. Hold on the seated roll with the lid open. The camera stays at bench height and holds its framing.” Attach the approved start frame. Inspect the instant the fingers uncover the sockets. If available controls cannot preserve the required shape, use the practical insert. Sound and exact event frames belong in the edit.

## Prepare references, anchors and controls

**References.** Carry the approved look, product reference IDs, ratio plan and forbidden deviations into the job. Attach the smallest set that covers the shot, with a separate view for each surface that must stay exact. When two references can conflict, agree which one wins. Open the preview of each attachment and confirm that it is active. Record the references you intended separately from the attachments the tool confirmed.

**Anchors.** Approve the opening frame before animating it. Approve the end frame too when the action or reveal depends on where it lands. On both, check product edges, hand contact, eyeline, light direction and the usable crop.

**Controls.** Choose the model and shot mode before writing the prompt. Use a real camera or movement control where the tool has one, and make sure the prose does not contradict it. Select named assets through the tool's own binding, because a typed name may attach nothing. Keep a version in plain prose for tools without such bindings. If a needed control is missing, say so. Then accept an approximation, or move to a more predictable method when the behavior is critical.

**One shot or several.** Use one shot per take when exact contact, product geometry, a held label, separate revisions or a predictable edit point matters. Use a multishot mode for quick previs, or when neighboring beats gain from a shared state. Give it cut IDs, positions, the state passed between shots and their order. Treat its cut timing as a draft and reject inserted cuts nobody asked for. If a tool breaks a continuous move, change the mode or anchor, simplify the action, split at a planned edit, or film or build the shot in CG.

**Length and returned clip.** Ask for the duration the shot needs plus usable handles, within the model's real range. A length in a preset or vendor example describes that example, not your edit. Check the returned file for cuts, geometry, cadence and resolution, even when the mode is called continuous or the size native.

**Video references.** Confirm the right to upload the clip and what the current model takes from it. Then check that its framing, wardrobe or identity has not leaked into the result.

## Hand a shot to an operator

Give the neutral shot decision, the controls to set, attachments marked confirmed or still required, a prompt that stands alone, and precise reasons to reject a take. Write the prompt in English unless the model or client needs another language. Keep dialogue in its approved language and spelling. For a prompt-only request, return the prompt with only the controls and checks needed to run it. A prompt says nothing about an account, an upload, credits or a finished take.

**Example without an account.** The brief needs an exact label and prefers a 360-degree orbit, but the only approved source is a three-quarter product photo. Hold that view and move a soft patch of light across the background. Set image-to-video, the photo as first frame and a static single shot if the model offers it. Mark the settings and attachment UNVERIFIED until used. If the photo resolves the label in the final crop, composite those pixels back where needed. Otherwise request approved artwork or a sharper photo. Allow the orbit only when every visible surface has an approved reference or validated 3D.

## Manage retries and prove the contact

**Failure and spend control.** Agree total and per-shot limits in the actual billing unit, including concurrent jobs. Log job ID, input/attachment versions, model/settings, attempt, reserved maximum, known charge, observed defect and next action. Reserve headroom for all outstanding work before submitting more. On a timeout, query job history/status and billing before resubmitting. If status is unknowable, keep the reservation and continue independent local work. Never assume cancellation refunded a job. Reuse a completed take after restart. Only the current owner advances a shot's selected version. If competing edits exist, keep both and reconcile against the approved baseline.

Before a batch, pilot one hard take and one join. Inspect the first, contact, exit and handle frames. Then watch at delivery size and in motion, including extensions. For hands check grip, anatomy, contact and object persistence. For liquids check flow source, gravity, level change and reaction. For camera movement check parallax, occlusion, inertia and reflections. For extensions check boundary duplicates and accumulated identity drift. Log why a take failed, change the smallest meaningful variable, and stop at the agreed cap. Re-anchor to approved references, split the action, replace a label with a tracked composite, use practical/CG or revise the shot.

**Separate an AI control problem from a shot-design problem.** If a take fails at a hand-to-product contact during an orbit, run or propose two controlled checks within scope: the contact in a locked shot, and the camera path with the product stationary. Preserve the approved reference and useful framing. If each works separately but fails together, split the edit on a motivated beat or split acquisition into a real contact plate and an independently controlled reveal. If locked contact still fails, switch the essential proof to practical/validated CG or revise scope. If the asset and late cut already work, protect them and repair the defective interval. Log the reason for switching before spending the recovery allocation.

**Choose in the edit.** Compare candidates inside the actual cut and in every contracted crop. A relight, palette change or local generative edit is a new version, so check the untouched areas and the next join before selecting it. Treat sound generated with the picture as a source: verify its sync and rights, and keep required stems separate.

To run generation tools and record paid jobs, use [YS Film AI](https://github.com/YoussTech-Gn/Ys-Film-Ai). This guide stays valid with any provider.
