"""Concept "Dear Diary, I am a junction" (ART-PROJECT 4.2; day 27, variant A).

Punta de La Carretera – a junction in Tenerife that the road-rule runs
photographed again and again from the same camera – tells its own day in
the first person. No title card: a cold open on the 08:02 top view, the
night's work in a thought bubble, the counts stamped onto the picture, the
prompt that came from its picture, flickers between the identical frames of
08:02, 15:35 and 19:32 (the ground snaps level), its neighbours as tiles,
the kiosk's lost trainer as a chat over a single dub bass note, and the four
tiles sliding into one outline; an end card with bananas for the CO2.

Everything the script says lives in days/DAY-a.toml (tables `punta`, `cold`,
`dream`, `count`, `look`, `go`, `kerbs`, `kiosk`, `outline`, `end`); this
module lays it out. The emoji face stays on the white roof at `punta.face`,
the part of the picture that does not change between the runs.
"""

from __future__ import annotations

import math
import random

from .. import emoji as E
from .. import render as R
from ..core import ffmpeg, FPS, H, RATE, W
from ..mask import mask
from ..music import Music, hz
from ..subtitles import esc, prompt_lines

PINK_ASS = "&H7214FF&"  # FF1472 as ASS BGR
TILE_W, TILE_H, GAP = 640, 360, 50
BLOCK_CX, BLOCK_CY = 960, 560


# ------------------------------------------------------------------ pure


def flicker_plan(at: float, lead: float, flick: float, total: float, beat: float,
                 pattern: list[float]) -> list[tuple[int, float, float]]:
    """A two-picture flicker that starts on picture 0 and ends on picture 1:
    (picture, start, seconds) relative to the shot. Picture 0 holds `lead` s
    (to the next beat of the video's grid), then the pictures swap on the
    beat grid of the finished video (`at`: the shot's start in it) with
    `pattern` beats per picture (the last value repeats) for about `flick` s;
    the last picture (always 1) holds to `total`."""
    t0, end = at + lead, at + lead + flick
    swaps, k = [], 0
    cur = math.ceil(t0 / beat - 1e-6) * beat
    while cur < end - 1e-6 and cur - at < total - 0.2:
        swaps.append(cur - at)
        cur += pattern[min(k, len(pattern) - 1)] * beat
        k += 1
    if len(swaps) % 2 == 0 and swaps:
        swaps.pop()  # end on picture 1
    if not swaps:
        swaps = [min(lead, total / 2)]
    out, prev = [], 0.0
    for i, s in enumerate(swaps):
        out.append((i % 2, prev, s - prev))
        prev = s
    out.append((len(swaps) % 2, prev, total - prev))
    return out


def grid_positions(gap: float) -> list[tuple[float, float]]:
    """The top-left corners of the 2 x 2 tiles around the block's centre."""
    bw, bh = 2 * TILE_W + gap, 2 * TILE_H + gap
    x0, y0 = BLOCK_CX - bw / 2, BLOCK_CY - bh / 2
    return [(x0, y0), (x0 + TILE_W + gap, y0), (x0, y0 + TILE_H + gap), (x0 + TILE_W + gap, y0 + TILE_H + gap)]


def circle(cx: float, cy: float, rx: float, ry: float | None = None) -> str:
    """An ASS drawing of an ellipse (four Bézier quarters)."""
    ry = rx if ry is None else ry
    k = 0.5523
    return (f"m {cx + rx:.0f} {cy:.0f} b {cx + rx:.0f} {cy + ry * k:.0f} {cx + rx * k:.0f} {cy + ry:.0f} "
            f"{cx:.0f} {cy + ry:.0f} b {cx - rx * k:.0f} {cy + ry:.0f} {cx - rx:.0f} {cy + ry * k:.0f} "
            f"{cx - rx:.0f} {cy:.0f} b {cx - rx:.0f} {cy - ry * k:.0f} {cx - rx * k:.0f} {cy - ry:.0f} "
            f"{cx:.0f} {cy - ry:.0f} b {cx + rx * k:.0f} {cy - ry:.0f} {cx + rx:.0f} {cy - ry * k:.0f} "
            f"{cx + rx:.0f} {cy:.0f}")


