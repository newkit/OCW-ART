"""The CO2 footprint estimate of the build (ART-PROJECT 2.4.1).

Two parts, shown separately and as a total, each as low / central / high:
  tokens   – the model work of the day (tokens.json, 2.4) × energy per
             token kind × the model's factor × PUE × the data centres' grid;
  machines – the build machines' busy time (OCW's remote.sh run log, 2.2) ×
             their power while building, and the coordinator's hours of the
             day × its power, × the local grid.
The factors and their sources are in co2.toml (OCW_ART_CO2 names another
file); its `version` is kept with every estimate, so a day can be
recomputed with better figures (`diary.py co2 DAY…`). Pure apart from
reading the factors and the run log."""

from __future__ import annotations

import datetime as dt
import json
import os
import tomllib
from pathlib import Path

from . import core as C
from .core import log

KINDS = ("input", "output", "cache_write", "cache_read")
LEVELS = ("low", "central", "high")
SECTION = "## CO2 footprint (estimate)"


def factors_path() -> Path:
    return Path(os.environ.get("OCW_ART_CO2") or C.ART / "co2.toml")


def load_factors(path: Path | None = None) -> dict:
    p = path or factors_path()
    try:
        f = tomllib.loads(p.read_text())
    except (OSError, tomllib.TOMLDecodeError) as e:
        raise SystemExit(f"{p.name}: {e} (the CO2 factors, ART-PROJECT 2.4.1)") from None
    for k in KINDS:
        _triple(f["tokens"][k], f"tokens.{k}")
    _triple(f["datacentre"]["pue"], "datacentre.pue")
    _triple(f["datacentre"]["grid"], "datacentre.grid")
    return f


def _triple(v, what: str) -> list[float]:
    if not (isinstance(v, list) and len(v) == 3 and all(isinstance(x, (int, float)) for x in v)
            and v[0] <= v[1] <= v[2]):
        raise SystemExit(f"co2.toml: {what} must be [low, central, high], ascending")
    return [float(x) for x in v]


def _lch(vals) -> dict:
    return {lv: v for lv, v in zip(LEVELS, vals)}


def _round(d: dict, n: int = 4) -> dict:
    return {k: round(v, n) for k, v in d.items()}


# ------------------------------------------------------------ the tokens

def model_factor(model: str, f: dict) -> float:
    m = f.get("models") or {}
    name = (model or "").lower()
    for pat, v in m.items():
        if pat != "default" and pat.lower() in name:
            return float(v)
    return float(m.get("default", 1.0))


def tokens_kwh(counts: dict, f: dict, factor: float = 1.0) -> list[float]:
    """IT energy (kWh) of a token count {input, output, cache_write,
    cache_read}, [low, central, high], before PUE."""
    out = [0.0, 0.0, 0.0]
    for k in KINDS:
        n = float(counts.get(k) or 0)
        for i, wh in enumerate(f["tokens"][k]):
            out[i] += n / 1e6 * wh * factor / 1000
    return out


def _facility_kg(it_kwh: list[float], f: dict) -> tuple[list[float], list[float]]:
    dc = f["datacentre"]
    kwh = [it_kwh[i] * dc["pue"][i] for i in range(3)]
    return kwh, [kwh[i] * dc["grid"][i] / 1000 for i in range(3)]


def tokens_part(t: dict, f: dict) -> dict:
    """The tokens' part of a tokens.json: total, per model, per feature and
    per task. Tasks and features carry no model, so they use the day's
    token-weighted model factor."""
    models, it_sum, plain = {}, [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]
    per_model = t.get("models") or {}
    if not per_model and (t.get("total") or {}).get("total"):
        per_model = {"?": t["total"]}
    for name, counts in per_model.items():
        it = tokens_kwh(counts, f, model_factor(name, f))
        kwh, kg = _facility_kg(it, f)
        models[name] = {"factor": model_factor(name, f), "kwh": _round(_lch(kwh)), "kg": _round(_lch(kg))}
        p = tokens_kwh(counts, f)
        for i in range(3):
            it_sum[i] += it[i]
            plain[i] += p[i]
    mix = it_sum[1] / plain[1] if plain[1] else 1.0
    kwh, kg = _facility_kg(it_sum, f)

    def part(counts):
        return _round(_lch(_facility_kg(tokens_kwh(counts, f, mix), f)[1]))

    return {
        "kwh": _round(_lch(kwh)), "kg": _round(_lch(kg)), "models": models, "model_factor": round(mix, 4),
        "features": {k: part(v) for k, v in (t.get("features") or {}).items()},
        "tasks": {k: part(v) for k, v in (t.get("tasks") or {}).items()},
    }


