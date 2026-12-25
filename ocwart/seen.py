"""What the gather already knows about a file (ART-PROJECT 5.1): its SHA-256
and whether its capture time was checked, kept by path with the file's size
and times in `build-history/.work/seen.sqlite`. A file that did not change is
never opened again. Only a cache: deleting it costs one slow run. It is
committed as it grows, so a run that is stopped keeps what it did."""

from __future__ import annotations

import os
import sqlite3
from pathlib import Path

from . import core as C

COMMIT_EVERY = 100


class Seen:
    def __init__(self):
        path = C.WORK / "seen.sqlite"
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            self.db = self._open(path)
        except sqlite3.DatabaseError:  # a damaged cache: start again
            path.unlink(missing_ok=True)
            self.db = self._open(path)
        self.pending = 0

    @staticmethod
    def _open(path: Path) -> sqlite3.Connection:
        db = sqlite3.connect(path)
        db.execute("CREATE TABLE IF NOT EXISTS seen (kind TEXT, path TEXT, stat TEXT, value TEXT, "
                   "PRIMARY KEY (kind, path)) WITHOUT ROWID")
        return db

    def __enter__(self) -> "Seen":
        return self

    def __exit__(self, *exc):
        self.db.commit()
        self.db.close()

    @staticmethod
    def _stat(path: Path) -> str:
        # The change time too: a copy may keep the old size and mtime.
        st = path.stat()
        return f"{st.st_size}-{st.st_mtime_ns}-{st.st_ctime_ns}"

    def _get(self, kind: str, path: Path, stat: str) -> str | None:
        r = self.db.execute("SELECT stat, value FROM seen WHERE kind = ? AND path = ?", (kind, str(path))).fetchone()
        return r[1] if r and r[0] == stat else None

    def _put(self, kind: str, path: Path, stat: str, value: str):
        self.db.execute("INSERT OR REPLACE INTO seen VALUES (?, ?, ?, ?)", (kind, str(path), stat, value))
        self.pending += 1
        if self.pending >= COMMIT_EVERY:
            self.db.commit()
            self.pending = 0

    def sha(self, path: Path) -> str:
        """The file's SHA-256, read only when the file is new or changed."""
        stat = self._stat(path)  # before reading: a file growing meanwhile is read again next time
        h = self._get("sha", path, stat)
        if h is None:
            h = C.sha(path)
            self._put("sha", path, stat, h)
        return h

    def stamped(self, path: Path) -> bool:
        return self._get("stamp", path, self._stat(path)) is not None

    def set_stamped(self, path: Path):
        self._put("stamp", path, self._stat(path), "1")

    def prune(self):
        """Forgets the files that are gone (removed worktrees)."""
        gone = [(k, p) for k, p in self.db.execute("SELECT kind, path FROM seen") if not os.path.exists(p)]
        self.db.executemany("DELETE FROM seen WHERE kind = ? AND path = ?", gone)
        self.db.commit()
