"""Small electric band for the diary. All oscillators, envelopes and noise are
generated here at the film's sample rate. A strike has its own local seed.
No samples, impulse-response files or global random state are involved.
"""

from __future__ import annotations

import math

import numpy as np

from .music import RATE, hz

TAU = math.tau


def _time(seconds):
    return np.arange(max(2, round(seconds * RATE)), dtype=float) / RATE


def _attack(t, seconds):
    return -np.expm1(-t / seconds)


def _tail(x, seconds=0.005):
    """Stop finite buffers at zero even when one note damps the next."""
    n = min(len(x), max(2, round(RATE * seconds)))
    x[-n:] *= np.linspace(1., 0., n)
    return x


def noise(rng, n, low, high):
    """Unit RMS excitation, with smooth high- and low-frequency roll-offs."""
    size = 1 << (max(n, 32) - 1).bit_length()
    f = np.fft.rfftfreq(size, 1 / RATE)
    band = (f * f / (low * low + f * f)) / (1 + (f / high) ** 4)
    phases = rng.standard_normal(len(f)) + 1j * rng.standard_normal(len(f))
    x = np.fft.irfft(phases * band, n=size)[:n]
    return x / max(1e-12, np.sqrt(np.mean(x * x)))


def _impact(x, when, rng, level, high, decay=0.004):
    """A finger or a felt stop touching the string after the attack."""
    start = round(when * RATE)
    n = min(len(x) - start, round(6 * decay * RATE))
    if n > 1:
        t = np.arange(n) / RATE
        x[start:start + n] += (level * noise(rng, n, 900, high) *
                               _attack(t, 0.00034) * np.exp(-t / decay))


# Pluck point, pickup point, stiffness, fundamental decay, treble damping,
# attack, fretting transient. The two pickups hear different standing waves.
STRINGS = {
    "thumb": (0.25, 0.21, 0.00004, 1.24, 0.25, 0.0043, 0.024),
    "finger": (0.16, 0.15, 0.00007, 0.94, 0.18, 0.0025, 0.052),
    "pop": (0.095, 0.18, 0.00009, 0.68, 0.16, 0.0014, 0.135),
    "clav": (0.105, 0.135, 0.00008, 0.23, 0.12, 0.0016, 0.064),
}


def _string(voice, t, f, velocity, rng, vib):
    """Damped, slightly stiff string. A strong stroke bends sharp, settles
    in the first few cycles and excites more upper modes than a soft one.
    """
    pick, pickup, stiff, decay, damping, attack, touch = STRINGS[voice]
    pick *= rng.uniform(0.90, 1.10)
    decay *= rng.uniform(0.93, 1.07)
    step = (0.025 if voice == "pop" else 0.009) * velocity ** 2
    phase = t + step * 0.024 * _attack(t, 0.024)
    if vib:
        phase += vib * _attack(t, 0.14) * np.sin(TAU * 5.2 * t) / (TAU * 5.2)
    x = np.zeros_like(t)
    for k in range(1, 21):
        # Stiffness stretches the upper modes. Keep the fundamental in tune.
        freq = f * k * math.sqrt((1 + stiff * k * k) / (1 + stiff))
        if freq >= 0.45 * RATE:
            break
        position = math.sin(math.pi * pick * k) / math.sin(math.pi * pick)
        sensor = math.sin(math.pi * pickup * k) / math.sin(math.pi * pickup)
        amplitude = position * sensor / k ** (2.12 - 0.42 * min(1.2, velocity))
        # Two broad cabinet resonances, below the finger noise.
        body = 1 + 0.35 / (1 + ((freq - 110) / 42) ** 2) + 0.22 / (1 + ((freq - 340) / 100) ** 2)
        loss = (1 + damping * (k - 1) ** 1.65) / decay
        x += amplitude * body * np.sin(TAU * freq * phase) * np.exp(-loss * t)
    x *= _attack(t, attack / (0.55 + 0.5 * velocity))
    _impact(x, 0, rng, touch * velocity, 2700 + 3300 * velocity)
    if voice in ("finger", "pop", "clav"):
        # A brief fret/body response, off the harmonic series of the note.
        x += touch * velocity * np.sin(TAU * 740 * t) * np.exp(-t / 0.014)
        x = 1.13 * np.tanh(0.95 * x)
    return 0.84 * x


