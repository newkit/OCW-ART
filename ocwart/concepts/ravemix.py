"""Concept "Punta's Big Night" (ART-PROJECT 4.2; day 27, variant D): the mix
of the three day-27 variants, faster than each of them.

The backbone is variant C (diffrave): its acid track at 128 bpm, the
sequencer of the day's runs (a lane per machine), the glitch hits of failed
runs, the janitor drops and the flip-book of the identical-frame junction
pictures. Woven in: Punta de La Carretera (variant A, junction_diary) sleeps
and dreams through the night in a thought bubble, wakes up at 08:02 and plays
"Who Wants to Be a Junction?" (variant B, quiz) as the contestant – the
quizmaster's real replies lock the answers in, on the drops. It ends with the
four junctions sliding into one outline and 🫂.

One bar grid (4/4, the script's bpm) in SECTIONS; the sequencer sections
(SEQS) each play a window of the day (`[mix] seq`), the day time between
them maps across the other sections (nothing of it is drawn or heard there).
Glitch flashes only in the rave sections and at the glitch cut into each
dream, capped at diffrave.FLASH_MAX per second; the right answer blinks one
colour per half beat.

Everything reuses the three modules: the plan's parsing, lanes, drops,
glitch filter, encoder and the 303 come from diffrave; the bubble, the night
still, faces and captions from junction_diary; the boards, bubbles,
stingers, cheque and speed round from quiz. Emoji are burnt per segment in
passes of at most diffrave.EMOJI_PASS overlays (one graph with every looped
emoji once needed 11 GB).
"""

from __future__ import annotations

import dataclasses
import datetime as dt
import fnmatch
import math
from array import array
from dataclasses import dataclass, field
from pathlib import Path

from .. import core as C
from .. import emoji as E
from .. import render as R
from ..core import FPS, H, PINK, RATE, W, ffmpeg, log
from ..mask import mask
from ..music import BASS as M_BASS
from ..music import DRUMS as M_DRUMS
from ..subtitles import esc, num_fmt
from . import diffrave as D
from . import junction_diary as J
from . import quiz as Q

# ----------------------------------------------------------------- layout

SECTIONS = [("intro", 2), ("seq1", 2), ("dream1", 4), ("seq2", 2), ("dream2", 2), ("wake", 2),
            ("studio", 2), ("q1", 4), ("rev1", 2), ("seq3", 2), ("q2", 4), ("rev2", 2),
            ("flip", 4), ("answer", 2), ("speed", 5), ("seq4", 2), ("phone", 5), ("jackpot", 5),
            ("cheque", 3), ("finale", 4), ("end", 3)]
SEQS = ("seq1", "seq2", "seq3", "seq4")
DREAMS = ("dream1", "dream2")
# The segments (files) in order: their first and last section.
SEGMENTS = [("intro", "seq1"), ("dream1", "dream1"), ("seq2", "seq2"), ("dream2", "dream2"),
            ("wake", "wake"), ("studio", "studio"), ("q1", "q1"), ("rev1", "rev1"), ("seq3", "seq3"),
            ("q2", "q2"), ("rev2", "rev2"), ("flip", "flip"), ("answer", "answer"), ("speed", "speed"),
            ("seq4", "seq4"), ("phone", "phone"), ("jackpot", "jackpot"), ("cheque", "cheque"),
            ("finale", "end")]
# Board timings in beats within the section: options, proposal, joker, lock, right
# (lock and right on a downbeat: the lock-in lands on a drop).
BOARD_BEATS = {"options": [2, 3, 4], "proposal": 5, "strike": 6, "asked_end": 6.8, "lock": 8, "right": 12}
JACKPOT_BEATS = {"lock": 12, "right": 14}
LOCK_BAR = {"q1": 2, "q2": 2, "jackpot": 3}   # the bar of the lock-in (music: the drop)
DREAM_SHOT_BEATS = 6
CAM = (1380, 120, 480, 270)    # Punta's contestant cam on the boards: x, y, w, h
BIG_CAM = (576, 290, 768, 432)  # and in the studio
BOX = (640, 150, 1160, 652)     # the thought bubble (as variant A)


def cam_face(sc: dict, cam: tuple) -> tuple[float, float]:
    """Punta's face (the white roof, `punta.face` in the frame) inside a cam."""
    fx, fy = sc["punta"]["face"]
    x, y, w, _h = cam
    k = w / W
    return x + fx * k, y + fy * k


# ------------------------------------------------------------------- plan


@dataclass
class MixPlan(D.Plan):
    """diffrave's plan on the mix's grid: glitches and janitor drops only in
    the rave sections; the glitch cuts into the dreams are flashes too."""
    glitch_in: list = field(default_factory=list)

    def in_seq(self, t: float) -> bool:
        return self.section_at(t) in SEQS

    def glitch_bars(self):
        out: dict[int, list] = {}
        for r in self.runs:
            if r.failed and self.in_seq(r.vt):
                out.setdefault(int(r.vt / self.bar + 1e-9), []).append(r)
        return sorted(out.items())

    def janitor_bars(self):
        return [x for x in super().janitor_bars() if self.in_seq(x[0] * self.bar)]

    def flashes(self) -> list[float]:
        ts_ = list(self.glitch_in)
        for b, _ in self.glitch_bars():
            ts_ += [b * self.bar, b * self.bar + 2 * self.beat]
        return D.cap_flashes(ts_)

    def beats(self, name: str, k: float) -> float:
        """The video time of beat k of a section."""
        return self.sec(name)[0] + k * self.beat


def make_plan(day: str, sc: dict, j: dict, runs: list[dict]) -> MixPlan:
    """The mix's plan: diffrave parses the day (runs, commits, prompts,
    janitor, chat, counts), then everything is mapped onto the mix's grid."""
    base = D.make_plan(day, sc, j, runs)
    bpm = base.bpm
    secs, b = [], 0
    for name, nb in SECTIONS:
        nb = int(sc.get("mix", {}).get("bars", {}).get(name, nb))
        secs.append((name, b, nb))
        b += nb
    bar = 240.0 / bpm
    S = {n: (b0 * bar, (b0 + nb) * bar) for n, b0, nb in secs}
    seq = sc["mix"]["seq"]
    knots = []
    for name in SEQS:
        d0, d1 = (D.hms(x) for x in seq[name])
        knots += [(d0, S[name][0]), (d1, S[name][1])]
    d = sc["diffrave"]
    knots += [(D.hms(d["return_at"]), S["phone"][1]), (D.hms(d["finale_at"]), S["jackpot"][0]),
              (86400, S["end"][1])]
    knots = sorted(set(knots), key=lambda k: (k[1], k[0]))
    plan = MixPlan(bpm=bpm, sections=secs, knots=knots, counts=dict(base.counts),
                   glitch_in=[S[n][0] for n in DREAMS])
    for r in base.runs:
        plan.runs.append(dataclasses.replace(r, vt=plan.vt(r.start), vt_end=plan.vt(min(86399, r.start + r.seconds))))
    plan.commits = [(s, plan.vt(s), sha, subj) for s, _, sha, subj in base.commits]
    plan.prompts = [(s, plan.vt(s), txt) for s, _, txt in base.prompts]
    plan.janitor = [(s, plan.vt(s), m, gb) for s, _, m, gb in base.janitor]
    plan.chat = [(plan.vt(s), s, txt, em) for _, s, txt, em in base.chat]
    return plan