# ------------------------------------------------------------ the machines

def _when(s: str) -> dt.datetime | None:
    try:
        w = dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None
    return w if w.tzinfo else w.astimezone()


def busy_hours(runs: list[dict]) -> dict[str, float]:
    """Each machine's busy hours: the union of its runs (start + the wait for
    a build slot … end), so parallel runs on one machine count once."""
    spans: dict[str, list[tuple[float, float]]] = {}
    for r in runs:
        t0 = _when(r.get("start", ""))
        if t0 is None:
            continue
        secs = float(r.get("seconds") or 0)
        wait = min(float(r.get("wait_s") or 0), secs)
        a = t0.timestamp() + wait
        b = t0.timestamp() + secs
        if b > a:
            spans.setdefault(r.get("machine") or "?", []).append((a, b))
    out = {}
    for m, sp in spans.items():
        sp.sort()
        tot, ca, cb = 0.0, *sp[0]
        for a, b in sp[1:]:
            if a > cb:
                tot += cb - ca
                ca, cb = a, b
            else:
                cb = max(cb, b)
        out[m] = (tot + cb - ca) / 3600
    return out


def run_log(day: str) -> list[dict]:
    """The day's remote.sh runs (runs.jsonl), from OCW's test-output, the
    agent worktrees' and the archive's copy, each run once."""
    srcs = [C.TEST_OUTPUT / "build-log" / day / "runs.jsonl",
            C.HIST / day / "logs" / "build-log" / "runs.jsonl"]
    if C.WORKTREES and C.WORKTREES.is_dir():
        srcs += sorted(C.WORKTREES.glob(f"*/test-output/build-log/{day}/runs.jsonl"))
    seen, out = set(), []
    for p in srcs:
        if not p.is_file():
            continue
        for line in C.read_lines(p):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            key = (r.get("start"), r.get("machine"), r.get("log"), r.get("command"))
            if key not in seen:
                seen.add(key)
                out.append(r)
    return out


def day_hours(day: str, now: dt.datetime | None = None) -> float:
    """The hours of DAY so far: 24 for a past day, the hours until now today."""
    now = now or dt.datetime.now().astimezone()
    d0 = dt.datetime.fromisoformat(day).replace(tzinfo=now.tzinfo)
    return max(0.0, min(24.0, (now - d0).total_seconds() / 3600))


def machines_part(runs: list[dict], f: dict, hours_of_day: float) -> dict:
    conf = f.get("machines") or {}
    grids = f.get("grid") or {}
    busy = busy_hours(runs)
    names = set(busy) | {n for n, c in conf.items() if n != "default" and c.get("hours") == "day"}
    per, tot_kwh, tot_kg = {}, [0.0] * 3, [0.0] * 3
    for n in sorted(names):
        c = conf.get(n) or conf.get("default") or {"build_w": [0, 0, 0]}
        w = _triple(c["build_w"], f"machines.{n}.build_w")
        grid = _triple(grids.get(c.get("grid", "DE"), [344, 344, 344]), f"grid.{c.get('grid', 'DE')}")
        always = c.get("hours") == "day"
        h = hours_of_day if always else busy.get(n, 0.0)
        if not always and n in busy and n not in conf:
            log(f"co2: machine {n} not in co2.toml – the default power is used")
        kwh = [h * w[i] / 1000 for i in range(3)]
        kg = [kwh[i] * grid[i] / 1000 for i in range(3)]
        per[n] = {"hours": round(h, 3), "all_day": always, "kwh": _round(_lch(kwh)), "kg": _round(_lch(kg))}
        for i in range(3):
            tot_kwh[i] += kwh[i]
            tot_kg[i] += kg[i]
    return {"kwh": _round(_lch(tot_kwh)), "kg": _round(_lch(tot_kg)), "per_machine": per}


# ------------------------------------------------------------ the estimate

def items(f: dict) -> list[dict]:
    return list((f.get("comparison") or {}).get("item") or [])


