"""Concept "quiz" (ART-PROJECT 4.2): "Who Wants to Be a Junction?" – a day's
decisions as a TV quiz show (first for day 27, variant B).

The build machines are the contestants (emoji characters with their real
numbers from the journal), the user is the quizmaster, and every answer is
the user's real reply, shown as their prompt: the machines never decide
anything. The day script (`concept = "quiz"`) holds the data: a `[studio]`
table and `[[round]]`s of the kinds

    question  a question board: the options word for word from the spec,
              the proposal marked, an optional 50:50 joker, a drum roll,
              the user's reply as the lock-in, then the reveal shots
              (stills or `fifty` = [before, after] side by side)
    picture   "spot the difference": two pictures flickering on the beat,
              an audience bar filling with 👀, then the answer
    speed     statements of about 2.5 s each over a picture, ✅ each
    phone     "phone a friend": the user's lines one by one, the call
              dropping after each (📶❌), until the fix
    jackpot   the last question, its lock-in and confetti made of the
              day's thumbnails
    cheque    the day's tokens and CO2 as the prize ("N 🍌")
    credits   the features as "tonight's winners", the outro and teaser

Everything is drawn here: the neon boards are ASS vector drawings in the
video's text layer, the emoji are burnt into the shots (emoji.apply) or
overlaid on the finished video (ctx.emoji); the stingers (ta-da, wrong
buzzer, drum roll, lock-in, zap) are synthesised here and mixed through
ctx.sfx over the day's band (`style = "funk"` in the script). All text goes
through mask.mask.
"""

from __future__ import annotations

import datetime as dt
import math
import random
from pathlib import Path

from .. import emoji as E
from .. import render as R
from ..core import FPS, GOLD, H, PINK, RATE, VIOLET, W, ffmpeg, log
from ..mask import mask
from ..subtitles import Subs, esc, num_fmt, prompt_lines

# ------------------------------------------------------------------ colours

NIGHT = "120D26"   # the studio
BOARD = "1B1442"   # a board's fill
CYAN = "3DE4FF"    # the neon lines
GREEN = "20C95A"   # right
ORANGE = "FF9A1F"  # locked in
RED = "FF3B3B"
INKC = "101018"
YELLOW = "FFE45C"


def c(hexrgb: str) -> str:
    """An ASS colour override value (&HBBGGRR&) from RRGGBB."""
    return f"&H{hexrgb[4:6]}{hexrgb[2:4]}{hexrgb[0:2]}&".upper()


def al(alpha: int) -> str:
    return f"&H{max(0, min(255, alpha)):02X}&"


def ms(s: float) -> int:
    return max(0, round(s * 1000))


# ------------------------------------------------------------------ shapes


def hexagon(x: float, y: float, w: float, h: float) -> str:
    """The quiz show's elongated hexagon (pointed ends) in absolute
    coordinates, drawn with \\an7\\pos(0,0)."""
    p = h / 2
    pts = [(x + p, y), (x + w - p, y), (x + w, y + p), (x + w - p, y + h), (x + p, y + h), (x, y + p)]
    return "m " + " l ".join(f"{px:.0f} {py:.0f}" for px, py in pts)


def rect(x: float, y: float, w: float, h: float) -> str:
    return f"m {x:.0f} {y:.0f} l {x + w:.0f} {y:.0f} l {x + w:.0f} {y + h:.0f} l {x:.0f} {y + h:.0f}"


def circle(cx: float, cy: float, r: float, n: int = 28) -> str:
    pts = [(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)) for k in range(n)]
    return "m " + " l ".join(f"{px:.0f} {py:.0f}" for px, py in pts)


def wrap(text: str, width: int) -> list[str]:
    """Words into lines of at most `width` characters (a word longer than
    that stands alone)."""
    out, cur = [], ""
    for w_ in text.split():
        if cur and len(cur) + 1 + len(w_) > width:
            out.append(cur)
            cur = w_
        else:
            cur = f"{cur} {w_}".strip()
    if cur:
        out.append(cur)
    return out


def option_states(n: int, seconds: float, lock: float | None, right: float | None, answer: int | None,
                  struck: int | None = None, strike_at: float | None = None,
                  blink: float = 0.15) -> list[list[tuple]]:
    """Per option the time intervals (from, to, state) within a board of
    `seconds`: "idle", "struck" (the 50:50 joker took it), "locked" (the
    quizmaster's answer, orange) and "right" (green; it flashes green /
    orange for 0.9 s first, `blink` s per colour). Intervals of one option
    are contiguous."""
    out = []
    for i in range(n):
        iv, t = [], 0.0
        if i == struck and strike_at is not None:
            iv.append((t, strike_at, "idle"))
            iv.append((strike_at, seconds, "struck"))
        elif i == answer and lock is not None:
            iv.append((t, lock, "idle"))
            end_lock = right if right is not None else seconds
            iv.append((lock, end_lock, "locked"))
            if right is not None:
                k, tt = 0, right
                while tt < min(seconds, right + 0.9) - 1e-9:
                    nxt = min(seconds, tt + blink)
                    iv.append((tt, nxt, "right" if k % 2 == 0 else "locked"))
                    tt, k = nxt, k + 1
                if tt < seconds:
                    iv.append((tt, seconds, "right"))
        else:
            iv.append((t, seconds, "idle"))
        out.append([(a, b, s) for a, b, s in iv if b > a])
    return out


def flicker_times(at: float, seconds: float, period: float) -> list[tuple[float, float, int]]:
    """When each picture of a two-picture flicker shot shows, as
    render.flicker lays them out: (from, to, picture index) within the
    shot; `at` is the shot's start in the video (swaps on the beat grid)."""
    first = (period - (at % period)) % period or period
    out, t, k = [], 0.0, 0
    while t < seconds - 1e-9:
        d = min(first if k == 0 else period, seconds - t)
        out.append((t, t + d, k % 2))
        t += d
        k += 1
    return out


# ------------------------------------------------------------------ sound


def _tone_freq(key: str) -> float:
    names = {"C": 0, "C#": 1, "DB": 1, "D": 2, "D#": 3, "EB": 3, "E": 4, "F": 5, "F#": 6, "GB": 6,
             "G": 7, "G#": 8, "AB": 8, "A": 9, "A#": 10, "BB": 10, "B": 11}
    semi = names.get(str(key).strip().upper(), 0)
    return 261.63 * 2 ** (semi / 12)


def _brass(freqs: list[float], seconds: float, gain: float) -> list[float]:
    """A brassy chord: additive saw-like partials, a fast swell, vibrato."""
    n = round(seconds * RATE)
    out = [0.0] * n
    for f in freqs:
        for k in range(1, 9):
            amp = gain / k / len(freqs)
            fk = f * k
            if fk > 9000:
                break
            ph = 0.0
            for i in range(n):
                t = i / RATE
                vib = 1 + 0.004 * math.sin(2 * math.pi * 5.5 * t) * min(1, t / 0.25)
                ph += 2 * math.pi * fk * vib / RATE
                env = min(1.0, t / 0.03) * (1 - 0.35 * min(1, t / seconds)) * min(1.0, (seconds - t) / 0.12)
                # Brighter at the attack (a "blat"), then the higher partials settle.
                bright = 1.0 if k <= 2 else 0.5 + 0.5 * math.exp(-t / 0.12)
                out[i] += amp * bright * env * math.sin(ph)
    return out