def echo(samples: list[float], delay: float, feedback: float, repeats: int) -> list[float]:
    """A dub delay: the sound and `repeats` echoes, `delay` s apart, each
    `feedback` times the one before."""
    d = round(delay * RATE)
    out = [0.0] * (len(samples) + d * repeats)
    g = 1.0
    for r in range(repeats + 1):
        for i, v in enumerate(samples):
            out[r * d + i] += v * g
        g *= feedback
    return out


def thump(seconds: float = 0.35) -> list[float]:
    """A stamp: a low sine knock with a short noise click."""
    rng = random.Random(27)
    n = round(seconds * RATE)
    return [0.8 * math.sin(2 * math.pi * 62 * i / RATE) * math.exp(-i / RATE * 14)
            + 0.25 * rng.uniform(-1, 1) * math.exp(-i / RATE * 90) for i in range(n)]


def bass_note(seconds: float, freq: float, beat: float) -> list[float]:
    """The kiosk's single bass note: struck once a bar, long decay, a dub
    echo a dotted eighth later; no drums."""
    bar = 4 * beat
    hit_n = round(min(bar, seconds) * RATE)
    hit = [(math.sin(2 * math.pi * freq * i / RATE) + 0.3 * math.sin(4 * math.pi * freq * i / RATE))
           * math.exp(-i / RATE * 1.6) * min(1.0, i / (0.02 * RATE)) for i in range(hit_n)]
    hit = echo(hit, 0.75 * beat, 0.4, 2)
    n = round(seconds * RATE)
    out = [0.0] * n
    t = 0.0
    while t < seconds:
        s = round(t * RATE)
        for i, v in enumerate(hit):
            if s + i < n:
                out[s + i] += v * 0.32
        t += bar
    return out


# ------------------------------------------------------------------ frames


def _still(ctx, name: str):
    return R.norm_still(R.media_path(ctx.day, name), ctx.day)


def _hold(ctx, items: list, out, zoom: float = 0.0):
    """Stills one after another without a transition: [(still, seconds)]."""
    total = sum(d for _, d in items)
    n = max(1, round(total * FPS))
    lst = out.with_suffix(".txt")
    lst.write_text("".join(f"file '{p}'\nduration {d:.4f}\n" for p, d in items) + f"file '{items[-1][0]}'\n")
    vf = f"fps={FPS},setsar=1,format=yuv420p"
    if zoom:
        vf = (f"fps={FPS},scale={W * 2}:{H * 2},zoompan=z='1+{zoom}*on/{n}':x='(iw-iw/zoom)/2':"
              f"y='(ih-ih/zoom)/2':d=1:s={W}x{H}:fps={FPS},setsar=1,format=yuv420p")
    ffmpeg("-f", "concat", "-safe", "0", "-i", lst, "-vf", vf, "-frames:v", str(n), *R.ENC, out)


def _dark(ctx, still, name: str, bright: float = -0.33, sat: float = 0.45):
    """A darkened, cooler copy of a still (night; the end card's ground)."""
    out = ctx.work / f"{name}.jpg"
    ffmpeg("-i", still, "-vf", f"eq=brightness={bright}:saturation={sat},colorbalance=bs=0.18:bm=0.08",
           "-q:v", "3", out)
    return out


