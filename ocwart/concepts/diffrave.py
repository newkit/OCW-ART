"""Concept "Diff Rave" (ART-PROJECT 4.2; day 27, variant C): no story – the
day's log is the score. A data-driven acid track and the pictures moving to it.

The video is one bar grid (the script's bpm, 4/4) in sections:

    intro   black, one line in the mono font: the day's real counts
    seq1    the sequencer: a lane per build machine, every run a note
            (real start and duration, the day squeezed to about a minute);
            the first kick lands on the first commit
    drop    the flip-book: the identical-frame junction pictures of three
            builds, cut on the beat
    seq2    the sequencer again, up to the trainer
    heart   everything stops: a heartbeat and the chat lines
    return  "after restarting the BT stack it worked": the full track back
    finale  the four junctions zoom out into one tiled outline, last chord
    end     the end card, CO2 in bananas

Day time maps onto video time piecewise linearly (`Plan.vt`); everything –
notes, glitches, janitor drops, chat – is placed from the real log times
and then quantised to the grid. Failed runs are glitch hits (RGB split for
one bar, noise bursts only on beats, at most FLASH_MAX per second: `flashes`,
`cap_flashes`); janitor deletions are bass drops with a GB counter.

The music (`music`) is synthesised here: a 303 line whose notes are the
runs (pitch from the machine, length and accent from the duration, all on
the chord tones of a fixed i–VI–iv–VII bed), stabs for commits, a square
lead for prompts, 808 drops for the janitor, glitch noise for failures.
"""

from __future__ import annotations

import bisect
import datetime as dt
import fnmatch
import json
import math
import random
from array import array
from dataclasses import dataclass, field
from pathlib import Path

from .. import core as C
from .. import emoji as E
from .. import incidents as I
from .. import private as P
from .. import render as R
from ..co2 import end_card as co2_end_card
from ..core import FPS, H, PINK, RATE, W, ffmpeg, log
from ..fonts import render_fonts_dir
from ..mask import mask
from ..music import BASS as M_BASS
from ..music import DRUMS as M_DRUMS
from ..music import Music, hz
from ..sfx import sfx_ding, sfx_pop, sfx_tick
from ..subtitles import ass_header, col, esc, num_fmt, prompt_lines, ts

# ----------------------------------------------------------------- layout

SECTIONS = [("intro", 4), ("seq1", 26), ("drop", 16), ("seq2", 2), ("heart", 8), ("return", 2),
            ("finale", 4), ("end", 5)]
LANES = [  # machine, emoji, label, colour (RGB), chord-tone index of its notes
    ("marge", "🐘", "marge", "FF1472", 0),
    ("macos", "🍏", "the Mac", "7CFC9A", 2),
    ("Win11Builder", "🪟", "Win11Builder", "4FC3F7", 1),
    ("Weela", "🔋", "Weela", "FFB300", 3),
    ("leela", "💤", "leela", "9E9EC8", 0),
]
LANE_X0, LANE_X1 = 340, 1900          # the lanes' box
PH = 820                               # the playhead
V = 200.0                              # px per video second
LANE_Y0, LANE_H, LANE_GAP = 200, 136, 10
FAIL = "FF3355"
CHORDS = [0, 5, 3, 6]                  # i – VI – iv – VII, one bar each, the whole video
FLASH_MAX = 3                          # flashes per second, at most (photosensitivity)
JUNCTION_VIEWS = ["top", "rider"]
FLIP = [0, 1, 0, 1, 1, 2, 1, 2]        # per view: the build shown on each beat of its two bars


def lane_y(i: int) -> int:
    return LANE_Y0 + i * (LANE_H + LANE_GAP)


def hms(s: str) -> int:
    p = [int(x) for x in s.split(":")]
    return p[0] * 3600 + p[1] * 60 + (p[2] if len(p) > 2 else 0)


def clock(day_s: float) -> str:
    day_s = max(0, min(86399, int(day_s)))
    return f"{day_s // 3600:02d}:{day_s % 3600 // 60:02d}"


# ------------------------------------------------------------------- plan


@dataclass
class Run:
    machine: str
    start: float      # day seconds
    seconds: float
    failed: bool
    vt: float = 0.0   # video time of the start
    vt_end: float = 0.0


@dataclass
class Plan:
    """Everything the pictures and the music share: the grid, the sections,
    the day-to-video mapping and the day's events (deterministic)."""
    bpm: int
    sections: list                  # (name, start bar, bars)
    knots: list                     # (day s, video t), piecewise linear
    runs: list = field(default_factory=list)
    commits: list = field(default_factory=list)   # (day s, video t, sha, subject)
    prompts: list = field(default_factory=list)   # (day s, video t, text)
    janitor: list = field(default_factory=list)   # (day s, video t, machine, GB)
    chat: list = field(default_factory=list)      # (video t, day s, text, emoji)
    counts: dict = field(default_factory=dict)

    @property
    def beat(self) -> float:
        return 60.0 / self.bpm

    @property
    def bar(self) -> float:
        return 4 * self.beat

    @property
    def bars(self) -> int:
        return sum(b for _, _, b in self.sections)

    @property
    def total(self) -> float:
        return self.bars * self.bar

    def sec(self, name: str) -> tuple[float, float]:
        for n, b0, b in self.sections:
            if n == name:
                return b0 * self.bar, (b0 + b) * self.bar
        raise KeyError(name)

    def section_at(self, t: float) -> str:
        b = int(t / self.bar)
        for n, b0, nb in self.sections:
            if b0 <= b < b0 + nb:
                return n
        return self.sections[-1][0]

    def vt(self, day_s: float) -> float:
        """The video time of a day time (piecewise linear between knots)."""
        ks = self.knots
        if day_s <= ks[0][0]:
            return ks[0][1]
        if day_s >= ks[-1][0]:
            return ks[-1][1]
        i = bisect.bisect_right([k[0] for k in ks], day_s) - 1
        (d0, t0), (d1, t1) = ks[i], ks[i + 1]
        return t0 if d1 == d0 else t0 + (t1 - t0) * (day_s - d0) / (d1 - d0)

    def day_at(self, t: float) -> float:
        """The day time shown at video time t (the inverse where it exists)."""
        ks = self.knots
        if t <= ks[0][1]:
            return ks[0][0]
        for (d0, t0), (d1, t1) in zip(ks, ks[1:]):
            if t0 <= t <= t1 and t1 > t0:
                return d0 + (d1 - d0) * (t - t0) / (t1 - t0)
        for (d0, t0), (d1, t1) in zip(ks, ks[1:]):
            if t1 >= t:
                return d0
        return ks[-1][0]

    def q(self, t: float, step: float) -> float:
        return round(t / step) * step

    # -------------------------------------------------- glitches (failed runs)
    def glitch_bars(self) -> list[tuple[int, list[Run]]]:
        """The bars with a failed run, in order: (bar index, its failed runs).
        None in the drop (day time is frozen there) and none from the last
        chord on (a run that fails after 23:17 + two bars is left clean), and none
        in the heart, where everything stops (the run failing at 20:49)."""
        out: dict[int, list] = {}
        clean = next(b0 for n, b0, _ in self.sections if n == "finale") + 2  # the last chord stays clean
        for r in self.runs:
            if r.failed:
                b = int(r.vt / self.bar + 1e-9)
                if b >= clean or self.section_at(r.vt) == "heart":  # the heart: everything stops
                    continue
                out.setdefault(min(b, self.bars - 1), []).append(r)
        return sorted(out.items())

    def flashes(self) -> list[float]:
        """The noise bursts of the glitches (video times): on beats 1 and 3 of
        each glitch bar, capped at FLASH_MAX per second."""
        ts_ = []
        for b, _ in self.glitch_bars():
            ts_ += [b * self.bar, b * self.bar + 2 * self.beat]
        return cap_flashes(ts_)

    # ------------------------------------------------- janitor drops
    def janitor_bars(self) -> list[tuple[int, float, list]]:
        """(bar, GB deleted in it, [(video t, machine, GB)])."""
        out: dict[int, list] = {}
        for _, t, m, gb in self.janitor:
            out.setdefault(int(t / self.bar + 1e-9), []).append((t, m, gb))
        return [(b, sum(x[2] for x in v), v) for b, v in sorted(out.items())]


