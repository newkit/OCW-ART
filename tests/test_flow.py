"""Unit tests of the videos' flow (flow.py, ART-PROJECT 3.3): the beat
grid, the pacing of a chapter, the time-lapse's pictures, the transitions –
and the old day scripts: every script in days/ still lays out, with its
cuts on the beat grid of its music.

    /usr/bin/python3 -m unittest discover -s tests -p 'test_*.py'   (make test)
"""

from __future__ import annotations

import json
import os
import re
import sys
import random
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
os.environ.setdefault("OCW_ART_RENDER_ONLY", "1")

from ocwart import core as C  # noqa: E402
from ocwart import flow as FL  # noqa: E402
from ocwart import look as LK  # noqa: E402
from ocwart import render as R  # noqa: E402
from ocwart import sfx as S  # noqa: E402
from ocwart.core import FPS  # noqa: E402

FOUR = [{"file": "a.jpg", "seconds": 3.6, "note": "Climb"}, {"file": "b.jpg", "seconds": 3.6, "note": "Totals"},
        {"file": "c.jpg", "seconds": 3.6, "note": "choose your screens"},
        {"file": "d.jpg", "seconds": 3.6, "note": "34 values to pick from"}]


def whole(x: float, step: float) -> bool:
    return abs(x / step - round(x / step)) < 1e-6


def layout(name: str, **over):
    """A day script (or variant) laid out without ffmpeg and without the
    day's media: the Ctx after standard_segments() and standard_text()."""
    day, variant = R.split_variant(name)
    sc = dict(R.load_script(day, variant), **over)
    j = json.loads((REPO / "build-history" / day / "journal.json").read_text())
    ctx = R.Ctx(day=day, variant=variant, sc=sc, j=j, work=Path("/nonexistent"), out=Path("/nonexistent/x.mp4"))
    ctx.sub.theme = ctx.theme
    saved = {n: getattr(R, n) for n in ("kenburns", "concat", "card", "mosaic", "before_after", "clip", "flicker",
                                        "split", "timelapse", "stills_of", "media_path", "page_still", "detail_map")}
    pics = [{"file": f"{6 + i // 10:02d}{i % 10 * 6:02d}00-picture-{i}.jpg", "kind": "image",
             "time": f"{6 + i // 10:02d}:{i % 10 * 6:02d}:00"} for i in range(170)]

    def timelapse(day_, out, skip=(), grid=None, head=0.0, tail=0.0):
        rows, t = [], 0.0
        for i, d in FL.timelapse_plan(grid, len(pics)):
            rows.append((t, t + d, dict(pics[i], count=i + 1)))
            t += d
        return t, rows

    try:
        for n in saved:
            setattr(R, n, lambda *a, **k: None)
        R.timelapse = timelapse
        R.stills_of = lambda day_, skip=(): pics
        R.media_path = lambda day_, name_: Path(name_)
        R.standard_segments(ctx)
        ctx.timeline()
        R.standard_text(ctx)
    finally:
        for n, f in saved.items():
            setattr(R, n, f)
    return ctx


def events(ctx) -> list[tuple[float, float, str, str]]:
    """The ASS layer's events: (start, end, style, text)."""
    out = []
    for line in ctx.sub.lines:
        m = re.match(r"Dialogue: \d+,(\d+):(\d+):([\d.]+),(\d+):(\d+):([\d.]+),([^,]*),,0,0,0,,(.*)", line)
        h1, m1, s1, h2, m2, s2, style, text = m.groups()
        out.append((int(h1) * 3600 + int(m1) * 60 + float(s1), int(h2) * 3600 + int(m2) * 60 + float(s2),
                    style, text))
    return out


def plain_scripts() -> list[str]:
    """Day scripts and variants without a concept of their own; a day without
    a video (a title and a tagline only, days 51 and 52) has nothing to lay out."""
    out = []
    for p in sorted((REPO / "days").glob("*.toml")):
        sc = R.tomllib.loads(p.read_text())
        if "concept" not in sc and set(sc) - {"title", "tagline"}:
            out.append(p.stem)
    return out


