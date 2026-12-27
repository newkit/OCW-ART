"""The public day zip leaves the machine samples out, and a queued prompt
made of content blocks is shown as plain text (both seen on day 41)."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest import mock

from ocwart import core as C
from ocwart import archive, mask, prompts, publish


class ZipAndPrompts(unittest.TestCase):
    def test_day_zip_leaves_the_machine_samples_out(self):
        with tempfile.TemporaryDirectory() as t:
            hist, work = Path(t) / "hist", Path(t) / "work"
            logs = hist / "2026-12-22" / "logs" / "build-log"
            logs.mkdir(parents=True)
            (logs / "servers.jsonl").write_text("{}\n")
            (logs / "runs.jsonl").write_text("{}\n")
            (logs / "012218-merge-queue-logs-batch-86-gc.log").write_text("deleted 3 GB\n")
            with mock.patch.object(C, "HIST", hist), mock.patch.object(C, "WORK", work), \
                    mock.patch.object(publish, "_secrets", return_value=[]), \
                    mock.patch.object(publish, "mask", side_effect=lambda s, *a, **k: s):
                stage = publish.masked_copy("2026-12-22")
            names = sorted(f.name for f in stage.rglob("*") if f.is_file())
            self.assertEqual(names, ["runs.jsonl"])
            self.assertTrue((logs / "servers.jsonl").exists(), "the archive keeps it")

    def test_a_machines_free_space_is_not_told_from_day_43_on(self):
        line = "22:31:44 61 GB free (waited 0 s)\n"
        self.assertEqual(mask.mask(line, [], day="2026-12-25"), "22:31:44 <n> GB free (waited 0 s)\n")
        self.assertEqual(mask.mask("(1.6 GB of memory free, 6 GB needed)", [], day="2026-12-26"),
                         "(<n> GB of memory free, 6 GB needed)")
        self.assertEqual(mask.mask(line, [], day="2026-12-22"), line, "as published")
        self.assertEqual(mask.private_findings("<n> GB free", [], day="2026-12-25"), [])
        self.assertEqual(mask.mask("5 free rides", [], day="2026-12-25"), "5 free rides")

    def test_only_the_days_own_build_log_is_the_build_log(self):
        self.assertTrue(archive.is_build_log(Path("t/build-log/2026-12-22/runs.jsonl")))
        self.assertFalse(archive.is_build_log(Path("t/build-log/trial/2026-12-22/runs.jsonl")))

    def test_content_blocks_become_plain_text(self):
        blocks = [{"type": "text", "text": "keep it separate"}, {"type": "image", "source": {}}]
        self.assertEqual(prompts.plain_text(blocks), "keep it separate")
        self.assertEqual(prompts.plain_text("as typed"), "as typed")


if __name__ == "__main__":
    unittest.main()
