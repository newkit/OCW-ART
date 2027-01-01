"""Performance of the existing diary score from day 51 onwards.

The film, score and effects still share the same beat grid. Bar and part
seeds let a repeated bar breathe without consuming any of the score's RNG.
Only the electric funk and lo-fi bands change instruments. The electronic
styles use their original oscillator and kit definitions.
"""

from __future__ import annotations

from array import array
import math
import random

import numpy as np

from . import instruments as synth
from .stereo import narrow
from .music import BASS, DRUMS, RATE, STABS, VEL, stable


VOICES = {
    "lofi": {"fm": "tine", "sine": "thumb", "tri": "nylon"},
    "funk": {"pluck": "clav", "pluckbass": "finger", "fm": "reed"},
}


def cue(m, wave, semi, n, vib):
    """The same instrument in the fixed-size envelope expected by sfx.py."""
    voice = VOICES[m.style_name][wave]
    x = synth.tone(voice, semi, n / RATE, 0.8, stable(m.seed, "cue", wave, semi), vib)
    return synth._tail(x[:n], 0.003).tolist() if n > 1 else [0.] * n


def _mix(out, start, x, gain=1.):
    if start < 0:
        x, start = x[-start:], 0
    n = min(len(x), len(out) - start)
    if n > 0:
        out[start:start + n] += x[:n] * gain


def _voicing(chord):
    # Keep whole voicings in the reach of one hand.
    root = -18 + (chord[0] + 18) % 12
    return tuple(root + p - chord[0] for p in chord)


# Positive positions lean left. Low strings and the kick stay in the middle.
PAN = {"pad": -0.17, "organ": -0.19, "tine": 0.195, "clav": 0.23,
       "nylon": -0.11, "reed": -0.13, "s": 0.044, "h": 0.28, "o": 0.28,
       "r": -0.24, "crash": -0.28, "t0": 0.25, "t1": 0.10, "t2": -0.11, "t3": -0.24}