def pick(day: str | None, f: dict) -> dict | None:
    """The day's comparison (ART-PROJECT 2.4.1 Q3: a different one every day):
    with mode "rotate" item N mod the list's length for day N since `start`,
    so none comes twice until the list is used up and a day always gets the
    same; a key: that item every day; "none": no comparison."""
    c = f.get("comparison") or {}
    its = items(f)
    mode = c.get("mode", "rotate")
    if mode == "none" or not its:
        return None
    if mode != "rotate":
        for it in its:
            if it["key"] == mode:
                return it
        raise SystemExit(f"co2.toml: comparison.mode {mode!r}: rotate, none or an item's key")
    if not day:
        key = c.get("total") or its[0]["key"]
        return next((it for it in its if it["key"] == key), its[0])
    n = (dt.date.fromisoformat(day) - dt.date.fromisoformat(c.get("start", "2026-11-11"))).days
    return its[n % len(its)]


def unit_kg(it: dict, f: dict) -> float:
    if "kg" in it:
        return float(it["kg"])
    grid = (f.get("grid") or {}).get("DE", [344, 344, 344])[1]
    return float(it["kwh"]) * grid / 1000


def comparison(total_kg: dict, f: dict, day: str | None = None) -> dict | None:
    it = pick(day, f)
    if it is None:
        return None
    per = unit_kg(it, f)
    v = total_kg["central"] / per if per else 0
    if v >= 1000:  # three significant digits: "173,000 web searches"
        v = round(v, 2 - len(str(int(v))) + 1)
    return {"key": it["key"], "value": round(v, 2),
            "text": "about as much as " + it["text"].replace("{n}", fmt_num(v).removesuffix(".0"))}


def estimate(t: dict, runs: list[dict], hours_of_day: float, f: dict | None = None,
             day: str | None = None) -> dict:
    f = f or load_factors()
    tok = tokens_part(t, f)
    mac = machines_part(runs, f, hours_of_day)
    total = {"kwh": _round({lv: tok["kwh"][lv] + mac["kwh"][lv] for lv in LEVELS}),
             "kg": _round({lv: tok["kg"][lv] + mac["kg"][lv] for lv in LEVELS})}
    return {"factors_version": f.get("version", "?"), "unit": "kg CO2e", "tokens": tok, "machines": mac,
            "total": total, "comparison": comparison(total["kg"], f, day or t.get("day"))}


def for_day(day: str, t: dict, f: dict | None = None, now: dt.datetime | None = None) -> dict:
    return estimate(t, run_log(day), day_hours(day, now), f, day)


def summary(e: dict) -> dict:
    """What journal.json keeps: the parts without the tasks."""
    return {"factors_version": e["factors_version"], "unit": e["unit"], "total": e["total"],
            "tokens": {k: v for k, v in e["tokens"].items() if k != "tasks"},
            "machines": e["machines"], "comparison": e["comparison"]}


# ------------------------------------------------------------ text

def fmt_num(v: float) -> str:
    """12.3 → "12", 4.56 → "4.6", 0.123 → "0.12"."""
    if v >= 10:
        return f"{v:,.0f}"
    if v >= 1:
        return f"{v:.1f}"
    if v >= 0.1:
        return f"{v:.2f}"
    return f"{v:.3f}" if v > 0 else "0"


def fmt_kg(d: dict) -> str:
    """"≈ 12 kg CO2e (5–30)"."""
    return f"≈ {fmt_num(d['central'])} kg CO2e ({fmt_num(d['low'])}–{fmt_num(d['high'])})"


def end_card(e: dict | None) -> tuple[int, str, str] | None:
    """The end card's stat (value, label) and its line under the numbers:
    (12, "KG CO2e", "≈ 12 kg CO2e (5–30) – about as much as 73 km by car")."""
    if not e or not e["total"]["kg"]["central"]:
        return None
    t = e["total"]["kg"]
    line = fmt_kg(t)
    if e.get("comparison"):
        line += f" – {e['comparison']['text']}"
    return round(t["central"]), "KG CO2e", line


