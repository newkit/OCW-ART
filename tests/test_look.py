"""Unit tests of the videos' look (look.py, ART-PROJECT 3.1): the day's
layout and colour mood, wrapped text, the panels' geometry, the reading
times of the title and the end card.

    /usr/bin/python3 -m unittest discover -s tests -p 'test_*.py'   (make test)
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

from ocwart import flow as FL  # noqa: E402
from ocwart import look as LK  # noqa: E402
from ocwart.core import GOLD, H, PINK, VIOLET, W  # noqa: E402
from ocwart.subtitles import Subs, ass_header, num_fmt  # noqa: E402

TAG = "In which release 0.2.16 goes live, bumps are ironed out, cars come down to earth and wet roads stop glowing white."


def luminance(hexrgb: str) -> float:
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (int(hexrgb[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contrast(a: str, b: str) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


class ThemeTest(unittest.TestCase):
    def test_a_few_looks_in_turn(self):
        looks = [LK.theme_for(n) for n in range(1, 60)]
        self.assertTrue(all(a != b for a, b in zip(looks, looks[1:])))
        self.assertEqual(len({(t.layout, t.mood) for t in looks}), 9)
        self.assertEqual({t.layout for t in looks}, set(LK.LAYOUTS))
        self.assertEqual({t.mood for t in looks}, set(LK.MOODS))

    def test_the_script_can_name_them(self):
        t = LK.theme_for(5, {"layout": "right", "mood": "paper"})
        self.assertEqual((t.layout, t.mood), ("right", "paper"))
        with self.assertRaises(SystemExit):
            LK.theme_for(5, {"mood": "neon"})
        with self.assertRaises(SystemExit):
            LK.theme_for(5, {"layout": "diagonal"})

    def test_the_projects_colours(self):
        """Every mood is made of the logo's colours and neutrals, and its
        text has contrast on its panel (4.5 : 1, the numbers 3 : 1)."""
        brand = {PINK, VIOLET, GOLD, LK.YELLOW}
        for name, c in LK.MOODS.items():
            self.assertIn(c["accent"], brand, name)
            self.assertGreaterEqual(contrast(c["text"], c["panel"]), 7.0, name)
            self.assertGreaterEqual(contrast(c["dim"], c["panel"]), 4.5, name)
            self.assertGreaterEqual(contrast(c["meta"], c["panel"]), 4.5, name)
            self.assertGreaterEqual(contrast(c["num"], c["panel"]), 3.0, name)
            self.assertLessEqual(c["alpha"], 0x20, name)  # a panel is a support: nearly opaque
        self.assertGreaterEqual(contrast("1A1A1A", LK.YELLOW), 7.0)

    def test_styles(self):
        for mood in LK.MOODS:
            head = ass_header(LK.Theme("left", mood))
            sizes = {ln[7:].split(",")[0]: int(ln[7:].split(",")[2]) for ln in head.splitlines()
                     if ln.startswith("Style: D")}
            self.assertIn("DTitle", sizes)
            for name, size in sizes.items():
                if name != "DShape":
                    self.assertGreaterEqual(size, LK.MIN_TEXT_PX, name)


class WrapTest(unittest.TestCase):
    def test_wrap(self):
        lines = LK.wrap(TAG, 56, 4)
        self.assertLessEqual(len(lines), 4)
        self.assertTrue(all(len(x) <= 56 for x in lines))
        self.assertEqual(" ".join(lines), TAG)
        # About equally long lines, not a full one and a word.
        self.assertLess(max(map(len, lines)) - min(map(len, lines)), 20)
        self.assertEqual(LK.wrap("short", 40), ["short"])

    def test_too_long_gets_an_ellipsis(self):
        lines = LK.wrap("word " * 80, 30, 2)
        self.assertEqual(len(lines), 2)
        self.assertTrue(lines[-1].endswith("…"))
        self.assertTrue(all(len(x) <= 30 for x in lines))


class GeometryTest(unittest.TestCase):
    def test_title_block_in_the_frame(self):
        for layout in LK.LAYOUTS:
            b = LK.title_block(LK.Theme(layout, "night"), TAG)
            self.assertGreaterEqual(b["x"], LK.MARGIN - 1)
            self.assertLessEqual(b["x"] + b["w"], W - LK.MARGIN + 1)
            self.assertGreaterEqual(b["y"], 40)
            self.assertLessEqual(b["y"] + b["h"], H - 40)
            lx, ly, size = b["logo"]
            self.assertGreaterEqual(lx, b["x"])
            self.assertLessEqual(lx + size, b["x"] + b["w"])

    def test_end_card_in_the_frame(self):
        for n in (3, 5, 6, 10, 11):
            L = LK.end_layout(n, True, "Fewer bumps, darker rain, and cars with all four wheels down.", "NEXT TIME: more.")
            self.assertGreaterEqual(L["y"], 20, n)
            self.assertLessEqual(L["y"] + L["h"], H - 20, n)
            self.assertEqual(len(L["pos"]), n)
            xs = [p[0] for p in L["pos"]]
            self.assertGreaterEqual(min(xs), L["x"] + 100)
            self.assertLessEqual(max(xs), L["x"] + L["w"] - 100)

    def test_notes_and_labels_in_different_corners(self):
        for layout in LK.LAYOUTS:
            th = LK.Theme(layout, "night")
            self.assertNotEqual(LK.corner(th, "note")[2], LK.corner(th, "label")[2])


class PlacingTest(unittest.TestCase):
    """Panels are as wide as their text and keep off the subject (3.1)."""
    CH = {"time": "02:18", "title": "Five screens on the handlebar",
          "caption": "Map, Ride, Climb, Totals, Status: N cycles them. In the evening you could also build your own."}

    def shots(self, **kw):
        return [dict({"seconds": 3.0, "subject": None, "detail": None, "note": "Climb", "label": False,
                      "page": False}, **kw) for _ in range(3)]

    def test_the_measured_styles_are_the_ass_styles(self):
        head = ass_header(LK.Theme("left", "night"))
        for name, (fam, size, _, _) in LK.STYLE_FONT.items():
            line = next(x for x in head.splitlines() if x.startswith(f"Style: {name},"))
            f = line.split(",")
            self.assertEqual(int(f[2]), size, name)
            if fam:
                self.assertEqual(f[1], fam, name)

    def test_a_longer_text_is_wider(self):
        for st in LK.STYLE_FONT:
            self.assertGreater(LK.tw(st, "wet roads look wet"), LK.tw(st, "wet roads"), st)
            self.assertGreater(LK.tw(st, "wet roads"), 0.2 * LK.STYLE_FONT[st][1] * 9, st)
            self.assertLess(LK.tw(st, "wet roads"), 1.0 * LK.STYLE_FONT[st][1] * 9, st)

    def test_panels_fit_their_text(self):
        short = LK.panel_size("02:18", "Wet", None)
        long_ = LK.panel_size("02:18", "Five screens on the handlebar", None)
        self.assertEqual(short[0], LK.PANEL_MIN_W)
        self.assertGreater(long_[0], short[0])
        self.assertLess(long_[0], 0.6 * W)
        lines = LK.wrap(self.CH["caption"], 58, 3)
        w, h = LK.panel_size("02:18", None, lines, 4)
        self.assertGreaterEqual(w, max(LK.tw("DBody", x) for x in lines) + 80)
        self.assertLessEqual(w, W - 2 * LK.MARGIN)
        for layout in LK.LAYOUTS:  # the title block, too
            b = LK.title_block(LK.Theme(layout, "night"), TAG, "Stand on the road", 42)
            self.assertLess(b["w"], 0.45 * W)
            b = LK.title_block(LK.Theme(layout, "night"), "", "Go", 1)
            self.assertLess(b["w"], 700)  # the date line is its widest text

    def test_no_count_for_a_single_chapter(self):
        self.assertNotIn("1 / 1", LK.chapter_kickers(self.CH, 0, 1)[0])
        self.assertIn("1 / 2", LK.chapter_kickers(self.CH, 0, 2)[0])
        self.assertTrue(LK.chapter_kickers({"title": "No time"}, 0, 1)[0])

    def test_the_panel_keeps_off_the_subject(self):
        for layout in LK.LAYOUTS:
            th = LK.Theme(layout, "night")
            free = LK.chapter_layout(th, self.CH, 0, 2, self.shots())
            self.assertEqual(free["pos"], (th.side, "b"))  # nothing known: the layout's place
            for subject in ((0.2, 0.85), (0.5, 0.85), (0.8, 0.85), (0.5, 0.5)):
                lay = LK.chapter_layout(th, self.CH, 0, 2, self.shots(subject=subject))
                self.assertFalse(LK.covers(lay["rect"], subject, 60), (layout, subject, lay["pos"]))
            both = self.shots(subject=(0.2, 0.85))[:1] + self.shots(subject=(0.8, 0.85))[:2]
            lay = LK.chapter_layout(th, self.CH, 0, 2, both)
            self.assertIn(lay["pos"][1], "bt")
            self.assertFalse(any(LK.covers(lay["rect"], sh["subject"], 60) for sh in both), (layout, lay["pos"]))

    def test_the_panel_prefers_the_calm_part_of_the_pictures(self):
        th = LK.Theme("left", "night")
        busy_left = [[40 if c < 60 and r > 30 else 1 for c in range(96)] for r in range(54)]
        lay = LK.chapter_layout(th, self.CH, 0, 2, self.shots(detail=busy_left))
        self.assertNotEqual(lay["pos"], ("l", "b"))
        even = [[8] * 96 for _ in range(54)]
        self.assertEqual(LK.chapter_layout(th, self.CH, 0, 2, self.shots(detail=even))["pos"], ("l", "b"))

    def test_the_script_can_fix_the_panel(self):
        th = LK.Theme("left", "night")
        lay = LK.chapter_layout(th, dict(self.CH, panel="top-right"), 0, 2, self.shots(subject=(0.8, 0.1)))
        self.assertEqual(lay["pos"], ("r", "t"))
        with self.assertRaises(SystemExit):
            LK.chapter_layout(th, dict(self.CH, panel="diagonal"), 0, 2, self.shots())
        with self.assertRaises(SystemExit):
            LK.subject_of({"subject": "somewhere"})
        self.assertEqual(LK.subject_of({"subject": "left"})[0], 0.22)
        self.assertEqual(LK.subject_of({"focus": [0.5, 0.5, 2.0]}), (0.5, 0.5))
        self.assertIsNone(LK.subject_of({}))

    def test_notes_and_labels_keep_off_the_panel_and_each_other(self):
        for layout in LK.LAYOUTS:
            th = LK.Theme(layout, "night")
            for subject in (None, (0.8, 0.1), (0.2, 0.1), (0.2, 0.85), (0.8, 0.85)):
                for ch in (self.CH, dict(self.CH, panel="top")):
                    lay = LK.chapter_layout(th, ch, 0, 2, self.shots(subject=subject, label=True))
                    for r, at in zip(lay["note_rects"], lay["notes"]):
                        self.assertFalse(LK.overlap(r, lay["rect"]), (layout, subject))
                        self.assertNotEqual(at[:2], lay["label"][:2], (layout, subject))
                        self.assertGreaterEqual(r[0], LK.MARGIN - 1)
                        self.assertLessEqual(r[0] + r[2], W - LK.MARGIN + 1)
                        self.assertGreaterEqual(r[1], 40)
                        self.assertLessEqual(r[1] + r[3], H - 40)
            lay = LK.chapter_layout(th, self.CH, 0, 2, self.shots(subject=(0.85 if th.side != "r" else 0.15, 0.1)))
            self.assertFalse(any(LK.covers(r, (0.85 if th.side != "r" else 0.15, 0.1), 0) for r in lay["note_rects"]))

    def test_a_page_is_whole_beside_the_texts(self):
        for layout in LK.LAYOUTS:
            th = LK.Theme(layout, "night")
            for note in ("Climb", "34 values to pick from", "a rather long note about this very menu page"):
                for ch in (self.CH, dict(self.CH, panel="top")):
                    lay = LK.chapter_layout(th, ch, 0, 2, self.shots(page=True, note=note))
                    for box, r in zip(lay["pages"], lay["note_rects"]):
                        self.assertFalse(LK.overlap(box, lay["rect"]), (layout, note))
                        self.assertFalse(LK.overlap(box, r), (layout, note, box, r))
                        self.assertGreaterEqual(box[2], 0.5 * W)
                        self.assertGreaterEqual(box[3], 0.55 * H)
                        self.assertGreaterEqual(box[0], 0)
                        self.assertLessEqual(box[0] + box[2], W)
                        self.assertGreaterEqual(box[1], 0)
                        self.assertLessEqual(box[1] + box[3], H)
            self.assertEqual(LK.chapter_layout(th, self.CH, 0, 2, self.shots())["pages"], [None] * 3)

    def test_the_title_moves_off_the_hero(self):
        for layout in LK.LAYOUTS:
            th = LK.Theme(layout, "night")
            for subject in ((0.2, 0.5), (0.5, 0.5), (0.8, 0.5)):
                b = LK.title_block(th, TAG, "Stand on the road", 42, view=(subject, None))
                self.assertFalse(LK.covers((b["x"], b["y"], b["w"], b["h"]), subject, 40), (layout, subject))
            self.assertEqual(LK.title_block(th, TAG, "Stand on the road", 42)["side"], th.side)


class UprightAndBoxTest(unittest.TestCase):
    def test_a_box_subject_keeps_the_panel_off_a_close_rider(self):
        head = (0.45, 0.02, 0.7, 1.0)
        self.assertEqual(LK.subject_of({"subject": list(head)}), head)
        top = LK.rect_at("c", "t", 900, 220)
        low = LK.rect_at("l", "b", 500, 220)
        self.assertEqual(LK.place([top, low], [(1.0, head, None)]), 1)

    def test_an_upright_page_takes_the_height_beside_the_panel(self):
        th = LK.theme_for(3, {"layout": "centre"})
        ch = {"time": "01:00", "title": "Phones", "caption": "A caption of an ordinary length for a chapter."}
        shot = {"seconds": 4.0, "subject": None, "detail": None, "note": "a note", "label": False,
                "page": True, "aspect": 390 / 844}
        lay = LK.chapter_layout(th, ch, 0, 2, [shot])
        x, y, w, h = lay["pages"][0]
        self.assertGreater(h, 950)
        self.assertFalse(LK.overlap((x, y, w, h), lay["rect"]))


class TimesTest(unittest.TestCase):
    def test_title_and_end_card_are_on_the_grid_and_readable(self):
        for bpm in (74, 108, 124, 172):
            g = FL.Grid(bpm)
            sc = {"tagline": TAG, "title": "Stand on the road", "outro": "Fewer bumps.", "teaser": "NEXT TIME: more."}
            t = LK.title_seconds(g, sc)
            self.assertAlmostEqual(t / g.bar, round(t / g.bar))
            sub = Subs(LK.Theme("left", "night"))
            got = LK.title_text(sub, sub.theme, g, sc, 42, "2026-12-22", t)
            self.assertGreaterEqual(t - 0.25 - got["tag_in"], FL.read_time(TAG))
            self.assertTrue(g.on_grid(got["land"]))
            e = LK.end_seconds(g, sc, 10)
            self.assertAlmostEqual(e / g.beat, round(e / g.beat))  # the last segment: whole beats
            got = LK.end_text(sub, sub.theme, g, 100 * g.bar, e, 42, "2026-12-22",
                              [(k, "LABEL") for k in range(10)], "co2", sc["outro"], sc["teaser"], num_fmt)
            self.assertEqual(len(got["lands"]), 5)  # ten numbers: a column of two at a time
            steps = [b - a for a, b in zip(got["lands"], got["lands"][1:])]
            self.assertTrue(all(s >= FL.MIN_HOLD_S - 1e-9 for s in steps))
            self.assertTrue(all(g.on_grid(t) for t in got["lands"]))
            self.assertLessEqual(got["lands"][0] - 100 * g.bar, 1.0)  # not empty for long
            words = sc["outro"] + " " + sc["teaser"]
            self.assertGreaterEqual(100 * g.bar + e - got["done"], len(words) / LK.END_READ_CPS)

    def test_the_end_card_is_short(self):
        sc = {"outro": "Fewer bumps, darker rain, and cars with all four wheels down.",
              "teaser": "NEXT TIME: the new build machine gets to work."}
        for bpm in (96, 108, 124, 140, 172):
            e = LK.end_seconds(FL.Grid(bpm), sc, 10)
            self.assertGreaterEqual(e, 7.5, bpm)
            self.assertLessEqual(e, 10.0, bpm)
        self.assertGreaterEqual(LK.end_seconds(FL.Grid(124), dict(sc, end_seconds=14), 10), 14.0)

    def test_a_script_can_make_them_longer_not_unreadable(self):
        g = FL.Grid(120)
        self.assertGreaterEqual(LK.title_seconds(g, {"tagline": TAG, "title_seconds": 2}), 8.0)
        self.assertGreaterEqual(LK.title_seconds(g, {"tagline": "Short.", "title_seconds": 20}), 20.0)


if __name__ == "__main__":
    unittest.main()
