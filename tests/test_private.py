"""Unit tests of private sources (ocwart/private.py, ocwart/mask.py,
ART-PROJECT 3.16, 3.18): nothing of them is collected or counted; from day
27 (2026-12-07) on a line, prompt or commit that mentions one is left out
entirely, while the same word as a public program's name stays; day 26 and
earlier stay as published. Made-up names only; no network.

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

from ocwart import archive, core, files, incidents, journal, mask, private, prompts  # noqa: E402

# A made-up private repository; its NAME is also a made-up public binary.
NAME = "acme-tool"
REPO = "acme-labs/" + NAME
LEAKS = [
    f"i've created the private repo {REPO} for the server and the account",
    f"git clone git@github.com:{REPO}.git",
    f"see https://github.com/{REPO}/pull/3",
    f"pushed to {REPO} (main)",
    f"remote: {NAME}.git",
    f"cd ~/src/{NAME}/scripts && ./deploy.sh",
    f"cd /home/ada/src/{NAME} && git log",
    f"ls /Users/ada/src/{NAME}",
    f"PRIVATE_DIR=../{NAME} make publish",
    rf"D:\src\{NAME}\scripts",
    f"the private {NAME} repo holds the accounts",
    f"the `{NAME}` repository",
    f"the private repository {NAME}",
    f"{REPO.upper()} in capitals",
    # Day 27's forms (no name, or the name as a checkout / a job's title).
    "keep the video as it is but #mask the private repo in the future.",
    "redeploy the server from the privare repo.",
    "agent: Split server/accounts to private repo",
    "agent: Art: mask private repo name",
    "the private hosting repository",
    "| art-mask-private | art-mask | 05:04 | 17:20 | reported |",
    f"| 06:34 | janitor-delete | marge | janitor delete {NAME}-web-compress/target (3.7 GB) |",
    f'"path": "{NAME}-workshop-redirect/target", "bytes": 3658473472',
    rf"deleted {NAME}-old\\target",
    f"checking in ~/src/{NAME}-one-road",  # day 50: a build log's line, nothing after it
    f"cd /home/ada/src/{NAME}-one-road",
    f"no checkout {NAME}-one-road",  # day 45's clean-up logs: nothing after the name
    f'"task": "{NAME} workshop redirect", "event": "merged"',
    f"| {NAME} workshop redirect | workshop | 10:59 | 11:04 | merged |",
]
PUBLIC = [
    f"cargo run -p {NAME} -- --bots 3 --seconds 10 --fast",
    f"systemctl --user restart {NAME}.service",
    f"target/release/{NAME} --listen 0.0.0.0:47800",
    f"/var/tmp/ocw/{NAME}",
    f"{NAME}: a plain public server with hooks",
    f"cargo test -p ocw-world -p ocw-client -p {NAME} 2>&1",
    f"planning: i would like to move {NAME} to its own repository",
    f"the {NAME} crate and the {NAME} binary",
    "the repository of OCW and its other repo",
    f"building (release): {NAME} + ocw-bot on marge",
    f'{{"command": "cargo build --release -p {NAME} -p ocw-bot", "{NAME}": "active"}}',
    f"{NAME} --listen 0.0.0.0:47800 --bots 0",
    f"Fly: {NAME} out of memory after 2.5 h",
    "mask_private_repos = []",
    "private sources are never shown",
    f"releases/{NAME}-linux-x86_64.tar.gz",
]


class Fixture(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.repo = self.tmp / "private-checkout"
        self.repo.mkdir()
        self.hist = self.tmp / "build-history"
        self.days = self.tmp / "days"
        self.hist.mkdir()
        self.days.mkdir()
        self.saved = (core.HIST, core.DAYS, mask._SECRETS, private._RES)
        core.set_history(self.hist)
        core.DAYS = self.days
        mask._SECRETS = []
        private._RES = private.name_res([REPO])
        self.env = mock.patch.dict(os.environ, {"OCW_ART_PRIVATE_DIR": str(self.repo),
                                                  "OCW_ART_NO_MACHINES": "1"})
        self.env.start()

    def tearDown(self):
        self.env.stop()
        core.set_history(self.saved[0])
        core.DAYS, mask._SECRETS, private._RES = self.saved[1:]
        subprocess.run(["rm", "-rf", str(self.tmp)])

    def write(self, path: Path, text: str) -> Path:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path


class PrivateCheckoutTest(Fixture):
    def test_the_deploy_kit_is_the_private_checkouts(self):
        self.assertEqual(files.ocw_kit(), self.repo.resolve() / "scripts" / "deploy-server.sh")
        with self.assertRaises(SystemExit) as e:
            files.sync("files", dry_run=True)
        self.assertIn("private checkout", str(e.exception))
        with mock.patch.dict(os.environ, {"OCW_ART_PRIVATE_DIR": ""}), \
                mock.patch.object(core, "CONFIG", self.tmp / "none.toml"):
            self.assertIsNone(private.private_dir())
            with self.assertRaises(SystemExit):
                files.ocw_kit()

    def test_its_test_output_is_never_an_archive_source(self):
        (self.repo / "test-output" / "2026-10-05").mkdir(parents=True)
        with mock.patch.object(core, "TEST_OUTPUT", self.repo / "test-output"), \
                mock.patch.object(core, "WORKTREES", None):
            self.assertEqual(archive.sources(), [])
        own = self.tmp / "OCW" / "test-output"
        own.mkdir(parents=True)
        with mock.patch.object(core, "TEST_OUTPUT", own), mock.patch.object(core, "WORKTREES", None):
            self.assertEqual(archive.sources(), [own])

    def test_no_counts_of_it_in_the_journal(self):
        self.assertFalse(hasattr(private, "counts"))
        src = (HERE.parent / "ocwart" / "journal.py").read_text()
        self.assertNotIn("counts only", src)


class LeaveOutTest(Fixture):
    def test_every_form_of_the_repository_is_found(self):
        for t in LEAKS:
            self.assertTrue(private.mentions(t), t)
            self.assertEqual(mask.mask(t, []), "", t)
            self.assertIn((1, mask.PRIVATE_KIND), mask.private_findings(t, []))
        self.assertTrue(private.mentions(f"cd {self.repo}/x"), "the configured checkout's path")

    def test_the_public_program_keeps_its_name(self):
        for t in PUBLIC:
            self.assertFalse(private.mentions(t), t)
            self.assertEqual(mask.mask(t, []), t)
            self.assertEqual(mask.private_findings(t, []), [])

    def test_whole_lines_are_left_out_not_reworded(self):
        text = f"| 21:43 | {LEAKS[0]} |\n| 22:25 | {PUBLIC[4]} |\n"
        self.assertEqual(mask.mask(text, []), f"| 22:25 | {PUBLIC[4]} |\n")
        out = mask.mask(text, [])
        self.assertNotIn("private", out)
        self.assertNotIn(REPO, out)

    def test_json_entries_are_left_out_and_stay_valid(self):
        j = {"commits": [{"sha": "a1", "subject": LEAKS[3]}, {"sha": "b2", "subject": PUBLIC[4]}],
             "prompts": [{"time": "21:43", "text": LEAKS[0]}],
             "tasks": {"coordination: " + LEAKS[10]: {"total": 1}, "agent: x": {"total": 2}},
             "note": LEAKS[5]}
        pretty = mask.mask(json.dumps(j, indent=1, ensure_ascii=False) + "\n", [])
        self.assertTrue(pretty.endswith("}\n"))
        self.assertIn("\n", pretty.strip())
        got = json.loads(pretty)
        self.assertEqual(got, {"commits": [{"sha": "b2", "subject": PUBLIC[4]}], "prompts": [],
                               "tasks": {"agent: x": {"total": 2}}, "note": ""})
        one = mask.mask(json.dumps({"task": LEAKS[1], "event": "started"}), [])
        self.assertEqual(json.loads(one), {"task": "", "event": "started"})
        self.assertNotIn("\n", one)

    def test_day_26_and_earlier_stay_as_published(self):
        t = LEAKS[0]
        self.assertEqual(mask.mask(t, [], day="2026-12-06"), t)
        self.assertEqual(mask.private_findings(t, [], day="2026-11-30"), [])
        self.assertEqual(mask.mask(t, [], day="2026-12-07"), "")
        self.assertEqual(mask.mask("cd /home/ada/x", [], day="2026-12-06"), "cd ~/x", "other masks stay")

    def test_journal_leaves_out_commits_and_prompts(self):
        """Through the journal: an OCW commit and a prompt that mention it
        are left out from day 27 on, kept on day 26; no counts line."""
        commits = [{"sha": "a1", "time": "11:00:00", "merge": False, "added": 1, "removed": 0,
                    "subject": LEAKS[3]},
                   {"sha": "b2", "time": "12:25:00", "merge": False, "added": 2, "removed": 0,
                    "subject": PUBLIC[4]}]
        tr = self.tmp / "transcripts" / "-home-ada-src-OCW"
        tr.mkdir(parents=True)
        lines = []
        for day in ("2026-12-06", "2026-12-07"):
            for hh, text in (("11:43", LEAKS[0]), ("11:50", "Ada Rider rides the pilot world")):
                lines.append(json.dumps({"type": "user", "timestamp": f"{day}T{hh}:00Z",
                                         "message": {"role": "user", "content": text}}))
        (tr / "s.jsonl").write_text("\n".join(lines) + "\n")
        out = self.tmp / "test-output"
        out.mkdir()
        empty = {"features": [], "deploys": [], "releases": []}
        with mock.patch.object(prompts, "TRANSCRIPTS", str(self.tmp / "transcripts")), \
                mock.patch.object(core, "TEST_OUTPUT", out), \
                mock.patch.dict(os.environ, {"TZ": "UTC", "OCW_ART_JOURNAL": "0"}), \
                mock.patch.object(journal, "features_for", return_value=empty), \
                mock.patch.object(journal, "day_number", return_value=27):
            for day, n in (("2026-12-07", 1), ("2026-12-06", 2)):
                with mock.patch.object(journal, "commits_of", return_value=[dict(c) for c in commits]):
                    j = journal.journal(day)
                self.assertEqual(len(j["commits"]), n, day)
                self.assertEqual(len(j["prompts"]), n, day)
                self.assertNotIn("private", j)
        new = (self.hist / "2026-12-07" / "journal.md").read_text()
        for leak in (REPO, NAME + " repo", "private"):
            self.assertNotIn(leak, new)
        self.assertIn(PUBLIC[4], new)
        self.assertIn("Ada Rider rides", new)
        self.assertNotIn(REPO, (self.hist / "2026-12-07" / "journal.json").read_text())
        self.assertNotIn(REPO, (self.hist / "2026-12-07" / "tokens.json").read_text())
        self.assertIn(REPO, (self.hist / "2026-12-06" / "journal.json").read_text(), "day 26 as before")


class PromptLineTest(Fixture):
    def test_a_prompt_with_a_listing_that_names_it_is_left_out(self):
        """A pasted directory listing: one line names the checkout; the
        whole prompt is left out (the check works per line)."""
        listing = "see the old folders:\n" + "\n".join(
            f"drwxr-xr-x 4 ada ada 4096 Nov 16 {d}" for d in ("OCW-x", f"{NAME}-roles", "before-HEAD"))
        tr = self.tmp / "transcripts" / "-home-ada-src-OCW"
        tr.mkdir(parents=True)
        lines = [json.dumps({"type": "user", "timestamp": "2026-12-16T11:00:00Z",
                             "message": {"role": "user", "content": t}})
                 for t in (listing, "Ada Rider rides the pilot world")]
        (tr / "s.jsonl").write_text("\n".join(lines) + "\n")
        with mock.patch.object(prompts, "TRANSCRIPTS", str(self.tmp / "transcripts")), \
                mock.patch.dict(os.environ, {"TZ": "UTC"}):
            got = prompts.prompts_of("2026-12-16")
        self.assertEqual([p["text"] for p in got], ["Ada Rider rides the pilot world"])


class LeaveOutCheckTest(Fixture):
    """check-masked (make check, the collector) fails on a mention in a day
    from 2026-12-07 on and passes day 26's published journal."""

    def test_new_days_fail_old_days_pass(self):
        text = f"| 21:43 | {LEAKS[0]} |\n| 22:25 | {PUBLIC[4]} |\n"
        old = self.write(self.hist / "2026-12-06" / "journal.md", text)
        old_script = self.write(self.days / "2026-12-06.toml", f'prompt = "{LEAKS[0]}"\n')
        new = self.write(self.hist / "2026-12-07" / "journal.md", text)
        script = self.write(self.days / "2026-12-07.toml", f'title = "x"\nprompt = "{LEAKS[5]}"\n')
        self.assertEqual(mask.check_masked(), [
            f"2026-12-07/journal.md:1: {mask.PRIVATE_KIND}",
            f"days/2026-12-07.toml:2: {mask.PRIVATE_KIND}"])
        self.assertEqual(mask.check_masked(fix=True), [])
        self.assertEqual(new.read_text(), f"| 22:25 | {PUBLIC[4]} |\n")
        self.assertEqual(script.read_text(), 'title = "x"\n')
        self.assertEqual(old.read_text(), text, "day 26 stays as published")
        self.assertIn(REPO, old_script.read_text())

    def test_written_journals_leave_it_out_from_day_27_on(self):
        mask.write_tracked(self.hist / "2026-12-06" / "journal.md", LEAKS[0] + "\n")
        mask.write_tracked(self.hist / "2026-12-07" / "journal.md", LEAKS[0] + "\nok\n")
        self.assertEqual((self.hist / "2026-12-06" / "journal.md").read_text(), LEAKS[0] + "\n")
        self.assertEqual((self.hist / "2026-12-07" / "journal.md").read_text(), "ok\n")

    def test_media_names_of_new_days(self):
        self.write(self.hist / "2026-12-06" / f"090000-{NAME}.git.png", "x")
        self.write(self.hist / "2026-12-07" / f"090000-clone-{NAME}.git.png", "x")
        found = mask.check_masked()
        self.assertEqual(found, [f"2026-12-07/(name withheld): {mask.PRIVATE_KIND} in the file name"])

    def test_janitor_rows_and_total_leave_out_its_checkouts(self):
        rows = [{"time": "2026-12-07T06:34:06+01:00", "action": "delete", "machine": "marge",
                 "path": f"{NAME}-web-compress/target", "bytes": 3_700_000_000},
                {"time": "2026-12-07T00:34:00+01:00", "action": "delete", "machine": "marge",
                 "path": "OCW-worktree-agent-a/target", "bytes": 73_200_000_000}]
        for day, want in (("2026-12-07", [73.2]), ("2026-12-06", [3.7, 73.2])):
            bl = self.tmp / "bl" / day
            self.write(bl / "janitor.jsonl", "".join(json.dumps(r) + "\n" for r in rows))
            got = incidents.build_log_incidents(day, bl)
            self.assertEqual(sorted(float(e["text"].split("(")[1].split()[0]) for e in got), want)
            self.assertAlmostEqual(incidents.janitor_bytes(got), sum(want))


if __name__ == "__main__":
    unittest.main()
