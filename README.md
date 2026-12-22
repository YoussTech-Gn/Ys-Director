# YS Director


Turn a product brief or a story idea into shots you can film or generate, or bring a rough cut and find out what needs fixing before delivery. YS Director is the directing skill in **YS Film AI**.

## Install in one message

Open your project in Codex or Claude Code and paste this:

```text
Install YS Director from:
https://github.com/YoussTech-Gn/Ys-Director

Copy the complete ys-director folder into the skills directory
for the agent I am using in this project.
Verify that ys-director/SKILL.md is installed.
Tell me how to invoke it in a new session.
```

The repository requires GitHub access. If your agent cannot open it, download the [project archive](https://github.com/YoussTech-Gn/Ys-Director/archive/refs/heads/main.zip), extract it, and give your agent the extracted folder with the same request.

## Try it

Start a fresh session in that project. In Codex, type `$ys-director`. In Claude Code, type `/ys-director`. Add your brief or attach your cut.

- **Planning an ad?** “Plan a silent 12-second vertical ad for this refillable bottle. Show me the shot that makes the refill mechanism clear.”
- **Directing a scene?** “Two sisters argue over selling the family shop. Write a one-minute scene with a visible turn, then plan the shots.”
- **Choosing a take?** “Compare these two takes with the shot plan and the shots around them. Which one works in the cut, and what is the one thing to change?”
- **Reviewing a cut?** “Watch this version on mute. Give me the most important issue, its timecode, and the smallest edit that fixes it.”
- **Preparing delivery?** “Check this export against the attached client specifications. Tell me which checks passed and what still needs human review.”

Planning needs only your brief or idea. For footage reviews, give the agent access to the video. Local technical checks use Python 3.10+, FFmpeg and ffprobe. Contact sheets also use Pillow. [Delivery profile guide](ys-director/references/delivery-profiles.md)

For a project with many shots, takes or paid generation jobs, an optional [production contract](ys-director/assets/production-contract.example.json) links the files, and a local script checks that they agree. Ask your agent to “set up a production contract for this project.” Small jobs do not need one.

**Upgrading from 4.0.0?** Replace the whole `ys-director` folder after backing up any custom edits. Your existing shot plans, take logs and delivery profiles still work. See [what was checked in 5.0.0](VALIDATION.md).

**Moving from an older skill?** If your project already has `commercial-video-playbook` or `ai-commercial-director`, switch your prompts to `ys-director` after verifying the new installation. Back up any custom edits before retiring an old copy.

## License

MIT License. Copyright (c) 2026 YoussTech. See [LICENSE](LICENSE).