# -------------------------------------------------------------- helpers


def span(plan: MixPlan, first: str, last: str) -> tuple[float, float, int]:
    """A segment's start and end (video s) and its frames (cut on whole
    frames from the video's start, so the segments add up exactly)."""
    a, b = plan.sec(first)[0], plan.sec(last)[1]
    return a, b, round(b * FPS) - round(a * FPS)


def overlays_per_segment(overlays: list, starts: list[float], lengths: list[float]) -> list[list]:
    """The emoji per segment, in the segment's own times: an overlay that
    spans a cut is split into both segments."""
    per = [[] for _ in starts]
    for o in overlays:
        for i, (s, n) in enumerate(zip(starts, lengths)):
            a, b = max(o.start, s) - s, min(o.end, s + n) - s
            if b - a < 0.04:
                continue
            first = o.start >= s - 1e-6
            per[i].append(E.Overlay(o.emoji, o.x, o.y, o.size, a, b,
                                    fade_in=o.fade_in if first else 0.0,
                                    fade_out=min(o.fade_out, b - a) if o.end <= s + n + 1e-6 else 0.0,
                                    pop=o.pop if first else 0.0, pop_from=o.pop_from))
    return per


def burn_all(ctx):
    """Every emoji of ctx.emoji burnt into its segment, at most
    diffrave.EMOJI_PASS overlays per ffmpeg pass; the few that must be
    above a text-layer box (ctx.top_emoji: the cheque's 🍌, the speed
    round's ✅ under its dimming) stay for the final encode."""
    per = overlays_per_segment(ctx.emoji, ctx.starts, [d for _, d, _ in ctx.segs])
    for i, ovs in enumerate(per):
        if not ovs:
            continue
        src, d, sec = ctx.segs[i]
        out = src.with_name(src.stem + "-emoji.mp4")
        D.burn_chunks(src, ovs, out)
        ctx.segs[i] = (out, d, sec)
    ctx.emoji = list(getattr(ctx, "top_emoji", []))


def emo(ctx, ch, x, y, size, a, b, fade_in=0.08, fade_out=0.12, pop=0.18, top=False):
    """An emoji at video times; `top`: above the text layer (see burn_all)."""
    if b - a > 0.05:
        (ctx.top_emoji if top else ctx.emoji).append(E.Overlay(ch, float(x), float(y), int(size), a, b, fade_in=fade_in,
                                   fade_out=min(fade_out, (b - a) / 2), pop=pop))


def caption(ctx, a, b, text, cps=70):
    ctx.sub.typed(a, b, "Caption", esc(mask(text, day=ctx.day)), pre="{\\an2\\pos(960,1040)\\fad(0,150)}",
                  cps=cps)


def glitch_post(plan: MixPlan, a: float, b: float, first_beat: bool) -> str:
    """The glitch of a non-rave segment: RGB split on its first beat (the
    glitch cut into a dream) and the capped noise flashes in its window."""
    out = []
    if first_beat:
        out.append(f"rgbashift=rh=-18:bh=18:gv=6:edge=wrap:enable='between(t,0,{plan.beat:.3f})'")
    fl = [t - a for t in plan.flashes() if a - 1e-6 <= t < b]
    if fl:
        en = "+".join(f"between(t,{t:.3f},{t + 0.1:.3f})" for t in fl)
        out.append(f"noise=alls=55:allf=t:enable='{en}'")
    return ",".join(out)


def still_seg(src: Path, n: int, out: Path):
    ffmpeg("-loop", "1", "-i", src, "-vf", f"fps={FPS},setsar=1,format=yuv420p", "-frames:v", str(n),
           *R.ENC, out)


def cam_still(ctx, cam: tuple, name: str) -> Path:
    """The studio with Punta's 08:02 top view as a framed contestant cam."""
    out = ctx.work / f"{name}.png"
    if out.exists():
        return out
    x, y, w, h = cam
    s0802 = J._still(ctx, ctx.sc["punta"]["top_0802"])
    ffmpeg("-i", Q.studio_still(ctx.work), "-i", s0802, "-filter_complex",
           f"[1:v]scale={w}:{h},pad={w + 12}:{h + 12}:6:6:color=0x{Q.CYAN}[c];"
           f"[0:v][c]overlay=x={x - 6}:y={y - 6}[v]", "-map", "[v]", "-frames:v", "1", out)
    return out


# ------------------------------------------------------------- segments