class GridTest(unittest.TestCase):
    def test_unit_never_faster_than_three_a_second(self):
        for bpm in range(60, 201, 2):
            g = FL.Grid(bpm)
            self.assertGreaterEqual(g.unit, 1 / 3 - 1e-9, bpm)
            self.assertLess(g.unit, 0.7, bpm)
            self.assertTrue(whole(g.bar, g.unit), bpm)
            self.assertTrue(whole(g.unit, g.sixteenth), bpm)

    def test_the_grid_is_the_musics(self):
        from ocwart import music as M
        for bpm in (74, 108, 128, 172):
            self.assertEqual(FL.Grid(bpm).bar, M.Music(bpm, "C", seed=1).bar_n / C.RATE)

    def test_snap(self):
        g = FL.Grid(120)
        self.assertAlmostEqual(g.snap(1.04), 1.0)
        self.assertAlmostEqual(g.up(1.01, g.beat), 1.5)
        self.assertTrue(g.on_grid(2.125))
        self.assertFalse(g.on_grid(2.15))


class ChapterPlanTest(unittest.TestCase):
    def test_on_the_grid_whole_bars(self):
        for bpm in (74, 96, 108, 124, 128, 138, 172, 190):
            g = FL.Grid(bpm)
            for fig in FL.PACES:
                plan = FL.chapter_plan(g, FOUR, 1, figure=fig)
                self.assertEqual(len(plan), 4)
                for secs, shot in zip(plan, FOUR):
                    self.assertTrue(whole(secs, g.unit), (bpm, secs))
                    self.assertGreaterEqual(secs + 1e-6, FL.shot_floor(shot, g))
                self.assertTrue(whole(sum(plan), g.bar), (bpm, sum(plan)))
                self.assertLess(abs(sum(plan) - 14.4), 1.5 * g.bar + 2.0)

    def test_pacing_varies(self):
        """Short runs, then a longer one: a chapter of four stills is not
        four equal shots, and the long one is clearly longer."""
        g = FL.Grid(120)
        for fig in FL.PACES:
            plan = FL.chapter_plan(g, FOUR, 1, figure=fig)
            self.assertGreaterEqual(max(plan), 1.3 * min(plan), fig)
        self.assertEqual(max(range(4), key=lambda i: FL.chapter_plan(g, FOUR, 1, figure="run-hold")[i]), 3)
        self.assertEqual(max(range(4), key=lambda i: FL.chapter_plan(g, FOUR, 1, figure="hold-run")[i]), 0)

    def test_figures_change(self):
        figs = FL.chapter_figures(12, 42)
        self.assertTrue(all(a != b for a, b in zip(figs, figs[1:])))
        self.assertGreater(len(set(figs)), 1)
        self.assertEqual(figs, FL.chapter_figures(12, 42))

    def test_clips_splits_and_cards_keep_their_length(self):
        g = FL.Grid(108)
        shots = [{"file": "ride.mp4", "seconds": 5.5}, {"split": ["a.jpg", "b.jpg"], "seconds": 4.9},
                 {"card": True, "seconds": 6.0, "text": "A card."}, {"file": "x.jpg", "seconds": 4.0}]
        plan = FL.chapter_plan(g, shots, 3)
        for secs, want in zip(plan[:3], (5.5, 4.9, 6.0)):
            self.assertLess(abs(secs - want), g.unit / 2 + 1e-6)
        self.assertGreaterEqual(plan[1], FL.MIN_SPLIT_S)
        self.assertTrue(whole(sum(plan), g.bar))

    def test_keep_and_min_seconds(self):
        g = FL.Grid(120)
        plan = FL.chapter_plan(g, FOUR, 1, keep=True)
        self.assertEqual(plan[:3], [g.units(3.6) * g.unit] * 3)
        long = FL.chapter_plan(g, FOUR[:1], 1, min_seconds=11.0)
        self.assertGreaterEqual(sum(long), 11.0)

    def test_a_long_note_makes_room(self):
        g = FL.Grid(172)
        note = "a note of forty characters, to be read.."
        plan = FL.chapter_plan(g, [{"file": "a.jpg", "seconds": 1.0, "note": note}], 1)
        self.assertGreaterEqual(plan[0] - 2 * g.unit - 0.2, FL.read_time(note))