def _dream(ctx, bg, inner, seconds: float, out, box: tuple, delay: float):
    """The night inside a thought bubble: `inner` (a 1920x1080 video) scaled
    into the ellipse `box` = (x, y, w, h) over the darkened still `bg`,
    from `delay` s on."""
    x, y, w, h = box
    mask_f = ctx.work / "bubble-mask.png"
    ffmpeg("-f", "lavfi", "-i", f"color=c=black:s={w}x{h}", "-vf",
           f"format=gray,geq=lum='255*clip((1-pow((X-{w / 2})/{w / 2},2)-pow((Y-{h / 2})/{h / 2},2))*40,0,1)'",
           "-frames:v", "1", mask_f)
    n = max(1, round(seconds * FPS))
    ffmpeg("-loop", "1", "-i", bg, "-i", inner, "-loop", "1", "-i", mask_f, "-filter_complex",
           f"[1:v]scale={w}:{h},setpts=PTS+{delay}/TB,format=rgba[in];[2:v]format=gray,scale={w}:{h}[m];"
           f"[in][m]alphamerge,fade=t=in:st={delay}:d=0.6:alpha=1[im];"
           f"[0:v]fps={FPS},setsar=1[b];[b][im]overlay={x}:{y}:eof_action=pass:enable='gte(t,{delay})',"
           f"format=yuv420p[v]", "-map", "[v]", "-frames:v", str(n), *R.ENC, out)


def _grid(ctx, tiles: list, seconds: float, out, appear: list[float], merge: tuple | None = None):
    """The tiles 2 x 2 on a dark ground, each from its `appear` time; with
    `merge` = (start, end) they slide together until the gaps close, then
    one outline goes round all four."""
    n = max(1, round(seconds * FPS))
    a = grid_positions(GAP)
    b = grid_positions(0)
    args = ["-f", "lavfi", "-i", f"color=c=0x14121E:s={W}x{H}:r={FPS}"]
    for t in tiles:
        args += ["-loop", "1", "-i", _still(ctx, t["file"])]
    filt = ["[0:v]vignette=PI/4,format=yuv420p[g0]"]
    prev = "[g0]"
    for i in range(len(tiles)):
        filt.append(f"[{i + 1}:v]scale={TILE_W}:{TILE_H},setsar=1,fps={FPS}[t{i}]")
        if merge:
            m0, m1 = merge
            p = f"(3*pow(clip((t-{m0})/{m1 - m0},0,1),2)-2*pow(clip((t-{m0})/{m1 - m0},0,1),3))"
            xe = f"{a[i][0]:.0f}+({b[i][0] - a[i][0]:.0f})*{p}"
            ye = f"{a[i][1]:.0f}+({b[i][1] - a[i][1]:.0f})*{p}"
        else:
            xe, ye = f"{a[i][0]:.0f}", f"{a[i][1]:.0f}"
        filt.append(f"{prev}[t{i}]overlay=x='{xe}':y='{ye}':eval=frame:enable='gte(t,{appear[i]:.2f})'[g{i + 1}]")
        prev = f"[g{i + 1}]"
    if merge:
        x0, y0 = b[0]
        filt.append(f"{prev}drawbox=x={x0 - 8:.0f}:y={y0 - 8:.0f}:w={2 * TILE_W + 16}:h={2 * TILE_H + 16}:"
                    f"color=0xFF1472:t=8:enable='gte(t,{merge[1]:.2f})'[g9]")
        prev = "[g9]"
    filt.append(f"{prev}format=yuv420p[v]")
    ffmpeg(*args, "-filter_complex", ";".join(filt), "-map", "[v]", "-frames:v", str(n), *R.ENC, out)


def _rain(ctx, bg, seconds: float, out, count: int = 18):
    """The end card's ground with bananas falling (the day's CO2 comparison)."""
    n = max(1, round(seconds * FPS))
    banana = E.png("🍌", 90)
    rng = random.Random(f"{ctx.day}-bananas")
    args = ["-loop", "1", "-i", bg, "-loop", "1", "-i", banana]
    filt = [f"[0:v]fps={FPS},setsar=1[b0]", f"[1:v]format=rgba,colorchannelmixer=aa=0.55,split={count}" + "".join(f"[n{i}]" for i in range(count))]
    prev = "[b0]"
    for i in range(count):
        x = rng.uniform(40, W - 150)
        ts = rng.uniform(0.6, seconds - 3.0)
        v = rng.uniform(200, 340)
        filt.append(f"[n{i}]rotate={rng.uniform(-0.6, 0.6):.2f}:c=none:ow=rotw(0.6):oh=roth(0.6)[r{i}]")
        filt.append(f"{prev}[r{i}]overlay=x={x:.0f}:y='-130+(t-{ts:.2f})*{v:.0f}':eval=frame:"
                    f"enable='between(t,{ts:.2f},{ts + (H + 260) / v:.2f})'[b{i + 1}]")
        prev = f"[b{i + 1}]"
    filt.append(f"{prev}format=yuv420p[v]")
    ffmpeg(*args, "-filter_complex", ";".join(filt), "-map", "[v]", "-frames:v", str(n), *R.ENC, out)