def cap_flashes(times: list[float], max_per_s: int = FLASH_MAX, window: float = 1.0) -> list[float]:
    """Drops flashes until no window of `window` s holds more than
    `max_per_s` (photosensitivity: at most 3 flashes per second)."""
    kept: list[float] = []
    for t in sorted(set(round(x, 4) for x in times)):
        recent = [k for k in kept if t - k < window]
        if len(recent) < max_per_s:
            kept.append(t)
    return kept


def max_flashes_per_window(times: list[float], window: float = 1.0) -> int:
    ts_ = sorted(times)
    return max((sum(1 for u in ts_ if t <= u < t + window) for t in ts_), default=0)


def load_runs(day: str) -> list[dict]:
    """The day's remote runs (the build log's runs.jsonl in the archive);
    runs that mention a private source are left out (3.16, 3.18)."""
    p = C.HIST / day / "logs" / "build-log" / "runs.jsonl"
    out = []
    if not p.is_file():
        return out
    for line in p.read_text(errors="replace").splitlines():
        if not line.strip():
            continue
        try:
            r = json.loads(line)
        except ValueError:
            continue
        if P.on(day) and P.mentions(line):
            continue
        out.append(r)
    return out


def make_plan(day: str, sc: dict, j: dict, runs: list[dict]) -> Plan:
    """The plan of the video from the day's data and the script's anchors."""
    d = sc.get("diffrave", {})
    bpm = int(sc.get("bpm", 128))
    secs, b = [], 0
    for name, nb in SECTIONS:
        nb = int(d.get("bars", {}).get(name, nb))
        secs.append((name, b, nb))
        b += nb
    bar = 4 * 60.0 / bpm
    S = {n: (b0 * bar, (b0 + nb) * bar) for n, b0, nb in secs}
    commits = j.get("commits") or []
    first = hms(commits[0]["time"]) if commits else hms(d.get("seq1_at", "00:00:00"))
    a_drop, a_heart = hms(d["drop_at"]), hms(d["heart_at"])
    a_ret, a_fin = hms(d["return_at"]), hms(d["finale_at"])
    chat_times = [hms(c[0]) for c in d.get("chat", [])]
    knots = [(first, S["seq1"][0]), (a_drop, S["seq1"][1]), (a_drop, S["seq2"][0]),
             (a_heart, S["seq2"][1])]
    # The heart: the chat lines one bar apart from its start, then the long wait.
    hb = S["heart"][0]
    for k, ct in enumerate(chat_times):
        if a_heart < ct < a_ret:
            knots.append((ct, hb + k * bar))
    knots += [(a_ret, S["return"][0]), (a_fin, S["finale"][0]), (86400, S["end"][0])]
    knots = sorted(set(knots), key=lambda k: (k[1], k[0]))
    plan = Plan(bpm=bpm, sections=secs, knots=knots)

    for r in runs:
        try:
            st = dt.datetime.fromisoformat(r["start"])
        except (KeyError, ValueError):
            continue
        if st.date().isoformat() != day:
            continue
        s = st.hour * 3600 + st.minute * 60 + st.second
        run = Run(machine=str(r.get("machine")), start=s, seconds=float(r.get("seconds") or 0),
                  failed=int(r.get("exit") or 0) != 0)
        run.vt = plan.vt(s)
        run.vt_end = plan.vt(min(86399, s + run.seconds))
        plan.runs.append(run)
    plan.runs.sort(key=lambda r: (r.start, r.machine, r.seconds, r.failed))
    for c in commits:
        s = hms(c["time"])
        plan.commits.append((s, plan.vt(s), c["sha"], mask(c["subject"], day=day)))
    for p_ in j.get("prompts") or []:
        s = hms(p_["time"])
        plan.prompts.append((s, plan.vt(s), mask(p_["text"], day=day)))
    jan = [e for e in (j.get("incidents") or {}).get("auto", []) if e.get("kind") == "janitor-delete"]
    for e in jan:
        s = hms(e["time"])
        plan.janitor.append((s, plan.vt(s), str(e.get("machine")), I.janitor_bytes([e])))
    texts = {p_["time"]: p_["text"] for p_ in j.get("prompts") or []}
    for c in d.get("chat", []):
        t_day = hms(c[0])
        txt = c[1] if len(c) > 1 and c[1] else texts.get(c[0], "")
        plan.chat.append((plan.vt(t_day), t_day, mask(txt, day=day), c[2] if len(c) > 2 else None))
    plan.counts = {
        "runs": len(plan.runs), "commits": len(commits),
        "failed": sum(r.failed for r in plan.runs),
        "gb": I.janitor_bytes(jan), "deletions": len(jan),
    }
    return plan


# ------------------------------------------------------------- ASS helpers

EXTRA_STYLES = [
    # name, font, size, colour, outline, bold, alignment
    ("DRMono", "Fira Mono", 44, "FFFFFF", 0, 0, 5),
    ("DRSmall", "Fira Mono", 26, "C8C8D8", 0, 0, 5),
    ("DRLane", "Fira Mono", 28, "FFFFFF", 2, 1, 4),
    ("DRShape", "Fira Mono", 20, "FFFFFF", 0, 0, 7),
    ("DRBig", "Fira Mono", 64, "FFFFFF", 3, 1, 5),
]


def header() -> str:
    h = ass_header()
    extra = []
    for name, font, size, fg, outline, bold, align in EXTRA_STYLES:
        extra.append(f"Style: {name},{font},{size},{col(fg)},{col(fg, 255)},{col('000000')},"
                     f"{col('000000', 120)},{-1 if bold else 0},0,0,0,100,100,0,0,1,{outline},0,"
                     f"{align},0,0,0,1")
    return h.replace("\n\n[Events]", "\n" + "\n".join(extra) + "\n\n[Events]", 1)


def bgr(rgb: str) -> str:
    return f"&H{rgb[4:6]}{rgb[2:4]}{rgb[0:2]}&".upper()


def rect(w: float, h: float) -> str:
    w, h = max(1, round(w)), max(1, round(h))
    return f"m 0 0 l {w} 0 l {w} {h} l 0 {h}"


class Layer:
    """An ASS layer of one segment: events at video times, written relative
    to the segment's start and clipped to it."""

    def __init__(self, t0: float, t1: float):
        self.t0, self.t1, self.lines = t0, t1, []

    def add(self, a: float, b: float, style: str, text: str, layer: int = 1):
        a, b = max(a, self.t0), min(b, self.t1)
        if b - a > 0.001:
            self.lines.append(f"Dialogue: {layer},{ts(a - self.t0)},{ts(b - self.t0)},{style},,0,0,0,,{text}")

    def shape(self, a, b, x, y, w, h, rgb, alpha=0, layer=1, extra=""):
        self.add(a, b, "DRShape", f"{{\\an7\\pos({x:.0f},{y:.0f})\\bord0\\shad0\\1c{bgr(rgb)}"
                                  f"\\1a&H{alpha:02X}&{extra}\\p1}}{rect(w, h)}", layer)

    def write(self, path: Path):
        path.write_text(header() + "\n" + "\n".join(self.lines) + "\n")


