# YoussTech Commercial Director

An [Agent Skill](https://agentskills.io/specification) for developing distinctive commercials, planning the shots that make the idea work, and reviewing the final cut before delivery. Use it with an agent that supports Agent Skills or can follow Markdown instructions. It covers AI video, live action, CG, and mixed productions.

[Download ZIP](https://github.com/YoussTech-Gn/yousstech-commercial-director/archive/refs/heads/main.zip) · [Read SKILL.md](commercial-video-playbook/SKILL.md)

## Use it with your agent

Download and unzip the project. The complete skill is in `commercial-video-playbook/SKILL.md`. For agents that can read or accept files, attach the file or point the agent to it. If the agent accepts text only, paste the contents before the brief.

> Use the attached Commercial Video Playbook as your directing instructions for this assignment. Here is the brief, audience, intended placement and duration. Here are the approved references.

For automatic discovery, copy the entire `commercial-video-playbook/` folder into your project's skill directory. The same file works in each setup.

| Host | Project skill directory | Invoke |
| --- | --- | --- |
| Claude Code | `.claude/skills/` | `/commercial-video-playbook` |
| Codex | `.agents/skills/` | `$commercial-video-playbook` |
| Other Agent Skills hosts | Use the host's documented import or skills directory | Select `commercial-video-playbook` |

Host documentation · [Claude Code](https://code.claude.com/docs/en/skills) · [Codex](https://learn.chatgpt.com/docs/build-skills)

This repository is private. Sign in with a GitHub account that has access to download it, or run `gh repo clone YoussTech-Gn/yousstech-commercial-director` with an authenticated GitHub CLI. The skill contains instructions only. Generating, editing, or inspecting media depends on the tools available to your agent.

## Try it

- **Develop a concept.** “Pitch two visual treatments for a 12-second vertical ad. Start from this product feature and explain what the viewer should remember.”
- **Prepare a shot.** “Turn this approved three-quarter product still into one Higgsfield shot. Give me the controls to verify, the prompt and the reasons to reject a take.”
- **Review a cut.** “Audit this export at phone size. Prioritize the defects that affect the reveal, the brand or the delivery requirements.”

The reference includes shot plans, a worked 12-second treatment, production trade-offs, finishing checks and research sources.

**Current version** · 3.3.0
