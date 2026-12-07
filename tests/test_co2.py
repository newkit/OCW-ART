"""Unit tests of the CO2 footprint estimate (ocwart/co2.py, ART-PROJECT
2.4.1): the arithmetic per token kind and model, the machines' part (busy
time from the run log, the coordinator all day), the range, a day without
transcripts or build log, the recompute with new factors, the journal
section and the end card's text. Fixture archives only; no network.

    /usr/bin/python3 -m unittest discover -s tests -p 'test_*.py'   (make test)
"""

from __future__ import annotations

import copy
import datetime as dt
import json
import os
import sys
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

from ocwart import co2, core, render  # noqa: E402
from test_diary import Fixture  # noqa: E402

DAY = "2026-11-20"

# Round factors: every number below can be checked by hand.
F = {
    "version": "test-1",
    "tokens": {"input": [100, 200, 400], "output": [1000, 2000, 4000],
               "cache_write": [100, 250, 500], "cache_read": [1, 20, 100]},
    "models": {"opus": 1.0, "haiku": 0.5, "default": 1.0},
    "datacentre": {"pue": [1.0, 1.25, 1.5], "grid": [200, 400, 500]},
    "grid": {"DE": [300, 350, 400]},
    "machines": {"marge": {"build_w": [100, 200, 300]},
                 "deb": {"build_w": [10, 20, 30], "hours": "day"},
                 "default": {"build_w": [50, 100, 150]}},
    "comparison": {"mode": "rotate", "start": "2026-11-11", "total": "car", "item": [
        {"key": "car", "kg": 0.2, "text": "{n} km by car"},
        {"key": "cow", "kg": 0.5, "text": "a dairy cow burping for {n} hours"},
        {"key": "kettle", "kwh": 0.1, "text": "{n} kettles of tea water boiled"},
    ]},
}


def counts(i=0, o=0, w=0, r=0):
    return {"input": i, "output": o, "cache_write": w, "cache_read": r, "total": i + o + w + r, "messages": 1}


def run(start, seconds, machine="marge", wait=None, log="x.log"):
    return {"start": start, "seconds": seconds, "machine": machine, "wait_s": wait, "log": log, "command": "c"}


class TokensTest(unittest.TestCase):
    def test_each_kind_has_its_own_factor(self):
        # 1 M tokens of each kind, IT energy (before PUE) in kWh.
        for kind, wh in (("input", 200), ("output", 2000), ("cache_write", 250), ("cache_read", 20)):
            c = {kind: 1_000_000}
            self.assertAlmostEqual(co2.tokens_kwh(c, F)[1], wh / 1000)
        self.assertEqual(co2.tokens_kwh(counts(i=1_000_000), F), [0.1, 0.2, 0.4])

    def test_pue_grid_and_model_factor(self):
        t = {"models": {"claude-opus-x": counts(o=1_000_000), "claude-haiku-x": counts(o=1_000_000)}}
        p = co2.tokens_part(t, F)
        # opus: 2 kWh × 1.25 = 2.5 kWh × 400 g = 1.0 kg; haiku half of it.
        self.assertAlmostEqual(p["models"]["claude-opus-x"]["kg"]["central"], 1.0)
        self.assertAlmostEqual(p["models"]["claude-haiku-x"]["kg"]["central"], 0.5)
        self.assertAlmostEqual(p["kwh"]["central"], 3.75)
        self.assertAlmostEqual(p["kg"]["central"], 1.5)
        self.assertEqual(p["model_factor"], 0.75)

    def test_range_multiplies_lows_and_highs(self):
        p = co2.tokens_part({"models": {"opus": counts(r=1_000_000_000)}}, F)
        # 1 B cache reads: 1 / 20 / 100 kWh; × PUE 1 / 1.25 / 1.5; × 0.2 / 0.4 / 0.5 kg/kWh.
        self.assertEqual(p["kwh"], {"low": 1.0, "central": 25.0, "high": 150.0})
        self.assertEqual(p["kg"], {"low": 0.2, "central": 10.0, "high": 75.0})

    def test_tasks_and_features_use_the_days_model_mix(self):
        t = {"models": {"haiku": counts(o=1_000_000)}, "features": {"Art project": counts(o=1_000_000)},
             "tasks": {"agent: x": dict(counts(o=500_000), feature="Art project")}}
        p = co2.tokens_part(t, F)
        self.assertAlmostEqual(p["features"]["Art project"]["central"], p["kg"]["central"])
        self.assertAlmostEqual(p["tasks"]["agent: x"]["central"], p["kg"]["central"] / 2)

    def test_unknown_model_uses_default(self):
        self.assertEqual(co2.model_factor("something-else", F), 1.0)
        self.assertEqual(co2.model_factor("Claude-HAIKU-4", F), 0.5)


