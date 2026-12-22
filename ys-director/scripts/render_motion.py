#!/usr/bin/env python3
"""Check a motion page frame by frame in a local browser, then render it.

The output suffix picks the job: none checks only, .png saves one frame, .mp4 is
an H.264 picture master, .mov is ProRes 4444 with a transparent background.
Exit 0 pass, 1 fail, 2 unverified. Needs Chrome, Edge or Chromium, and FFmpeg for video.
"""

import argparse
import base64
import hashlib
import json
import os
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import time
from fractions import Fraction
from pathlib import Path


# House defaults. A page can change each one in the "limits" of Motion.define.
LIMITS = {
    "hold_frames": 20,         # identical frames at the end, for the editor
    "margin": 0.05,            # clear space at every edge, as a share of that side
    "min_type": 0.022,         # smallest copy, as a share of the short side
    "words_per_second": 3.0,   # reading speed for required copy
    "min_read_seconds": 1.0,   # shortest time any required copy may stay up
}

BROWSER_NAMES = (
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
    "microsoft-edge", "chrome", "msedge",
)
BROWSER_PATHS = (
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/opt/pw-browsers/chromium",
)
WINDOWS_PATHS = (
    r"Google\Chrome\Application\chrome.exe",
    r"Microsoft\Edge\Application\msedge.exe",
)

# Measures the copy and chart marks of the current frame, in page pixels.
MEASURE = """(() => {
  const seen = (node) => {
    let opacity = 1;
    for (let e = node; e && e.nodeType === 1; e = e.parentElement) {
      const style = getComputedStyle(e);
      if (style.display === "none" || style.visibility === "hidden") return 0;
      opacity *= Number(style.opacity);
    }
    return opacity;
  };
  const box = (r) => [r.left, r.top, r.right, r.bottom];
  const copy = [...document.querySelectorAll("[data-copy]")].map((node) => {
    const range = document.createRange();
    range.selectNodeContents(node);
    // A word still behind its mask is not readable, whatever its opacity.
    let shown = seen(node), clipped = false;
    const walker = document.createTreeWalker(node, NodeFilter.SHOW_TEXT);
    for (let text; (text = walker.nextNode());) {
      if (!text.data.trim()) continue;
      const part = document.createRange();
      part.selectNodeContents(text);
      const inner = part.getBoundingClientRect();
      shown = Math.min(shown, seen(text.parentElement));
      for (let e = text.parentElement; e && e.id !== "stage"; e = e.parentElement) {
        const style = getComputedStyle(e);
        if (style.overflowX === "visible" && style.overflowY === "visible") continue;
        const outer = e.getBoundingClientRect();
        const slack = 0.15 * inner.height;
        if (inner.left < outer.left - 2 || inner.right > outer.right + 2 ||
            inner.top < outer.top - slack || inner.bottom > outer.bottom + slack) clipped = true;
      }
    }
    const matrix = new DOMMatrix(getComputedStyle(node).transform);
    return {
      name: node.dataset.copy || node.textContent.trim().slice(0, 40),
      text: node.textContent.trim().replace(/\\s+/g, " "),
      box: box(range.getBoundingClientRect()),
      size: parseFloat(getComputedStyle(node).fontSize) * Math.hypot(matrix.a, matrix.b),
      opacity: shown,
      clipped,
    };
  });
  const marks = [...document.querySelectorAll("[data-value]")].map((node) => {
    const r = node.getBoundingClientRect();
    const axis = node.dataset.axis === "y" ? "height" : "width";
    return {
      group: node.dataset.group || "chart",
      value: Number(node.dataset.value),
      length: r[axis],
      opacity: seen(node),
    };
  });
  return { copy, marks };
})()"""


class Unverified(RuntimeError):
    """The check could not be performed, which is different from a failure."""


