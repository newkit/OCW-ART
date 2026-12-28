"""Every agent's log below a session's folder is counted once (workflows,
deeper ones), an unknown log is reported, a finished day's numbers are
corrected without touching anything else and never fall (ART-PROJECT 2.4)."""

from __future__ import annotations

import datetime as dt
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from ocwart import collect, co2, journal, mask, prompts
from ocwart import core as C
from ocwart import private as P

DAY = "2026-12-26"
WF = "subagents/workflows/wf_0000aaaa-111"


def answer(n: int, tokens: int, hm: str = "10:00") -> str:
    ts = dt.datetime.fromisoformat(f"{DAY}T{hm}:00").astimezone().isoformat()
    return json.dumps({"type": "assistant", "timestamp": ts, "requestId": f"r{n}",
                       "message": {"id": f"m{n}", "model": "m", "usage": {"output_tokens": tokens}}}) + "\n"


class TokenLogs(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        root = Path(t.name)
        self.hist = root / "hist"
        self.d = self.hist / DAY
        self.d.mkdir(parents=True)
        (root / "days").mkdir()
        proj = root / "tr" / "-src-OCW"
        self.main, self.folder = proj / "sess.jsonl", proj / "sess"
        secrets = [("box.example.net", "<machine>")]
        for p in (mock.patch.object(C, "HIST", self.hist), mock.patch.object(C, "DAYS", root / "days"),
                  mock.patch.object(prompts, "TRANSCRIPTS", str(root / "tr")),
                  mock.patch.object(prompts, "_secrets", return_value=secrets),
                  mock.patch.object(mask, "_secrets", return_value=secrets),
                  mock.patch.object(P, "_RES", P.name_res(["made/shed"])),
                  mock.patch.object(co2, "run_log", return_value=[
                      {"machine": "box.example.net", "start": f"{DAY}T09:00:00+01:00", "seconds": 3600}]),
                  mock.patch.dict(prompts.UNKNOWN_LOGS, clear=True)):
            p.start()
            self.addCleanup(p.stop)
        self.put("../sess.jsonl", answer(1, 1))
        self.agent("subagents/agent-a1", "Paint the bikes", answer(2, 10))

    def put(self, rel: str, text: str):
        f = self.folder / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.resolve().write_text(text)

    def agent(self, rel: str, task: str | None, text: str):
        self.put(rel + ".jsonl", text)
        if task is not None:
            self.put(rel + ".meta.json", json.dumps({"description": task}))

    def workflow(self):
        self.agent(f"{WF}/agent-b1", "Lay the kerbs", answer(3, 100) + answer(2, 10))  # 2: also in a1
        self.agent(f"{WF}/deeper/still/agent-c1", None, answer(4, 1000))
        self.agent(f"{WF}/agent-d1", "Look at box.example.net", answer(5, 10_000))
        self.agent(f"{WF}/agent-e1", "Tidy made/shed", answer(6, 100_000))
        self.put(f"{WF}/journal.jsonl", '{"type": "result", "text": "\\"usage\\" \\"assistant\\""}\n')

    def test_agents_at_any_depth_are_counted_once(self):
        self.workflow()
        t = prompts.tokens_of(DAY)
        self.assertEqual((t["total"]["total"], t["total"]["messages"]), (111_111, 6))
        self.assertEqual(t["tasks"]["agent: Paint the bikes"]["total"], 10)
        self.assertEqual(t["tasks"]["agent: Lay the kerbs"]["total"], 100)
        self.assertEqual(t["tasks"]["agent: agent-c1"]["total"], 1000)
        self.assertEqual(prompts.UNKNOWN_LOGS[DAY], [])
        prompts.tokens(DAY)
        text = (self.d / "tokens.json").read_text()
        kept = json.loads(text)
        self.assertEqual(kept["total"]["total"], 111_111)  # the work counts, its name is left out
        self.assertIn("agent: Look at <machine>", kept["tasks"])
        self.assertNotIn("shed", text)
        self.assertNotIn("box.example.net", text)

    def test_the_checks_of_finished_days_are_one_task(self):
        self.agent(f"{WF}/agent-f1", "privacy2:12-01+02", answer(11, 7))
        self.agent(f"{WF}/agent-f2", "check1:21+22", answer(12, 8))
        self.agent(f"{WF}/agent-f3", "check:causes", answer(13, 9))
        tasks = prompts.tokens_of(DAY)["tasks"]
        self.assertEqual(tasks["agent: check of finished days"]["total"], 15)
        self.assertEqual(tasks["agent: check:causes"]["total"], 9)
        self.assertEqual(len(tasks), 4)

    def test_an_unknown_log_is_reported(self):
        self.put("teams/x/member-1.jsonl", answer(7, 5))
        self.put(f"{WF}/journal.jsonl", answer(8, 5))
        self.put("tool-results/out.jsonl", answer(9, 5))
        self.put("subagents/model-calls/calls.jsonl.record", answer(10, 5))  # known, not counted
        said = []
        with mock.patch.object(prompts, "log", said.append):
            self.assertEqual(prompts.tokens_of(DAY)["total"]["total"], 11)
        self.assertEqual(len(prompts.UNKNOWN_LOGS[DAY]), 2)
        self.assertTrue(any("WARNING" in s and "member-1.jsonl" in s for s in said))

    def test_the_collector_fails_on_an_unknown_log(self):
        with mock.patch.object(C, "TEST_OUTPUT", self.hist.parent / "out"), \
                mock.patch.object(collect, "scan", return_value=[]), mock.patch.object(collect, "gather", return_value=0), \
                mock.patch.object(collect, "incidents", return_value=[]), \
                mock.patch.object(collect, "check_masked", return_value=[]), \
                mock.patch.object(collect, "journal", lambda d: prompts.UNKNOWN_LOGS.update({d: ["x/y.jsonl"]})), \
                mock.patch.dict(os.environ, {"OCW_ART_LFS": "0"}):
            st = collect.collect([DAY], sheets=False, gallery_=False)
        self.assertEqual(st["status"], "failed")
        self.assertIn("y.jsonl", st["errors"][0])

    def write_day(self):
        """The day as published: counted without the workflow's agents."""
        t = prompts.tokens(DAY)
        j = {"day": DAY, "commits": ["a – b"], "tokens": {"total": t["total"], "features": t["features"],
                                                           "co2": co2.summary(t["co2"])}, "images": 3}
        (self.d / "journal.json").write_text(json.dumps(j, indent=1, ensure_ascii=False))
        md = ["# Day", "", "## Commits", "", "box.example.net", "", *journal.token_lines(t), "",
              *co2.journal_lines(t["co2"]), "", "## Prompts", "", "none"]
        (self.d / "journal.md").write_text("\n".join(md) + "\n")
        return t, j, (self.d / "journal.md").read_text()

    def test_recount_corrects_only_the_tokens(self):
        old, j0, md0 = self.write_day()
        self.workflow()
        journal.recount(DAY)
        t = json.loads((self.d / "tokens.json").read_text())
        j = json.loads((self.d / "journal.json").read_text())
        md = (self.d / "journal.md").read_text()
        self.assertEqual(t["total"]["total"], 111_111)
        self.assertEqual(j["tokens"]["total"], t["total"])
        self.assertGreater(t["co2"]["tokens"]["kg"]["central"], old["co2"]["tokens"]["kg"]["central"])
        self.assertEqual({k: v for k, v in j.items() if k != "tokens"}, {k: v for k, v in j0.items() if k != "tokens"})
        self.assertEqual(md.split("## Token usage")[0], md0.split("## Token usage")[0])
        self.assertEqual(md.split("## Prompts")[1], md0.split("## Prompts")[1])
        self.assertEqual(md.count("This day's video still shows the old numbers"), 1)
        for text in (json.dumps(t), json.dumps(j), md.split("## Token usage")[1]):
            self.assertNotIn("shed", text)
            self.assertNotIn("box.example.net", text)
        self.assertEqual(t["video"]["total"], 11)
        journal.recount(DAY)  # again: nothing changes
        self.assertEqual((self.d / "journal.md").read_text(), md)
        self.assertEqual(prompts.tokens(DAY)["video"]["total"], 11)  # a later journal run keeps it

    def test_a_day_never_shrinks_when_its_logs_are_gone(self):
        self.workflow()
        _, _, md = self.write_day()
        for f in self.folder.rglob("agent-*.jsonl"):
            f.unlink()
        said = []
        with mock.patch.object(prompts, "log", said.append):
            t = prompts.tokens(DAY)
        self.assertEqual(t["total"]["total"], 111_111)
        self.assertEqual(json.loads((self.d / "tokens.json").read_text())["total"]["total"], 111_111)
        self.assertTrue(any("WARNING" in s and "kept numbers stay" in s for s in said))
        journal.recount(DAY)
        self.assertEqual((self.d / "journal.md").read_text(), md)
        with mock.patch.dict(os.environ, {"OCW_ART_TOKENS_LOWER": "1"}):
            self.assertEqual(prompts.tokens(DAY)["total"]["total"], 1)


if __name__ == "__main__":
    unittest.main()