def _nylon(t, f, velocity, rng, vib):
    """Free stroke on a nylon string. Plucking point and nail angle choose
    the harmonics. Bridge force drives the two polarisations and soundboard.
    """
    position, nail, sustain = (
        (0.224, 0.41, 0.51), (0.176, 0.78, 0.64),
        (0.145, 0.93, 0.48), (0.213, 0.58, 0.72),
    )[int(rng.integers(4))]
    position += rng.uniform(-0.013, 0.013)
    nail *= min(1.16, velocity)
    stiffness = rng.uniform(0.000018, 0.000037)
    # A short pull sharp before the string relaxes. On a held note the
    # finger adds a much smaller movement once the attack has settled.
    phase = t + (0.006 + 0.014 * nail) * 0.025 * _attack(t, 0.025)
    phase += vib * _attack(t, 0.16) * np.sin(TAU * 4.7 * t) / (TAU * 4.7)
    x = np.zeros_like(t)
    bias = rng.uniform(0.9981, 0.9994)
    for k in range(1, 24):
        freq = f * k * math.sqrt((1 + stiffness * k * k) / (1 + stiffness))
        if freq > 0.43 * RATE:
            break
        # The slope of a triangular pluck at the bridge has a 1/k spectrum.
        slope = math.sin(math.pi * k * position) / (k * math.sin(math.pi * position))
        colour = 0.53 + 0.54 / (1 + ((freq - 470) / 116) ** 2)
        colour += 0.29 / (1 + ((freq - 875) / 163) ** 2)
        colour += 0.16 / (1 + ((freq - 1650) / 310) ** 2)
        contact = math.exp(-k * (0.16 - 0.102 * nail))
        loss = (1 + 0.15 * (k - 1) ** 1.53) / sustain
        w = TAU * freq * phase
        mode = np.sin(w) * np.exp(-loss * t)
        if k <= 6:
            mode += 0.30 * np.sin(w * bias + 0.22) * np.exp(-0.66 * loss * t)
        x += slope * colour * contact * mode
    x *= _attack(t, 0.0014)
    # Transient sound hole, top and bridge modes. Their pitch stays
    # with the guitar rather than following the finger up the fretboard.
    for frequency, decay, gain in ((107, 0.062, 0.082), (196, 0.046, 0.125),
                                    (376, 0.032, 0.082), (676, 0.019, 0.056)):
        x += gain * np.sin(TAU * frequency * t) * np.exp(-t / decay) * _attack(t, 0.0009)
    _impact(x, 0., rng, 0.087 * nail, 3900, 0.0058)
    _impact(x, rng.uniform(0.001, 0.0038), rng, 0.049, 1900, 0.013)
    return 0.98 * x


def _keys(voice, t, f, velocity, rng):
    """A struck tine and a pickup. The hammer supplies the high, quickly
    damped modes. The slower fundamental outlives the audible key attack.
    """
    reed = voice == "reed"
    w = TAU * f * t
    index = (0.85 if reed else 0.51) * velocity ** 2
    drive = index * np.exp(-t / (0.11 if reed else 0.16))
    fundamental = np.sin(w + drive * np.sin(2.005 * w))
    pair = np.sin(w * rng.uniform(0.9988, 0.9996) + 0.16)
    decay = (0.76 if reed else 1.75) * (330 / f) ** 0.28
    x = (0.79 * fundamental + 0.21 * pair) * np.exp(-t / decay)
    x += 0.23 * velocity * np.sin(2.012 * w) * np.exp(-t / 0.37)
    x += 0.126 * velocity * np.sin(3.008 * w) * np.exp(-t / 0.66)
    x += 0.063 * velocity ** 2 * np.sin(4.043 * w) * np.exp(-t / 0.12)
    if f * 6.27 < 0.44 * RATE:
        x += 0.11 * velocity ** 2 * np.sin(6.27 * w) * np.exp(-t / 0.057)
    x *= _attack(t, 0.0048 / (0.4 + velocity))
    _impact(x, 0, rng, 0.031 * velocity, 2600, 0.006)
    return x


