"""Where the art project's files are published (ART-PROJECT §6.4, decided by
the user 2026-11-30: "move all artwork and files to ocw-files … create a
standalone site for the artproject served on ocw-art.newk.it").

`publish_target` (ocw-art.toml / OCW_ART_PUBLISH_TARGET):

  server  (default) the deploy server of OCW (spec 11.6): the files under
          `files_base_url` (https://ocw-files.newk.it/art/), one folder
          per kind – days/ (the day zips and index.md), videos/ (the day and
          diary videos), gallery/ (the gallery zips), media/DAY/ (every
          published picture, video and sound) – each with its SHA256SUMS
          and a plain index; the site (the gallery pages) at `site_base_url`
          (https://ocw-art.newk.it/). The deploy kit's `scripts/deploy-server.sh
          art-sync MACHINE` sends both from build-history/.work/server/.
  github  the former way: the GitHub release `build-history`, Git LFS and
          GitHub Pages (kept for a machine without the deploy server).

`stage()` writes what is published: build-history/.work/server/publish.json
(name → local path, size, SHA-256, per folder; for the kit) and the tracked
build-history/MANIFEST.tsv (every published file with its size, SHA-256,
source and URL). Only what passed the privacy check goes there: the days
whose day zip is published (the end-of-day check ran, ART-PROJECT §2.5), no
withheld file (withheld.txt), no file whose name holds a private pattern;
today's media wait for the day's publish."""

from __future__ import annotations

import json
import os
import re
import subprocess
import urllib.parse
from pathlib import Path

from . import core as C
from .core import ART, AUDIO, IMAGE, log, sha, VIDEO

TARGETS = ("server", "github")
DEFAULT_FILES_URL = "https://ocw-files.newk.it/art/"
DEFAULT_SITE_URL = "https://ocw-art.newk.it/"
DEFAULT_MACHINE = "ocw-web"  # the deploy server's name in config/machines.toml (was "ocw" until 2026-12)
AREAS = ("days", "videos", "gallery", "media")
MEDIA = IMAGE | VIDEO | AUDIO
MANIFEST_NAME = "MANIFEST.tsv"


def setting(key: str, env: str, default):
    """A setting of ocw-art.toml, the environment variable winning."""
    from .lfs import setting as _s
    return _s(key, env, default)


def target() -> str:
    t = str(setting("publish_target", "OCW_ART_PUBLISH_TARGET", "server"))
    if t not in TARGETS:
        raise SystemExit(f"publish_target {t!r}: one of {', '.join(TARGETS)} (ocw-art.example.toml)")
    return t


def on_server() -> bool:
    return target() == "server"


def _slash(u: str) -> str:
    return u if u.endswith("/") else u + "/"


def files_url() -> str:
    return _slash(str(setting("files_base_url", "OCW_ART_FILES_URL", DEFAULT_FILES_URL)))


def site_url() -> str:
    return _slash(str(setting("site_base_url", "OCW_ART_SITE_URL", DEFAULT_SITE_URL)))


def machine() -> str:
    return str(setting("deploy_machine", "OCW_ART_DEPLOY_MACHINE", DEFAULT_MACHINE))


def area_of(name: str) -> str:
    """The folder of a published file by its name (media are DAY/name)."""
    if "/" in name:
        return "media"
    if name.startswith("ocw-build-history-") or name == "index.md":
        return "days"
    if name.startswith("gallery-"):
        return "gallery"
    if name.endswith(".mp4"):
        return "videos"
    raise ValueError(f"no folder for {name}")


def q(name: str) -> str:
    return urllib.parse.quote(name)


def variant_videos() -> list[Path]:
    """The published variants of day videos (ART-PROJECT 4.2): the renders in
    diary/variants/ whose script days/DAY-NAME.toml says `publish = true`
    (all others stay local). They are published like day videos."""
    import tomllib
    out = []
    for p in sorted((C.OUT / "variants").glob("ocw-diary-day-*.mp4")):
        m = re.fullmatch(r"ocw-diary-day-\d+-(\d{4}-\d{2}-\d{2})-([a-z0-9_]+)\.mp4", p.name)
        sc = C.DAYS / f"{m.group(1)}-{m.group(2)}.toml" if m else None
        if sc and sc.is_file() and tomllib.loads(sc.read_text()).get("publish") is True:
            out.append(p)
    return out


