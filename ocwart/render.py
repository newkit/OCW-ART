"""The day video and the diary video (ART-PROJECT §3, §4): contact sheets,
shots, time-lapse, chapters, features roll, end card."""

from __future__ import annotations

import datetime as dt
import fnmatch
import hashlib
import importlib
import json
import os
import subprocess
import random
import re
import shutil
import time
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

from . import co2 as CO2
from . import core as C
from . import emoji as E
from . import features as F
from . import flow as FL
from . import look as LK
from . import sfx as SFX
from .core import ART, DAYS, ffmpeg, FONTS, FPS, H, log, LOGO, now_meta, PINK, probe_duration, RATE, VIDEO, VIOLET, W
from .fonts import render_fonts_dir
from .journal import incident_text, journal, media_of
from .mask import mask
from .music import Music
from .sfx import write_wav
from .subtitles import esc, num_fmt, prompt_lines, Subs

# ------------------------------------------------------------------ frames


def norm_still(src: Path, day: str) -> Path:
    """The image (or a video's middle frame) as a 1920x1080 JPEG: fitted over
    a blurred, darkened copy of itself (no black bars)."""
    out = C.WORK / day / "norm" / (src.name + ".jpg")
    if out.exists():
        return out
    out.parent.mkdir(parents=True, exist_ok=True)
    pre = []
    if src.suffix.lower() in VIDEO:
        pre = ["-ss", f"{max(0.0, probe_duration(src) / 2):.2f}"]
    # Written under a temporary name: variant renders share the cache (4.2).
    tmp = out.with_name(f".{os.getpid()}-{out.name}")
    ffmpeg(*pre, "-i", src, "-frames:v", "1", "-filter_complex", FIT, "-q:v", "3", tmp)
    tmp.replace(out)
    return out


FIT = (
    f"[0:v]split[a][b];"
    f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
    f"boxblur=24:2,eq=brightness=-0.18:saturation=1.2[bg];"
    f"[b]scale={W}:{H}:force_original_aspect_ratio=decrease[fg];"
    f"[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1,format=yuv420p"
)


def sheet(day: str):
    media = [m for m in media_of(day) if m["kind"] != "audio"]
    out = C.WORK / day / "sheets"
    out.mkdir(parents=True, exist_ok=True)
    per = 20
    for i in range(0, len(media), per):
        chunk = media[i : i + per]
        inputs, filt = [], []
        for k, m in enumerate(chunk):
            inputs += ["-i", norm_still(C.HIST / day / m["file"], day)]
            label = m["file"].replace(":", r"\:")[:44]
            filt.append(
                f"[{k}:v]scale=480:270,drawbox=y=240:h=30:color=black@0.7:t=fill,"
                f"drawtext=fontfile={FONTS / 'FiraMono-Regular.ttf'}:text='{label}':"
                f"x=4:y=246:fontsize=15:fontcolor=white[t{k}]"
            )
        for k in range(len(chunk), per):
            filt.append(f"color=black:s=480x270:d=1[t{k}]")
        filt.append("".join(f"[t{k}]" for k in range(per)) + "xstack=inputs=20:layout=" + "|".join(
            f"{(k % 4) * 480}_{(k // 4) * 270}" for k in range(per)
        ) + "[v]")
        target = out / f"sheet-{i // per + 1:02d}.jpg"
        ffmpeg(*inputs, "-filter_complex", ";".join(filt), "-map", "[v]", "-frames:v", "1",
               "-q:v", "4", target)
        log(target)




# ------------------------------------------------------------------- shots

XF = 0.5  # cross-transition between segments, s
ROLL_PAGE_S = 3.6  # a page of the features roll, s
TRANSITIONS = ["pixelize", "slideleft", "circleopen", "wipeup", "smoothleft",
               "radial", "hblur", "squeezeh", "diagtl", "slideup"]
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
       "-r", str(FPS)]


def media_path(day: str, name: str) -> Path:
    """A shot's file: the day folder, else a path in this checkout (e.g.
    assets/logos/ocw-512.png), else one in the OCW checkout."""
    p = C.HIST / day / name
    if p.exists():
        return p
    for root in (ART, C.ROOT):
        p = root / name
        if p.exists():
            return p
    raise SystemExit(f"{day}: shot file not found: {name}")


def seeded(name: str) -> random.Random:
    return random.Random(int(hashlib.md5(name.encode()).hexdigest()[:8], 16))


DETAIL = (96, 54)  # the detail map's cells over the frame


def detail_map(src: Path, day: str):
    """How busy a picture is, cell by cell (look.place puts text where it is
    calm): the brightness steps between neighbouring cells of the picture
    as it is shown, scaled down to 96 x 54. Rows of numbers 0 … 255, or
    None if the picture cannot be read. Cached beside the norm stills."""
    cols, rows = DETAIL
    try:
        cache = C.WORK / day / "detail" / (src.name + ".json")
        if cache.exists():
            return json.loads(cache.read_text())
        still = norm_still(src, day)
        cache.parent.mkdir(parents=True, exist_ok=True)
        raw = cache.with_name(f".{os.getpid()}-{src.name}.gray")
        ffmpeg("-i", still, "-frames:v", "1", "-vf", f"scale={cols}:{rows},format=gray", "-f", "rawvideo", raw)
        px = raw.read_bytes()
        raw.unlink()
        if len(px) < cols * rows:
            return None
        det = []
        for r in range(rows):
            row = []
            for c in range(cols):
                v = px[r * cols + c]
                right = px[r * cols + min(cols - 1, c + 1)]
                down = px[min(rows - 1, r + 1) * cols + c]
                row.append(abs(right - v) + abs(down - v))
            det.append(row)
        tmp = cache.with_name(f".{os.getpid()}-{cache.name}")
        tmp.write_text(json.dumps(det, separators=(",", ":")))
        tmp.replace(cache)
        return det
    except Exception:  # a missing or unreadable picture: no map, the default place
        return None


def page_fit(bg: str, fg: str, dst: str, box: tuple) -> str:
    """A filter chain: the picture `fg` (as it is, any shape) whole and as
    large as it fits in `box` (x, y, w, h of the frame), centred there, over
    a blurred, darkened `bg` (the frame-sized still)."""
    x, y, w, h = box
    return (f"{bg}scale={W}:{H},boxblur=30:3,eq=brightness=-0.22:saturation=0.9[pbg{dst}];"
            f"{fg}scale={w}:{h}:force_original_aspect_ratio=decrease:force_divisible_by=2[pfg{dst}];"
            f"[pbg{dst}][pfg{dst}]overlay={x}+({w}-w)/2:{y}+({h}-h)/2,setsar=1,format=yuv420p[{dst}]")


def page_still(src: Path, seconds: float, out: Path, day: str, box: tuple):
    """A screenshot of a menu or a page (the day script's `page`): shown
    whole and still in the part of the frame the texts leave free (`box`,
    look.chapter_layout), so that no panel or note covers its own text."""
    still = norm_still(src, day)
    n = max(1, round(seconds * FPS))
    loop = ["-loop", "1", "-framerate", str(FPS), "-t", f"{seconds + 1:.3f}"]
    ffmpeg(*loop, "-i", still, *loop, "-i", src, "-filter_complex",
           page_fit("[0:v]", "[1:v]", "v", box), "-map", "[v]", "-frames:v", str(n), *ENC, out)