# --------------------------------------------------------------- sequencer


def lanes_layer(lay: Layer, plan: Plan, a: float, b: float, emo: list, seg0: float, fade_in=0.3):
    """The sequencer between video times a and b: lane boxes, playhead,
    notes, commit markers, counters, clock, ticker, GB counter."""
    fi = round(fade_in * 1000)
    for i, (m, ch, label, rgb, _) in enumerate(LANES):
        y = lane_y(i)
        lay.shape(a, b, LANE_X0, y, LANE_X1 - LANE_X0, LANE_H, "0B0B14", alpha=0x38, layer=0,
                  extra=f"\\fad({fi},200)")
        lay.shape(a, b, LANE_X0, y + LANE_H - 3, LANE_X1 - LANE_X0, 3, rgb, alpha=0x90, layer=0)
        lay.add(a, b, "DRLane", f"{{\\an4\\pos(130,{y + LANE_H // 2})\\fad({fi},200)}}{esc(label)}")
        emo.append(E.Overlay(ch, 70, y + LANE_H / 2, 96, a - seg0, b - seg0, fade_in=fade_in, fade_out=0.2))
        if m == "leela":
            lay.add(a, b, "DRSmall", f"{{\\an4\\pos({LANE_X0 + 30},{y + LANE_H // 2})\\fad({fi},200)}}"
                                     "unreachable since 00:00 – no runs today")
    # The playhead.
    top, bot = LANE_Y0 - 20, lane_y(len(LANES) - 1) + LANE_H + 20
    lay.shape(a, b, PH - 2, top, 4, bot - top, PINK, layer=3)
    lay.shape(a, b, PH - 9, top, 18, bot - top, PINK, alpha=0xB0, layer=3)
    # Notes: x(t) = PH + (vt - t) * V; visible while on the lanes.
    clip = f"\\clip({LANE_X0},{LANE_Y0 - 30},{LANE_X1},{bot})"
    idx = {m: i for i, (m, *_rest) in enumerate(LANES)}
    for r in plan.runs:
        if r.machine not in idx:
            continue
        wpx = min(1500.0, max(10.0, (r.vt_end - r.vt) * V))
        appear = r.vt - (LANE_X1 - PH) / V
        gone = r.vt + (PH - LANE_X0 + wpx) / V
        s, e = max(a, appear), min(b, gone)
        if e <= s:
            continue
        y = lane_y(idx[r.machine]) + 18
        rgb = FAIL if r.failed else LANES[idx[r.machine]][3]
        x_s, x_e = PH + (r.vt - s) * V, PH + (r.vt - e) * V
        hit = round((r.vt - s) * 1000)
        glow = ""
        if r.vt >= s:
            glow = (f"\\t({hit},{hit + 90},\\1c&HFFFFFF&)\\t({hit + 90},{hit + 600},\\1c{bgr(rgb)})")
        lay.add(s, e, "DRShape", f"{{\\an7\\move({x_s:.1f},{y},{x_e:.1f},{y},0,{round((e - s) * 1000)})"
                                 f"{clip}\\bord0\\shad0\\1c{bgr(rgb)}\\1a&H10&{glow}\\p1}}"
                                 f"{rect(wpx, LANE_H - 36)}", 2)
    # Commits: pink diamonds above the lanes.
    for _, vt, _sha, _subj in plan.commits:
        appear, gone = vt - (LANE_X1 - PH) / V, vt + (PH - LANE_X0) / V
        s, e = max(a, appear), min(b, gone)
        if e <= s:
            continue
        x_s, x_e = PH + (vt - s) * V - 9, PH + (vt - e) * V - 9
        lay.add(s, e, "DRShape", f"{{\\an7\\move({x_s:.1f},{LANE_Y0 - 32},{x_e:.1f},{LANE_Y0 - 32},0,"
                                 f"{round((e - s) * 1000)}){clip}\\bord0\\shad0\\1c{bgr('FFE45C')}\\p1}}"
                                 "m 9 0 l 18 9 l 9 18 l 0 9", 2)
    # Counters, clock and ticker change when an event passes the playhead.
    marks = sorted({a, b} | {r.vt for r in plan.runs if a < r.vt < b}
                   | {c[1] for c in plan.commits if a < c[1] < b}
                   | {jx[1] for jx in plan.janitor if a < jx[1] < b})
    for k in range(len(marks) - 1):
        s, e = marks[k], marks[k + 1]
        runs = [r for r in plan.runs if r.vt <= s + 1e-6]
        com = [c for c in plan.commits if c[1] <= s + 1e-6]
        txt = (f"RUNS {len(runs):3d}/{plan.counts['runs']}   COMMITS {len(com):2d}/{plan.counts['commits']}"
               f"   FAILED {sum(r.failed for r in runs):2d}")
        lay.add(s, e, "Counter", f"{{\\an7\\pos(40,40)}}{txt}")
        if com:
            c = com[-1]
            new = s - c[1] < 0.6
            line = esc(f"{clock(c[0])} {c[2]} {c[3][:78]}")
            lay.add(s, e, "TickerHi" if new else "Ticker", f"{{\\an7\\pos(40,118)}}{line}")
    # The janitor's GB counter: counts up over half a second at each drop.
    gb_marks = [(jx[1], jx[3]) for jx in plan.janitor]
    t, step = a, 1.0 / FPS
    last = None
    frames = []
    while t < b:
        done = sum(g for tt, g in gb_marks if tt <= t - 0.5)
        part = sum(g * min(1.0, (t - tt) / 0.5) for tt, g in gb_marks if t - 0.5 < tt <= t)
        v = done + part
        txt = f"SWEPT {v:7.1f} GB"
        if txt != last:
            frames.append((t, txt))
            last = txt
        t += step
    for k, (s, txt) in enumerate(frames):
        e = frames[k + 1][0] if k + 1 < len(frames) else b
        lay.add(s, e, "Counter", f"{{\\an4\\pos(150,1000)}}{txt}")
    emo.append(E.Overlay("🧹", 90, 1000, 80, a - seg0, b - seg0, fade_in=fade_in))
    if plan.section_at(a) == "seq1":
        lay.add(a, b, "DRSmall", f"{{\\an6\\pos(1880,1000)}}1 h ≈ {3600 * seq_scale(plan):.1f} s")
    # The clock.
    clock_layer(lay, plan, a, b, x=1880, y=40)


def seq_scale(plan: Plan) -> float:
    (d0, t0), (d1, t1) = plan.knots[0], plan.knots[1]
    return (t1 - t0) / max(1, d1 - d0)


def clock_layer(lay: Layer, plan: Plan, a: float, b: float, x=1880, y=40, style="Clock", an=9):
    t, last, frames = a, None, []
    while t < b:
        c = clock(plan.day_at(t))
        if c != last:
            frames.append((t, c))
            last = c
        t += 1.0 / FPS
    for k, (s, c) in enumerate(frames):
        e = frames[k + 1][0] if k + 1 < len(frames) else b
        lay.add(s, e, style, f"{{\\an{an}\\pos({x},{y})\\fscx70\\fscy70}}{c}")