def sting_tada(key: str = "E") -> list[float]:
    """Ta-da: a short brass hit, then a long major chord an octave up."""
    f0 = _tone_freq(key)
    hit = _brass([f0, f0 * 5 / 4, f0 * 3 / 2], 0.16, 0.3)
    hold = _brass([f0 * 2, f0 * 2 * 5 / 4, f0 * 2 * 3 / 2, f0 * 4], 1.15, 0.3)
    gap = round(0.2 * RATE)
    out = hit + [0.0] * (gap - len(hit)) + hold
    return out


def sting_buzzer() -> list[float]:
    """The wrong buzzer: two detuned low square waves, 0.55 s."""
    n = round(0.55 * RATE)
    out = []
    for i in range(n):
        t = i / RATE
        v = sum(1.0 if math.sin(2 * math.pi * f * t) >= 0 else -1.0 for f in (92.0, 97.5)) / 2
        env = min(1.0, t / 0.01) * min(1.0, (0.55 - t) / 0.05)
        out.append(v * env * 0.16)
    # A one-pole low-pass takes the edge off.
    lp, res = 0.0, []
    for v in out:
        lp += 0.25 * (v - lp)
        res.append(lp)
    return res


def sting_drumroll(seconds: float = 1.6, seed: int = 27) -> list[float]:
    """A snare roll that swells for `seconds`, ending in a crash."""
    rng = random.Random(seed)
    n = round(seconds * RATE)
    crash_n = round(1.1 * RATE)
    out = [0.0] * (n + crash_n)
    step = RATE // 22
    for s in range(0, n, step):
        g = 0.05 + 0.25 * (s / n) ** 1.6
        for i in range(round(0.05 * RATE)):
            if s + i >= len(out):
                break
            t = i / RATE
            out[s + i] += g * math.exp(-t / 0.018) * (rng.uniform(-1, 1) * 0.8
                                                      + 0.5 * math.sin(2 * math.pi * 190 * t))
    prev = 0.0
    for i in range(crash_n):
        t = i / RATE
        v = rng.uniform(-1, 1)
        hp = v - prev  # a bright crash: the noise's first difference
        prev = v
        out[n + i] += 0.2 * hp * math.exp(-t / 0.45)
    return out


def sting_lockin() -> list[float]:
    """The lock-in "dunn": a falling low sine with a click."""
    n = round(0.8 * RATE)
    out, ph = [], 0.0
    for i in range(n):
        t = i / RATE
        f = 55 + 70 * math.exp(-t / 0.08)
        ph += 2 * math.pi * f / RATE
        v = math.sin(ph) * math.exp(-t / 0.3) * 0.42
        if i < 200:
            v += 0.12 * (1 - i / 200) * math.sin(2 * math.pi * 2400 * t)
        out.append(v)
    return out


def sting_zap() -> list[float]:
    """A neon tube switching on: a quick rising sweep with a buzz."""
    n = round(0.22 * RATE)
    out, ph = [], 0.0
    for i in range(n):
        t = i / RATE
        f = 300 + 1500 * (t / 0.22) ** 2
        ph += 2 * math.pi * f / RATE
        buzz = 1.0 if math.sin(2 * math.pi * 100 * t) > 0 else 0.6
        out.append(math.sin(ph) * buzz * (1 - t / 0.22) * 0.12)
    return out


class Stings:
    """The stingers, made once per render."""

    def __init__(self, key: str):
        self.tada = sting_tada(key)
        self.buzzer = sting_buzzer()
        self.roll = sting_drumroll()
        self.lockin = sting_lockin()
        self.zap = sting_zap()


# ------------------------------------------------------------------ frames


def studio_still(work: Path) -> Path:
    """The studio's backdrop: a violet glow over the night and a neon floor
    grid towards a horizon (one frame, cached in the work folder)."""
    out = work / "studio.png"
    if out.exists():
        return out
    s = Subs()
    hz = 790
    for k in range(1, 11):  # horizontal lines, closer near the horizon
        y = hz + (H - hz) * (k / 10) ** 2.1
        s.add(0, 5, "Date", f"{{\\an7\\pos(0,0)\\p1\\bord0\\shad0\\blur1.5\\1c{c(PINK)}\\1a{al(150)}}}"
                            f"{rect(0, y - 1, W, 3)}")
    for k in range(-9, 10):  # rays from the vanishing point
        xb = 960 + k * 260
        s.add(0, 5, "Date", f"{{\\an7\\pos(0,0)\\p1\\bord0\\shad0\\blur1.5\\1c{c(PINK)}\\1a{al(165)}}}"
                            f"m {959:.0f} {hz} l {961:.0f} {hz} l {xb + 3:.0f} {H} l {xb - 3:.0f} {H}")
    s.add(0, 5, "Date", f"{{\\an7\\pos(0,0)\\p1\\bord0\\shad0\\blur6\\1c{c(PINK)}\\1a{al(60)}}}"
                        f"{rect(0, hz - 2, W, 5)}")
    ass = work / "studio.ass"
    s.write(ass)
    geq = ("r='18+55*exp(-((X-960)*(X-960)+(Y-330)*(Y-330))/260000)':"
           "g='12+18*exp(-((X-960)*(X-960)+(Y-330)*(Y-330))/260000)':"
           "b='38+90*exp(-((X-960)*(X-960)+(Y-330)*(Y-330))/260000)'")
    ffmpeg("-f", "lavfi", "-i", f"color=c=0x{NIGHT}:s={W}x{H}", "-vf",
           f"format=rgb24,geq={geq},ass={ass}:fontsdir={R.render_fonts_dir()},vignette=PI/4.5",
           "-frames:v", "1", out)
    return out


def still_clip(src: Path, seconds: float, out: Path):
    n = max(1, round(seconds * FPS))
    ffmpeg("-loop", "1", "-i", src, "-vf", f"fps={FPS},setsar=1,format=yuv420p", "-frames:v", str(n),
           *R.ENC, out)


def burn(src: Path, overlays: list) -> Path:
    """Emoji burnt into one shot (times relative to the shot)."""
    if not overlays:
        return src
    out = src.with_name(src.stem + "-e.mp4")
    E.apply(src, overlays, out)
    return out


