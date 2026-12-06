"""Unit tests of the private hosting repository's counts (ocwart/private.py,
ART-PROJECT 3.16): commits and test runs per day and nothing else – no
commit title, file name or log line reaches the journal; the deploy kit is
the private checkout's; its test output is never an archive source. A
fixture git repository in a temporary directory; no network.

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
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from ocwart import archive, core, files, private  # noqa: E402

DAY = "2026-10-05"
SECRET = "Secret hosted feature title"


def git(repo: Path, *args, date: str | None = None):
    env = dict(os.environ, GIT_AUTHOR_NAME="Ada Rider", GIT_AUTHOR_EMAIL="ada@example.org",
               GIT_COMMITTER_NAME="Ada Rider", GIT_COMMITTER_EMAIL="ada@example.org", TZ="UTC")
    if date:
        env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, env=env)


class PrivateCountsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.repo = self.tmp / "ocw-server"
        self.repo.mkdir()
        git(self.repo, "init", "-q", "-b", "main")
        for i, when in enumerate(["2026-10-04T12:00:00", f"{DAY}T09:00:00", f"{DAY}T15:30:00"]):
            (self.repo / f"secret_module_{i}.rs").write_text("fn hidden() {}\n")
            git(self.repo, "add", ".")
            git(self.repo, "commit", "-q", "-m", f"{SECRET} {i}", date=when)
        log = self.repo / "test-output" / "build-log" / DAY
        log.mkdir(parents=True)
        (log / "runs.jsonl").write_text(
            "\n".join(json.dumps({"machine": "marge", "command": "cargo test secret_module", "exit": 0})
                      for _ in range(4)) + "\nnot json\n")
        self.env = mock.patch.dict(os.environ, {"OCW_SERVER_DIR": str(self.repo), "TZ": "UTC"})
        self.env.start()

    def tearDown(self):
        self.env.stop()
        subprocess.run(["rm", "-rf", str(self.tmp)])

    def test_counts_commits_and_test_runs_of_the_day(self):
        self.assertEqual(private.server_repo(), self.repo.resolve())
        self.assertEqual(private.counts(DAY), {"commits": 2, "test_runs": 4})
        self.assertEqual(private.counts("2026-10-04"), {"commits": 1, "test_runs": 0})

    def test_the_journal_line_holds_counts_only(self):
        text = private.line(private.counts(DAY))
        self.assertEqual(text, "Private hosting repository: 2 commits, 4 test runs (counts only).")
        dump = json.dumps(private.counts(DAY))
        for leak in (SECRET, "secret_module", "cargo test", "marge"):
            self.assertNotIn(leak, text)
            self.assertNotIn(leak, dump)
        self.assertIsNone(private.line({"commits": 0, "test_runs": 0}), "a quiet day: no line")

    def test_without_the_checkout_nothing_is_shown(self):
        with mock.patch.dict(os.environ, {"OCW_SERVER_DIR": str(self.tmp / "missing")}):
            self.assertIsNone(private.counts(DAY))
            self.assertIsNone(private.line(private.counts(DAY)))

    def test_the_deploy_kit_is_the_private_checkouts(self):
        self.assertEqual(files.ocw_kit(), self.repo.resolve() / "scripts" / "deploy-server.sh")
        with self.assertRaises(SystemExit) as e:
            files.sync("files", dry_run=True)
        self.assertIn("private hosting repository", str(e.exception))

    def test_its_test_output_is_never_an_archive_source(self):
        (self.repo / "test-output" / "2026-10-05").mkdir(parents=True)
        with mock.patch.object(core, "TEST_OUTPUT", self.repo / "test-output"), \
                mock.patch.object(core, "WORKTREES", None):
            self.assertEqual(archive.sources(), [])
        own = self.tmp / "OCW" / "test-output"
        own.mkdir(parents=True)
        with mock.patch.object(core, "TEST_OUTPUT", own), mock.patch.object(core, "WORKTREES", None):
            self.assertEqual(archive.sources(), [own])


if __name__ == "__main__":
    unittest.main()
