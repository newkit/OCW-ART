"""The headings' font (OCW spec 3.2.7 *Brand font*): the brand font where
this machine has it, else the open fallback Oswald; never into git, never
into the GitHub Pages zip. Made-up bytes stand in for the private font."""

from __future__ import annotations

import os
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from ocwart import core, fonts, subtitles  # noqa: E402
from test_diary import Fixture  # noqa: E402


class FontsTest(Fixture):
    def setUp(self):
        super().setUp()
        self.brand = self.tmp / "brand"
        self.brand.mkdir()
        self.env2 = mock.patch.dict(os.environ, {"OCW_ART_BRAND_FONTS": str(self.brand)})
        self.env2.start()

    def tearDown(self):
        self.env2.stop()
        super().tearDown()

    def add_brand(self):
        (self.brand / "gobold-uplow.otf").write_bytes(b"made-up brand otf")
        (self.brand / "gobold-uplow.woff2").write_bytes(b"made-up brand woff2")
        (self.brand / "gobold-uplow-italic.woff2").write_bytes(b"made-up brand italic")

    def test_without_the_brand_font_the_titles_use_oswald(self):
        self.assertIsNone(fonts.brand_otf())
        self.assertEqual(fonts.heading_family(), "Oswald")
        header = subtitles.ass_header()
        self.assertIn("Style: Title,Oswald,168,", header)
        self.assertIn("Style: ChTitle,Oswald,", header)
        d = fonts.render_fonts_dir()
        self.assertEqual(sorted(p.name for p in d.iterdir()), ["FiraMono-Regular.ttf", "Oswald-Bold.ttf"])
        self.assertTrue(str(d).startswith(str(core.WORK)))

    def test_with_the_brand_font_the_titles_use_it_by_a_link(self):
        self.add_brand()
        self.assertEqual(fonts.heading_family(), "Gobold Uplow")
        self.assertIn("Style: Title,Gobold Uplow,168,", subtitles.ass_header())
        d = fonts.render_fonts_dir()
        link = d / "gobold-uplow.otf"
        self.assertTrue(link.is_symlink(), "a link, never a copy")
        self.assertEqual(os.readlink(link), str(self.brand / "gobold-uplow.otf"))
        # Gone from the private folder: gone from the render folder.
        (self.brand / "gobold-uplow.otf").unlink()
        self.assertFalse((fonts.render_fonts_dir() / "gobold-uplow.otf").exists())

    def test_the_site_gets_the_brand_font_only_on_the_deploy_server(self):
        self.add_brand()
        with mock.patch.dict(os.environ, {"OCW_ART_PUBLISH_TARGET": "github"}):
            out = self.tmp / "pages" / "assets" / "fonts"
            self.assertEqual(fonts.site_fonts(out), ["Oswald-Bold.ttf"])
            self.assertEqual(sorted(p.name for p in out.iterdir()), ["Oswald-Bold.ttf"])
        with mock.patch.dict(os.environ, {"OCW_ART_PUBLISH_TARGET": "server"}):
            out = self.tmp / "server" / "assets" / "fonts"
            self.assertEqual(fonts.site_fonts(out),
                             ["Oswald-Bold.ttf", "gobold-uplow.woff2", "gobold-uplow-italic.woff2"])
            self.assertFalse((out / "gobold-uplow.otf").exists())

    def test_the_css_names_its_fonts_relative_and_the_fallback(self):
        css = (core.ART / "site" / "gallery.css").read_text()
        self.assertIn("url(fonts/gobold-uplow.woff2)", css)
        self.assertIn("url(fonts/Oswald-Bold.ttf)", css)
        self.assertIn('font-family: "Gobold Uplow", "OCW Heading"', css)
        self.assertNotRegex(css, r"url\(\s*['\"]?(https?:)?//")

    def test_no_private_font_is_tracked(self):
        r = subprocess.run(["git", "-C", str(core.ART), "ls-files", "-z"], capture_output=True)
        if r.returncode != 0 or not r.stdout:
            self.skipTest("no git checkout")
        bad = []
        for rel in (n.decode() for n in r.stdout.split(b"\0") if n):
            low = rel.lower()
            if "gobold" in low or "situjuh" in low:
                bad.append(rel)
            elif low.endswith((".otf", ".ttf", ".ttc", ".woff", ".woff2", ".eot")):
                data = (core.ART / rel).read_bytes().lower()
                if low.endswith((".woff", ".woff2", ".eot")) or b"gobold" in data or \
                        "gobold".encode("utf-16-be") in data:
                    bad.append(rel)
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main()