def _card(seconds: float, out):
    R.card(seconds, out, "14121E")


# ------------------------------------------------------------------ text


def _chapter(ctx, t: float, time: str, title: str, hold: float = 3.6):
    """The beat's time and title, top left (the buildings there never change)."""
    ctx.sub.add(t + 0.2, t + hold, "ChTime",
                f"{{\\an7\\move(-300,60,80,60,0,260)\\fad(0,250)}}{esc(mask(time))}")
    ctx.sub.add(t + 0.3, t + hold, "ChTitle",
                f"{{\\an7\\move(-1400,120,80,120,40,330)\\fad(0,250)}}{esc(mask(title))}")


def _caption(ctx, a: float, b: float, text: str):
    ctx.sub.typed(a, b, "Caption", esc(mask(text)), pre="{\\an2\\pos(960,1040)\\fad(0,200)}")


def _clock(ctx, a: float, b: float, text: str):
    ctx.sub.add(a, b, "ChTime", f"{{\\an9\\pos(1860,40)}}{esc(text)}")


def _prompt(ctx, a: float, b: float, when: str, text: str, y: int = 330, rise: bool = False,
            width: int = 52, x: int = 60):
    txt = prompt_lines(mask(text), width=width)
    if rise:
        ctx.sub.add(a, b, "PromptWho", f"{{\\an7\\move({x},1150,{x},{y},0,700)\\fad(0,200)}}YOU · {esc(when)}")
        ctx.sub.add(a, b, "Prompt", f"{{\\an7\\move({x},1200,{x},{y + 50},0,700)\\fad(0,200)}}{txt}")
    else:
        ctx.sub.add(a, b, "PromptWho", f"{{\\an7\\pos({x},{y})\\fad(120,200)}}YOU · {esc(when)}")
        ctx.sub.add(a, b, "Prompt", f"{{\\an7\\pos({x},{y + 50})\\fad(120,200)}}{txt}")
    ctx.sfx.append((a + (0.7 if rise else 0.0), "pop"))


def _face(ctx, ch: str, a: float, b: float, xy, size: int = 200, pop: bool = True):
    ctx.emoji.append(E.Overlay(ch, float(xy[0]), float(xy[1]), size, a, b, fade_in=0.12, fade_out=0.12,
                               pop=0.25 if pop else 0.0))


def _faces(ctx, seq: list, end: float, xy, size: int = 200):
    """A face that changes: [(char, from)], each until the next (or `end`)."""
    for i, (ch, a) in enumerate(seq):
        b = seq[i + 1][1] if i + 1 < len(seq) else end
        _face(ctx, ch, a, b, xy, size, pop=True)


# ------------------------------------------------------------------ render


BEATS = ["cold", "dream", "count", "look", "go", "kerbs", "kiosk", "outline", "end"]
SECTIONS = {"cold": "intro", "dream": "intro", "count": "drive", "end": "outro"}


def _length(sc: dict, name: str) -> float:
    t = sc[name]
    if name == "kiosk":
        return float(t["seconds"]) + float(t["after_seconds"])
    return float(t["seconds"])