class MachinesTest(unittest.TestCase):
    def test_overlapping_runs_count_once_and_waits_not_at_all(self):
        runs = [run("2026-11-20T10:00:00+01:00", 3600),
                run("2026-11-20T10:30:00+01:00", 3600),             # overlaps: until 11:30
                run("2026-11-20T12:00:00+01:00", 3600, wait=1800),   # busy 12:30 – 13:00
                run("2026-11-20T12:00:00+01:00", 600, machine="macos")]
        b = co2.busy_hours(runs)
        self.assertAlmostEqual(b["marge"], 2.0)
        self.assertAlmostEqual(b["macos"], 600 / 3600)

    def test_power_grid_coordinator_all_day_and_default(self):
        runs = [run("2026-11-20T10:00:00+01:00", 7200), run("2026-11-20T10:00:00+01:00", 3600, machine="newbox")]
        m = co2.machines_part(runs, F, 24.0)
        # marge 2 h × 200 W = 0.4 kWh × 350 g = 0.14 kg; deb 24 h × 20 W = 0.48 kWh;
        # newbox (default) 1 h × 100 W = 0.1 kWh.
        self.assertAlmostEqual(m["per_machine"]["marge"]["kwh"]["central"], 0.4)
        self.assertAlmostEqual(m["per_machine"]["marge"]["kg"]["central"], 0.14)
        self.assertEqual(m["per_machine"]["deb"]["hours"], 24.0)
        self.assertTrue(m["per_machine"]["deb"]["all_day"])
        self.assertAlmostEqual(m["per_machine"]["newbox"]["kwh"]["central"], 0.1)
        self.assertAlmostEqual(m["kwh"]["central"], 0.98)
        self.assertAlmostEqual(m["kwh"]["low"], 0.2 + 0.24 + 0.05)
        self.assertAlmostEqual(m["kg"]["high"], (0.6 + 0.72 + 0.15) * 0.4)

    def test_hours_of_today_until_now(self):
        tz = dt.timezone(dt.timedelta(hours=1))
        now = dt.datetime(2026, 11, 20, 6, 30, tzinfo=tz)
        self.assertEqual(co2.day_hours("2026-11-20", now), 6.5)
        self.assertEqual(co2.day_hours("2026-11-18", now), 24.0)
        self.assertEqual(co2.day_hours("2026-11-21", now), 0.0)


