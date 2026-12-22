# Narrative scenes

Use this for a short film, a story-led commercial or any scene where someone wants something. For a product demonstration with no character decision, use [creative direction](creative-direction.md) and take only the rules here that help.

## How to read the grades

| Grade | Meaning | How to use it |
|---|---|---|
| `tested` | Compared on purpose, with the result recorded | Follow it within the conditions tested |
| `observed` | Seen or taught in one production session, with its time | Good default. One session does not prove it elsewhere |
| `hypothesis` | A reasoned guess that nobody has checked | Try it cheaply before relying on it |
| `craft` | Established practice or editorial judgment | Use it as a question. Break it for a stated reason |

No rule here is `tested` yet. When a project compares two versions on purpose, record both and the result before raising a grade.

Times refer to the captions of a [filmmaking workshop recording](https://www.youtube.com/live/38f14vHSCFo) published 2026-12-16. The captions were read. The picture was not watched.

## Shape a short film

| Rule | Grade |
|---|---|
| Ask one dramatic question that the ending answers. Give the film one main character, one want and one obstacle until the running time proves it can carry more. | `craft` |
| Plan five beats: opening image, the event that forces a decision, a turn that changes the problem, an irreversible choice, closing image. These are jobs, not percentages. One shot can do two of them. | `craft` |
| Make the climax something the character does on screen. A speech or a private realization needs a visible act beside it. | `craft` |
| Let the closing image answer the opening one: same place, object or framing, with one meaningful difference. If you can swap the two without losing anything, the change is not visible yet. | `craft` |
| Plant what the ending needs early, inside an action that already has another purpose. | `craft` |
| Cut or merge a beat when removing it changes nothing later. | `craft` |

A film without a product needs no product proof, brand moment or call to action. Leave those fields empty and do not invent one.

## Build the scene

Write five short answers before the shots: who drives the scene, what they want now, what stops them, what changes, and what the viewer knows at the start that a character does not (or the reverse).

| Rule | Grade |
|---|---|
| Name what is at stake (trust, safety, control, belonging) at the start and at the end of the scene. | `craft` |
| If that value does not change, ask the writer why. Keep the scene when there is a reason, such as mood, waiting, ritual, montage or a trap closing slowly, and write that reason in one sentence. | `craft` |
| Mark the turn as a frame the viewer can point to: a look, a refusal, an object changing hands. | `craft` |
| A beat is a change of tactic: ask, tease, threaten, give up. A pause counts as a beat only when it changes what the other person does. | `craft` |
| Check the order in which the viewer learns things. A shot that shows the threat before the shot that reveals it breaks the story, even when both look right (4:24:00). | `observed` |

**A value that does not change is a question for the writer. It never fails a scene, a take or a delivery.** A commercial can hold one value from first frame to last and still work, because its job may be proof, recognition or mood.

## Write what can be filmed

| Rule | Grade |
|---|---|
| Use standard screenplay format, so scene, action and dialogue can be read separately (0:34:41). | `observed` |
| Write what the camera can see and the microphone can hear. Turn a feeling into behavior: "nervous about the new hand" becomes "sets the glass down too hard, then hides the hand under the table." | `craft` |
| Give each line two tracks: what is said, and what the speaker is trying to get, hide or avoid. If the words state the second track, cut or replace them. | `craft` |
| Play subtext through an action that contradicts or outruns the line. She says "take the back door" and hands over the dull knife instead of the rifle. | `craft` |
| Cut a line that repeats what the picture already shows. | `craft` |
| Mark every lasting change (a wound, a torn jacket, a lost object) where it happens, and carry it into `exit_state` and the next `entry_state`. | `craft` |

Subtext is a choice. A joke, a child, an emergency or a testimonial may need the plain line.

## Time the dialogue

| Rule | Grade |
|---|---|
| Read each line aloud in the language and dialect that will be performed, at the pace of the scene, with the pauses and actions around it. Time it from first sound to last. | `craft` |
| Do not carry a words-per-second figure from one language to another. Languages pack different amounts into a written word. | `craft` |
| Set the shot length from the reading plus the reaction the scene needs. If it does not fit, shorten the line or extend the shot. Do not speed up the voice. | `craft` |
| Time a translation as new dialogue. Never reuse the source line's timing. | `craft` |

Write the line in `dialogue` and its language code in `dialogue_lang`. To give the project a rate, divide the words read by the seconds measured and store it in the contract's `speech_rates` under the same language code. Without a reading in that language, dialogue timing is UNVERIFIED.

**Arabic example.** The line is «خذ الباب الخلفي. الطريق أوضح من هناك.» Decide first whether the character speaks Modern Standard Arabic or a named dialect, because the wording itself changes. Ask a speaker of that variety to read the final wording aloud. Add vowel marks where a word could be misread. Put `ar` in `dialogue_lang`, and name the dialect in the voice direction. An English rate says nothing about this line. For voice and captions, see [sound and language](audio.md).

## Join the shots

| Rule | Grade |
|---|---|
| Let an action start the next shot. A dial clicks, and the next shot zooms. The click gives the zoom its reason (4:01:49). | `observed` |
| Cut the dead time between cause and effect, so the next movement starts on the action that triggers it (4:26:56). | `observed` |
| Keep a pause that carries doubt, dread, comedy or listening. Before trimming, ask what the viewer feels during it. | `craft` |
| Judge a shot beside its neighbors. The same reveal failed after one shot and worked after another (4:28:18). | `observed` |

Trigger and result belong in the shot rows: the trigger in one shot's `exit_state`, the result in the next shot's `action`.

## Before production

Read the scene to someone who has not seen it, without explaining it. Ask what the character wanted, what changed and when they knew. If the answers differ from yours, fix the page. It is the cheapest place to fix it.

Then plan [shots and coverage](cinematography.md), and judge results with the [take audit](take-audit.md).
