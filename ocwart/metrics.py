"""How wide a text is in a style of the look (ART-PROJECT 3.1): the panels
are only as wide as their text, so the layout has to know the width before
libass draws it.

The widths come from the font files themselves (the `cmap` and `hmtx`
tables, read with `struct`; no kerning) – the open fonts of assets/fonts/,
the brand font where this machine has it, and the system's Lato through
`fc-match`. Where a font file is not found the width is an estimate from
average letter widths, a little on the wide side, so a panel is never too
narrow for its text.
"""

from __future__ import annotations

import functools
import struct
import subprocess
from pathlib import Path

from . import core as C
from . import fonts as FN

# An estimate without the font file: the average advance of a letter in em.
ESTIMATE = {"mono": 0.60, "head": 0.34, "sans": 0.56}
SAFETY = 1.03  # no kerning, rounding: a little wider than measured


def _tables(data: bytes) -> dict:
    n = struct.unpack(">H", data[4:6])[0]
    out = {}
    for i in range(n):
        tag, _, off, length = struct.unpack(">4sIII", data[12 + 16 * i: 28 + 16 * i])
        out[tag.decode("latin1")] = (off, length)
    return out


def _cmap(data: bytes, off: int) -> dict:
    """Character → glyph of the font's Unicode cmap (formats 4 and 12)."""
    n = struct.unpack(">H", data[off + 2: off + 4])[0]
    subs = []
    for i in range(n):
        pid, eid, so = struct.unpack(">HHI", data[off + 4 + 8 * i: off + 12 + 8 * i])
        fmt = struct.unpack(">H", data[off + so: off + so + 2])[0]
        if (pid, eid) in ((3, 10), (0, 4), (0, 6), (3, 1), (0, 3), (0, 1), (0, 0)) and fmt in (4, 12):
            subs.append((0 if fmt == 12 else 1, off + so, fmt))
    out: dict = {}
    for _, o, fmt in sorted(subs, reverse=True):  # format 12 last: it wins
        if fmt == 12:
            groups = struct.unpack(">I", data[o + 12: o + 16])[0]
            for g in range(groups):
                a, b, gid = struct.unpack(">III", data[o + 16 + 12 * g: o + 28 + 12 * g])
                if b - a > 70000:
                    continue
                for ch in range(a, b + 1):
                    out[ch] = gid + ch - a
        else:
            segs = struct.unpack(">H", data[o + 6: o + 8])[0] // 2
            p = o + 14
            ends = struct.unpack(f">{segs}H", data[p: p + 2 * segs])
            p += 2 * segs + 2
            starts = struct.unpack(f">{segs}H", data[p: p + 2 * segs])
            p += 2 * segs
            deltas = struct.unpack(f">{segs}h", data[p: p + 2 * segs])
            p += 2 * segs
            ro_at = p
            ranges = struct.unpack(f">{segs}H", data[p: p + 2 * segs])
            for k in range(segs):
                for ch in range(starts[k], ends[k] + 1):
                    if ch == 0xFFFF:
                        continue
                    if ranges[k] == 0:
                        gid = (ch + deltas[k]) & 0xFFFF
                    else:
                        q = ro_at + 2 * k + ranges[k] + 2 * (ch - starts[k])
                        gid = struct.unpack(">H", data[q: q + 2])[0]
                        if gid:
                            gid = (gid + deltas[k]) & 0xFFFF
                    if gid:
                        out[ch] = gid
    return out


@functools.lru_cache(maxsize=None)
def advances(path: str) -> tuple[dict, float] | None:
    """({character code: advance in em}, the average advance) of a font
    file, or None if it cannot be read."""
    try:
        data = Path(path).read_bytes()
        t = _tables(data)
        upm = struct.unpack(">H", data[t["head"][0] + 18: t["head"][0] + 20])[0]
        n_h = struct.unpack(">H", data[t["hhea"][0] + 34: t["hhea"][0] + 36])[0]
        ho = t["hmtx"][0]
        adv = [struct.unpack(">H", data[ho + 4 * i: ho + 4 * i + 2])[0] for i in range(n_h)]
        cm = _cmap(data, t["cmap"][0])
        out = {ch: adv[min(g, n_h - 1)] / upm for ch, g in cm.items() if ch < 0x3000}
        if not out:
            return None
        letters = [out[c] for c in range(0x61, 0x7B) if c in out] or list(out.values())
        return out, sum(letters) / len(letters)
    except (OSError, KeyError, struct.error, IndexError, ZeroDivisionError):
        return None


@functools.lru_cache(maxsize=None)
def font_file(family: str, italic: bool = False) -> str | None:
    """The file of a font of the look: assets/fonts/, the brand font, else
    what fontconfig finds under exactly that name."""
    if family == "Fira Mono":
        p = C.FONTS / "FiraMono-Regular.ttf"
        return str(p) if p.is_file() else None
    if family == FN.BRAND_FAMILY:
        b = FN.brand_otf()
        return str(b) if b else None
    if family == FN.FALLBACK_FAMILY:
        p = C.FONTS / FN.FALLBACK_FILE
        return str(p) if p.is_file() else None
    try:
        got = subprocess.run(["fc-match", "-f", "%{file}\n%{fullname}", family + (":italic" if italic else "")],
                             capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        return None
    lines = got.stdout.split("\n")
    if got.returncode or len(lines) < 2 or family.split()[0].lower() not in lines[1].lower():
        return None
    return lines[0]


def kind_of(family: str) -> str:
    if "Mono" in family:
        return "mono"
    return "head" if family in (FN.BRAND_FAMILY, FN.FALLBACK_FAMILY) else "sans"


def width(text: str, family: str, size: float, spacing: float = 0.0, italic: bool = False,
          scale_x: float = 100.0) -> float:
    """The width in px of one line of `text` (libass sizes a font by its
    line height, not its em: about 0.83 em per px of size for these fonts
    is folded into the measured factor below)."""
    text = str(text)
    f = font_file(family, italic)
    got = advances(f) if f else None
    if got:
        table, avg = got
        em = sum(table.get(ord(ch), avg) for ch in text)
        scale = line_scale(f)
    else:
        em = ESTIMATE[kind_of(family)] * len(text)
        scale = 1.0 if kind_of(family) != "sans" else 0.84
    return (em * size * scale + spacing * len(text)) * scale_x / 100.0 * SAFETY


@functools.lru_cache(maxsize=None)
def line_scale(path: str) -> float:
    """libass (like VSFilter) makes `Fontsize` the font's ascent + descent,
    not its em: em px = size × units per em / (ascender − descender)."""
    try:
        data = Path(path).read_bytes()
        t = _tables(data)
        upm = struct.unpack(">H", data[t["head"][0] + 18: t["head"][0] + 20])[0]
        if "OS/2" in t:
            o = t["OS/2"][0]
            asc, desc = struct.unpack(">HH", data[o + 74: o + 78])  # usWinAscent, usWinDescent
            if asc + desc > 0:
                return upm / (asc + desc)
        o = t["hhea"][0]
        asc, desc = struct.unpack(">hh", data[o + 4: o + 8])
        return upm / (asc - desc)
    except (OSError, KeyError, struct.error, ZeroDivisionError):
        return 1.0