def fifty_clip(ctx, a: Path, b: Path, seconds: float, out: Path):
    """Before | after side by side over the studio (the 50:50 joker)."""
    n = max(1, round(seconds * FPS))
    sa, sb = R.norm_still(a, ctx.day), R.norm_still(b, ctx.day)
    bg = studio_still(ctx.work)
    pw, ph = 900, 506
    ffmpeg("-loop", "1", "-i", bg, "-loop", "1", "-i", sa, "-loop", "1", "-i", sb, "-filter_complex",
           f"[1:v]scale={pw}:{ph},pad={pw + 12}:{ph + 12}:6:6:color=0x{CYAN}[l];"
           f"[2:v]scale={pw}:{ph},pad={pw + 12}:{ph + 12}:6:6:color=0x{GREEN}[r];"
           f"[0:v][l]overlay=x=34:y=250[t];[t][r]overlay=x={W - 34 - pw - 12}:y=250,"
           f"zoompan=z='1+0.03*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d=1:s={W}x{H}:fps={FPS},"
           f"setsar=1,format=yuv420p[v]", "-map", "[v]", "-frames:v", str(n), *R.ENC, out)


def confetti_clip(ctx, bg: Path, seconds: float, out: Path, count: int = 22):
    """Confetti made of the day's thumbnails: small framed pictures falling
    and turning over a still."""
    n = max(1, round(seconds * FPS))
    stills = R.stills_of(ctx.day, ctx.sc.get("timelapse_skip", []))
    imgs = [s for s in stills if s["kind"] == "image"]
    rng = random.Random(f"{ctx.day}-confetti")
    step = max(1, len(imgs) // count)
    pick = imgs[::step][:count]
    thumbs = ctx.work / "thumbs"
    thumbs.mkdir(exist_ok=True)
    for k, s in enumerate(pick):
        ffmpeg("-i", R.norm_still(R.media_path(ctx.day, s["file"]), ctx.day), "-vf",
               "scale=216:122,pad=232:138:8:8:color=white", "-frames:v", "1", thumbs / f"{k:02d}.png")
    # One strip of all thumbnails, split and cropped in the graph: one looped
    # input per thumbnail needs gigabytes (the loops race ahead and queue).
    strip = ctx.work / "confetti-strip.png"
    ffmpeg("-i", thumbs / "%02d.png", "-vf", f"tile={len(pick)}x1", "-frames:v", "1", strip)
    inputs = ["-loop", "1", "-framerate", str(FPS), "-t", f"{seconds:.2f}", "-i", R.norm_still(bg, ctx.day),
              "-loop", "1", "-framerate", str(FPS), "-t", f"{seconds:.2f}", "-i", strip]
    filt = ["[0:v]setsar=1[b0]",
            "[1:v]format=rgba,split=" + str(len(pick)) + "".join(f"[s{k}]" for k in range(len(pick)))]
    for k in range(len(pick)):
        x0 = rng.uniform(40, W - 260)
        v = rng.uniform(260, 520)
        d = rng.uniform(0, seconds * 0.55)
        sp = rng.uniform(-1.6, 1.6)
        ph = rng.uniform(0, 6.28)
        filt.append(f"[s{k}]crop=232:138:{k * 232}:0,rotate=a='{ph:.2f}+{sp:.2f}*t':c=none:ow=270:oh=270[c{k}]")
        filt.append(f"[b{k}][c{k}]overlay=x='{x0:.0f}+50*sin(1.3*t+{ph:.2f})':"
                    f"y='-280+{v:.0f}*max(0,t-{d:.2f})':eval=frame[b{k + 1}]")
    filt.append(f"[b{len(pick)}]format=yuv420p[v]")
    ffmpeg(*inputs, "-filter_complex", ";".join(filt), "-map", "[v]", "-frames:v", str(n), *R.ENC, out)


# ------------------------------------------------------------------ text helpers


class Draw:
    """The text layer of the show, at absolute times of the video."""

    def __init__(self, ctx):
        self.ctx = ctx
        self.sub = ctx.sub
        from ..fonts import heading_family
        self.head = heading_family()

    def t(self, text: str) -> str:
        return esc(mask(str(text), day=self.ctx.day))

    def shape(self, a, b, path, fill, alpha=0, line=None, bord=0, blur=0.8, extra="", layer=0):
        tags = f"\\an7\\pos(0,0)\\p1\\shad0\\bord{bord}\\blur{blur}\\1c{c(fill)}\\1a{al(alpha)}"
        if line:
            tags += f"\\3c{c(line)}"
        self.sub.add(a, b, "Date", f"{{{tags}{extra}}}{path}", layer=layer)

    def neon(self, a, b, path, fill, line, fill_alpha=0, extra="", glow=True, layer=0):
        """A neon box: a soft glow under a crisp outline. Shapes stay on
        layer 0 (in the order drawn), so the typed text (layer 1) and the
        other text (layer 5 and up) are always above them."""
        if glow:
            self.sub.add(a, b, "Date", f"{{\\an7\\pos(0,0)\\p1\\shad0\\bord16\\blur18\\1a&HFF&"
                                       f"\\3c{c(line)}\\3a&H70&{extra}}}{path}", layer=layer)
        self.shape(a, b, path, fill, fill_alpha, line, 4, 1.0, extra, layer)

    def text(self, a, b, x, y, text, font="Lato Semibold", size=44, color="FFFFFF", an=5, extra="",
             bord=0, bord_c=INKC, layer=5, raw=False):
        body = text if raw else self.t(text)
        self.sub.add(a, b, "Date", f"{{\\an{an}{'' if '\\move' in extra else f'\\pos({x:.0f},{y:.0f})'}\\fn{font}\\fs{size}\\c{c(color)}"
                                   f"\\bord{bord}\\3c{c(bord_c)}\\shad0{extra}}}{body}", layer=layer)

    def kicker(self, a, b, text, y=70):
        self.sub.add(a, b, "Kicker", f"{{\\pos(960,{y})\\fad(200,200)}}{self.t(text)}", layer=6)

    def chip(self, a, b, x, y, text, an=7):
        self.sub.add(a, b, "ChTime", f"{{\\an{an}\\pos({x},{y})\\fad(150,150)}}{self.t(text)}", layer=6)

    def bubble(self, a, b, who, text, x=60, y=170, width=44, an=7):
        xs = f"\\an{an}\\pos({x},{y})"
        self.sub.add(a, b, "PromptWho", f"{{{xs}\\fad(80,150)}}{self.t(who)}", layer=6)
        body = prompt_lines(mask(str(text), day=self.ctx.day), width=width, lines=3)
        self.sub.add(a, b, "Prompt", f"{{\\an{an}\\pos({x},{y + 50})\\fad(80,150)}}{body}", layer=6)

    def beams(self, a, b, colors=(PINK, CYAN, PINK, CYAN)):
        """Swinging spotlights from the top of the studio."""
        xs = [260, 760, 1160, 1660]
        for k, x in enumerate(xs):
            col = colors[k % len(colors)]
            a0, a1 = (-14, 14) if k % 2 == 0 else (14, -14)
            chain, t, flip = "", 0.0, False
            period = 2.6 + 0.4 * k
            while t < b - a:
                t2 = t + period
                chain += f"\\t({ms(t)},{ms(t2)},\\frz{a0 if flip else a1})"
                t, flip = t2, not flip
            path = f"m {x - 30} -40 l {x + 30} -40 l {x + 230} 1150 l {x - 230} 1150"
            self.sub.add(a, b, "Date", f"{{\\an7\\pos(0,0)\\org({x},-40)\\p1\\shad0\\bord0\\blur40"
                                       f"\\1c{c(col)}\\1a{al(212)}\\frz{a0}\\fad(400,300){chain}}}{path}",
                         layer=0)


# ------------------------------------------------------------------ the show


def journal_stats(j: dict, machine: str) -> str:
    """A contestant's line from the journal: runs and hours, or offline."""
    b = j.get("builds") or {}
    m = (b.get("machines") or {}).get(machine) or {}
    online = (b.get("online") or {}).get(machine)
    if not m.get("runs") and online is not None and online <= 0.0:
        return "OFFLINE ALL DAY"
    runs = int(m.get("runs") or 0)
    hours = (m.get("seconds") or 0) / 3600
    line = f"{runs} RUN{'S' if runs != 1 else ''} · {hours:.1f} H"
    if online is not None and online < 0.9:
        line += f"\nONLINE {round(online * 100)} %"
    return line


PODIUM_X = [1100, 1280, 1460, 1640, 1820]  # the small contestant row on the boards
PODIUM_Y = 250


def podium_overlays(sc: dict, seconds: float) -> list:
    return [E.Overlay(ct["emoji"], PODIUM_X[i], PODIUM_Y, 104, 0.0, seconds)
            for i, ct in enumerate(sc["studio"]["contestants"][:5])]


def render(ctx) -> Path:
    sc, day, work = ctx.sc, ctx.day, ctx.work
    st = Stings(sc.get("key", "E"))
    studio = studio_still(work)
    rounds = sc.get("round", [])
    plan = []  # (kind, round, segment index, [(offset, seconds, extra)])

    # 1. The studio opening.
    s_sec = float(sc["studio"].get("seconds", 14.0))
    f0 = work / "00-studio.mp4"
    still_clip(studio, s_sec, f0)
    cons = sc["studio"]["contestants"]
    ov = []
    for i, ct in enumerate(cons):
        t = 4.8 + i * 1.15
        ov.append(E.Overlay(ct["emoji"], 960 + (i - 2) * 360, 560, 190, t, s_sec, fade_in=0.1, pop=0.25))
    ov.append(E.Overlay("🎤", 560, 905, 110, 10.9, s_sec, fade_in=0.1, pop=0.25))
    f0 = burn(f0, ov)
    ctx.segs.append((f0, s_sec, "intro"))
    plan.append(("studio", sc["studio"], 0, []))

    for ri, rnd in enumerate(rounds):
        kind = rnd["kind"]
        parts, shots = [], []
        at = ctx.at()
        off = 0.0

        def add(path, secs, extra=None):
            nonlocal off
            parts.append(path)
            shots.append((off, secs, extra or {}))
            off += secs

        if kind in ("question", "jackpot"):
            secs = float(rnd.get("seconds", 10.5))
            f = work / f"r{ri:02d}-board.mp4"
            still_clip(studio, secs, f)
            add(burn(f, podium_overlays(sc, secs)), secs, {"board": True})
            if kind == "question":
                for k, rv in enumerate(rnd.get("reveal", [])):
                    rs = float(rv.get("seconds", 4.0))
                    f = work / f"r{ri:02d}-rev{k}.mp4"
                    if "fifty" in rv:
                        a_, b_ = rv["fifty"]
                        fifty_clip(ctx, R.media_path(day, a_), R.media_path(day, b_), rs, f)
                    else:
                        R.kenburns(R.media_path(day, rv["file"]), rs, f, day, rv.get("focus"))
                    add(f, rs, rv)
            else:
                cs = float(rnd.get("confetti_seconds", 5.5))
                f = work / f"r{ri:02d}-confetti.mp4"
                confetti_clip(ctx, R.media_path(day, rnd["confetti"]), cs, f)
                ov = [E.Overlay("🎉", 300, 300, 220, 0.1, cs - 0.2, fade_in=0.1, fade_out=0.3, pop=0.3),
                      E.Overlay("🎉", 1620, 300, 220, 0.3, cs - 0.2, fade_in=0.1, fade_out=0.3, pop=0.3)]
                add(burn(f, ov), cs, {"confetti": True})
        elif kind == "picture":
            secs = float(rnd.get("seconds", 8.5))
            f = work / f"r{ri:02d}-flicker.mp4"
            R.flicker([R.media_path(day, x) for x in rnd["flicker"]], secs, f, day, ctx.beat, at, 0.04)
            ov = [E.Overlay("👀", 1700 + (k % 2) * 90, 840 - k * 95, 92, 1.0 + k * 0.85, secs,
                            fade_in=0.08, pop=0.2) for k in range(7)]
            add(burn(f, ov), secs, {"flicker": True})
            asec = float(rnd.get("answer_seconds", 4.0))
            f = work / f"r{ri:02d}-answer.mp4"
            R.kenburns(R.media_path(day, rnd["flicker"][1]), asec, f, day)
            add(burn(f, [E.Overlay("✅", 1700, 860, 150, 0.4, asec, fade_in=0.1, pop=0.25)]), asec,
                {"answer": True})
        elif kind == "speed":
            isec = float(rnd.get("item_seconds", 2.5))
            for k, it in enumerate(rnd["items"]):
                f = work / f"r{ri:02d}-sp{k}.mp4"
                R.kenburns(R.media_path(day, it["file"]), isec, f, day)
                add(burn(f, [E.Overlay("✅", 1640, 640, 150, 1.15, isec, fade_in=0.08, pop=0.2)]), isec, it)
        elif kind == "phone":
            lsec = float(rnd.get("line_seconds", 2.3))
            nl = len(rnd["lines"])
            fsec = float(rnd.get("fixed_seconds", 3.6))
            secs = nl * lsec + fsec
            f = work / f"r{ri:02d}-phone.mp4"
            still_clip(studio, secs, f)
            ov = [E.Overlay("📞", 330, 560, 300, 0.2, secs, fade_in=0.1, pop=0.3),
                  E.Overlay("🐘", 330, 280, 140, 0.4, secs, fade_in=0.1, pop=0.25)]
            for k in range(nl):
                t = k * lsec
                ov.append(E.Overlay("📶", 640, 560, 120, t + 0.2, t + 1.25, fade_in=0.05))
                ov.append(E.Overlay("❌", 640, 560, 150, t + 1.25, t + lsec - 0.05, pop=0.12))
            ov.append(E.Overlay("📶", 640, 560, 120, nl * lsec + 0.3, secs, fade_in=0.05, pop=0.2))
            ov.append(E.Overlay("✅", 640, 760, 130, nl * lsec + 0.8, secs, fade_in=0.05, pop=0.2))
            add(burn(f, ov), secs, {"phone": True})
        elif kind in ("cheque", "credits"):
            secs = float(rnd.get("seconds", 8.0))
            f = work / f"r{ri:02d}-{kind}.mp4"
            still_clip(studio, secs, f)
            add(f, secs, {})
        else:
            raise SystemExit(f"quiz: unknown round kind {kind!r}")

        seg = work / f"r{ri:02d}.mp4"
        if len(parts) == 1:
            seg = parts[0]
        else:
            R.concat(parts, seg)
        section = "outro" if kind == "credits" else "groove"
        ctx.segs.append((seg, off, section))
        plan.append((kind, rnd, len(ctx.segs) - 1, shots))

    total = ctx.timeline()
    d = Draw(ctx)
    ctx.sfx.append((0.25, "bell"))
    for i in range(1, len(ctx.segs)):
        ctx.sfx.append((ctx.starts[i] - ctx.xf / 2, "whoosh"))
    for kind, rnd, si, shots in plan:
        t0, secs = ctx.starts[si], ctx.segs[si][1]
        {"studio": draw_studio, "question": draw_question, "jackpot": draw_jackpot,
         "picture": draw_picture, "speed": draw_speed, "phone": draw_phone,
         "cheque": draw_cheque, "credits": draw_credits}[kind](ctx, d, st, rnd, t0, secs, shots)
    log(f"{day}: quiz show, {len(ctx.segs)} segments, {total:.1f} s, {len(ctx.emoji)} emoji overlays")
    return R.assemble(ctx, total)


# ------------------------------------------------------------------ drawing per round


def draw_studio(ctx, d: Draw, st: Stings, rnd, t0, secs, shots):
    j, sc = ctx.j, ctx.sc
    date = dt.date.fromisoformat(ctx.day)
    end = t0 + secs
    d.beams(t0, end)
    ctx.sfx.append((t0 + 0.5, st.zap, 1.0))
    d.kicker(t0 + 0.3, end - 0.2, f"OCW BUILD DIARY · DAY {ctx.num} · {date.strftime('%d.%m.%Y')}")
    show = d.t(rnd.get("show", sc.get("title", "")))
    glow = f"\\bord10\\blur14\\3c{c(PINK)}\\3a&H40&"
    # The show's name, big, then small at the top while the contestants come in.
    d.text(t0 + 0.6, t0 + 4.5, 960, 400, show, font=d.head, size=132, raw=True,
           extra=f"{glow}\\fad(200,250)\\fscx60\\fscy60\\t(0,350,\\fscx100\\fscy100)")
    d.text(t0 + 1.3, t0 + 4.5, 960, 560, date.strftime("%A, %d %B %Y").upper(), font="Fira Mono", size=40,
           extra="\\fad(250,250)")
    if sc.get("tagline"):
        d.sub.typed(t0 + 1.8, t0 + 4.5, "Tag", d.t(sc["tagline"]), pre="{\\pos(960,680)\\fad(0,250)}")
    d.text(t0 + 4.5, end - 0.2, 960, 190, show, font=d.head, size=86, raw=True, extra=f"{glow}\\fad(250,200)")
    for i, ct in enumerate(rnd["contestants"]):
        t = t0 + 4.8 + i * 1.15
        x = 960 + (i - 2) * 360
        grey = ct["machine"] == "leela" or journal_stats(j, ct["machine"]) == "OFFLINE ALL DAY"
        d.text(t, end - 0.2, x, 700, ct["name"], font="Lato Black", size=40,
               color="9A93B8" if grey else "FFFFFF", extra="\\fad(120,200)")
        d.text(t + 0.1, end - 0.2, x, 760, journal_stats(j, ct["machine"]), font="Fira Mono", size=26,
               color="9A93B8" if grey else YELLOW, extra="\\fad(120,200)", an=8)
        ctx.sfx.append((t, "pop"))
    d.neon(t0 + 10.8, end - 0.2, hexagon(460, 860, 1000, 92), BOARD, GOLD, extra="\\fad(200,200)")
    d.text(t0 + 10.9, end - 0.2, 1000, 906, rnd.get("host", ""), font=d.head, size=56, color=YELLOW,
           extra="\\fad(200,200)")
    ctx.sfx.append((t0 + 10.85, st.tada, 0.9))
    if rnd.get("rule"):
        d.sub.typed(t0 + 11.6, end - 0.2, "Caption", d.t(rnd["rule"]), pre="{\\pos(960,1040)\\fad(0,200)}")


def draw_board(ctx, d: Draw, st: Stings, rnd, t0, secs, letters=True, jackpot=False, times=None,
               podium=True, blink=0.15):
    """A question board of `secs` from t0: kicker, time chip, the small
    contestant row, the question, the options, the proposal, the joker, the
    quizmaster's bubbles, the drum roll, the lock-in and the reveal.
    `times` (optional, s within the board): "options" (list), "proposal",
    "strike", "lock", "right", "asked_end" – e.g. on a beat grid (the mix of variant D);
    `podium` False leaves out the machines' row; `blink`: s per colour of
    the right answer's flashing."""
    end = t0 + secs
    d.beams(t0, end, (GOLD, PINK, GOLD, PINK) if jackpot else (PINK, CYAN, PINK, CYAN))
    d.kicker(t0 + 0.2, end - 0.15, rnd.get("label", ""))
    for i, ct in enumerate(ctx.sc["studio"]["contestants"][:5] if podium else []):
        d.text(t0 + 0.2, end - 0.15, PODIUM_X[i], PODIUM_Y + 66, ct["name"], font="Fira Mono", size=18,
               color="C8C2E0", extra="\\fad(200,200)", an=8)
    if podium:
        d.text(t0 + 0.2, end - 0.15, 1460, PODIUM_Y - 86, "THE CONTESTANTS", font="Fira Mono", size=20,
               color="8F88B0", extra="\\fad(200,200)")
    # The question.
    qy, qh = (480, 150) if jackpot else (470, 116)
    line = GOLD if jackpot else PINK
    d.neon(t0 + 0.4, end - 0.15, hexagon(120, qy, 1680, qh), BOARD, line, extra="\\fad(250,150)")
    q = rnd["q"]
    if len(q) > 60:
        raise SystemExit(f"quiz: question longer than 60 characters: {q!r}")
    d.sub.typed(t0 + 0.6, end - 0.15, "Date", d.t(q),
                pre=f"{{\\an5\\pos(960,{qy + qh // 2})\\fn{d.head}\\fs{84 if jackpot else 62}\\bord0\\shad0"
                    f"\\c{c('FFFFFF')}\\fad(0,150)}}")
    ctx.sfx.append((t0 + 0.45, st.zap, 1.0))
    opts = rnd.get("options", [])
    asked = rnd.get("asked")
    if asked:
        d.bubble(t0 + 0.7, t0 + (times or {}).get("asked_end", 4.9), f"YOU · {asked[0]}", asked[1])
        ctx.sfx.append((t0 + 0.7, "pop"))
    # Option appearance, joker, lock-in, reveal: times within the board.
    o_at = [1.4 + 0.45 * i for i in range(len(opts))]
    prop_at = (o_at[-1] + 0.5) if opts else 1.0
    joker = rnd.get("joker")
    strike_at = prop_at + 0.9 if joker is not None else None
    lock = (strike_at or prop_at) + 1.9
    right = lock + 1.4
    if jackpot:
        lock, right = secs - 3.2, secs - 2.4
    if times:
        o_at = list(times.get("options", o_at))
        prop_at = times.get("proposal", prop_at)
        strike_at = times.get("strike", strike_at) if joker is not None else None
        lock, right = times.get("lock", lock), times.get("right", right)
    roll_at = lock - 1.6
    ctx.sfx.append((t0 + roll_at, st.roll, 0.9))
    ctx.duck.append((t0 + roll_at, t0 + right + 1.2, 0.55))
    rep = rnd.get("reply")
    if rep:
        who = f"YOU · {rep[0]}"
        d.bubble(t0 + lock - 0.45, end - 0.15, who, rep[1])
        ctx.sfx.append((t0 + lock - 0.45, "pop"))
    ctx.sfx.append((t0 + lock, st.lockin, 1.0))
    ctx.sfx.append((t0 + right, st.tada, 1.0))
    if jackpot:
        _states_box(d, t0, secs, hexagon(120, qy, 1680, qh), lock, right, blink)
        d.text(t0 + right + 0.1, end - 0.15, 960, 700, "JACKPOT!", font=d.head, size=120, color=YELLOW,
               extra=f"\\bord8\\blur10\\3c{c(GOLD)}\\fad(100,150)\\fscx40\\fscy40\\t(0,250,\\fscx100\\fscy100)")
        return
    ans = rnd.get("answer")
    states = option_states(len(opts), secs, lock, right, ans, joker, strike_at, blink)
    oy0, oh, gap = 630, 86, 106
    fills = {"idle": (BOARD, CYAN, "FFFFFF", GOLD, 0), "struck": (BOARD, "5A5470", "6E6888", "6E6888", 90),
             "locked": (ORANGE, "FFFFFF", INKC, INKC, 0), "right": (GREEN, "FFFFFF", "FFFFFF", INKC, 0)}
    for i, opt in enumerate(opts):
        y = oy0 + i * gap
        a_ = o_at[i]
        path = hexagon(120, y, 1680, oh)
        for k, (ta, tb, s) in enumerate(states[i]):
            ta, tb = max(ta, a_), tb
            if tb <= ta:
                continue
            fill, ln, tc, lc, fa = fills[s]
            fade = "\\fad(200,0)" if ta == a_ else ""
            d.neon(t0 + ta, t0 + tb, path, fill, ln, fa, extra=fade, glow=(s != "struck"))
            lab = "ABCDEFG"[i] + ":"
            txt = d.t(opt)
            size = 40 if len(opt) <= 56 else 36
            d.text(t0 + ta, t0 + tb, 200, y + oh / 2, f"{{\\c{c(lc)}}}{lab}{{\\c{c(tc)}}}  {txt}",
                   font="Lato Semibold", size=size, an=4, raw=True, extra=fade, layer=6)
            if s == "struck":
                d.text(t0 + ta, t0 + tb, 0, 0, rect(150, y + oh / 2 - 3, 1620, 6), an=7, raw=True, layer=7,
                   extra=f"\\p1\\c{c(RED)}\\fad(120,0)")
        ctx.sfx.append((t0 + a_, "pop"))
    if rnd.get("proposal") is not None and opts:
        y = oy0 + int(rnd["proposal"]) * gap
        d.text(t0 + prop_at, t0 + lock - 0.1, 1770, y + oh / 2, "★ PROPOSAL", font="Fira Mono", size=26,
               color=YELLOW, an=6, extra="\\fad(150,100)", layer=7)
        ctx.sfx.append((t0 + prop_at, "tick"))
    if joker is not None:
        d.neon(t0 + strike_at - 0.6, t0 + lock, circle(960, 380, 52), GOLD, "FFFFFF", extra="\\fad(150,200)")
        d.text(t0 + strike_at - 0.6, t0 + lock, 960, 380, "50:50", font="Lato Black", size=36, color=INKC,
               extra="\\fad(150,200)", layer=7)
        ctx.sfx.append((t0 + strike_at, st.buzzer, 0.8))
    if ans is not None:
        d.text(t0 + lock, t0 + right, 960, 1000, "FINAL ANSWER.", font="Fira Mono", size=32, color=ORANGE,
               extra="\\fad(100,100)")
        d.text(t0 + right, end - 0.15, 960, 1000, "THE QUIZMASTER HAS SPOKEN", font="Fira Mono", size=32,
               color=GREEN, extra="\\fad(100,150)")
        ctx.emoji.append(E.Overlay("✅", 1850, oy0 + ans * gap + oh / 2, 96, t0 + right, end - 0.15,
                                   fade_in=0.05, fade_out=0.15, pop=0.2))


def _states_box(d: Draw, t0, secs, path, lock, right, blink=0.15):
    """The jackpot's question box turning orange, then green."""
    d.neon(t0 + lock, t0 + right, path, ORANGE, "FFFFFF", 0, glow=False)
    k, tt = 0, right
    while tt < secs - 0.15:
        nxt = min(secs - 0.15, tt + (blink if tt < right + 0.9 else secs))
        d.neon(t0 + tt, t0 + nxt, path, GREEN if k % 2 == 0 else ORANGE, "FFFFFF", 0, glow=False)
        tt, k = nxt, k + 1


def draw_question(ctx, d: Draw, st: Stings, rnd, t0, secs, shots):
    board = shots[0]
    draw_board(ctx, d, st, rnd, t0 + board[0], board[1])
    for off, s, rv in shots[1:]:
        a, b = t0 + off, t0 + off + s
        if "fifty" in rv:
            d.kicker(a + 0.15, b - 0.1, rv.get("title", "50:50"), y=120)
            d.chip(a + 0.3, b - 0.1, 46, 236, "BEFORE", an=1)
            d.chip(a + 0.3, b - 0.1, W - 46, 236, "AFTER", an=3)
        else:
            d.sub.add(a + 0.2, b - 0.1, "ChTitle", f"{{\\move(-1400,830,80,830,0,300)\\fad(0,200)}}"
                                                   f"{d.t(rv.get('title', ''))}", layer=6)
        if rv.get("caption"):
            d.sub.typed(a + 0.6, b - 0.1, "Caption", d.t(rv["caption"]), pre="{\\fad(0,200)}")


def draw_jackpot(ctx, d: Draw, st: Stings, rnd, t0, secs, shots):
    board = shots[0]
    bs = t0 + board[0]
    p = rnd.get("prompt")
    if p:
        d.bubble(bs + 1.0, bs + board[1] - 3.6, f"YOU · {p[0]}", p[1])
        ctx.sfx.append((bs + 1.0, "pop"))
    draw_board(ctx, d, st, rnd, bs, board[1], jackpot=True)
    for k in range(3):
        ctx.emoji.append(E.Overlay("🎉", 300 + k * 660, 880, 150, bs + board[1] - 2.3 + k * 0.12,
                                   bs + board[1] - 0.1, fade_in=0.05, fade_out=0.1, pop=0.25))
    for off, s, ex in shots[1:]:
        a, b = t0 + off, t0 + off + s
        d.text(a + 0.2, b - 0.1, 960, 470, "JACKPOT!", font=d.head, size=170, color=YELLOW,
               extra=f"\\bord10\\blur12\\3c{c(GOLD)}\\fad(100,250)")
        d.sub.typed(a + 0.8, b - 0.1, "Caption", d.t("One outline per place is the design principle"),
                    pre="{\\fad(0,200)}")
        ctx.sfx.append((a + 0.2, st.tada, 0.7))


def draw_picture(ctx, d: Draw, st: Stings, rnd, t0, secs, shots):
    off, s, _ = shots[0]
    a, b = t0 + off, t0 + off + s
    d.kicker(a + 0.2, b - 0.1, rnd.get("label", "PICTURE ROUND"))
    d.neon(a + 0.3, b - 0.1, hexagon(360, 900, 1200, 104), BOARD, PINK, 40, extra="\\fad(200,150)")
    d.text(a + 0.4, b - 0.1, 960, 952, rnd["q"], font=d.head, size=64, extra="\\fad(200,150)")
    ctx.sfx.append((a + 0.3, st.zap, 1.0))
    times = rnd.get("times", ["", ""])
    for ta, tb, k in flicker_times(a, s, ctx.beat):
        d.chip(a + ta, a + tb, 60, 200, times[k] if k < len(times) else "", an=1)
    # The audience bar: fills while the 👀 come in.
    d.text(a + 0.6, b - 0.1, 1745, 160, "AUDIENCE", font="Fira Mono", size=26, color=YELLOW,
           extra="\\fad(150,150)")
    d.shape(a + 0.6, b - 0.1, rect(1600, 230, 36, 640), "000000", 140, extra="\\fad(150,150)")
    fill_ms = ms(s - 1.5)
    d.sub.add(a + 0.8, b - 0.1, "Date", f"{{\\an1\\pos(1600,870)\\org(1600,870)\\p1\\shad0\\bord0\\blur1"
                                        f"\\1c{c(PINK)}\\fscy0\\t(0,{fill_ms},\\fscy100)\\fad(0,150)}}"
                                        f"m 0 0 l 36 0 l 36 640 l 0 640", layer=0)
    for k in range(7):
        ctx.sfx.append((a + 1.0 + k * 0.85, "tick"))
    off, s2, _ = shots[1]
    a2, b2 = t0 + off, t0 + off + s2
    d.kicker(a2 + 0.1, b2 - 0.1, rnd.get("label", "PICTURE ROUND"))
    d.neon(a2 + 0.15, b2 - 0.1, hexagon(260, 880, 1400, 110), GREEN, "FFFFFF", 0, extra="\\fad(150,150)")
    d.text(a2 + 0.2, b2 - 0.1, 960, 935, rnd["answer"], font=d.head, size=64, extra="\\fad(150,150)")
    if rnd.get("answer_note"):
        d.text(a2 + 0.6, b2 - 0.1, 960, 1040, rnd["answer_note"], font="Fira Mono", size=30, color="FFFFFF",
               bord=8, bord_c=INKC, extra="\\fad(200,150)")
    ctx.sfx.append((a2 + 0.2, st.tada, 0.9))


def draw_speed(ctx, d: Draw, st: Stings, rnd, t0, secs, shots):
    end = t0 + secs
    d.kicker(t0 + 0.15, end - 0.1, rnd.get("label", "SPEED ROUND"))
    # A countdown over the whole round.
    n = max(1, int(round(secs)))
    for k in range(n):
        d.text(t0 + k * secs / n, t0 + (k + 1) * secs / n, 1840, 70, f"{n - k:02d}", font="Fira Mono",
               size=72, color=YELLOW if n - k > 3 else RED, an=9, bord=4, bord_c=INKC)
    for off, s, it in shots:
        a, b = t0 + off, t0 + off + s
        d.shape(a, b, rect(0, 0, W, H), "000000", 130)  # dim the picture
        d.chip(a + 0.05, b - 0.05, 60, 200, it.get("time", ""), an=1)
        who = it.get("who", "YOU")
        if who.upper() in ("YOU", "USER"):
            d.bubble(a + 0.1, b - 0.05, f"YOU · {it.get('time', '')}", it["said"], x=60, y=300)
        else:
            d.text(a + 0.1, b - 0.05, 60, 360, f"{who} · {it.get('time', '')}", font="Fira Mono", size=28,
                   color=PINK, an=7)
            d.text(a + 0.1, b - 0.05, 60, 410, f"“{it['said']}”", font=d.head, size=72, an=7)
        y = 590
        lines = wrap(mask(str(it["fact"]), day=ctx.day), 44)
        bh = 70 + 56 * (len(lines) - 1)
        d.neon(a + 0.35, b - 0.05, hexagon(120, y, 1440, bh), BOARD, CYAN, 30, extra="\\fad(120,80)")
        d.text(a + 0.35, b - 0.05, 840, y + bh / 2, "\\N".join(esc(x) for x in lines), font="Lato Semibold",
               size=40, raw=True, extra="\\fad(120,80)")
        ctx.sfx.append((a + 1.15, "ding"))


def draw_phone(ctx, d: Draw, st: Stings, rnd, t0, secs, shots):
    end = t0 + secs
    d.beams(t0, end, (CYAN, CYAN, PINK, CYAN))
    d.kicker(t0 + 0.15, end - 0.1, rnd.get("label", "PHONE A FRIEND"))
    lsec = float(rnd.get("line_seconds", 2.3))
    nl = len(rnd["lines"])
    fix_at = t0 + nl * lsec
    d.text(t0 + 0.3, fix_at, 330, 790, "CALLING", font="Fira Mono", size=30, color=YELLOW,
           extra="\\fad(150,100)\\t(0,600,\\alpha&H60&)\\t(600,1200,\\alpha&H00&)\\t(1200,1800,\\alpha&H60&)"
                 "\\t(1800,2400,\\alpha&H00&)")
    d.text(t0 + 0.3, end - 0.1, 330, 850, rnd.get("friend", ""), font="Lato Black", size=40,
           extra="\\fad(150,150)")
    for k, (tm, line) in enumerate(rnd["lines"]):
        a = t0 + k * lsec
        d.bubble(a + 0.1, a + lsec - 0.05, f"YOU · {tm}", line, x=760, y=300, width=40)
        ctx.sfx.append((a + 0.1, "pop"))
        # The call drops: a red stamp that jitters, the wrong buzzer.
        jit = "".join(f"\\t({ms(i * 0.06)},{ms(i * 0.06 + 0.06)},\\frz{(-4 if i % 2 else 4)})" for i in range(8))
        d.text(a + 1.25, a + lsec - 0.05, 760, 640, "CALL DROPPED", font=d.head, size=78, color=RED, an=4,
               extra=f"\\bord5\\3c{c(INKC)}\\org(980,640){jit}\\fad(0,80)", layer=7)
        ctx.sfx.append((a + 1.25, st.buzzer, 0.85))
    tm, line = rnd["fixed"]
    d.bubble(fix_at + 0.1, end - 0.1, f"YOU · {tm}", line, x=760, y=300, width=40)
    d.text(fix_at + 0.8, end - 0.1, 760, 760, "CONNECTED", font=d.head, size=90, color=GREEN, an=4,
           extra=f"\\bord6\\blur4\\3c{c(INKC)}\\fad(100,150)", layer=7)
    d.sub.typed(fix_at + 1.2, end - 0.1, "Caption", d.t("The friend never answered. The quizmaster fixed it."),
                pre="{\\fad(0,150)}")
    ctx.sfx.append((fix_at + 0.8, st.tada, 0.9))


def draw_cheque(ctx, d: Draw, st: Stings, rnd, t0, secs, shots):
    j = ctx.j
    end = t0 + secs
    d.beams(t0, end, (GOLD, GOLD, PINK, GOLD))
    d.kicker(t0 + 0.15, end - 0.1, "THE PRIZE")
    tok = (j.get("tokens") or {}).get("total", {}).get("total", 0)
    co2 = ((j.get("tokens") or {}).get("co2") or {})
    kg = co2.get("total", {}).get("kg", {})
    cmp_ = co2.get("comparison") or {}
    bananas = round(cmp_.get("value", 0)) if cmp_.get("key") == "banana" else None
    rot = "\\org(960,560)\\frz2"
    a = t0 + 0.3
    d.shape(a, end - 0.1, rect(250, 250, 1420, 640), "F7F0DC", 0, extra=f"{rot}\\fad(200,200)", layer=2)
    d.shape(a, end - 0.1, rect(270, 270, 1380, 600), "F7F0DC", 0, line=GOLD, bord=3,
            extra=f"{rot}\\fad(200,200)\\1a&HFF&", layer=3)
    ink = "2B2140"
    d.text(a, end - 0.1, 320, 330, "OCW BANK OF TOKENS", font=d.head, size=48, color=VIOLET, an=7,
           extra=f"{rot}\\fad(200,200)")
    d.text(a, end - 0.1, 1600, 330, f"DAY {ctx.num} · {dt.date.fromisoformat(ctx.day).strftime('%d.%m.%Y')}",
           font="Fira Mono", size=28, color=ink, an=9, extra=f"{rot}\\fad(200,200)")
    d.text(a, end - 0.1, 320, 430, "PAY TO THE ORDER OF  OPEN CYCLING WORLD", font="Fira Mono", size=32,
           color=ink, an=7, extra=f"{rot}\\fad(200,200)")
    # The tokens count up.
    mt = round(tok / 1e6)
    steps = 20
    for k in range(steps):
        v = round(mt * ((k + 1) / steps) ** 0.6)
        d.text(a + 0.6 + k * 0.05, a + 0.6 + (k + 1) * 0.05, 320, 520, f"{num_fmt(v)} MILLION TOKENS",
               font="Lato Black", size=64, color=PINK, an=7, extra=rot)
        if k % 3 == 0:
            ctx.sfx.append((a + 0.6 + k * 0.05, "tick"))
    d.text(a + 0.6 + steps * 0.05, end - 0.1, 320, 520, f"{num_fmt(mt)} MILLION TOKENS", font="Lato Black",
           size=64, color=PINK, an=7, extra=f"{rot}\\fad(0,200)")
    if kg:
        d.text(a + 1.8, end - 0.1, 320, 620,
               f"≈ {kg['central']:.0f} KG CO2e  ({kg['low']:.1f} – {kg['high']:.0f})", font="Fira Mono",
               size=34, color=ink, an=7, extra=f"{rot}\\fad(200,200)")
    if bananas:
        d.text(a + 2.6, end - 0.1, 320, 700, f"THE PRIZE: {bananas}", font=d.head, size=96, color=ink,
               an=7, extra=f"{rot}\\fad(100,200)\\fscx60\\fscy60\\t(0,250,\\fscx100\\fscy100)")
        ctx.emoji.append(E.Overlay("🍌", 1020, 790, 150, a + 2.7, end - 0.1, fade_in=0.05, fade_out=0.2,
                                   pop=0.25))
        d.text(a + 3.2, end - 0.1, 1600, 820, mask(cmp_.get("text", ""), day=ctx.day), font="Lato Semibold",
               size=30, color=ink, an=3, extra=f"{rot}\\fad(200,200)\\i1")
        ctx.sfx.append((a + 2.6, st.tada, 0.9))
    d.text(a + 4.0, end - 0.1, 1600, 760, "signed: the quizmaster", font="Lato Semibold", size=34,
           color=VIOLET, an=3, extra=f"{rot}\\fad(200,200)\\i1")


def draw_credits(ctx, d: Draw, st: Stings, rnd, t0, secs, shots):
    j, sc = ctx.j, ctx.sc
    end = t0 + secs
    d.beams(t0, end)
    d.kicker(t0 + 0.15, end - 0.1, rnd.get("label", "TONIGHT'S WINNERS"))
    roll_s = secs - 4.0
    head = (f"{len(j['commits'])} COMMITS · {j['merges']} MERGES · {j['images'] + j['videos']} PICTURES & VIDEOS"
            f" · {(j.get('builds') or {}).get('runs', 0)} BUILD RUNS")
    lines = [("stat", head), ("gap", "")] + [("w", w_) for w_ in rnd.get("winners", [])]
    step = 66
    span = 1080 + len(lines) * step
    for k, (kind, text) in enumerate(lines):
        if kind == "gap":
            continue
        y0 = 1120 + k * step
        y1 = y0 - span
        mv = f"\\move(960,{y0},960,{y1},0,{ms(roll_s)})\\fad(0,300)"
        t_end = t0 + roll_s * min(1.0, (y0 - 150) / span)  # gone before it reaches the kicker's line
        if kind == "stat":
            d.text(t0, t_end, 960, 0, text, font="Fira Mono", size=32, color=YELLOW,
                   extra=f"{mv}\\an5", layer=5)
        else:
            d.text(t0, t_end, 960, 0, text, font="Lato Semibold", size=42,
                   extra=f"{mv}\\an5", layer=5)
    # The roll passes the top: a fade band under the kicker.
    a = t0 + roll_s
    ctx.sfx.append((a, "ding"))
    d.text(a, end - 0.1, 960, 300, f"DAY {ctx.num} · {dt.date.fromisoformat(ctx.day).strftime('%d.%m.%Y')} · "
                                   "OPEN CYCLING WORLD", font="Fira Mono", size=34, extra="\\fad(300,300)")
    d.sub.typed(a + 0.3, end - 0.1, "Outro", d.t(sc.get("outro", "")), pre="{\\pos(960,520)\\fad(0,300)}")
    if sc.get("teaser"):
        d.text(a + 1.6, end - 0.05, 960, 760, sc["teaser"], font="Fira Mono", size=40, color=YELLOW,
               extra="\\fad(300,300)")
    ctx.emoji.append(E.Overlay("🏆", 960, 900, 140, a + 0.4, end - 0.05, fade_in=0.1, fade_out=0.3, pop=0.3))