class TimelapseTest(unittest.TestCase):
    def test_plan(self):
        for bpm in (74, 108, 128, 172, 190):
            g = FL.Grid(bpm)
            for n in (3, 40, 170, 1100):
                plan = FL.timelapse_plan(g, n)
                total = sum(d for _, d in plan)
                self.assertTrue(whole(total, g.bar), (bpm, n))
                self.assertLess(total, 30.0)
                idx = [i for i, _ in plan]
                self.assertEqual(idx, sorted(idx))
                self.assertEqual((idx[0], idx[-1]), (0, n - 1))
                for _, d in plan:  # at most three pictures a second
                    self.assertGreaterEqual(d, FL.MIN_HOLD_S - 1e-9)
                    self.assertTrue(whole(d, g.unit))
                self.assertGreater(len({d for _, d in plan}), 1)  # a longer look now and then

    def test_none(self):
        self.assertEqual(FL.timelapse_plan(FL.Grid(120), 0), [])

    def test_spread_by_clock_and_number(self):
        # A day with a quiet morning, 1500 pictures within seven minutes and a normal evening.
        r = random.Random(7)
        ts = sorted([r.uniform(0, 6 * 3600) for _ in range(60)] + [r.uniform(50000, 50400) for _ in range(1500)]
                    + [r.uniform(60000, 86000) for _ in range(300)])
        m = 31
        idx = FL.spread(ts, m)
        self.assertEqual(len(idx), m)
        self.assertEqual((idx[0], idx[-1]), (0, len(ts) - 1))
        self.assertTrue(all(b > a for a, b in zip(idx, idx[1:])))  # no picture twice, in time order
        burst = sum(1 for i in idx if 50000 <= ts[i] <= 50400)
        even = sum(1 for k in range(m) if 50000 <= ts[round(k * (len(ts) - 1) / (m - 1))] <= 50400)
        self.assertLess(burst, even)  # the burst no longer fills the time-lapse …
        self.assertGreaterEqual(burst, 5)  # … but is still there
        self.assertGreaterEqual(sum(1 for i in idx if ts[i] < 6 * 3600), 3)  # the morning is seen (by number: once)
        in_burst = [i for i in idx if 50000 <= ts[i] <= 50400]
        self.assertTrue(all(b - a >= 10 for a, b in zip(in_burst, in_burst[1:])))  # not neighbours

    def test_spread_small_days(self):
        for n in (1, 2, 5, 30, 31, 40, 200):
            idx = FL.spread([float(x) for x in range(n)], 31)
            self.assertEqual(len(idx), 31)
            self.assertEqual(idx, sorted(idx))
            self.assertLessEqual(idx[-1], n - 1)
            if n >= 31:
                self.assertEqual(len(set(idx)), 31)
        self.assertEqual(FL.spread([], 4), [])

    def test_plan_with_times(self):
        g = FL.Grid(126)
        ts = [float(i * i) for i in range(400)]
        plan = FL.timelapse_plan(g, 400, times=ts)
        idx = [i for i, _ in plan]
        self.assertEqual((idx[0], idx[-1]), (0, 399))
        self.assertEqual(len(set(idx)), len(idx))
        self.assertEqual([d for _, d in plan], [d for _, d in FL.timelapse_plan(g, 400)])  # same rhythm


class TransitionTest(unittest.TestCase):
    def test_few_kinds_chosen_to_fit(self):
        self.assertEqual(FL.transition_kind("groove", "groove", "fill"), FL.PUSH)
        self.assertEqual(FL.transition_kind("groove", "groove", "build"), FL.PUSH)
        self.assertEqual(FL.transition_kind("groove", "groove", "stop"), FL.CUT)
        self.assertEqual(FL.transition_kind("intro", "drive", None), FL.FADE)
        self.assertEqual(FL.transition_kind("drive", "groove", "build"), FL.PUSH)
        self.assertEqual(FL.transition_kind("groove", "outro", "fill"), FL.FADE)
        self.assertEqual(set(FL.XFADE_NAME), {FL.CUT, FL.PUSH, FL.FADE})

    def test_seconds_are_frames(self):
        for bpm in (74, 108, 172):
            g = FL.Grid(bpm)
            for kind in (FL.CUT, FL.PUSH, FL.FADE):
                frames = FL.transition_seconds(g, kind) * FPS
                self.assertAlmostEqual(frames, round(frames))
                self.assertEqual(round(frames) % 2, 0)
                self.assertLessEqual(FL.transition_seconds(g, kind), 0.55)


