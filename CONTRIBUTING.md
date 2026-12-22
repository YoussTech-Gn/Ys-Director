# Helping with YS Director

Thank you for being here. Most people close the tab at this point.

You do not need permission, and you do not need to be a programmer. A clear "this confused me" is a real contribution.

## Something is wrong

[Open an issue](https://github.com/YoussTech-Gn/Ys-Director/issues/new) and tell me:

1. What you asked, in your own words. Paste the prompt if you can.
2. What you expected, and what you got.
3. Your agent (Claude Code or Codex), your system, and the version written at the top of `ys-director/SKILL.md`.
4. If a check failed on a video: the output of the script. Send the video only if you are allowed to share it.

Issues are public. Leave out API keys, client files, and faces or voices of people who did not agree to be there.

## Which project is it?

There are two, and they are easy to mix up:

| It is about | Report it in |
| - | - |
| Ideas, scripts, shot plans, choosing takes, checking a finished video | YS Director, right here |
| Generating shots, prompts for a model, credits, the job log | [YS Film AI](https://github.com/YoussTech-Gn/Ys-Film-Ai/issues) |

Not sure? Pick one. I will not send you to another counter with a form.

## You want to change something

For a typo, just send the pull request. For something bigger, open an issue first, so you do not lose a weekend on an idea I would have to refuse.

1. Fork the repo and make a branch.
2. Change one thing. Two ideas are two pull requests.
3. Run the tests:

```text
cd ys-director
python -m unittest discover -s tests
```

On Windows, use `py -3` in place of `python`. You need Python 3.10 or newer, FFmpeg and ffprobe. Without Pillow, the contact sheet test is skipped. Without Chrome, Edge or Chromium, the motion graphics tests are skipped. Today there are 60 tests and they all pass.

4. Open the pull request. Say what changed, why, and what you checked. "I did not test this on Windows" is a perfectly good sentence.

## House rules

- **No favorite vendor.** The guides must work with any camera or AI model. Rules for one model belong in YS Film AI. A vendor may appear as a dated source in `references/research.md`.
- **Taste gives advice, facts fail a check.** A scene that breaks a craft rule gets a question. It never fails a delivery.
- **Python standard library only** in the scripts. Pillow is the one exception, for contact sheets. Scripts never use the network. `render_motion.py` drives a browser on your own computer and blocks its access to the internet.
- **Changing the contract schema?** YS Film AI keeps a copy, so say it in the pull request.
- **Say how you know.** A fact about a tool or a model needs a source and a date. A guess is welcome when it says it is a guess.
- **Write for a tired person.** Short sentences, common words. A joke is fine if the sentence still works without it.

By sending a change, you agree that it is shared under the [MIT License](LICENSE).
