"""The "Diff Rave" concept (ART-PROJECT 4.2, day 27 variant C): the plan from
the day's data, the flash-rate cap and the music's determinism.

    /usr/bin/python3 -m unittest tests.test_diffrave
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from ocwart import music  # noqa: E402
from ocwart.concepts import diffrave as D  # noqa: E402

DAY = "2026-12-07"
SC = {
    "bpm": 128,
    "diffrave": {"drop_at": "19:32:21", "heart_at": "20:42:12", "return_at": "22:51:23",
                 "finale_at": "23:17:07",
                 "chat": [["20:42:12", "the kiosk loses the trainer", "🔌"], ["20:46:20", "pedaling now", ""],
                          ["21:03:57", "now?", ""], ["22:51:23", "it worked", ""]]},
}


def run(t: str, machine: str, seconds: float, exit_: int = 0) -> dict:
    return {"start": f"{DAY}T{t}+01:00", "seconds": seconds, "machine": machine, "exit": exit_}


def journal() -> dict:
    return {
        "number": 27,
        "commits": [{"time": "00:02:30", "sha": "aaaa0001", "subject": "First change", "merge": False},
                    {"time": "12:00:00", "sha": "aaaa0002", "subject": "Second change", "merge": False}],
        "prompts": [{"time": "05:00:00", "text": "Ada Rider asks a question"},
                    {"time": "23:17:07", "text": "one outline per place"}],
        "incidents": {"auto": [
            {"time": "00:34:40", "kind": "janitor-delete", "machine": "marge",
             "text": "janitor delete OCW-worktree-agent-x/target (73.2 GB)"},
            {"time": "00:36:37", "kind": "janitor-delete", "machine": "Win11Builder",
             "text": "janitor delete OCW-worktree-agent-x/target (21.7 GB)"},
            {"time": "02:00:00", "kind": "machine-offline", "machine": "leela", "text": "leela unreachable"},
        ]},
    }


def runs() -> list[dict]:
    out = [run("00:09:48", "macos", 6, 1), run("00:28:43", "marge", 19, 1), run("00:28:44", "macos", 30, 1),
           run("01:01:35", "Win11Builder", 3807, 101), run("06:27:15", "Weela", 3643, 255),
           run("20:49:01", "marge", 171, 101), run("23:36:30", "marge", 11, 1)]
    # A burst of failures, one a minute for an hour: the cap must hold.
    out += [run(f"03:{m:02d}:00", "marge", 20, 1) for m in range(60)]
    out += [run(f"{h:02d}:15:00", "marge", 600) for h in range(1, 20)]
    return out


class Plan(unittest.TestCase):
    def setUp(self):
        self.plan = D.make_plan(DAY, SC, journal(), runs())

    def test_counts_and_sections(self):
        p = self.plan
        self.assertEqual(p.counts["runs"], len(runs()))
        self.assertEqual(p.counts["commits"], 2)
        self.assertEqual(p.counts["failed"], 67)
        self.assertAlmostEqual(p.counts["gb"], 94.9, places=3)
        self.assertEqual([n for n, _, _ in p.sections], [n for n, _ in D.SECTIONS])
        self.assertTrue(90 <= p.total <= 180, p.total)

    def test_first_kick_on_the_first_commit(self):
        p = self.plan
        self.assertAlmostEqual(p.vt(D.hms("00:02:30")), p.sec("seq1")[0])
        self.assertAlmostEqual(p.sec("seq1")[0] % p.bar, 0.0)

    def test_mapping_is_monotone_and_sections_hold_their_anchors(self):
        p = self.plan
        ts = [p.vt(s) for s in range(0, 86400, 60)]
        self.assertEqual(ts, sorted(ts))
        self.assertAlmostEqual(p.vt(D.hms("20:42:12")), p.sec("heart")[0])
        self.assertAlmostEqual(p.vt(D.hms("22:51:23")), p.sec("return")[0])
        self.assertAlmostEqual(p.vt(D.hms("23:17:07")), p.sec("finale")[0])
        # The drop freezes the day: nothing of the day maps inside it.
        d0, d1 = p.sec("drop")
        self.assertFalse(any(d0 < t < d1 for t in ts))
        # The chat lines of the heart land on bars, in order.
        heart = [c[0] for c in p.chat if p.sec("heart")[0] <= c[0] < p.sec("return")[0]]
        self.assertEqual(heart, sorted(heart))
        for t in heart:
            self.assertAlmostEqual(t / p.bar, round(t / p.bar))

    def test_flash_rate_cap(self):
        p = self.plan
        fl = p.flashes()
        self.assertTrue(fl)
        self.assertLessEqual(D.max_flashes_per_window(fl), D.FLASH_MAX)
        for t in fl:  # every flash on a beat
            self.assertAlmostEqual(t / p.beat, round(t / p.beat), places=6)

    def test_cap_flashes(self):
        dense = [i * 0.05 for i in range(200)]  # 20 a second
        kept = D.cap_flashes(dense)
        self.assertLessEqual(D.max_flashes_per_window(kept), 3)
        self.assertLessEqual(D.max_flashes_per_window(kept, 2.0), 6)
        self.assertGreater(len(kept), 20)
        self.assertEqual(D.cap_flashes([0.0, 0.5, 2.0]), [0.0, 0.5, 2.0])

    def test_glitch_filter_bursts_are_capped(self):
        p = self.plan
        f = D.glitch_filter(p, 0, p.total, 0)
        self.assertIn("rgbashift", f)
        self.assertIn("noise", f)
        starts = [float(x.split(",")[1]) for x in f.split("noise=")[1].split("between(t")[1:]]
        self.assertLessEqual(D.max_flashes_per_window(starts), D.FLASH_MAX)

    def test_deterministic(self):
        a = D.make_plan(DAY, SC, journal(), runs())
        b = D.make_plan(DAY, SC, journal(), list(reversed(runs())))
        self.assertEqual(a, b)


class Music(unittest.TestCase):
    def test_score_is_deterministic_and_does_not_clip(self):
        plan = D.make_plan(DAY, SC, journal(), runs())
        upto = plan.sec("seq1")[0] + 4 * plan.bar
        a = D.score(plan, upto=upto)
        b = D.score(plan, upto=upto)
        self.assertEqual(len(a), round(upto * music.RATE))
        self.assertEqual(a.tobytes(), b.tobytes())
        st = music.stats(a)
        self.assertLessEqual(st["peak_db"], -2.0)
        self.assertGreater(st["rms_db"], -30)


if __name__ == "__main__":
    unittest.main()