def url(name: str, area: str | None = None) -> str:
    """The public URL of a published file (the release's for target github)."""
    if not on_server():
        from .core import ART_GH, RELEASE
        return f"https://github.com/{ART_GH}/releases/download/{RELEASE}/{q(name)}"
    return f"{files_url()}{area or area_of(name)}/{q(name)}"


def folder_url(area: str, sub: str = "") -> str:
    return f"{files_url()}{area}/" + (f"{q(sub)}/" if sub else "")


# ---------------------------------------------------------------- manifest


def manifest_path() -> Path:
    return C.HIST / MANIFEST_NAME


def read_manifest(path: Path | None = None) -> dict[str, dict]:
    """{"area/name": {"area", "name", "size", "sha256", "source", "url"}} of
    MANIFEST.tsv (empty when there is none)."""
    p = path or manifest_path()
    out = {}
    if not p.is_file():
        return out
    for line in p.read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) < 5 or parts[0] == "file":
            continue
        rel, size, h, source, link = parts[:5]
        area, _, name = rel.partition("/")
        out[rel] = {"area": area, "name": name, "size": int(size), "sha256": h, "source": source, "url": link}
    return out


def published_sizes() -> dict[str, int]:
    """{name: bytes} of the published day zips, videos and gallery zips (the
    names the README and the gallery link), from MANIFEST.tsv."""
    return {e["name"]: e["size"] for e in read_manifest().values() if e["area"] != "media"}


def write_manifest(entries: dict[str, dict]):
    from .mask import write_tracked
    lines = ["# The OCW Build Diary's published files (ART-PROJECT §6.4), written by `diary.py publish`:",
             "# every file on the deploy server with its size, SHA-256, where it came from and its URL.",
             "# source: release = was an asset of the GitHub release build-history (moved 2026-11-30),",
             "# lfs = its Git LFS object (the oid is the SHA-256), local = the archive on the dev machine.",
             "file\tsize\tsha256\tsource\turl"]
    for rel in sorted(entries):
        e = entries[rel]
        lines.append(f"{rel}\t{e['size']}\t{e['sha256']}\t{e['source']}\t{e['url']}")
    write_tracked(manifest_path(), "\n".join(lines) + "\n")


# ------------------------------------------------------------------ stage


def sums_file(p: Path) -> dict[str, str]:
    out = {}
    if p.is_file():
        for line in p.read_text().splitlines():
            m = re.match(r"^([0-9a-f]{64}) [ *](.+)$", line.strip())
            if m:
                out[m.group(2)] = m.group(1)
    return out


def lfs_oids() -> dict[str, str]:
    """{DAY/name: sha256} of the archive's media in Git LFS (empty without git-lfs)."""
    r = subprocess.run(["git", "-C", str(C.HIST), "lfs", "ls-files", "-l"], capture_output=True, text=True)
    out = {}
    for line in r.stdout.splitlines() if r.returncode == 0 else []:
        m = re.match(r"^([0-9a-f]{64}) [*-] (?:.*/)?build-history/(\d{4}-\d{2}-\d{2}/[^/]+)$", line)
        if m:
            out[m.group(2)] = m.group(1)
    return out


class Hashes:
    """SHA-256 of local files, cached on size and mtime (build-history/.work/server/hashes.json)."""

    def __init__(self):
        self.path = C.WORK / "server" / "hashes.json"
        try:
            self.data = json.loads(self.path.read_text())
        except (OSError, ValueError):
            self.data = {}

    def __call__(self, p: Path) -> str:
        st = p.stat()
        key = f"{st.st_size}-{st.st_mtime_ns}"
        e = self.data.get(str(p))
        if e and e[0] == key:
            return e[1]
        h = sha(p)
        self.data[str(p)] = [key, h]
        return h

    def save(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.data))
        tmp.replace(self.path)


def published_days(sums: dict[str, str]) -> list[str]:
    """The days whose day zip is published (in SHA256SUMS): their end-of-day
    privacy check ran, so their media may go out."""
    return sorted({m.group(1) for n in sums for m in [re.match(r"ocw-build-history-(\d{4}-\d{2}-\d{2})(?:-videos)?\.zip$", n)]
                   if m})