def kenburns(src: Path, seconds: float, out: Path, day: str, focus=None):
    """A still with a slow zoom and drift (direction from the file name).
    `focus` = [x, y, zoom] (x, y as fractions of the picture): a push in
    towards that point, ending at `zoom` – for a small thing in a big
    screenshot (the day script's `focus`, §4)."""
    still = norm_still(src, day)
    n = max(1, round(seconds * FPS))
    r = seeded(src.name)
    if focus:
        fx, fy, fz = (float(v) for v in focus)
        z = f"{fz * 0.8:.3f}+({fz * 0.2:.3f})*on/{n}"
        x = f"max(0,min(iw-iw/zoom,iw*{fx:.4f}-iw/zoom/2))"
        y = f"max(0,min(ih-ih/zoom,ih*{fy:.4f}-ih/zoom/2))"
    else:
        z0, z1 = (1.0, 1.14) if r.random() < 0.6 else (1.14, 1.0)
        dx, dy = r.choice([-1, 1]) * r.uniform(0.2, 0.5), r.uniform(-0.3, 0.3)
        z = f"{z0}+({z1 - z0})*on/{n}"
        x = f"(iw-iw/zoom)/2*(1+{dx:.3f}*(on/{n}-0.5)*2)"
        y = f"(ih-ih/zoom)/2*(1+{dy:.3f}*(on/{n}-0.5)*2)"
    ffmpeg("-i", still, "-filter_complex",
           f"[0:v]scale=3840:2160,zoompan=z='{z}':x='{x}':y='{y}':d={n}:s={W}x{H}:fps={FPS},"
           f"setsar=1,format=yuv420p[v]",
           "-map", "[v]", "-frames:v", str(n), *ENC, out)


def clip(src: Path, start: float, seconds: float, speed: float, out: Path):
    """A video shot: from `start`, `speed` times faster, fitted to 16:9."""
    n = max(1, round(seconds * FPS))
    dur = probe_duration(src)
    loop = ["-stream_loop", "-1"] if dur and start + seconds * speed > dur else []
    ffmpeg(*loop, "-ss", f"{start:.2f}", "-i", src, "-filter_complex",
           f"[0:v]setpts=PTS/{speed},fps={FPS},{FIT.removeprefix('[0:v]')}[v]",
           "-map", "[v]", "-an", "-frames:v", str(n), *ENC, out)


def split(a: Path, b: Path, seconds: float, out: Path, day: str):
    """Before | after: the left half of one still next to the right half of
    the other, with a bright seam."""
    n = max(1, round(seconds * FPS))
    sa, sb = norm_still(a, day), norm_still(b, day)
    ffmpeg("-loop", "1", "-i", sa, "-loop", "1", "-i", sb, "-filter_complex",
           f"[0:v]crop={W // 2}:{H}:{W // 4}:0[l];[1:v]crop={W // 2}:{H}:{W // 4}:0[r];"
           f"[l][r]hstack,drawbox=x={W // 2 - 4}:y=0:w=8:h={H}:color=0x{PINK}:t=fill,"
           f"zoompan=z='1+0.06*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d=1:s={W}x{H}:fps={FPS},"
           f"setsar=1,format=yuv420p[v]",
           "-map", "[v]", "-frames:v", str(n), *ENC, out)


def split_times(grid: FL.Grid, seconds: float) -> tuple[float, float]:
    """When a before / after shot of `seconds` wipes, from the shot's start:
    (start of the wipe, its length) – the "before" picture holds for about
    two fifths of the shot, to a cut unit; the wipe takes about half a second."""
    u = grid.unit
    hold = max(1, round(seconds * 0.4 / u)) * u
    wipe = max(2, 2 * round(min(0.7, max(0.4, u)) * FPS / 2)) / FPS
    return min(hold, max(u, seconds - wipe - u)), wipe


def before_after(a: Path, b: Path, seconds: float, out: Path, day: str, wipe_at: float, wipe_s: float,
                 box: tuple | None = None):
    """Before, then after, both as whole pictures in the same place: the
    "before" picture holds, a bright seam wipes across from the left and
    leaves the "after" picture; a slow push in over all (the labels are
    text, look.label_text). `wipe_at`: seconds into the file."""
    n = max(1, round(seconds * FPS))
    sa, sb = norm_still(a, day), norm_still(b, day)
    src = ["-loop", "1", "-framerate", str(FPS), "-t", f"{seconds + 1:.3f}"]
    pre = f"fps={FPS},format=yuv420p,settb=AVTB,setsar=1"
    wipe = (f"[a][b]xfade=transition=wiperight:duration={wipe_s:.4f}:offset={wipe_at:.4f}[x];"
            f"[x][2:v]overlay=x='W*(t-{wipe_at:.4f})/{wipe_s:.4f}-5':y=0:eval=frame:"
            f"enable='between(t,{wipe_at:.4f},{wipe_at + wipe_s:.4f})'")
    extra = []
    if box:  # a page: whole and still in its box (page_still), the seam over the frame
        extra = [*src, "-i", a, *src, "-i", b]
        graph = (f"[0:v]{pre}[a0];[1:v]{pre}[b0];[3:v]{pre}[a1];[4:v]{pre}[b1];"
                 f"{page_fit('[a0]', '[a1]', 'a', box)};{page_fit('[b0]', '[b1]', 'b', box)};"
                 f"{wipe},setsar=1,format=yuv420p[v]")
    else:
        graph = (f"[0:v]{pre}[a];[1:v]{pre}[b];{wipe},"
                 f"scale={W * 3 // 2}:{H * 3 // 2},"
                 f"zoompan=z='1+0.035*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d=1:s={W}x{H}:fps={FPS},"
                 f"setsar=1,format=yuv420p[v]")
    ffmpeg(*src, "-i", sa, *src, "-i", sb, "-f", "lavfi", "-i", f"color=c=0x{PINK}:s=10x{H}:r={FPS}", *extra,
           "-filter_complex", graph, "-map", "[v]", "-frames:v", str(n), *ENC, out)


def logo_graph(logos: list, base: str) -> tuple[list[str], str]:
    """The project's logo on top of the stream `base` (after the text layer,
    so it sits on the panels): (x, y) its top left, `size` px, fading in at
    `from` and out before `to` (seconds of the video). Returns the filters
    and the output label. A movie source, read only when asked (4.3)."""
    filt, prev = [], base
    for i, (x, y, size, a, b) in enumerate(logos):
        filt.append(f"movie=filename='{LOGO}',loop=loop=-1:size=1,setpts=N/({FPS}*TB),scale={size}:{size},"
                    f"format=rgba,fade=t=in:st={a:.3f}:d=0.26:alpha=1,"
                    f"fade=t=out:st={max(a + 0.3, b - 0.22):.3f}:d=0.22:alpha=1[lg{i}]")
        filt.append(f"{prev}[lg{i}]overlay=x={x:.0f}:y={y:.0f}:eval=frame:eof_action=pass:"
                    f"enable='between(t,{a:.3f},{b:.3f})'[lv{i}]")
        prev = f"[lv{i}]"
    return filt, prev


def card(seconds: float, out: Path, color: str = VIOLET):
    n = max(1, round(seconds * FPS))
    ffmpeg("-f", "lavfi", "-i", f"color=c=0x{color}:s={W}x{H}:r={FPS}", "-vf",
           "vignette=PI/4,format=yuv420p", "-frames:v", str(n), *ENC, out)


def concat(parts: list[Path], out: Path):
    lst = out.with_suffix(".txt")
    lst.write_text("".join(f"file '{p}'\n" for p in parts))
    ffmpeg("-f", "concat", "-safe", "0", "-i", lst, "-vf",
           f"scale=out_range=tv,format=yuv420p,setsar=1,fps={FPS}", *ENC, out)


