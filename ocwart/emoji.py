"""Colour emoji as pictures (ART-PROJECT 4.2): libass and drawtext draw no
colour emoji, so the videos overlay Noto Emoji images instead.

The SVGs come from googlefonts/noto-emoji (`2D/svg/`), pinned by commit and
SHA-256 in assets/emoji/emoji.toml and kept in assets/emoji/ (Apache-2.0,
assets/emoji/LICENSE); `fetch()` downloads a missing or changed one again.
`png()` rasterises one with ffmpeg's librsvg into the work folder (cached per
size). `Overlay` places one in a video: at (x, y) – its centre – with a size
in pixels, from `start` to `end` (seconds of that video), with an optional
fade in / out and a pop (scales up from `pop_from` over `pop` seconds).
`graph()` adds overlays to a filter graph (the day video's last step, see
render.py `Ctx.emoji`), `apply()` burns them into one shot's file.

    from ocwart import emoji as E
    E.png("😐")                      # Path of a 256 px PNG (also by name: "neutral")
    ctx.emoji.append(E.Overlay("🎉", x=960, y=400, size=220, start=12.0, end=14.5,
                               fade_in=0.15, fade_out=0.3, pop=0.25))
"""

from __future__ import annotations

import hashlib
import os
import tomllib
import urllib.request
from dataclasses import dataclass
from pathlib import Path

from . import core as C
from .core import ffmpeg, FPS, log

DIR = C.ASSETS / "emoji"
MANIFEST = DIR / "emoji.toml"
VS16 = 0xFE0F  # Noto's file names leave out the emoji presentation selector


def manifest() -> dict:
    return tomllib.loads(MANIFEST.read_text())


def entries() -> list[dict]:
    return manifest()["emoji"]


def file_name(char: str) -> str:
    """Noto's file name of an emoji: emoji_u1f610.svg, sequences joined by
    "_" (emoji_u1f468_200d_1f680.svg), without U+FE0F."""
    return "emoji_u" + "_".join(f"{ord(c):x}" for c in char if ord(c) != VS16) + ".svg"


def lookup(what: str) -> dict:
    """The manifest entry of an emoji, by its character(s) or its name."""
    want = file_name(what) if not what.isascii() else None
    for e in entries():
        if e["name"] == what or e["file"] == want:
            return e
    raise KeyError(f"emoji not in assets/emoji/emoji.toml: {what!r} (add it with its SHA-256)")


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def svg(what: str) -> Path:
    """The checked SVG of an emoji (fetched when missing)."""
    e = lookup(what)
    p = DIR / e["file"]
    if not p.is_file() or _sha(p.read_bytes()) != e["sha256"]:
        fetch([e["char"]])
    return p


def fetch(chars: list[str] | None = None) -> list[str]:
    """Downloads the pinned SVGs that are missing or differ (all, or the given
    ones) and checks their SHA-256; returns the files written."""
    m = manifest()
    base = m["base"].format(commit=m["commit"])
    done = []
    for e in m["emoji"]:
        if chars is not None and e["char"] not in chars and e["name"] not in chars:
            continue
        p = DIR / e["file"]
        if p.is_file() and _sha(p.read_bytes()) == e["sha256"]:
            continue
        with urllib.request.urlopen(base + e["file"], timeout=30) as r:
            data = r.read()
        if _sha(data) != e["sha256"]:
            raise SystemExit(f"emoji {e['name']}: SHA-256 differs from the pinned one; not written")
        p.write_bytes(data)
        done.append(e["file"])
        log(f"emoji: fetched {e['file']}")
    return done


def png(what: str, size: int = 256) -> Path:
    """The emoji as a transparent square PNG of `size` px (cached in the work
    folder; written atomically, so parallel renders can share it)."""
    src = svg(what)
    out = C.WORK / "emoji" / str(size) / (src.stem + ".png")
    if out.is_file():
        return out
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(f".{out.stem}.{os.getpid()}.png")
    ffmpeg("-width", str(size), "-height", str(size), "-i", src, "-frames:v", "1",
           "-pix_fmt", "rgba", tmp)
    tmp.replace(out)
    return out


