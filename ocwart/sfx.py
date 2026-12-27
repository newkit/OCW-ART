"""The sound effects of the videos (ART-PROJECT 3.2 *Effects*): a small
family of designed sounds per job, made by our own code (no samples, no
licences) from the day's music – its voices, its key, the chord of the bar
they fall in, its beat.

Jobs: `open` (the title lands), `chapter` (a chapter's title arrives),
`move` (a swell into a new section where the music has no fill or riser of
its own), `note` (a note on a picture), `count` (a number of the day lands),
`end` (the end card's numbers are complete).

    design = SoundDesign(music.Music(...), plan, seed)
    samples, lead_in = design.make("note", t)

Every sound is low-passed, short and quiet: it sits under the music, never
on top (`CEIL_DB`, `LEVEL_DB`, `MAX_S`); no bell, no chime, no high ringing
tone. Each job has several variants (voice, chord tone, figure), ordered by
the day's seed; within one video no sound is made twice in the same form.

The old names of render.Ctx.sfx still work: "bell" → open, "ding" → end,
"pop" → note, "tick" → count, "whoosh" → move.
"""

from __future__ import annotations

import itertools
import math
import random
import wave
import zlib
from array import array
from pathlib import Path

from .core import RATE
from .flow import Grid, stable

JOBS = ("open", "chapter", "move", "note", "count", "end")
ALIAS = {"bell": "open", "ding": "end", "pop": "note", "tick": "count", "whoosh": "move"}

# No effect peaks above the ceiling; each job has its own level below it
# (dBFS, peak) and its longest length (seconds). The music runs at an RMS of
# about −19 dBFS with peaks up to −2.5 dBFS (music.Music.render).
CEIL_DB = -12.0
LEVEL_DB = {"open": -12.0, "chapter": -14.0, "move": -15.0, "note": -13.0, "count": -16.0, "end": -12.0}
MAX_S = {"open": 0.9, "chapter": 0.5, "move": 0.6, "note": 0.2, "count": 0.07, "end": 1.0}
# The register of the tonal sounds: fundamentals from G3 up to about C5
# (semitones from A4; a figure's upper note may go a few steps above), so
# nothing rings high and a phone still plays them.
LOW, HIGH, TOP = -14, 3, 8
# The low-pass every sound goes through (two poles, about 1.6 kHz).
LP_ALPHA = 0.2


def db(x: float) -> float:
    return 20 * math.log10(max(x, 1e-12))


def amp(d: float) -> float:
    return 10 ** (d / 20)


def lowpass(xs, alpha):
    out, y = [], 0.0
    for x in xs:
        y += alpha * (x - y)
        out.append(y)
    return out


def fold(semi: int, lo: int = LOW) -> int:
    """The pitch moved by octaves into the effects' register (the octave
    from `lo` up)."""
    return lo + (semi - lo) % 12


def crc(samples) -> int:
    return zlib.crc32(array("f", samples).tobytes())


