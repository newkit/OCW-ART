"""Prompts of a day script's `skip_prompts` are shown nowhere (journal,
prompts.*, tokens.json), the day zip holds no withheld file, no disk state;
a chapter's `top` and the script's `sfx_under` (ART-PROJECT 3.25)."""

from __future__ import annotations

import datetime as dt
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from ocwart import core as C
from ocwart import files, gallery, incidents, journal, look, mask, prompts, publish, selection, sfx

DAY = "2026-12-26"


def iso(day: str, hm: str) -> str:
    return dt.datetime.fromisoformat(f"{day}T{hm}:10").astimezone().astimezone(dt.timezone.utc).isoformat()


def said(day, hm, text):
    return json.dumps({"type": "user", "timestamp": iso(day, hm), "message": {"content": text}})


def answered(day, hm, n):
    return json.dumps({"type": "assistant", "timestamp": iso(day, hm), "requestId": f"r{n}",
                       "message": {"id": f"m{n}", "model": "m", "usage": {"output_tokens": 5}}})


class LeftOut(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root = Path(t.name)
        for n in ("hist", "days", "work", "tr"):
            (self.root / n).mkdir()
        (self.root / "days" / f"{DAY}.toml").write_text('skip_prompts = ["10:00"]\n')
        for p in (mock.patch.object(C, "HIST", self.root / "hist"), mock.patch.object(C, "DAYS", self.root / "days"),
                  mock.patch.object(C, "WORK", self.root / "work"),
                  mock.patch.object(prompts, "_secrets", return_value=[]),
                  mock.patch.object(publish, "_secrets", return_value=[]),
                  mock.patch.object(mask, "_secrets", return_value=[])):
            p.start()
            self.addCleanup(p.stop)

    def test_a_skipped_prompt_is_in_no_file(self):
        f = self.root / "tr" / "s.jsonl"
        f.write_text("\n".join([
            said("2026-12-25", "23:50", "words of the day before"), answered(DAY, "00:01", 1),
            said(DAY, "10:00", "the secret shed"), answered(DAY, "10:01", 2),
            said(DAY, "11:00", "make the bikes nicer"), answered(DAY, "11:01", 3)]) + "\n")
        with mock.patch.object(prompts, "transcript_files", return_value=[f]):
            ps = prompts.prompts(DAY)
            tk = prompts.tokens_of(DAY)
        self.assertEqual([p["text"] for p in ps], ["make the bikes nicer"])
        self.assertEqual(prompts.LEFT_OUT[DAY], 1)
        self.assertEqual(set(tk["tasks"]), {"coordination", "coordination: make the bikes nicer"})
        self.assertEqual(tk["total"]["messages"], 3)
        for n in ("prompts.md", "prompts.jsonl"):
            self.assertNotIn("shed", (self.root / "hist" / DAY / n).read_text())

    def test_the_zip_has_no_withheld_file_and_no_disk_state(self):
        d = self.root / "hist" / DAY
        bl = d / "logs" / "build-log"
        bl.mkdir(parents=True)
        for n in ("a.jpg", "b.jpg", "logs/c.log", "logs/101010-build-log-janitor-state.json", "logs/build-log/janitor.jsonl",
                  "logs/build-log/art.log", "logs/build-log/deb.jsonl", "logs/start-room.log"):
            (d / n).write_text("in /home/made-up/src/X\n")
        (bl / "incidents.jsonl").write_text('{"kind": "disk-full"}\n{"kind": "runs-failed"}\n')
        (self.root / "hist" / "withheld.txt").write_text(f"{DAY}/b.jpg # why\n{DAY}/c.log\n")
        out = publish.masked_copy(DAY)
        self.assertEqual(sorted(f.name for f in out.rglob("*") if f.is_file()),
                         ["a.jpg", "incidents.jsonl", "start-room.log"])
        self.assertEqual((out / DAY / "logs" / "start-room.log").read_text(), "in ~/src/X\n")
        self.assertNotIn("disk", (out / DAY / "logs" / "build-log" / "incidents.jsonl").read_text())

    def test_the_gallery_shows_no_withheld_picture(self):
        d = self.root / "hist" / DAY
        d.mkdir(parents=True)
        for n in ("a.jpg", "b.jpg"):
            (d / n).write_text("x")
        (self.root / "hist" / "withheld.txt").write_text(f"{DAY}/b.jpg # why\n")
        self.assertEqual([i["file"] for i in gallery.items_of(DAY, [])[0]], ["a.jpg"])

    def test_a_frozen_day_takes_only_its_selection(self):
        d = self.root / "hist" / DAY
        (d / "logs").mkdir(parents=True)
        for n in ("a.jpg", "b.jpg", "logs/c.log"):
            (d / n).write_text("x")
        rows = self.root / "checked.txt"
        rows.write_text(f"{d}/a.jpg\n{d}/logs/c.log\n{self.root}/days/{DAY}.toml\n")
        self.assertEqual(selection.freeze_list(DAY, rows), 2)
        (d / "late.jpg").write_text("x")  # the collector goes on archiving
        (d / "logs" / "late.log").write_text("x")
        (self.root / "hist" / "SHA256SUMS").write_text(f"{'0' * 64}  ocw-build-history-{DAY}.zip\n")
        self.assertEqual([f.name for f in publish.zip_files(DAY)], ["a.jpg", "c.log"])
        self.assertEqual([i["file"] for i in gallery.items_of(DAY, [])[0]], ["a.jpg"])
        self.assertEqual([m["file"] for m in journal.media_of(DAY)], ["a.jpg"])
        with mock.patch.dict(os.environ, {"OCW_ART_PUBLISH_TARGET": "server"}):
            files.stage(secrets=[])
            self.assertEqual([e["name"] for e in files.read_manifest().values()], [f"{DAY}/a.jpg"])
            selection.thaw(DAY)
            self.assertEqual(len(gallery.items_of(DAY, [])[0]), 3)
            self.assertEqual(selection.freeze_published(DAY), 3)  # a.jpg as published, both logs
            self.assertTrue(selection.on_site(DAY, "a.jpg"))
            page = selection.path_of(DAY).with_name(f"{DAY}.site.txt")
            page.write_text("b.jpg\n")  # narrows the page only
            self.assertEqual(gallery.items_of(DAY, [])[0], [])
            self.assertEqual([m["file"] for m in journal.media_of(DAY)], ["a.jpg"])
            page.unlink()
        self.assertEqual([i["file"] for i in gallery.items_of(DAY, [])[0]], ["a.jpg"])
        self.assertTrue((d / "late.jpg").is_file())
        with self.assertRaises(SystemExit):
            selection.freeze(DAY, ["../2026-12-25/a.jpg"])

    def test_no_sync_sends_nothing(self):
        (self.root / "hist" / DAY).mkdir()
        (self.root / "hist" / DAY / "a.jpg").write_text("x")
        with mock.patch.dict(os.environ, {"OCW_ART_PUBLISH_TARGET": "server"}), \
                mock.patch.object(C, "OUT", self.root / "hist" / "diary"), \
                mock.patch.object(files, "sync") as send, mock.patch.object(files, "variant_videos", return_value=[]):
            publish.publish([DAY], sync=False)
            send.assert_not_called()
        self.assertTrue((self.root / "hist" / f"ocw-build-history-{DAY}.zip").is_file())

    def test_the_journal_leaves_the_disks_out(self):
        with mock.patch.object(incidents, "_jsonl", return_value=[{"kind": "disk-full"}, {"kind": "oom-kill"}]):
            self.assertEqual([e["kind"] for e in incidents.incidents_of(DAY)["auto"]], ["oom-kill"])
            self.assertEqual(len(incidents.incidents_of("2026-12-22")["auto"]), 2)

    def test_private_servers_are_masked_from_day_43(self):
        with mock.patch.object(mask, "_SERVERS", mask._names_re(["test.example.org"])):
            self.assertEqual(mask.mask("on test.example.org", [], day=DAY), "on <server>")
            self.assertEqual(mask.mask("on test.example.org", [], day="2026-12-22"), "on test.example.org")
            self.assertEqual(mask.mask(r"w=https%3A%2F%2Ftest.example.org%2Fx %252Ftest.example.org \ntest.example.org", [], day=DAY),
                             r"w=https%3A%2F%2F<server>%2Fx %252F<server> \n<server>")
            self.assertTrue(mask.private_findings("on test.example.org", [], day=DAY))


class TopAndEffects(unittest.TestCase):
    def test_labels_and_notes_start_below_the_hud(self):
        th = look.Theme("centre", "violet")
        shots = [{"seconds": 4.9, "note": "looking up", "label": True}]
        ch = {"title": "Look up", "caption": "A caption.", "panel": "bottom-centre"}
        plain, low = look.chapter_layout(th, ch, 1, 2, shots), look.chapter_layout(th, dict(ch, top=0.4), 1, 2, shots)
        self.assertLess(plain["label"][1], 0.2 * look.H)
        self.assertGreaterEqual(low["label"][1], 0.4 * look.H)
        self.assertGreaterEqual(low["notes"][0][1], 0.4 * look.H)

    def test_effects_are_lifted_and_stay_under_the_ceiling(self):
        from test_sfx import design
        d, band, bar = design("synthwave", 100, "D")
        music = band.render(28 * bar, [(0.0, "intro"), (4 * bar, "groove"), (12 * bar, "groove"), (20 * bar, "outro")])
        events = [(12.0, "note"), (17.0, "note"), (20.0, "chapter"), (30.0, "note")]
        secs = len(music) / sfx.RATE
        a = sfx.levels(music, *sfx.place(events, d, secs, music), bar)
        d2, _, _ = design("synthwave", 100, "D")
        track, placed = sfx.place(events, d2, secs, music, under=2.5)
        b = sfx.levels(music, track, placed, bar)
        self.assertLess(b["below_music_db_median"], a["below_music_db_median"] - 1)
        self.assertGreaterEqual(b["below_music_db_least"], 1.5)
        self.assertLessEqual(b["effects_peak_db"], sfx.LIFT_CEIL_DB + 0.1)


if __name__ == "__main__":
    unittest.main()
