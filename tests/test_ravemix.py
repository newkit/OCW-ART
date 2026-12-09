"""The concept "Punta's Big Night" (ocwart/concepts/ravemix.py; ART-PROJECT
4.2, day 27 variant D, the mix of A, B and C): the plan on the mix's grid,
the flash-rate cap, the beat-grid boards, the music's determinism and
headroom, and the script's facts against variants A, B and C.

    /usr/bin/python3 -m unittest tests.test_ravemix
"""

from __future__ import annotations

import sys
import tomllib
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from ocwart import emoji as E  # noqa: E402
from ocwart import music  # noqa: E402
from ocwart.concepts import diffrave as D  # noqa: E402
from ocwart.concepts import quiz as Q  # noqa: E402
from ocwart.concepts import ravemix as M  # noqa: E402
from tests.test_diffrave import DAY, SC as SC_C, journal, runs  # noqa: E402

DAYS = HERE.parent / "days"
SC = dict(SC_C, mix={"seq": {"seq1": ["00:02:30", "01:00:00"], "seq2": ["02:00:00", "07:05:00"],
                             "seq3": ["08:02:00", "15:35:00"], "seq4": ["15:35:00", "20:42:12"]}})


def script(name: str) -> dict:
    return tomllib.loads((DAYS / f"2026-12-07-{name}.toml").read_text())


class Plan(unittest.TestCase):
    def setUp(self):
        self.plan = M.make_plan(DAY, SC, journal(), runs())

    def test_length_and_sections(self):
        p = self.plan
        self.assertEqual([n for n, _, _ in p.sections], [n for n, _ in M.SECTIONS])
        self.assertTrue(90 <= p.total <= 120, p.total)
        # Much faster than A, B and C: no section longer than 5 bars.
        self.assertLessEqual(max(nb for _, _, nb in p.sections), 5)
        # The segments cover the sections once, in order.
        flat = [n for n, _ in M.SECTIONS]
        cover = []
        for first, last in M.SEGMENTS:
            cover += flat[flat.index(first):flat.index(last) + 1]
        self.assertEqual(cover, flat)

    def test_rave_sections_play_their_window_of_the_day(self):
        p = self.plan
        for name, (d0, d1) in SC["mix"]["seq"].items():
            a, b = p.sec(name)
            self.assertAlmostEqual(p.vt(D.hms(d0)), a)
            self.assertAlmostEqual(p.vt(D.hms(d1) - 1), b, delta=0.01)  # d1 may start the next one
            self.assertAlmostEqual(p.day_at(a + 1e-6), D.hms(d0), delta=60)
            self.assertAlmostEqual(p.day_at(b - 1e-6), D.hms(d1), delta=60)
        ts = [p.vt(s) for s in range(0, 86400, 60)]
        self.assertEqual(ts, sorted(ts))
        self.assertEqual(p.counts["runs"], len(runs()))

    def test_glitches_and_drops_only_in_the_rave(self):
        p = self.plan
        self.assertTrue(p.glitch_bars())
        for b, _ in p.glitch_bars():
            self.assertIn(p.section_at(b * p.bar), M.SEQS)
        for b, _gb, _ in p.janitor_bars():
            self.assertIn(p.section_at(b * p.bar), M.SEQS)

    def test_flash_rate_cap(self):
        p = self.plan
        fl = p.flashes()
        self.assertLessEqual(D.max_flashes_per_window(fl), D.FLASH_MAX)
        for t in fl:  # on a beat, in the rave or the glitch cut into a dream
            self.assertAlmostEqual(t / p.beat, round(t / p.beat), places=6)
            self.assertTrue(p.in_seq(t) or t in p.glitch_in, t)
        for d in M.DREAMS:
            self.assertIn(p.sec(d)[0], p.glitch_in)
        # The noise bursts of every segment's filter, together, keep the cap.
        bursts = []
        for first, last in M.SEGMENTS:
            a, b, _n = M.span(p, first, last)
            f = M.glitch_post(p, a, b, first in M.DREAMS)
            if "noise=" in f:
                bursts += [a + float(x.split(",")[1]) for x in f.split("noise=")[1].split("between(t")[1:]]
        self.assertLessEqual(D.max_flashes_per_window(bursts), D.FLASH_MAX)

    def test_right_answer_blinks_within_the_cap(self):
        beat = self.plan.beat
        st = Q.option_states(3, 7.5, 3.75, 5.625, 2, blink=beat / 2)
        greens = [a for a, _b, s in st[2] if s == "right"]
        self.assertLessEqual(D.max_flashes_per_window(greens), D.FLASH_MAX)

    def test_lock_ins_land_on_downbeats(self):
        p = self.plan
        for name, lb in M.LOCK_BAR.items():
            beats = M.JACKPOT_BEATS if name == "jackpot" else M.BOARD_BEATS
            self.assertEqual(beats["lock"], 4 * lb)
            self.assertEqual(beats["right"] % 2, 0)
            self.assertLess(beats["right"] * p.beat, p.sec(name)[1] - p.sec(name)[0] - 0.9)

    def test_segments_add_up_to_whole_frames(self):
        p = self.plan
        n = sum(M.span(p, f, l)[2] for f, l in M.SEGMENTS)
        self.assertEqual(n, round(p.total * 30))

    def test_deterministic(self):
        a = M.make_plan(DAY, SC, journal(), runs())
        b = M.make_plan(DAY, SC, journal(), list(reversed(runs())))
        self.assertEqual(a, b)


