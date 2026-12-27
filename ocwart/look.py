"""The look of a day video (ART-PROJECT 3.1): one calm style for the title,
the chapter cards, captions, notes, before / after labels, the time-lapse
and the end card – text on panels, in the project's colours and fonts,
moving in on the beat.

Everything here is text for the ASS layer (subtitles.Subs): panels are ASS
drawings, so the look needs nothing but libass. A day has a `Theme`: one of
three layouts (where the text block sits: left, centre, right) and one of
three colour moods (night, violet, paper), picked by the day number or by
the day script (`layout`, `mood`).

Rules the functions keep (tests/test_look.py):
- no text smaller than MIN_TEXT_PX, and all text on a panel or in a box of
  its own (never bare over a picture);
- a panel is only as wide and high as its text, and it is placed by the
  picture: away from the subject the day script names (`subject`, `focus`),
  else where the picture is calmest (`place`); a screenshot of a menu or a
  page (`page`) is scaled into the part of the frame the texts leave free;
- a text stays at least flow.read_time() of it;
- nothing changes more often than three times a second.
"""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass

from .features import shorten, unmasked_gaps
from . import metrics as MT
from .core import GOLD, H, INK, PINK, VIOLET, W
from .flow import Grid, read_time
from .fonts import heading_family

MIN_TEXT_PX = 34
YELLOW = "FFE45C"   # the sticker yellow (3.1)
MARGIN = 72         # from the frame's edge to a panel
BOTTOM = 60         # from the frame's lower (or upper) edge to a panel
PANEL_W = 1180      # the lower third at its widest
PANEL_MIN_W = 440
TITLE_W = 1060      # the title block at its widest
TITLE_MIN_W = 520

# The fonts of the styles whose text is measured (styles() below uses the
# same): family (None: the headings' font), size, spacing, italic.
STYLE_FONT = {
    "DKick": ("Fira Mono", 34, 3, False), "DMeta": ("Fira Mono", 36, 1, False),
    "DTitle": (None, 84, 0, False), "DBig": (None, 210, 0, False), "DHead": (None, 62, 0, False),
    "DBody": ("Lato Semibold", 46, 0, False), "DSoft": ("Lato Medium", 42, 0, True),
    "DLine": ("Lato Semibold", 38, 0, False), "DNote": ("Lato Heavy", 42, 0, False),
    "DLabel": ("Fira Mono", 34, 3, False), "DTeaser": ("Fira Mono", 36, 1, False),
}

LAYOUTS = ("left", "centre", "right")

# Colour moods: the panel and its opacity (ASS alpha, 00 opaque … FF clear),
# text, quieter text, the accent bar, small "meta" text (times, labels), the
# numbers of the day.
MOODS = {
    "night": {"panel": "14141E", "alpha": 0x1C, "text": "FFFFFF", "dim": "C8C8D6", "accent": PINK,
              "meta": YELLOW, "num": PINK, "card": "14141E"},
    "violet": {"panel": VIOLET, "alpha": 0x0E, "text": "FFFFFF", "dim": "D8D2E8", "accent": YELLOW,
               "meta": YELLOW, "num": "FFFFFF", "card": VIOLET},
    "paper": {"panel": "F7F3EC", "alpha": 0x10, "text": INK, "dim": "5E5A70", "accent": PINK,
              "meta": VIOLET, "num": PINK, "card": "EDE7DC"},
}


@dataclass(frozen=True)
class Theme:
    layout: str
    mood: str

    @property
    def c(self) -> dict:
        return MOODS[self.mood]

    @property
    def side(self) -> str:
        """Where the text block's edge is: "l" or "r" (centre: "c")."""
        return {"left": "l", "centre": "c", "right": "r"}[self.layout]