@dataclass
class Overlay:
    """One emoji in a video: centre (x, y) in pixels of the 1920x1080 frame,
    `size` px, shown from `start` to `end` s; `fade_in` / `fade_out` s of
    alpha fade; `pop` s of scaling from `pop_from` × size up to the size."""
    emoji: str
    x: float
    y: float
    size: int
    start: float
    end: float
    fade_in: float = 0.0
    fade_out: float = 0.0
    pop: float = 0.0
    pop_from: float = 0.3

    def __post_init__(self):
        if self.end <= self.start:
            raise ValueError(f"emoji {self.emoji}: end {self.end} ≤ start {self.start}")
        if self.size < 2:
            raise ValueError(f"emoji {self.emoji}: size {self.size}")
        lookup(self.emoji)

    def chain(self) -> str:
        """The filters on the looped picture (fade, pop) before the overlay."""
        f = ["format=rgba"]
        a, b = self.start, self.end
        if self.pop > 0:
            s0 = max(0.01, min(1.0, self.pop_from))
            k = f"min(1,{s0:.3f}+{1 - s0:.3f}*max(0,t-{a:.3f})/{self.pop:.3f})"
            f.append(f"scale=w='max(2,trunc({self.size}*{k}))':h='max(2,trunc({self.size}*{k}))':eval=frame")
        if self.fade_in > 0:
            f.append(f"fade=t=in:st={a:.3f}:d={self.fade_in:.3f}:alpha=1")
        if self.fade_out > 0:
            f.append(f"fade=t=out:st={max(a, b - self.fade_out):.3f}:d={self.fade_out:.3f}:alpha=1")
        return ",".join(f)

    def place(self) -> str:
        """The overlay filter (centred at x, y; only between start and end)."""
        return (f"overlay=x='{self.x:.1f}-w/2':y='{self.y:.1f}-h/2':eval=frame:eof_action=pass:"
                f"enable='between(t,{self.start:.3f},{self.end:.3f})'")


def graph(overlays: list[Overlay], base: str, first_input: int) -> tuple[list, list[str], str]:
    """Adds `overlays` on top of the filter-graph stream `base` (a label such
    as "[v0]"): returns (the ffmpeg input arguments to append, the filters,
    the output label). Each picture is a `movie` source inside the graph, one
    per emoji and size, so there are no input arguments (`first_input` is
    unused): as `-loop 1 -i` inputs, ffmpeg 7 read the pictures far ahead of
    the video and queued their frames – gigabytes in a whole day video, and
    the final join was killed out of memory (day 29). A movie source is only
    read when the overlay asks for its next frame."""
    if not overlays:
        return [], [], base
    keys: list[tuple[str, int]] = []
    for o in overlays:
        k = (lookup(o.emoji)["file"], o.size)
        if k not in keys:
            keys.append(k)
    filt, users = [], {k: [] for k in keys}
    for i, o in enumerate(overlays):
        users[(lookup(o.emoji)["file"], o.size)].append(i)
    src = {}
    for n, k in enumerate(keys):
        e = next(x for x in entries() if x["file"] == k[0])
        idx = users[k]
        labels = [f"[e{n}s{j}]" for j in range(len(idx))]
        pic = (f"movie=filename='{png(e['char'], k[1])}',loop=loop=-1:size=1,"
               f"setpts=N/({FPS}*TB)")
        if len(idx) > 1:
            pic += f",split={len(idx)}"
        filt.append(pic + "".join(labels))
        for label, i in zip(labels, idx):
            src[i] = label
    prev = base
    for i, o in enumerate(overlays):
        filt.append(f"{src[i]}{o.chain()}[eo{i}]")
        out = f"[ev{i}]"
        filt.append(f"{prev}[eo{i}]{o.place()}{out}")
        prev = out
    return [], filt, prev


def apply(src: Path, overlays: list[Overlay], out: Path, enc: list | None = None):
    """Burns overlays into a video file (times relative to its start), e.g.
    one shot of a concept before it joins the chapter."""
    from .render import ENC
    inputs, filt, last = graph(overlays, "[0:v]", 1)
    if not filt:
        filt, last = ["[0:v]null[ev]"], "[ev]"
    filt.append(f"{last}format=yuv420p[v]")
    ffmpeg("-i", src, *inputs, "-filter_complex", ";".join(filt), "-map", "[v]", "-an",
           "-frames:v", str(round(C.probe_duration(src) * FPS)), *(enc or ENC), out)