def stills_of(day: str, skip=()) -> list[dict]:
    """The day's pictures for the time-lapse: in time order, without review
    sheets and before/after crops, a video only without its own still, and
    without the day script's `timelapse_skip` files (§4; a name or a
    shell pattern such as "*-direction-calibration-*")."""
    media = media_of(day)
    names = {m["file"] for m in media}
    skip = set(skip)
    out = []
    for m in media:
        f = m["file"]
        if f in skip or any(fnmatch.fnmatchcase(f, s) for s in skip) or m["kind"] == "audio" or re.search(r"sheet|before|after|crop|cmp|-first", f):
            continue
        stem = f.rsplit(".", 1)[0]
        if m["kind"] == "video" and ({f"{stem}.png", f"{stem}.jpg"} & names):
            continue
        out.append(m)
    return out


def clock_s(hhmmss: str) -> float:
    """"HH:MM:SS" (or "HH:MM") as seconds of the day."""
    parts = [int(x) for x in str(hhmmss).split(":")[:3] if x.isdigit()]
    return float(sum(v * f for v, f in zip(parts, (3600, 60, 1))))


def timelapse(day: str, out: Path, skip=(), grid: FL.Grid | None = None, head: float = 0.0,
              tail: float = 0.0) -> tuple[float, list[tuple[float, float, dict]]]:
    """The day in a few bars: pictures spread evenly over the day, in time
    order, one per cut unit of the beat grid (flow.timelapse_plan: never more
    than three a second), hard cuts. `head` / `tail`: seconds the first and
    the last picture are longer (the join's overlaps). Returns the duration
    without head and tail and (start, end, picture) for the overlay, from
    the first cut; each picture has `count`, its number among all the day's
    pictures."""
    pics = stills_of(day, skip)
    grid = grid or FL.Grid(108)
    plan = FL.timelapse_plan(grid, len(pics), times=[clock_s(m["time"]) for m in pics])
    lst = out.with_suffix(".txt")
    rows, t, lines = [], 0.0, []
    f0 = FL.frame(-head)
    for k, (i, d) in enumerate(plan):
        m = dict(pics[i], count=i + 1)
        p = norm_still(C.HIST / day / m["file"], day)
        a = t if k else -head
        b = t + d + (tail if k == len(plan) - 1 else 0.0)
        frames = FL.frame(b) - FL.frame(a)
        lines.append(f"file '{p}'\nduration {frames / FPS:.5f}\n")
        rows.append((t, t + d, m))
        t += d
    lines.append(f"file '{norm_still(C.HIST / day / pics[plan[-1][0]]['file'], day)}'\n")
    lst.write_text("".join(lines))
    ffmpeg("-f", "concat", "-safe", "0", "-i", lst, "-vf",
           f"fps={FPS},eq=saturation=1.1:contrast=1.03,vignette=PI/5,format=yuv420p",
           "-frames:v", str(FL.frame(t + tail) - f0), *ENC, out)
    return t, rows


def mosaic(day: str, seconds: float, out: Path, skip=()):
    """The end card's background: 24 of the day's pictures, dimmed."""
    pics = stills_of(day, skip)
    pick = [pics[round(i * (len(pics) - 1) / 23)] for i in range(24)]
    inputs, filt = [], []
    for k, m in enumerate(pick):
        inputs += ["-i", norm_still(C.HIST / day / m["file"], day)]
        filt.append(f"[{k}:v]scale=320:180[t{k}]")
    filt.append("".join(f"[t{k}]" for k in range(24)) + "xstack=inputs=24:layout=" + "|".join(
        f"{(k % 6) * 320}_{(k // 6) * 180}" for k in range(24)) + ",scale=1920:720[m]")
    n = max(1, round(seconds * FPS))
    tile = out.with_name(out.stem + "-tile.jpg")
    ffmpeg(*inputs, "-filter_complex", ";".join(filt), "-map", "[m]", "-frames:v", "1", tile)
    ffmpeg("-loop", "1", "-i", tile, "-filter_complex",
           f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
           f"eq=brightness=-0.36:saturation=0.75,boxblur=6:2,"
           f"zoompan=z='1.12-0.1*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d=1:s={W}x{H}:fps={FPS},"
           f"vignette=PI/4,format=yuv420p[v]",
           "-map", "[v]", "-frames:v", str(n), *ENC, out)


# ------------------------------------------------------------------ render


def end_co2(j: dict) -> tuple[int, str, str] | None:
    """The CO2 estimate on the end card (ART-PROJECT 2.4.1): (kg, label, the
    line under the numbers with the range, the parts and the comparison)."""
    return CO2.end_card((j.get("tokens") or {}).get("co2"))


def end_stats(j: dict, sc: dict) -> list[tuple[int, str]]:
    """The end card's numbers of the day: (value, label), in order. The day
    script's `stats` ([[value, "LABEL"], …], §4) replaces them, e.g. on a
    day without a build."""
    if sc.get("stats"):
        return [(int(v), str(label)) for v, label in sc["stats"]]
    stats = [
        (j["commits"].__len__(), "COMMITS"),
        (j["merges"], "MERGES"),
        (j["lines_added"], "LINES WRITTEN"),
        (j["images"] + j["videos"], "PICTURES & VIDEOS"),
    ]
    if sc.get("tests") or j["tests"]:
        stats.append((int(sc.get("tests") or j["tests"]), "TESTS PASSING"))
    if j.get("prompts"):
        stats.append((j.get("prompt_count") or len(j["prompts"]), "PROMPTS"))
    if (j.get("tokens") or {}).get("total", {}).get("total"):
        stats.append((round(j["tokens"]["total"]["total"] / 1e6), "MILLION TOKENS"))
    co2 = end_co2(j)
    if co2:
        # Next to the tokens (ART-PROJECT 2.4.1): the day's estimate, central kg.
        stats.append(co2[:2])
    b = j.get("builds") or {}
    if b.get("runs"):
        stats.append((b["runs"], "BUILD RUNS"))
        stats.append((round(b["seconds"] / 3600), "BUILD HOURS"))
    if b.get("cargo_s"):
        # The compile time (cargo) of the day's runs (user 2026-11-16: "record
        # also compile time"), in minutes: a day compiles a few hours.
        stats.append((round(b["cargo_s"] / 60), "COMPILE MINUTES"))
    return stats


VARIANT_RE = re.compile(r"(\d{4}-\d{2}-\d{2})(?:-([a-z0-9][a-z0-9_]{0,23}))?")


def split_variant(arg: str) -> tuple[str, str | None]:
    """"2026-12-07" → ("2026-12-07", None); "2026-12-07-a" → ("2026-12-07",
    "a"): an alternative day video (4.2), script days/2026-12-07-a.toml."""
    m = VARIANT_RE.fullmatch(arg)
    if not m:
        raise SystemExit(f"not a day or day variant: {arg} (YYYY-MM-DD or YYYY-MM-DD-NAME)")
    return m.group(1), m.group(2)


def script_path(day: str, variant: str | None = None) -> Path:
    return C.DAYS / (f"{day}-{variant}.toml" if variant else f"{day}.toml")


def load_script(day: str, variant: str | None = None) -> dict:
    p = script_path(day, variant)
    if not p.exists():
        raise SystemExit(f"no script for {day}{'-' + variant if variant else ''}: write "
                         f"days/{p.name} (see docs/ART-PROJECT.md §4)")
    return tomllib.loads(p.read_text())


