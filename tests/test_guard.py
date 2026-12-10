"""The coordinator guard (ocwart/guard.py): who renders where, the machine
choice and its refusal, and the memory cap's command line. Pure; no machine.

    /usr/bin/python3 -m unittest discover -s tests -p 'test_*.py'   (make test)
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from ocwart import guard as G  # noqa: E402


class CoordinatorTest(unittest.TestCase):
    def test_host_name(self):
        self.assertTrue(G.is_coordinator({}, "deb"))
        self.assertTrue(G.is_coordinator({}, "deb.local"))
        self.assertFalse(G.is_coordinator({}, "marge"))

    def test_env_overrides(self):
        self.assertTrue(G.is_coordinator({"OCW_ART_COORDINATOR": "1"}, "marge"))
        self.assertFalse(G.is_coordinator({"OCW_ART_COORDINATOR": "0"}, "deb"))
        self.assertFalse(G.is_coordinator({"OCW_ART_RENDER_ONLY": "1"}, "deb"))
        self.assertFalse(G.is_coordinator({"OCW_ART_RENDER_ONLY": "1", "OCW_ART_COORDINATOR": "1"}, "deb"))

    def test_render_remote(self):
        self.assertTrue(G.must_render_remote(False, None, {}, "deb"))
        self.assertFalse(G.must_render_remote(True, None, {}, "deb"))      # --local
        self.assertFalse(G.must_render_remote(False, "leela", {}, "deb"))  # --on
        self.assertFalse(G.must_render_remote(False, None, {}, "marge"))
        self.assertFalse(G.must_render_remote(False, None, {"OCW_ART_RENDER_ONLY": "1"}, "deb"))


class ChoiceTest(unittest.TestCase):
    def test_picked_machine(self):
        self.assertEqual(G.choose_render_machine(lambda: "leela", lambda m: True), "leela")

    def test_falls_back_to_the_other(self):
        self.assertEqual(G.choose_render_machine(lambda: "leela", lambda m: m == "marge"), "marge")

    def test_junk_pick_uses_order(self):
        self.assertEqual(G.choose_render_machine(lambda: "", lambda m: True), "marge")
        self.assertEqual(G.choose_render_machine(lambda: "evil", lambda m: True), "marge")

    def test_pick_failure(self):
        def boom():
            raise OSError("no script")
        self.assertEqual(G.choose_render_machine(boom, lambda m: True), "marge")

    def test_refuses_without_machine(self):
        with self.assertRaises(SystemExit) as e:
            G.choose_render_machine(lambda: "marge", lambda m: False)
        self.assertIn("--local", str(e.exception))
        self.assertIn("not allowed", str(e.exception))


class CapTest(unittest.TestCase):
    def test_needs_cap(self):
        deb = "deb"
        self.assertTrue(G.needs_cap("gather", {}, deb))
        self.assertTrue(G.needs_cap("collect", {}, deb))
        self.assertTrue(G.needs_cap("render", {}, deb, local_flag=True))
        self.assertFalse(G.needs_cap("render", {}, deb, remote_render=True))
        self.assertFalse(G.needs_cap("journal", {}, deb))
        self.assertFalse(G.needs_cap("gather", {}, "marge"))
        self.assertFalse(G.needs_cap("gather", {"OCW_ART_CAPPED": "1"}, deb))
        self.assertFalse(G.needs_cap("gather", {"OCW_ART_NO_CAP": "1"}, deb))

    def test_scope_command(self):
        a = G.scope_argv(["gather", "2026-12-09"], "/usr/bin/python3", "/x/diary.py")
        self.assertEqual(a[:4], ["systemd-run", "--user", "--scope", "--quiet"])
        self.assertIn("MemoryMax=6G", a)
        self.assertIn("MemorySwapMax=1G", a)
        self.assertEqual(G.OOM_SCORE_ADJ, "500")
        self.assertEqual(a[-3:], ["/x/diary.py", "gather", "2026-12-09"][-3:])


if __name__ == "__main__":
    unittest.main()
