"""The pure parts of the concept "Dear Diary, I am a junction"
(ocwart/concepts/junction_diary.py; ART-PROJECT 4.2, day 27 variant A).

    /usr/bin/python3 -m unittest tests.test_junction_diary
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from ocwart.concepts import junction_diary as J  # noqa: E402


class FlickerPlanTest(unittest.TestCase):
    def test_swaps_on_the_video_beat_grid_and_end_on_the_after_picture(self):
        beat = 60 / 74
        for at in (0.0, 37.3, 61.07):
            plan = J.flicker_plan(at, 3.4, 8.0, 15.5, beat, [2, 2, 1, 1, 0.5])
            self.assertEqual(plan[0][0], 0)
            self.assertEqual(plan[-1][0], 1)
            self.assertAlmostEqual(sum(s for _, _, s in plan), 15.5, places=6)
            for (k, a, s), nxt in zip(plan, plan[1:]):
                self.assertAlmostEqual(a + s, nxt[1], places=6)
                self.assertNotEqual(k, nxt[0])
            for _, a, _ in plan[1:]:
                g = 2 * (at + a) / beat  # on the beat, or half-way with the 0.5 steps
                self.assertAlmostEqual(g, round(g), places=6)
            self.assertGreaterEqual(plan[1][1], 3.4 - 1e-6)
            self.assertTrue(all(s > 0 for _, _, s in plan))

    def test_too_short_a_shot_still_shows_both(self):
        plan = J.flicker_plan(0.3, 0.2, 0.1, 1.0, 0.8, [1])
        self.assertEqual([k for k, _, _ in plan], [0, 1])


class LayoutTest(unittest.TestCase):
    def test_grid_is_centred_and_closes_without_gaps(self):
        for gap in (0, J.GAP):
            p = J.grid_positions(gap)
            xs = [x for x, _ in p] + [x + J.TILE_W for x, _ in p]
            ys = [y for _, y in p] + [y + J.TILE_H for _, y in p]
            self.assertAlmostEqual((min(xs) + max(xs)) / 2, J.BLOCK_CX)
            self.assertAlmostEqual((min(ys) + max(ys)) / 2, J.BLOCK_CY)
            self.assertAlmostEqual(p[1][0] - p[0][0], J.TILE_W + gap)
        self.assertGreater(J.grid_positions(J.GAP)[0][1], 150)  # room for the prompt above
        self.assertLess(J.grid_positions(J.GAP)[3][1] + J.TILE_H, 980)  # and the caption below

    def test_circle_is_a_closed_ass_drawing(self):
        d = J.circle(100, 50, 20, 10).split()
        self.assertEqual(d[0], "m")
        self.assertEqual(d.count("b"), 4)
        self.assertEqual(d[1:3], d[-2:])


class EmojiSplitTest(unittest.TestCase):
    def test_overlays_go_to_their_segment_in_its_own_times(self):
        from ocwart import emoji as E
        ovs = [E.Overlay("😐", 1, 1, 100, 1.0, 9.0), E.Overlay("😎", 1, 1, 100, 7.5, 20.0),
               E.Overlay("🫂", 1, 1, 100, 15.95, 16.0)]
        per = J.split_overlays(ovs, [0.0, 7.5], [8.0, 8.0])
        self.assertEqual([(o.emoji, o.start, o.end) for o in per[0]], [("😐", 1.0, 8.0)])
        self.assertEqual([(o.emoji, o.start, o.end) for o in per[1]], [("😎", 0.0, 8.0)])


class SoundTest(unittest.TestCase):
    def test_echo_repeats_quieter(self):
        out = J.echo([1.0], 0.01, 0.5, 2)
        d = round(0.01 * J.RATE)
        self.assertEqual((out[0], out[d], out[2 * d]), (1.0, 0.5, 0.25))

    def test_bass_note_is_bounded_and_not_silent(self):
        n = J.bass_note(3.0, 98.0, 60 / 74)
        self.assertEqual(len(n), round(3.0 * J.RATE))
        self.assertLess(max(abs(v) for v in n), 0.95)
        self.assertGreater(max(abs(v) for v in n), 0.1)


if __name__ == "__main__":
    unittest.main()