def drops_layer(lay: Layer, plan: Plan, a: float, b: float, emo: list, seg0: float):
    """Janitor drops (🧹 and the GB falling from the playhead) and glitch
    marks (💥) between a and b."""
    idx = {m: i for i, (m, *_r) in enumerate(LANES)}
    for bar, gb, items in plan.janitor_bars():
        t = bar * plan.bar
        if not a <= t < b:
            continue
        m = max(items, key=lambda x: x[2])[1]
        y = lane_y(idx.get(m, 0)) + LANE_H // 2
        emo.append(E.Overlay("🧹", PH, y, 150, t - seg0, min(b, t + 1.2) - seg0, fade_out=0.3, pop=0.15))
        lay.add(t, min(b, t + 1.6), "DRBig", f"{{\\an5\\move({PH + 190},{y},{PH + 190},{y + 220},0,1500)"
                                            f"\\1c{bgr(PINK)}\\fad(60,500)}}−{gb:.1f} GB", 4)
    for bar, fails in plan.glitch_bars():
        t = bar * plan.bar
        if not a <= t < b:
            continue
        for k, r in enumerate(fails[:3]):
            if r.machine not in idx:
                continue
            y = lane_y(idx[r.machine]) + LANE_H // 2
            emo.append(E.Overlay("💥", PH + 70 + 60 * k, y - 10, 120, t - seg0 + 0.02 * k,
                                 min(b, t + plan.bar) - seg0, fade_out=0.3, pop=0.12))
        lay.add(t, min(b, t + plan.bar), "Badge", f"{{\\an3\\pos(1880,1068)}}FAILED RUN ×{len(fails)}", 4)


def glitch_filter(plan: Plan, a: float, b: float, seg0: float) -> str:
    """RGB split for each glitch bar and noise bursts (≤ FLASH_MAX / s) in
    the window [a, b), as filters on a segment starting at seg0."""
    bars = [(bar * plan.bar, (bar + 1) * plan.bar) for bar, _ in plan.glitch_bars()]
    bars = [(max(a, s) - seg0, min(b, e) - seg0) for s, e in bars if s < b and e > a]
    fl = [t - seg0 for t in plan.flashes() if a <= t < b]
    out = []
    if bars:
        en = "+".join(f"between(t,{s:.3f},{e:.3f})" for s, e in bars)
        out.append(f"rgbashift=rh=-16:bh=16:gv=5:edge=wrap:enable='{en}'")
    if fl:
        en = "+".join(f"between(t,{t:.3f},{t + 0.1:.3f})" for t in fl)
        out.append(f"noise=alls=55:allf=t:enable='{en}'")
    return ",".join(out)


# -------------------------------------------------------------- segments


def norm(ctx, name: str) -> Path:
    return R.norm_still(R.media_path(ctx.day, name), ctx.day)


def encode(ctx, inputs: list, base_filter: str, lay: Layer, emo: list, post: str, seconds: float,
           out: Path):
    """One segment: base filter → ASS → emoji → post filters, `seconds` long."""
    ass = out.with_suffix(".ass")
    lay.write(ass)
    filt = [f"{base_filter},ass={ass}:fontsdir={render_fonts_dir()}[s0]"]
    e_in, e_filt, last = E.graph(emo, "[s0]", R._count_inputs(inputs))
    filt += e_filt
    filt.append(f"{last}{post + ',' if post else ''}format=yuv420p,setsar=1[v]")
    ffmpeg(*inputs, *e_in, "-filter_complex", ";".join(filt), "-map", "[v]", "-an",
           "-frames:v", str(round(seconds * FPS)), *R.ENC, out)


def pulse(plan: Plan, base: float, amp: float) -> str:
    """eq brightness: `base` plus a decaying kick pulse on every beat."""
    return f"{base}+{amp}*exp(-9*mod(t,{plan.beat:.5f}))"


def seg_intro_seq1(ctx, plan: Plan, out: Path) -> float:
    a, _ = plan.sec("intro")
    s1, e1 = plan.sec("seq1")
    seconds = e1 - a
    # The background: black under the intro, then the day's pictures, changing
    # at most once a beat (the latest picture whose time has come).
    pics = R.stills_of(ctx.day, ctx.sc.get("timelapse_skip", []))
    times = [(plan.vt(hms(m["time"])), m["file"]) for m in pics]
    black = ctx.work / "black.jpg"
    ffmpeg("-f", "lavfi", "-i", f"color=c=black:s={W}x{H}", "-frames:v", "1", black)
    lines, cur, t = [f"file '{black}'\nduration {s1 - a:.4f}\n"], None, s1
    n_beats = round((e1 - s1) / plan.beat)
    for k in range(n_beats):
        tb = s1 + k * plan.beat
        due = [f for vt, f in times if vt <= tb + plan.beat * 0.5]
        f = due[-1] if due else (times[0][1] if times else None)
        if f is None:
            f_path = black
        else:
            f_path = norm(ctx, f)
        if f_path == cur:
            # extend the previous entry
            prev = lines.pop()
            d = float(prev.split("duration ")[1]) + plan.beat
            lines.append(f"file '{f_path}'\nduration {d:.4f}\n")
        else:
            lines.append(f"file '{f_path}'\nduration {plan.beat:.4f}\n")
        cur = f_path
    lines.append(f"file '{cur or black}'\n")
    lst = ctx.work / "seq1-bg.txt"
    lst.write_text("".join(lines))
    base = (f"[0:v]fps={FPS},scale={W}:{H},setsar=1,eq=brightness='{pulse(plan, -0.56, 0.06)}':"
            f"saturation=0.4:contrast=0.85:eval=frame")
    lay, emo = Layer(a, e1), []
    # The intro: the counts, one line in the mono font; the photosensitivity note.
    c = plan.counts
    line = (f"{c['runs']} runs · {c['commits']} commits · {c['failed']} failed · "
            f"{num_fmt(round(c['gb']))} GB swept")
    lay.add(a + 0.2, s1 - 0.1, "DRSmall", "{\\an5\\pos(960,940)\\fad(300,300)}"
            "Photosensitivity note: glitch flashes, at most 3 per second.")
    sub_typed(lay, a + 0.8, s1 - 0.05, "DRMono", line, pre="{\\an5\\pos(960,520)}")
    lay.add(a + 3.2, s1 - 0.05, "DRSmall", "{\\an5\\pos(960,600)\\fad(400,0)}"
            f"day {ctx.num} · {dt.date.fromisoformat(ctx.day).strftime('%d.%m.%Y')} · the log is the score")
    lanes_layer(lay, plan, s1, e1, emo, a)
    drops_layer(lay, plan, s1, e1, emo, a)
    post = glitch_filter(plan, s1, e1, a)
    encode(ctx, ["-f", "concat", "-safe", "0", "-i", lst], base, lay, emo, post, seconds, out)
    return seconds


def sub_typed(lay: Layer, start, end, style, text, pre="", cps=40):
    units = list(esc(text))
    step = 2
    t = start
    for n in range(step, len(units) + step, step):
        shown, rest = "".join(units[:n]), "".join(units[n:])
        t_end = end if n >= len(units) else min(end, t + step / cps)
        lay.add(t, t_end, style, pre + shown + (f"{{\\alpha&HFF&}}{rest}" if rest else ""))
        t = t_end
        if t >= end:
            break


def flip_files(ctx, plan: Plan) -> list[tuple[str, str, int, Path]]:
    """The flip-book's pictures in beat order: (junction, view, build, file)."""
    d = ctx.sc["diffrave"]
    names = sorted(p.name for p in (C.HIST / ctx.day).iterdir())
    out = []
    for label, key in d["junctions"]:
        for view in JUNCTION_VIEWS:
            files = []
            for pat in d["builds"]:
                p = pat.replace("{j}", key).replace("{v}", view)
                hit = [n for n in names if fnmatch.fnmatchcase(n, p)]
                if not hit:
                    raise SystemExit(f"diffrave: no picture for {p}")
                files.append(hit[0])
            for k in FLIP:
                out.append((label, view, k, norm(ctx, files[k])))
    return out