def stage(gallery_zips: Path | None = None, hashes: Hashes | None = None, secrets=None,
          source_of=None) -> dict:
    """Writes build-history/.work/server/publish.json and MANIFEST.tsv: the
    files to publish, per folder. Returns {area: count} and the bytes."""
    from .archive import withheld
    from .mask import private_findings
    from .selection import keeps
    hashes = hashes or Hashes()
    sums = sums_file(C.HIST / "SHA256SUMS")
    areas: dict[str, dict[str, dict]] = {a: {} for a in AREAS}
    old = read_manifest()
    lfs = lfs_oids()
    mismatched: list[str] = []

    def add(area, name, path: Path, source: str, expect: str | None = None):
        h = hashes(path)
        if expect and h != expect:
            if area != "media":
                raise SystemExit(f"stage: {path.name} does not match SHA256SUMS; not published")
            log(f"stage: {name} differs from its Git LFS object; the archive's file is published")
            mismatched.append(name)
            source = "local"
        src = (source_of(area, name) if source_of else None) or (old.get(f"{area}/{name}") or {}).get("source") \
            or source
        areas[area][name] = {"path": str(path), "size": path.stat().st_size, "sha256": h, "source": src}

    for name, h in sorted(sums.items()):  # the day zips and videos SHA256SUMS lists
        p = next((x for x in (C.HIST / name, C.OUT / name, C.OUT / "variants" / name) if x.is_file()), None)
        if p is None:
            log(f"stage: {name} of SHA256SUMS is not here; left as it is on the server")
            continue
        add(area_of(name), name, p, "local", h)
    if (C.HIST / "index.md").is_file():
        add("days", "index.md", C.HIST / "index.md", "local")
    gz = gallery_zips or (C.WORK / "gallery" / "release")
    for p in sorted(gz.glob("gallery-*.zip")) if gz.is_dir() else []:
        add("gallery", p.name, p, "local")
    held = withheld()
    skipped = []
    for day in published_days(sums):
        folder = C.HIST / day
        for p in sorted(folder.iterdir()) if folder.is_dir() else []:
            rel = f"{day}/{p.name}"
            if not p.is_file() or p.suffix.lower() not in MEDIA or rel in held or not keeps(day, p.name):
                continue
            if private_findings(p.name, secrets):
                skipped.append(rel)
                continue
            add("media", rel, p, "lfs" if rel in lfs else "local", lfs.get(rel))
    hashes.save()
    out = C.WORK / "server"
    out.mkdir(parents=True, exist_ok=True)
    plan = {"files_base_url": files_url(), "site_base_url": site_url(),
            "site": str(C.WORK / "gallery" / "site"), "areas": areas}
    tmp = out / "publish.json.tmp"
    tmp.write_text(json.dumps(plan, indent=0, sort_keys=True))
    tmp.replace(out / "publish.json")
    entries = {f"{a}/{n}": {**e, "url": url(n, a)} for a, files in areas.items() for n, e in files.items()}
    write_manifest(entries)
    counts = {a: len(f) for a, f in areas.items()}
    total = sum(e["size"] for e in entries.values())
    log(f"stage: {counts} ({total / 1e9:.2f} GB)" + (f", {len(skipped)} left out (private name)" if skipped else ""))
    return {"counts": counts, "bytes": total, "skipped": skipped, "lfs_mismatch": mismatched}


# ------------------------------------------------------------------- sync


def ocw_kit() -> Path:
    """The deploy kit: the private checkout's (ocwart/private.py;
    OCW_ART_PRIVATE_DIR, `private_repo` in ocw-art.toml) since 2026-12-06."""
    from .private import private_dir
    d = private_dir()
    if d is None:
        raise SystemExit("no deploy kit: set `private_repo` in ocw-art.toml (or OCW_ART_PRIVATE_DIR)")
    return d / "scripts" / "deploy-server.sh"


def sync(what: str = "all", dry_run: bool = False):
    """The kit's `scripts/deploy-server.sh art-sync MACHINE --art THIS`: the
    staged files (what = "files"), the site ("site") or both ("all")."""
    kit = ocw_kit()
    if not kit.is_file():
        raise SystemExit(f"no {kit}: no deploy kit – the private checkout belongs at {kit.parent.parent} "
                         f"(`private_repo` in ocw-art.toml, or OCW_ART_PRIVATE_DIR)")
    cmd = [str(kit), "art-sync", machine(), "--art", str(ART), "--plan", str(C.WORK / "server" / "publish.json")]
    if what == "files":
        cmd.append("--files")
    elif what == "site":
        cmd.append("--site")
    if dry_run:
        cmd.append("--dry-run")
    log("publish: " + " ".join(cmd[1:3]) + f" ({what})")
    env = dict(os.environ)
    r = subprocess.run(cmd, env=env)
    if r.returncode != 0:
        raise SystemExit(f"art-sync failed (exit {r.returncode}); run `diary.py sync` again to resume")
