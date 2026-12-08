# Assets

Copies of OCW files the Build Diary uses; the originals stay in
[OCW](https://github.com/newkit/OCW), where the app uses them.

| File | From OCW | Licence |
|---|---|---|
| `logos/ocw.svg`, `logos/ocw-512.png` | `artwork/logos/` (the app logo) | MIT OR Apache-2.0, like OCW's code |
| `fonts/FiraMono-Regular.ttf` | `crates/ocw-render/assets/fonts/` (the app's UI font; used for clocks, counters, the commit log and badges) | SIL Open Font License 1.1, [`fonts/OFL.txt`](fonts/OFL.txt); © 2012-2015 The Mozilla Foundation and Telefonica S.A. |

| `fonts/Oswald-Bold.ttf` | `crates/ocw-render/assets/fonts/` (the headings' open font, subset of Oswald 700; used for the videos' titles and the site's headings where the brand font is missing) | SIL Open Font License 1.1, [`fonts/OFL-Oswald.txt`](fonts/OFL-Oswald.txt); © 2016 The Oswald Project Authors |

| `emoji/*.svg` | not from OCW: [googlefonts/noto-emoji](https://github.com/googlefonts/noto-emoji) `2D/svg/`, pinned by commit and SHA-256 in [`emoji/emoji.toml`](emoji/emoji.toml) (the videos' colour emoji, `ocwart/emoji.py`, ART-PROJECT 4.2) | Apache License 2.0, [`emoji/LICENSE`](emoji/LICENSE), full text in [`../LICENSE-APACHE`](../LICENSE-APACHE); © Google. The Noto Emoji fonts (SIL OFL 1.1) are not used |

Lato (captions) comes from the system (`fonts-lato` on Debian). The brand
font **Gobold Uplow** (the newk it typeface, Situjuh Nazara) draws the
videos' titles and the site's headings where this machine has it
(`ocwart/fonts.py`; OCW spec 3.2.7): it is licensed commercially and is
never in this repository or on GitHub.
