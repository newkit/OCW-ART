"""Rendering on a build machine (ocwart/remote.py), without the machine: what
gets synced (the dry-run listing), the fetch-back path, the rsync wrapper and
the option checks.

    /usr/bin/python3 -m unittest discover -s tests -p 'test_*.py'   (make test)
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(REPO))

DAY = "2026-12-07"


class RemotePlanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="ocw-art-remote-"))
        h = cls.tmp / "hist"
        (h / DAY / "logs" / "build-log").mkdir(parents=True)
        (h / DAY / "090000-shot.jpg").write_bytes(b"x")
        (h / DAY / "journal.json").write_text(json.dumps({"number": 27}))
        (h / DAY / "logs" / "build-log" / "runs.jsonl").write_text("{}\n")
        (h / DAY / "logs" / "huge.log").write_text("not synced")
        (h / DAY / ".hidden").write_text("x")
        cls.env = {**os.environ, "OCW_ART_HISTORY": str(h), "OCW_REPO": str(cls.tmp), "OCW_ART_RENDER_ONLY": "1"}
        cls.h = h

    @classmethod
    def tearDownClass(cls):
        subprocess.run(["rm", "-rf", "--", str(cls.tmp)], check=False)

    def run_diary(self, *argv):
        return subprocess.run([sys.executable, str(REPO / "diary.py"), *argv], env=self.env,
                              capture_output=True, text=True, timeout=60)

    def test_dry_run_lists_what_is_synced(self):
        r = self.run_diary("render", f"{DAY}-c", "--on", "somewhere", "--dry-run")
        self.assertEqual(r.returncode, 0, r.stderr)
        lines = r.stdout.split()
        self.assertIn("diary.py", lines)
        self.assertIn("ocwart/render.py", lines)
        self.assertIn(f"days/{DAY}-c.toml", lines)
        self.assertNotIn(f"days/{DAY}.toml", lines)
        self.assertIn(f"{(self.h / DAY).relative_to(REPO) if self.h.is_relative_to(REPO) else 'build-history/' + DAY}/090000-shot.jpg", lines)
        self.assertTrue(any(x.endswith("logs/build-log/runs.jsonl") for x in lines))
        self.assertFalse(any(x.endswith("huge.log") for x in lines))
        self.assertFalse(any("__pycache__" in x or x.startswith("ocw-art.toml") for x in lines))
        self.assertFalse(any(x.startswith("config/") for x in lines))  # nothing of OCW's machine config

    def test_options_need_on(self):
        for opt in (["--out", "x.mp4"], ["--dry-run"]):
            r = self.run_diary("render", DAY, *opt)
            self.assertEqual(r.returncode, 2, r.stderr)
        r = self.run_diary("render", DAY, f"{DAY}-a", "--on", "m", "--out", "x.mp4")
        self.assertEqual(r.returncode, 2, r.stderr)

    def test_output_path_and_wrapper(self):
        # core reads the environment once at import, so an earlier test in the
        # same run has fixed HIST / WORK already: patch the module, not os.environ
        from unittest import mock
        from ocwart import core, remote
        for patch in (mock.patch.object(core, "HIST", self.h), mock.patch.object(core, "WORK", self.h / ".work"),
                      mock.patch.object(core, "OUT", self.h / "diary")):
            patch.start()
            self.addCleanup(patch.stop)
        p = remote.output_path(DAY, "c")
        self.assertEqual(p, self.h / "diary" / "variants" / f"ocw-diary-day-27-{DAY}-c.mp4")
        self.assertEqual(remote.output_path(DAY, None), self.h / "diary" / f"ocw-diary-day-27-{DAY}.mp4")
        w = remote.wrapper("leela").read_text()
        self.assertIn("shift", w)
        self.assertIn(" leela ssh ", w)
        self.assertNotIn("-i ", w)  # no key paths: remote.sh owns them


if __name__ == "__main__":
    unittest.main()
