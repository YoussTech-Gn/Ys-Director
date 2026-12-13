# YS Director

**Say it:** “why-ess dih-REK-ter”

Turn a product brief into an ad you can shoot, or bring a rough cut and find out what needs fixing before delivery. YS Director is the directing skill in **YS Film AI**.

## Install in one message

Open your project in Codex or Claude Code and paste this:

```text
Install YS Director in this project from https://github.com/YoussTech-Gn/Ys-Director. Copy the complete ys-director folder into .agents/skills/ for Codex or .claude/skills/ for Claude Code, using the host I am running now. Verify that ys-director/SKILL.md is installed and that its name is ys-director. Tell me the command to use in my next session.
```

The repository requires GitHub access. If your agent cannot open it, download the [project archive](https://github.com/YoussTech-Gn/Ys-Director/archive/refs/heads/main.zip), extract it, and give your agent the extracted folder with the same request.

## Try it

Start a fresh session in that project. In Codex, type `$ys-director`. In Claude Code, type `/ys-director`. Add your brief or attach your cut.

- **Planning an ad?** “Plan a silent 12-second vertical ad for this refillable bottle. Show me the shot that makes the refill mechanism clear.”
- **Reviewing a cut?** “Watch this version on mute. Give me the most important issue, its timecode, and the smallest edit that fixes it.”
- **Preparing delivery?** “Check this export against the attached client specifications. Tell me which checks passed and what still needs human review.”

Planning needs only your brief. For footage reviews, give the agent access to the video. Local technical checks use Python 3.10+, FFmpeg and ffprobe. Contact sheets also use Pillow. [Delivery profile guide](ys-director/references/delivery-profiles.md)

**Upgrading?** If your project already has `commercial-video-playbook` or `ai-commercial-director`, switch your prompts to `ys-director` after verifying the new installation. Back up any custom edits before retiring an old copy.

## License

MIT License. Copyright (c) 2026 YoussTech. See [LICENSE](LICENSE).
