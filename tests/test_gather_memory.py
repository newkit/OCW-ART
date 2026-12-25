"""The gather and the journal stay small (ART-PROJECT 5.1): files are read in
pieces, rows one by one, and what is archived already is not opened again.
On 2026-12-25 the collector passed its 6 GB limit and the gather its 10
minutes. A fixture archive; no ffmpeg, no network."""

from __future__ import annotations

import datetime as dt
import json
import os
import struct
import sys
import tracemalloc
import unittest
import zlib
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_diary import DAY, Fixture  # noqa: E402

from ocwart import archive, cli, core, incidents, journal, prompts, seen  # noqa: E402

MB = 1 << 20
_opened: list[str] | None = None


def _hook(event, args):
    if _opened is not None and event == "open":
        _opened.append(str(args[0]))


sys.addaudithook(_hook)


def opened_by(fn) -> list[str]:
    """The paths this process opens while fn runs."""
    global _opened
    _opened = out = []
    try:
        fn()
    finally:
        _opened = None
    return out


def peak_of(fn) -> int:
    tracemalloc.start()
    try:
        fn()
        return tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()


def png(data: int = 100) -> bytes:
    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", b"\0" * 13) + chunk(b"IDAT", b"\x07" * data)
            + chunk(b"IEND", b""))


class GatherMemoryTest(Fixture):
    def src(self, name: str, data: bytes = b"x") -> Path:
        f = self.out / DAY / name
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(data)
        return f

    def names(self) -> list[str]:
        return sorted(f.name for f in (self.hist / DAY).iterdir() if f.is_file())

    def test_a_large_file_is_archived_in_pieces(self):
        self.src("120000-big.png", png(48 * MB))
        with open(self.src("120100-big.wav"), "wb") as f:
            f.truncate(64 * MB)
        self.assertLess(peak_of(lambda: archive.gather(DAY)), 8 * MB)
        self.assertEqual(self.names(), ["120000-big.png", "120100-big.wav"])
        self.assertIn("Creation Time", archive.png_text(self.hist / DAY / "120000-big.png"))

    def test_archived_files_are_not_opened_again(self):
        self.src("120000-a.png", png())
        self.src("120100-b.png", png(200))
        self.src("120200-run.log", b"ok\n")
        archive.gather(DAY)
        archive.gather(DAY)  # reads the stamped copies once
        media = [p for p in opened_by(lambda: self.assertEqual(archive.gather(DAY), 0))
                 if p.endswith((".png", ".log"))]
        self.assertEqual(media, [])
        self.src("120300-c.png", png(300))  # a new one: only this is read
        media = [p for p in opened_by(lambda: self.assertEqual(archive.gather(DAY), 1)) if p.endswith(".png")]
        self.assertTrue(media)
        self.assertEqual([p for p in media if "120300-c" not in p], [])

    def test_a_changed_file_of_the_same_size_and_mtime_is_read_again(self):
        f = self.src("120000-a.jpg", b"one")
        archive.gather(DAY)
        st = f.stat()
        f.write_bytes(b"two")
        os.utime(f, ns=(st.st_atime_ns, st.st_mtime_ns))
        self.assertEqual(archive.gather(DAY), 1)
        self.assertEqual(self.names(), ["120000-a-2.jpg", "120000-a.jpg"])

    def test_a_file_that_vanishes_does_not_stop_the_gather(self):
        self.src("120000-a.jpg", b"one")
        found = archive.scan()
        (self.out / DAY / "120000-a.jpg").unlink()
        b = self.src("120100-b.jpg", b"two")
        found[DAY].append((self.out, b))
        self.assertEqual(archive.gather(DAY, found), 1)
        self.assertEqual(self.names(), ["120100-b.jpg"])

    def test_the_cache_forgets_files_that_are_gone(self):
        f = self.src("120000-a.jpg", b"one")
        archive.gather_days([DAY])
        f.unlink()
        archive.gather_days([DAY])
        with seen.Seen() as s:
            paths = [p for p, in s.db.execute("SELECT path FROM seen")]
        self.assertNotIn(str(f), paths)
        self.assertIn(str(self.hist / DAY / "120000-a.jpg"), paths)

    def test_a_damaged_cache_is_started_again(self):
        self.src("120000-a.jpg", b"one")
        core.WORK.mkdir(parents=True)
        (core.WORK / "seen.sqlite").write_bytes(b"not a database" * 100)
        self.assertEqual(archive.gather(DAY), 1)

    def test_a_grown_big_log_gets_only_its_new_end(self):
        src = self.out / "build-log" / DAY / "servers.jsonl"
        src.parent.mkdir(parents=True)
        src.write_bytes(b'{"n": 1}\n' * 20000)
        copy = self.hist / DAY / "logs" / "build-log" / "servers.jsonl"
        with mock.patch.object(archive, "BIG_LOG", 100_000):
            archive.gather(DAY)
            with open(src, "ab") as f:
                f.write(b'{"n": 2}\n' * 10)
            with mock.patch.object(archive.shutil, "copy2") as whole:
                archive.gather(DAY)
            whole.assert_not_called()
            self.assertEqual(copy.read_bytes(), src.read_bytes())
            src.write_bytes(b'{"n": 3}\n' * 30000)  # rewritten: the whole file
            archive.gather(DAY)
        self.assertEqual(copy.read_bytes(), src.read_bytes())

    def test_gather_without_a_day_takes_today_and_walks_once(self):
        today = dt.date.today().isoformat()
        with mock.patch.object(cli, "all_days", return_value=[DAY]), \
                mock.patch.object(archive, "scan", return_value={}) as scan, \
                mock.patch.object(archive, "gather") as gather:
            cli.run_command("gather", cli.parse(["gather"])[1])
        scan.assert_called_once_with()
        days = [c.args[0] for c in gather.call_args_list]
        self.assertEqual((days[0], days[-1], len(days)), (DAY, today, 3))