def _sustain(voice, t, f, rng):
    """Quiet drawbars and the changing path length of a turning speaker."""
    rotor = TAU * 0.82 * t + rng.uniform(0, TAU)
    w = TAU * f * (t + 0.00019 * np.sin(rotor))
    if voice == "organ":
        x = np.sin(w) + 0.33 * np.sin(2 * w) + 0.20 * np.sin(3 * w)
        x += 0.12 * np.sin(4 * w) + 0.08 * np.sin(6 * w)
        return x * (0.84 + 0.11 * np.sin(rotor)) * _attack(t, 0.035)
    x = 0.60 * np.sin(w) + 0.40 * np.sin(w * 1.003)
    x += 0.15 * np.sin(2 * w) + 0.06 * np.sin(3 * w)
    return x * _attack(t, 0.098)


def tone(voice, semi, gate, velocity, seed, vib=0.):
    """Play one note. Gate is time to key-up in seconds, before the release."""
    rng = np.random.default_rng(seed)
    release = {"clav": 0.009, "thumb": 0.026, "finger": 0.019, "pop": 0.016,
               "nylon": 0.047, "tine": 0.067, "reed": 0.031, "organ": 0.034, "pad": 0.096}[voice]
    t = _time(gate + 5.2 * release)
    f = hz(semi + rng.uniform(-0.018, 0.018))
    if voice in STRINGS:
        x = _string(voice, t, f, velocity, rng, vib)
    elif voice == "nylon":
        x = _nylon(t, f, velocity, rng, vib)
        _impact(x, gate, rng, 0.017 * velocity, 1850, 0.019)
    elif voice in ("tine", "reed"):
        x = _keys(voice, t, f, velocity, rng)
    else:
        x = _sustain(voice, t, f, rng)
    if voice in STRINGS or voice == "tine":
        _impact(x, gate, rng, 0.009, 1600, 0.009)
    x *= velocity ** 1.2 * np.exp(-np.maximum(t - gate, 0) / release)
    return _tail(x)


def _head(t, frequency, start, bend):
    # Integrate the pitch envelope. Multiplying a changing frequency
    # directly by time would swing the head flat after the transient.
    return TAU * (frequency * t + (start - frequency) * bend * _attack(t, bend))


def _crash(velocity, rng, warm):
    """Thin suspended cymbal. The edge dies first and the bowed plate
    follows a slower, broad swell with a small, irregular wobble.
    """
    t = _time(1.58)
    body = 0.75 * noise(rng, len(t), 690, 2950 if warm else 4100)
    for partial in (761, 896, 1153, 1374, 1632, 1853, 2167, 2350, 2692, 2917, 3485, 3946, 4977):
        f = partial * rng.uniform(0.99, 1.01)
        w = _head(t, f, f * 1.007, 0.048)
        body += 0.13 * np.sin(w + rng.uniform(0, TAU)) * np.exp(-t * f / 1900)
    motion = 1 + 0.084 * np.sin(TAU * 5.3 * t) + 0.06 * np.sin(TAU * 8.7 * t)
    x = motion * body * np.exp(-t / 0.39) * _attack(t, 0.039)
    edge = noise(rng, len(t), 3900, 7300 if warm else 9500)
    x += 0.39 * velocity * edge * np.exp(-t / 0.14) * _attack(t, 0.012)
    return _tail((0.073 if warm else 0.092) * velocity * x, 0.12)


def _plate(kind, velocity, rng, warm):
    """Different decay times for the lower plate and the thin, bright edge."""
    length, body, edge, level = {
        "h": (0.18, 0.027, 0.015, 0.104),
        "o": (0.78, 0.145, 0.084, 0.093),
        "r": (0.18, 0.033, 0.018, 0.094),
    }[kind]
    t = _time(length)
    dark = 0.76 if warm else 1.0
    metal = noise(rng, len(t), 2800, 6500 * dark)
    # Modes of a flexing plate do not sit on a harmonic ladder.
    for mode in (1043, 1671, 2398, 3049, 3523, 4182, 4791, 5749, 6571, 8051):
        f = mode * 1.22 * rng.uniform(0.993, 1.007)
        metal += 0.115 * np.sin(TAU * f * t + rng.uniform(0, TAU)) * np.exp(-t * f / 1900)
    sheen = noise(rng, len(t), 6200, min(16400, 12700 * dark * (0.8 + velocity * 0.2)))
    x = metal * np.exp(-t / body) * _attack(t, 0.0018)
    x += 0.85 * velocity * sheen * np.exp(-t / edge) * _attack(t, 0.00055)
    return _tail(x * level * velocity, min(0.07, body))