class SoundDesign:
    """The effects of one video. `music`: the day's band (music.Music) – its
    voices and key; `plan`: its bars (music.Music.plan), so a sound takes the
    chord and the key lift of the bar it falls in (None: the tonic chord);
    `seed`: the day's seed, which orders the variants."""

    def __init__(self, music, plan=None, seed=1):
        self.m, self.plan, self.seed = music, plan, seed
        self.grid = Grid(music.bpm)
        st = music.st
        voices = []
        for w in (st["harm"]["wave"], st["lead"]["wave"]):
            if w not in voices:
                voices.append(w)
        self.voices = voices
        self.bass = st["bass"]["wave"]
        self.counts = {j: 0 for j in JOBS}
        self.made: set[int] = set()
        self._order: dict[str, list] = {}

    # ------------------------------------------------------------ helpers
    def chord_at(self, t: float) -> tuple:
        """The chord (semitones from A4) of the bar that holds t."""
        if not self.plan:
            return self.m.chord(0, 0)
        b = min(len(self.plan) - 1, max(0, int(t / self.grid.bar + 1e-6)))
        return self.plan[b][0]

    def gap(self) -> float:
        """The step of a two- or three-note figure: a 16th, halved until it
        is short (a figure stays one gesture at a slow tempo)."""
        g = self.grid.sixteenth
        while g > 0.115:
            g /= 2
        return g

    def variants(self, job: str) -> list:
        """The job's variants in the day's order."""
        if job not in self._order:
            order = list(self.OPTIONS[job])
            random.Random(stable(self.seed, job, self.m.style_name)).shuffle(order)
            self._order[job] = order
        return self._order[job]

    def tone(self, wave_: str, semi: int, seconds: float, tau: float, attack: float = 0.004) -> list:
        """A note of one of the band's voices, with its own short decay."""
        n = max(64, round(seconds * RATE))
        raw = self.m.tone(wave_, semi, n)
        a = max(1, round(attack * RATE))
        return [raw[i] * math.exp(-i / (tau * RATE)) * min(1.0, i / a) for i in range(n)]

    @staticmethod
    def soft(semi: int, seconds: float, tau: float, attack: float = 0.03) -> list:
        """A soft, round tone (a sine with two quiet partials)."""
        n = max(64, round(seconds * RATE))
        w = 2 * math.pi * 440.0 * 2 ** (semi / 12) / RATE
        a = max(1, round(attack * RATE))
        return [(math.sin(w * i) + 0.3 * math.sin(2 * w * i) + 0.1 * math.sin(3 * w * i))
                * math.exp(-i / (tau * RATE)) * min(1.0, i / a) for i in range(n)]

    @staticmethod
    def add(out: list, at_s: float, data: list, gain: float = 1.0):
        s = round(at_s * RATE)
        if len(out) < s + len(data):
            out.extend([0.0] * (s + len(data) - len(out)))
        for i, v in enumerate(data):
            out[s + i] += v * gain

    @staticmethod
    def finish(data: list, job: str, release: float = 0.004) -> list:
        """Low-passed, cut to the job's longest length, faded out, and set
        to the job's level."""
        n = min(len(data), round(MAX_S[job] * RATE))
        data = lowpass(lowpass(data[:n], LP_ALPHA), LP_ALPHA)
        r = max(1, min(n, round(release * RATE)))
        for i in range(r):
            data[n - 1 - i] *= i / r
        peak = max((abs(x) for x in data), default=0.0) or 1.0
        g = amp(min(LEVEL_DB[job], CEIL_DB)) / peak
        return [x * g for x in data]

    # --------------------------------------------------------------- jobs
    def _note(self, chord, v, r, cycle):
        ti, vi, fig = v
        wave_ = self.voices[vi % len(self.voices)]
        semi = fold(chord[ti % len(chord)])
        if cycle % 2 and semi + 12 <= TOP:
            semi += 12
        tau = 0.032 * (1 + 0.12 * ((cycle + 1) // 2))
        out: list = []
        if fig == "tap":
            self.add(out, 0, self.tone(wave_, semi, 0.13, tau))
        elif fig == "double":  # two taps, the second a chord tone up, softer
            up = fold(chord[(ti + 1) % len(chord)])
            if up <= semi:
                up += 12
            if up > TOP:
                up -= 12
            self.add(out, 0, self.tone(wave_, semi, 0.08, tau * 0.8))
            self.add(out, self.gap(), self.tone(wave_, up, 0.08, tau * 0.8), 0.6)
        else:  # "low": the bass voice, an octave under the others, rounder
            self.add(out, 0, self.tone(self.bass, fold(chord[ti % len(chord)]) - 12, 0.17, tau * 1.6))
        return out, 0.0

    def _count(self, chord, v, r, k):
        tones = sorted({fold(c) for c in chord[:3]})
        ladder = tones + [t + 12 for t in tones]
        if v == "up":
            semi = ladder[k % len(ladder)]
        elif v == "zigzag":
            semi = ladder[(0, 2, 1, 3, 2, 4, 3, 5)[k % 8] % len(ladder)]
        else:  # "pairs": each tone and its octave
            semi = tones[(k // 2) % len(tones)] + (12 if k % 2 else 0)
        while semi > TOP:
            semi -= 12
        return self.tone(self.voices[0], semi, 0.06, 0.016 + 0.0015 * (k // len(ladder))), 0.0

    def _chapter(self, chord, v, r, cycle):
        interval, vi, pickup = v
        wave_ = self.voices[vi % len(self.voices)]
        lo = fold(chord[0])
        hi = fold(chord[interval % len(chord)]) if interval else lo + 12
        if hi <= lo:
            hi += 12
        if hi > TOP:
            hi -= 12
        g = self.gap()
        tau = 0.07 * (1 + 0.1 * cycle)
        out: list = []
        if pickup:  # the upper note first, a step before the beat
            self.add(out, 0, self.tone(wave_, hi, 0.1, tau * 0.6), 0.6)
            self.add(out, g, self.tone(self.bass, lo - 12, 0.3, tau * 1.3), 0.9)
            self.add(out, g, self.tone(wave_, lo, 0.3, tau))
            return out, g
        self.add(out, 0, self.tone(self.bass, lo - 12, 0.3, tau * 1.3), 0.9)
        self.add(out, 0, self.tone(wave_, lo, 0.25, tau))
        self.add(out, g, self.tone(wave_, hi, 0.25, tau), 0.7)
        return out, 0.0

    def _open(self, chord, v, r, cycle):
        order, vi = v
        wave_ = self.voices[vi % len(self.voices)]
        g = self.gap() * 2
        tones = sorted(fold(c) for c in chord[:3])
        seq = [min(tones[o % 3] + (12 if o >= 3 else 0), TOP + 4) for o in order]
        out: list = []
        # A soft low thump under the first note: a sine falling into the root.
        root = 440.0 * 2 ** ((fold(chord[0]) - 24) / 12)
        ph, thump = 0.0, []
        for i in range(round(0.3 * RATE)):
            ph += 2 * math.pi * root * (1 + 0.8 * math.exp(-i / (0.02 * RATE))) / RATE
            thump.append(math.sin(ph) * math.exp(-i / (0.09 * RATE)) * min(1.0, i / 200))
        self.add(out, 0, thump, 0.5)
        tau = 0.11 * (1 + 0.1 * cycle)
        for i, s in enumerate(seq):
            self.add(out, i * g, self.tone(wave_, s, 0.4, tau), (1.0, 0.8, 0.9)[i % 3])
        return out, 0.0

    def _end(self, chord, v, r, cycle):
        voicing, strum = v
        tones = sorted(fold(c) for c in chord[:3])
        if voicing == 1:    # the lowest tone on top
            tones = [tones[1], tones[2], tones[0] + 12]
        elif voicing == 2:  # open: the middle tone on top
            tones = [tones[0], tones[2], tones[1] + 12]
        tones = sorted(t if t <= TOP + 4 else t - 12 for t in tones)
        if strum < 0:
            tones = tones[::-1]
        out: list = []
        tau = 0.26 * (1 + 0.08 * cycle)
        for i, s in enumerate(tones):
            at = i * abs(strum)
            self.add(out, at, self.soft(s, 0.95 - at, tau), 0.8)
            self.add(out, at, self.tone(self.voices[0], s, 0.5, 0.12, attack=0.02), 0.35)
        self.add(out, 0, self.soft(fold(chord[0]) - 12, 0.9, 0.2), 0.7)
        return out, 0.0

    def _move(self, chord, v, r, cycle):
        deg, noise, curve = v
        n = round(min(MAX_S["move"], max(0.3, 2 * self.grid.unit)) * RATE)
        rel = round(0.03 * RATE)
        semi = fold(chord[deg % len(chord)])
        w = 2 * math.pi * 440.0 * 2 ** (semi / 12) / RATE
        out, y = [], 0.0
        for i in range(n):
            p = i / n
            y += (0.01 + 0.12 * p * p) * (r.uniform(-1, 1) - y)
            e = p ** (curve + 0.15 * cycle) * (1.0 if i < n - rel else (n - i) / rel)
            out.append((noise * 3.0 * y + (1 - noise) * 0.5 * (math.sin(w * i) + 0.25 * math.sin(2 * w * i))) * e)
        return out, (n - rel) / RATE

    OPTIONS = {
        "note": list(itertools.product(range(3), range(2), ("tap", "double", "low"))),
        "count": ["up", "zigzag", "pairs"],
        "chapter": list(itertools.product((0, 1, 2), range(2), (False, True))),
        "open": list(itertools.product(((0, 1, 2), (0, 2, 4), (2, 1, 0), (0, 2, 3)), range(2))),
        "end": list(itertools.product((0, 1, 2), (0.022, -0.022, 0.04))),
        "move": list(itertools.product((0, 2), (0.45, 0.7), (1.6, 2.4))),
    }

    def make(self, job: str, t: float = 0.0, k: int | None = None) -> tuple[list, float]:
        """The job's next sound for time t of the video (seconds): (samples
        at RATE, lead-in seconds – the part that sounds before t). `k`: the
        number of this use (default: counted per job)."""
        job = ALIAS.get(job, job)
        if job not in JOBS:
            raise ValueError(f"unknown sound {job!r}; one of {', '.join(JOBS)} (or {', '.join(ALIAS)})")
        if k is None:
            k = self.counts[job]
        self.counts[job] = k + 1
        chord = self.chord_at(t)
        order = self.variants(job)
        r = random.Random(stable(self.seed, job, k))
        fn = getattr(self, "_" + job)
        if job == "count":  # one pattern per video, its steps in turn
            data, lead = fn(chord, order[0], r, k)
            return self.finish(data, job), lead
        cycle = k // len(order)
        while True:  # never the same form twice in a video
            data, lead = fn(chord, order[k % len(order)], r, cycle)
            data = self.finish(data, job, release=0.03 if job == "move" else 0.004)
            c = crc(data)
            if c not in self.made:
                self.made.add(c)
                return data, lead
            cycle += 1


# Where the music is quiet (the title's swell, the end card's thinning
# cadence, a chapter that ducks for game audio) an effect is turned down
# with it: its RMS stays at least UNDER_DB below the music's RMS over the
# bar that starts with it – by at most MAX_RIDE_DB, so it never vanishes.
UNDER_DB = 3.0
MAX_RIDE_DB = 10.0
# A day script's `sfx_under` (dB) lifts a sound that sits further under the
# music than that – by at most MAX_LIFT_DB, its peak at most LIFT_CEIL_DB.
MAX_LIFT_DB = 6.0
LIFT_CEIL_DB = -7.0


def _rms(xs) -> float:
    return math.sqrt(sum(x * x for x in xs) / max(1, len(xs)))


def _bar_rms(music, t: float, bar: float) -> float:
    a = max(0, round(t * RATE))
    return _rms(music[a:min(len(music), a + round(bar * RATE))])


def place(events: list, design: SoundDesign, seconds: float, music=None,
          under: float | None = None) -> tuple[array, list]:
    """The effects track of a video: `events` are (time, job[, gain]) –
    render.Ctx.sfx entries whose kind is a name. Each is moved to the
    nearest 16th of the beat grid, made for that time and mixed in (a gain
    above 1 is not applied: nothing goes above the level). With `music`
    (the track it goes under) each sound is turned down where the music is
    quiet (UNDER_DB, MAX_RIDE_DB), and with `under` turned up to that many
    dB below the music where it would be further down. Returns the track (floats at RATE) and
    [(time on the grid, job, samples, lead-in, gain)]."""
    n = round(seconds * RATE)
    track = array("f", bytes(4 * n))
    placed = []
    for ev in sorted((e for e in events if isinstance(e[1], str)), key=lambda e: e[0]):
        t = max(0.0, design.grid.snap(ev[0]))
        job = ALIAS.get(ev[1], ev[1])
        data, lead = design.make(job, t)
        gain = min(1.0, float(ev[2])) if len(ev) > 2 else 1.0
        if music is not None:
            m, f = _bar_rms(music, t, design.grid.bar), _rms(data) * gain
            if m > 0 and f > 0:
                gain *= amp(max(-MAX_RIDE_DB, min(0.0, db(m) - UNDER_DB - db(f))))
                if under is not None:
                    lift = db(m) - float(under) - db(_rms(data) * gain)
                    room = LIFT_CEIL_DB - db(max(abs(x) for x in data) * gain)
                    gain *= amp(max(0.0, min(lift, room, MAX_LIFT_DB)))
            else:
                gain *= amp(-MAX_RIDE_DB)
        s = round((t - lead) * RATE)
        for i, v in enumerate(data):
            if 0 <= s + i < n:
                track[s + i] += v * gain
        placed.append((t, job, len(data), lead, gain))
    return track, placed


def levels(music, track, placed, bar: float = 2.0) -> dict:
    """How the effects sit in the mix: for every placed sound its RMS and
    the music's RMS over the bar that starts with it; the report has the
    effects' peak, the music's overall RMS and peak, and how far the effects
    are below the music (dB; the median, the least, and the median per job)."""
    n = min(len(music), len(track))
    below, per_job = [], {}
    for t, job, ln, lead, _gain in placed:
        a = max(0, round((t - lead) * RATE))
        b = min(n, a + ln)
        if b - a < 32:
            continue
        m, f = _bar_rms(music, t, bar), _rms(track[a:b])
        if m > 1e-6 and f > 1e-9:
            d = db(m) - db(f)
            below.append(d)
            per_job.setdefault(job, []).append(d)
    below.sort()
    return {
        "effects": len(placed),
        "effects_peak_db": round(db(max((abs(x) for x in track), default=0.0)), 1),
        "music_rms_db": round(db(_rms(music[:n])), 1),
        "music_peak_db": round(db(max((abs(x) for x in music[:n]), default=0.0)), 1),
        "below_music_db_median": round(below[len(below) // 2], 1) if below else None,
        "below_music_db_least": round(below[0], 1) if below else None,
        "below_music_db_by_job": {j: round(sorted(v)[len(v) // 2], 1) for j, v in sorted(per_job.items())},
    }


def pitch_classes(samples, top: int = 3) -> list[int]:
    """The strongest pitch classes of a sound (0 = C … 11 = B), by the
    energy at every semitone from C2 to C6 (Goertzel)."""
    n = len(samples)
    energy = [0.0] * 12
    for semi in range(-33, 16):  # from A4: C2 … C6
        w = 2 * math.pi * 440.0 * 2 ** (semi / 12) / RATE
        c = 2 * math.cos(w)
        s1 = s2 = 0.0
        for x in samples:
            s1, s2 = x + c * s1 - s2, s1
        energy[(semi + 9) % 12] += (s1 * s1 + s2 * s2 - c * s1 * s2) / max(1, n) ** 2
    return sorted(range(12), key=lambda p: energy[p], reverse=True)[:top]


def high_share(samples, hz: float = 3000.0) -> float:
    """The share of a sound's energy above `hz` (a two-pole high-pass)."""
    a = math.exp(-2 * math.pi * hz / RATE)
    x1 = y1 = h1p = y2 = 0.0
    out = total = 0.0
    for x in samples:
        h1 = a * (y1 + x - x1)
        h2 = a * (y2 + h1 - h1p)
        x1, y1, h1p, y2 = x, h1, h1, h2
        out += h2 * h2
        total += x * x
    return out / total if total else 0.0


def write_wav(path: Path, data):
    peak = max(1e-9, max(abs(x) for x in data))
    g = min(1.0, 0.89 / peak)
    pcm = array("h", (int(max(-1, min(1, x * g)) * 32767) for x in data))
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(pcm.tobytes())