class EstimateTest(unittest.TestCase):
    def test_total_is_both_parts_and_comparison(self):
        t = {"models": {"opus": counts(o=1_000_000)}}
        e = co2.estimate(t, [run("2026-11-20T10:00:00+01:00", 3600)], 24.0, F, "2026-11-11")
        self.assertEqual(e["factors_version"], "test-1")
        for lv in co2.LEVELS:
            self.assertAlmostEqual(e["total"]["kg"][lv], e["tokens"]["kg"][lv] + e["machines"]["kg"][lv],
                                   places=3)
        # 1.0 kg model + 0.07 kg marge + 0.168 kg deb = 1.238 kg; / 0.2 kg per km.
        self.assertAlmostEqual(e["total"]["kg"]["central"], 1.238)
        self.assertEqual(e["comparison"]["text"], "about as much as 6.2 km by car")

    def test_rotation_never_repeats_within_the_list_and_is_stable_per_day(self):
        days = [(dt.date(2026, 11, 11) + dt.timedelta(days=i)).isoformat() for i in range(7)]
        keys = [co2.pick(d, F)["key"] for d in days]
        self.assertEqual(keys[:3], ["car", "cow", "kettle"])
        self.assertEqual(len(set(keys[:3])), 3)
        self.assertEqual(keys[3:6], keys[:3])  # the next round in the same order
        self.assertEqual([co2.pick(d, F)["key"] for d in days], keys)  # the same again
        # The shipped list: every item has a factor and {n}, the keys are unique, and
        # a run of as many days as there are items uses each once.
        f = co2.load_factors(core.ART / "co2.toml")
        its = co2.items(f)
        self.assertGreaterEqual(len(its), 10)
        self.assertEqual(len({it["key"] for it in its}), len(its))
        for it in its:
            self.assertIn("{n}", it["text"])
            self.assertTrue(("kg" in it) != ("kwh" in it), it["key"])
        run_ = [co2.pick((dt.date(2026, 12, 1) + dt.timedelta(days=i)).isoformat(), f)["key"]
                for i in range(len(its))]
        self.assertEqual(sorted(run_), sorted(it["key"] for it in its))

    def test_comparison_text_fixed_mode_none_and_total(self):
        kg = {"low": 1, "central": 3.5, "high": 9}
        self.assertEqual(co2.comparison(kg, F, "2026-11-12")["text"], "about as much as a dairy cow burping for 7 hours")
        # kWh items use the German grid's central value (350 g/kWh here): 3.5 kg / 0.035 kg.
        self.assertEqual(co2.comparison(kg, F, "2026-11-13")["text"], "about as much as 100 kettles of tea water boiled")
        self.assertEqual(co2.comparison(kg, F)["key"], "car")  # no day: the total's comparison
        f = copy.deepcopy(F)
        self.assertEqual(co2.comparison({"central": 36.43}, F, "2026-11-13")["text"],
                         "about as much as 1,040 kettles of tea water boiled")  # three digits
        f["comparison"]["mode"] = "kettle"
        self.assertEqual(co2.comparison(kg, f, "2026-11-11")["key"], "kettle")
        f["comparison"]["mode"] = "none"
        self.assertIsNone(co2.comparison(kg, f, "2026-11-11"))
        f["comparison"]["mode"] = "nonsense"
        with self.assertRaises(SystemExit):
            co2.comparison(kg, f, "2026-11-11")

    def test_total_line(self):
        js = [{"tokens": {"co2": {"total": {"kg": {"low": 1, "central": 10, "high": 30}}}}},
              {"tokens": {"co2": {"total": {"kg": {"low": 2, "central": 20, "high": 60}}}}}, {}]
        self.assertEqual(co2.total_line(js, F), "≈ 30 kg CO2e (3.0–90) – about as much as 150 km by car")
        self.assertEqual(co2.total_line([{}], F), "")

    def test_day_without_tokens_or_runs(self):
        e = co2.estimate({"day": DAY, "total": {}}, [], 0.0, F)
        self.assertEqual(e["total"]["kg"]["central"], 0)
        self.assertIsNone(co2.end_card(e))
        self.assertEqual(co2.journal_lines(e), [])
        # Without tokens the machines still count (the coordinator all day).
        e = co2.estimate({"day": DAY, "total": {}}, [], 24.0, F)
        self.assertAlmostEqual(e["total"]["kg"]["central"], 0.168)
        self.assertEqual(e["tokens"]["kg"]["central"], 0)

    def test_text(self):
        self.assertEqual(co2.fmt_kg({"low": 4.83, "central": 12.4, "high": 31.2}), "≈ 12 kg CO2e (4.8–31)")
        self.assertEqual(co2.fmt_num(1234.5), "1,234")
        self.assertEqual(co2.fmt_num(0.1234), "0.12")
        self.assertEqual(co2.fmt_num(0), "0")

    def test_factors_file_is_valid(self):
        f = co2.load_factors(core.ART / "co2.toml")
        self.assertTrue(f["version"])
        self.assertEqual(f["comparison"]["mode"], "rotate")
        for name in ("marge", "leela", "macos", "Win11Builder", "Weela", "deb"):
            self.assertIn(name, f["machines"])

    def test_bad_factors_are_refused(self):
        with self.assertRaises(SystemExit):
            co2._triple([3, 2, 1], "x")


