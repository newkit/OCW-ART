"""Optional stereo encoding for the new diary soundtracks.

The music and effects share an unchanged mono centre. Add equal and opposite
differences only when writing the finished PCM. This keeps mono playback
exact down to the last integer in the ordinary sfx.write_wav file.
"""

from __future__ import annotations

import wave

import numpy as np

from .music import RATE


def narrow(mid, side, ceiling):
    """Apply a soft knee to the difference only. Keep the centre unchanged."""
    space = np.maximum(0, ceiling - np.abs(mid))
    loud = np.abs(side) > 0.75 * space
    span = space[loud] * 0.25
    delta = np.abs(side[loud]) - 3 * span
    side[loud] = np.sign(side[loud]) * span * (3 + np.tanh(delta / np.maximum(1e-12, span)))


def write_wav(path, centre, side):
    if len(centre) != len(side):
        raise ValueError("the side channel must have exactly the length of the soundtrack")
    # Match the existing mono writer's global gain, including the effects.
    peak = max((abs(x) for x in centre), default=0.)
    gain = min(1., 0.89 / max(1e-9, peak))
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(RATE)
        for start in range(0, len(centre), RATE):
            end = start + RATE
            mid = (np.asarray(centre[start:end], dtype=float) * gain * 32767).astype(np.int32)
            diff = np.asarray(side[start:end], dtype=float) * gain * 32767
            # Reserve the centre first. Gently narrow the image on an
            # unusually loud game effect, leaving all other hits intact.
            narrow(mid, diff, int(0.89 * 32767))
            delta = diff.astype(np.int32)
            pcm = np.column_stack((mid + delta, mid - delta)).astype("<i2")
            w.writeframesraw(pcm.tobytes())