def render(ctx):
    sc, day = ctx.sc, ctx.day
    P = sc["punta"]
    face = P["face"]
    beat = ctx.beat
    work = ctx.work
    files = {b: work / f"{i:02d}-{b}.mp4" for i, b in enumerate(BEATS)}
    for b in BEATS:
        ctx.segs.append((files[b], _length(sc, b), SECTIONS.get(b, "groove")))
    total = ctx.timeline()
    st = dict(zip(BEATS, ctx.starts))
    s0802, s1535, s1932 = _still(ctx, P["top_0802"]), _still(ctx, P["top_1535"]), _still(ctx, P["top_1932"])

    # 1. Cold open: the 08:02 top view, still; a face fades in on the roof.
    c = sc["cold"]
    _hold(ctx, [(s0802, c["seconds"])], files["cold"])
    t = st["cold"]
    _face(ctx, "😐", t + 1.2, t + c["seconds"] + 0.3, face, pop=False)
    ctx.sub.add(t + 0.6, t + c["seconds"] - 0.3, "Kicker", f"{{\\an7\\pos(80,70)\\fad(400,300)}}{esc(mask(c['label']))}")
    _caption(ctx, t + 2.2, t + c["seconds"] - 0.2, c["caption"])
    ctx.sfx.append((t + 1.2, "bell"))

    # 2. While I slept: the night in a thought bubble over a darkened Punta.
    d = sc["dream"]
    parts, at_inner = [], []
    for i, sh in enumerate(d["shots"]):
        o = work / f"dream-{i:02d}.mp4"
        secs = float(sh["seconds"])
        if "split" in sh:
            R.split(R.media_path(day, sh["split"][0]), R.media_path(day, sh["split"][1]), secs, o, day)
        else:
            src = R.media_path(day, sh["file"])
            if src.suffix.lower() in (".mp4", ".webm", ".mkv", ".mov"):
                R.clip(src, float(sh.get("start", 0)), secs, float(sh.get("speed", 1)), o)
            else:
                R.kenburns(src, secs, o, day)
        parts.append(o)
        at_inner.append(secs)
    inner = work / "dream-inner.mp4"
    R.concat(parts, inner)
    dark = _dark(ctx, s0802, "punta-night")
    delay = 1.6
    box = (640, 150, 1160, 652)  # x, y, w, h of the bubble
    _dream(ctx, dark, inner, d["seconds"], files["dream"], box, delay)
    t = st["dream"]
    _chapter(ctx, t, d["time"], d["title"], hold=delay + 1.6)
    _face(ctx, "😴", t + 0.1, t + d["seconds"] + 0.3, face, pop=False)
    bx, by, bw, bh = box
    ring = circle(bx + bw / 2, by + bh / 2, bw / 2 + 6, bh / 2 + 6)
    ctx.sub.add(t + delay, t + d["seconds"] - 0.1, "Title",
                f"{{\\an7\\pos(0,0)\\p1\\bord7\\shad0\\1a&HFF&\\3c&HFFFFFF&\\fad(500,200)}}{ring}{{\\p0}}")
    for k, (cx, cy, r) in enumerate([(372, 470, 14), (440, 420, 22), (530, 360, 32)]):
        ctx.sub.add(t + 0.5 + 0.35 * k, t + d["seconds"] - 0.1, "Title",
                    f"{{\\an7\\pos(0,0)\\p1\\bord0\\shad0\\1c&HFFFFFF&\\fad(200,200)}}{circle(cx, cy, r)}{{\\p0}}")
        ctx.sfx.append((t + 0.5 + 0.35 * k, "tick"))
    ti = t + delay
    for sh, secs in zip(d["shots"], at_inner):
        ctx.sub.add(ti + 0.15, ti + secs - 0.1, "ChTime",
                    f"{{\\an8\\pos({bx + bw / 2:.0f},{by - 62})\\fad(120,120)}}{esc(sh['time'])}")
        _caption(ctx, ti + 0.3, ti + secs - 0.1, sh["caption"])
        ti += secs

    # 3. They counted us: the counts stamp onto the picture.
    c = sc["count"]
    _hold(ctx, [(s0802, c["seconds"])], files["count"])
    t = st["count"]
    _chapter(ctx, t, c["time"], c["title"])
    ctx.sub.add(t + 1.0, t + c["seconds"] - 0.2, "Kicker",
                f"{{\\an9\\pos(1860,180)\\fad(200,200)}}{esc(mask(c['kicker']))}")
    stamp0 = math.ceil((t + 1.8) / beat) * beat
    stamp_t = []
    for k, (place, num) in enumerate(c["stamps"]):
        a = stamp0 + 2 * k * beat
        stamp_t.append(a)
        y = 290 + k * 145
        rot = (-7, 5, -4, 6)[k % 4]
        ctx.sub.add(a, t + c["seconds"] - 0.2, "Note",
                    f"{{\\an6\\pos(1840,{y})\\frz{rot}\\1c&HFFFFFF&\\3c&H3C14E6&\\fscx260\\fscy260\\alpha&H60&"
                    f"\\t(0,140,\\fscx100\\fscy100\\alpha&H00&)\\fad(0,200)}}{esc(mask(place))}  {esc(num)}")
        ctx.sfx.append((a + 0.1, echo(thump(), 0.75 * beat, 0.35, 2), 0.9))
    _faces(ctx, [("😳", t + 0.2), ("😬", stamp_t[2] + 0.15)], t + c["seconds"] + 0.3, face)
    _caption(ctx, stamp_t[-1] + 0.9, t + c["seconds"] - 0.2, c["caption"])

    # 4. They looked at me: the prompt rises over the rider's view.
    c = sc["look"]
    _hold(ctx, [(_still(ctx, P["rider_0802"]), c["seconds"])], files["look"], zoom=0.05)
    t = st["look"]
    _chapter(ctx, t, c["time"], c["title"], hold=3.0)
    _face(ctx, "🥹", t + 2.4, t + c["seconds"] + 0.3, (1680, 310), size=150)
    for k, (when, text) in enumerate(c["prompts"]):
        a = t + 0.8 + k * 2.6
        _prompt(ctx, a, t + c["seconds"] - 0.2, when, text, y=300 + k * 240, rise=True, width=46)
    _caption(ctx, t + 5.0, t + c["seconds"] - 0.2, c["caption"])

    # 5. w2c: go – the prompt on 08:02, then 08:02 / 15:35 in the same frame.
    c = sc["go"]
    t = st["go"]
    plan = flicker_plan(t, 3.4, 8.0, c["seconds"], beat, [2, 2, 1, 1, 1, 1, 0.5, 0.5, 0.5, 0.5, 0.5])
    _hold(ctx, [((s0802, s1535)[k], secs) for k, _, secs in plan], files["go"])
    _chapter(ctx, t, c["time"], c["title"], hold=3.2)
    _prompt(ctx, t + 0.6, t + 3.3, c["prompt"][0], c["prompt"][1], y=330, x=560)
    for k, a, secs in plan:
        _clock(ctx, t + a, t + a + secs, (c["before"], c["after"])[k])
        if a > 0:
            ctx.sfx.append((t + a, "tick", 0.7))
    last = plan[-1][1]
    _faces(ctx, [("😐", t), ("😬", t + plan[1][1]), ("😌", t + last + 0.1)], t + c["seconds"] + 0.3, face)
    _caption(ctx, t + last + 0.4, t + c["seconds"] - 0.2, c["caption"])

    # 6. Kerbs and slivers: 15:35 / 19:32, then the neighbours as tiles.
    c = sc["kerbs"]
    t = st["kerbs"]
    fl_s = 8.0
    plan = flicker_plan(t, 1.2, 5.0, fl_s, beat, [1, 1, 1, 0.5, 0.5, 0.5, 0.5])
    p1 = work / "kerbs-flicker.mp4"
    _hold(ctx, [((s1535, s1932)[k], secs) for k, _, secs in plan], p1)
    p2 = work / "kerbs-friends.mp4"
    grid_s = c["seconds"] - fl_s
    appear = [0.0, 1.2, 1.2 + beat * 2, 1.2 + beat * 4]
    _grid(ctx, c["tiles"], grid_s, p2, appear)
    R.concat([p1, p2], files["kerbs"])
    _chapter(ctx, t, c["time"], c["title"], hold=3.0)
    for k, a, secs in plan:
        _clock(ctx, t + a, t + a + secs, (c["before"], c["after"])[k])
        if a > 0:
            ctx.sfx.append((t + a, "tick", 0.7))
    _faces(ctx, [("😌", t), ("😎", t + plan[-1][1] + 0.1)], t + fl_s, face)
    _caption(ctx, t + 1.0, t + fl_s - 0.1, c["caption"])
    g0 = t + fl_s
    pos = grid_positions(GAP)
    corners = [(pos[0][0], pos[0][1]), (pos[1][0] + TILE_W, pos[1][1]),
               (pos[2][0], pos[2][1] + TILE_H), (pos[3][0] + TILE_W, pos[3][1] + TILE_H)]
    for i, tile in enumerate(c["tiles"]):
        x, y = pos[i]
        a = g0 + appear[i]
        ctx.sub.add(a + 0.1, g0 + grid_s - 0.1, "Note",
                    f"{{\\an7\\pos({x + 16:.0f},{y + 14:.0f})\\fs34\\fad(150,150)}}{esc(mask(tile['name']))}")
        _face(ctx, tile["face"], a + 0.2, g0 + grid_s + 0.3, corners[i], size=120)
        ctx.sfx.append((a + 0.2, "pop"))
    _caption(ctx, g0 + appear[-1] + 0.4, g0 + grid_s - 0.1, c["friends_caption"])

    # 7. Far away, a trainer stops listening: the chat; a single bass note.
    c = sc["kiosk"]
    t = st["kiosk"]
    k1, k2 = work / "kiosk-1.mp4", work / "kiosk-2.mp4"
    _card(c["seconds"], k1)
    _card(c["after_seconds"], k2)
    R.concat([k1, k2], files["kiosk"])
    ctx.sub.add(t + 0.2, t + c["seconds"] - 0.2, "Kicker",
                f"{{\\an9\\pos(1860,40)\\fad(300,200)}}{esc(mask(c['title'].upper()))}")
    lines = [["YOU", text, em] for _, text, em in c["chat"]]
    for b, (when, _, _) in zip(R.chat_layout(lines, c["seconds"] - 1.0, t + 0.3), c["chat"]):
        end = t + c["seconds"] - 0.15
        ctx.sub.add(b["t"], end, "PromptWho", f"{{\\an7\\pos(60,{b['y']})\\fad(80,150)}}YOU · {esc(when)}")
        ctx.sub.add(b["t"], end, "Prompt", f"{{\\an7\\pos(60,{b['text_y']})\\fad(80,150)}}{b['text']}")
        ctx.sfx.append((b["t"], "pop"))
        ctx.emoji.append(E.Overlay(b["emoji"], b["x_emoji"], b["y_emoji"], 100, b["t"] + 0.1, end,
                                   fade_out=0.15, pop=0.2))
    _caption(ctx, t + c["seconds"] - 4.2, t + c["seconds"] - 0.2, c["caption"])
    ka = t + c["seconds"]
    when, text = c["after"]
    _prompt(ctx, ka + 0.4, ka + c["after_seconds"] - 0.2, when, text, y=420, width=46)
    after_w = R.chat_layout([["YOU", text]], 1.0)[0]
    ex = after_w["x_emoji"]
    _face(ctx, "🔁", ka + 0.9, ka + c["after_seconds"], (ex, 520), size=110)
    _face(ctx, "✅", ka + 1.6, ka + c["after_seconds"], (ex + 130, 520), size=110)
    ctx.sfx.append((ka + 1.6, "ding"))
    ctx.kiosk_quiet = (t + 0.4, ka + 0.2)
    ctx.intro_lift = (0.0, st["count"] - 0.5, 3.6)

    # 8. One outline per place: the tiles slide together; the end card.
    c = sc["outline"]
    t = st["outline"]
    m0, m1 = 4.6, 7.4
    _grid(ctx, sc["kerbs"]["tiles"], c["seconds"], files["outline"], [0, 0, 0, 0], merge=(m0, m1))
    _prompt(ctx, t + 0.4, t + m0 + 0.6, c["prompt"][0], c["prompt"][1], y=20, width=80)
    ctx.sub.add(t + 0.3, t + 3.6, "ChTime", f"{{\\an3\\pos(1860,1040)\\fad(200,200)}}{esc(c['time'])}  ·  "
                f"{esc(mask(c['title'].upper()))}")
    for i, tile in enumerate(sc["kerbs"]["tiles"]):
        _face(ctx, tile["face"], t, t + m0 + 0.4, corners[i], size=120, pop=False)
    ctx.sfx.append((t + m0, "whoosh", 0.6))
    _face(ctx, "🫂", t + m1, t + c["seconds"] + 0.3, (BLOCK_CX, BLOCK_CY), size=260)
    ctx.sfx.append((t + m1, "ding"))
    _caption(ctx, t + m1 + 0.4, t + c["seconds"] - 0.2, c["caption"])

    c = sc["end"]
    t = st["end"]
    _rain(ctx, _dark(ctx, s1932, "punta-end", bright=-0.42, sat=0.4), c["seconds"], files["end"])
    R.end_card_text(ctx, t, c["seconds"])
    _face(ctx, "😌", t + 0.6, t + c["seconds"], (150, 160), size=150)

    for b in BEATS[1:]:
        ctx.sfx.append((st[b] - ctx.xf / 2, "whoosh", 0.35))
    _burn(ctx)
    return R.assemble(ctx, total)


