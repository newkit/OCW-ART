"""Sound and compatibility checks for the diary's day 51 mix."""

from __future__ import annotations

import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import wave

try:
    import numpy as np
except ModuleNotFoundError as e:
    if e.name != "numpy":
        raise
    raise unittest.SkipTest("The ensemble tests require NumPy") from e

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from ocwart import ensemble, instruments, music, sfx, stereo  # noqa: E402

RATE = music.RATE


def rms(x):
    return float(np.mean(x ** 2) ** 0.5)


def read_pcm(path):
    with wave.open(str(path), "rb") as f:
        assert (f.getframerate(), f.getsampwidth()) == (RATE, 2)
        return np.frombuffer(f.readframes(f.getnframes()), "<i2").reshape(-1, f.getnchannels()).astype(np.int32)


class PlayingTest(unittest.TestCase):
    def test_stronger_strikes_change_the_colour(self):
        for voice in ("nylon", "tine", "finger", "clav"):
            a, b = [instruments.tone(voice, -12, 0.52, strength, 87) for strength in (0.44, 1.0)]
            with self.subTest(voice=voice):
                self.assertGreater(rms(b), 1.6 * rms(a))
                self.assertGreater(rms(np.diff(b)) / rms(b), rms(np.diff(a)) / rms(a))
                self.assertEqual((a[0], b[-1]), (0., 0.))

    def test_a_string_changes_with_the_finger_and_rings_after_release(self):
        def note(seed):
            return instruments.tone("nylon", -12, 0.64, 0.96, seed)

        a = note(7)
        self.assertTrue(np.array_equal(a, note(7)))
        self.assertGreater(rms(a - note(8)), 0.05)
        end = round(RATE * 0.64)
        self.assertGreater(rms(a[end:end + 1300]), rms(a[-1300:]) * 8)
        f = np.fft.rfftfreq(len(a), 1 / RATE)
        power = abs(np.fft.rfft(a * np.hanning(len(a)))) ** 2
        # The second harmonic can be strong, especially on the middle strings.
        self.assertGreater(power[(f > 214) & (f < 226)].sum(), 0.10 * power.sum())
        self.assertGreater(power[f > 380].sum(), 0.13 * power.sum())

    def test_snare_ghost_is_more_than_a_gain_change(self):
        def hit(v):
            return instruments.drum("s", music.KITS["funk"], v, 14)
        soft, hard = hit(0.35), hit(1.0)
        self.assertLess(rms(soft), 0.44 * rms(hard))
        self.assertLess(rms(np.diff(soft)) / rms(soft), rms(np.diff(hard)) / rms(hard))
        self.assertLess(rms(hard[RATE // 5:]), 0.1 * rms(hard[:RATE // 12]))

    def test_hat_damping_and_warm_crash(self):
        def hit(voice):
            return instruments.drum(voice, music.KITS["lofi"], 0.78, 123, True)
        shut, opened, crash = [hit(voice) for voice in ("h", "o", "crash")]
        self.assertLess(len(shut), len(opened))
        self.assertLess(len(opened), len(crash))
        self.assertGreater(rms(opened[5100:6700]), 8 * rms(shut[5100:6700]))
        self.assertLess(rms(crash[-RATE // 4:]), 0.1 * rms(crash[:RATE // 4]))
        power = abs(np.fft.rfft(crash)) ** 2
        f = np.fft.rfftfreq(len(crash), 1 / RATE)
        self.assertLess(power[f >= 4000].sum(), 0.13 * power.sum())

    def test_repeatable_flam_and_ghost_with_first_kick_on_grid(self):
        class Hands(ensemble.Bar):
            def hit(self, voice, step, velocity, offset=0., choke=None):
                hits.append((voice, step, velocity, offset))
        hits = []
        bar = Hands(music.Music(108, "A", 52, "funk"), 2)
        bar.play_kit("funk", None, False, False)
        self.assertTrue(any(v == "k" and s == 0 and dt == 0 for v, s, _, dt in hits))
        self.assertTrue(any(v == "s" and vel < 0.4 for v, _, vel, _ in hits))
        grace, accent = [(vel, dt) for v, s, vel, dt in hits if v == "s" and s == 12]
        self.assertLess(grace[0], 0.5 * accent[0])
        self.assertTrue(0.020 < accent[1] - grace[1] < 0.034)

    def test_repeated_score_is_played_differently_but_keeps_its_length(self):
        m = music.Music(92, "F", 51, "lofi")
        spec = m.plan(8, [(0., "groove")])[0]
        a = ensemble.Bar(m, 0).play(spec)
        b = ensemble.Bar(m, 1).play(spec)
        self.assertEqual(len(a), m.bar_n + m.TAIL)
        self.assertEqual(len(a), len(b))
        self.assertGreater(rms(a - b), 0.01)
        self.assertTrue(np.array_equal(m.bar(spec), a))

    def test_sfx_get_the_exact_requested_number_of_samples(self):
        for day, style in ((51, "lofi"), (52, "funk")):
            m = music.Music(seed=day, style=style)
            for section in ("bass", "harm", "lead"):
                x = m.tone(m.st[section]["wave"], -9, 2700)
                self.assertEqual(len(x), 2700)
                self.assertEqual(x[-1], 0.)
                self.assertGreater(max(map(abs, x)), 0.01)


class ProductionTest(unittest.TestCase):
    def test_original_engine_needs_no_numpy_on_day_fifty(self):
        code = ("from ocwart.music import Music; import sys; "
                "x=Music(seed=50,style='lofi').render(.4,[(0.,'intro')]); "
                "assert len(x)==17640 and 'numpy' not in sys.modules")
        subprocess.run([sys.executable, "-B", "-S", "-c", code], cwd=ROOT, check=True)

    def test_repeatable_across_processes(self):
        code = ("from ocwart.music import Music; import hashlib; "
                "x=Music(108,'A',52,'funk').render(2.6,[(0.,'groove')]); "
                "print(hashlib.sha256(x).hexdigest())")
        got = subprocess.check_output([sys.executable, "-B", "-c", code], cwd=ROOT,
                                      env={**os.environ, "PYTHONHASHSEED": "107"}, text=True)
        a = music.Music(108, "A", 52, "funk").render(2.6, [(0., "groove")])
        self.assertEqual(got.strip(), hashlib.sha256(a).hexdigest())

    def test_ducking_and_two_channel_headroom(self):
        for day, tempo, key, style in ((51, 92, "F", "lofi"), (52, 108, "A", "funk")):
            m = music.Music(tempo, key, day, style)
            starts = [(0., "groove"), (4.8, "outro")]
            original = np.asarray(m.render(7, starts))
            centre, side = ensemble.mix(m, 7, starts, [(2., 3., 0.25)], stereo=True)
            mid = np.asarray(centre)
            self.assertEqual(centre.typecode, "f")
            self.assertEqual(len(centre), 7 * RATE)
            self.assertTrue(np.array_equal(mid[:RATE], original[:RATE]))
            self.assertTrue(np.array_equal(mid[2*RATE:3*RATE], original[2*RATE:3*RATE] * 0.25))
            self.assertLessEqual(np.max(abs(mid) + abs(side)), 0.701)
            self.assertTrue(0.035 < rms(side) / rms(mid) < 0.35)
            self.assertTrue(-23.5 < 20 * np.log10(rms(original)) < -17.5)
            self.assertEqual((original[0], original[-1]), (0., 0.))

    def test_fractional_peak_on_a_quarter_rate_signal(self):
        phase = np.arange(RATE + 193) * (np.pi / 2) + (np.pi / 4)
        signal = np.sin(phase)
        self.assertLess(float(np.max(abs(signal))), 0.71)
        self.assertAlmostEqual(ensemble._between_samples(signal), 1.0, delta=0.005)

    def test_room_continues_across_an_fft_block(self):
        h = ensemble._room("lofi", 51)
        step = (1 << (3 * len(h)).bit_length()) - len(h) + 1
        x = np.zeros(2 * step)
        x[step - 5] = 1.
        ensemble._ambience(x, h)
        self.assertAlmostEqual(x[step - 5], 1.)
        np.testing.assert_allclose(x[step:step + len(h) - 5], h[5:], atol=1e-10)

    def test_integer_mono_fold_under_hot_effects(self):
        rng = np.random.default_rng(42)
        mid = rng.uniform(-1.3, 1.3, RATE + 517).tolist()
        side = rng.uniform(-0.43, 0.43, len(mid))
        with tempfile.TemporaryDirectory() as d:
            a, b = Path(d) / "mono.wav", Path(d) / "stereo.wav"
            sfx.write_wav(a, mid)
            stereo.write_wav(b, mid, side)
            stereo_pcm = read_pcm(b)
            self.assertEqual(stereo_pcm.shape, (len(mid), 2))
            self.assertLessEqual(np.max(abs(stereo_pcm)), 0.89 * 32767)
            np.testing.assert_array_equal(stereo_pcm.sum(axis=1), 2 * read_pcm(a)[:, 0])
            with self.assertRaises(ValueError):
                stereo.write_wav(b, mid, side[1:])
