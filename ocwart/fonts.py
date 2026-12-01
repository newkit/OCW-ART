"""The headings' font (OCW spec 3.2.7 *Brand font*): the day videos' titles
and the site's headings in the brand font **Gobold Uplow** where this
machine has it, else the open fallback **Oswald Bold** (SIL OFL 1.1,
assets/fonts/).

Gobold Uplow is licensed commercially to the project's owner and is NOT
open: its files are never in this repository (nor anything made from them),
never on GitHub (no release asset, no Pages zip) and never printed. They
come from the OCW checkout's git-ignored config/fonts/brand/ (made there by
OCW's `scripts/brand-font.sh build`), or the folder `brand_fonts` in
ocw-art.toml / OCW_ART_BRAND_FONTS names:

- the videos: libass reads its fonts from one folder (`render_fonts_dir`):
  build-history/.work/fonts/ (git-ignored) with links to assets/fonts/ and,
  where present, to the brand font's OTF – a link, never a copy;
- the site: `site_fonts` puts Oswald into the site's assets/fonts/ and the
  brand font's web files only when the site goes to the deploy server
  (publish_target "server"), never into the GitHub Pages zip.
"""

from __future__ import annotations

import os
import shutil
from pathlib import Path

from . import core as C
from .files import on_server, setting

BRAND_FAMILY = "Gobold Uplow"
FALLBACK_FAMILY = "Oswald"
FALLBACK_FILE = "Oswald-Bold.ttf"
BRAND_OTF = "gobold-uplow.otf"
BRAND_WEB = ("gobold-uplow.woff2", "gobold-uplow-italic.woff2")


def brand_dir() -> Path:
    """Where this machine keeps the brand font's files (private)."""
    v = str(setting("brand_fonts", "OCW_ART_BRAND_FONTS", "") or "")
    if v:
        p = Path(v).expanduser()
        return p if p.is_absolute() else (C.ART / p).resolve()
    return C.ROOT / "config" / "fonts" / "brand"


def brand_otf() -> Path | None:
    p = brand_dir() / BRAND_OTF
    return p if p.is_file() else None


def heading_family() -> str:
    """The family the videos' titles ask libass for."""
    return BRAND_FAMILY if brand_otf() else FALLBACK_FAMILY


def render_fonts_dir() -> Path:
    """libass's fontsdir: links to the open fonts of assets/fonts/ and, where
    present, to the brand font (build-history/.work/fonts/, git-ignored)."""
    d = C.WORK / "fonts"
    d.mkdir(parents=True, exist_ok=True)
    want = {p.name: p for p in sorted(C.FONTS.glob("*")) if p.suffix.lower() in (".ttf", ".otf")}
    b = brand_otf()
    if b:
        want[BRAND_OTF] = b
    for p in d.iterdir():
        if p.name not in want or not p.is_symlink() or os.readlink(p) != str(want[p.name]):
            p.unlink()
    for name, src in want.items():
        if not (d / name).is_symlink():
            (d / name).symlink_to(src)
    return d


def _site_font_files() -> list[Path]:
    files = [C.FONTS / FALLBACK_FILE]
    if on_server():
        files += [p for p in (brand_dir() / n for n in BRAND_WEB) if p.is_file()]
    return files


def site_fonts_bytes() -> int:
    """What the site's fonts weigh (the gallery's size budget)."""
    return sum(p.stat().st_size for p in _site_font_files())


def site_fonts(dest: Path) -> list[str]:
    """The site's fonts into `dest` (its assets/fonts/): Oswald always, the
    brand font's web files only for the deploy server. Returns the names."""
    dest.mkdir(parents=True, exist_ok=True)
    names = []
    for p in _site_font_files():
        shutil.copy2(p, dest / p.name)
        names.append(p.name)
    return names