def split_overlays(overlays: list, starts: list[float], lengths: list[float]) -> list[list]:
    """The emoji per segment, in the segment's own times (clipped to it): a
    shot is burnt with its few emoji instead of the whole video with all of
    them (one graph with every emoji held tens of GB of looped frames)."""
    per = [[] for _ in starts]
    for o in overlays:
        i = max(k for k, s in enumerate(starts) if s <= o.start + 1e-6) if o.start >= starts[0] else 0
        a = max(0.0, o.start - starts[i])
        b = min(lengths[i], o.end - starts[i])
        if b - a < 0.05:
            continue
        per[i].append(E.Overlay(o.emoji, o.x, o.y, o.size, a, b, fade_in=o.fade_in,
                                fade_out=min(o.fade_out, b - a), pop=o.pop, pop_from=o.pop_from))
    return per


def _burn(ctx):
    per = split_overlays(ctx.emoji, ctx.starts, [d for _, d, _ in ctx.segs])
    for i, ovs in enumerate(per):
        if not ovs:
            continue
        src, d, sec = ctx.segs[i]
        out = src.with_name(src.stem + "-emoji.mp4")
        E.apply(src, ovs, out)
        ctx.segs[i] = (out, d, sec)
    ctx.emoji = []


def music(ctx, total: float, sections: list) -> list[float]:
    """Dub (the day's band in style `dub`), thinned to a single bass note
    with an echo while the trainer does not listen; the band returns at
    22:51."""
    sc = ctx.sc
    band = Music(bpm=ctx.bpm, key=sc.get("key", "G"), seed=ctx.num, style="dub", mode=sc.get("mode"))
    out = band.render(total, sections, ctx.duck)
    lift = getattr(ctx, "intro_lift", None)
    if lift:  # the intro pads come out about 13 dB under the band: lift them
        a, b, g = lift
        for i in range(0, min(len(out), round((b + 1.0) * RATE))):
            s = i / RATE
            k = g if s <= b else g + (1 - g) * (s - b)
            out[i] *= k
    quiet = getattr(ctx, "kiosk_quiet", None)
    if not quiet:
        return out
    a, b = quiet
    fade = 0.9
    ia, ib = round(a * RATE), round(b * RATE)
    for i in range(max(0, ia - round(fade * RATE)), min(len(out), ib + round(fade * RATE))):
        s = i / RATE
        if s < a:
            g = (a - s) / fade
        elif s > b:
            g = (s - b) / fade
        else:
            g = 0.0
        out[i] *= max(0.0, min(1.0, g))
    note = bass_note(b - a + 0.6, hz(band.root - 24), ctx.beat)
    fo = round(0.6 * RATE)
    for i, v in enumerate(note):
        j = ia + i
        if j >= len(out):
            break
        tail = min(1.0, (len(note) - i) / fo)
        out[j] += v * tail
    return out