def video_path(day: str, num: int, variant: str | None = None) -> Path:
    """The day video's file; a variant's goes to diary/variants/ (never
    chained into the diary, published or shown in the README)."""
    if variant:
        return C.OUT / "variants" / f"ocw-diary-day-{num:02d}-{day}-{variant}.mp4"
    return C.OUT / f"ocw-diary-day-{num:02d}-{day}.mp4"


def journal_for(day: str, variant: str | None) -> dict:
    """The day's journal: written anew for the regular video; a variant
    reads the written (masked) journal.json, so parallel variant renders
    never write the tracked files (4.2)."""
    if not variant and not os.environ.get("OCW_ART_RENDER_ONLY"):
        return journal(day)  # (a render machine without the OCW checkout reads the written one)
    p = C.HIST / day / "journal.json"
    if not p.is_file():
        return journal(day)
    for _ in range(3):
        try:
            return json.loads(p.read_text())
        except ValueError:  # being rewritten by the collector right now
            time.sleep(2)
    return json.loads(p.read_text())


# ---------------------------------------------------------------- concepts


@dataclass
class Ctx:
    """What a render knows and collects (4.2): the concept modules get it.

    Times are seconds of the finished video. `segs`: (file, seconds, music
    section) in order; `at()` is where the next one starts (segments overlap
    by `xf`). `sub`: the ASS text layer; `sfx`: (time, kind) with kind a
    job of ocwart.sfx ("open", "chapter", "move", "note", "count", "end"; the
    old names "bell", "ding", "whoosh", "pop", "tick" give the same sounds)
    or a list of samples at RATE (mono floats), optionally a third item, the
    gain;
    `emoji`: emoji.Overlay on the finished video; `duck`: (start, end, music
    level) for the music; `audio`: (file, start, gain) sounds mixed in."""
    day: str
    variant: str | None
    sc: dict
    j: dict
    work: Path
    out: Path
    module: object = None
    xf: float = XF
    sub: Subs = field(default_factory=Subs)
    sfx: list = field(default_factory=list)
    emoji: list = field(default_factory=list)
    duck: list = field(default_factory=list)
    audio: list = field(default_factory=list)
    segs: list = field(default_factory=list)
    starts: list = field(default_factory=list)
    chapters: list = field(default_factory=list)
    ch_shots: list = field(default_factory=list)  # per chapter: [(seconds, shot, start)]
    ch0: int = 0
    tl_rows: list = field(default_factory=list)
    roll: list = field(default_factory=list)  # the features roll's pages
    # The beat-grid timeline of the standard video (3.3); a concept that
    # joins its own segments leaves them empty and gets the uniform `xf`.
    lines: list = field(default_factory=list)   # where each segment is first seen whole: a bar line
    trans: list = field(default_factory=list)   # per segment: (kind, seconds) of the transition into it
    marked: list = field(default_factory=list)  # per segment: the music leads into it (fill, riser)
    total: float = 0.0
    parts: list = field(default_factory=list)   # plan_standard()'s segments
    logos: list = field(default_factory=list)   # the logo over the text: (x, y, size, from, to), video times
    title_view: tuple | None = None             # (subject, detail map) of the hero picture (look.place)
    ch_layout: dict = field(default_factory=dict)  # per chapter: look.chapter_layout()
    band: object = None                         # music.Music of the day
    sound: dict = field(default_factory=dict)   # the measured mix (soundtrack())

    @property
    def num(self) -> int:
        return int(self.j["number"])

    @property
    def bpm(self) -> int:
        return int(self.sc.get("bpm", 108))

    @property
    def beat(self) -> float:
        return 60.0 / self.bpm

    @property
    def grid(self) -> FL.Grid:
        return FL.Grid(self.bpm)

    @property
    def theme(self) -> LK.Theme:
        return LK.theme_for(self.num, self.sc)

    def music_band(self) -> Music:
        if self.band is None:
            self.band = Music(bpm=self.bpm, key=self.sc.get("key", "C"), seed=self.num,
                              style=self.sc.get("style"), mode=self.sc.get("mode"))
        return self.band

    def at(self) -> float:
        return sum(d - self.xf for _, d, _ in self.segs)

    def timeline(self) -> float:
        """Fills `starts`; returns the total length."""
        if self.trans:  # laid out on the beat grid already (plan_standard)
            return self.total
        self.starts, t = [], 0.0
        for _, d, _ in self.segs:
            self.starts.append(t)
            t += d - self.xf
        return t + self.xf

    def hook(self, name: str):
        return getattr(self.module, name, None) if self.module else None


def concept(sc: dict):
    """The day script's concept module (`concept = "NAME"` →
    ocwart/concepts/NAME.py), or None (4.2)."""
    name = sc.get("concept")
    if not name:
        return None
    if not re.fullmatch(r"[a-z][a-z0-9_]*", str(name)):
        raise SystemExit(f"concept: not a module name: {name!r}")
    return importlib.import_module(f"ocwart.concepts.{name}")


def flicker(paths: list[Path], seconds: float, out: Path, day: str, period: float,
            at: float = 0.0, zoom: float = 0.04):
    """Two or more pictures alternating every `period` s (a beat) in one shot;
    `at`: the shot's start in the video, so the swaps fall on the beat grid
    (the first picture holds until the next beat). A slow push in over all."""
    n = max(1, round(seconds * FPS))
    stills = [norm_still(p, day) for p in paths]
    first = (period - (at % period)) % period or period
    lines, t, k = [], 0.0, 0
    while t < seconds:
        d = min(first if k == 0 else period, seconds - t)
        lines.append(f"file '{stills[k % len(stills)]}'\nduration {d:.4f}\n")
        t += d
        k += 1
    lines.append(f"file '{stills[(k - 1) % len(stills)]}'\n")
    lst = out.with_suffix(".txt")
    lst.write_text("".join(lines))
    ffmpeg("-f", "concat", "-safe", "0", "-i", lst, "-vf",
           f"fps={FPS},scale={W * 2}:{H * 2},zoompan=z='1+{zoom}*on/{n}':x='(iw-iw/zoom)/2':"
           f"y='(ih-ih/zoom)/2':d=1:s={W}x{H}:fps={FPS},setsar=1,format=yuv420p",
           "-frames:v", str(n), *ENC, out)


CHAT_TOP, CHAT_LINE_PX, CHAT_WHO_PX, CHAT_GAP_PX = 120, 52, 50, 34