def theme_for(day_number: int, sc: dict | None = None) -> Theme:
    """The day's layout and mood: the layout changes every day, the mood
    every third day (nine looks in turn); a day script can name both."""
    sc = sc or {}
    layout = sc.get("layout") or LAYOUTS[day_number % 3]
    mood = sc.get("mood") or list(MOODS)[(day_number // 3 + 1) % 3]
    if layout not in LAYOUTS:
        raise SystemExit(f"layout: {layout!r} is not one of {', '.join(LAYOUTS)}")
    if mood not in MOODS:
        raise SystemExit(f"mood: {mood!r} is not one of {', '.join(MOODS)}")
    return Theme(layout, mood)


# ------------------------------------------------------------------ helpers

def col(hexrgb: str) -> str:
    return f"&H{hexrgb[4:6]}{hexrgb[2:4]}{hexrgb[0:2]}&".upper()


def esc(text: str) -> str:
    return str(text).replace("\\", "\\\\").replace("{", "(").replace("}", ")").replace("\n", " ")


def wrap(text: str, width: int, lines: int = 3) -> list[str]:
    """The text in at most `lines` lines of at most `width` characters, the
    lines about equally long; an ellipsis if it does not fit."""
    words = " ".join(str(text).split()).split(" ")
    total = sum(len(w) for w in words) + len(words) - 1
    n = min(lines, max(1, -(-total // width)))
    for target in range(max(1, -(-total // n)), width + 1):
        out, cur = [], ""
        for w in words:
            if cur and len(cur) + 1 + len(w) > target:
                out.append(cur)
                cur = w
            else:
                cur = (cur + " " + w).strip()
        out.append(cur)
        if len(out) <= n and all(len(x) <= width for x in out):
            return out
    out, cur = [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            out.append(cur)
            cur = w
            if len(out) == lines:
                break
        else:
            cur = (cur + " " + w).strip()
    else:
        out.append(cur)
    out = [x[:width] for x in out[:lines]]
    out[-1] = out[-1][: width - 1].rstrip() + "…"
    return out


def rrect(w: float, h: float, r: float = 14) -> str:
    """An ASS drawing: a rectangle with rounded corners."""
    r = min(r, w / 2, h / 2)
    k = r * 0.448
    f = lambda v: f"{v:.0f}"  # noqa: E731
    return (f"m {f(r)} 0 l {f(w - r)} 0 b {f(w - k)} 0 {f(w)} {f(k)} {f(w)} {f(r)} "
            f"l {f(w)} {f(h - r)} b {f(w)} {f(h - k)} {f(w - k)} {f(h)} {f(w - r)} {f(h)} "
            f"l {f(r)} {f(h)} b {f(k)} {f(h)} 0 {f(h - k)} 0 {f(h - r)} "
            f"l 0 {f(r)} b 0 {f(k)} {f(k)} 0 {f(r)} 0")


def rect(w: float, h: float, x: float = 0, y: float = 0) -> str:
    return f"m {x:.0f} {y:.0f} l {x + w:.0f} {y:.0f} {x + w:.0f} {y + h:.0f} {x:.0f} {y + h:.0f}"


def enter(x: float, y: float, dx: float = 0, dy: float = 0, ms: int = 200, out: int = 180) -> str:
    """Position with a short move in from (dx, dy) away and fades."""
    if dx or dy:
        return f"\\move({x + dx:.0f},{y + dy:.0f},{x:.0f},{y:.0f},0,{ms})\\fad({ms},{out})"
    return f"\\pos({x:.0f},{y:.0f})\\fad({ms},{out})"


def shape(sub, t0, t1, x, y, path, colour, alpha=0, dx=0, dy=0, ms=200, out=180, layer=2):
    sub.add(t0, t1, "DShape",
            f"{{\\an7{enter(x, y, dx, dy, ms, out)}\\1c{col(colour)}\\1a&H{alpha:02X}&\\p1}}{path}{{\\p0}}",
            layer=layer)


def text(sub, t0, t1, style, x, y, body, an=7, dx=0, dy=0, ms=200, out=180, extra="", layer=4):
    sub.add(t0, t1, style, f"{{\\an{an}{enter(x, y, dx, dy, ms, out)}{extra}}}{body}", layer=layer)


def styles(th: Theme, head: str) -> list[str]:
    """The ASS styles of the look (names start with D)."""
    from .subtitles import col as scol
    c = th.c

    def style(name, font, size, fg, bold=0, italic=0, border=1, outline=0.0, shadow=0.0,
              box=None, align=7, spacing=0.0):
        box = box or "000000"
        return (f"Style: {name},{font},{size},{scol(fg)},{scol(fg, 255)},{scol(box)},"
                f"{scol(box, 255)},{-1 if bold else 0},{-1 if italic else 0},0,0,100,100,"
                f"{spacing},0,{border},{outline},{shadow},{align},0,0,0,1")

    return [
        style("DShape", "Lato", 20, c["panel"]),
        style("DKick", "Fira Mono", 34, c["meta"], bold=1, spacing=3),
        style("DMeta", "Fira Mono", 36, c["dim"], spacing=1),
        style("DTitle", head, 84, c["text"]),
        style("DBig", head, 210, c["text"]),
        style("DHead", head, 62, c["text"]),
        style("DBody", "Lato Semibold", 46, c["text"]),
        style("DSoft", "Lato Medium", 42, c["dim"], italic=1),
        style("DLine", "Lato Semibold", 38, c["text"]),
        style("DClock", "Fira Mono", 100, c["text"], bold=1),
        style("DNum", "Lato Black", 104, c["num"]),
        style("DNumLabel", head, 40, c["dim"], spacing=2),
        style("DTeaser", "Fira Mono", 36, c["meta"], bold=1, spacing=1),
        # Boxes of their own (BorderStyle 3: the box fits the text).
        style("DNote", "Lato Heavy", 42, "1A1A1A", border=3, outline=14, box=YELLOW, align=9),
        style("DLabel", "Fira Mono", 34, "FFFFFF", bold=1, border=3, outline=12, box="14141E", spacing=3),
        style("DLabelHi", "Fira Mono", 34, "FFFFFF", bold=1, border=3, outline=12, box=PINK, spacing=3),
    ]


# ---------------------------------------------------- measuring and placing

def tw(style: str, body: str, scale_x: float = 100.0) -> float:
    """The width in px of one line of text in a style of the look."""
    fam, size, spacing, italic = STYLE_FONT[style]
    return MT.width(body, fam or heading_family(), size, spacing, italic, scale_x)


def squeeze(body: str, chars: int) -> int:
    """The horizontal scale (%) that keeps a long heading on one line."""
    return max(55, min(100, round(100 * chars / max(1, len(body))))) if len(body) > chars else 100


WHERE = {"left": (0.22, 0.55), "right": (0.78, 0.55), "centre": (0.5, 0.55), "center": (0.5, 0.55),
         "top": (0.5, 0.2), "bottom": (0.5, 0.8), "top-left": (0.22, 0.2), "top-right": (0.78, 0.2),
         "bottom-left": (0.22, 0.8), "bottom-right": (0.78, 0.8)}


def subject_of(shot: dict) -> tuple[float, float] | None:
    """Where the subject of a shot is in the frame (fractions), from the day
    script: `subject` = "left" | "right" | "centre" | "top" | "bottom" |
    "top-left" … or [x, y]; else from `focus` = [x, y, zoom], which the
    picture zooms towards (so the point ends near the middle)."""
    v = shot.get("subject")
    if isinstance(v, (list, tuple)) and len(v) == 4:  # a box: a rider seen close
        return tuple(float(x) for x in v)
    if isinstance(v, str):
        if v not in WHERE:
            raise SystemExit(f"subject: {v!r} is not one of {', '.join(WHERE)} or [x, y]")
        return WHERE[v]
    if v:
        return float(v[0]), float(v[1])
    f = shot.get("focus")
    if f:
        z = max(1.0, float(f[2]) if len(f) > 2 else 1.0)
        out = []
        for c in (float(f[0]), float(f[1])):
            mid = min(1 - 0.5 / z, max(0.5 / z, c))
            out.append(min(1.0, max(0.0, 0.5 + (c - mid) * z)))
        return out[0], out[1]
    return None


def detail_mean(det, rect) -> float:
    """How busy the picture is under a rectangle (x, y, w, h in px): the
    mean of the detail map's cells it covers (`det`: rows of numbers over
    the whole frame; render.detail_map)."""
    rows, cols = len(det), len(det[0])
    x, y, w, h = rect
    c0, c1 = max(0, int(x / W * cols)), min(cols, max(1, int(-(-(x + w) / W * cols // 1))))
    r0, r1 = max(0, int(y / H * rows)), min(rows, max(1, int(-(-(y + h) / H * rows // 1))))
    cells = [det[r][c] for r in range(r0, r1) for c in range(c0, c1)]
    return sum(cells) / len(cells) if cells else 0.0


def covers(rect, point, grow: float = 110) -> bool:
    x, y, w, h = rect
    if len(point) == 4:  # the subject's box [x0, y0, x1, y1]
        x0, y0, x1, y1 = point
        return overlap(rect, (x0 * W, y0 * H, (x1 - x0) * W, (y1 - y0) * H))
    px, py = point[0] * W, point[1] * H
    return x - grow <= px <= x + w + grow and y - grow <= py <= y + h + grow


def overlap(a, b, gap: float = 0) -> bool:
    return not (a[0] + a[2] + gap <= b[0] or b[0] + b[2] + gap <= a[0]
                or a[1] + a[3] + gap <= b[1] or b[1] + b[3] + gap <= a[1])


def covered(rect, subj) -> float:
    """How much of a subject lies under a rectangle: 1 for a point; for a box
    the hidden share of it, its upper third (a rider's head) counted twice."""
    if len(subj) != 4:
        return 1.0
    x0, y0, x1, y1 = subj[0] * W, subj[1] * H, subj[2] * W, subj[3] * H
    x, y, w, h = rect

    def hid(top, bottom):
        dx = max(0.0, min(x + w, x1) - max(x, x0))
        dy = max(0.0, min(y + h, bottom) - max(y, top))
        return dx * dy / max(1.0, (x1 - x0) * (bottom - top))

    return 0.1 + hid(y0, y1) + hid(y0, y0 + (y1 - y0) / 3)


def place(rects: list, views: list, bias: list | None = None) -> int:
    """Which of the candidate rectangles to take for a text: the first one
    by default; another one if a subject of the pictures lies under the
    first, or if the picture there is clearly busier (each later candidate
    has to be calmer by its `bias`). `views`: [(weight, subject or None,
    detail map or None)] – the pictures the text is seen over."""
    bias = bias or [1.0 + 0.3 * i for i in range(len(rects))]
    total = sum(v[0] for v in views) or 1.0

    def cost(i):
        c = 0.0
        for wgt, subj, det in views:
            if subj and covers(rects[i], subj):
                c += 1000.0 * wgt / total * covered(rects[i], subj)
            if det:
                c += detail_mean(det, rects[i]) * wgt / total
        return (c + 1.0) * bias[i]

    return min(range(len(rects)), key=lambda i: (cost(i), i))


def rect_at(side: str, v: str, w: float, h: float) -> tuple[float, float, float, float]:
    """A panel's rectangle: side "l" | "c" | "r", v "b" (bottom) | "t" | "m"."""
    x = {"l": MARGIN, "c": (W - w) / 2, "r": W - MARGIN - w}[side]
    y = {"b": H - BOTTOM - h, "t": BOTTOM, "m": (H - h) / 2}[v]
    return x, y, w, h


def other(side: str) -> str:
    return "l" if side == "r" else "r"


# -------------------------------------------------------------------- title

def title_block(th: Theme, tagline: str, title: str = "", num: int = 0, date: str = "",
                view: tuple | None = None) -> dict:
    """The geometry of the title block: a panel as wide as its widest line,
    on the layout's side – or on another one if the hero picture's subject
    or its busiest part would lie under it (`view`: (subject, detail map)).
    {x, y, w, h, side, tag, logo: (x, y, size), ax, an}."""
    tag = wrap(tagline, 56, 4) if tagline else []
    h = 44 + 110 + 20 + 44 + 222 + 50 + 18 + 6 + 20 + 74 + (12 + 54 * len(tag) if tag else 0) + 40
    pad = 48
    widths = [tw("DKick", "OCW BUILD DIARY"), tw("DBig", f"DAY {num or 888}"), tw("DMeta", date or "WEDNESDAY, 28 SEPTEMBER 2026")]
    if title:
        widths.append(tw("DHead", title, squeeze(title, 34)))
    widths += [tw("DSoft", line) for line in tag]
    w = min(TITLE_W, max(TITLE_MIN_W, max(widths) + 2 * (pad + 8)))
    sides = [th.side] + ([other(th.side)] if th.side != "c" else ["l", "r"])
    views = [(1.0, view[0], view[1])] if view else []
    side = sides[place([rect_at(sd, "m", w, h) for sd in sides], views)] if views else th.side
    x, y, _, _ = rect_at(side, "m", w, h)
    ax, an = {"l": (x + pad + 8, 7), "c": (x + w / 2, 8), "r": (x + w - pad - 8, 9)}[side]
    lx = {"l": x + pad + 8, "c": x + w / 2 - 55, "r": x + w - pad - 8 - 110}[side]
    return {"x": x, "y": y, "w": w, "h": h, "side": side, "tag": tag, "logo": (lx, y + 36, 110), "ax": ax, "an": an}


def title_date(day: str) -> str:
    return dt.date.fromisoformat(day).strftime("%A, %d %B %Y").upper()


def title_seconds(grid: Grid, sc: dict) -> float:
    """The title's length in whole bars (at least two): about 5 s, longer only
    where the script's `title_seconds` asks for it or the tagline could not be
    read in that time (so: keep taglines short)."""
    need = 3 * grid.unit + read_time(sc.get("tagline", "")) + 0.6
    return grid.bars_up(max(float(sc.get("title_seconds", 5.0)), need), 2) * grid.bar


def title_text(sub, th: Theme, grid: Grid, sc: dict, num: int, day: str, seconds: float,
               view: tuple | None = None) -> dict:
    """The title: the panel with the logo, "OCW BUILD DIARY", DAY N, the
    date, the day's title and its tagline, one after the other on the beat.
    Returns {"logo": (x, y, size, t_in), "land": t} – when DAY N lands (the
    opening sound)."""
    c, u = th.c, grid.unit
    b = title_block(th, sc.get("tagline", ""), sc.get("title", ""), num, title_date(day), view)
    x, y, w, h, ax, an, side = b["x"], b["y"], b["w"], b["h"], b["ax"], b["an"], b["side"]
    end = seconds - 0.25
    t_panel = max(0.3, u)
    dx = {"l": -30, "c": 0, "r": 30}[side]
    dy = 24 if side == "c" else 0
    shape(sub, t_panel, end, x, y, rrect(w, h, 18), c["panel"], c["alpha"], dx, dy, 260, 220)
    if side == "c":
        shape(sub, t_panel, end, x + w / 2 - 70, y, rect(140, 8), c["accent"], 0, dx, dy, 260, 220, layer=3)
    else:
        shape(sub, t_panel, end, x if side == "l" else x + w - 8, y + 22, rect(8, h - 44), c["accent"], 0,
              dx, dy, 260, 220, layer=3)
    yy = y + 44 + 110 + 20
    text(sub, t_panel, end, "DKick", ax, yy, "OCW BUILD DIARY", an, dx, dy, 260, 220)
    yy += 44
    t_day = t_panel + u
    text(sub, t_day, end, "DBig", ax, yy - 14, f"DAY {num}", an, 0, 18, 180, 220)
    yy += 222
    t_date = t_day + u
    text(sub, t_date, end, "DMeta", ax, yy, title_date(day), an, 0, 12, 180, 220)
    yy += 50 + 18
    t_title = t_date + u
    rx = {"l": ax, "c": ax - 60, "r": ax - 120}[side]
    shape(sub, t_title, end, rx, yy, rect(120, 6), c["accent"], 0, 0, 0, 180, 220, layer=3)
    yy += 6 + 20
    if sc.get("title"):
        t = esc(sc["title"])
        k = squeeze(t, 34)
        text(sub, t_title, end, "DHead", ax, yy, t, an, 0, 12, 180, 220, extra=f"\\fscx{k}" if k < 100 else "")
    yy += 74 + 12
    t_tag = t_day + u   # early: a short title card still leaves time to read it
    for i, line in enumerate(b["tag"]):
        text(sub, t_tag, end, "DSoft", ax, yy + 54 * i, esc(line), an, 0, 12, 240, 220)
    return {"logo": (*b["logo"], t_panel), "land": t_day, "tag_in": t_tag, "rect": (x, y, w, h)}


# ----------------------------------------------------------------- chapters

def panel_size(kicker: str, title: str | None, lines: list[str] | None, n_ticks: int = 0) -> tuple[float, float]:
    """A lower third as wide and high as its texts."""
    lines = lines or []
    pad = 40
    ticks = (n_ticks * 30 + (n_ticks - 1) * 7 + 36) if 2 <= n_ticks <= 8 else 0
    widths = [tw("DKick", kicker) + ticks]
    if title:
        widths.append(tw("DTitle", title, squeeze(title, 30)))
    widths += [tw("DBody", line) for line in lines]
    w = min(W - 2 * MARGIN, max(PANEL_MIN_W, max(widths) + 2 * (pad + 8)))
    h = 26 + 44 + (8 + 100 if title else 0) + (10 + 58 * len(lines) if lines else 0) + 26
    return w, h


def lower_third(sub, th: Theme, t0: float, t1: float, kicker: str, title: str | None = None,
                lines: list[str] | None = None, ticks: list | None = None, first: bool = True,
                pos: tuple[str, str] | None = None):
    """The chapter's panel: a kicker line (mono), then a title or the
    caption's lines, as wide as they are. `ticks`: [(start, end, k, n)] –
    the progress marks (one per shot, shot k of n is on) in the kicker row.
    `pos`: (side, "b" | "t"), default the layout's side at the bottom."""
    c = th.c
    lines = lines or []
    side, v = pos or (th.side, "b")
    n_ticks = max((n for _, _, _, n in ticks or []), default=0)
    w, h = panel_size(kicker, title, lines, n_ticks)
    x, y, _, _ = rect_at(side, v, w, h)
    pad = 40
    ax, an = {"l": (x + pad + 8, 7), "c": (x + w / 2, 8), "r": (x + w - pad - 8, 9)}[side]
    dx = ({"l": -28, "c": 0, "r": 28}[side]) if first else 0
    dy = ((20 if v == "b" else -20) if side == "c" else 0) if first else 0
    ms = 220 if first else 160
    shape(sub, t0, t1, x, y, rrect(w, h, 16), c["panel"], c["alpha"], dx, dy, ms, 160)
    if side == "c":
        shape(sub, t0, t1, x + w / 2 - 60, y, rect(120, 7), c["accent"], 0, dx, dy, ms, 160, layer=3)
    else:
        shape(sub, t0, t1, x if side == "l" else x + w - 8, y + 18, rect(8, h - 36), c["accent"], 0,
              dx, dy, ms, 160, layer=3)
    yy = y + 26
    if side == "c" and n_ticks >= 2:  # the kicker beside the marks, not under them
        text(sub, t0, t1, "DKick", x + pad + 8, yy, kicker, 7, dx, dy, ms, 160)
    else:
        text(sub, t0, t1, "DKick", ax, yy, kicker, an, dx, dy, ms, 160)
    for a, b_, k, n in ticks or []:
        tw_, gap = 30, 7
        full = n * tw_ + (n - 1) * gap
        tx = {"l": x + w - pad - full, "c": x + w - pad - full, "r": x + pad}[side]
        ty = yy + 18
        a2, b2 = max(a, t0), min(b_, t1)
        if b2 - a2 < 0.05 or n < 2 or n > 8:
            continue
        on = " ".join(rect(tw_, 7, i * (tw_ + gap), 0) for i in range(k + 1))
        off = " ".join(rect(tw_, 7, i * (tw_ + gap), 0) for i in range(k + 1, n))
        sub.add(a2, b2, "DShape", f"{{\\an7\\pos({tx:.0f},{ty:.0f})\\1c{col(c['accent'])}\\p1}}{on}{{\\p0}}", layer=3)
        if off:
            sub.add(a2, b2, "DShape",
                    f"{{\\an7\\pos({tx:.0f},{ty:.0f})\\1c{col(c['dim'])}\\1a&H90&\\p1}}{off}{{\\p0}}", layer=3)
    yy += 44
    if title:
        t = esc(title)
        k = squeeze(t, 30)
        text(sub, t0, t1, "DTitle", ax, yy + 2, t, an, dx, dy, ms, 160, extra=f"\\fscx{k}" if k < 100 else "")
        yy += 108
    if lines:
        yy += 10
        for i, line in enumerate(lines):
            text(sub, t0, t1, "DBody", ax, yy + 58 * i, esc(line), an, dx, dy, ms, 160)


def chapter_min_seconds(grid: Grid, ch: dict) -> float:
    """The shortest a chapter may be for its title and caption to be read."""
    if not ch.get("title") and not ch.get("caption"):
        return 0.0
    t = grid.unit + (title_hold(grid) if ch.get("title") else 0.0)
    if ch.get("caption"):
        t += read_time(ch["caption"])
    return t + 0.35 + (grid.unit if ch.get("title") and ch.get("caption") else 0.0)


def title_hold(grid: Grid) -> float:
    """How long a chapter's title stays before its caption takes over: the
    first whole number of cut units of at least 2.2 s."""
    return grid.units_up(2.2) * grid.unit


def chapter_kickers(ch: dict, k: int, n: int) -> tuple[str, str]:
    """The kicker over the title ("time · k / n"; the count only when the
    video has more than one chapter) and over the caption ("time · TITLE")."""
    when = esc(ch.get("time", ""))
    count = f"{k + 1} / {n}" if n > 1 else ""
    k1 = "  ·  ".join(x for x in (when, count) if x) or "TODAY"
    k2 = "  ·  ".join(x for x in (when, esc(ch.get("title") or "").upper()[:40]) if x)
    return k1, k2


PANEL_WORDS = {"left": "l", "right": "r", "centre": "c", "center": "c", "top": "t", "bottom": "b"}
NOTE_PAD, NOTE_H = 14, 42 + 28
PAGE_GAP = 26


def chapter_layout(th: Theme, ch: dict, k: int, n: int, shots: list) -> dict:
    """Where a chapter's texts go, decided by its pictures (ART-PROJECT 3.1
    *Placed by the picture*). `shots`: one dict per shot – {"seconds",
    "subject" (x, y) or None, "detail" (a detail map) or None, "note",
    "label" (the shot has a BEFORE / AFTER or speed label), "page" (a
    screenshot of a menu or a page)}.

    The panel keeps one place for the whole chapter: the layout's side at
    the bottom, unless a subject or a clearly busier part of its pictures
    is there – then the other side, then the top (the day script's `panel`
    = "top", "bottom-right" … fixes it). Each note takes the free corner
    that is calmest for its own picture. A `page` picture is scaled into
    the part of the frame beside the panel, and its note goes into the
    panel's band where it fits.

    {"pos": (side, v), "rect": the panel at its largest, "panels":
    {"title": (w, h), "caption": (w, h)}, "label": corner, "notes": [corner
    or None per shot], "pages": [(x, y, w, h) or None per shot – the free
    region a page picture is fitted into, whatever its shape]}; a corner
    is (x, y, alignment, dx to move in from)."""
    title, caption = ch.get("title"), ch.get("caption")
    k1, k2 = chapter_kickers(ch, k, n)
    n_shots = len(shots)
    sizes = {}
    if title:
        sizes["title"] = panel_size(k1, title, None, n_shots)
    if caption:
        sizes["caption"] = panel_size(k2 if title else k1, None, wrap(caption, 58, 3), n_shots)
    w = max((sz[0] for sz in sizes.values()), default=0)
    h = max((sz[1] for sz in sizes.values()), default=0)
    tall = any(sh.get("page") and sh.get("aspect") and sh["aspect"] < 0.8 for sh in shots)
    s0 = th.side
    if tall and s0 == "c":   # an upright picture stands beside the panel
        s0 = "l"
    if s0 == "c":
        cands = [("c", "b"), ("l", "b"), ("r", "b"), ("c", "t")]
    else:
        cands = [(s0, "b"), (other(s0), "b"), (s0, "t"), (other(s0), "t")]
    want = str(ch.get("panel") or "")
    if want:
        parts = [PANEL_WORDS.get(x) for x in want.split("-")]
        if None in parts:
            raise SystemExit(f"panel: {want!r} – use top / bottom and left / centre / right, e.g. \"top-right\"")
        v = next((x for x in parts if x in "tb"), "b")
        sd = next((x for x in parts if x in "lcr"), None)
        pool = [c for c in cands if c[1] == v and (sd is None or c[0] == sd)] or [(sd or s0, v)]
        cands = pool
    views = [(sh.get("seconds", 1.0), sh.get("subject"), sh.get("detail")) for sh in shots if not sh.get("page")]
    pos = cands[0]
    if w and len(cands) > 1 and views:
        pos = cands[place([rect_at(sd, v, w, h) for sd, v in cands], views, [1.0, 1.25, 1.6, 1.9][:len(cands)])]
    side, v = pos
    panel = rect_at(side, v, w, h) if w else None
    same = "l" if side in ("l", "c") else "r"   # the panel's side for the small boxes
    opp = other(same)

    # A HUD's text along the top of the pictures: the small top boxes start
    # below it (`top`, a fraction of the height; default: the frame's edge).
    y_top = max(float(BOTTOM), float(ch.get("top") or 0) * H)

    def box(corner: str, wide: float):
        """(rect, (x, y, an, dx)) of a small box in a corner "tl" … "br"."""
        top, left = corner[0] == "t", corner[1] == "l"
        x0 = MARGIN if left else W - MARGIN - wide
        y0 = y_top if top else H - BOTTOM - NOTE_H
        an = (7 if left else 9) if top else (1 if left else 3)
        ax = (x0 + NOTE_PAD) if left else (x0 + wide - NOTE_PAD)
        ay = (y0 + NOTE_PAD) if top else (y0 + NOTE_H - NOTE_PAD)
        return (x0, y0, wide, NOTE_H), (ax, ay, an, -34 if left else 34)

    def free(r) -> bool:
        return panel is None or not overlap(r, panel, 24)

    # The label (BEFORE / AFTER, a speed): the top corner on the panel's
    # side, or the first free corner after it.
    lw = tw("DLabel", "TIME-LAPSE ×88") + 24
    order = ["t" + same, "t" + opp, "b" + same, "b" + opp]
    label_corner = next((cn for cn in order if free(box(cn, lw)[0])), order[0])
    band = ("b" if v == "b" else "t")
    notes, pages = [], []
    for sh in shots:
        note, page = sh.get("note"), bool(sh.get("page"))
        upright = page and sh.get("aspect") and sh["aspect"] < 0.8 and side != "c"
        spot = None
        if note:
            nw = tw("DNote", str(note)) + 2 * NOTE_PAD
            away = "b" if v == "t" else "t"
            # Away from the panel first; a page's note in the panel's band.
            prefer = [away + opp, band + opp, away + same, band + same]
            if page:
                prefer = [band + opp, band + same, away + opp, away + same]
            if upright:  # the picture takes the other side's full height
                prefer = [away + same, away + opp, band + opp]
            ok = [cn for cn in prefer if free(box(cn, nw)[0]) and not (sh.get("label") and cn == label_corner)]
            ok = ok or [prefer[0]]
            if page:
                cn = ok[0]
            else:
                cn = ok[place([box(c_, nw)[0] for c_ in ok], [(1.0, sh.get("subject"), sh.get("detail"))],
                              [1.0 + 0.7 * i for i in range(len(ok))])]
            spot = (cn, *box(cn, nw))
        notes.append(spot)
        if upright:
            # Next to the panel, as high as the frame, so it can be read.
            avail_h = H - 2 * PAGE_GAP
            left_of = (w + MARGIN + PAGE_GAP) if panel else PAGE_GAP
            free_w = W - PAGE_GAP - left_of
            pw = min(free_w, avail_h * sh["aspect"])
            x_lo = left_of + (free_w - pw) / 2
            if side == "r":
                x_lo = W - x_lo - pw
            pages.append((round(x_lo), PAGE_GAP, 2 * int(pw / 2), 2 * int(avail_h / 2)))
        elif page:
            # The picture, whole, in what the panel (and a note outside the
            # panel's band) leaves free.
            band_h = (h + BOTTOM) if panel else 0
            top = PAGE_GAP + (band_h if v == "t" else 0)
            avail_h = H - band_h - 2 * PAGE_GAP
            avail_w = W - 2 * PAGE_GAP
            x_lo = PAGE_GAP
            if spot and spot[0][0] != band:          # the note sits beside the picture
                col_w = spot[1][2] + MARGIN + PAGE_GAP
                avail_w = W - PAGE_GAP - col_w
                x_lo = col_w if spot[0][1] == "l" else PAGE_GAP
            pages.append((round(x_lo), round(top), 2 * int(avail_w / 2), 2 * int(avail_h / 2)))
        else:
            pages.append(None)
    return {"pos": pos, "rect": panel, "panels": sizes, "label": box(label_corner, lw)[1],
            "notes": [None if sp is None else sp[2] for sp in notes],
            "note_rects": [None if sp is None else sp[1] for sp in notes], "pages": pages}


def chapter_text(sub, th: Theme, grid: Grid, ch: dict, k: int, n: int, start: float, seconds: float,
                 shots: list, pos: tuple[str, str] | None = None) -> float | None:
    """A chapter's panel: first the time, "k / n" and the title, then (on a
    cut unit) the title as the kicker over the caption, until the chapter
    ends. `shots`: [(seconds, shot, start)]; `pos`: chapter_layout's place.
    Returns when the title arrives (the chapter sound), or None without one."""
    title, caption = ch.get("title"), ch.get("caption")
    if not title and not caption:
        return None
    u = grid.unit
    t_in = start + u
    t_out = start + seconds - 0.3
    ticks = [(tt, tt + secs, i, len(shots)) for i, (secs, _, tt) in enumerate(shots)]
    k1, k2 = chapter_kickers(ch, k, n)
    if title and caption:
        t_sw = min(t_in + title_hold(grid), max(t_in + 1.5, t_out - read_time(caption)))
        t_sw = t_in + max(1, int((t_sw - t_in) / u + 1e-6)) * u
        lower_third(sub, th, t_in, t_sw, k1, title=title, ticks=ticks, pos=pos)
        lower_third(sub, th, t_sw, t_out, k2, lines=wrap(caption, 58, 3), ticks=ticks, first=False, pos=pos)
    elif title:
        lower_third(sub, th, t_in, min(t_out, t_in + max(title_hold(grid), 3.2)), k1, title=title, ticks=ticks, pos=pos)
    else:
        lower_third(sub, th, t_in, t_out, k1, lines=wrap(caption, 58, 3), ticks=ticks, pos=pos)
    return t_in if title else None


def corner(th: Theme, which: str) -> tuple[float, float, int, int]:
    """The default top corner for a small box: "note" (away from the text
    block) or "label" (on its side): (x, y, alignment, dx to move in from)."""
    right = (th.side != "r") if which == "note" else (th.side == "r")
    if right:
        return W - MARGIN - NOTE_PAD, BOTTOM + NOTE_PAD, 9, 34
    return MARGIN + NOTE_PAD, BOTTOM + NOTE_PAD, 7, -34


def note_text(sub, th: Theme, t0: float, t1: float, note: str, at: tuple | None = None):
    x, y, an, dx = at or corner(th, "note")
    text(sub, t0, t1, "DNote", x, y, esc(note), an, dx, 0, 160, 160, layer=5)


def label_text(sub, th: Theme, t0: float, t1: float, label: str, hi: bool = False, fade=(140, 140),
               at: tuple | None = None):
    x, y, an, _ = at or corner(th, "label")
    sub.add(t0, t1, "DLabelHi" if hi else "DLabel",
            f"{{\\an{an}\\pos({x:.0f},{y:.0f})\\fad({fade[0]},{fade[1]})}}{esc(label)}", layer=5)


# --------------------------------------------------------------- time-lapse

def timelapse_text(sub, th: Theme, grid: Grid, t0: float, rows: list, commits: list, seconds: float):
    """The time-lapse's panel: "THE DAY IN N SECONDS", the clock of the
    picture on screen and the day's counters (each changes with the picture,
    never faster than the cut unit), and a line with the newest commit that
    changes on a bar line at most (every second bar at a fast tempo)."""
    c = th.c
    w, h = 760, 222
    x = {"l": MARGIN, "c": (W - w) / 2, "r": W - MARGIN - w}[th.side]
    y = MARGIN - 12
    a0, a1 = t0, t0 + seconds - 0.05
    shape(sub, a0, a1, x, y, rrect(w, h, 16), c["panel"], c["alpha"], 0, -20, 220, 180)
    shape(sub, a0, a1, x + w - 8 if th.side == "r" else x, y + 18, rect(8, h - 36), c["accent"], 0, 0, -20,
          220, 180, layer=3)
    text(sub, a0, a1, "DKick", x + 48, y + 24, f"THE DAY IN {round(seconds)} SECONDS", 7, 0, -20, 220, 180)
    for k, (a, b, m) in enumerate(rows):
        s, e = max(t0 + a, a0), min(t0 + b, a1)
        done = [cm for cm in commits if cm["time"] <= m["time"]]
        n_pic = m.get("count", k + 1)
        sub.add(s, e, "DClock", f"{{\\an7\\pos({x + 44:.0f},{y + 70:.0f})}}{m['time'][:5]}", layer=4)
        for i, (label, val) in enumerate((("commits", len(done)), ("merges", sum(cm["merge"] for cm in done)),
                                           ("pictures", n_pic))):
            sub.add(s, e, "DMeta", f"{{\\an7\\pos({x + 420:.0f},{y + 82 + 42 * i:.0f})}}{label:<9}{val:>5}", layer=4)
    # The newest commit, changing on bar lines only.
    hold = grid.bar if grid.bar >= 2.0 else 2 * grid.bar
    lw, lh = W - 2 * MARGIN, 84
    ly = H - 60 - lh
    shape(sub, a0, a1, MARGIN, ly, rrect(lw, lh, 16), c["panel"], c["alpha"], 0, 20, 220, 180)
    t, last = 0.0, None
    while t < seconds - 0.3:
        e = min(seconds, t + hold)
        row = next((r for r in rows if r[0] <= t + 1e-6 < r[1]), rows[-1] if rows else None)
        done = [cm for cm in commits if row and cm["time"] <= row[2]["time"]]
        cm = done[-1] if done else None
        if cm:
            new = cm is not last
            body = (f"{{\\an4\\pos({MARGIN + 40},{ly + lh / 2:.0f})\\fad({160 if new else 0},0)}}"
                    f"{{\\1c{col(c['meta'])}\\fnFira Mono\\b1}}{cm['time'][:5]}{{\\r}}"
                    f"{{\\an4\\1c{col(c['text'])}}}   {esc(shorten(unmasked_gaps(cm['subject']), 76))}")
            sub.add(max(t0 + t, a0), min(t0 + e, a1), "DLine", body, layer=4)
            last = cm
        t = e


# ----------------------------------------------------------------- end card

def end_layout(n_stats: int, co2: bool, outro: str, teaser: str | None) -> dict:
    """The end card's geometry: the panel, the positions of the numbers
    (x, y of the number, y of its label, scale %), the lines of the outro."""
    rows = [n_stats] if n_stats <= 5 else [(n_stats + 1) // 2, n_stats // 2]
    out_lines = wrap(outro, 52, 2) if outro else []
    scale = 100 if len(rows) == 1 else 84
    row_h = (104 + 14 + 50) * scale / 100 + 26
    h = 40 + 96 + 16 + 46 + 24 + row_h * len(rows) + (54 if co2 else 8) + 30 + 70 * len(out_lines) \
        + (56 if teaser else 0) + 36
    w = 1700
    x, y = (W - w) / 2, (H - h) / 2
    pos, yy = [], y + 40 + 96 + 16 + 46 + 24
    for r, n in enumerate(rows):
        step = (w - 80) / max(n, 3)
        for i in range(n):
            px = W / 2 + (i - (n - 1) / 2) * step
            pos.append((px, yy + 52 * scale / 100, yy + (104 + 10) * scale / 100, scale))
        yy += row_h
    return {"x": x, "y": y, "w": w, "h": h, "pos": pos, "after": yy, "outro": out_lines,
            "logo": (W / 2 - 48, y + 40, 96)}


END_READ_CPS = 20.0  # the closing lines: read at 20 letters a second


def end_times(grid: Grid, n_stats: int) -> dict:
    """When the end card's parts arrive, from its start: the panel at once,
    the numbers a column a cut unit (both rows together) from the first
    unit on, the closing line one unit after the last column, the teaser
    two units later."""
    u = grid.unit
    cols = n_stats if n_stats <= 5 else (n_stats + 1) // 2
    panel = min(0.3, u)
    first = u if u >= 0.45 else 2 * u
    lands = [first + i * u for i in range(cols)]
    done = (lands[-1] if lands else first) + u
    return {"panel": panel, "cols": cols, "lands": lands, "done": done, "teaser": done + 2 * u}


def end_seconds(grid: Grid, sc: dict, n_stats: int) -> float:
    """The end card's length: what the numbers and the closing lines need
    (about 8 to 9 s for ten numbers and two lines), or the script's
    `end_seconds` if that is longer; in whole beats (the video's last
    segment need not end on a bar line), at least two bars."""
    t = end_times(grid, n_stats)
    words = (sc.get("outro") or "") + " " + (sc.get("teaser") or "")
    need = t["done"] + max(2.5, len(words.strip()) / END_READ_CPS + 0.3, read_time(sc.get("outro") or "")) + 0.3
    if sc.get("teaser"):
        need = max(need, t["teaser"] + read_time(sc["teaser"]) + 0.3)
    need = max(need, float(sc.get("end_seconds", 0)), 2 * grid.bar)
    return grid.up(need, grid.beat)


def end_text(sub, th: Theme, grid: Grid, es: float, seconds: float, num: int, day: str,
             stats: list, co2_line: str | None, outro: str, teaser: str | None, num_fmt) -> dict:
    """The end card: the panel with the logo and the day at once, the
    numbers of the day landing a column per cut unit, then the CO2 line and
    the closing line, two units later the teaser. Returns {"logo": (x, y,
    size, t), "lands": [t…], "done": t} (times of the video)."""
    c, u = th.c, grid.unit
    L = end_layout(len(stats), bool(co2_line), outro, teaser)
    T = end_times(grid, len(stats))
    x, y, w, h = L["x"], L["y"], L["w"], L["h"]
    end = es + seconds - 0.2
    date = dt.date.fromisoformat(day)
    t_panel = es + T["panel"]
    shape(sub, t_panel, end, x, y, rrect(w, h, 20), c["panel"], max(0, c["alpha"] - 0x0A), 0, 24, 220, 300)
    shape(sub, t_panel, end, W / 2 - 70, y, rect(140, 8), c["accent"], 0, 0, 24, 220, 300, layer=3)
    text(sub, t_panel, end, "DKick", W / 2, y + 40 + 96 + 16,
         f"DAY {num}  ·  {date.strftime('%d.%m.%Y')}  ·  OPEN CYCLING WORLD", 8, 0, 24, 220, 300)
    cols = T["cols"]
    for i, (val, label) in enumerate(stats):
        px, ny, ly, scl = L["pos"][i]
        a = es + T["lands"][i % cols]
        fs = f"\\fscx{scl}\\fscy{scl}"
        text(sub, a, end, "DNum", px, ny, num_fmt(val), 5, 0, 16, 140, 300, extra=fs)
        lab = esc(label)
        lfs = f"\\fscx{max(60, round(100 * 17 / len(lab)))}" if len(lab) > 17 else ""
        text(sub, a, end, "DNumLabel", px, ly, lab, 8, 0, 16, 140, 300, extra=lfs)
    done = es + T["done"]
    yy = L["after"]
    if co2_line:
        text(sub, done, end, "DMeta", W / 2, yy, esc(co2_line), 8, 0, 10, 240, 300)
        yy += 54
    else:
        yy += 8
    shape(sub, done, end, W / 2 - 60, yy, rect(120, 6), c["accent"], 0, 0, 0, 200, 300, layer=3)
    yy += 30
    for i, line in enumerate(L["outro"]):
        text(sub, done, end, "DHead", W / 2, yy + 70 * i, esc(line), 8, 0, 14, 240, 300)
    yy += 70 * len(L["outro"])
    if teaser:
        text(sub, es + T["teaser"], end, "DTeaser", W / 2, yy + 10, esc(teaser), 8, 0, 10, 300, 300)
    return {"logo": (*L["logo"], t_panel), "lands": [es + t for t in T["lands"]], "done": done}


# -------------------------------------------------------------------- cards

def card_text(sub, th: Theme, t0: float, t1: float, body: str, kicker: str | None = None):
    """A card's own text, centred on the card (the card is the support)."""
    lines = wrap(body, 44, 4)
    y = H / 2 - 37 * len(lines) + (30 if kicker else 0)
    if kicker:
        text(sub, t0, t1, "DKick", W / 2, y - 80, esc(kicker), 8, 0, 0, 200, 160)
    for i, line in enumerate(lines):
        text(sub, t0 + 0.1, t1, "DHead", W / 2, y + 74 * i, esc(line), 8, 0, 14, 220, 160)


def roll_text(sub, th: Theme, grid: Grid, start: float, page_s: float, pages: list):
    """The features roll: a kicker, then one page of lines after the other,
    a line per 16th … cut unit."""
    total = page_s * len(pages)
    text(sub, start + 0.2, start + total - 0.2, "DKick", W / 2, 130, "TODAY'S FEATURES", 8, 0, 0, 200, 200)
    step = min(0.15, grid.unit / 2)
    for pi, page in enumerate(pages):
        a = start + pi * page_s
        y = 290
        for li, line in enumerate(page):
            parts = line.split("\n")
            for j, part in enumerate(parts):
                text(sub, a + 0.15 + li * step, a + page_s - 0.1, "DLine", 230, y + j * 48, esc(part), 4,
                     0, 10, 180, 180)
            y += 104 + 48 * (len(parts) - 1)
