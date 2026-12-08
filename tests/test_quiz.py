"""The quiz show concept (ART-PROJECT 4.2, ocwart/concepts/quiz.py): its pure
parts – the board's option states, the flicker's labels on the beat grid,
the shapes, the stingers – and day 27's variant B script. No ffmpeg.

    /usr/bin/python3 -m unittest tests.test_quiz
"""

from __future__ import annotations

import sys
import tomllib
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from ocwart import render as R  # noqa: E402
from ocwart.concepts import quiz as Q  # noqa: E402

SCRIPT = HERE.parent / "days" / "2026-12-07-b.toml"


class States(unittest.TestCase):
    def test_answer_locks_then_flashes_then_stays_right(self):
        st = Q.option_states(3, 10.0, lock=5.0, right=6.0, answer=1)
        self.assertEqual(st[0], [(0.0, 10.0, "idle")])
        self.assertEqual(st[2], [(0.0, 10.0, "idle")])
        a = st[1]
        self.assertEqual(a[0], (0.0, 5.0, "idle"))
        self.assertEqual(a[1], (5.0, 6.0, "locked"))
        self.assertEqual(a[2][2], "right")
        self.assertEqual(a[-1][1], 10.0)
        self.assertEqual(a[-1][2], "right")
        # Contiguous, no gaps.
        for (x0, x1, _), (y0, _, _) in zip(a, a[1:]):
            self.assertAlmostEqual(x1, y0)

    def test_joker_strikes_one(self):
        st = Q.option_states(3, 10.0, 5.0, 6.0, 2, struck=0, strike_at=3.0)
        self.assertEqual(st[0], [(0.0, 3.0, "idle"), (3.0, 10.0, "struck")])
        self.assertEqual(st[1], [(0.0, 10.0, "idle")])


class Flicker(unittest.TestCase):
    def test_labels_follow_render_flicker(self):
        # The same grid as render.flicker: the first picture holds until the
        # next beat after `at`, then each picture one period.
        at, secs, period = 12.3, 4.0, 0.6
        t = Q.flicker_times(at, secs, period)
        self.assertEqual(t[0][2], 0)
        self.assertAlmostEqual(t[0][1], period - (at % period))
        self.assertAlmostEqual(t[-1][1], secs)
        self.assertEqual([k for _, _, k in t[:4]], [0, 1, 0, 1])
        for a, b, _ in t[1:-1]:
            self.assertAlmostEqual(b - a, period)

    def test_on_the_beat_starts_a_whole_period(self):
        t = Q.flicker_times(1.2, 2.0, 0.6)
        self.assertAlmostEqual(t[0][1], 0.6)


class Shapes(unittest.TestCase):
    def test_hexagon_inside_its_box(self):
        p = Q.hexagon(100, 200, 800, 80)
        nums = [float(x) for x in p.replace("m", " ").replace("l", " ").split()]
        xs, ys = nums[0::2], nums[1::2]
        self.assertEqual((min(xs), max(xs), min(ys), max(ys)), (100, 900, 200, 280))

    def test_colour_is_bgr(self):
        self.assertEqual(Q.c("FF1472"), "&H7214FF&")

    def test_wrap(self):
        self.assertEqual(Q.wrap("a bb ccc dddd", 6), ["a bb", "ccc", "dddd"])


class Stings(unittest.TestCase):
    def test_stingers_are_deterministic_and_leave_headroom(self):
        for f in (Q.sting_tada, Q.sting_buzzer, Q.sting_drumroll, Q.sting_lockin, Q.sting_zap):
            a, b = f(), f()
            self.assertEqual(a, b, f.__name__)
            self.assertGreater(len(a), 1000, f.__name__)
            self.assertLess(max(abs(x) for x in a), 0.6, f.__name__)
            self.assertGreater(max(abs(x) for x in a), 0.05, f.__name__)

    def test_tada_follows_the_key(self):
        self.assertAlmostEqual(Q._tone_freq("A") / Q._tone_freq("C"), 2 ** (9 / 12))


class Journal(unittest.TestCase):
    def test_contestant_lines(self):
        j = {"builds": {"machines": {"marge": {"runs": 127, "seconds": 114823.4}},
                        "online": {"marge": 0.99, "leela": 0.0, "Weela": 0.71}}}
        self.assertEqual(Q.journal_stats(j, "marge"), "127 RUNS · 31.9 H")
        self.assertEqual(Q.journal_stats(j, "leela"), "OFFLINE ALL DAY")
        j["builds"]["machines"]["Weela"] = {"runs": 5, "seconds": 10786.3}
        self.assertEqual(Q.journal_stats(j, "Weela"), "5 RUNS · 3.0 H\nONLINE 71 %")


class Script(unittest.TestCase):
    """Day 27's variant B (days/2026-12-07-b.toml)."""

    def setUp(self):
        self.sc = tomllib.loads(SCRIPT.read_text())

    def test_questions_are_short_and_answers_are_options(self):
        for r in self.sc["round"]:
            if "q" in r:
                self.assertLessEqual(len(r["q"]), 60, r["q"])
            if r["kind"] == "question":
                self.assertIn(r["answer"], range(len(r["options"])))
                self.assertIn(r["proposal"], range(len(r["options"])))
                self.assertTrue(r["reply"][1], "the answer is the user's reply")

    def test_shot_files_exist(self):
        day = "2026-12-07"
        if not (R.C.HIST / day).is_dir():
            self.skipTest("no archive of day 27 here")
        files = []
        for r in self.sc["round"]:
            files += r.get("flicker", [])
            files += [r[k] for k in ("confetti",) if k in r]
            for rv in r.get("reveal", []):
                files += rv.get("fifty", []) + ([rv["file"]] if "file" in rv else [])
            files += [it["file"] for it in r.get("items", [])]
        self.assertGreater(len(files), 8)
        for f in files:
            self.assertTrue(R.media_path(day, f).is_file(), f)


if __name__ == "__main__":
    unittest.main()