def seg_drop(ctx, plan: Plan, out: Path) -> float:
    a, b = plan.sec("drop")
    seconds = b - a
    seq = flip_files(ctx, plan)
    n_beats = round(seconds / plan.beat)
    lines, cuts = [], []
    for k in range(n_beats):
        f0, f1 = round(k * plan.beat * FPS), round((k + 1) * plan.beat * FPS)
        item = seq[k % len(seq)]
        lines.append(f"file '{item[3]}'\nduration {(f1 - f0) / FPS:.4f}\n")
        cuts.append((a + f0 / FPS, a + f1 / FPS, item))
    lines.append(f"file '{seq[(n_beats - 1) % len(seq)][3]}'\n")
    lst = ctx.work / "drop.txt"
    lst.write_text("".join(lines))
    z = f"(1.0+0.035*exp(-10*mod(t,{plan.beat:.5f})))"
    base = (f"[0:v]fps={FPS},scale=w='trunc({W}*{z}/2)*2':h='trunc({H}*{z}/2)*2':eval=frame,"
            f"crop={W}:{H},setsar=1,eq=contrast=1.08:saturation=1.15")
    lay, emo = Layer(a, b), []
    builds = ctx.sc["diffrave"]["build_times"]
    lay.add(a + 0.1, b - 0.1, "Kicker", "{\\an9\\pos(1860,40)\\fad(200,200)}SAME FRAME · THREE BUILDS")
    for s, e, (label, view, k, _p) in cuts:
        lay.add(s, e, "ChTitle", f"{{\\an7\\pos(60,50)}}{esc(label.upper())}")
        lay.add(s, e, "ChTime", f"{{\\an7\\pos(66,180)}}{view.upper()}")
        for i, bt in enumerate(builds):
            on = i == k
            x = 960 + (i - 1) * 230
            fade = "" if on else "\\alpha&H70&"
            lay.add(s, e, "Badge" if on else "Ticker", f"{{\\an5\\pos({x},1010){fade}}}{bt}")
    return encode_ret(ctx, ["-f", "concat", "-safe", "0", "-i", lst], base, lay, emo, "", seconds, out)


def encode_ret(ctx, inputs, base, lay, emo, post, seconds, out) -> float:
    encode(ctx, inputs, base, lay, emo, post, seconds, out)
    return seconds


def heart_overlay(png: Path, idx: int, base: str, plan: Plan, a: float, b: float, x: float, y: float,
                  size: int) -> list[str]:
    """The 🫀, pulsing with the heartbeat (lub on the beat, dub 0.18 s later,
    every two beats) between a and b (segment times)."""
    P2 = 2 * plan.beat
    # mod() of a negative number is negative in ffmpeg: shift by whole periods first.
    off = 64 * P2
    k = (f"(1+0.16*exp(-14*mod(t-{a:.3f}+{off:.4f},{P2:.4f}))"
         f"+0.08*exp(-14*mod(t-{a + 0.18:.3f}+{off:.4f},{P2:.4f})))")
    return [f"[{idx}:v]format=rgba,scale=w='trunc({size}*{k})':h='trunc({size}*{k})':eval=frame[hrt]",
            f"{base}[hrt]overlay=x='{x}-w/2':y='{y}-h/2':eval=frame:"
            f"enable='between(t,{a:.3f},{b:.3f})'[hb]"]


def seg_middle(ctx, plan: Plan, out: Path) -> float:
    """seq2, the heart, the return: one segment."""
    a, _ = plan.sec("seq2")
    h0, h1 = plan.sec("heart")
    r0, r1 = plan.sec("return")
    seconds = r1 - a
    lay, emo = Layer(a, r1), []
    lanes_layer(lay, plan, a, h0, emo, a, fade_in=0.0)
    drops_layer(lay, plan, a, h0, emo, a)
    lanes_layer(lay, plan, r0, r1, emo, a, fade_in=0.05)
    drops_layer(lay, plan, r0, r1, emo, a)
    # The heart: the chat lines, the clock running through the wait.
    lines = [("YOU", c[2], c[3]) for c in plan.chat if h0 - 0.01 <= c[0] < r0]
    layout = R.chat_layout([[w, t_, e_] for w, t_, e_ in lines], h1 - h0, h0)
    for (c, bub) in zip([c for c in plan.chat if h0 - 0.01 <= c[0] < r0], layout):
        t = c[0] + 0.05
        lay.add(t, h1 - 0.1, "PromptWho", f"{{\\an7\\pos(60,{bub['y']})\\fad(80,150)}}YOU · {clock(c[1])}")
        lay.add(t, h1 - 0.1, "Prompt", f"{{\\an7\\pos(60,{bub['text_y']})\\fad(80,150)}}{bub['text']}")
        ctx.sfx.append((t, "pop"))
        if c[3]:
            emo.append(E.Overlay(c[3], bub["x_emoji"], bub["y_emoji"], 100, t + 0.1 - a, h1 - 0.1 - a,
                                 fade_out=0.15, pop=0.2))
    clock_layer(lay, plan, h0, r0, x=1880, y=40)
    lay.add(h0 + 0.2, h1 - 0.1, "DRSmall", "{\\an5\\pos(1450,820)\\fad(300,200)}the kiosk on marge · the trainer · BLE")
    # The return: the line that brings the track back.
    ret = [c for c in plan.chat if c[0] >= r0 - 0.01]
    if ret:
        txt = prompt_lines(ret[0][2], width=60, lines=2)
        lay.add(r0, r1, "PromptWho", "{\\an2\\pos(1120,500)\\fad(60,150)}YOU · " + clock(ret[0][1]), 5)
        lay.add(r0, r1, "Prompt", f"{{\\an8\\pos(1120,520)\\fad(60,150)}}{txt}", 5)
        ctx.sfx.append((r0, "pop"))
        emo.append(E.Overlay("✅", 1120, 400, 130, r0 - a + 0.05, r1 - a, pop=0.15))
    inputs = ["-f", "lavfi", "-i", f"color=c=0x0C0914:s={W}x{H}:r={FPS}"]
    base = (f"[0:v]setsar=1,eq=brightness='if(between(t,{h0 - a:.3f},{r0 - a:.3f}),0,"
            f"{pulse(plan, 0.0, 0.05)})':eval=frame")
    # The heart is drawn by its own overlay (it pulses).
    ass = out.with_suffix(".ass")
    lay.write(ass)
    hp = E.png("🫀", 360)
    heart_in = R._count_inputs(inputs)
    inputs += ["-loop", "1", "-framerate", str(FPS), "-i", hp]
    filt = [f"{base},ass={ass}:fontsdir={render_fonts_dir()}[s0]"]
    filt += heart_overlay(hp, heart_in, "[s0]", plan, h0 - a, r0 - a, 1450, 560, 300)
    post = glitch_filter(plan, a, r1, a)
    filt.append(f"[hb]{post + ',' if post else ''}format=yuv420p,setsar=1[v]")
    base_out = out.with_name(out.stem + "-0.mp4")
    ffmpeg(*inputs, "-filter_complex", ";".join(filt), "-map", "[v]", "-an",
           "-frames:v", str(round(seconds * FPS)), *R.ENC, base_out)
    burn_chunks(base_out, emo, out)
    return seconds