def _snare(t, kit, velocity, rng, warm):
    """Two stretched heads coupled through the shell, with a loose snare
    bed. The wires make discrete contacts as the lower head rebounds.
    """
    _, nominal, _ = kit["snare"]
    f = (nominal or 193) * (0.945 if warm else 0.958) * rng.uniform(0.976, 1.024)
    w = _head(t, f, f * (1.056 + 0.125 * velocity), 0.012)
    strike = rng.uniform(0.16, 0.36)
    x = np.zeros_like(t)
    for k, (ratio, gain, life) in enumerate((
        (1., 0.256, 0.068), (1.56, 0.126, 0.052), (2.12, 0.082, 0.036),
        (2.33, 0.056, 0.041), (2.75, 0.072, 0.028), (3.45, 0.052, 0.022),
        (4.11, 0.040, 0.016), (5.26, 0.048, 0.012),
    )):
        position = math.cos(k * math.pi * strike)
        phase = ratio * rng.uniform(0.988, 1.012) * w
        x += gain * position * np.sin(phase) * np.exp(-t / life)
        x += gain * 0.46 * np.sin(phase * 1.074 + 0.34) * np.exp(-t / (life * 0.77))
    for frequency, gain, life in ((137, 0.061, 0.058), (348, 0.071, 0.035), (861, 0.044, 0.012)):
        x += gain * np.sin(TAU * frequency * t) * np.exp(-t / life)
    x *= _attack(t, 0.0014)
    _impact(x, 0, rng, 0.047 * velocity, 2900, 0.0032)
    # A soft brush hardly engages the wires. Fleeting, separated grains
    # avoid the steady hiss of a noise generator with one long envelope.
    bed = np.zeros_like(t)
    for i in range(round(12 + 19 * velocity)):
        start = round((0.002 + 0.00067 * i + 0.000078 * i * i + rng.uniform(-0.0009, 0.0009)) * RATE)
        n = round(rng.uniform(0.0018, 0.0052) * RATE)
        if start + n <= len(t):
            bed[start:start+n] += rng.uniform(0.4, 1.0) * np.hanning(n)
    buzz = noise(rng, len(t), 860, 3750 if warm else 4800)
    return x + 0.064 * velocity * np.minimum(bed, 1.3) * buzz * np.exp(-t / 0.060)


def drum(kind, kit, velocity, seed, warm=False):
    """A fresh hit for each event, including the alternating hands of a roll."""
    rng = np.random.default_rng(seed)
    v = velocity
    if kind == "crash":
        return _crash(v, rng, warm)
    if kind in ("h", "o", "r"):
        return _plate(kind, v, rng, warm)
    if kind == "k":
        high, low, decay = kit["kick"]
        t = _time(min(0.93, decay * 5))
        w = _head(t, low * rng.uniform(0.996, 1.004), high * (0.77 + 0.38 * v), 0.021)
        x = (0.53 if warm else 0.45) * np.sin(w) * np.exp(-t / (decay * 0.60))
        x += 0.145 * np.sin(1.95 * w) * np.exp(-t / 0.048)
        x += 0.10 * np.sin(TAU * 122 * t) * np.exp(-t / 0.052)
        x *= _attack(t, 0.002)
        _impact(x, 0, rng, 0.115 * v, 2300 if warm else 3600, 0.0035)
    elif kind == "s":
        t = _time(0.39)
        x = _snare(t, kit, v, rng, warm)
    elif kind == "m":
        t = _time(0.1)
        x = (0.32 * np.sin(TAU * 685 * t) + 0.18 * np.sin(TAU * 1285 * t)) * np.exp(-t / 0.011)
        _impact(x, 0, rng, 0.18, 4200)
    elif kind in ("t0", "t1", "t2", "t3"):
        t = _time(0.56)
        f = (186, 152, 124, 92)[int(kind[1])] * rng.uniform(0.99, 1.01)
        w = _head(t, f, f * (1.2 + 0.36 * v), 0.022)
        x = (0.49 * np.sin(w) + 0.19 * np.sin(1.52 * w)) * np.exp(-t / 0.119) * _attack(t, 0.001)
        _impact(x, 0, rng, 0.087, 3100)
    else:
        raise ValueError(kind)
    return _tail(x * v ** 1.13)