class EndCardTest(unittest.TestCase):
    def journal(self):
        e = co2.estimate({"models": {"opus": counts(o=10_000_000)}}, [], 24.0, F, "2026-11-12")
        return {"commits": [], "merges": 0, "lines_added": 0, "images": 0, "videos": 0, "tests": 0,
                "tokens": {"total": counts(o=10_000_000), "co2": co2.summary(e)}}

    def test_stat_next_to_million_tokens_and_line(self):
        j = self.journal()
        stats = render.end_stats(j, {})
        labels = [s[1] for s in stats]
        self.assertEqual(labels[labels.index("MILLION TOKENS") + 1], "KG CO2e")
        self.assertEqual(stats[labels.index("KG CO2e")][0], 10)  # 10.168 kg (low 2.0 + 0.072)
        self.assertEqual(render.end_co2(j)[2], "≈ 10 kg CO2e (2.1–30) – about as much as a dairy cow burping for 20 hours")

    def test_old_journal_without_estimate(self):
        j = self.journal()
        del j["tokens"]["co2"]
        self.assertNotIn("KG CO2e", [s[1] for s in render.end_stats(j, {})])
        self.assertIsNone(render.end_co2(j))


class RecomputeTest(Fixture):
    def setUp(self):
        super().setUp()
        d = self.hist / DAY
        d.mkdir()
        self.tokens = {"day": DAY, "total": counts(o=1_000_000), "models": {"opus": counts(o=1_000_000)},
                       "features": {"Other": counts(o=1_000_000)}, "tasks": {}}
        (d / "tokens.json").write_text(json.dumps(self.tokens))
        (d / "journal.json").write_text(json.dumps({"day": DAY, "tokens": {"total": self.tokens["total"]}}))
        (d / "journal.md").write_text("# day\n\n## Token usage\n\n1 M tokens.\n\n## Prompts\n\nnone\n")
        bl = self.out / "build-log" / DAY
        bl.mkdir(parents=True)
        (bl / "runs.jsonl").write_text(json.dumps(run(f"{DAY}T10:00:00+01:00", 3600)) + "\n")

    def test_recompute_writes_text_and_follows_new_factors(self):
        e1 = co2.co2(DAY, F)
        t = json.loads((self.hist / DAY / "tokens.json").read_text())
        self.assertEqual(t["co2"]["factors_version"], "test-1")
        self.assertEqual(t["total"], self.tokens["total"])  # the counts stay
        j = json.loads((self.hist / DAY / "journal.json").read_text())
        self.assertEqual(j["tokens"]["co2"]["total"], e1["total"])
        self.assertNotIn("tasks", j["tokens"]["co2"]["tokens"])
        md = (self.hist / DAY / "journal.md").read_text()
        self.assertEqual(md.count(co2.SECTION), 1)
        self.assertLess(md.index("## Token usage"), md.index(co2.SECTION))
        self.assertLess(md.index(co2.SECTION), md.index("## Prompts"))
        self.assertIn("`test-1`", md)
        self.assertIn("| marge | 1.0 busy |", md)

        f2 = copy.deepcopy(F)
        f2["version"] = "test-2"
        f2["tokens"]["output"] = [2000, 4000, 8000]
        e2 = co2.co2(DAY, f2)
        self.assertAlmostEqual(e2["tokens"]["kg"]["central"], 2 * e1["tokens"]["kg"]["central"])
        md = (self.hist / DAY / "journal.md").read_text()
        self.assertEqual(md.count(co2.SECTION), 1)  # replaced, not added
        self.assertIn("`test-2`", md)
        self.assertNotIn("`test-1`", md)
        self.assertTrue(md.rstrip().endswith("none"))

    def test_day_without_tokens_json_or_run_log(self):
        other = "2026-11-21"
        (self.hist / other).mkdir()
        with mock.patch.dict(os.environ, {}):
            e = co2.co2(other, F)
        self.assertEqual(e["tokens"]["kg"]["central"], 0)
        self.assertEqual(list(e["machines"]["per_machine"]), ["deb"])
        self.assertFalse((self.hist / other / "tokens.json").exists())

    def test_runs_from_test_output_and_archive_counted_once(self):
        logs = self.hist / DAY / "logs" / "build-log"
        logs.mkdir(parents=True)
        (logs / "runs.jsonl").write_text(json.dumps(run(f"{DAY}T10:00:00+01:00", 3600)) + "\n"
                                         + json.dumps(run(f"{DAY}T14:00:00+01:00", 1800, log="y.log")) + "\n")
        self.assertEqual(len(co2.run_log(DAY)), 2)


if __name__ == "__main__":
    unittest.main()