def seg_seq(ctx, plan: MixPlan, first: str, last: str, out: Path):
    """A rave section (diffrave's sequencer), with the intro before seq1."""
    a, b, n = span(plan, first, last)
    s1 = plan.sec(last)[0]
    pics = R.stills_of(ctx.day, ctx.sc.get("timelapse_skip", []))
    times = [(plan.vt(D.hms(m["time"])), m["file"]) for m in pics]
    black = ctx.work / "black.jpg"
    if not black.exists():
        ffmpeg("-f", "lavfi", "-i", f"color=c=black:s={W}x{H}", "-frames:v", "1", black)
    lines, cur = ([f"file '{black}'\nduration {s1 - a:.4f}\n"] if s1 > a else []), None
    for k in range(round((b - s1) / plan.beat)):
        tb = s1 + k * plan.beat
        due = [f for vt, f in times if vt <= tb + plan.beat * 0.5]
        f_path = D.norm(ctx, due[-1]) if due else black
        if f_path == cur:
            prev = lines.pop()
            lines.append(f"file '{f_path}'\nduration {float(prev.split('duration ')[1]) + plan.beat:.4f}\n")
        else:
            lines.append(f"file '{f_path}'\nduration {plan.beat:.4f}\n")
        cur = f_path
    lines.append(f"file '{cur or black}'\n")
    lst = ctx.work / f"{first}-bg.txt"
    lst.write_text("".join(lines))
    base = (f"[0:v]fps={FPS},scale={W}:{H},setsar=1,eq=brightness='{D.pulse(plan, -0.56, 0.06)}':"
            f"saturation=0.4:contrast=0.85:eval=frame")
    lay = D.Layer(a, b)
    if first == "intro":
        c = plan.counts
        line = (f"{c['runs']} runs · {c['commits']} commits · {c['failed']} failed · "
                f"{num_fmt(round(c['gb']))} GB swept")
        lay.add(a + 0.1, s1 - 0.05, "DRSmall", "{\\an5\\pos(960,940)\\fad(200,200)}"
                "Photosensitivity note: glitch flashes, at most 3 per second.")
        D.sub_typed(lay, a + 0.3, s1 - 0.05, "DRMono", line, pre="{\\an5\\pos(960,520)}", cps=80)
        lay.add(a + 1.6, s1 - 0.05, "DRSmall", "{\\an5\\pos(960,600)\\fad(300,0)}"
                f"day {ctx.num} · {dt.date.fromisoformat(ctx.day).strftime('%d.%m.%Y')} · "
                "a junction's day: rave, dream, quiz")
    D.lanes_layer(lay, plan, s1, b, ctx.emoji, 0.0, fade_in=0.15)
    D.drops_layer(lay, plan, s1, b, ctx.emoji, 0.0)
    lay.add(s1, s1 + 1.4, "Kicker", "{\\an8\\pos(1120,1000)\\fad(100,200)}RAVE · "
            + D.clock(plan.day_at(s1 + 0.01)) + " – " + D.clock(plan.day_at(b - 0.01)), 5)
    D.encode(ctx, ["-f", "concat", "-safe", "0", "-i", lst], base, lay, [], D.glitch_filter(plan, s1, b, a),
             n / FPS, out)


def seg_dream(ctx, plan: MixPlan, dm: dict, out: Path):
    """Punta asleep (variant A): the night's shots in a thought bubble over
    the darkened 08:02 top view; a glitch cut into it."""
    name = dm["section"]
    a, b, n = span(plan, name, name)
    secs = n / FPS
    shot_s = DREAM_SHOT_BEATS * plan.beat
    delay = secs - len(dm["shots"]) * shot_s
    parts = []
    for i, sh in enumerate(dm["shots"]):
        o = ctx.work / f"{name}-{i}.mp4"
        if "split" in sh:
            R.split(R.media_path(ctx.day, sh["split"][0]), R.media_path(ctx.day, sh["split"][1]), shot_s, o,
                    ctx.day)
        else:
            src = R.media_path(ctx.day, sh["file"])
            if src.suffix.lower() in (".mp4", ".webm", ".mkv", ".mov"):
                R.clip(src, float(sh.get("start", 0)), shot_s, float(sh.get("speed", 1)), o)
            else:
                R.kenburns(src, shot_s, o, ctx.day)
        parts.append(o)
    inner = ctx.work / f"{name}-inner.mp4"
    R.concat(parts, inner)
    dark = J._dark(ctx, J._still(ctx, ctx.sc["punta"]["top_0802"]), "punta-night")
    raw = ctx.work / f"{name}-raw.mp4"
    J._dream(ctx, dark, inner, secs, raw, BOX, delay)
    ffmpeg("-i", raw, "-vf", f"{glitch_post(plan, a, b, True)},format=yuv420p", "-frames:v", str(n), *R.ENC, out)
    # Text and faces.
    if dm.get("title"):
        J._chapter(ctx, a, dm.get("time", ""), dm["title"], hold=delay + 1.2)
    face = ctx.sc["punta"]["face"]
    emo(ctx, "😴", face[0], face[1], 200, a, b, fade_in=0.0, fade_out=0.0, pop=0.0)
    emo(ctx, "💤", face[0] + 130, face[1] - 150, 100, a + plan.beat, b, pop=0.2)
    bx, by, bw, bh = BOX
    ring = J.circle(bx + bw / 2, by + bh / 2, bw / 2 + 6, bh / 2 + 6)
    ctx.sub.add(a + delay * 0.6, b - 0.05, "Title",
                f"{{\\an7\\pos(0,0)\\p1\\bord7\\shad0\\1a&HFF&\\3c&HFFFFFF&\\fad(250,100)}}{ring}{{\\p0}}")
    for k, (cx, cy, r) in enumerate([(372, 470, 14), (440, 420, 22), (530, 360, 32)]):
        t = a + 0.1 + k * plan.beat * delay / (4 * plan.beat)
        ctx.sub.add(t, b - 0.05, "Title",
                    f"{{\\an7\\pos(0,0)\\p1\\bord0\\shad0\\1c&HFFFFFF&\\fad(120,100)}}{J.circle(cx, cy, r)}{{\\p0}}")
        ctx.sfx.append((t, "tick", 0.6))
    ti = a + delay
    for sh in dm["shots"]:
        ctx.sub.add(ti + 0.1, ti + shot_s - 0.05, "ChTime",
                    f"{{\\an8\\pos({bx + bw / 2:.0f},{by - 62})\\fad(100,100)}}{esc(sh['time'])}")
        caption(ctx, ti + 0.2, ti + shot_s - 0.05, sh["caption"])
        ti += shot_s


def seg_wake(ctx, plan: MixPlan, out: Path):
    """08:02: the buzzer, Punta wakes up."""
    a, b, n = span(plan, "wake", "wake")
    P = ctx.sc["punta"]
    J._hold(ctx, [(J._still(ctx, P["top_0802"]), n / FPS)], out, zoom=0.05)
    face = P["face"]
    emo(ctx, "😴", face[0], face[1], 200, a, a + 0.5 * plan.beat, fade_in=0, fade_out=0, pop=0)
    emo(ctx, "😳", face[0], face[1], 220, a + 0.5 * plan.beat, a + 4 * plan.beat, fade_out=0, pop=0.15)
    emo(ctx, "😐", face[0], face[1], 200, a + 4 * plan.beat, b, fade_in=0, pop=0)
    ctx.sfx.append((a, Q.sting_buzzer(), 1.0))
    ctx.sfx.append((a + 0.5 * plan.beat, "bell"))
    ctx.sub.add(a + 0.5 * plan.beat, b - 0.05, "Kicker",
                f"{{\\an7\\pos(80,70)\\fad(150,150)}}{esc(mask(P['label'], day=ctx.day))}")
    ctx.sub.add(a + 0.5 * plan.beat, b - 0.05, "ChTime", "{\\an9\\pos(1860,40)\\fad(100,100)}08:02 · GOOD MORNING")
    caption(ctx, a + 2 * plan.beat, b - 0.05, P["wake"])


