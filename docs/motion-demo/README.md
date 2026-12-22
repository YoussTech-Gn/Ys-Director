# The watch that crossed an ocean

A 15.5-second film made with the skill's own [motion graphics guide](../../ys-director/references/motion-graphics.md). It is code: no camera, no AI video, no credits. It is also silent, which is brave for a film about a ticking watch.

[![The film: a pocket watch becomes a ship on a map, and its route becomes a ruler](../media/longitude.webp)](../media/longitude.mp4?raw=true)

## Is it true?

| On screen | Source |
| - | - |
| 18 November 1761, 19 January 1762, 5.1 seconds slow | [John Harrison and the longitude problem](http://pro.unibz.it/staff2/fzavatti/corso/harrison.html), a copy of the Royal Observatory's fact file. [Woods Hole](https://divediscover.whoi.edu/history-of-oceanography/the-age-of-discovery/) gives the same arrival date and error |
| £20,000 for longitude within half a degree, which is 2 minutes of time | The same fact file |
| Day 62 | Counted from the two dates |
| Coastlines | [Natural Earth](https://www.naturalearthdata.com/about/), public domain |

Read on 2026-12-22. The two ports are real places. The line between them is simplified, and the film says so. The watch face is drawn from imagination and is not a portrait of H4. The film does not say that Harrison was paid the prize for this voyage. That is a longer and angrier story.

## Render it

From the repository folder:

```text
python ys-director/scripts/render_motion.py docs/motion-demo/longitude.html longitude.mp4
```

The final render passed every check. The first version did not: two lines left before anyone could read them, two labels overlapped, and the font was not the approved one.

## A title over a generated shot

[stopped-watch-title.html](stopped-watch-title.html) renders with a transparent background. Here it sits on the last shot of [the clip made with YS Film AI](https://github.com/YoussTech-Gn/Ys-Film-Ai/blob/main/docs/proof/RESULT.md):

![The repairer turns to the silent clocks, with the title on the empty wall beside her](../media/stopped-watch-titled.jpg)

The first try put the title at the lower left, straight across her hands. All the checks passed, because no script knows where her hands are. Look at the picture.