class Emoji(unittest.TestCase):
    def test_overlays_split_at_cuts(self):
        o = [E.Overlay("😴", 10, 10, 100, 1.0, 5.0, fade_in=0.2, fade_out=0.3, pop=0.2)]
        per = M.overlays_per_segment(o, [0.0, 3.0], [3.0, 3.0])
        self.assertEqual([(x.start, x.end) for x in per[0]], [(1.0, 3.0)])
        self.assertEqual([(x.start, x.end) for x in per[1]], [(0.0, 2.0)])
        self.assertEqual((per[0][0].fade_out, per[1][0].fade_in, per[1][0].pop), (0.0, 0.0, 0.0))


class Music(unittest.TestCase):
    def test_score_is_deterministic_and_does_not_clip(self):
        plan = M.make_plan(DAY, SC, journal(), runs())
        upto = plan.sec("seq2")[1]  # intro, the rave, the first dream, the rave again
        a = M.score(plan, upto=upto)
        b = M.score(plan, upto=upto)
        self.assertEqual(len(a), round(upto * music.RATE))
        self.assertEqual(a.tobytes(), b.tobytes())
        st = music.stats(a)
        self.assertLessEqual(st["peak_db"], -2.0)
        self.assertGreater(st["rms_db"], -30)


class Script(unittest.TestCase):
    """Variant D keeps the facts of A, B and C word for word."""

    def setUp(self):
        self.d, self.a, self.b, self.c = (script(x) for x in "dabc")

    def test_quiz_facts_as_in_b(self):
        rounds = {r.get("label"): r for r in self.b["round"]}
        for key in ("q1", "q2", "jackpot"):
            q = self.d[key]
            r = rounds[q["label"]]
            for f in ("q", "options", "proposal", "joker", "reply", "answer", "asked", "prompt"):
                self.assertEqual(q.get(f), r.get(f), (key, f))
            self.assertLessEqual(len(q["q"]), 60)
        b_rev = {rv["title"]: rv for r in self.b["round"] for rv in r.get("reveal", [])}
        for key in ("q1", "q2"):
            for rv in self.d[key]["reveal"]:
                self.assertEqual(rv["caption"], b_rev[rv["title"]]["caption"])
        phone = next(r for r in self.b["round"] if r["kind"] == "phone")
        self.assertEqual(self.d["phone"]["lines"], phone["lines"])
        self.assertEqual(self.d["phone"]["fixed"], phone["fixed"])
        self.assertEqual(len(self.d["phone"]["beats"]), len(phone["lines"]))
        speed = next(r for r in self.b["round"] if r["kind"] == "speed")
        self.assertEqual(self.d["speed"]["items"], speed["items"])
        pic = next(r for r in self.b["round"] if r["kind"] == "picture")
        self.assertEqual((self.d["picture"]["answer"], self.d["picture"]["answer_note"]),
                         (pic["answer"], pic["answer_note"]))

    def test_rave_and_punta_as_in_c_and_a(self):
        self.assertEqual(self.d["diffrave"], self.c["diffrave"])
        self.assertEqual((self.d["bpm"], self.d["key"], self.d["style"]), (128, "A", "acid"))
        for k in ("top_0802", "top_1932", "face"):
            self.assertEqual(self.d["punta"][k], self.a["punta"][k])
        self.assertEqual(self.d["punta"]["wake"], self.a["cold"]["caption"])
        self.assertEqual(self.d["punta"]["label"], self.a["cold"]["label"])
        a_shots = {s["time"]: s for s in self.a["dream"]["shots"]}
        for dm in self.d["dream"]:
            self.assertIn(dm["section"], M.DREAMS)
            for s in dm["shots"]:
                ref = a_shots[s["time"]]
                self.assertEqual(s.get("file"), ref.get("file"))
                self.assertEqual(s.get("split"), ref.get("split"))

    def test_text_has_no_emoji_libass_cannot_draw(self):
        def strings(v):
            if isinstance(v, str):
                yield v
            elif isinstance(v, dict):
                for x in v.values():
                    yield from strings(x)
            elif isinstance(v, list):
                for x in v:
                    yield from strings(x)
        for k in ("dream", "q1", "q2", "picture", "speed", "phone", "jackpot", "punta"):
            for s in strings(self.d[k]):
                self.assertFalse(any(ord(ch) >= 0x1F000 for ch in s), s)


if __name__ == "__main__":
    unittest.main()
