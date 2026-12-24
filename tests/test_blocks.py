"""The shared building blocks of the alternative day videos (ART-PROJECT
4.2): colour emoji (ocwart/emoji.py), the flicker shot, the chat card, the
concept modules and the day-script variants. The ffmpeg tests render a few
frames only; no network.

    /usr/bin/python3 -m unittest tests.test_blocks
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from ocwart import cli, core, emoji as E, render as R  # noqa: E402

NAMED = "😐😳😬🥹😌😎😴💭🔌🚲❓🔁✅🫂🍌🐘🍏🪟🔋💤👀📞📶❌🎉💥🧹🫀🔥🚀😅🤔⚡"


def pixel(video: Path, t: float, x: int, y: int) -> tuple[int, int, int]:
    """The RGB colour of one pixel of a video's frame at `t` s."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t}", "-i", str(video), "-frames:v", "1",
                          "-vf", f"crop=2:2:{x}:{y},format=rgb24", "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1"],
                         capture_output=True, check=True).stdout
    return raw[0], raw[1], raw[2]


class Tmp(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.saved = (core.HIST, core.DAYS)
        core.set_history(self.tmp / "build-history")
        core.DAYS = self.tmp / "days"
        core.DAYS.mkdir()

    def tearDown(self):
        core.set_history(self.saved[0])
        core.DAYS = self.saved[1]
        subprocess.run(["rm", "-rf", str(self.tmp)])


class EmojiTest(Tmp):
    def test_every_named_emoji_is_pinned_and_present(self):
        chars = [c for c in NAMED] + ["🛣️"]
        for ch in chars:
            e = E.lookup(ch)
            p = E.DIR / e["file"]
            self.assertTrue(p.is_file(), ch)
            self.assertEqual(E._sha(p.read_bytes()), e["sha256"], ch)
        self.assertTrue((E.DIR / "LICENSE").is_file())
        self.assertRegex(E.manifest()["commit"], r"^[0-9a-f]{40}$")

    def test_file_names_and_lookup(self):
        self.assertEqual(E.file_name("😐"), "emoji_u1f610.svg")
        self.assertEqual(E.file_name("🛣️"), "emoji_u1f6e3.svg")  # without U+FE0F
        self.assertEqual(E.lookup("neutral")["char"], "😐")
        self.assertEqual(E.lookup("🛣")["name"], "motorway")
        with self.assertRaises(KeyError):
            E.lookup("🦄")

    def test_overlay_checks_its_numbers(self):
        with self.assertRaises(ValueError):
            E.Overlay("😐", 10, 10, 64, 2.0, 1.0)
        with self.assertRaises(KeyError):
            E.Overlay("🦄", 10, 10, 64, 0.0, 1.0)
        o = E.Overlay("🎉", 960, 400, 200, 1.0, 3.0, fade_in=0.2, fade_out=0.3, pop=0.25)
        self.assertIn("fade=t=in:st=1.000:d=0.200:alpha=1", o.chain())
        self.assertIn("fade=t=out:st=2.700:d=0.300:alpha=1", o.chain())
        self.assertIn("eval=frame", o.chain())
        self.assertIn("between(t,1.000,3.000)", o.place())

    def test_graph_one_movie_source_per_picture_split_for_repeats(self):
        ovs = [E.Overlay("😐", 100, 100, 64, 0, 1), E.Overlay("😐", 300, 100, 64, 1, 2),
               E.Overlay("🎉", 500, 100, 64, 0, 2)]
        with mock.patch.object(E, "png", lambda ch, size=256: Path(f"/x/{ch}-{size}.png")):
            inputs, filt, last = E.graph(ovs, "[base]", 5)
        # No `-loop 1 -i` inputs: ffmpeg queued their frames far ahead of the
        # video and the day's final join ran out of memory.
        self.assertEqual(inputs, [])
        sources = [f for f in filt if f.startswith("movie=")]
        self.assertEqual(len(sources), 2)
        self.assertTrue(sources[0].endswith(",split=2[e0s0][e0s1]"), sources[0])
        self.assertTrue(sources[1].endswith("[e1s0]"), sources[1])
        self.assertEqual(last, "[ev2]")
        self.assertTrue(filt[-1].startswith("[ev1][eo2]overlay="))
        self.assertEqual(E.graph([], "[base]", 5), ([], [], "[base]"))

    def test_png_and_apply_draw_a_colour_emoji(self):
        p = E.png("😐", 64)
        self.assertEqual(p.parent, core.WORK / "emoji" / "64")
        info = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height,pix_fmt",
                               "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout.strip()
        self.assertEqual(info, "64,64,rgba")
        src = self.tmp / "black.mp4"
        core.ffmpeg("-f", "lavfi", "-i", f"color=c=black:s={core.W}x{core.H}:r={core.FPS}", "-t", "1",
                    "-pix_fmt", "yuv420p", src)
        out = self.tmp / "with-emoji.mp4"
        E.apply(src, [E.Overlay("😐", 400, 300, 200, 0.5, 1.0)], out)
        self.assertEqual(pixel(out, 0.2, 400, 300), pixel(src, 0.2, 400, 300))
        r, g, b = pixel(out, 0.8, 400, 300)
        self.assertGreater(r, 180)  # the yellow face
        self.assertGreater(g, 140)
        self.assertLess(b, 120)


class PastedLogTest(unittest.TestCase):
    def test_a_pasted_page_log_is_cut_from_a_prompt(self):
        from ocwart.prompts import prompt_text
        raw = ("No picture. Here is the log.page log: Open Cycling World – started 2026-12-10T21:42:38Z\n"
               "user agent: Mozilla/5.0 (a headset)\n+ 0.1 P frame 1")
        self.assertEqual(prompt_text(raw), "No picture. Here is the log.[pasted page log left out]")
        self.assertEqual(prompt_text("open the page log"), "open the page log")


class FlickerChatTest(Tmp):
    def test_flicker_swaps_on_the_beat(self):
        day = "2026-12-07"
        (core.HIST / day).mkdir(parents=True)
        red, blue = core.HIST / day / "000001-red.png", core.HIST / day / "000002-blue.png"
        core.ffmpeg("-f", "lavfi", "-i", "color=c=red:s=320x180", "-frames:v", "1", red)
        core.ffmpeg("-f", "lavfi", "-i", "color=c=blue:s=320x180", "-frames:v", "1", blue)
        out = self.tmp / "flicker.mp4"
        # Starts 0.25 s after a beat of 0.5 s: red until 0.25, then blue, red, …
        R.flicker([red, blue], 1.2, out, day, period=0.5, at=0.25, zoom=0.0)
        self.assertAlmostEqual(core.probe_duration(out), 1.2, delta=0.05)
        for t, want in ((0.1, "r"), (0.45, "b"), (0.9, "r")):
            rgb = pixel(out, t, 960, 540)
            self.assertEqual("r" if rgb[0] > rgb[2] else "b", want, (t, rgb))

    def test_chat_layout(self):
        lines = [["YOU", "is the junction done?"], ["CLAUDE", "Yes – " + "all the lanes. " * 12, "✅"],
                 ["you", "ship it"]]
        b = R.chat_layout(lines, 6.0, start=10.0)
        self.assertEqual([x["left"] for x in b], [True, False, True])
        self.assertEqual([x["emoji"] for x in b], [None, "✅", None])
        self.assertTrue(all(b[i]["t"] < b[i + 1]["t"] for i in range(2)))
        self.assertTrue(all(b[i]["y"] < b[i + 1]["y"] for i in range(2)))
        self.assertGreaterEqual(b[0]["t"], 10.0)
        self.assertLess(b[-1]["t"], 10.0 + 6.0 * 0.7)
        self.assertLessEqual(b[1]["text"].count("\\N"), 2)  # at most three lines
        self.assertTrue(b[1]["text"].endswith("…"))

    def test_chat_subs_add_bubbles_pops_and_emoji(self):
        ctx = R.Ctx(day="2026-12-07", variant="a", sc={}, j={"number": 27}, work=self.tmp, out=self.tmp / "o.mp4")
        R.chat_subs(ctx, [["YOU", "hello"], ["CLAUDE", "hi", "🎉"]], 20.0, 5.0)
        self.assertEqual(sum("Prompt," in line for line in ctx.sub.lines), 2)
        self.assertEqual(sum("PromptWho," in line for line in ctx.sub.lines), 2)
        self.assertEqual([k for _, k in ctx.sfx], ["note", "note"])
        self.assertEqual([o.emoji for o in ctx.emoji], ["🎉"])
        self.assertTrue(any("\\an9" in line and "CLAUDE" in line for line in ctx.sub.lines))

    def test_shot_emoji_forms(self):
        o = R.shot_emoji(["🔌", 100, 200, 120], 30.0, 4.0)
        self.assertEqual((o.start, o.end, o.size), (30.0, 34.0, 120))
        o = R.shot_emoji({"char": "💥", "x": 1, "y": 2, "from": 1.0, "to": 2.0, "pop": 0.2}, 30.0, 4.0)
        self.assertEqual((o.start, o.end, o.pop, o.size), (31.0, 32.0, 0.2, 160))


class VariantConceptTest(Tmp):
    def test_split_variant(self):
        self.assertEqual(R.split_variant("2026-12-07"), ("2026-12-07", None))
        self.assertEqual(R.split_variant("2026-12-07-a"), ("2026-12-07", "a"))
        self.assertEqual(R.split_variant("2026-12-07-quiz_2"), ("2026-12-07", "quiz_2"))
        for bad in ("2026-12-7", "2026-12-07-", "2026-12-07-A", "2026-12-07-../x"):
            with self.assertRaises(SystemExit):
                R.split_variant(bad)

    def test_variant_paths_never_touch_the_regular_outputs(self):
        regular = R.video_path("2026-12-07", 27)
        variant = R.video_path("2026-12-07", 27, "a")
        self.assertEqual(regular, core.OUT / "ocw-diary-day-27-2026-12-07.mp4")
        self.assertEqual(variant, core.OUT / "variants" / "ocw-diary-day-27-2026-12-07-a.mp4")
        variant.parent.mkdir(parents=True)
        variant.write_bytes(b"x")
        # Not chained into the diary, not the gallery's or README's day video.
        self.assertEqual(list(core.OUT.glob("ocw-diary-day-*.mp4")), [])
        self.assertEqual(list(core.OUT.glob("*.mp4")), [])
        self.assertEqual(R.script_path("2026-12-07", "a"), core.DAYS / "2026-12-07-a.toml")
        (core.DAYS / "2026-12-07-a.toml").write_text('hero = "x"\n')
        with mock.patch.object(core, "DAYS", core.DAYS):
            self.assertEqual(core.days_with_scripts(), [])  # a variant is not a day
        with self.assertRaises(SystemExit):
            R.load_script("2026-12-07", "b")
        self.assertEqual(R.load_script("2026-12-07", "a"), {"hero": "x"})

    def test_a_variant_reads_the_written_journal(self):
        (core.HIST / "2026-12-07").mkdir(parents=True)
        (core.HIST / "2026-12-07" / "journal.json").write_text(json.dumps({"number": 27}))
        with mock.patch.object(R, "journal", side_effect=AssertionError("journal written")):
            self.assertEqual(R.journal_for("2026-12-07", "a"), {"number": 27})

    def test_cli_takes_variants_for_render_only(self):
        _, a = cli.parse(["render", "2026-12-07-a", "2026-12-07"])
        self.assertEqual(a.days, ["2026-12-07-a", "2026-12-07"])
        with self.assertRaises(SystemExit), mock.patch("sys.stderr"):
            cli.parse(["journal", "2026-12-07-a"])
        _, a = cli.parse(["emoji", "fetch"])
        self.assertEqual(a.action, "fetch")

    def fake_concept(self, **hooks) -> str:
        name = "testconcept_" + str(id(hooks))
        mod = types.ModuleType(f"ocwart.concepts.{name}")
        for k, v in hooks.items():
            setattr(mod, k, v)
        sys.modules[f"ocwart.concepts.{name}"] = mod
        self.addCleanup(sys.modules.pop, f"ocwart.concepts.{name}", None)
        return name

    def test_concept_module_and_its_hooks(self):
        self.assertIsNone(R.concept({}))
        with self.assertRaises(SystemExit):
            R.concept({"concept": "../evil"})
        seen = []
        name = self.fake_concept(setup=lambda ctx: seen.append(("setup", ctx.variant)),
                                 render=lambda ctx: seen.append(("render", ctx.out.name)) or ctx.out)
        (core.DAYS / "2026-12-07-t.toml").write_text(f'concept = "{name}"\nbpm = 120\n')
        (core.HIST / "2026-12-07").mkdir(parents=True)
        (core.HIST / "2026-12-07" / "journal.json").write_text(json.dumps({"number": 27}))
        out = R.render("2026-12-07", "t")
        self.assertEqual(out, core.OUT / "variants" / "ocw-diary-day-27-2026-12-07-t.mp4")
        self.assertEqual(seen, [("setup", "t"), ("render", out.name)])
        self.assertTrue((core.WORK / "2026-12-07" / "render-t").is_dir())

    def test_concept_shot_kinds_get_the_beat_and_the_start(self):
        got = []
        name = self.fake_concept(SHOTS={"quiz_card": lambda ctx, shot, secs, out, at: got.append(
            (shot["q"], secs, at, ctx.beat))})
        ctx = R.Ctx(day="2026-12-07", variant="b", sc={"concept": name, "bpm": 120}, j={"number": 27},
                    work=self.tmp, out=self.tmp / "o.mp4", module=R.concept({"concept": name}))
        ctx.segs = [(Path("a"), 6.5, "intro"), (Path("b"), 10.0, "drive")]
        R.render_shot(ctx, {"kind": "quiz_card", "q": "Q1"}, 4.0, self.tmp / "s.mp4", ctx.at())
        self.assertEqual(got, [("Q1", 4.0, 15.5, 0.5)])
        with self.assertRaises(SystemExit):
            R.render_shot(ctx, {"kind": "nope"}, 1.0, self.tmp / "s.mp4", 0.0)

    def test_timeline_and_hard_cuts(self):
        ctx = R.Ctx(day="2026-12-07", variant=None, sc={}, j={"number": 27}, work=self.tmp,
                    out=self.tmp / "o.mp4", xf=0.0)
        ctx.segs = [(Path("a"), 2.0, "intro"), (Path("b"), 3.0, "groove")]
        self.assertEqual(ctx.timeline(), 5.0)
        self.assertEqual(ctx.starts, [0.0, 2.0])


if __name__ == "__main__":
    unittest.main()