def find_browser(requested):
    if requested:
        found = shutil.which(requested)
        if not found:
            raise Unverified(f"Browser not found: {requested}")
        return found
    for name in BROWSER_NAMES:
        if shutil.which(name):
            return shutil.which(name)
    candidates = [Path(path) for path in BROWSER_PATHS]
    for variable in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        if os.environ.get(variable):
            candidates += [Path(os.environ[variable]) / path for path in WINDOWS_PATHS]
    for path in candidates:
        if path.is_file():
            return str(path)
    raise Unverified("No Chrome, Edge or Chromium found. Name one with --browser PATH")


class Browser:
    """One headless browser tab, driven over its local DevTools socket."""

    def __init__(self, executable):
        self.profile = tempfile.mkdtemp(prefix="ys-motion-")
        self.sock = None
        self.serial = 0
        self.errors = []
        command = [
            executable, "--headless", "--remote-debugging-port=0",
            f"--user-data-dir={self.profile}", "--no-first-run", "--no-default-browser-check",
            "--disable-extensions", "--hide-scrollbars", "--force-color-profile=srgb",
            # Repaint whole tiles. Partial repaints leave edges that depend on the frame before.
            "--disable-partial-raster",
            # The page must be complete on disk, so every host name is refused.
            "--host-resolver-rules=MAP * ~NOTFOUND",
        ]
        # Chromium refuses to start its sandbox as root, which is usual in containers.
        if hasattr(os, "geteuid") and os.geteuid() == 0:
            command.append("--no-sandbox")
        self.process = subprocess.Popen(
            [*command, "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        try:
            self.connect()
        except BaseException:
            self.close()
            raise

    def connect(self):
        port_file = Path(self.profile) / "DevToolsActivePort"
        deadline = time.monotonic() + 30
        while True:
            try:
                lines = port_file.read_text().splitlines()
            except OSError:  # not written yet, or still locked by the browser on Windows
                lines = []
            if len(lines) == 2:
                break
            if time.monotonic() > deadline or self.process.poll() is not None:
                raise Unverified("The browser did not start")
            time.sleep(0.05)
        port, path = int(lines[0]), lines[1]
        self.sock = socket.create_connection(("127.0.0.1", port), timeout=60)
        key = base64.b64encode(os.urandom(16)).decode()
        self.sock.sendall((
            f"GET {path} HTTP/1.1\r\nHost: 127.0.0.1:{port}\r\nUpgrade: websocket\r\n"
            f"Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n"
        ).encode())
        reply = b""
        while not reply.endswith(b"\r\n\r\n"):
            reply += self.read(1)
        if b" 101 " not in reply.split(b"\r\n", 1)[0]:
            raise Unverified("The browser refused the DevTools connection")
        self.session = None
        target = self.call("Target.createTarget", url="about:blank")["targetId"]
        self.session = self.call("Target.attachToTarget", targetId=target, flatten=True)["sessionId"]

    def read(self, size):
        data = bytearray()
        while len(data) < size:
            chunk = self.sock.recv(min(size - len(data), 1 << 20))
            if not chunk:
                raise Unverified("The browser closed the connection")
            data += chunk
        return bytes(data)

    def send(self, payload, opcode=1):
        size = len(payload)
        header = bytes([0x80 | opcode])
        if size < 126:
            header += bytes([0x80 | size])
        elif size < 65536:
            header += bytes([0x80 | 126]) + struct.pack(">H", size)
        else:
            header += bytes([0x80 | 127]) + struct.pack(">Q", size)
        mask = os.urandom(4)
        self.sock.sendall(header + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(payload)))

    def receive(self):
        message = b""
        while True:
            first, second = self.read(2)
            size = second & 127
            if size == 126:
                size = struct.unpack(">H", self.read(2))[0]
            elif size == 127:
                size = struct.unpack(">Q", self.read(8))[0]
            payload = self.read(size)
            opcode = first & 15
            if opcode == 9:
                self.send(payload, opcode=10)
            elif opcode == 8:
                raise Unverified("The browser closed the connection")
            elif opcode in (0, 1):
                message += payload
                if first & 0x80:
                    return json.loads(message)

    def call(self, method, **params):
        self.serial += 1
        request = {"id": self.serial, "method": method, "params": params}
        if self.session:
            request["sessionId"] = self.session
        self.send(json.dumps(request).encode())
        while True:
            message = self.receive()
            if message.get("id") == self.serial:
                if "error" in message:
                    raise RuntimeError(f"{method}: {message['error']['message']}")
                return message["result"]
            self.note(message)

    def note(self, message):
        params = message.get("params", {})
        if message.get("method") == "Runtime.exceptionThrown":
            details = params["exceptionDetails"]
            self.errors.append(details.get("exception", {}).get("description", details["text"]))
        elif message.get("method") == "Network.requestWillBeSent":
            url = params["request"]["url"]
            if not url.startswith(("file:", "data:", "blob:", "about:")):
                self.errors.append(f"The page asked the network for {url}")
        elif message.get("method") == "Network.loadingFailed":
            self.errors.append(f"A file did not load: {params['errorText']}")

    def evaluate(self, expression):
        result = self.call(
            "Runtime.evaluate", expression=expression, returnByValue=True, awaitPromise=True,
        )
        if "exceptionDetails" in result:
            details = result["exceptionDetails"]
            raise RuntimeError(details.get("exception", {}).get("description", details["text"]))
        return result["result"].get("value")

    def close(self):
        if self.sock:
            # Ask first, so the helper processes end too and the profile folder can be deleted.
            self.session = None
            try:
                self.call("Browser.close")
            except (OSError, RuntimeError):
                pass
            self.sock.close()
        else:
            self.process.terminate()
        try:
            self.process.wait(10)
        except subprocess.TimeoutExpired:
            self.process.kill()
            self.process.wait()
        shutil.rmtree(self.profile, ignore_errors=True)


class Page:
    def __init__(self, browser, path):
        self.browser = browser
        for domain in ("Page", "Runtime", "Network", "DOM", "CSS"):
            browser.call(f"{domain}.enable")
        # "#render" switches off the interactive preview.
        browser.call("Page.navigate", url=path.resolve().as_uri() + "#render")
        deadline = time.monotonic() + 30
        while browser.evaluate("document.readyState") != "complete":
            if time.monotonic() > deadline:
                raise Unverified("The page did not finish loading in 30 seconds")
            time.sleep(0.05)
        browser.evaluate("document.fonts.ready.then(() => true)")
        self.spec = browser.evaluate("window.motion ? window.motion.spec : null")
        if self.spec is None:
            reason = browser.errors[0] if browser.errors else "Motion.define was not called"
            raise ValueError(f"Not a motion page: {reason}")
        self.set_size(1)

    def set_size(self, scale):
        self.browser.call(
            "Emulation.setDeviceMetricsOverride", width=self.spec["width"],
            height=self.spec["height"], deviceScaleFactor=scale, mobile=False,
        )

    def seek(self, frame):
        self.browser.evaluate(f"void window.motion.seek({int(frame)})")

    def capture(self, frame):
        self.seek(frame)
        return base64.b64decode(self.browser.call("Page.captureScreenshot", format="png")["data"])

    def measure(self, frame):
        self.seek(frame)
        return self.browser.evaluate(MEASURE)

    def fonts(self):
        """Fonts the browser really used, which can differ from the ones the page asked for."""
        root = self.browser.call("DOM.getDocument")["root"]["nodeId"]
        nodes = self.browser.call(
            "DOM.querySelectorAll", nodeId=root, selector="[data-copy], [data-copy] *",
        )["nodeIds"]
        used = set()
        for node in nodes:
            for font in self.browser.call("CSS.getPlatformFontsForNode", nodeId=node)["fonts"]:
                used.add(font["familyName"])
        return sorted(used)


def limits_of(spec):
    given = spec.get("limits") or {}
    unknown = set(given) - set(LIMITS)
    if unknown:
        raise ValueError("Unknown limits: " + ", ".join(sorted(unknown)))
    return {**LIMITS, **given}


def readable(sample):
    return sample["opacity"] >= 0.95 and not sample["clipped"] and bool(sample["text"])


def longest_still_reading(samples, step, fps):
    """Longest run of seconds in which one piece of copy was solid, whole and not moving."""
    best = run = 0
    previous = None
    for sample in samples:
        solid = readable(sample)
        still = previous and all(abs(a - b) <= 1 for a, b in zip(sample["box"], previous["box"]))
        same = previous and sample["text"] == previous["text"]
        run = run + step if solid and still and same else 0
        best = max(best, run)
        previous = sample if solid else None
    return best / fps


def check_copy(page, limits):
    spec = page.spec
    width, height, frames, fps = (spec[key] for key in ("width", "height", "frames", "fps"))
    step = max(1, round(fps / 10))
    sampled = list(range(0, frames, step))
    if sampled[-1] != frames - 1:
        sampled.append(frames - 1)
    measured = [page.measure(frame)["copy"] for frame in sampled]
    if len({len(items) for items in measured}) > 1:
        raise ValueError("Keep every data-copy element in the page and change its opacity instead")

    margin_x, margin_y = width * limits["margin"], height * limits["margin"]
    smallest = min(width, height) * limits["min_type"]
    problems = []
    for index in range(len(measured[0])):
        samples = [items[index] for items in measured]
        # The most words this element ever shows decide how long it needs.
        words = max(len(sample["text"].split()) for sample in samples)
        name = samples[-1]["name"]
        needed = max(limits["min_read_seconds"], words / limits["words_per_second"])
        held = longest_still_reading(samples, step, fps)
        if held + step / fps < needed:
            problems.append(f'"{name}" is still and whole for {held:.1f} s and needs {needed:.1f} s')
        for frame, sample, following in zip(sampled, samples, [*samples[1:], None]):
            if not readable(sample):
                continue
            left, top, right, bottom = sample["box"]
            # Copy may travel through the edge. It may not rest there.
            outside = (left < margin_x - 1 or top < margin_y - 1
                       or right > width - margin_x + 1 or bottom > height - margin_y + 1)
            resting = following is None or all(
                abs(a - b) <= 1 for a, b in zip(sample["box"], following["box"]))
            if outside and resting:
                problems.append(f'"{name}" rests outside the safe margin at frame {frame}')
                break
            if sample["size"] < smallest:
                problems.append(f'"{name}" is {sample["size"]:.0f} px at frame {frame}, below {smallest:.0f} px')
                break

    for frame, items in zip(sampled, measured):
        solid = [item for item in items if readable(item)]
        for index, one in enumerate(solid):
            for other in solid[index + 1:]:
                overlap_x = min(one["box"][2], other["box"][2]) - max(one["box"][0], other["box"][0])
                overlap_y = min(one["box"][3], other["box"][3]) - max(one["box"][1], other["box"][1])
                # Line boxes touch before letters do, so allow a quarter of the smaller type.
                if overlap_x > 2 and overlap_y > 0.25 * min(one["size"], other["size"]):
                    problem = f'"{one["name"]}" and "{other["name"]}" overlap'
                    if not any(text.startswith(problem) for text in problems):
                        problems.append(f"{problem} at frame {frame}")
    return problems


def check_marks(page):
    """On the last frame, the length of a mark must follow its value from a zero baseline."""
    groups = {}
    for mark in page.measure(page.spec["frames"] - 1)["marks"]:
        if mark["opacity"] > 0:
            groups.setdefault(mark["group"], []).append(mark)
    problems = []
    for name, marks in groups.items():
        largest = max(marks, key=lambda mark: mark["value"])
        if largest["value"] <= 0:
            problems.append(f'Chart "{name}" needs a positive value')
            continue
        for mark in marks:
            expected = largest["length"] * mark["value"] / largest["value"]
            if mark["value"] < 0 or abs(mark["length"] - expected) > 1.5:
                problems.append(
                    f'Chart "{name}": {mark["value"]:g} is drawn {mark["length"]:.0f} px long, '
                    f'and {expected:.0f} px would match the data')
    return problems, sum(map(len, groups.values()))


def check_hold(page, limits):
    frames, hold = page.spec["frames"], limits["hold_frames"]
    if hold > frames:
        return [f"The hold of {hold} frames is longer than the shot"]
    last = hashlib.sha256(page.capture(frames - 1)).digest()
    # Stop at the first frame that differs, counting back from the end.
    for frame in range(frames - 2, frames - hold - 1, -1):
        if hashlib.sha256(page.capture(frame)).digest() != last:
            return [f"Frame {frame} still differs from the last one. The final {hold} frames must match"]
    return []


def check_repeatable(page):
    """Reach the same frames from both directions. State kept between frames shows up here."""
    frames = page.spec["frames"]
    chosen = sorted({frames // 4, frames // 2, 3 * frames // 4})
    forward = [page.capture(frame) for frame in chosen]
    page.seek(frames - 1)
    backward = [page.capture(frame) for frame in reversed(chosen)][::-1]
    return [
        f"Frame {frame} changes with the order of drawing. Build it from the frame number only"
        for frame, one, other in zip(chosen, forward, backward) if one != other
    ]


def run_checks(page):
    spec, checks = page.spec, []

    def add(name, problems, detail=None):
        check = {"check": name, "status": "FAIL" if problems else "PASS"}
        if problems:
            check["problems"] = problems
        if detail is not None:
            check["detail"] = detail
        checks.append(check)

    limits = limits_of(spec)
    add("copy is readable", check_copy(page, limits))
    problems, count = check_marks(page)
    if count:
        add("chart lengths match the data", problems, f"{count} marks")
    else:
        checks.append({"check": "chart lengths match the data", "status": "N/A", "detail": "no data-value marks"})
    add("final hold", check_hold(page, limits), f"{limits['hold_frames']} frames")
    add("frames repeat", check_repeatable(page))

    used = page.fonts()
    if spec.get("fonts"):
        replaced = [name for name in used if name not in spec["fonts"]]
        add("fonts", [f"{name} was used and is not in the approved fonts" for name in replaced], used)
    else:
        checks.append({
            "check": "fonts", "status": "UNVERIFIED",
            "detail": f"used {', '.join(used) or 'none'}. List the approved ones in fonts",
        })
    # Last, because an error can appear on any frame drawn above.
    add("page runs offline without errors", list(dict.fromkeys(page.browser.errors)))
    return checks


def frame_rate(fps):
    """Turn 23.976, 29.97 and 59.94 into the exact rates they stand for."""
    ntsc = Fraction(round(fps) * 1000, 1001)
    return ntsc if fps != round(fps) and abs(fps - ntsc) < 0.005 else Fraction(str(fps))


def encoder(output, fps, alpha):
    command = ["ffmpeg", "-nostdin", "-v", "error", "-n", "-f", "image2pipe", "-c:v", "png",
               "-framerate", str(frame_rate(fps)), "-i", "-"]
    if alpha:
        command += ["-vf", "scale=out_color_matrix=bt709:out_range=tv,setsar=1,format=yuva444p10le",
                    "-c:v", "prores_ks", "-profile:v", "4444", "-alpha_bits", "16"]
    else:
        command += ["-vf", "scale=out_color_matrix=bt709:out_range=tv,setsar=1,format=yuv420p",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-movflags", "+faststart"]
    return [*command, "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
            "-color_range", "tv", str(output)]


def render(page, output, first, last):
    alpha = output.suffix.lower() == ".mov"
    if alpha:
        page.browser.call("Emulation.setDefaultBackgroundColorOverride", color={"r": 0, "g": 0, "b": 0, "a": 0})
    process = subprocess.Popen(
        encoder(output, page.spec["fps"], alpha), stdin=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    try:
        for frame in range(first, last):
            process.stdin.write(page.capture(frame))
    except BrokenPipeError:
        pass  # FFmpeg stopped early. Its own message below says why.
    except BaseException:
        process.kill()
        process.communicate()
        output.unlink(missing_ok=True)
        raise
    _, message = process.communicate()
    if process.returncode:
        output.unlink(missing_ok=True)
        raise RuntimeError(message.decode(errors="replace").strip() or "FFmpeg failed")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("page", type=Path, help="HTML page that calls Motion.define")
    parser.add_argument("output", type=Path, nargs="?", help="new .png, .mp4 or .mov file")
    parser.add_argument("--height", type=int, help="output height, for example 720 for a preview")
    parser.add_argument("--frame", type=int, help="frame for a .png (default: the last one)")
    parser.add_argument("--range", nargs=2, type=int, metavar=("START", "END"), help="render [START, END) only")
    parser.add_argument("--draft", action="store_true", help="render even when a check fails")
    parser.add_argument("--report", type=Path, help="also save the printed JSON here")
    parser.add_argument("--browser", help="path or name of the browser to use")
    args = parser.parse_args()

    if not args.page.is_file():
        parser.error(f"Page not found: {args.page}")
    suffix = args.output.suffix.lower() if args.output else None
    if args.output:
        if suffix not in (".png", ".mp4", ".mov"):
            parser.error("Output must end in .png, .mp4 or .mov")
        if args.output.exists():
            parser.error(f"Output already exists: {args.output}")
        if suffix != ".png" and not shutil.which("ffmpeg"):
            raise Unverified("FFmpeg is not on PATH")

    browser = Browser(find_browser(args.browser))
    try:
        page = Page(browser, args.page)
        spec = page.spec
        first, last = args.range or (0, spec["frames"])
        if not 0 <= first < last <= spec["frames"]:
            parser.error(f"--range must stay inside 0 to {spec['frames']}")
        still = spec["frames"] - 1 if args.frame is None else args.frame
        if not 0 <= still < spec["frames"]:
            parser.error(f"--frame must be 0 to {spec['frames'] - 1}")
        height = args.height or spec["height"]
        width = spec["width"] * height / spec["height"]
        if height < 2 or height % 2 or abs(width - round(width)) > 0.01 or round(width) % 2:
            parser.error("--height must give an even whole width and height")

        report = {"page": args.page.name, "width": round(width), "height": height,
                  "fps": spec["fps"], "frames": spec["frames"]}
        # A single frame is a look check, so it skips the timing checks.
        if suffix != ".png":
            report["checks"] = run_checks(page)
        statuses = {check["status"] for check in report.get("checks", [])}
        failed = "FAIL" in statuses
        if args.output and (not failed or args.draft):
            page.set_size(height / spec["height"])
            if suffix == ".png":
                args.output.write_bytes(page.capture(still))
            else:
                render(page, args.output, first, last)
            report["output"] = args.output.name
        elif args.output:
            report["output"] = None
            report["note"] = "Not rendered because a check failed. --draft renders anyway"
    finally:
        browser.close()

    if "checks" not in report:
        report["status"] = "NOT CHECKED"
    else:
        report["status"] = "FAIL" if failed else "UNVERIFIED" if "UNVERIFIED" in statuses else "PASS"
    text = json.dumps(report, indent=2, ensure_ascii=False)
    print(text)
    if args.report:
        args.report.write_text(text + "\n", encoding="utf-8")
    return {"PASS": 0, "NOT CHECKED": 0, "FAIL": 1, "UNVERIFIED": 2}[report["status"]]


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ValueError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
    except (Unverified, RuntimeError, OSError) as error:
        print(error, file=sys.stderr)
        sys.exit(2)