def seg_studio(ctx, plan: MixPlan, st: Q.Stings, out: Path):
    a, b, n = span(plan, "studio", "studio")
    still_seg(cam_still(ctx, BIG_CAM, "studio-cam"), n, out)
    d = Q.Draw(ctx)
    S = ctx.sc["studio"]
    d.beams(a, b)
    show = d.t(S["show"])
    glow = f"\\bord10\\blur14\\3c{Q.c(PINK)}\\3a&H40&"
    d.text(a + 0.1, b - 0.05, 960, 160, show, font=d.head, size=104, raw=True,
           extra=f"{glow}\\fad(150,100)\\fscx60\\fscy60\\t(0,250,\\fscx100\\fscy100)")
    d.text(a + plan.beat * 2, b - 0.05, 960, 800, S["contestant"], font=d.head, size=60, color=Q.YELLOW,
           extra="\\fad(150,100)")
    caption(ctx, a + plan.beat * 3, b - 0.05, S["rule"], cps=90)
    fx, fy = cam_face(ctx.sc, BIG_CAM)
    emo(ctx, "😎", fx, fy, 130, a + plan.beat * 2, b, pop=0.2)
    emo(ctx, "🎤", 1440, 640, 120, a + plan.beat * 4, b, pop=0.2)
    ctx.sfx.append((a + 0.05, st.zap, 1.0))
    ctx.sfx.append((a + plan.beat * 2, st.tada, 0.8))


def seg_board(ctx, plan: MixPlan, st: Q.Stings, name: str, rnd: dict, out: Path, faces: list):
    """A question board (quiz) with Punta's contestant cam; the times on
    the beat grid (BOARD_BEATS / JACKPOT_BEATS). `faces`: [(emoji, beat)]."""
    a, b, n = span(plan, name, name)
    still_seg(cam_still(ctx, CAM, "board-cam"), n, out)
    d = Q.Draw(ctx)
    jackpot = name == "jackpot"
    beats = JACKPOT_BEATS if jackpot else BOARD_BEATS
    times = {k: ([x * plan.beat for x in v] if isinstance(v, list) else v * plan.beat) for k, v in beats.items()}
    if jackpot:
        p = rnd["prompt"]
        d.bubble(a + 0.3, a + times["lock"] - 0.5, f"YOU · {p[0]}", p[1])
        ctx.sfx.append((a + 0.3, "pop"))
    Q.draw_board(ctx, d, st, rnd, a, n / FPS, jackpot=jackpot, times=times, podium=False, blink=plan.beat / 2)
    x, y, w, h = CAM
    d.text(a + 0.15, b - 0.1, x + w / 2, y + h + 20, "CONTESTANT · PUNTA", font="Fira Mono", size=22,
           color="C8C2E0", an=8, extra="\\fad(150,100)")
    fx, fy = cam_face(ctx.sc, CAM)
    for k, (ch, beat) in enumerate(faces):
        t1 = faces[k + 1][1] if k + 1 < len(faces) else None
        emo(ctx, ch, fx, fy, 84, a + beat * plan.beat, (a + t1 * plan.beat) if t1 is not None else b,
            fade_in=0.05 if k else 0.1, fade_out=0.0 if t1 is not None else 0.1, pop=0.15)
    if jackpot:
        r = a + times["right"]
        for k in range(3):
            emo(ctx, "🎉", 300 + k * 660, 880, 150, r + k * 0.1, b - 0.05, pop=0.25)


def seg_reveal(ctx, plan: MixPlan, name: str, rv: dict, out: Path):
    a, b, n = span(plan, name, name)
    d = Q.Draw(ctx)
    if "fifty" in rv:
        x, y = rv["fifty"]
        Q.fifty_clip(ctx, R.media_path(ctx.day, x), R.media_path(ctx.day, y), n / FPS, out)
        d.kicker(a + 0.1, b - 0.05, rv.get("title", "50:50"), y=120)
        d.chip(a + 0.2, b - 0.05, 46, 236, "BEFORE", an=1)
        d.chip(a + 0.2, b - 0.05, W - 46, 236, "AFTER", an=3)
    else:
        R.kenburns(R.media_path(ctx.day, rv["file"]), n / FPS, out, ctx.day)
        ctx.sub.add(a + 0.1, b - 0.05, "ChTitle", f"{{\\move(-1400,830,80,830,0,250)\\fad(0,150)}}"
                                                f"{d.t(rv.get('title', ''))}", layer=6)
    caption(ctx, a + 0.3, b - 0.05, rv["caption"])
    ctx.sfx.append((a, "whoosh", 0.4))


def flip_items(ctx) -> list[tuple[str, str, int, Path]]:
    """The flip-book (diffrave's drop) of the mix: (label, view, build, file)
    per beat, for the junction views in `[mix] flip`."""
    d = ctx.sc["diffrave"]
    names = sorted(p.name for p in (C.HIST / ctx.day).iterdir())
    out = []
    for label, key, view in ctx.sc["mix"]["flip"]:
        files = []
        for pat in d["builds"]:
            p = pat.replace("{j}", key).replace("{v}", view)
            hit = [x for x in names if fnmatch.fnmatchcase(x, p)]
            if not hit:
                raise SystemExit(f"ravemix: no picture for {p}")
            files.append(hit[0])
        for k in D.FLIP:
            out.append((label, view, k, D.norm(ctx, files[k])))
    return out


