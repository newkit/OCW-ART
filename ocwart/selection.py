"""The frozen selection of a day (ART-PROJECT 3.27): once a day passed its
privacy check, exactly the files that were checked go out. The hourly
collector goes on archiving what turns up later for that day (a test run's
output fetched from a build machine), but a file that is not in
build-history/.selection/DAY.txt (local, one path per line, relative to the
day folder) is in no day zip, gallery, publish plan or journal count.

    diary.py freeze DAY --list FILE   the checked files (absolute paths or
                                      paths in the day folder)
    diary.py freeze DAY               the files the day zip would hold now
    diary.py freeze DAY --published   a day published before: its pictures and
                                      videos as in MANIFEST.tsv, its texts as now
    diary.py freeze DAY --off         the selection is put aside (kept as
                                      DAY.txt.off), new files count again

A file DAY.site.txt next to it narrows only what the day's gallery page shows
(a day whose page is older than its files and shall stay as it is).

Without a selection a day takes whatever its folder holds, as before."""

from __future__ import annotations

import re
from pathlib import Path

from . import core as C
from .core import log

_CACHE: dict[Path, tuple[int, frozenset[str]]] = {}


def path_of(day: str) -> Path:
    return C.HIST / ".selection" / f"{day}.txt"


def selected(day: str) -> frozenset[str] | None:
    """The day's frozen files (relative to its folder), None: not frozen."""
    return _read(path_of(day))


def _read(p: Path) -> frozenset[str] | None:
    try:
        stamp = p.stat().st_mtime_ns
    except OSError:
        return None
    hit = _CACHE.get(p)
    if hit is None or hit[0] != stamp:
        hit = _CACHE[p] = (stamp, frozenset(ln for ln in p.read_text().splitlines() if ln))
    return hit[1]


def keeps(day: str, rel: str) -> bool:
    """True when the file may go out: the day is not frozen or lists it."""
    s = selected(day)
    return s is None or rel in s


def on_site(day: str, rel: str) -> bool:
    """keeps(), and on the day's page: DAY.site.txt, where there is one."""
    s = _read(path_of(day).with_name(f"{day}.site.txt"))
    return keeps(day, rel) and (s is None or rel in s)


def freeze(day: str, rels) -> int:
    rels = sorted(set(rels))
    for r in rels:
        if r.startswith("/") or ".." in Path(r).parts:
            raise SystemExit(f"freeze: not a file of the day folder: {r}")
        if not (C.HIST / day / r).is_file():
            raise SystemExit(f"freeze: {day}/{r} is not there")
    p = path_of(day)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text("".join(r + "\n" for r in rels))
    tmp.replace(p)
    _CACHE.pop(p, None)
    log(f"freeze: {day}: {len(rels)} files")
    return len(rels)


def freeze_list(day: str, listing: Path) -> int:
    """From a reviewed list; its lines outside the day folder (the video, the
    day script) have their own way out and are passed over."""
    root = f"{(C.HIST / day).resolve()}/"
    out = []
    for ln in listing.read_text().splitlines():
        ln = ln.strip()
        if ln.startswith(root):
            out.append(ln[len(root):])
        elif ln and not ln.startswith("/"):
            out.append(ln)
    if not out:
        raise SystemExit(f"freeze: {listing} names no file of {day}")
    return freeze(day, out)


def freeze_now(day: str) -> int:
    from .publish import zip_files
    return freeze(day, [f.relative_to(C.HIST / day).as_posix() for f in zip_files(day)])


def freeze_published(day: str) -> int:
    from .files import MEDIA, read_manifest
    from .publish import zip_files
    root = C.HIST / day
    out = {e["name"].split("/", 1)[1] for e in read_manifest().values()
           if e["area"] == "media" and e["name"].startswith(day + "/")}
    if not out:
        raise SystemExit(f"freeze: MANIFEST.tsv has no pictures of {day}: it is not published")
    out = {n for n in out if (root / n).is_file()}
    out |= {f.relative_to(root).as_posix() for f in zip_files(day)
            if not (f.parent == root and f.suffix.lower() in MEDIA)}
    return freeze(day, out)


def thaw(day: str):
    p = path_of(day)
    if p.is_file():
        p.replace(p.with_name(p.name + ".off"))
        _CACHE.pop(p, None)
        log(f"freeze: {day}: off")


def frozen_days() -> list[str]:
    return sorted(p.stem for p in (C.HIST / ".selection").glob("*.txt") if re.fullmatch(r"\d{4}-\d{2}-\d{2}", p.stem))
