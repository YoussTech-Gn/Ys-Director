/* Small runtime for frame-addressed motion pages. No dependencies, no network.
 *
 * A page calls Motion.define({...}) once. draw(frame) must build the whole picture
 * from the frame number alone: no timers, no CSS transitions, no state kept between
 * frames. That is what lets render_motion.py ask for any frame in any order.
 *
 * Frames start at 0. Ranges include the start and exclude the end, as in the shot plan.
 */
(() => {
  "use strict";

  const clamp = (value, low = 0, high = 1) => Math.min(high, Math.max(low, value));
  const mix = (from, to, amount) => from + (to - from) * amount;

  const ease = {
    linear: (t) => t,
    // Arrivals. Fast at first, then a long landing.
    out: (t) => 1 - (1 - t) ** 4,
    // Exits. The mirror of an arrival.
    in: (t) => t ** 3,
    // Camera moves and morphs, which must leave rest and return to it.
    inOut: (t) => (t < 0.5 ? 4 * t ** 3 : 1 - (-2 * t + 2) ** 3 / 2),
    // One overshoot of about 4 percent, then exactly 1 at the end.
    settle: (t) => (t >= 1 ? 1 : 1 - Math.exp(-6.4 * t) * Math.cos(2 * Math.PI * t) * (1 - t)),
  };

  // Progress from 0 to 1 while frame moves through [start, end).
  // It reaches 1 on the last frame of the range, so the next frame is already still.
  function track(frame, [start, end], curve = ease.out) {
    if (frame <= start) return frame === start && end - start <= 1 ? 1 : 0;
    return curve(clamp((frame - start) / (end - start - 1)));
  }

  // The range of item number `index` when items enter one after another.
  const stagger = ([start, end], index, gap) => [start + index * gap, end + index * gap];

  // Repeatable noise in [0, 1). Use it instead of Math.random().
  function random(seed) {
    let value = (seed + 0x6d2b79f5) | 0;
    value = Math.imul(value ^ (value >>> 15), value | 1);
    value ^= value + Math.imul(value ^ (value >>> 7), value | 61);
    return ((value ^ (value >>> 14)) >>> 0) / 4294967296;
  }

  function place(element, { x = 0, y = 0, scale = 1, rotate = 0, opacity = 1 } = {}) {
    element.style.transform = `translate(${x}px, ${y}px) rotate(${rotate}deg) scale(${scale})`;
    element.style.opacity = opacity;
  }

  // Wrap each word in a mask so it can rise into place. Returns the moving parts.
  function splitWords(element) {
    const words = element.textContent.trim().split(/\s+/);
    element.textContent = "";
    return words.map((word, index) => {
      if (index) element.append(" ");
      const mask = document.createElement("span");
      const part = document.createElement("span");
      // The padding keeps descenders and accents inside the mask.
      mask.style.cssText = "display:inline-block;overflow:hidden;vertical-align:top;padding:.12em .04em .22em;margin:-.12em -.04em -.22em";
      part.style.cssText = "display:inline-block";
      part.textContent = word;
      mask.append(part);
      element.append(mask);
      return part;
    });
  }

  function define(spec) {
    const { width, height, fps, frames, draw } = spec;
    if (![width, height, frames].every((n) => Number.isInteger(n) && n > 0) || !(fps > 0) || typeof draw !== "function") {
      throw new Error("Motion.define needs whole width, height and frames, a positive fps, and draw(frame)");
    }
    const stage = document.getElementById("stage");
    if (!stage) throw new Error('The page needs an element with id="stage"');
    stage.style.width = `${width}px`;
    stage.style.height = `${height}px`;

    const seek = (frame) => draw(clamp(Math.round(frame), 0, frames - 1));
    window.motion = { spec: JSON.parse(JSON.stringify(spec)), seek };
    seek(0);
    if (location.hash !== "#render") preview(stage, spec, seek);
  }

  // Preview in a normal browser window: space plays, arrows step, Home and End jump.
  function preview(stage, { width, height, fps, frames }, seek) {
    let frame = 0;
    let started = null;
    const label = document.createElement("div");
    label.style.cssText = "position:fixed;left:12px;bottom:10px;font:13px monospace;color:#fff;background:#000a;padding:4px 8px";
    document.body.append(label);
    document.body.style.cssText += ";background:#222;overflow:hidden";
    const fit = () => {
      stage.style.transformOrigin = "0 0";
      stage.style.transform = `scale(${Math.min(innerWidth / width, innerHeight / height)})`;
    };
    const show = (next) => {
      frame = clamp(next, 0, frames - 1);
      seek(frame);
      label.textContent = `${frame} / ${frames - 1}   space, arrows, Home, End`;
    };
    const play = (now) => {
      if (started === null) return;
      show(Math.floor(((now - started) / 1000) * fps) % frames);
      requestAnimationFrame(play);
    };
    addEventListener("resize", fit);
    addEventListener("keydown", (event) => {
      if (event.key === " ") {
        event.preventDefault();
        started = started === null ? performance.now() - (frame / fps) * 1000 : null;
        requestAnimationFrame(play);
        return;
      }
      const step = { ArrowRight: frame + 1, ArrowLeft: frame - 1, Home: 0, End: frames - 1 }[event.key];
      if (step !== undefined) {
        started = null;
        show(step);
      }
    });
    fit();
    show(0);
  }

  window.Motion = { clamp, mix, ease, track, stagger, random, place, splitWords, define };
})();
