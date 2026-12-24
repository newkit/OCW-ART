#!/usr/bin/env python3
"""A sound-only comparison of the videos' effects, old and new (ART-PROJECT 3.2).

    tools/sound_proof.py OUT.wav [--style liquid-dnb] [--bpm 172] [--key F] [--seed 42]

Part 1, dry, per job in this order – opening, chapter change, transition,
note, counter, end card: the old sound, a pause, the new sound (for notes
and counters several, as a video uses them). Part 2: eight bars of the day's
music with the old sounds on top at their old levels, then the same eight
bars with the new ones under it.

The old sounds (bell, whoosh, pop, tick, ding; ocwart/sfx.py until v2.20)
live only here, for this comparison: no video uses them any more.
"""

from __future__ import annotations

import argparse
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from ocwart import music as M  # noqa: E402
from ocwart import sfx as S  # noqa: E402
from ocwart.core import RATE  # noqa: E402


# ------------------------------------------------- the old sounds, as they were
def old_whoosh(rng):
    n = round(0.7 * RATE)
    out, lp = [], 0.0
    for i in range(n):
        t = i / n
        a = 0.02 + 0.5 * math.sin(math.pi * t) ** 2
        lp += a * (rng.uniform(-1, 1) - lp)
        out.append(lp * math.sin(math.pi * t) * 0.9)
    return [x * 0.5 for x in out]  # mixed at half gain


def old_bell():
    n = round(1.6 * RATE)
    parts = [(2300, 1.0, 1.4), (2300 * 2.76, 0.4, 0.7), (2300 * 5.4, 0.2, 0.35), (2310, 0.6, 1.4)]
    one = [sum(a * math.sin(2 * math.pi * f * i / RATE) * math.exp(-i / (d * RATE / 3))
               for f, a, d in parts) * 0.2 for i in range(n)]
    out = [0.0] * (n + round(0.18 * RATE))
    for start in (0, round(0.18 * RATE)):
        for i, v in enumerate(one):
            out[start + i] += v
    return out


def old_pop():
    n = round(0.12 * RATE)
    return [math.sin(2 * math.pi * (900 - 500 * i / n) * i / RATE) * (1 - i / n) * 0.35 for i in range(n)]


def old_tick():
    n = round(0.025 * RATE)
    return [math.sin(2 * math.pi * 1800 * i / RATE) * (1 - i / n) * 0.18 for i in range(n)]


def old_ding():
    n = round(1.2 * RATE)
    return [(math.sin(2 * math.pi * 1318.5 * i / RATE) + 0.5 * math.sin(2 * math.pi * 1975.5 * i / RATE))
            * math.exp(-i / (0.35 * RATE)) * 0.25 for i in range(n)]


def old_ticks():
    """An end card's counter as it was: a tick every third step of 24."""
    out = [0.0] * round(1.2 * RATE)
    for k in range(0, 24, 3):
        s = round(k / 30 * 1.4 * RATE)
        for i, v in enumerate(old_tick()):
            out[s + i] += v
    return out


# ---------------------------------------------------------------------- the file
def put(out: list, at: float, data, gain=1.0):
    s = round(at * RATE)
    if len(out) < s + len(data):
        out.extend([0.0] * (s + len(data) - len(out)))
    for i, v in enumerate(data):
        out[s + i] += v * gain


def build(style: str, bpm: int, key: str, seed: int) -> tuple[list, list[str]]:
    band = M.Music(bpm, key, seed=seed, style=style)
    bar = band.bar_n / RATE
    segs = [(0.0, "groove"), (4 * bar, "groove"), (8 * bar, "groove")]
    plan = band.plan(8 * bar, segs)
    d = S.SoundDesign(band, plan, seed)
    g = d.grid
    rng = random.Random(seed)
    out: list = []
    notes = [f"{band.describe()}; times in seconds"]
    t = 0.5

    def pair(name, old, new_list):
        nonlocal t
        notes.append(f"{t:5.1f}  {name}: old")
        put(out, t, old)
        t += len(old) / RATE + 0.6
        notes.append(f"{t:5.1f}  {name}: new")
        for data in new_list:
            put(out, t, data)
            t += len(data) / RATE + 0.35
        t += 0.9

    pair("opening", old_bell(), [d.make("open", 0)[0], d.make("open", bar)[0]])
    pair("chapter change", old_whoosh(rng), [d.make("chapter", bar)[0], d.make("chapter", 2 * bar)[0]])
    pair("transition", old_whoosh(rng), [d.make("move", 0)[0], d.make("move", bar)[0]])
    pair("note", old_pop(), [d.make("note", k * bar)[0] for k in range(5)])
    run: list = []
    for k in range(10):
        put(run, k * g.unit, d.make("count", 6 * bar)[0])
    pair("counter", old_ticks(), [run])
    pair("end card", old_ding(), [d.make("end", 7 * bar)[0], d.make("end", 6 * bar)[0]])

    # Part 2: in the music. A chapter change at bar 4.
    music = list(band.render(8 * bar, segs))
    u = g.unit
    notes.append(f"{t:5.1f}  in the music: old sounds on top (bell, pops, whoosh into bar 5, ticks, ding)")
    put(out, t, music)
    put(out, t + 0.25, old_bell())
    for at in (1 * bar + u, 2 * bar + 0.5, 3 * bar + 0.5, 5 * bar + 0.5):
        put(out, t + at, old_pop())
    put(out, t + 4 * bar - 0.25, old_whoosh(rng))
    put(out, t + 6 * bar, old_ticks())
    put(out, t + 7 * bar, old_ding())
    t += 8 * bar + 1.2
    notes.append(f"{t:5.1f}  in the music: new sounds under it, on the beat (the fill and the crash mark bar 5)")
    d2 = S.SoundDesign(band, plan, seed)
    events = [(2 * u, "open"), (1 * bar + u, "note"), (2 * bar + u, "note"), (3 * bar + u, "note"),
              (4 * bar + u, "chapter"), (5 * bar + u, "note")]
    events += [(6 * bar + k * u, "count") for k in range(4)] + [(7 * bar, "end")]
    track, placed = S.place(events, d2, 8 * bar, music)
    put(out, t, music)
    put(out, t, track)
    notes.append("        " + str(S.levels(music, track, placed, bar)))
    return out, notes


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out")
    ap.add_argument("--style", default="liquid-dnb")
    ap.add_argument("--bpm", type=int, default=172)
    ap.add_argument("--key", default="F")
    ap.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()
    out, notes = build(a.style, a.bpm, a.key, a.seed)
    S.write_wav(Path(a.out), out)
    Path(a.out).with_suffix(".txt").write_text("\n".join(notes) + "\n")
    print("\n".join(notes))


if __name__ == "__main__":
    main()
