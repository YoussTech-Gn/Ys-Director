# Validation for 4.0.0

This version combines the directing playbook from `yousstech-commercial-director` and the modular delivery tools from `ai-commercial-director`. The installable folder is now `ys-director`. The host runs below record the previous invocation name.

## Package and media checks

- Codex's skill validator accepted the frontmatter and installed folder name. The relative Markdown links resolved within the package.
- Nine tests passed on Windows with Python 3.12.10, FFmpeg 9.1 and Pillow 13.0.0. A separate run without Pillow reported the contact sheet check as skipped.
- A one-second picture in a two-second container now reports a one-second picture and fails a two-second picture requirement. A video without audio passes a profile that expects zero audio streams. Legacy profiles still expect a single audio stream. A two-stream test verifies both programs are measured.
- A variable-cadence file with an average of 24 fps fails a 24 CFR requirement. A fractional CFR example passes when its MKV presentation timestamps are rounded to the container's timebase.
- The frame comparator detects a one-code-value difference in native 10-bit frames. The test also confirms that an explicitly requested conversion to RGB8 can discard that difference and that converted mode is visible in the report.
- An independent shot-planning exercise used an approved front view and a practical product to stage a muted proof shot. Its feedback led to a clearer distinction between routing a new sequence and routing one shot from an approved plan.

## Host installation

- **Claude Code 2.1.336:** a clean project installed the skill in `.claude/skills/`. The live `/commercial-video-playbook` run read the creative-direction and cinematography references and returned a complete fictional 12-second shot plan. A separate local transport fixture also verified slash-command expansion and a successful reference read.
- **Codex CLI 0.173.0 / 0.177.1:** a clean project installed the skill in `.agents/skills/`. Codex discovered its project-local path and description. Explicit invocation returned a 288-frame plan for a fictional 12-second ad. On this Windows host the local runner could not open the project references because the runtime provisioning service was unavailable. The successful host result covers installation, discovery and a text response.

These tests use synthetic files and fictional briefs. Provider renders, After Effects rebuilds, campaign outcomes and approval for a particular client delivery require their own evidence.
