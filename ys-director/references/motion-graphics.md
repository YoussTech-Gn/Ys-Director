# Motion graphics

Use this for titles, charts, maps, counters, diagrams, interface shots and other pictures that are drawn, not filmed. Built from code, they cost no generation credits, spell every word correctly and can be corrected by changing one number.

Numbers marked *house default* are our starting points, not standards. Change them when the brief gives a reason.

## Decide how to make the shot

| The shot depends on | Make it with | Because |
|---|---|---|
| Exact words, numbers, dates, a logo, a map or a chart | A motion page (below), or the project's own editing or compositing tool | A video model can misspell, miscount and redraw between frames |
| Turning a real object, thickness, cast shadows, folding paper | Local 3D software, from the same cue table | Flat layers show no other side |
| A face, a hand, weather, a real place | Camera or a generated take, see [generation direction](generation-direction.md) | Drawn people read as drawn |
| Words over a filmed or generated shot | A motion page rendered with a transparent background, placed in the edit | The words stay sharp and editable, and the take stays clean |
| Approved artwork that must move | Cut the artwork into layers and rebuild what each layer hides | Generating it again changes it |

If nothing in the shot changes, use a still. Movement has to tell the viewer something: what came first, what caused what, how much, or where.

## Work in this order

1. **Write one sentence.** "The watch was 5.1 seconds slow, and the prize allowed 120." If it needs two sentences, plan two shots.
2. **Design the last frame first.** It holds the finished thought and stays on screen longest. Render it as a still and get it approved before animating.
3. **Work backwards.** For each element, decide where it comes from and what its arrival explains. Remove any element with no answer.
4. **Write the cue table** in frames, with one timeline for everything.
5. **Build it** and look at stills from the opening, the busiest moment, each contact and the end.
6. **Run the check,** then show a 720p preview. Fix timing here, where it is cheap.
7. **Render the master** after approval. Then run `qc_media.py` with the delivery profile, and watch it at full speed.

Skip an approval only when the person already gave it, or asked for the finished shot in one go.

### Cue table

| Element | Frames | From, to | What it explains | Lands on |
|---|---|---|---|---|
| Route line | [158,256) | Portsmouth, Jamaica | The distance and the time | Day 62 |
| Route becomes a ruler | [310,352) | Curve, straight line | The ocean is now the scale | Zero at the left |
| Error bar | [356,370) | Zero, 5.1 seconds | How small the error was | The ruler's start |
| Hold | [384,465) | Nothing moves | Time to read | The cut |

Ranges include the first frame and exclude the last, as in the shot plan.

## Timing that reads as intended

- **Overlap.** The next element starts before the last one has landed. If every element waits its turn, the shot looks like a slide show. Something should be arriving, something settling.
- **One lead at a time.** Overlapping elements may share time, not attention. Two pieces of new copy never arrive together.
- **Fast in, long landing.** Arrivals slow down as they land. Exits speed up and take about half as long. Constant speed suits a clock hand, a tape or a scan line.
- **One small overshoot** of 3 to 5 percent, only on things with weight, such as a pin or a card (*house default*). Text, bars and lines that carry data do not bounce, because a bouncing bar shows a false value.
- **Reading time.** Count from the moment the copy is whole and still: 3 words per second, never under 1 second (*house default*). Read it aloud to confirm. Test a translation separately.
- **Hold the end.** Keep at least 20 identical frames for the editor (*house default*).
- **No strobing.** Nothing flashes more than three times in one second, the limit in [WCAG 2.3.1](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html).

## Carry one object through

