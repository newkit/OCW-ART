"""The flow of a day video (ART-PROJECT 3.3): everything that happens in the
picture sits on the beat grid of the day's music.

Pure functions, no ffmpeg: the beat grid (`Grid`), reading times, the pacing
of a chapter's shots (short runs of pictures, then a longer one), the
time-lapse's picture plan, the lengths of the title and the end card in
whole bars, and the few kinds of transitions with the rule that picks one.

The grid is the music's own (music.py lays its bars out from t = 0, a bar is
`round(4 * 60 / bpm * RATE)` samples): a segment of the video starts on a
bar line, a shot on a beat, a text or a sound on a beat or a 16th.
"""

from __future__ import annotations

import math
import random
import zlib
from dataclasses import dataclass

from .core import FPS, RATE

# Nothing in the picture changes more often than this (pictures of a run,
# text blocks, numbers): at most three changes a second.
MAX_CHANGES_PER_S = 3.0
MIN_HOLD_S = 1.0 / MAX_CHANGES_PER_S

# How long a picture is looked at, at least (a still in a short run), and
# the time before and after a text in its shot.
MIN_LOOK_S = 2.0
MIN_SPLIT_S = 4.2      # before, the wipe, after
MIN_CLIP_S = 1.5


def stable(*parts) -> int:
    """A seed from values, the same in every process (unlike hash())."""
    return zlib.crc32(repr(parts).encode())


def read_time(text: str) -> float:
    """Seconds a text needs to be read once, calmly (about 18 characters a
    second, and never less than a second and a half)."""
    return max(1.5, 0.9 + len(" ".join(str(text).split())) / 18.0)


@dataclass(frozen=True)
class Grid:
    """The beat grid of a video at `bpm`."""
    bpm: float

    @property
    def bar(self) -> float:
        # The music's bar is a whole number of samples (music.Music.bar_n).
        return round(4 * 60.0 / self.bpm * RATE) / RATE

    @property
    def beat(self) -> float:
        return self.bar / 4

    @property
    def sixteenth(self) -> float:
        return self.bar / 16

    @property
    def unit(self) -> float:
        """The cut unit: the shortest of an 8th, a beat or two beats that
        still holds a picture for a third of a second (no faster flashing)."""
        for k in (0.5, 1, 2, 4):
            if self.beat * k >= MIN_HOLD_S - 1e-9:
                return self.beat * k
        return self.bar

    def snap(self, t: float, step: float | None = None) -> float:
        """t on the grid of `step` (default: 16ths), the nearest line."""
        step = step or self.sixteenth
        return round(t / step) * step

    def up(self, t: float, step: float | None = None) -> float:
        """The first grid line at or after t."""
        step = step or self.unit
        return math.ceil(t / step - 1e-6) * step

    def units(self, seconds: float, lo: int = 1) -> int:
        return max(lo, round(seconds / self.unit))

    def units_up(self, seconds: float, lo: int = 1) -> int:
        return max(lo, math.ceil(seconds / self.unit - 1e-6))

    def bars(self, seconds: float, lo: int = 1) -> int:
        return max(lo, round(seconds / self.bar))

    def bars_up(self, seconds: float, lo: int = 1) -> int:
        return max(lo, math.ceil(seconds / self.bar - 1e-6))

    @property
    def units_per_bar(self) -> int:
        return max(1, round(self.bar / self.unit))

    def on_grid(self, t: float, step: float | None = None, tol: float = 1e-4) -> bool:
        step = step or self.sixteenth
        return abs(t - round(t / step) * step) <= tol


def frame(t: float) -> int:
    """The video frame that shows time t."""
    return round(t * FPS)


# ---------------------------------------------------------------- chapters

def shot_kind(shot: dict) -> str:
    """still, clip, split, flicker or card (a card, a chat, an incident or
    a concept's own kind: its length is the script's)."""
    from .core import VIDEO
    if shot.get("kind") or "card" in shot or "chat" in shot:
        return "card"
    if "split" in shot:
        return "split"
    if "flicker" in shot:
        return "flicker"
    name = str(shot.get("file", ""))
    return "clip" if "." + name.rsplit(".", 1)[-1].lower() in VIDEO else "still"


