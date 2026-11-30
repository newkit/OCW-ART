"""The command line (ocwart/cli.py): every command answers -h/--help with its
usage and exit 0, and an unknown option, a stray argument or `publish`
without DAY or --all is an error (exit 2) – none of them touches a file.
(`publish --help` once started a publish of every day: the day zips were
deleted and made again.) Each run gets a temporary archive (OCW_ART_HISTORY),
test-output and a fake OCW checkout with a commit on the day, so a command
that wrongly went ahead would have a day to work on – and would change the
watched folders. No network: no gh, no deploy server.

    /usr/bin/python3 -m unittest discover -s tests -p 'test_*.py'   (make test)
"""

from __future__ import annotations

import contextlib
import io
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(REPO))

from ocwart import cli  # noqa: E402

DAY = "2026-11-14"


def tree_state(root: Path) -> dict:
    """{relative path: (size, mtime_ns)} of every file and folder below root."""
    if not root.exists():
        return {}
    out = {}
    for p in [root, *root.rglob("*")]:
        st = p.lstat()
        out[p.relative_to(root).as_posix()] = (st.st_size if p.is_file() else None, st.st_mtime_ns)
    return out


class CliTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="ocw-art-cli-"))
        cls.hist, cls.out, cls.ocw = cls.tmp / "build-history", cls.tmp / "test-output", cls.tmp / "OCW"
        (cls.hist / DAY).mkdir(parents=True)
        (cls.hist / DAY / "090000-shot.jpg").write_bytes(b"\xff\xd8 fixture")
        (cls.hist / DAY / "journal.json").write_text("{}\n")
        (cls.hist / "diary").mkdir()
        (cls.hist / "diary" / f"ocw-build-history-{DAY}.zip").write_bytes(b"PK old zip")
        (cls.hist / "index.md").write_text("# Build history\n")
        (cls.out / DAY).mkdir(parents=True)
        (cls.out / DAY / "100000-shot.jpg").write_bytes(b"\xff\xd8 not to be gathered")
        cls.ocw.mkdir()
        (cls.ocw / "SPECIFICATION.md").write_text("# Open Cycling World\n")
        env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.org",
               "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.org",
               "GIT_AUTHOR_DATE": f"{DAY}T10:00:00", "GIT_COMMITTER_DATE": f"{DAY}T10:00:00"}
        for cmd in (["init", "-q"], ["add", "SPECIFICATION.md"], ["commit", "-q", "-m", "fixture"]):
            subprocess.run(["git", "-C", str(cls.ocw), *cmd], env=env, check=True, capture_output=True)
        cls.env = {**os.environ, "OCW_REPO": str(cls.ocw), "OCW_ART_HISTORY": str(cls.hist),
                   "OCW_TEST_OUTPUT": str(cls.out), "OCW_TRANSCRIPTS": str(cls.tmp / "no-transcripts"),
                   "OCW_ART_WORKTREES": "", "OCW_ART_JOURNAL": "0", "OCW_ART_NO_MACHINES": "1",
                   "OCW_ART_GH": "0", "OCW_ART_GALLERY": "0", "OCW_ART_LFS": "0",
                   "OCW_ART_PYTHON": sys.executable}
        cls.env.pop("OCW_ART_LOCK_HELD", None)
        # Also this checkout's own build-history/ (the default archive).
        cls.watched = [cls.hist, cls.out, cls.ocw, REPO / "build-history"]

    @classmethod
    def tearDownClass(cls):
        subprocess.run(["rm", "-rf", "--", str(cls.tmp)], check=False)

    def run_untouched(self, *argv: str, script: Path | None = None) -> subprocess.CompletedProcess:
        before = {p: tree_state(p) for p in self.watched}
        time.sleep(0.02)  # an mtime change would be visible
        cmd = [str(script), *argv] if script else [sys.executable, str(REPO / "diary.py"), *argv]
        r = subprocess.run(cmd, env=self.env, capture_output=True, text=True, timeout=60)
        for p, state in before.items():
            self.assertEqual(tree_state(p), state, f"{' '.join(argv)}: {p} was changed\n{r.stdout}{r.stderr}")
        self.assertEqual((self.hist / "diary" / f"ocw-build-history-{DAY}.zip").read_bytes(), b"PK old zip")
        return r

    def assert_help(self, *argv: str, script: Path | None = None):
        r = self.run_untouched(*argv, script=script)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("usage: diary.py " + ("collect" if script else argv[0]), r.stdout)
        return r

    def assert_usage_error(self, *argv: str, needle: str = ""):
        r = self.run_untouched(*argv)
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        self.assertIn(needle, r.stderr)
        return r

    def test_publish_help(self):
        r = self.assert_help("publish", "--help")
        self.assertIn("--all", r.stdout)
        self.assert_help("publish", "-h")
        self.assert_help("publish", DAY, "--help")

    def test_collect_stage_sync_help(self):
        for cmd in ("collect", "stage", "sync"):
            with self.subTest(cmd=cmd):
                self.assert_help(cmd, "--help")
                self.assert_help(cmd, "-h")

    def test_collect_script_help(self):
        """bin/collect.sh --help: the usage before the lock and the status folder."""
        self.assert_help("--help", script=REPO / "bin" / "collect.sh")

    def test_every_command_has_help(self):
        for cmd in cli.COMMANDS:
            with self.subTest(cmd=cmd):
                self.assert_help(cmd, "--help")

    def test_unknown_option(self):
        self.assert_usage_error("publish", "--bogus", needle="unrecognized arguments: --bogus")
        self.assert_usage_error("publish", DAY, "--bogus", needle="--bogus")
        self.assert_usage_error("collect", "--no-sheet", needle="--no-sheet")  # no abbreviations
        self.assert_usage_error("gather", "-x", needle="-x")
        self.assert_usage_error("sync", "--fils", needle="--fils")
        self.assert_usage_error("stage", DAY, needle=DAY)  # takes no DAY
        self.assert_usage_error("publish", "13-11-2026", needle="not a day")
        self.assert_usage_error("frobnicate", needle="unknown command")

    def test_publish_needs_a_day_or_all(self):
        self.assert_usage_error("publish", needle="--all")
        self.assert_usage_error("publish", "--all", DAY, needle="--all")
        self.assert_usage_error("publish", "--videos", DAY, needle="--videos")

    def test_parse(self):
        """In-process: what the commands get once the arguments are good."""
        cmd, a = cli.parse(["publish", DAY, "2026-11-15"])
        self.assertEqual((cmd, a.days, a.all, a.videos), ("publish", [DAY, "2026-11-15"], False, False))
        self.assertTrue(cli.parse(["publish", "--all"])[1].all)
        self.assertTrue(cli.parse(["publish", "--videos"])[1].videos)
        a = cli.parse(["collect", "--no-sheets", "--no-gallery", DAY])[1]
        self.assertEqual((a.sheets, a.no_gallery, a.lfs, a.days), (False, True, None, [DAY]))
        self.assertEqual(cli.parse(["collect"])[1].sheets, None)
        a = cli.parse(["sync", "--site", "--dry-run"])[1]
        self.assertEqual((a.files, a.site, a.dry_run), (False, True, True))
        with self.assertRaises(SystemExit) as e, contextlib.redirect_stderr(io.StringIO()):
            cli.parse(["sync", "--site", "--files"])
        self.assertEqual(e.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