class ScriptsTest(unittest.TestCase):
    """Every plain day script of days/ (the old ones too) in the new flow."""

    @classmethod
    def setUpClass(cls):
        cls.names = plain_scripts()
        cls.ctx = {n: layout(n) for n in cls.names}

    def test_there_are_old_scripts(self):
        self.assertGreater(len(self.names), 30)
        self.assertIn("2026-11-11", self.names)
        self.assertIn("2026-11-20", self.names)  # the day without tokens: no time-lapse, its own stats

    def test_segments_start_on_bar_lines(self):
        for name, ctx in self.ctx.items():
            g = ctx.grid
            t = 0.0
            for p, start in zip(ctx.parts, ctx.starts):
                self.assertTrue(whole(p["line"], g.bar), (name, p["kind"], p["line"]))
                # … and lasts whole bars; the end card, the last one, whole beats.
                self.assertTrue(whole(p["seconds"], g.beat if p["kind"] == "end" else g.bar), (name, p["kind"]))
                self.assertAlmostEqual(p["line"], t, places=6)
                # The transition is centred on the bar line.
                self.assertAlmostEqual(start + p["trans"][1] / 2, p["line"], places=6)
                self.assertIn(p["trans"][0], (FL.CUT, FL.PUSH, FL.FADE))
                t += p["seconds"]
            self.assertAlmostEqual(ctx.total, t, places=6)
            self.assertEqual(ctx.parts[0]["kind"], "title")
            self.assertEqual(ctx.parts[-1]["kind"], "end")

    def test_cuts_on_the_beat(self):
        for name, ctx in self.ctx.items():
            g = ctx.grid
            for p, shots in zip([p for p in ctx.parts if p["kind"] == "chapter"], ctx.ch_shots):
                at = p["line"]
                self.assertEqual(len(shots), len(ctx.chapters[p["ci"]]["shots"]))
                for secs, shot, tt in shots:
                    self.assertAlmostEqual(tt, at, places=6)
                    self.assertTrue(whole(tt, g.unit), (name, tt))
                    self.assertGreaterEqual(secs, FL.MIN_HOLD_S)
                    at += secs
                self.assertAlmostEqual(at, p["line"] + p["seconds"], places=6)

    def test_music_sections_are_the_segments(self):
        for name, ctx in self.ctx.items():
            kinds = [p["section"] for p in ctx.parts]
            self.assertEqual(kinds[0], "intro")
            self.assertEqual(kinds[-1], "outro")
            self.assertEqual(len(ctx.segs), len(ctx.parts))

    def test_sounds_on_the_grid_and_none_of_the_old(self):
        for name, ctx in self.ctx.items():
            g = ctx.grid
            jobs = [e[1] for e in ctx.sfx]
            self.assertTrue(set(jobs) <= set(S.JOBS), (name, set(jobs)))
            self.assertEqual(jobs.count("open"), 1)
            self.assertEqual(jobs.count("end"), 1)
            for e in ctx.sfx:
                self.assertTrue(g.on_grid(e[0]), (name, e))
            # A swell only where the music does not lead in itself.
            self.assertEqual(jobs.count("move"), sum(1 for p in ctx.parts[1:] if not p["marked"]))

    def test_nothing_flashes(self):
        """No text or shape of the look is on screen for less than a third
        of a second, and no two events of one place swap faster."""
        for name, ctx in self.ctx.items():
            for a, b, style, text in events(ctx):
                if style.startswith("D"):
                    self.assertGreaterEqual(b - a, FL.MIN_HOLD_S - 0.011, (name, style, a, b, text[:50]))

    def test_texts_stay_long_enough_to_read(self):
        for name, ctx in self.ctx.items():
            ev = events(ctx)
            for style in ("DNote", "DBody", "DSoft", "DHead"):
                blocks = {}
                for a, b, st, text in ev:
                    if st == style:
                        body = re.sub(r"\{[^}]*\}", "", text)
                        blocks.setdefault((round(a, 2), round(b, 2)), []).append(body)
                for (a, b), lines in blocks.items():
                    self.assertGreaterEqual(b - a + 0.02, FL.read_time(" ".join(lines)),
                                            (name, style, a, b, lines))

    def test_only_readable_sizes(self):
        """Every style the standard video uses is at least MIN_TEXT_PX."""
        from ocwart.subtitles import ass_header
        for name, ctx in list(self.ctx.items())[-6:]:
            sizes = {}
            for line in ass_header(ctx.theme).splitlines():
                if line.startswith("Style: "):
                    f = line[7:].split(",")
                    sizes[f[0]] = int(f[2])
            used = {st for _, _, st, _ in events(ctx)} - {"DShape"}
            for st in used:
                self.assertGreaterEqual(sizes[st], LK.MIN_TEXT_PX, (name, st))

    def test_a_day_differs_from_the_next(self):
        looks = [(self.ctx[n].theme.layout, self.ctx[n].theme.mood) for n in self.names if len(n) == 10]
        self.assertTrue(all(a != b for a, b in zip(looks, looks[1:])))
        self.assertGreaterEqual(len(set(looks)), 6)


if __name__ == "__main__":
    unittest.main()