class Bar:
    def __init__(self, m, number, stereo=False):
        self.m = m
        self.warm = m.style_name == "lofi"
        self.number = number
        self.seed = stable(m.seed, m.style_name, number)
        self.out = np.zeros(m.bar_n + m.TAIL)
        self.side = np.zeros_like(self.out) if stereo else None
        self.cut = 16

    def add(self, instrument, start, x, gain=1.):
        _mix(self.out, start, x, gain)
        if self.side is not None and instrument in PAN:
            _mix(self.side, start, x, gain * PAN[instrument])

    def rng(self, section):
        return random.Random(stable(self.seed, section))

    def note(self, voice, at, length, pitch, velocity, gain, ahead=0., vib=0.):
        if at >= self.cut:
            return
        start = max(0, self.m.t_step(at) + round(ahead * RATE))
        gate = max(0.018, length * self.m.step / RATE)
        x = synth.tone(voice, pitch, gate, velocity, stable(self.seed, voice, at, pitch), vib)
        self.add(voice, start, x, gain)

    def harmony(self, chord, pattern, pad_gain, gain, alpha):
        rng = self.rng("harmony")
        keys = _voicing(chord)
        for i, p in enumerate(keys):
            # Leave a little air around the bass line and spread the sustained bed.
            top = p + (12 if i == 2 else 0)
            self.note("pad" if self.warm else "organ", 0, 15.7, top,
                      rng.uniform(0.73, 0.91), (0.044 if self.warm else 0.039) * pad_gain *
                      (0.8 + 0.2 * alpha / self.m.st["pad"]["lp"]), rng.uniform(0., 0.015))
        if not gain:
            return
        line, duration = STABS[pattern]
        for s, mark in enumerate(line):
            if mark != "x" or s >= self.cut:
                continue
            # A quiet answer uses less hammer speed and more space before the next attack.
            velocity = (0.96 if not s % 4 else 0.75) * rng.uniform(0.85, 1.09)
            spread = rng.uniform(0.003, 0.009) if self.warm else rng.uniform(0.0015, 0.0045)
            if rng.random() < 0.31:
                keys = keys[::-1]
            for i, p in enumerate(keys):
                length = duration * (rng.uniform(0.73, 0.96) if self.warm else rng.uniform(0.57, 0.87))
                self.note("tine" if self.warm else "clav", s, length, p,
                          velocity * rng.uniform(0.82, 1.02), gain * (0.133 if self.warm else 0.182),
                          i * spread + rng.uniform(-0.002, 0.003))

    def bass(self, chord, pattern, gain):
        if not pattern:
            return
        rng = self.rng("bass")
        root = -40 + (chord[0] + 40) % 12
        for s, length, tone, octave in BASS[pattern]:
            p = root + chord[tone] - chord[0] + 12 * octave
            voice = "thumb" if self.warm else ("pop" if octave else "finger")
            velocity = (1.00 if not s % 4 else 0.81) * rng.uniform(0.86, 1.09)
            gate = length * (rng.uniform(0.77, 0.92) if self.warm else rng.uniform(0.62, 0.84))
            self.note(voice, s, gate, p, velocity, gain * (0.171 if self.warm else 0.232),
                      rng.uniform(-0.005, 0.007) if s else 0.)

    def melody(self, notes):
        if not notes:
            return
        rng = self.rng("melody")
        shift = 12 * max(1, math.ceil((max(p for _, _, p in notes) - 9) / 12))
        if self.warm:
            # Favour the middle strings but stay above the open low E.
            shift = min(shift + 12, 12 * ((min(p for _, _, p in notes) + 29) // 12))
        for i, (s, length, pitch) in enumerate(notes):
            # Let the second of consecutive sixteenths breathe.
            repeat = i and pitch == notes[i - 1][2] and s == notes[i - 1][0] + 1
            if repeat and s % 4 and rng.random() < 0.54:
                continue
            velocity = (0.69 if repeat else (0.94 if not s % 4 else 0.82)) * rng.uniform(0.9, 1.1)
            if self.warm:
                # A strong entry, quieter repeated notes and a fuller held answer.
                velocity *= 1.12 if s == 0 else (0.78 if repeat or length == 1 else 1.0)
            gate = length * rng.uniform(0.69, 0.97)
            self.note("nylon" if self.warm else "reed", s, gate, pitch - shift,
                      velocity, 0.245 if self.warm else 0.173,
                      rng.uniform(0.001, 0.015), self.m.st["lead"]["vibrato"])

    def hit(self, kind, step, vel, offset=0., choke=None):
        x = synth.drum(kind, self.m.kit, vel, stable(self.seed, kind, step, offset), self.warm)
        start = max(0, self.m.t_step(step) + round(offset * RATE))
        if choke is not None:
            n = self.m.t_step(choke) - start
            if 1 < n < len(x):
                x = synth._tail(x[:n], 0.013)
        self.add(kind, start, x)

    def play_kit(self, drums, fill, crash, riser):
        rng = self.rng("kit")
        if drums or fill:
            pattern = DRUMS[drums or "four"]
            limit = 8 if fill else 16
            opened = pattern.get("o", "." * 16)
            for voice, line in pattern.items():
                for step, mark in enumerate(line[:limit]):
                    if mark == "." or (voice == "h" and opened[step] != "."):
                        continue
                    v = VEL.get(mark, 1.) * rng.uniform(0.82, 1.055)
                    late = rng.uniform(-0.004, 0.005)
                    choke = None
                    if voice == "s":
                        late += 0.014 if self.warm else 0.006
                        if step in (8, 12) and mark != "g" and self.number % 3 == 2:
                            self.hit("s", step, v * 0.41, late - rng.uniform(0.021, 0.032))
                    elif voice == "k":
                        late = late * 0.47 if step else 0.
                        v *= 0.98 if not step % 4 else 0.85
                    elif voice == "o":
                        choke = next((s for s in range(step + 1, limit)
                                      if pattern.get("h", "." * 16)[s] != "."), 16)
                        v *= 0.84
                    elif voice in ("h", "r"):
                        if mark == "g" and rng.random() < 0.16:
                            continue
                        v *= 0.82 if not step % 4 else 0.61
                        late += 0.004 if self.warm else 0.
                    self.hit(voice, step, v, late, choke)
            if self.warm and drums == "boombap" and self.number % 2:
                self.hit("s", 3 if fill else 11, rng.uniform(0.26, 0.39), 0.008)
            if fill in ("fill", "build"):
                if fill == "fill":
                    for s, t in ((8, 0), (10, 0), (12, 1), (13, 2), (14, 3), (15, 3)):
                        self.hit(f"t{t}", s, rng.uniform(0.60, 0.93), rng.uniform(-0.004, 0.006))
                else:
                    for s in range(8, 16):
                        self.hit("s", s, (0.35 + (s - 8) * 0.09) * (1 if s % 2 else 0.90),
                                 rng.uniform(-0.005, 0.004))
                for s in (8, 12):
                    self.hit("k", s, 0.91)
            elif fill == "stop":
                self.hit("s", 15, 0.68)
        if crash:
            self.hit("crash", 0, 0.71 if self.warm else 0.86)
        if riser:
            t = np.arange(self.m.bar_n) / self.m.bar_n
            air = synth.noise(np.random.default_rng(stable(self.seed, "brush")), len(t), 980, 7100)
            _mix(self.out, 0, synth._tail(0.039 * t ** 3 * air, 0.016))
        if self.m.st.get("crackle"):
            record = np.random.default_rng(stable(self.seed, "grain"))
            surface = 0.00073 * synth.noise(record, self.m.bar_n, 150, 5500)
            for i in record.integers(16, len(surface) - 16, 8):
                surface[i:i + 5] += record.uniform(-0.018, 0.018) * np.array([0.3, 1, 0.5, -0.3, -0.1])
            _mix(self.out, 0, surface)

    def play(self, spec):
        (chord, drums, fill, crash, riser, self.cut, bass, bass_g, harm, harm_g, _, lead,
         pad_g, alpha, gain, _, _) = spec
        self.harmony(chord, harm, pad_g, harm_g, alpha)
        self.bass(chord, bass, bass_g)
        self.melody(lead)
        if self.cut < 16:
            stop = self.m.t_step(self.cut)
            for channel in (self.out, self.side):
                if channel is not None:
                    channel[stop:] = 0.
                    synth._tail(channel[:stop], 0.014)
        self.play_kit(drums, fill, crash, riser)
        if spec[-1] in ("drive", "groove"):
            gain *= (1.0, 0.86, 1.07, 0.97)[self.number % 4]
        if self.side is not None:
            self.side *= gain
        return self.out * gain


def _room(style, seed):
    """Synthesize early reflections and the shorter high-frequency decay.
    The room stays fixed within one film, even between different chapters.
    """
    rng = np.random.default_rng(stable("room", style, seed))
    rt = 0.68 if style == "lofi" else 0.46
    t = synth._time(rt)
    h = np.zeros_like(t)
    for distance, strength in ((2.5, 0.083), (3.4, -0.065), (5.9, 0.063), (8.3, 0.042),
                               (10.4, -0.04), (12.7, 0.033), (16.5, -0.031)):
        h[round(RATE * distance * rng.uniform(0.97, 1.03) / 343)] = strength
    for low, high, life in ((140, 1800, rt), (1500, 6100, rt * 0.56)):
        tail = synth.noise(rng, len(h), low, high)
        tail *= synth._attack(np.maximum(0, t - 0.021), 0.011) * np.exp(-6.91 * t / life)
        h += tail * (0.097 / np.linalg.norm(tail))
    return h * {"lofi": 0.76, "funk": 0.61}.get(style, 0.39)


def _ambience(out, response, destination=None):
    """Overlap-add, so neither the echoes nor the dry attack restart at a bar."""
    size = 1 << (3 * len(response)).bit_length()
    step = size - len(response) + 1
    kernel = np.fft.rfft(response, size)
    carry = np.zeros(len(response) - 1)
    for i in range(0, len(out), step):
        block = out[i:i + step]
        wet = np.fft.irfft(np.fft.rfft(block, size) * kernel, size)
        wet[:len(carry)] += carry
        carry[:] = wet[step:]
        target = block if destination is None else destination[i:i + len(block)]
        target += wet[:len(block)]


def _between_samples(out):
    """Estimate intersample peaks on sharp electronic waveforms. The three
    fractional phases of a windowed sinc need only a short overlap per block.
    The two ends are inside the film fade.
    """
    radius = 24
    k = np.arange(-radius, radius + 1)
    peak = 0.
    for offset in (0.25, 0.5, 0.75):
        h = np.sinc(k - offset) * np.hanning(len(k))
        h /= h.sum()
        for start in range(0, len(out), RATE):
            block = out[max(0, start - radius):start + RATE + radius]
            if len(block) >= len(h):
                peak = max(peak, float(np.max(np.abs(np.convolve(block, h, "valid")))))
    return peak


def _master(out, duck, side=None, *, electronic=False):
    """Round only the loudest transients. Leave the ghost notes untouched."""
    if not len(out):
        return
    chunks = [out[i:i + RATE] for i in range(0, len(out), RATE)]

    def level():
        return math.sqrt(sum(float(np.sum(x * x, dtype=np.float64)) for x in chunks) / len(out))

    rms = max(1e-10, level())
    knee, head = 3.25 * rms, 2.85 * rms
    for x in chunks:
        mask = np.abs(x) > knee
        v = x[mask]
        x[mask] = np.sign(v) * (knee + head * np.tanh((np.abs(v) - knee) / head))
    peak = max(float(np.max(np.abs(x))) for x in chunks)
    scale = min(0.112 / max(level(), 1e-10), 0.70 / max(peak, 1e-10))
    if electronic:
        scale = min(scale, 0.67 / max(_between_samples(out), 1e-10))
    envelope = tuple(duck)
    for channel in (out, side):
        if channel is not None:
            channel *= scale
            _automate(channel, envelope)
    if side is not None:
        # Keep the music headroom on both channels before effects.
        for start in range(0, len(out), RATE):
            end = start + RATE
            narrow(out[start:end], side[start:end], 0.70)


def _automate(out, duck):
    for a, b, gain in duck:
        first, last = max(0, round(a * RATE)), min(len(out), round(b * RATE))
        if last <= first:
            continue
        gain = min(1., max(0., gain))
        out[first:last] *= gain
        for segment in (out[max(0, first - 441):first], out[last:last + 441][::-1]):
            segment *= np.linspace(1., gain, len(segment))
    n = min(len(out) // 2, RATE)
    if n:
        fade = np.arange(n) / RATE
        out[:n] *= fade
        out[-n:] *= fade[::-1]


def render(m, seconds, segments, duck=()):
    return mix(m, seconds, segments, duck)[0]


def mix(m, seconds, segments, duck=(), *, stereo=False):
    """Return the mono soundtrack and, optionally, a quiet side channel."""
    if not m.new_mix:
        return m.render(seconds, segments, duck), None
    n = round(seconds * RATE)
    samples = array("f", [0.]) * n
    out = np.frombuffer(samples, dtype=np.float32)
    side = np.zeros_like(out) if stereo else None
    for i, spec in enumerate(m.plan(seconds, segments)):
        start = i * m.bar_n
        if start >= n:
            break
        if m.style_name in VOICES:
            bar = Bar(m, i, stereo)
            phrase = bar.play(spec)
            if side is not None:
                _mix(side, start, bar.side)
        else:
            phrase = np.asarray(m.bar(spec))
        _mix(out, start, phrase)
    room = _room(m.style_name, m.seed)
    if side is not None:
        # Distinct wall reflections above the bass range, with a much
        # lower level than the direct sound. No delay on a dry channel.
        other = _room(m.style_name, stable(m.seed, "side"))
        f = np.fft.rfftfreq(len(room), 1 / RATE)
        width = 0.6 * f ** 2 / (f ** 2 + 180 ** 2)
        response = np.fft.irfft(np.fft.rfft(other - room) * width, len(room))
        _ambience(out, response, destination=side)
    _ambience(out, room)
    _master(out, duck, side, electronic=m.style_name not in VOICES)
    return samples, side