The strongest join is an object that stays and changes its job. In [the example film](https://github.com/YoussTech-Gn/Ys-Director/tree/main/docs/motion-demo) the watch in the title shrinks into the ship on the map, and the route it draws straightens into the ruler that measures its error. The viewer never has to look for the subject again.

To find such an object, list the nouns of the shot and ask which one appears in both halves. If none does, use a straight cut. A wipe or a zoom between two unrelated pictures hides the problem without solving it.

## Pick the movement by the meaning

| The viewer must understand | Move this | Usual failure |
|---|---|---|
| A name or a claim | Words rise from behind their own baseline, by phrase | Letters fly in one by one, so nobody can read until the end |
| An amount against another | Bars grow from one shared zero, figures count from the same value | Each bar has its own scale, or the axis is cut |
| A change over time | The line is drawn at the speed of time, the camera follows its tip | The whole curve fades in, and the story is lost |
| Parts of a whole | The whole appears first, then it separates | Parts arrive one by one and the total is never seen |
| A journey | The line leads, place names appear when it reaches them | All names are there from the start |
| A place inside a region | Begin wide, then one move that ends on the place | Several zooms, and north is lost |
| A process | One token travels, each step changes it | Boxes light up while nothing passes between them |
| How a product screen works | The pointer moves, presses, and the result follows the press | The result starts before the press |
| Evidence in a document | Hold the page, then mark the exact words | The page tilts and drifts while people try to read |
| Depth in a still picture | Two or three layers move by different amounts | Edges tear, or the background repeats the subject |

## Keep it true

- **Charts.** Length follows value from a zero baseline. Name the unit, the period and the source on screen. If a value is an estimate, say so in the copy.
- **Maps.** Get outlines and coordinates from a named, dated source, never from memory or a generated picture. Say when a route is simplified or relief is exaggerated. Borders can be disputed: use the client's approved version, or show land only.
- **Counters.** A rolling number passes through values that were never true. Keep it short and stop on the exact figure.
- **Product screens.** Show only what the product does. Label a concept as a concept.
- **References.** A reference picture can set mood, spacing and pace. Do not copy another maker's layout, characters or marks.

## Build a motion page

A motion page is an HTML file whose whole picture is computed from the frame number. The renderer opens it in a browser that is already on the computer, takes each frame and encodes the video. It does not record the screen, so a slow computer gives the same frames, only later.

Needs Chrome, Edge or Chromium. Windows normally has Edge. Video also needs FFmpeg.

1. Copy the [motion folder](../assets/motion/) into the project. Keep `motion.js` beside your page, and `land.js` for maps.
2. Start from the closest page: [title](../assets/motion/title.html), [chart](../assets/motion/chart.html) or [map](../assets/motion/map.html). They show how the parts work. Replace their look with the project's own.
3. Open the page in a browser to preview. Space plays, arrow keys step one frame.
4. Mark required copy with `data-copy="name"`. Mark each bar with `data-value`, and add `data-axis="y"` when it grows upward. The check reads these.
5. List the approved fonts in `fonts`. Without the list, the font check stays UNVERIFIED.

```text
python scripts/render_motion.py page.html
python scripts/render_motion.py page.html look.png --frame 120
python scripts/render_motion.py page.html preview.mp4 --height 720
python scripts/render_motion.py page.html master.mp4 --height 2160
python scripts/render_motion.py title.html title.mov
```

The first line only checks. A `.mov` is ProRes 4444 with straight alpha, transparent wherever the page has no background. Text and vector shapes are drawn again at each size, so a 4K master from a 1080 page is sharp. Photos inside the page are only as sharp as their files.

**Rules for `draw(frame)`:** use only the frame number and fixed data. No timers, CSS transitions, `Math.random()` or values kept from the last frame. Use `Motion.random(seed)` for grain or scatter. Change an element's opacity instead of removing it. Keep every font, picture and script on disk, because the renderer blocks the network.

### What the check proves

| Check | Fails when |
|---|---|
| Copy is readable | Copy is up too briefly, too small, cut by its mask, over other copy, or resting outside the safe margin |
| Chart lengths match the data | A bar is more than 1.5 px away from its value |
| Final hold | Any of the last frames differs |
| Frames repeat | A frame changes with the order of drawing, which shows up as flicker |
| Fonts | The computer silently used a font nobody approved |
| Page runs offline | A script failed, a file is missing, or the page asked the network for something |

A failed check stops the render. `--draft` renders anyway, for looking only. Change a limit in the page with `limits`, for example `limits: { hold_frames: 45 }`, and say why.

**What it cannot see:** contrast, a title that covers a face or the hands doing the action, copy that is not marked, whether the data is right, and whether the shot is any good. Place titles against the real picture and look at stills from the start, the middle and the end of the shot, because the subject moves.

### Arabic and other scripts

Set `lang` and `dir="rtl"` on the page, align from the right, and grow lines and rules from the right as well. Split by word, never by letter: Arabic letters change shape when they join. Open the line height to about 1.3, since marks above and below collide at the tight spacing that suits Latin capitals. The font list matters more here, because many Latin fonts have no Arabic letters and the browser will pick another without saying so. Have a reader of the language approve the still.

## When the shot needs real 3D

Use the 3D software the project already has, and keep the same steps: last frame, cue table, still, preview, master. In addition:

- Work in a new scene and a new file. Leave the person's open project alone.
- Build only what the camera sees, with real thickness where an edge turns toward it.
- Fix the final camera first, then animate back from it.
- Check contact frames for sliding, floating and objects passing through each other, and check that every shadow belongs to its object.
- Save the project with its textures packed, so it opens elsewhere.

If no local renderer works, say so. Do not move the shot to a paid or generative service without asking.

## Sound

Take the sound cues from the cue table: one sound for each landing that matters, a few frames of tail into the hold, and silence where the viewer reads. The renderer makes a silent picture. Add sound in the edit and follow [sound and language](audio.md). The shot must also work on mute.

## Hand over

Give the master, the page with its folder, the cue table, the check's JSON, the data source and the font licenses. Say what was not checked.