def seg_flip(ctx, plan: MixPlan, st: Q.Stings, out: Path):
    """The picture round: the flip-book of three builds, cut on the beat."""
    a, b, n = span(plan, "flip", "flip")
    seq = flip_items(ctx)
    beats = round((b - a) / plan.beat)
    lines, cuts = [], []
    f_a = round(a * FPS)
    for k in range(beats):
        f0, f1 = round((a + k * plan.beat) * FPS), round((a + (k + 1) * plan.beat) * FPS)
        if k == beats - 1:
            f1 = f_a + n
        item = seq[k % len(seq)]
        lines.append(f"file '{item[3]}'\nduration {(f1 - f0) / FPS:.4f}\n")
        cuts.append((f0 / FPS, f1 / FPS, item))
    lines.append(f"file '{seq[(beats - 1) % len(seq)][3]}'\n")
    lst = ctx.work / "flip.txt"
    lst.write_text("".join(lines))
    z = f"(1.0+0.035*exp(-10*mod(t,{plan.beat:.5f})))"
    ffmpeg("-f", "concat", "-safe", "0", "-i", lst, "-vf",
           f"fps={FPS},scale=w='trunc({W}*{z}/2)*2':h='trunc({H}*{z}/2)*2':eval=frame,crop={W}:{H},setsar=1,"
           f"eq=contrast=1.08:saturation=1.15,format=yuv420p", "-frames:v", str(n), *R.ENC, out)
    d = Q.Draw(ctx)
    P = ctx.sc["picture"]
    d.kicker(a + 0.05, b - 0.05, P.get("label", "PICTURE ROUND"))
    d.neon(a + 0.1, b - 0.05, Q.hexagon(460, 850, 1000, 96), Q.BOARD, PINK, 40, extra="\\fad(150,100)")
    d.text(a + 0.15, b - 0.05, 960, 898, P["q"], font=d.head, size=60, extra="\\fad(150,100)")
    ctx.sfx.append((a + 0.05, st.zap, 1.0))
    builds = ctx.sc["diffrave"]["build_times"]
    face = ctx.sc["punta"]["face"]
    looks = {0: "😐", 1: "😌", 2: "😎"}
    for k, (s, e, (label, view, bi, _p)) in enumerate(cuts):
        ctx.sub.add(s, e, "ChTitle", f"{{\\an7\\pos(60,40)}}{esc(label.upper())}", layer=6)
        ctx.sub.add(s, e, "ChTime", f"{{\\an7\\pos(66,170)}}{view.upper()}", layer=6)
        for i, bt in enumerate(builds):
            on = i == bi
            ctx.sub.add(s, e, "Badge" if on else "Ticker",
                        f"{{\\an5\\pos({960 + (i - 1) * 230},1010){'' if on else '\\alpha&H70&'}}}{bt}", layer=6)
        if view == "top":
            emo(ctx, looks[bi], face[0], face[1], 190, s, e, fade_in=0, fade_out=0, pop=0)
        if k % 2 == 0:
            ctx.sfx.append((s, "tick", 0.5))
    # The audience: 👀 coming in every two beats.
    for k in range(0, beats, 2):
        t = a + k * plan.beat
        emo(ctx, "👀", 1790 - (k // 2 % 2) * 90, 760 - (k // 2) * 80, 84, t, b - 0.05, fade_out=0.1, pop=0.15)


def seg_answer(ctx, plan: MixPlan, st: Q.Stings, out: Path):
    a, b, n = span(plan, "answer", "answer")
    R.kenburns(R.media_path(ctx.day, ctx.sc["punta"]["rider_1535"]), n / FPS, out, ctx.day)
    d = Q.Draw(ctx)
    P = ctx.sc["picture"]
    d.kicker(a + 0.05, b - 0.05, P.get("label", "PICTURE ROUND"))
    d.neon(a + 0.05, b - 0.05, Q.hexagon(260, 860, 1400, 110), Q.GREEN, "FFFFFF", 0, extra="\\fad(100,100)")
    d.text(a + 0.1, b - 0.05, 960, 915, P["answer"], font=d.head, size=64, extra="\\fad(100,100)")
    d.text(a + 0.4, b - 0.05, 960, 1035, P["answer_note"], font="Fira Mono", size=30, bord=8, bord_c=Q.INKC,
           extra="\\fad(150,100)")
    emo(ctx, "✅", 1760, 760, 150, a + 0.3, b - 0.05, pop=0.2)
    ctx.sfx.append((a + 0.1, st.tada, 0.9))


def seg_speed(ctx, plan: MixPlan, st: Q.Stings, out: Path):
    a, b, n = span(plan, "speed", "speed")
    S = ctx.sc["speed"]
    items = S["items"]
    per = round(n / len(items))
    parts, shots, off = [], [], 0
    for k, it in enumerate(items):
        fn = per if k < len(items) - 1 else n - per * (len(items) - 1)
        f = ctx.work / f"speed-{k}.mp4"
        R.kenburns(R.media_path(ctx.day, it["file"]), fn / FPS, f, ctx.day)
        parts.append(f)
        shots.append((off / FPS, fn / FPS, it))
        off += fn
    R.concat(parts, out)
    d = Q.Draw(ctx)
    Q.draw_speed(ctx, d, st, S, a, n / FPS, shots)
    for o, s, _it in shots:
        emo(ctx, "✅", 1640, 640, 150, a + o + 1.15, a + o + s - 0.05, pop=0.2, top=True)


def seg_phone(ctx, plan: MixPlan, st: Q.Stings, out: Path):
    """Phone a friend (quiz) on the trainer's dropped calls (the heart of
    diffrave): the lines faster and faster, the call drops after each."""
    a, b, n = span(plan, "phone", "phone")
    still_seg(Q.studio_still(ctx.work), n, out)
    d = Q.Draw(ctx)
    P = ctx.sc["phone"]
    d.beams(a, b, (Q.CYAN, Q.CYAN, PINK, Q.CYAN))
    d.kicker(a + 0.05, b - 0.05, P.get("label", "PHONE A FRIEND"))
    d.text(a + 0.2, b - 0.05, 330, 850, P.get("friend", ""), font="Lato Black", size=40, extra="\\fad(150,150)")
    emo(ctx, "📞", 330, 560, 300, a + 0.1, b - 0.05, pop=0.25)
    emo(ctx, "🐘", 330, 280, 140, a + 0.2, b - 0.05, pop=0.2)
    t = a
    for (tm, line), nb in zip(P["lines"], P["beats"]):
        ln = nb * plan.beat
        drop = t + max(0.6, 0.6 * ln)
        d.bubble(t + 0.05, t + ln - 0.03, f"YOU · {tm}", line, x=760, y=300, width=40)
        ctx.sfx.append((t + 0.05, "pop"))
        jit = "".join(f"\\t({Q.ms(i * 0.06)},{Q.ms(i * 0.06 + 0.06)},\\frz{(-4 if i % 2 else 4)})" for i in range(6))
        d.text(drop, t + ln - 0.03, 760, 660, "CALL DROPPED", font=d.head, size=78, color=Q.RED, an=4,
               extra=f"\\bord5\\3c{Q.c(Q.INKC)}\\org(980,660){jit}\\fad(0,60)", layer=7)
        ctx.sfx.append((drop, st.buzzer, 0.8))
        emo(ctx, "📶", 640, 560, 120, t + 0.05, drop, fade_in=0.04, fade_out=0, pop=0)
        emo(ctx, "❌", 640, 560, 150, drop, t + ln - 0.03, fade_in=0, fade_out=0.05, pop=0.1)
        t += ln
    tm, line = P["fixed"]
    d.bubble(t + 0.05, b - 0.05, f"YOU · {tm}", line, x=760, y=300, width=40)
    d.text(t + 0.4, b - 0.05, 760, 700, "CONNECTED", font=d.head, size=90, color=Q.GREEN, an=4,
           extra=f"\\bord6\\blur4\\3c{Q.c(Q.INKC)}\\fad(100,100)", layer=7)
    caption(ctx, t + 0.6, b - 0.05, "The friend never answered. The quizmaster fixed it.", cps=90)
    emo(ctx, "📶", 640, 560, 120, t + 0.1, b - 0.05, pop=0.15)
    emo(ctx, "✅", 640, 760, 130, t + 0.4, b - 0.05, pop=0.2)
    ctx.sfx.append((t + 0.4, st.tada, 0.9))
    ctx.phone_fixed = t


def seg_cheque(ctx, plan: MixPlan, st: Q.Stings, out: Path):
    a, b, n = span(plan, "cheque", "cheque")
    still_seg(Q.studio_still(ctx.work), n, out)
    d = Q.Draw(ctx)
    k = len(ctx.emoji)
    Q.draw_cheque(ctx, d, st, {}, a, n / FPS, [])
    ctx.top_emoji += ctx.emoji[k:]   # the 🍌 lies on the cheque (a text-layer box)
    del ctx.emoji[k:]
    emo(ctx, "🥹", 1790, 170, 130, a + 0.6, b - 0.05, pop=0.2)


def seg_finale(ctx, plan: MixPlan, out: Path):
    """diffrave's finale: the four junctions zoom out into one tiled
    outline, 🫂; then the end card over the dimmed outline."""
    f0, _ = plan.sec("finale")
    e0, e1 = plan.sec("end")
    a, b, n = span(plan, "finale", "end")
    d = ctx.sc["diffrave"]
    names = sorted(p.name for p in (C.HIST / ctx.day).iterdir())
    tiles = []
    for _label, key in d["junctions"]:
        p = d["builds"][-1].replace("{j}", key).replace("{v}", "top")
        tiles.append(D.norm(ctx, next(x for x in names if fnmatch.fnmatchcase(x, p))))
    tile = ctx.work / "tile.jpg"
    ins = []
    for t_ in tiles:
        ins += ["-i", t_]
    ffmpeg(*ins, "-filter_complex", "[0:v][1:v][2:v][3:v]xstack=inputs=4:layout=0_0|w0_0|0_h0|w0_h0[v]",
           "-map", "[v]", "-frames:v", "1", "-q:v", "2", tile)
    zoom_n = round(2 * plan.bar * FPS)
    chord = 2 * plan.bar
    z = f"if(lt(on,{zoom_n}),2-1*(1-pow(1-on/{zoom_n},2)),1)"
    dim = f"-0.5*min(1,max(0,(t-{e0 - f0:.3f})/0.6))"
    ffmpeg("-loop", "1", "-framerate", str(FPS), "-i", tile, "-vf",
           f"scale={2 * W}:{2 * H},zoompan=z='{z}':x=0:y=0:d=1:s={W}x{H}:fps={FPS},setsar=1,"
           f"drawbox=x=0:y=0:w={W}:h={H}:color=0x{PINK}:t=10:enable='gte(t,{chord:.3f})',"
           f"drawbox=x={W // 2 - 3}:y=0:w=6:h={H}:color=0x{PINK}:t=fill:enable='gte(t,{chord:.3f})',"
           f"drawbox=x=0:y={H // 2 - 3}:w={W}:h=6:color=0x{PINK}:t=fill:enable='gte(t,{chord:.3f})',"
           f"eq=brightness='{dim}':eval=frame,format=yuv420p", "-frames:v", str(n), *R.ENC, out)
    ctx.sub.add(f0 + 0.1, f0 + chord - 0.05, "Kicker", "{\\an7\\pos(40,40)\\fad(150,0)}23:17 · ONE OUTLINE PER PLACE")
    for i, (label, _k) in enumerate(d["junctions"]):
        x, y = (30 + (i % 2) * W // 2, H // 2 - 30 + (i // 2) * H // 2)   # bottom left: clear of the 🫂
        ctx.sub.add(f0 + chord, e0 - 0.05, "Ticker", f"{{\\an1\\pos({x},{y})\\fad(150,200)}}{esc(label)}")
    fx, fy = ctx.sc["punta"]["face"]
    emo(ctx, "😴", fx / 2, fy / 2, 100, f0 + chord + 0.1, f0 + chord + plan.beat, fade_out=0, pop=0.2)
    emo(ctx, "😌", fx / 2, fy / 2, 100, f0 + chord + plan.beat, e0 - 0.1, fade_in=0, pop=0)
    emo(ctx, "🫂", 960, 540, 300, f0 + chord, e0 + 0.6, fade_out=0.3, pop=0.25)
    emo(ctx, "🫂", 960, 690, 200, e0 + 0.6, e1 - 0.05, fade_in=0.3, fade_out=0.3, pop=0)
    ctx.sfx.append((f0 + chord, "ding"))
    # The end card.
    c = ctx.plan.counts
    ctx.sub.add(e0 + 0.1, e1 - 0.05, "Kicker", f"{{\\an5\\pos(960,140)\\fad(200,300)}}DAY {ctx.num}  ·  "
                f"{dt.date.fromisoformat(ctx.day).strftime('%d.%m.%Y')}  ·  OPEN CYCLING WORLD")
    ctx.sub.add(e0 + 0.2, e1 - 0.05, "Title", "{\\an5\\pos(960,300)\\fscx62\\fscy62\\fad(150,300)}"
                + esc(ctx.sc.get("title", "").upper()))
    line = (f"{c['runs']} RUNS · {c['commits']} COMMITS · {c['failed']} FAILED · "
            f"{num_fmt(round(c['gb']))} GB SWEPT")
    ctx.sub.typed(e0 + 0.5, e1 - 0.05, "Date", esc(line), pre="{\\an5\\pos(960,450)\\fad(0,300)}", cps=90)
    if ctx.sc.get("teaser"):
        ctx.sub.add(e0 + 1.6, e1 - 0.05, "Teaser", f"{{\\an5\\pos(960,900)\\fad(300,300)}}{esc(ctx.sc['teaser'])}")


# ------------------------------------------------------------------ hooks


def setup(ctx):
    ctx.plan = make_plan(ctx.day, ctx.sc, ctx.j, D.load_runs(ctx.day))
    p = ctx.plan
    log(f"{ctx.day}: ravemix: {p.counts['runs']} runs, {len(p.glitch_bars())} glitch bars, "
        f"{len(p.janitor_bars())} janitor drops, {len(p.flashes())} flashes, {p.total:.1f} s")


def render(ctx) -> Path:
    plan, work, sc = ctx.plan, ctx.work, ctx.sc
    ctx.xf = 0.0
    ctx.top_emoji = []
    st = Q.Stings(sc.get("key", "A"))
    dreams = {dm["section"]: dm for dm in sc["dream"]}
    for first, last in SEGMENTS:
        out = work / f"{first}.mp4"
        if first in SEQS or first == "intro":
            seg_seq(ctx, plan, first, last, out)
        elif first in DREAMS:
            seg_dream(ctx, plan, dreams[first], out)
        elif first == "wake":
            seg_wake(ctx, plan, out)
        elif first == "studio":
            seg_studio(ctx, plan, st, out)
        elif first == "q1":
            seg_board(ctx, plan, st, "q1", sc["q1"], out, [("🤔", 0), ("😬", 6), ("😅", 8), ("😎", 12)])
        elif first == "q2":
            seg_board(ctx, plan, st, "q2", sc["q2"], out, [("🤔", 0), ("😬", 8), ("😌", 12)])
        elif first == "jackpot":
            seg_board(ctx, plan, st, "jackpot", sc["jackpot"], out, [("🥹", 0), ("😬", 12), ("😎", 14)])
        elif first in ("rev1", "rev2"):
            seg_reveal(ctx, plan, first, sc["q1" if first == "rev1" else "q2"]["reveal"][0], out)
        elif first == "flip":
            seg_flip(ctx, plan, st, out)
        elif first == "answer":
            seg_answer(ctx, plan, st, out)
        elif first == "speed":
            seg_speed(ctx, plan, st, out)
        elif first == "phone":
            seg_phone(ctx, plan, st, out)
        elif first == "cheque":
            seg_cheque(ctx, plan, st, out)
        elif first == "finale":
            seg_finale(ctx, plan, out)
        _a, _b, n = span(plan, first, last)
        ctx.segs.append((out, n / FPS, first))
    total = ctx.timeline()
    log(f"{ctx.day}: ravemix: {len(ctx.segs)} segments, {total:.1f} s, {len(ctx.emoji)} emoji overlays")
    burn_all(ctx)
    return R.assemble(ctx, total)


# ------------------------------------------------------------------ music


def score(plan: MixPlan, key: str = "A", seed: int = 27, upto: float | None = None,
          duck: list | None = None) -> array:
    """The soundtrack: diffrave's acid (the 303, its kit and pad, glitches,
    drops, the heartbeat) arranged for the mix's sections; the runs, commits,
    prompts, janitor drops and failures play only in the rave sections.
    Loudness as diffrave (RMS about −19 dBFS, peaks at most −2.5 dBFS)."""
    total = plan.total if upto is None else min(plan.total, upto)
    n = round(total * RATE)
    out = array("d", bytes(8 * (n + 2 * RATE)))
    band = D.Band(plan, key, seed)
    m, beat, bar, step = band.m, plan.beat, plan.bar, plan.beat / 4
    add = D._add

    def at(t):
        return round(t * RATE)

    def drums(b, pattern, gain=1.0, only=None, skip=None):
        for voice, line in M_DRUMS[pattern].items():
            if (only and voice not in only) or (skip and voice in skip):
                continue
            for s, ch in enumerate(line[:16]):
                if ch != ".":
                    add(out, at(b * bar + s * step), m.drum(voice, {"x": 1.0, "X": 1.25, "g": 0.35}.get(ch, 1.0)),
                        gain)

    def acid_line(b, chord, pat, cut, gain, octave=-24, accents=True, upto_step=16):
        for s, ln, ti, octv in M_BASS[pat]:
            if s >= upto_step:
                continue
            acc = accents and (s + b) % 3 == 0
            add(out, at(b * bar + s * step), band.acid(chord[ti] + octave + 12 * octv, ln * 0.9, cut, acc), gain)

    def stabs(b, chord, i, gain=0.2):
        for s in (2, 10, 14) if i % 2 else (6, 14):
            add(out, at(b * bar + s * step), band.stab(chord), gain)

    sec_of = {}
    for name, b0, nb in plan.sections:
        for b in range(b0, b0 + nb):
            sec_of[b] = (name, b - b0, nb)
    nbars = min(plan.bars, int(math.ceil(total / bar)) + 1)
    runs_in_bar: dict[int, int] = {}
    for r in plan.runs:
        runs_in_bar[int(r.vt / bar)] = runs_in_bar.get(int(r.vt / bar), 0) + 1
    for b in range(nbars):
        name, i, nb = sec_of[b]
        chord = band.chord(b)
        t0 = b * bar
        # The chord bed (not under the phone: only the heart there).
        if name != "phone" or i == nb - 1:
            g = {"intro": 0.35 + 0.5 * i / nb, "end": 0.9 * (1 - i / nb) + 0.1, "dream1": 1.6, "dream2": 1.6,
                 "wake": 0.6}.get(name, 1.0)
            if name == "finale" and i >= 2:
                g = 1.4
            alpha = 0.035 if name in DREAMS else 0.02
            add(out, at(t0), m.pad(chord, round(bar * RATE), alpha), 0.06 * g)
        if name == "intro":
            for s in range(0, 16, 2):
                add(out, at(t0 + s * step), m.drum("h", 0.35 + 0.4 * (s / 16) + 0.2 * i), 0.6)
            if i == nb - 1:
                add(out, at(t0), m.drum("riser"), 1.0)
        elif name in SEQS:
            dens = runs_in_bar.get(b, 0)
            drums(b, "acidjack" if dens >= 6 else "acid" if dens >= 2 else "acidhalf")
            if i == 0:
                add(out, at(t0), m.drum("crash"), 1.0)
            acid_line(b, chord, "acid", 0, 0.09, octave=-36)
        elif name in DREAMS:
            # Half asleep: open hats, a closed slow 303, a soft half-time kick.
            drums(b, "acidbreakdown", 0.5)
            if i % 2 == 0:
                add(out, at(t0), m.drum("k", 0.7), 0.5)
            acid_line(b, chord, "acidpedal", 0, 0.06, octave=-24, accents=False)
            if i == 0:
                add(out, at(t0), band.glitch(), 0.45)   # the glitch cut into the dream
        elif name == "wake":
            if i == 0:
                for s in (8, 12):
                    add(out, at(t0 + s * step), m.drum("k"), 1.0)
                for s in range(8, 16):
                    add(out, at(t0 + s * step), m.drum("s", round(0.3 + 0.6 * (s - 8) / 7, 2)), 0.8)
            else:
                drums(b, "acid")
                acid_line(b, chord, "acid", 3, 0.17)
        elif name in ("q1", "q2", "jackpot"):
            lock = LOCK_BAR[name]
            if i < lock - 1:
                drums(b, "acidhalf", 0.9)
                acid_line(b, chord, "acidpedal", 1, 0.12, accents=False)
            elif i == lock - 1:   # the drum roll (a stinger) leads in
                drums(b, "acidhalf", 0.7, only=("k", "o"))
            else:
                if i == lock:      # the lock-in on the drop
                    add(out, at(t0), m.drum("crash"), 1.2)
                    add(out, at(t0), band.drop(chord[0] - 36, 120.0), 0.5)
                drums(b, "acidjack" if i > lock else "acid")
                acid_line(b, chord, "acid2" if i % 2 else "acid", 5, 0.19)
                stabs(b, chord, i)
        elif name in ("studio", "rev1", "rev2", "answer", "cheque"):
            if i == 0:
                add(out, at(t0), m.drum("crash"), 0.9)
            drums(b, "acid")
            acid_line(b, chord, "acid" if i % 2 == 0 else "acid2", 4, 0.18)
            stabs(b, chord, i, 0.16)
        elif name == "flip":    # the drop: the 303 opens up bar by bar
            if i == 0:
                add(out, at(t0), m.drum("crash"), 1.1)
            drums(b, "acidjack")
            acid_line(b, chord, "acid" if i % 2 == 0 else "acid2", min(7, 4 + i), 0.21)
            stabs(b, chord, i, 0.22)
        elif name == "speed":
            drums(b, "acidbreak")
            acid_line(b, chord, "acid2", 6, 0.19)
        elif name == "phone":
            for k in range(0, 4, 2):
                add(out, at(t0 + k * beat), band.heart(), 0.75)
            if i == nb - 1:   # connected: the track comes back on beat 1 of the last bar
                add(out, at(t0), m.drum("crash"), 1.1)
                drums(b, "acid")
                acid_line(b, chord, "acid", 7, 0.2)
        elif name == "finale":
            if i < 2:
                drums(b, "acidjack" if i else "acid")
                acid_line(b, chord, "acid2" if i else "acid", 7, 0.21)
                stabs(b, chord, i, 0.22)
            elif i == 2:
                add(out, at(t0), m.drum("crash"), 1.2)
                add(out, at(t0), band.acid(chord[0] - 24, 16, 2, True), 0.22)
                add(out, at(t0), m.drum("k"), 1.1)
        elif name == "end":
            if i < 2:
                for s in range(2, 16, 4):
                    add(out, at(t0 + s * step), m.drum("o"), 0.35 * (1 - i / 2))

    lane_ti = {ln[0]: ln[4] for ln in D.LANES}
    for r in plan.runs:   # the runs → 303 notes on their lane's chord tone
        if r.vt >= total or not plan.in_seq(r.vt):
            continue
        chord = band.chord(int(r.vt / bar))
        semi = chord[lane_ti.get(r.machine, 0) % len(chord)] - 24 + (12 if r.seconds > 600 else 0)
        steps = 1 + min(3, int(math.log10(r.seconds + 1)))
        cut = 3 + min(4, int(math.log10(r.seconds + 1)))
        add(out, at(plan.q(r.vt, step)), band.acid(semi, steps * 0.9, cut, r.seconds > 600), 0.2)
    for _s, vt, _sha, _subj in plan.commits:   # commits: a stab on the next off-beat 8th
        tq = math.ceil((vt - step) / (2 * step)) * 2 * step + step
        if tq < total and plan.in_seq(vt) and plan.in_seq(tq):
            add(out, at(tq), band.stab(band.chord(int(tq / bar))), 0.18)
    for k, (_s, vt, _txt) in enumerate(plan.prompts):   # prompts: the square lead
        tq = plan.q(vt, 2 * step)
        if tq >= total or not plan.in_seq(vt) or not plan.in_seq(tq):
            continue
        chord = band.chord(int(tq / bar))
        tone = m.tone("pulse50", chord[k % len(chord)] + 12, round(2 * step * RATE))
        add(out, at(tq), tone, 0.05)
        add(out, at(tq + 3 * step), tone, 0.022)
    for bar_i, gb, _items in plan.janitor_bars():
        if bar_i * bar < total:
            add(out, at(bar_i * bar), band.drop(band.chord(bar_i)[0] - 36, gb), 0.5)
    for t in plan.flashes():
        if t < total and plan.in_seq(t):
            add(out, at(t), band.glitch(), 0.35)
    del out[n:]
    for a, b, level in duck or []:   # under the drum rolls of the boards
        ia, ib, r = round(a * RATE), round(b * RATE), round(0.15 * RATE)
        for i in range(max(0, ia - r), min(n, ib + r)):
            g = level if ia <= i < ib else level + (1 - level) * (min(abs(i - ia), abs(i - ib)) / r)
            out[i] *= g
    rms = math.sqrt(sum(x * x for x in out) / max(1, n))
    peak = max(1e-9, max(abs(x) for x in out))
    g = min(0.11 / max(rms, 1e-9), 0.75 / peak)
    res = array("f", (x * g for x in out))
    fade = min(n // 2, RATE)
    for i in range(fade):
        res[n - 1 - i] *= i / fade
    return res


SCORE_VERSION = 1


def music(ctx, total, sections):
    import hashlib
    key = ctx.sc.get("key", "A")
    plan = ctx.plan
    duck = sorted(ctx.duck)
    h = hashlib.sha256(repr((plan, key, ctx.num, duck, SCORE_VERSION)).encode()).hexdigest()[:16]
    p = C.WORK / ctx.day / "ravemix-cache" / f"score-{h}.f32"
    log(f"{ctx.day}: ravemix music: acid in {key} minor, {plan.bpm} bpm, the mix's arrangement")
    if p.is_file():
        out = array("f")
        out.frombytes(p.read_bytes())
    else:
        out = score(plan, key=key, seed=ctx.num, duck=duck)
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_name(f".{p.name}.tmp")
        tmp.write_bytes(out.tobytes())
        tmp.replace(p)
    n = round(total * RATE)
    if len(out) < n:
        out.extend([0.0] * (n - len(out)))
    return out[:n]