def shot_floor(shot: dict, grid: "Grid | None" = None) -> float:
    """The shortest a shot may get: its note (which arrives one or two cut
    units after the cut and leaves just before the next) must be readable."""
    kind = shot_kind(shot)
    lead = 2 * grid.unit if grid else 0.5
    note = read_time(shot["note"]) + lead + 0.25 if shot.get("note") else 0.0
    if kind == "split":
        return max(MIN_SPLIT_S, note)
    if kind == "still":
        return max(MIN_LOOK_S, note)
    if kind == "clip":
        return max(MIN_CLIP_S, note)
    if shot.get("text"):  # a card with its own text
        return max(note, read_time(shot["text"]) + 0.6)
    return note


# The pacing of a chapter's stills, as weights: a run of short ones and a
# long one to look at, the long one first or last, or (two stills) one
# longer than the other. Never the same figure twice in a row.
PACES = ("run-hold", "hold-run", "run-hold-run")


def pace_weights(n: int, figure: str) -> list[float]:
    if n <= 1:
        return [1.0] * n
    if n == 2:
        return [1.0, 1.7] if figure != "hold-run" else [1.7, 1.0]
    if figure == "run-hold":
        return [1.0] * (n - 1) + [2.2]
    if figure == "hold-run":
        return [2.2] + [1.0] * (n - 1)
    w = [1.0] * n
    w[n // 2] = 2.2
    return w


def chapter_plan(grid: Grid, shots: list[dict], seed, min_seconds: float = 0.0,
                 figure: str | None = None, keep: bool = False) -> list[float]:
    """The seconds of each shot of a chapter, on the grid: every length a
    whole number of cut units, the chapter a whole number of bars, about as
    long as the script's seconds in sum (never shorter than `min_seconds`,
    the time its texts need). Clips, splits and cards keep the script's
    length (snapped); the stills share the rest by the pacing `figure`
    (default: picked by `seed`) – unless `keep`: then every shot keeps the
    script's length, only snapped."""
    u, upb = grid.unit, grid.units_per_bar
    want = [float(s.get("seconds", 3.5)) for s in shots]
    kinds = [shot_kind(s) for s in shots]
    floors = [grid.units_up(shot_floor(s, grid)) for s in shots]
    flex = [i for i, k in enumerate(kinds) if k == "still"] if not keep else []
    fixed = [i for i in range(len(shots)) if i not in flex]
    n = [0] * len(shots)
    for i in fixed:
        n[i] = max(grid.units(want[i]), floors[i])
    total = max(sum(want), min_seconds)
    bars = max(2 if total > grid.bar * 1.5 else 1, grid.bars(total))
    need = sum(n[i] for i in fixed) + sum(floors[i] for i in flex)
    while bars * upb < need or bars * grid.bar < min_seconds - 1e-6:
        bars += 1
    free = bars * upb - sum(n[i] for i in fixed)
    if flex:
        figure = figure or PACES[stable(seed, "pace") % len(PACES)]
        w = pace_weights(len(flex), figure)
        ideal = [free * wk / sum(w) for wk in w]
        got = [max(floors[i], round(x)) for x, i in zip(ideal, flex)]
        while sum(got) > free:  # take from the one furthest above its floor
            k = max(range(len(flex)), key=lambda k: (got[k] - floors[flex[k]], got[k]))
            got[k] -= 1
        while sum(got) < free:  # give to the one furthest below its share
            k = max(range(len(flex)), key=lambda k: (ideal[k] - got[k], w[k]))
            got[k] += 1
        for k, i in enumerate(flex):
            n[i] = got[k]
    elif free > 0 and shots:
        n[-1] += free  # the last shot fills the bar
    return [k * u for k in n]


def chapter_figures(n_chapters: int, seed) -> list[str]:
    """A pacing figure per chapter, by the day's seed, never the same twice
    in a row."""
    r = random.Random(stable(seed, "figures"))
    out: list[str] = []
    for _ in range(n_chapters):
        out.append(r.choice([p for p in PACES if not out or p != out[-1]]))
    return out


# -------------------------------------------------------------- time-lapse

def spread(times: list[float], m: int) -> list[int]:
    """Which m of the day's pictures the time-lapse shows (indices, rising):
    spread half by their number and half by the clock, so a burst of a
    thousand pictures in one hour does not fill the time-lapse with one
    minute (the clock would stand still) and a quiet night is not skipped.
    Never the same picture twice while there are enough of them."""
    n = len(times)
    if n <= 1 or m <= 1:
        return [0] * max(0, m) if n else []
    span = (times[-1] - times[0]) or 1.0
    key = [(i / (n - 1) + (times[i] - times[0]) / span) / 2 for i in range(n)]
    out, i = [], 0
    step = max(1, n // (4 * m))                    # neighbours in a burst look alike: skip a few
    for k in range(m):
        want = k / (m - 1)
        left = m - 1 - k
        lo = i if not out else min(n - 1 - left, out[-1] + step)
        lo = max(lo, (out[-1] + 1) if out else 0)
        hi = max(lo, n - 1 - left)                 # leave one picture for every slot to come
        if n < m:                                  # fewer pictures than slots: repeats
            lo, hi = (out[-1] if out else 0), n - 1
        j = lo
        while j < hi and abs(key[j + 1] - want) <= abs(key[j] - want):
            j += 1
        out.append(j)
        i = j
    return out


def timelapse_plan(grid: Grid, n_pictures: int, target_s: float = 18.0,
                   times: list[float] | None = None) -> list[tuple[int, float]]:
    """The time-lapse as (picture index, seconds): one picture per cut unit,
    spread over the day's pictures (`times`, their seconds of the day:
    `spread`; without them evenly by number), the last picture of every
    four-bar phrase held twice as long; a whole number of four-bar phrases
    (two bars for a day with very few pictures), about `target_s` long."""
    if n_pictures <= 0:
        return []
    upb = grid.units_per_bar
    bars = max(4, 4 * round(target_s / grid.bar / 4))
    while bars > 4 and (bars - 4) * upb >= n_pictures * 1.5:
        bars -= 4
    if n_pictures < 2 * upb:
        bars = 2
    slots = []  # units per picture
    for b in range(bars):
        k = 0
        while k < upb:
            hold = 2 if (b % 4 == 3 or b == bars - 1) and k == upb - 2 and upb >= 2 else 1
            slots.append(hold)
            k += hold
    m = len(slots)
    if times and len(times) == n_pictures and n_pictures > 1:
        idx = spread(times, m)
    else:
        idx = [round(i * (n_pictures - 1) / max(1, m - 1)) for i in range(m)] if n_pictures > 1 else [0] * m
    return [(i, h * grid.unit) for i, h in zip(idx, slots)]


# ------------------------------------------------------------- transitions

# The kinds (ART-PROJECT 3.3): a cut, a push in the reading direction between
# chapters, a short fade where the section changes (title, time-lapse,
# features, end card). Seconds of each at a tempo: transition_seconds().
CUT, PUSH, FADE = "cut", "push", "fade"
XFADE_NAME = {PUSH: "smoothleft", FADE: "fade", CUT: "fade"}


def transition_seconds(grid: Grid, kind: str) -> float:
    """A whole number of frames, even (so half of it is frames too). A cut
    takes two frames of overlap in the join (one before the bar line, where
    the old picture still shows, one after)."""
    if kind == CUT:
        return 2 / FPS
    s = min(0.34, max(0.2, grid.beat / 2)) if kind == PUSH else min(0.5, max(0.3, grid.beat))
    return max(2, 2 * round(s * FPS / 2)) / FPS


def transition_kind(prev_section: str, section: str, fill: str | None) -> str:
    """The transition into a segment of music section `section` after one
    of `prev_section`, whose last bar plays `fill` (the music's "fill",
    "build", "stop" or None)."""
    if fill == "stop":
        return CUT  # the music breaks off: the picture cuts with it
    if prev_section == "groove" and section == "groove":
        return PUSH
    if prev_section == "drive" and section == "groove":
        return PUSH
    return FADE
