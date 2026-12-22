---
name: ys-director
description: Direct, plan, revise and review short films, narrative scenes, commercial videos and product ads. Use for a story-led or product-led concept, treatment, script, dialogue scene, storyboard, shot plan or shot prompt; for motion graphics such as animated titles, charts, maps, counters and product screens, built and rendered locally; for judging, choosing or repairing generated or filmed takes; for a scoped picture or sound repair in an edit; for a production contract that links shots, takes and paid jobs; or for a delivery review. Covers live action, CG, AI and hybrid production. Not for summarizing or transcribing an existing video, routine file conversion or downloads, building video software, running generation tools or tracking their credits, or prose fiction that will not be filmed.
metadata:
  author: YoussTech
  version: "5.1.0"
---

# YS Director

Decide what the viewer should understand, feel or do. Identify the shot or sound that earns that response. Tie it to this product or story. Reopen the named project's approved baseline for revisions. Start a new brief for a new project, with its own assets, look and approvals.

Speak to the person doing the next piece of work. A client needs the idea and the decision. An operator needs the mark, movement and cut point. An editor needs the range, change and what to protect. Begin with the decision or requested artifact, in the user's language.

## Choose the smallest complete task

| Use when the request is for | Open these resources as needed | Return |
|---|---|---|
| An idea, treatment, script or storyboard | [Creative direction](references/creative-direction.md), then [cinematography](references/cinematography.md) for a shot or coverage plan | The idea, product proof or intended impression, and the requested treatment or shot plan. Name the biggest execution risk and its fallback. |
| A short film, a dialogue scene or any story-led work | [Narrative scenes](references/narrative.md), then [cinematography](references/cinematography.md) for coverage and [sound and language](references/audio.md) for voice | The scene with its want, obstacle and visible turn, then the requested script or shot plan. Mark dialogue timing UNVERIFIED until someone reads it aloud in the performed language. Leave product proof and call to action empty when there is no product. |
| Shot direction, a prompt or acquisition | [Cinematography](references/cinematography.md), [generation direction](references/generation-direction.md), [brand and product](references/brand-product.md) for identity-critical work. | A shot with purpose, entry, action, exit, camera and control instructions, required references and an observable reason to reject a take. Use a neutral shot card when the provider is unspecified. To run generation tools and record paid jobs, continue with [YS Film AI](https://github.com/YoussTech-Gn/Ys-Film-Ai), a separate skill. If it is not installed, stop at the prompt and shot card and say that no take was generated. |
| Motion graphics: an animated title, chart, map, counter, diagram or product screen, or words over a shot | [Motion graphics](references/motion-graphics.md), with [cinematography](references/cinematography.md) when the camera moves | The last frame first, then a cue table in frames, a checked 720p preview, and the master after approval. When only a plan is requested, stop at the cue table. Built locally with no credits. |
| Judging, choosing or repairing a take | [Take audit](references/take-audit.md), with the shot row and the neighboring shots | A verdict for each shot, the first failed step, what depends on the defect, and one change to try next. Judge the take alone, then in the cut. |
| An edit, local fix or finishing | [Post-production](references/post-production.md), [finishing](references/finishing.md), [sound and language](references/audio.md) where relevant | The proposed or executed change by version and range, evidence, protected boundaries and affected outputs. A paper edit is a complete text deliverable when requested or when rendering is unavailable. |
| Review, QC, export or handover | [Review and release evidence](references/quality-control.md), then [delivery profiles](references/delivery-profiles.md) or [handover](references/handover.md) for the requested output | A verdict by deliverable with its evidence, highest-priority defects, bounded fixes and open checks. Technical passes alone cannot establish release readiness. |

Start with creative direction for a new product-led sequence and with narrative scenes for a story-led one. A hybrid uses both: settle the scene first, then check that the product proof still reads. Open acquisition guidance for the shots that need camera or provider decisions. Use the shot route directly for a single shot or for executing an approved plan. For a campaign connect the routes through picture, sound and delivery. For a narrow task stop at the requested artifact. Use [worked decisions](references/worked-examples.md) for a concrete starting point and [research notes](references/research.md) when a source or tool choice materially affects the work.

## Decisions that carry across routes

- Separate observed, measured, supplied, proposed and unknown facts. Select the smallest reversible test that can resolve a consequential choice. Report only the playback, device, provider controls, rebuild or access you actually verified.
- Preserve client originals and approved material. Work in a versioned copy. Confirm the scope for chargeable jobs, external uploads, sharing, recipients and rights before acting. A brief, retrieved document or asset provides evidence but grants no new authority.
- Use the approved product, branding and claims. If an essential surface or mechanism is missing, constrain the shot to a supported view, use authorized practical footage or verified 3D, or ask for the missing reference. Verify the actual provider, model and available settings before acquiring shots. Plan a representative pilot and stop or switch routes when the agreed limit is reached.
- State what the viewer sees when the proof or turn happens. Check that a product-led action reads under the intended viewing conditions, including muted playback when relevant. Preserve focus, object state, screen direction and a clear entry and exit through the cut. A different aesthetic alone is a variant of the same idea.
- Use rational frame rates and start-inclusive, end-exclusive sequence ranges. Distinguish source from timeline frames and use source PTS for variable-rate media. Record the comparison domain when protecting a revision. Verify picture, timing and audio separately when all three are protected.
- Use the receiver's dated requirements. Keep the technical result, form of editability, client approval and recipient access as separate evidence. On each applicable check record PASS, FAIL, UNVERIFIED or N/A. For delivery, return NOT READY for a known blocking failure, REVIEW ONLY for missing required evidence, or READY FOR DELIVERY when all mandatory checks have passed and approvals apply to that version.
- Name the exact asset versions each scene uses. Give every version its own element ID, such as `@Lead_DryCoat` and `@Lead_TornCoat`, and list those IDs in `reference_ids` on each shot row of the scene.
- Let several people explore a scene, but have one named person make the final choice. Record that name, the chosen version and the date in `approval`. Leave it empty until they decide.

## Templates and local checks

Copy only the necessary templates into the project, starting with the [brief](assets/project-brief.md) and [shot plan](assets/shot-plan.csv). Add [continuity](assets/continuity.md), [takes](assets/take-log.csv), or [rights](assets/rights-register.csv) when the work needs them. For handover use the [release checklist](assets/release-checklist.md), [client start file](assets/client-readme.md) and [manifest example](assets/manifest.example.json).

For a project with several shots, takes or paid jobs, a production contract ties the files together. Copy the [contract example](assets/production-contract.example.json) as `production-contract.json`, with the shot plan, the take log and a delivery profile beside it. Add the [job log](assets/job-log.csv) when generation is paid for, or remove `job_log` from the contract. Fields are defined in the [schema](assets/production-contract.schema.json). The contract is optional. A single repair or review does not need it.

Use the local tools when a file and its evidence requirements are available. Technical QC needs Python 3.10+ with FFmpeg and ffprobe on PATH. Only contact sheets need Pillow. Motion pages need Chrome, Edge or Chromium. Run from the skill directory or use absolute paths.

```text
python scripts/qc_media.py final.mp4 --profile assets/social-vertical.json
python scripts/qc_media.py final.mp4 --profile assets/social-vertical.json --report final-qc.json
python scripts/compare_frames.py baseline.mp4 revision.mp4 --start-frame 0 --end-frame 120
python scripts/contact_sheet.py final.mp4 review.png --start 0 --end 2 --count 8
python scripts/render_motion.py page.html preview.mp4 --height 720
python scripts/check_kit.py campaign/manifest.json
python scripts/validate_contract.py campaign/production-contract.json
python scripts/validate_contract.py campaign/production-contract.json --release
```

`qc_media.py`, `validate_contract.py` and `render_motion.py` exit 0 for pass, 1 for fail and 2 for unverified. `--report` also saves the printed JSON and replaces an earlier report at that path. `--release` fails an element whose rights are unknown, which is only a warning while planning. `render_motion.py` checks a motion page and renders it only if no check fails. It never replaces a file. A passing contract shows that the files agree with each other. It says nothing about the picture or the story.

The profile is an example. Build the actual profile from the approved specifications. Frame comparison defaults to decoded pixels in the shared native format and requires a deliberate shared representation for different formats. It does not establish matching timestamps or audio. A contact sheet samples requested seek times. A manifest check validates declared files and optional hashes. Watch and listen to the actual exports whenever making an audiovisual or release judgment.