class StreamTest(Fixture):
    def test_the_server_samples_are_read_row_by_row(self):
        n = 200
        row = {"time": f"{DAY}T10:00:00", "status": {"machines": [
            {"name": "marge", "online": True}, {"name": "leela", "online": False}], "queue": "q" * 200_000}}
        text = (json.dumps(row) + "\n") * n + "{broken\n"  # 40 MB
        for d in (self.out / "build-log" / DAY, self.hist / DAY / "logs" / "build-log"):
            d.mkdir(parents=True)
            (d / "servers.jsonl").write_text(text)
        got = {}
        self.assertLess(peak_of(lambda: got.update(b=journal.builds_of(DAY))), 8 * MB)
        self.assertEqual((got["b"]["samples"], got["b"]["online"]), (n, {"marge": 1.0, "leela": 0.0}))
        self.assertLess(peak_of(lambda: got.update(
            i=incidents.build_log_incidents(DAY, self.out / "build-log" / DAY))), 8 * MB)
        self.assertEqual([e["kind"] for e in got["i"]], ["machine-offline"])

    def test_transcripts_are_read_line_by_line_and_old_ones_not_at_all(self):
        root = self.tmp / "transcripts"
        d = root / "-src-OCW"
        d.mkdir(parents=True)
        prompts.TRANSCRIPTS = str(root)
        ts = dt.datetime(2026, 11, 14, 12).astimezone().isoformat()
        user = {"type": "user", "timestamp": ts, "message": {"content": "Build a hill \u2028 please 🚲"}}
        usage = {"type": "assistant", "timestamp": ts, "requestId": "r", "message": {
            "id": "m", "model": "x", "usage": {"output_tokens": 7}}}
        noise = json.dumps({"type": "tool", "text": "z" * 200_000}) + "\n"
        (d / "new.jsonl").write_text(json.dumps(user, ensure_ascii=False) + "\n" + json.dumps(usage) + "\n"
                                     + noise * 200)
        old = d / "old.jsonl"
        old.write_text(noise)
        t = dt.datetime(2026, 11, 13, 23).timestamp()
        os.utime(old, (t, t))
        got = {}

        def read():
            got["p"] = prompts.prompts_of(DAY)
            got["t"] = prompts.tokens_of(DAY)
        paths = opened_by(lambda: got.update(peak=peak_of(read)))
        self.assertLess(got["peak"], 8 * MB)
        self.assertEqual(len(got["p"]), 1)
        self.assertEqual(got["t"]["total"]["output"], 7)
        self.assertNotIn(str(old), paths)
        self.assertIn(str(d / "new.jsonl"), paths)


if __name__ == "__main__":
    unittest.main()
