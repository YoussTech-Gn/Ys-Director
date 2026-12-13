# YoussTech Commercial Director

Plan a product commercial, decide what the audience needs to see, and review the cut before delivery.

YoussTech Commercial Director is an Agent Skill for independent creators, editors and small production teams using Codex or Claude Code. Give it a brief, approved product references or a cut to review. It can return a treatment, a shot plan, a prioritized list of edits or a delivery checklist.

## Start with one job

| You have | What to ask for | What you get |
|---|---|---|
| A product photo and a brief | Develop a short commercial around a product action viewers can recognize. | A concept, the moment that makes it memorable, and a shot list. |
| A storyboard or a difficult shot | Make the sequence shootable. Identify the reference, framing, movement and fallback for the hardest shot. | Shot directions and a way to decide whether each take works. |
| A rough cut | Review the current cut for product accuracy, continuity and readability. Give me the highest-priority fixes. | Findings tied to timecodes when playback is available, with a proposed fix and a way to check it. |
| Final exports | Review the files against my delivery requirements and flag anything still awaiting confirmation. | A versioned review record and a handover checklist. |

## Install

Copy the complete [`commercial-video-playbook`](commercial-video-playbook/) folder from this repository or an approved package. Keep its folder name and everything inside it. If you already use `commercial-video-playbook`, replace the old folder as a unit and start a new session. If you use `ai-commercial-director`, install this folder and remove the old registration from that project to avoid routing the same request through two skills.

| Host | Place the folder in | Start a session and invoke it |
|---|---|---|
| Codex | `.agents/skills/` | `$commercial-video-playbook` |
| Claude Code | `.claude/skills/` | `/commercial-video-playbook` |

The result should contain `.agents/skills/commercial-video-playbook/SKILL.md` or `.claude/skills/commercial-video-playbook/SKILL.md`. Text-based planning works from the brief and references you supply. Reviewing an actual cut requires access to the footage and playback. Technical file checks require a local shell with FFmpeg and ffprobe. Use your own authorized account if you decide to generate footage with a video provider. [Codex skills](https://learn.chatgpt.com/docs/build-skills) · [Claude Code skills](https://code.claude.com/docs/en/skills)

For example, from the project where you want to use the skill, install it in Codex with PowerShell:

```powershell
New-Item -ItemType Directory -Force .agents/skills | Out-Null
Copy-Item -Recurse ../yousstech-commercial-director/commercial-video-playbook .agents/skills/
```

For Claude Code, use `.claude/skills` in both commands. Adjust the source path to where you extracted or checked out the package. On macOS or Linux use `mkdir -p .agents/skills` followed by `cp -R ../yousstech-commercial-director/commercial-video-playbook .agents/skills/`.

## Try it on a 12-second spot

> Plan a silent, 12-second vertical ad for a refillable bottle at 24 fps. I have an approved front photo and a real demonstration of the cartridge change. The audience should understand that the bottle is refillable without reading a caption. Give me one reveal, a frame-based shot plan, and the shot I must capture on set. Return a plan and stop there.

An example result could use the cartridge as the reveal. The bottle stays in the same position as the old cartridge comes out and the new one goes in. Viewers can see what changed before the end card.

| Frames | Shot | What the viewer needs to see |
|---|---|---|
| 0–47 | Open on the approved bottle at counter height. | The bottle and the removable part are both readable in the vertical crop. |
| 48–143 | Hold a close view as a hand removes the used cartridge and seats the new one. | The contact point stays visible when the fingers release. Capture this action with the real bottle. |
| 144–215 | Hold on the seated cartridge and bottle. The hand leaves the shot. | The new state reads clearly with the sound off. |
| 216–287 | End on the product and approved title or call to action. | Both remain readable at phone size for the planned hold. |

Before shooting the remaining angles, play the cartridge shot on a phone with sound off. Ask a viewer what changed before telling them the brief. If their answer is unclear, fix the framing or hold while you still have the product and setup.

## Give the skill what it needs

- An audience, one intended response and the destination where the video will appear.
- Approved product images, copy, brand assets and any facts the video claims.
- A cut with a version name and the requested scope if you want feedback or a revision.
- The receiving platform or client’s requirements if you want a release review.

The skill gives creative and production direction. Rendering, uploading and delivery depend on your tools, access and approval. Before publishing, watch and listen to each final export and confirm the product, claims, rights and receiving specifications with the project owner.

## Check a delivery locally

From inside the installed skill folder, run the example below with Python 3.10+ and FFmpeg/ffprobe on PATH. Copy the example profile for each agreed delivery and update the required specifications. A no-audio delivery explicitly sets `"audio_stream_count": 0` and omits other audio fields. For an exact constant frame rate, specify both `"fps"` and `"frame_rate_mode": "cfr"`. Pillow is needed only to generate contact sheets.

```text
python scripts/qc_media.py /path/to/final.mp4 --profile assets/social-vertical.json
python -m unittest discover -s tests -v
```

Read the [profile guide](commercial-video-playbook/references/delivery-profiles.md#local-json-profiles) for duration and cadence rules and the [validation record](VALIDATION.md) for tested environments. Inspect playback, claims, rights and editability before marking a commercial ready for delivery. A technical JSON report describes the measured file.
