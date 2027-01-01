"""The diary remains usable on render machines with only the standard library."""

import subprocess
import sys
import unittest
from pathlib import Path


class RenderDependenciesTest(unittest.TestCase):
    def test_new_days_fall_back_to_the_original_band_without_numpy(self):
        code = """
import sys
import warnings
from ocwart.music import Music

sys.modules["numpy"] = None
with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    band = Music(108, "A", seed=52, style="funk")
    track = band.render(0.4, [(0., "intro")])
assert not band.new_mix
assert len(track) == 17640 and any(track)
assert len(caught) == 1 and "NumPy" in str(caught[0].message)
"""
        subprocess.run([sys.executable, "-B", "-S", "-c", code],
                       cwd=Path(__file__).resolve().parents[1], check=True)
