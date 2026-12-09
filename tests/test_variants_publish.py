"""Publishing day-video variants (ART-PROJECT 4.2): only variants whose script
says `publish = true` are published; the first (A) is the day's main video
when there is no regular one; the others are listed beside it.

    /usr/bin/python3 -m unittest discover -s tests -p 'test_*.py'   (make test)
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from ocwart import core, files, gallery, readme  # noqa: E402

DAY = "2026-10-05"


class VariantPublishTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        (root / "days").mkdir()
        out = root / "diary"
        (out / "variants").mkdir(parents=True)
        for v, pub in (("a", True), ("b", True), ("d", False)):
            (out / "variants" / f"ocw-diary-day-05-{DAY}-{v}.mp4").write_bytes(b"x")
            (root / "days" / f"{DAY}-{v}.toml").write_text('title = "t"\n' + ("publish = true\n" if pub else ""))
        for n, v in (("DAYS", root / "days"), ("OUT", out)):
            p = mock.patch.object(core, n, v)
            p.start()
            self.addCleanup(p.stop)
        self.addCleanup(self.tmp.cleanup)

    def test_only_marked_variants(self):
        self.assertEqual([p.name[-5] for p in files.variant_videos()], ["a", "b"])

    def test_variants_are_in_the_videos_folder(self):
        self.assertEqual(files.area_of(files.variant_videos()[0].name), "videos")

    def test_day_links_main_is_a(self):
        with mock.patch.dict("os.environ", {"OCW_ART_PUBLISH_TARGET": "server"}):
            links = gallery.day_links(DAY, None)
        self.assertEqual(links["video"], f"ocw-diary-day-05-{DAY}-a.mp4")
        self.assertEqual(links["variants"], [f"ocw-diary-day-05-{DAY}-b.mp4"])

    def test_regular_video_stays_main(self):
        reg = f"ocw-diary-day-05-{DAY}.mp4"
        names = {reg, f"ocw-diary-day-05-{DAY}-a.mp4", f"ocw-diary-day-05-{DAY}-b.mp4"}
        links = gallery.day_links(DAY, names)
        self.assertEqual(links["video"], reg)
        self.assertEqual(len(links["variants"]), 2)

    def test_label(self):
        self.assertEqual(gallery.variant_label(f"ocw-diary-day-05-{DAY}-b.mp4"), "B")


if __name__ == "__main__":
    unittest.main()