def journal_lines(e: dict | None) -> list[str]:
    """The journal's "CO2 footprint (estimate)" section."""
    if not e or not e["total"]["kg"]["central"]:
        return []
    tk, mc, tt = e["tokens"], e["machines"], e["total"]
    md = [SECTION, "",
          f"**{fmt_kg(tt['kg'])}**" + (f" – {e['comparison']['text']}" if e.get("comparison") else "")
          + f". {fmt_num(tt['kwh']['central'])} kWh ({fmt_num(tt['kwh']['low'])}–{fmt_num(tt['kwh']['high'])}). "
          f"An estimate with its range (low and high factors together), factors version "
          f"`{e['factors_version']}` (co2.toml, ART-PROJECT 2.4.1).", "",
          "| Part | kWh | kg CO2e | Range (kg) |", "|---|---|---|---|",
          f"| Model work (tokens) | {fmt_num(tk['kwh']['central'])} | {fmt_num(tk['kg']['central'])} | "
          f"{fmt_num(tk['kg']['low'])}–{fmt_num(tk['kg']['high'])} |",
          f"| Build machines and coordinator | {fmt_num(mc['kwh']['central'])} | {fmt_num(mc['kg']['central'])} | "
          f"{fmt_num(mc['kg']['low'])}–{fmt_num(mc['kg']['high'])} |",
          f"| **Total** | {fmt_num(tt['kwh']['central'])} | {fmt_num(tt['kg']['central'])} | "
          f"{fmt_num(tt['kg']['low'])}–{fmt_num(tt['kg']['high'])} |"]
    if mc["per_machine"]:
        md += ["", "| Machine | Hours | kWh | kg CO2e |", "|---|---|---|---|"]
        for n, m in mc["per_machine"].items():
            md.append(f"| {n} | {m['hours']:.1f}{' (all day)' if m['all_day'] else ' busy'} | "
                      f"{fmt_num(m['kwh']['central'])} | {fmt_num(m['kg']['central'])} |")
    if tk.get("features"):
        md += ["", "| Feature | kg CO2e (model work) |", "|---|---|"]
        for n, v in sorted(tk["features"].items(), key=lambda kv: -kv[1]["central"]):
            md.append(f"| {n} | {fmt_num(v['central'])} ({fmt_num(v['low'])}–{fmt_num(v['high'])}) |")
    return md


def replace_section(md: str, lines: list[str], section: str = SECTION) -> str:
    """journal.md with its CO2 (or another) section replaced (or inserted after the token
    usage, else before the prompts, else at the end)."""
    text = md.rstrip("\n")
    block = "\n".join(lines)
    i = text.find(section)
    if i >= 0:
        j = text.find("\n## ", i + len(section))
        head, tail = text[:i], (text[j:] if j >= 0 else "")
    else:
        k = text.find("## Token usage")
        j = text.find("\n## ", k + 1) if k >= 0 else text.find("\n## Prompts")
        head, tail = (text[:j], text[j:]) if j >= 0 else (text, "")
    head = head.rstrip("\n")
    if not block:
        return head + tail + "\n"
    return head + "\n\n" + block + ("\n" + tail if tail else "") + "\n"


# ------------------------------------------------------------ the command

def co2(day: str, f: dict | None = None) -> dict | None:
    """Recomputes a day's estimate from its kept tokens.json and the run
    log: tokens.json, journal.json and the journal's CO2 section (only the
    tracked text; no transcript is read, no video made)."""
    from .mask import write_tracked
    d = C.HIST / day
    tp = d / "tokens.json"
    t = json.loads(tp.read_text()) if tp.is_file() else {"day": day, "total": {}}
    e = for_day(day, t, f)
    if tp.is_file():
        t["co2"] = e
        write_tracked(tp, json.dumps(t, indent=1, ensure_ascii=False))
    jp = d / "journal.json"
    if jp.is_file():
        j = json.loads(jp.read_text())
        j.setdefault("tokens", {})["co2"] = summary(e)
        write_tracked(jp, json.dumps(j, indent=1, ensure_ascii=False))
    mp = d / "journal.md"
    if mp.is_file():
        write_tracked(mp, replace_section(mp.read_text(), journal_lines(e)))
    log(f"{day}: {fmt_kg(e['total']['kg'])} (model {fmt_num(e['tokens']['kg']['central'])}, "
        f"machines {fmt_num(e['machines']['kg']['central'])}; factors {e['factors_version']})")
    return e


def total_line(js: list[dict], f: dict | None = None) -> str:
    """The README's total over the days' journals: "≈ 230 kg CO2e (40–1,100)
    – about as much as 1,400 km by car" (the comparison `total`)."""
    s = {lv: 0.0 for lv in LEVELS}
    for j in js:
        k = (((j.get("tokens") or {}).get("co2") or {}).get("total") or {}).get("kg")
        if k:
            for lv in LEVELS:
                s[lv] += k[lv]
    if not s["central"]:
        return ""
    c = comparison(s, f or load_factors())
    return fmt_kg(s) + (f" – {c['text']}" if c else "")