def chat_layout(lines: list, seconds: float, start: float = 0.0) -> list[dict]:
    """Where and when each line of a chat card appears: lines are [who, text]
    or [who, text, emoji]; "YOU" (and "USER") on the left, everyone else on
    the right; one after the other over the first 70 % of the shot, then
    all held. Returns dicts with who, text (wrapped for the bubble), emoji,
    left, y (top of the name), text_y, t (appears), x_emoji, y_emoji."""
    out, y = [], CHAT_TOP
    step = (seconds * 0.7 - 0.3) / max(1, len(lines))
    for i, line in enumerate(lines):
        who, text = str(line[0]), str(line[1])
        em = str(line[2]) if len(line) > 2 and line[2] else None
        wrapped = prompt_lines(mask(text), width=46, lines=3)
        rows = wrapped.count("\\N") + 1
        left = who.upper() in ("YOU", "USER")
        # The bubble's width, estimated (Lato Semibold 38: ~15 px a character).
        w = max(len(r) for r in wrapped.replace("\\N", "\n").split("\n")) * 15 + 40
        out.append({"who": who, "text": wrapped, "emoji": em, "left": left, "y": y,
                    "text_y": y + CHAT_WHO_PX, "t": start + 0.3 + i * step,
                    "x_emoji": 60 + w + 70 if left else 1860 - w - 70,
                    "y_emoji": y + CHAT_WHO_PX + rows * CHAT_LINE_PX // 2})
        y += CHAT_WHO_PX + rows * CHAT_LINE_PX + 30 + CHAT_GAP_PX
    return out


def chat_subs(ctx: "Ctx", lines: list, start: float, seconds: float):
    """A chat card's text (4.2): the bubbles in the prompt style, a tap each,
    an emoji beside a bubble when the line has one."""
    end = start + seconds - 0.15
    for b in chat_layout(lines, seconds, start):
        an, x = ("\\an7", 60) if b["left"] else ("\\an9", 1860)
        ctx.sub.add(b["t"], end, "PromptWho", f"{{{an}\\pos({x},{b['y']})\\fad(80,150)}}{esc(b['who'].upper())}")
        ctx.sub.add(b["t"], end, "Prompt", f"{{{an}\\pos({x},{b['text_y']})\\fad(80,150)}}{b['text']}")
        ctx.sfx.append((b["t"], "note"))
        if b["emoji"]:
            ctx.emoji.append(E.Overlay(b["emoji"], b["x_emoji"], b["y_emoji"], 110, b["t"] + 0.1, end,
                                       fade_out=0.15, pop=0.2))


def render(day: str, variant: str | None = None) -> Path:
    """The day video from days/DAY.toml, or a variant from
    days/DAY-VARIANT.toml (4.2) into diary/variants/."""
    sc = load_script(day, variant)
    j = journal_for(day, variant)
    work = C.WORK / day / (f"render-{variant}" if variant else "render")
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    ctx = Ctx(day=day, variant=variant, sc=sc, j=j, work=work, out=video_path(day, int(j["number"]), variant),
              module=concept(sc), xf=float(sc.get("xfade", XF)))
    ctx.sub.theme = ctx.theme
    if ctx.hook("setup"):
        ctx.module.setup(ctx)
    if ctx.hook("render"):  # the concept makes the whole video itself (with assemble())
        return ctx.module.render(ctx)
    standard_segments(ctx)
    total = ctx.timeline()
    standard_text(ctx)
    if ctx.hook("overlay"):
        ctx.module.overlay(ctx)
    return assemble(ctx, total)


def render_shot(ctx: Ctx, shot: dict, secs: float, out: Path, at: float):
    day = ctx.day
    shots = getattr(ctx.module, "SHOTS", {}) if ctx.module else {}
    if shot.get("kind"):
        if shot["kind"] not in shots:
            raise SystemExit(f"{day}: shot kind {shot['kind']!r} not in the concept's SHOTS")
        shots[shot["kind"]](ctx, shot, secs, out, at)
    elif "split" in shot:
        a, b = shot["split"]
        if ctx.trans:  # before, a wipe, after; `_wipe`: (seconds into the file, length), plan_standard
            before_after(media_path(day, a), media_path(day, b), secs, out, day, *shot["_wipe"],
                         box=shot.get("_page"))
        else:
            split(media_path(day, a), media_path(day, b), secs, out, day)
    elif "flicker" in shot:
        period = float(shot.get("beats", 1)) * ctx.beat
        flicker([media_path(day, f) for f in shot["flicker"]], secs, out, day, period, at,
                float(shot.get("zoom", 0.04)))
    elif "card" in shot or "chat" in shot:
        card(secs, out, shot.get("color", ctx.theme.c["card"] if ctx.trans else VIOLET))
    else:
        src = media_path(day, shot["file"])
        if src.suffix.lower() in VIDEO:
            clip(src, float(shot.get("start", 0)), secs, float(shot.get("speed", 1)), out)
        elif shot.get("_page"):
            page_still(src, secs, out, day, shot["_page"])
        else:
            kenburns(src, secs, out, day, shot.get("focus"))


def chapter_number(ctx: Ctx, ci: int) -> tuple[int, int]:
    """(k, n): the chapter is the k-th (from 0) of n chapters with a title."""
    titled = [c for c in ctx.chapters if c.get("title")]
    ch = ctx.chapters[ci]
    return (titled.index(ch) if ch in titled else ci), (len(titled) or 1)


def picture_aspect(p: Path) -> float | None:
    """Width / height of a picture, None if ffprobe cannot read it."""
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height", "-of", "csv=p=0:s=x", str(p)], capture_output=True, text=True)
    try:
        w, h = (int(x) for x in r.stdout.strip().split("x")[:2])
        return w / h
    except ValueError:
        return None


def shot_view(day: str, shot: dict, secs: float) -> dict:
    """What look.chapter_layout needs to know of a shot: its subject (the
    day script's `subject` or `focus`), how busy the picture is where
    (detail_map; not for cards, concept shots or a zoom to a `focus`), its
    note, whether it has a label and whether it is a `page`."""
    det = None
    if not shot.get("kind") and not shot.get("focus") and not shot.get("page"):
        name = shot["split"][1] if "split" in shot else shot["flicker"][-1] if "flicker" in shot else shot.get("file")
        if name:
            det = detail_map(media_path(day, name), day)
    plain = "file" in shot or "split" in shot
    aspect = None
    if shot.get("page") and plain:
        name = shot["split"][1] if "split" in shot else shot["file"]
        p = media_path(day, name)
        if p.suffix.lower() not in VIDEO:
            aspect = picture_aspect(p)
    return {"aspect": aspect, "seconds": secs, "subject": LK.subject_of(shot), "detail": det, "note": shot.get("note"),
            "label": "split" in shot or float(shot.get("speed", 1)) > 1,
            "page": bool(shot.get("page")) and plain and not shot.get("kind")
            and Path(str(shot.get("file", "x.jpg"))).suffix.lower() not in VIDEO}


def plan_standard(ctx: Ctx) -> list[dict]:
    """The standard video laid out on the beat grid (3.3), before anything
    is rendered: one dict per segment – kind (title, timelapse, chapter,
    roll, end), section (the music's), line (the bar line where it is first
    seen whole), seconds (whole bars), trans ((kind, seconds) of the
    transition into it), marked (the music leads into it with a fill or a
    riser), head / tail (the overlaps of the join, in the segment's file);
    a chapter also has `shots`, the seconds of each shot. Fills ctx.lines,
    trans, marked, starts, total and parts."""
    g, sc, j, day = ctx.grid, ctx.sc, ctx.j, ctx.day
    skip = sc.get("timelapse_skip", [])
    parts: list[dict] = [{"kind": "title", "section": "intro", "seconds": LK.title_seconds(g, sc)}]
    if sc.get("timelapse", True):
        pics = stills_of(day, skip)
        if pics:
            parts.append({"kind": "timelapse", "section": "drive",
                          "seconds": sum(d for _, d in FL.timelapse_plan(g, len(pics)))})
    chapters = sc.get("chapter", [])
    figures = FL.chapter_figures(len(chapters), ctx.num)
    for ci, ch in enumerate(chapters):
        keep = "script" in (sc.get("pace"), ch.get("pace"))
        secs = FL.chapter_plan(g, ch["shots"], (ctx.num, ci), LK.chapter_min_seconds(g, ch),
                               figure=figures[ci], keep=keep)
        parts.append({"kind": "chapter", "section": ch.get("section", "groove"), "seconds": sum(secs),
                      "shots": secs, "ci": ci})
    roll = F.roll_pages(j.get("features") or [], width=74) if sc.get("features_roll", True) else []
    if roll:
        page_s = g.bars_up(ROLL_PAGE_S) * g.bar
        parts.append({"kind": "roll", "section": "groove", "seconds": page_s * len(roll), "page_s": page_s,
                      "pages": roll})
    parts.append({"kind": "end", "section": "outro",
                  "seconds": LK.end_seconds(g, sc, len(end_stats(j, sc)))})
    t = 0.0
    for p in parts:
        p["line"] = t
        t += p["seconds"]
    total = t
    # What the music does in the last bar before each line decides the
    # transition (a stop: a cut) and whether a swell is needed at all.
    band = ctx.music_band()
    specs = band.plan(total, [(p["line"], p["section"]) for p in parts])
    drums = band.st.get("drums", True) and not ctx.hook("music")
    names = sc.get("transitions")
    for i, p in enumerate(parts):
        if i == 0:
            p["trans"], p["marked"] = (FL.CUT, 0.0), True
            continue
        spec = specs[min(len(specs) - 1, max(0, round(p["line"] / g.bar) - 1))]
        fill, riser = (spec[2], spec[4]) if drums else (None, False)
        kind = FL.transition_kind(parts[i - 1]["section"], p["section"], fill)
        if float(sc.get("xfade", XF)) == 0:
            kind = FL.CUT
        p["trans"] = (kind, FL.transition_seconds(g, kind))
        if names and kind != FL.CUT:  # the script's own xfade names, in turn
            p["xfade"] = names[(i + ctx.num) % len(names)]
        p["marked"] = bool(fill or riser)
    for i, p in enumerate(parts):
        p["head"] = p["trans"][1] / 2
        p["tail"] = parts[i + 1]["trans"][1] / 2 if i + 1 < len(parts) else 0.0
    ctx.parts, ctx.total = parts, total
    ctx.lines = [p["line"] for p in parts]
    ctx.trans = [p["trans"] for p in parts]
    ctx.marked = [p["marked"] for p in parts]
    ctx.starts = [p["line"] - p["head"] for p in parts]
    return parts


def standard_segments(ctx: Ctx):
    """Title, time-lapse, chapters, features roll, end card (§3, §4), each a
    whole number of bars of the day's music, every shot a whole number of
    cut units (plan_standard)."""
    day, sc, work = ctx.day, ctx.sc, ctx.work
    g, th = ctx.grid, ctx.theme
    skip = sc.get("timelapse_skip", [])
    ctx.chapters = sc.get("chapter", [])
    for p in plan_standard(ctx):
        a, b = p["line"] - p["head"], p["line"] + p["seconds"] + p["tail"]
        file_s = (FL.frame(b) - FL.frame(a)) / FPS
        kind = p["kind"]
        if kind == "title":
            seg = work / "00-title.mp4"
            hero = media_path(day, sc["hero"])
            kenburns(hero, file_s, seg, day)
            ctx.title_view = (LK.subject_of({"subject": sc.get("hero_subject")}), detail_map(hero, day))
            x, y, size = LK.title_block(th, sc.get("tagline", ""), sc.get("title", ""), ctx.num,
                                        LK.title_date(day), ctx.title_view)["logo"]
            ctx.logos.append((x, y, size, max(0.3, g.unit), p["seconds"] - 0.25))
        elif kind == "timelapse":
            seg = work / "01-timelapse.mp4"
            _, ctx.tl_rows = timelapse(day, seg, skip, g, p["head"], p["tail"])
        elif kind == "chapter":
            if not ctx.ch_shots:
                ctx.ch0 = len(ctx.segs)  # the first chapter's segment
            ci, ch = p["ci"], ctx.chapters[p["ci"]]
            files, shots, at = [], [], p["line"]
            lay = LK.chapter_layout(th, ch, *chapter_number(ctx, ci),
                                    [shot_view(day, sh, secs) for sh, secs in zip(ch["shots"], p["shots"])])
            ctx.ch_layout[ci] = lay
            for si, (shot, secs) in enumerate(zip(ch["shots"], p["shots"])):
                if lay["pages"][si]:
                    shot = dict(shot, _page=lay["pages"][si])
                out = work / f"ch{ci:02d}-{si:02d}.mp4"
                head = p["head"] if si == 0 else 0.0
                tail = p["tail"] if si == len(p["shots"]) - 1 else 0.0
                shot_s = (FL.frame(at + secs + tail) - FL.frame(at - head)) / FPS
                if "split" in shot:
                    wipe_at, wipe_s = split_times(g, secs)
                    shot = dict(shot, _wipe=(wipe_at + head, wipe_s), _wipe_at=wipe_at)
                render_shot(ctx, shot, shot_s, out, at - head if "flicker" in shot else at)
                files.append(out)
                shots.append((secs, shot, at))
                at += secs
            seg = work / f"ch{ci:02d}.mp4"
            concat(files, seg)
            ctx.ch_shots.append(shots)
        elif kind == "roll":
            seg = work / "98-features.mp4"
            card(file_s, seg, th.c["card"])
            ctx.roll = p["pages"]
        else:
            seg = work / "99-end.mp4"
            mosaic(day, file_s, seg, skip)
            n = len(end_stats(ctx.j, sc))
            co2 = None if sc.get("stats") else end_co2(ctx.j)
            x, y, size = LK.end_layout(n, bool(co2), sc.get("outro", ""), sc.get("teaser"))["logo"]
            ctx.logos.append((x, y, size, p["line"] + LK.end_times(g, n)["panel"], p["line"] + p["seconds"] - 0.2))
        ctx.segs.append((seg, file_s, p["section"]))
    if not ctx.ch_shots:
        ctx.ch0 = len(ctx.segs) - 1


def standard_text(ctx: Ctx):
    """The text layer of the standard parts (title, time-lapse, chapters,
    roll, end card) in the day's look (look.py), every text arriving on the
    beat, and their sounds (sfx.py)."""
    sub, sc, j, day = ctx.sub, ctx.sc, ctx.j, ctx.day
    g, th, num = ctx.grid, ctx.theme, ctx.num
    u = g.unit
    for i, p in enumerate(ctx.parts):
        line, secs, kind = p["line"], p["seconds"], p["kind"]
        if i and not p["marked"]:  # the music does not lead in: a swell does
            ctx.sfx.append((line, "move"))
        if kind == "title":
            got = LK.title_text(sub, th, g, sc, num, day, secs, ctx.title_view)
            ctx.sfx.append((got["land"], "open"))
        elif kind == "timelapse":
            LK.timelapse_text(sub, th, g, line, ctx.tl_rows, j["commits"], secs)
            timelapse_prompts(ctx, line, secs)
        elif kind == "chapter":
            chapter_text(ctx, p)
        elif kind == "roll":
            LK.roll_text(sub, th, g, line, p["page_s"], p["pages"])
        else:
            end_card_text(ctx, line, secs)


def timelapse_prompts(ctx: Ctx, t0: float, seconds: float):
    """Prompts in the time-lapse: a chat bubble when a prompt's time comes,
    at most one new bubble per 2.4 s (the newest prompt wins), each held
    long enough to read."""
    sub, rows = ctx.sub, ctx.tl_rows
    skip = tuple(ctx.sc.get("skip_prompts", []))   # "HH:MM" of prompts not to show
    ps = [p_ for p_ in ctx.j.get("prompts") or [] if not (skip and p_["time"].startswith(skip))]
    shown, last = set(), -9.0
    y = 330 if ctx.theme.side != "c" else 330
    for a, b, m in rows:
        due = [p_ for p_ in ps if p_["time"] <= m["time"] and p_["time"] not in shown]
        if not due or a - last < 2.4 or a > seconds - 1.6:
            continue
        p_ = due[-1]
        shown.update(x["time"] for x in due)
        last = a
        end = min(t0 + seconds - 0.25, t0 + a + 2.4)
        x, an = (1860, "\\an9") if ctx.theme.side == "l" else (60, "\\an7")
        sub.add(t0 + a, end, "PromptWho", f"{{{an}\\pos({x},{y})\\fad(120,150)}}YOU · {p_['time'][:5]}")
        sub.add(t0 + a, end, "Prompt", f"{{{an}\\pos({x},{y + 56})\\fad(120,150)}}{prompt_lines(p_['text'])}")


def chapter_text(ctx: Ctx, p: dict):
    """A chapter's texts: the lower third (time, title, then the caption),
    the prompt, each shot's note, before / after labels, cards and emoji."""
    sub, j, day, g, th = ctx.sub, ctx.j, ctx.day, ctx.grid, ctx.theme
    u = g.unit
    ci = p["ci"]
    ch, cs, cd = ctx.chapters[ci], p["line"], p["seconds"]
    shots = ctx.ch_shots[ci]
    lay = ctx.ch_layout.get(ci) or LK.chapter_layout(
        th, ch, *chapter_number(ctx, ci),
        [{"seconds": secs, "note": sh.get("note"), "label": "split" in sh} for secs, sh, _ in shots])
    t_title = LK.chapter_text(sub, th, g, ch, *chapter_number(ctx, ci), cs, cd, shots, pos=lay["pos"])
    if t_title is not None:
        ctx.sfx.append((t_title, "chapter"))
    if ch.get("prompt"):
        ptxt = prompt_lines(mask(ch["prompt"]))
        x, an = (1860, "\\an9") if th.side == "r" else (60, "\\an7")
        y = max(260, round(float(ch.get("top") or 0) * LK.H) + 76)  # below a HUD's text and the label (`top`)
        sub.add(cs + 2 * u, cs + min(cd, 2 * u + 4.5), "PromptWho", f"{{{an}\\pos({x},{y})\\fad(150,200)}}YOU ASKED")
        sub.add(cs + 2 * u, cs + min(cd, 2 * u + 4.5), "Prompt", f"{{{an}\\pos({x},{y + 56})\\fad(150,200)}}{ptxt}")
    for si, (secs, shot, tt) in enumerate(shots):
        t_end = tt + secs - 0.2
        if shot.get("incident"):  # an incident card: "HH:MM" of the incident, its text centred
            LK.card_text(sub, th, tt + 0.2, t_end, mask(incident_text(j, str(shot["incident"]), shot.get("text"))),
                         kicker=f"INCIDENT · {shot['incident']}")
        elif shot.get("chat"):  # a chat card: the lines one by one (4.2)
            chat_subs(ctx, shot["chat"], tt, secs)
        elif shot.get("card") and shot.get("text"):  # a plain card with its own text, centred
            LK.card_text(sub, th, tt + 0.2, t_end, mask(str(shot["text"])))
        if "split" in shot and "_wipe_at" in shot:
            mid = tt + shot["_wipe_at"] + shot["_wipe"][1] / 2
            first, second = shot.get("labels") or ("BEFORE", "AFTER")  # e.g. ["GAME", "REFERENCE"]
            LK.label_text(sub, th, tt + 0.15, mid, mask(str(first)).upper(), fade=(140, 100), at=lay["label"])
            LK.label_text(sub, th, mid, t_end, mask(str(second)).upper(), hi=True, fade=(100, 140), at=lay["label"])
        if shot.get("note"):
            # On the beat after the cut (the chapter's first: after its title).
            t_note = tt + (2 * u if si == 0 else u)
            LK.note_text(sub, th, t_note, t_end, shot["note"], at=lay["notes"][si])
            ctx.sfx.append((t_note, "note"))
        for em in shot.get("emoji", []):  # [char, x, y, size] or a table (4.2)
            ctx.emoji.append(shot_emoji(em, tt, secs))
        spd = float(shot.get("speed", 1))
        if spd > 1:
            LK.label_text(sub, th, tt + 0.2, t_end, f"TIME-LAPSE ×{spd:g}", hi=True, at=lay["label"])
    if ch.get("sound"):
        ctx.duck.append((cs, cs + cd, 0.35))
        ctx.audio.append((media_path(day, ch["sound"]), cs, float(ch.get("sound_gain", 1.0)), cd))


def shot_emoji(em, start: float, secs: float) -> "E.Overlay":
    """A shot's `emoji` entry: ["😐", x, y, size] (the whole shot) or
    {char, x, y, size, from, to, fade, pop} with from / to in s of the shot."""
    if isinstance(em, dict):
        a = start + float(em.get("from", 0.0))
        b = start + float(em.get("to", secs))
        fade = float(em.get("fade", 0.15))
        return E.Overlay(str(em["char"]), float(em["x"]), float(em["y"]), int(em.get("size", 160)),
                         a, b, fade_in=fade, fade_out=fade, pop=float(em.get("pop", 0.0)))
    ch, x, y, size = em
    return E.Overlay(str(ch), float(x), float(y), int(size), start, start + secs, fade_in=0.15, fade_out=0.15)


def end_card_text(ctx: Ctx, es: float, end_s: float):
    """The end card (look.end_text): the numbers of the day landing on the
    beat, the CO2 line, the closing line and the teaser; a soft tick as each
    number lands and the closing chord when they are complete."""
    sc, j = ctx.sc, ctx.j
    stats = end_stats(j, sc)
    co2 = None if sc.get("stats") else end_co2(j)
    got = LK.end_text(ctx.sub, ctx.theme, ctx.grid, es, end_s, ctx.num, ctx.day, stats,
                      co2[2] if co2 else None, sc.get("outro", ""), sc.get("teaser"), num_fmt)
    for t in got["lands"]:
        ctx.sfx.append((t, "count"))
    ctx.sfx.append((got["done"], "end"))


def soundtrack(ctx: Ctx, total: float) -> Path:
    """The music (the concept's `music(ctx, total, sections)` if it has one,
    else the day's band) with the sound effects mixed in under it: the named
    effects are made from the band's voices in the chord of their bar and
    moved onto the beat grid (sfx.SoundDesign, sfx.place). Writes
    soundtrack.wav, the effects alone (sfx.wav) and the measured levels
    (sound.json) into the work folder."""
    if ctx.parts:
        sections = [(p["line"], p["section"]) for p in ctx.parts]
    else:
        sections = [(ctx.starts[i], ctx.segs[i][2]) for i in range(len(ctx.segs))]
    band = ctx.music_band()
    music = ctx.module.music(ctx, total, sections) if ctx.hook("music") else None
    plan = side = None
    if music is None:
        log(f"{ctx.day}: music {band.describe()}")
        if band.new_mix and ctx.sc.get("music_stereo", True):
            from .ensemble import mix

            music, side = mix(band, total, sections, ctx.duck, stereo=True)
        else:
            music = band.render(total, sections, ctx.duck)
        plan = band.plan(total, sections)
    music = list(music)
    design = SFX.SoundDesign(band, plan, seed=ctx.num)
    track, placed = SFX.place(ctx.sfx, design, len(music) / RATE, music,
                              under=ctx.sc.get("sfx_under"))
    ctx.sound = SFX.levels(music, track, placed, ctx.grid.bar)
    for i, v in enumerate(track):
        if v:
            music[i] += v
    for ev in ctx.sfx:  # a concept's own samples, as they are
        if isinstance(ev[1], str):
            continue
        data, gain = ev[1], (ev[2] if len(ev) > 2 else 1.0)
        s = round(max(0.0, ev[0]) * RATE)
        for i, v in enumerate(data):
            if s + i < len(music):
                music[s + i] += v * gain
    track_path = ctx.work / "soundtrack.wav"
    if side is None:
        write_wav(track_path, music)
    else:
        from .stereo import write_wav as write_stereo

        write_stereo(track_path, music, side)
    if placed:
        write_wav(ctx.work / "sfx.wav", track)
    (ctx.work / "sound.json").write_text(json.dumps(ctx.sound, indent=1) + "\n")
    log(f"{ctx.day}: sound {json.dumps(ctx.sound)}")
    return track_path


def assemble(ctx: Ctx, total: float) -> Path:
    """The finished video from ctx.segs (cross-transitions of `xf` s, or hard
    cuts with xfade = 0), the text layer, the emoji, the soundtrack and the
    sounds: one encode into ctx.out."""
    ass = ctx.work / "overlay.ass"
    ctx.sub.write(ass)
    track = soundtrack(ctx, total)
    segs, num = ctx.segs, ctx.num
    inputs, filt = [], []
    for p, _, _ in segs:
        # One decoder thread each: ffmpeg opens every segment at once, and a
        # frame-threaded decoder per segment holds a dozen 1080p frames.
        inputs += ["-threads", "1", "-i", p]
    for i in range(len(segs)):
        filt.append(f"[{i}:v]scale=out_range=tv,format=yuv420p,setsar=1,fps={FPS},"
                    f"settb=1/{FPS * 512}[n{i}]")
    trs = ctx.sc.get("transitions") or TRANSITIONS
    if ctx.trans:  # the beat-grid timeline: a transition per boundary, centred on its bar line
        prev = "[n0]"
        for i in range(1, len(segs)):
            kind, d = ctx.trans[i]
            name = ctx.parts[i].get("xfade") or FL.XFADE_NAME[kind]
            dur = 1 / FPS if kind == FL.CUT else d
            filt.append(f"{prev}[n{i}]xfade=transition={name}:duration={dur:.5f}:offset={ctx.starts[i]:.5f}[x{i}]")
            prev = f"[x{i}]"
    elif ctx.xf > 0:
        prev = "[n0]"
        for i in range(1, len(segs)):
            tr = trs[(i + num) % len(trs)]
            filt.append(f"{prev}[n{i}]xfade=transition={tr}:duration={ctx.xf}:offset={ctx.starts[i]:.3f}[x{i}]")
            prev = f"[x{i}]"
    else:
        filt.append("".join(f"[n{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[cat]")
        prev = "[cat]"
    filt.append(f"{prev}ass={ass}:fontsdir={render_fonts_dir()}[sub]")
    l_filt, sub_out = logo_graph(ctx.logos, "[sub]")
    filt += l_filt
    e_in, e_filt, last = E.graph(ctx.emoji, sub_out, len(segs))
    inputs += e_in
    filt += e_filt
    filt.append(f"{last}format=yuv420p[v]")
    audio_in = _count_inputs(inputs)
    inputs += ["-i", track]
    amix = [f"[{audio_in}:a]volume=1.0[m]"]
    mix_labels = ["[m]"]
    k = audio_in + 1
    for n, item in enumerate(ctx.audio):
        src, at, gain = item[0], item[1], item[2]
        dur = item[3] if len(item) > 3 and item[3] else probe_duration(src)
        inputs += ["-i", src]
        ms = round(at * 1000)
        amix.append(f"[{k}:a]aresample={RATE},atrim=0:{dur:.2f},afade=t=in:d=0.3,"
                    f"afade=t=out:st={max(0, dur - 0.6):.2f}:d=0.6,"
                    f"volume={gain},adelay={ms}|{ms}[s{n}]")
        mix_labels.append(f"[s{n}]")
        k += 1
    amix.append("".join(mix_labels) + f"amix=inputs={len(mix_labels)}:normalize=0,"
                "alimiter=limit=0.95[a]")
    out = ctx.out
    out.parent.mkdir(parents=True, exist_ok=True)
    title = f"OCW Build Diary – day {num} ({ctx.day})" + (f", variant {ctx.variant}" if ctx.variant else "")
    ffmpeg(*inputs, "-filter_complex", ";".join(filt + amix), "-map", "[v]", "-map", "[a]",
           "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
           "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
           "-t", f"{total:.3f}", *now_meta(), "-metadata", f"title={title}",
           "-movflags", "+faststart", out)
    log(f"{ctx.day}: {out} ({total:.1f} s)")
    return out


def _count_inputs(args: list) -> int:
    """The number of ffmpeg inputs ("-i") in an argument list."""
    return sum(1 for a in args if a == "-i")


def diary() -> Path:
    """The diary: a short opener, then every day video in order."""
    days = [p for p in sorted(C.OUT.glob("ocw-diary-day-*.mp4"))]
    if not days:
        raise SystemExit("no day videos yet: diary.py render")
    work = C.WORK / "diary"
    work.mkdir(parents=True, exist_ok=True)
    opener = work / "opener.mp4"
    sec = 5.0
    sub = Subs()
    sub.add(0.3, sec - 0.2, "Kicker", "{\\pos(960,330)\\fad(300,300)}AN ART PROJECT")
    sub.add(0.6, sec - 0.2, "Title",
            "{\\pos(960,480)\\fad(200,300)\\fscx120\\fscy120\\t(0,500,\\fscx100\\fscy100)}"
            "The Build Diary")
    sub.typed(1.4, sec - 0.2, "Tag",
              esc(f"How Open Cycling World was built, one day at a time · {len(days)} "
                  f"day{'s' if len(days) != 1 else ''} so far"), pre="{\\pos(960,640)\\fad(0,300)}")
    ass = work / "opener.ass"
    sub.write(ass)
    logo = LOGO
    ffmpeg("-f", "lavfi", "-i", f"color=c=0x{VIOLET}:s={W}x{H}:r={FPS}", "-loop", "1", "-i", logo,
           "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo",
           "-filter_complex",
           f"[1:v]scale=230:-1[l];[0:v][l]overlay=(W-w)/2:40,vignette=PI/4,"
           f"ass={ass}:fontsdir={render_fonts_dir()},format=yuv420p[v]",
           "-map", "[v]", "-map", "2:a", "-t", f"{sec}", "-c:v", "libx264", "-preset", "medium",
           "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k",
           "-ar", "48000", "-ac", "2", opener)
    bell = work / "opening.wav"  # the opening sound, in the diary's own key
    design = SFX.SoundDesign(Music(bpm=108, key="C", seed=1, style="lofi"), None, seed=len(days))
    write_wav(bell, [0.0] * round(0.6 * RATE) + design.make("open")[0])
    opener2 = work / "opener-bell.mp4"
    ffmpeg("-i", opener, "-i", bell, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
           "-b:a", "192k", "-ar", "48000", "-ac", "2", "-af", "apad", "-t", f"{sec}", opener2)
    out = C.OUT / "ocw-build-diary.mp4"
    lst = work / "diary.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in [opener2, *days]))
    ffmpeg("-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", *now_meta(),
           "-metadata", "title=OCW Build Diary", "-movflags", "+faststart", out)
    log(f"diary: {out} ({probe_duration(out):.1f} s, {len(days)} days)")
    return out
