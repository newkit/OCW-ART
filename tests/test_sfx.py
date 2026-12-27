"""Unit tests of the videos' sound effects (sfx.py, ART-PROJECT 3.2
*Effects*): length, level, no clipping, in the key and the chord of their
bar, nothing high and ringing, variants that differ, another colour per
music style, and events on the beat grid. Nobody can listen here, so the
tests look at the waveform.

    /usr/bin/python3 -m unittest discover -s tests -p 'test_*.py'   (make test)
"""

from __future__ import annotations

import math
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

from ocwart import music as M  # noqa: E402
from ocwart import sfx as S  # noqa: E402
from ocwart.core import RATE  # noqa: E402

DAYS = [("liquid-dnb", 172, "F"), ("house", 124, "A"), ("dub", 74, "D"), ("chiptune", 120, "C"),
        ("acid", 128, "G"), ("ambient", 80, "E")]


def design(style, bpm, key, seed=42):
    band = M.Music(bpm, key, seed=seed, style=style)
    bar = band.bar_n / RATE
    segs = [(0.0, "intro"), (4 * bar, "groove"), (12 * bar, "groove"), (20 * bar, "outro")]
    return S.SoundDesign(band, band.plan(28 * bar, segs), seed), band, bar


def rms(xs):
    return math.sqrt(sum(x * x for x in xs) / max(1, len(xs)))


class SoundsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.made = {}  # (style, job) -> [(samples, lead, chord pitch classes)]
        for style, bpm, key in DAYS:
            d, band, bar = design(style, bpm, key)
            for job in S.JOBS:
                got = []
                for k in range(4):
                    t = (5 + 3 * k) * bar + 0.1
                    data, lead = d.make(job, t)
                    got.append((data, lead, {(c + 9) % 12 for c in d.chord_at(t)}))
                cls.made[(style, job)] = got

    def test_no_bell_no_ding(self):
        for name in ("sfx_bell", "sfx_ding", "sfx_pop", "sfx_tick", "sfx_whoosh"):
            self.assertFalse(hasattr(S, name), name)
        self.assertEqual(S.ALIAS["bell"], "open")
        self.assertEqual(S.ALIAS["ding"], "end")

    def test_length(self):
        """Short: every job within its longest length, all shorter than the
        old bell (1.78 s) and the long ones shorter than the old ding (1.2 s)."""
        for (style, job), got in self.made.items():
            for data, lead, _ in got:
                self.assertLessEqual(len(data) / RATE, S.MAX_S[job] + 1e-6, (style, job))
                self.assertLess(len(data) / RATE, 1.2)
                self.assertGreaterEqual(lead, 0.0)
                self.assertLess(lead, len(data) / RATE)

    def test_level_and_no_clipping(self):
        """Nothing above the ceiling (far from clipping); every sound at its
        job's level; quieter than the music's loud parts (its RMS is about
        −19 dBFS, the effects' is below −22)."""
        self.assertLessEqual(S.CEIL_DB, -12.0)
        for (style, job), got in self.made.items():
            for data, _, _ in got:
                peak = S.db(max(abs(x) for x in data))
                self.assertLessEqual(peak, S.CEIL_DB + 0.01, (style, job))
                self.assertAlmostEqual(peak, min(S.LEVEL_DB[job], S.CEIL_DB), delta=0.05)
                self.assertLess(S.db(rms(data)), -22.0, (style, job))
                self.assertGreater(S.db(rms(data)), -45.0, (style, job))

    def test_in_key(self):
        """The strongest pitch of a tonal sound is a tone of its bar's chord
        (so of the day's key, lifted with it)."""
        for (style, job), got in self.made.items():
            if job == "move":  # mostly noise
                continue
            for data, _, chord in got:
                top = S.pitch_classes(data, 2)
                self.assertTrue(set(top) & chord, (style, job, top, sorted(chord)))

    def test_chord_follows_the_bar(self):
        d, band, bar = design("liquid-dnb", 172, "F")
        chords = {d.chord_at((b + 0.5) * bar) for b in range(4, 20)}
        self.assertGreater(len(chords), 1)
        scale = {(M.NOTE["F"] + s) % 12 for s in band.scale}
        for c in chords:
            self.assertLessEqual({(x + 9) % 12 for x in c}, scale)

    def test_nothing_high_or_ringing(self):
        """Almost no energy above 3 kHz, and the fundamental register ends
        around 700 Hz (the old bell rang at 2.3 kHz and above)."""
        self.assertLessEqual(440.0 * 2 ** ((S.TOP + 4) / 12), 900.0)
        for (style, job), got in self.made.items():
            for data, _, _ in got:
                self.assertLess(S.high_share(data), 0.05, (style, job))
                # Decayed at the end: the last 20 ms far below the peak.
                tail = data[-round(0.02 * RATE):]
                self.assertLess(max(abs(x) for x in tail), 0.5 * max(abs(x) for x in data), (style, job))

    def test_variants_differ(self):
        """No sound twice in the same form through a video: 40 notes, 12
        chapter sounds, all different; the first variants differ clearly."""
        d, band, bar = design("liquid-dnb", 172, "F")
        for job, n in (("note", 40), ("chapter", 12), ("move", 12), ("open", 6), ("end", 6)):
            seen = {S.crc(d.make(job, (4 + k % 16) * bar)[0]) for k in range(n)}
            self.assertEqual(len(seen), n, job)
        a, b = self.made[("house", "note")][0][0], self.made[("house", "note")][1][0]
        self.assertNotEqual(S.crc(a), S.crc(b))

    def test_seed_orders_the_variants(self):
        d1, _, bar = design("house", 124, "A", seed=7)
        d2, _, _ = design("house", 124, "A", seed=8)
        d3, _, _ = design("house", 124, "A", seed=7)
        s1 = [S.crc(d1.make("note", 5 * bar)[0]) for _ in range(6)]
        s2 = [S.crc(d2.make("note", 5 * bar)[0]) for _ in range(6)]
        s3 = [S.crc(d3.make("note", 5 * bar)[0]) for _ in range(6)]
        self.assertEqual(s1, s3)
        self.assertNotEqual(s1, s2)

    def test_style_colours_the_sounds(self):
        """A drum and bass day sounds different from a house day."""
        for job in S.JOBS:
            if job == "move":
                continue
            a = self.made[("liquid-dnb", job)][0][0]
            b = self.made[("house", job)][0][0]
            self.assertNotEqual(S.crc(a), S.crc(b), job)

    def test_place_on_the_beat_and_under_the_music(self):
        d, band, bar = design("liquid-dnb", 172, "F")
        music = band.render(28 * bar, [(0.0, "intro"), (4 * bar, "groove"), (12 * bar, "groove"),
                                       (20 * bar, "outro")])
        events = [(0.71, "bell"), (5.63, "pop"), (8.01, "note"), (11.2, "chapter"), (16.77, "whoosh"),
                  (30.02, "tick"), (30.4, "count"), (31.9, "ding", 5.0)]
        track, placed = S.place(events, d, len(music) / RATE, music)
        g = d.grid
        for t, job, n, lead, gain in placed:
            self.assertTrue(g.on_grid(t), (t, job))
            self.assertIn(job, S.JOBS)
            self.assertLessEqual(gain, 1.0)  # the 5.0 of the last event is not applied
            self.assertGreaterEqual(S.db(gain), -S.MAX_RIDE_DB - 0.01)
        self.assertLessEqual(S.db(max(abs(x) for x in track)), S.CEIL_DB + 0.5)
        lv = S.levels(music, track, placed, bar)
        self.assertEqual(lv["effects"], len(events))
        # Under the music: every sound at least UNDER_DB below the bar it
        # starts, unless the music is so quiet that the ride's limit holds.
        self.assertGreaterEqual(lv["below_music_db_median"], S.UNDER_DB)
        self.assertLessEqual(lv["below_music_db_median"], 20.0)
        for (t, job, n, lead, gain), ev in zip(placed, sorted(events)):
            if S.db(gain) > -S.MAX_RIDE_DB + 0.1:
                a = round((t - lead) * RATE)
                f = S._rms(track[a:a + n])
                self.assertGreaterEqual(S.db(S._bar_rms(music, t, bar)) - S.db(f), S.UNDER_DB - 1.5, (t, job))
        mixed = [m + f for m, f in zip(music, track)]
        self.assertLess(max(abs(x) for x in mixed), 1.0)

    def test_unknown_name(self):
        d, _, _ = design("house", 124, "A")
        with self.assertRaises(ValueError):
            d.make("gong")


if __name__ == "__main__":
    unittest.main()
