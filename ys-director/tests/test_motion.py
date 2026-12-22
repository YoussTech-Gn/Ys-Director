"""Motion pages checked and rendered in a real local browser. Skipped when there is none."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from test_tools import ROOT, call

sys.path.insert(0, str(ROOT / "scripts"))
import render_motion

STARTERS = ROOT / "assets" / "motion"

try:
    BROWSER = render_motion.find_browser(None)
except render_motion.Unverified:
    BROWSER = None

# A small correct page. Each test breaks one thing in it.
BODY = '<p id="a" data-copy="line" style="left:40px;top:40px">Two words</p>'
DRAW = "document.getElementById('a').style.opacity = track(frame, [0, 4], ease.linear);"


class FrameRates(unittest.TestCase):
    def test_broadcast_rates_become_exact(self):
        for given, exact in [(24, "24"), (23.976, "24000/1001"), (29.97, "30000/1001"), (12.5, "25/2")]:
            self.assertEqual(str(render_motion.frame_rate(given)), exact)


@unittest.skipUnless(BROWSER, "No Chrome, Edge or Chromium")
class MotionTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.files = Path(temporary.name)
        shutil.copy(STARTERS / "motion.js", self.files)

    def page(self, body=BODY, draw=DRAW, extra=""):
        path = self.files / "page.html"
        path.write_text(f"""<!doctype html><meta charset="utf-8">
<style>body {{ margin: 0 }} #stage {{ position: relative; overflow: hidden }}
#stage > * {{ position: absolute; margin: 0; font: 20px/1 sans-serif; white-space: nowrap }}</style>
<div id="stage">{body}</div><script src="motion.js"></script>
<script>const {{ ease, track }} = Motion;
Motion.define({{ width: 320, height: 180, fps: 24, frames: 48, {extra} draw(frame) {{ {draw} }} }});</script>""",
                        encoding="utf-8")
        return path

    def checks(self, page, code):
        result = call("render_motion.py", page)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return {check["check"]: check for check in json.loads(result.stdout)["checks"]}

    def assertProblem(self, page, check, words):
        found = self.checks(page, 1)[check]
        self.assertEqual(found["status"], "FAIL")
        self.assertIn(words, " ".join(found["problems"]))

    def test_starters_have_no_failure(self):
        for name in ("title", "chart", "map"):
            with self.subTest(name):
                # Unverified, not passed: nobody has approved the fonts yet.
                checks = self.checks(STARTERS / f"{name}.html", 2)
                self.assertEqual(checks["fonts"]["status"], "UNVERIFIED")

    def test_font_that_was_not_approved_fails(self):
        self.assertProblem(self.page(extra='fonts: ["No Such Font"],'), "fonts", "not in the approved fonts")

    def test_copy_problems(self):
        second = '<p data-copy="other" style="left:60px;top:44px">Too close</p>'
        late = "document.getElementById('a').style.opacity = frame > 40 ? 1 : 0;"
        self.assertProblem(self.page(draw=late), "copy is readable", "still and whole")
        self.assertProblem(self.page(BODY + second), "copy is readable", "overlap")
        self.assertProblem(self.page(BODY.replace("left:40px", "left:2px")), "copy is readable", "safe margin")
        self.assertProblem(self.page(BODY.replace("top:40px", "top:40px;font-size:3px")), "copy is readable", "below 4 px")
        cut = BODY.replace("top:40px", "top:40px;width:30px;overflow:hidden")
        self.assertProblem(self.page(cut), "copy is readable", "still and whole")

    def test_bar_must_match_its_value(self):
        bars = ('<div data-value="10" style="left:40px;top:90px;width:200px;height:9px;background:#000"></div>'
                '<div data-value="5" style="left:40px;top:110px;width:{}px;height:9px;background:#000"></div>')
        self.assertProblem(self.page(BODY + bars.format(150)), "chart lengths match the data", "100 px would match")
        checks = self.checks(self.page(BODY + bars.format(100)), 2)
        self.assertEqual(checks["chart lengths match the data"]["status"], "PASS")

    def test_movement_in_the_hold_fails(self):
        moving = DRAW + "document.getElementById('a').style.top = `${40 + frame}px`;"
        self.assertProblem(self.page(draw=moving), "final hold", "still differs")

    def test_picture_that_depends_on_earlier_frames_fails(self):
        stateful = "window.n = (window.n || 0) + 1; document.getElementById('a').style.left = `${40 + window.n % 50}px`;"
        self.assertProblem(self.page(draw=stateful), "frames repeat", "order of drawing")

    def test_network_and_script_errors_fail(self):
        remote = BODY + '<img src="https://example.com/logo.png" alt="">'
        self.assertProblem(self.page(remote), "page runs offline without errors", "https://example.com/logo.png")
        broken = self.files / "broken.html"
        broken.write_text('<div id="stage"></div>', encoding="utf-8")
        result = call("render_motion.py", broken)
        self.assertEqual(result.returncode, 1)
        self.assertIn("Motion.define was not called", result.stderr)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg unavailable")
    def test_master_meets_a_delivery_profile(self):
        video, profile = self.files / "out.mp4", self.files / "profile.json"
        result = call("render_motion.py", self.page(), video, "--height", 360)
        self.assertEqual(result.returncode, 2, result.stderr)
        profile.write_text(json.dumps({
            "width": 640, "height": 360, "fps": "24", "frame_rate_mode": "cfr", "duration": 2,
            "video_codec": "h264", "pix_fmt": "yuv420p", "color_space": "bt709", "color_primaries": "bt709",
            "color_transfer": "bt709", "color_range": "tv", "sample_aspect_ratio": "1:1", "audio_stream_count": 0,
        }))
        checked = call("qc_media.py", video, "--profile", profile)
        self.assertEqual(checked.returncode, 0, checked.stdout + checked.stderr)
        before = video.read_bytes()
        self.assertNotEqual(call("render_motion.py", self.page(), video).returncode, 0)
        self.assertEqual(video.read_bytes(), before)

    @unittest.skipUnless(shutil.which("ffmpeg"), "FFmpeg unavailable")
    def test_mov_keeps_a_transparent_background(self):
        video = self.files / "title.mov"
        call("render_motion.py", self.page(), video, "--range", 40, 42)
        alpha = subprocess.run(
            ["ffmpeg", "-v", "error", "-i", str(video), "-frames:v", "1", "-vf", "alphaextract,format=gray",
             "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
        self.assertEqual(len(alpha), 320 * 180)
        self.assertLessEqual(alpha[0], 1)
        self.assertGreater(max(alpha), 240)

    def test_failed_check_blocks_the_render_unless_draft(self):
        page, video = self.page(BODY.replace("left:40px", "left:2px")), self.files / "out.mp4"
        self.assertEqual(call("render_motion.py", page, video).returncode, 1)
        self.assertFalse(video.exists())
        if shutil.which("ffmpeg"):
            self.assertEqual(call("render_motion.py", page, video, "--draft").returncode, 1)
            self.assertTrue(video.exists())


if __name__ == "__main__":
    unittest.main()