EMOJI_PASS = 5


def burn_chunks(src: Path, emo: list, out: Path):
    """Burns the emoji in passes of at most EMOJI_PASS overlays: ffmpeg 7.1
    ran out of memory (12 GB) with this segment's dozen looped emoji inputs
    in one graph, which five per pass avoid."""
    cur = src
    chunks = [emo[i:i + EMOJI_PASS] for i in range(0, len(emo), EMOJI_PASS)] or [[]]
    for k, chunk in enumerate(chunks):
        nxt = out if k == len(chunks) - 1 else out.with_name(f"{out.stem}-{k + 1}.mp4")
        E.apply(cur, chunk, nxt)
        cur = nxt


def seg_finale(ctx, plan: Plan, out: Path) -> float:
    """The four junctions zoom out into one tiled outline; the end card."""
    f0, f1 = plan.sec("finale")
    e0, e1 = plan.sec("end")
    seconds = e1 - f0
    d = ctx.sc["diffrave"]
    names = sorted(p.name for p in (C.HIST / ctx.day).iterdir())
    tiles = []
    for _label, key in d["junctions"]:
        p = d["builds"][-1].replace("{j}", key).replace("{v}", "top")
        tiles.append(norm(ctx, next(n for n in names if fnmatch.fnmatchcase(n, p))))
    tile = ctx.work / "tile.jpg"
    ins = []
    for t_ in tiles:
        ins += ["-i", t_]
    ffmpeg(*ins, "-filter_complex", "[0:v][1:v][2:v][3:v]xstack=inputs=4:layout=0_0|w0_0|0_h0|w0_h0[v]",
           "-map", "[v]", "-frames:v", "1", "-q:v", "2", tile)
    n = round(seconds * FPS)
    zoom_n = round(2 * plan.bar * FPS)           # two bars of zoom out
    chord = 2 * plan.bar                          # the last chord, after the zoom
    z = f"if(lt(on,{zoom_n}),2-1*(1-pow(1-on/{zoom_n},2)),1)"
    dim = f"-0.5*min(1,max(0,(t-{e0 - f0:.3f})/0.8))"
    base = (f"[0:v]scale={2 * W}:{2 * H},zoompan=z='{z}':x=0:y=0:d=1:s={W}x{H}:fps={FPS},setsar=1,"
            f"drawbox=x=0:y=0:w={W}:h={H}:color=0x{PINK}:t=10:enable='gte(t,{chord:.3f})',"
            f"drawbox=x={W // 2 - 3}:y=0:w=6:h={H}:color=0x{PINK}:t=fill:enable='gte(t,{chord:.3f})',"
            f"drawbox=x=0:y={H // 2 - 3}:w={W}:h=6:color=0x{PINK}:t=fill:enable='gte(t,{chord:.3f})',"
            f"eq=brightness='{dim}':eval=frame")
    lay, emo = Layer(f0, e1), []
    lay.add(f0 + 0.1, f0 + chord - 0.05, "Kicker", "{\\an7\\pos(40,40)\\fad(200,0)}23:17")
    fin = [p_ for p_ in plan.prompts if p_[0] >= hms(d["finale_at"])]
    if fin:
        txt = prompt_lines(fin[0][2], width=48, lines=2)
        lay.add(f0 + 0.2, e0 - 0.1, "PromptWho", "{\\an7\\pos(60,120)\\fad(80,200)}YOU · " + clock(fin[0][0]))
        lay.add(f0 + 0.2, e0 - 0.1, "Prompt", f"{{\\an7\\pos(60,170)\\fad(80,200)}}{txt}")
        ctx.sfx.append((f0 + 0.2, "pop"))
    for i, (label, _k) in enumerate(d["junctions"]):
        x, y = (W // 2 - 30 + (i % 2) * W // 2, H // 2 - 30 + (i // 2) * H // 2)
        lay.add(f0 + chord, e0 - 0.1, "Ticker", f"{{\\an3\\pos({x},{y})\\fad(150,200)}}{esc(label)}")
    emo.append(E.Overlay("🫂", 960, 540, 300, chord, e0 - f0 - 0.1, fade_out=0.3, pop=0.25))
    end_card(ctx, plan, lay, emo, e0, e1, f0)
    encode(ctx, ["-loop", "1", "-framerate", str(FPS), "-i", tile], base, lay, emo, glitch_filter(plan, f0, e0, f0), seconds, out)
    return seconds


def end_card(ctx, plan: Plan, lay: Layer, emo: list, a: float, b: float, seg0: float):
    j, sc = ctx.j, ctx.sc
    c = plan.counts
    lay.add(a + 0.2, b - 0.05, "Kicker", f"{{\\an5\\pos(960,140)\\fad(300,300)}}DAY {ctx.num}  ·  "
            f"{dt.date.fromisoformat(ctx.day).strftime('%d.%m.%Y')}  ·  OPEN CYCLING WORLD")
    lay.add(a + 0.4, b - 0.05, "Title", "{\\an5\\pos(960,300)\\fscx70\\fscy70\\fad(200,300)}DIFF RAVE")
    line = (f"{c['runs']} RUNS · {c['commits']} COMMITS · {c['failed']} FAILED · "
            f"{num_fmt(round(c['gb']))} GB SWEPT")
    sub_typed(lay, a + 0.8, b - 0.05, "DRMono", line, pre="{\\an5\\pos(960,450)}")
    co2 = co2_end_card((j.get("tokens") or {}).get("co2"))
    if co2:
        kg, _label, text = co2
        comp = ((j.get("tokens") or {}).get("co2") or {}).get("comparison") or {}
        bananas = round(comp.get("value", 0)) if comp.get("key") == "banana" else None
        t = a + 1.8
        lay.add(t, b - 0.05, "StatNum", f"{{\\an6\\pos(900,640)\\fad(200,300)}}{kg} KG CO2e")
        if bananas:
            emo.append(E.Overlay("🍌", 1010, 640, 150, t + 0.3 - seg0, b - 0.05 - seg0, pop=0.25,
                                 fade_out=0.3))
            for k in range(16):  # the count up
                v = round(bananas * ((k + 1) / 16) ** 0.6)
                lay.add(t + 0.3 + k * 0.05, t + 0.35 + k * 0.05 if k < 15 else b - 0.05, "StatNum",
                        f"{{\\an4\\pos(1100,640)}}× {v}")
                if k % 3 == 0:
                    ctx.sfx.append((t + 0.3 + k * 0.05, "tick"))
            ctx.sfx.append((t + 1.2, "ding"))
        lay.add(t + 0.6, b - 0.05, "StatLabel", f"{{\\an5\\pos(960,770)\\fad(300,300)}}{esc(text)}")
    if sc.get("teaser"):
        lay.add(a + 3.6, b - 0.05, "Teaser", f"{{\\an5\\pos(960,900)\\fad(400,300)}}{esc(sc['teaser'])}")


# ------------------------------------------------------------------ hooks


def setup(ctx):
    runs = load_runs(ctx.day)
    ctx.plan = make_plan(ctx.day, ctx.sc, ctx.j, runs)
    c = ctx.plan.counts
    log(f"{ctx.day}: diffrave: {c['runs']} runs, {c['commits']} commits, {c['failed']} failed, "
        f"{c['gb']:.1f} GB, {len(ctx.plan.glitch_bars())} glitch bars, "
        f"{len(ctx.plan.janitor_bars())} janitor drops, {ctx.plan.total:.1f} s")


def render(ctx) -> Path:
    plan = ctx.plan
    ctx.xf = 0.0
    work = ctx.work
    parts = [(seg_intro_seq1, "intro"), (seg_drop, "drop"), (seg_middle, "seq2"), (seg_finale, "finale")]
    for fn, sec in parts:
        out = work / f"{sec}.mp4"
        secs = fn(ctx, plan, out)
        ctx.segs.append((out, secs, sec))
    total = ctx.timeline()
    return R.assemble(ctx, total)


# ------------------------------------------------------------------ music


class Band:
    """The instruments: the acid style's kit and pad from music.Music, a 303
    of its own (cutoff and accent per note)."""

    def __init__(self, plan: Plan, key: str, seed: int):
        self.m = Music(bpm=plan.bpm, key=key, seed=seed, style="acid", mode="minor")
        self.plan = plan
        self.cache: dict = {}
        self.step = plan.beat / 4

    def chord(self, bar: int) -> tuple:
        """The bar's chord of the bed; from the last chord on (finale, third
        bar) the tonic is held to the end."""
        f0 = next(b0 for n, b0, _ in self.plan.sections if n == "finale")
        if bar >= f0 + 2:
            return self.m.chord(0, 0)
        return self.m.chord(CHORDS[bar % len(CHORDS)], 0)

    def acid(self, semi: int, steps: float, cut: int, acc: bool) -> list:
        """A 303 note: a saw through a resonant state-variable low-pass whose
        cutoff snaps open and closes again; `cut` 0–7 opens it further."""
        key = ("acid", semi, round(steps * 4), cut, acc)
        got = self.cache.get(key)
        if got is not None:
            return got
        n = max(200, round(steps * self.step * RATE))
        f = hz(semi)
        inc = f / RATE
        base = 160 + 110 * cut
        env = (1500 + 260 * cut) * (1.35 if acc else 1.0)
        q = 0.14 if acc else 0.2
        low = band = 0.0
        out = []
        for i in range(n):
            x = 2 * ((i * inc) % 1) - 1
            fc = base + env * math.exp(-i / (0.06 * RATE))
            fk = 2 * math.sin(math.pi * min(fc, RATE / 6) / RATE)
            low += fk * band
            high = x - low - q * band
            band += fk * high
            out.append(math.tanh((1.9 if acc else 1.4) * low + 0.4 * band))
        a_, r_ = 25, min(600, n // 3)
        for i in range(n):
            e = min(1.0, i / a_, (n - i) / r_)
            out[i] = (out[i] * 0.85 + 0.3 * math.sin(2 * math.pi * f * i / RATE)) * e
        self.cache[key] = out
        return out

    def glitch(self) -> list:
        """A failed run: bit-crushed noise and a falling zap."""
        got = self.cache.get("glitch")
        if got is not None:
            return got
        rng = random.Random(27)
        n = round(0.32 * RATE)
        out, held, ph = [], 0.0, 0.0
        for i in range(n):
            if i % 11 == 0:
                held = round(rng.uniform(-1, 1) * 4) / 4
            f = 1400 * math.exp(-i / (0.06 * RATE)) + 90
            ph += f / RATE
            zap = 1.0 if (ph % 1) < 0.5 else -1.0
            e = math.exp(-i / (0.09 * RATE))
            out.append((0.55 * held + 0.45 * zap) * e * 0.5)
        self.cache["glitch"] = out
        return out

    def drop(self, semi: int, gb: float) -> list:
        """A janitor deletion: an 808 falling into a low root, longer and
        louder the more GB."""
        key = ("drop", semi, round(min(4.0, math.log10(1 + gb)), 1))
        got = self.cache.get(key)
        if got is not None:
            return got
        L = min(1.0, math.log10(1 + gb) / 2.3)
        n = round((0.7 + 0.9 * L) * RATE)
        f = hz(semi)
        ph, out = 0.0, []
        for i in range(n):
            ph += 2 * math.pi * f * (1 + 2.5 * math.exp(-i / (0.05 * RATE))) / RATE
            x = math.sin(ph) * (0.55 + 0.45 * math.exp(-i / (0.4 * RATE)))
            out.append(math.tanh(2.0 * x) * min(1.0, (n - i) / 3000) * (0.6 + 0.5 * L))
        self.cache[key] = out
        return out

    def heart(self) -> list:
        """lub – dub."""
        got = self.cache.get("heart")
        if got is not None:
            return got
        n = round(0.5 * RATE)
        out = [0.0] * n
        for off, f, g in ((0, 58.0, 1.0), (round(0.18 * RATE), 50.0, 0.7)):
            ph = 0.0
            for i in range(n - off):
                ph += 2 * math.pi * f * (1 + 0.8 * math.exp(-i / (0.015 * RATE))) / RATE
                out[off + i] += math.sin(ph) * math.exp(-i / (0.07 * RATE)) * g
        self.cache["heart"] = out
        return out

    def stab(self, chord: tuple) -> list:
        key = ("stab", chord)
        got = self.cache.get(key)
        if got is not None:
            return got
        n = round(self.step * 1.6 * RATE)
        out = [0.0] * n
        for s in chord[:3]:
            _add(out, 0, self.m.tone("pulse50", s + 12, n), 0.6 / 3)
        self.cache[key] = out
        return out


def _add(out, start, data, gain=1.0):
    """out[start:] += data * gain, for a list or an array (clipped at the end)."""
    if start < 0:
        data, start = data[-start:], 0
    end = min(len(out), start + len(data))
    if end <= start:
        return
    seg = out[start:end]
    vals = [a + b * gain for a, b in zip(seg, data)]
    out[start:end] = array("d", vals) if isinstance(out, array) else vals


def cached_score(plan: Plan, key: str, seed: int, day: str) -> array:
    """The score, kept in the day's work folder by a hash of the plan, so a
    render again after a picture fix does not synthesise it again."""
    import hashlib
    h = hashlib.sha256(repr((plan, key, seed, SCORE_VERSION)).encode()).hexdigest()[:16]
    p = C.WORK / day / "diffrave-cache" / f"score-{h}.f32"
    if p.is_file():
        a = array("f")
        a.frombytes(p.read_bytes())
        return a
    out = score(plan, key=key, seed=seed)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(f".{p.name}.tmp")
    tmp.write_bytes(out.tobytes())
    tmp.replace(p)
    return out


SCORE_VERSION = 1


def score(plan: Plan, key: str = "A", seed: int = 27, upto: float | None = None) -> array:
    """The soundtrack (mono floats at RATE), loudness-normalised like the
    day's band (RMS about −19 dBFS, peaks at most −2.5 dBFS). `upto`: only
    the first seconds (tests)."""
    total = plan.total if upto is None else min(plan.total, upto)
    n = round(total * RATE)
    out = array("d", bytes(8 * (n + 2 * RATE)))
    band = Band(plan, key, seed)
    m, beat, bar, step = band.m, plan.beat, plan.bar, plan.beat / 4

    def at(t):
        return round(t * RATE)

    def drums(b, pattern, gain=1.0, only=None):
        pat = M_DRUMS[pattern]
        for voice, line in pat.items():
            if only and voice not in only:
                continue
            for s, c in enumerate(line[:16]):
                if c != ".":
                    _add(out, at(b * bar + s * step), m.drum(voice, {"x": 1.0, "X": 1.25, "g": 0.35}.get(c, 1.0)),
                         gain)

    sec_of = {}
    for name, b0, nb in plan.sections:
        for b in range(b0, b0 + nb):
            sec_of[b] = (name, b - b0, nb)
    nbars = min(plan.bars, int(math.ceil(total / bar)) + 1)
    runs_in_bar: dict[int, int] = {}
    for r in plan.runs:
        runs_in_bar[int(r.vt / bar)] = runs_in_bar.get(int(r.vt / bar), 0) + 1
    pad_ok = {"intro", "seq1", "drop", "seq2", "return", "finale", "end"}
    for b in range(nbars):
        name, i, nb = sec_of[b]
        chord = band.chord(b)
        t0 = b * bar
        # The chord bed.
        if name in pad_ok:
            alpha = 0.02 + (0.03 * i / nb if name == "intro" else 0.015 if name in ("drop", "return") else 0.0)
            g = {"intro": 0.35 + 0.5 * i / nb, "end": 0.9 * (1 - i / nb) + 0.1}.get(name, 1.0)
            if name == "finale" and i >= 2:
                g = 1.4
            _add(out, at(t0), m.pad(chord, round(bar * RATE), round(alpha, 3)), 0.06 * g)
        if name == "intro":
            if i >= 2:
                for s in range(0, 16, 2):
                    _add(out, at(t0 + s * step), m.drum("h", 0.35 + 0.4 * (s / 16)), 0.6)
            if i == nb - 1:
                _add(out, at(t0), m.drum("riser"), 1.0)
            continue
        if name in ("seq1", "seq2"):
            dens = runs_in_bar.get(b, 0)
            pat = "acidjack" if dens >= 6 else "acid" if dens >= 2 else "acidhalf"
            if name == "seq2" and i == nb - 1:
                for s in range(0, 8):
                    if s % 4 == 0:
                        _add(out, at(t0 + s * step), m.drum("k"), 1.0)
                _add(out, at(t0 + 8 * step), m.drum("s", 1.1), 1.0)
            else:
                drums(b, pat)
            if b == plan.sections[1][1]:
                _add(out, at(t0), m.drum("crash"), 1.0)
            # The ghost line underneath, closed.
            for s, ln, ti, octv in M_BASS["acid"]:
                if name == "seq2" and i == nb - 1 and s >= 8:
                    continue
                _add(out, at(t0 + s * step), band.acid(chord[ti] - 36 + 12 * octv, ln * 0.9, 0, False), 0.09)
        elif name in ("drop", "return", "finale"):
            if name == "finale" and i >= 2:
                if i == 2:
                    _add(out, at(t0), m.drum("crash"), 1.2)
                    _add(out, at(t0), band.acid(chord[0] - 24, 16, 2, True), 0.22)
                    _add(out, at(t0), m.drum("k"), 1.1)
                continue
            cut = min(7, i // 2) if name == "drop" else 7
            pats = ["acid", "acid2"]
            for s, ln, ti, octv in M_BASS[pats[(i // 2) % 2]]:
                if name == "drop" and i == nb - 1 and s >= 8:
                    continue
                acc = (s + b) % 3 == 0
                _add(out, at(t0 + s * step), band.acid(chord[ti] - 24 + 12 * octv, ln * 0.9, cut, acc), 0.21)
            # off-beat stabs
            for s in (2, 10, 14) if i % 2 else (6, 14):
                _add(out, at(t0 + s * step), band.stab(chord), 0.22)
            if name == "drop" and i == nb - 1:
                drums(b, "acid", only=("k",))
                for s in range(8, 16):
                    _add(out, at(t0 + s * step), m.drum("s", round(0.35 + 0.65 * (s - 8) / 7, 2)), 1.0)
                _add(out, at(t0), m.drum("riser"), 1.0)
            else:
                drums(b, "acidjack" if (name == "drop" and i >= 8) or name == "return" else "acid")
            if i == 0:
                _add(out, at(t0), m.drum("crash"), 1.0)
        elif name == "heart":
            for k in range(0, 4, 2):
                _add(out, at(t0 + k * beat), band.heart(), 0.75)
            if i == nb - 1:
                _add(out, at(t0 + 2 * beat), m.drum("riser")[len(m.drum("riser")) // 2:], 0.8)
        elif name == "end":
            if i < 2:
                for s in range(2, 16, 4):
                    _add(out, at(t0 + s * step), m.drum("o"), 0.35 * (1 - i / 2))

    lane_ti = {ln[0]: ln[4] for ln in LANES}
    # The data: runs → 303 notes on the lane's chord tone.
    for r in plan.runs:
        name = plan.section_at(r.vt)
        if name in ("heart", "drop", "intro", "end") or r.vt >= total:
            continue
        if name == "finale" and r.vt >= plan.sec("finale")[0] + 2 * bar:
            continue
        b = int(r.vt / bar)
        if sec_of[b][0] == "seq2" and sec_of[b][1] == sec_of[b][2] - 1 and r.vt - b * bar >= bar / 2:
            continue
        chord = band.chord(b)
        semi = chord[lane_ti.get(r.machine, 0) % len(chord)] - 24
        if r.seconds > 600:
            semi += 12
        steps = 1 + min(3, int(math.log10(r.seconds + 1)))
        tq = plan.q(r.vt, step)
        cut = 3 + min(4, int(math.log10(r.seconds + 1)))
        _add(out, at(tq), band.acid(semi, steps * 0.9, cut, r.seconds > 600), 0.2)
    # Commits: a stab on the next off-beat 8th.
    for _s, vt, _sha, _subj in plan.commits:
        name = plan.section_at(vt)
        if name not in ("seq1", "seq2", "return") or vt >= total:
            continue
        tq = math.ceil((vt - step) / (2 * step)) * 2 * step + step
        _add(out, at(tq), band.stab(band.chord(int(tq / bar))), 0.18)
    # Prompts: the square lead, a dotted-8th echo; the pitch walks the chord.
    for k, (_s, vt, _txt) in enumerate(plan.prompts):
        name = plan.section_at(vt)
        if name not in ("seq1", "seq2") or vt >= total:
            continue
        tq = plan.q(vt, 2 * step)
        chord = band.chord(int(tq / bar))
        semi = chord[k % len(chord)] + 12
        tone = m.tone("pulse50", semi, round(2 * step * RATE))
        _add(out, at(tq), tone, 0.05)
        _add(out, at(tq + 3 * step), tone, 0.022)
    # Janitor: a drop per bar on the downbeat.
    for bar_i, gb, _items in plan.janitor_bars():
        t = bar_i * bar
        if t >= total or plan.section_at(t) in ("heart", "drop"):
            continue
        _add(out, at(t), band.drop(band.chord(bar_i)[0] - 36, gb), 0.5)
    # Failed runs: the glitch on beats 1 and 3 of their bar (not in the heart).
    for t in plan.flashes():
        if t >= total or plan.section_at(t) in ("heart", "drop"):
            continue
        _add(out, at(t), band.glitch(), 0.35)
    del out[n:]
    rms = math.sqrt(sum(x * x for x in out) / max(1, n))
    peak = max(1e-9, max(abs(x) for x in out))
    g = min(0.11 / max(rms, 1e-9), 0.75 / peak)
    res = array("f", (x * g for x in out))
    fade = min(n // 2, RATE)
    for i in range(fade):  # fade out over the last second
        res[n - 1 - i] *= i / fade
    return res


def music(ctx, total, sections):
    key = ctx.sc.get("key", "A")
    log(f"{ctx.day}: diffrave music: acid in {key} minor, {ctx.plan.bpm} bpm, data-driven")
    out = cached_score(ctx.plan, key, ctx.num, ctx.day)
    n = round(total * RATE)
    if len(out) < n:
        out.extend([0.0] * (n - len(out)))
    return out[:n]
