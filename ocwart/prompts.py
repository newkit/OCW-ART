"""The user's prompts (ART-PROJECT §2.3) and the token usage (§2.4), both from
the Claude Code session transcripts."""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import tomllib
from pathlib import Path

from . import core as C
from .core import log
from . import private as P
from .mask import _secrets, mask, write_tracked

# ----------------------------------------------------------------- prompts
#
# The user's prompts to Claude Code are part of the story (ART-PROJECT §2.3):
# taken from the session transcripts (~/.claude/projects/*OCW*/*.jsonl, the
# main sessions only, not the agents'), with host names, user names, e-mail
# addresses and keys masked, into DAY/prompts.jsonl and DAY/prompts.md.

TRANSCRIPTS = os.environ.get("OCW_TRANSCRIPTS", str(Path.home() / ".claude" / "projects"))


def transcript_files(root: Path) -> list[Path]:
    """The main sessions' transcripts: projects named *OCW* (the checkout, its
    worktrees, the old user's checkout), plus the folder holding the OCW
    checkout (on deb since 2026-11-16 the coordinator runs in ~/src, project
    `-home-claude-src`, next to OCW and OCW-ART)."""
    dirs = set(root.glob("*OCW*"))
    parent = root / re.sub(r"[^A-Za-z0-9]", "-", str(C.ROOT.resolve().parent))
    if parent.is_dir():
        dirs.add(parent)
    return sorted(f for d in dirs for f in d.glob("*.jsonl"))


def written_since(f: Path, day: str) -> bool:
    """Whether the transcript was written on `day` or later: only then can it
    hold a message of that day (all of them together are over 10 GB)."""
    return f.stat().st_mtime >= dt.datetime.fromisoformat(day).timestamp()


REMINDER_RE = re.compile(r"<system-reminder>.*?</system-reminder>", re.S)
# A page log of the browser app that the user pasted into a prompt (device,
# browser and address details): their own words stay, the log does not.
PASTED_LOG_RE = re.compile(r"page log: Open Cycling World\b.*", re.S)
PASTED_LOG_NOTE = "[pasted page log left out]"


def drop_pasted_log(text: str) -> str:
    return PASTED_LOG_RE.sub(PASTED_LOG_NOTE, text)


def plain_text(content) -> str:
    """A prompt as plain text: a string as it is, a list of content blocks
    (a queued prompt with attachments) as its text blocks."""
    if isinstance(content, list):
        return "\n".join(str(b.get("text", "")) for b in content
                         if isinstance(b, dict) and b.get("type") == "text")
    return str(content or "")


def prompt_text(raw: str) -> str | None:
    """The user's words from a transcript message, or None for anything that
    is not a human prompt (tool output, notifications, agent messages)."""
    t = REMINDER_RE.sub("", raw).strip()
    if not t:
        return None
    m = re.match(r"<command-name>(/?[^<]+)</command-name>.*?(?:<command-args>(.*?)</command-args>)?", t, re.S)
    if m:
        return (("/" + m.group(1).lstrip("/")) + (" " + m.group(2).strip() if m.group(2) else "")).strip()
    bad = ("<task-notification", "<agent-message", "[SYSTEM NOTIFICATION", "Another Claude session",
           "<local-command", "[Request interrupted", "Caveat:", "<command-message", "This session is being continued")
    if any(t.startswith(b) or b in t[:200] for b in bad):
        return None
    return drop_pasted_log(t)


# Per day: how many prompts prompts_of() left out for the day script's
# `skip_prompts` (their number is no secret, their text is).
LEFT_OUT: dict[str, int] = {}


def skip_times(day: str) -> tuple[str, ...]:
    """`skip_prompts` of the day's script ("HH:MM", …): prompts that are not
    shown anywhere – video, journal, prompts.*, tokens.json (§2.3)."""
    p = C.DAYS / f"{day}.toml"
    if not p.is_file():
        return ()
    return tuple(str(x) for x in tomllib.loads(p.read_text()).get("skip_prompts", []))


def prompts_of(day: str) -> list[dict]:
    seen, out = set(), []
    files = transcript_files(Path(TRANSCRIPTS))
    for f in files:
        if not written_since(f, day):
            continue
        for line in C.read_lines(f):
            if '"user"' not in line and "queued_command" not in line:
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            text, ts = None, d.get("timestamp", "")
            if d.get("type") == "user" and not d.get("isMeta") and d.get("userType", "external") == "external":
                c = (d.get("message") or {}).get("content")
                if isinstance(c, str):
                    text = prompt_text(c)
            elif d.get("type") == "attachment":
                a = d.get("attachment") or {}
                if a.get("type") == "queued_command" and (a.get("origin") or {}).get("kind") == "human":
                    text = prompt_text(plain_text(a.get("prompt", "")))
            if not text or not ts:
                continue
            local = dt.datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone()
            if local.strftime("%Y-%m-%d") != day:
                continue
            key = (text, local.strftime("%H:%M"))
            if key in seen:
                continue
            seen.add(key)
            out.append({"time": local.strftime("%H:%M:%S"), "iso": local.isoformat(timespec="seconds"),
                        "text": text})
    skip = skip_times(day)
    kept = [p_ for p_ in out if not (skip and p_["time"].startswith(skip))]
    LEFT_OUT[day] = len(out) - len(kept)
    out = kept
    secrets = _secrets()
    if P.on(day):  # a prompt that mentions a private source is left out (3.18)
        out = [p_ for p_ in out
               if not P.mentions(p_["text"]) and not P.mentions(json.dumps(p_["text"], ensure_ascii=False))]  # as one JSON line, like check-masked sees it
    for p_ in out:
        p_["text"] = mask(p_["text"], secrets, day=day)
    out.sort(key=lambda p_: p_["time"])
    return out


def prompts(day: str) -> list[dict]:
    ps = prompts_of(day)
    d = C.HIST / day
    d.mkdir(parents=True, exist_ok=True)
    (d / "prompts.jsonl").write_text("".join(json.dumps(p_, ensure_ascii=False) + "\n" for p_ in ps))
    md = [f"# Prompts – {day}", "", f"{len(ps)} prompts to Claude Code (main session; masked).", ""]
    for p_ in ps:
        md += [f"**{p_['time']}**", "", "> " + p_["text"].replace("\n", "\n> "), ""]
    (d / "prompts.md").write_text("\n".join(md))
    log(f"{day}: {len(ps)} prompts")
    return ps


# ------------------------------------------------------------------ tokens
#
# Token usage of the build (ART-PROJECT §2.4): every assistant message of the
# Claude Code sessions of this project – the main session and every agent
# (agent-*.jsonl with their meta.json anywhere below the session's subagents/
# folder: its own agents, those of workflows, …) – counted once per message
# (de-duplicated by message id), by the local day of its timestamp.
#   task:    an agent's task description; for the main session the user
#            prompt the message answered ("coordination: <prompt>")
#   feature: a coarse group from keywords in the task (FEATURES below)
# Totals: input (uncached), cache writes, cache reads, output.

FEATURES = [  # first match wins: specific features before broad ones
    ("Art project", r"art project|diary|build.?history|readme|logo|prompts? (in|of)|token"),
    ("Materials & look", r"material|texture|shadow|tunnel|marking|wheel|graphic"),
    ("UI & menus", r"menu|hud|timestamp|screenshot|capture|kiosk|dashboard"),
    ("Sky, time & weather", r"\bsun\b|sky|time machine|weather|season|night|day/night"),
    ("Audio & voice", r"audio|sound|freehub|voice|noise"),
    ("Riders & bikes", r"rider|bike|model|animation|\blegs?\b"),
    ("Multiplayer & server", r"multiplayer|server|quic|\bbots?\b"),
    ("Worlds & terrain", r"world|terrain|black ?forest|liechtenstein|tenerif|osm|\bdem\b|bridge|clean|package|route|mummelsee"),
    ("Build, release & infra", r"build|release|deploy|\bci\b|windows|\bmac|clang|version|machine|coordinator"),
    ("Planning & spec", r"plan|spec|phase|\bvr\b|browser|question"),
]


def feature_of(task: str) -> str:
    t = (task or "").lower()
    for name, rx in FEATURES:
        if re.search(rx, t):
            return name
    return "Other"


def _usage(u: dict) -> dict:
    return {"input": int(u.get("input_tokens") or 0),
            "cache_write": int(u.get("cache_creation_input_tokens") or 0),
            "cache_read": int(u.get("cache_read_input_tokens") or 0),
            "output": int(u.get("output_tokens") or 0)}


def _add(acc: dict, u: dict):
    for k, v in u.items():
        acc[k] = acc.get(k, 0) + v
    acc["total"] = acc.get("total", 0) + sum(u.values())
    acc["messages"] = acc.get("messages", 0) + 1


def _local_second(ts: str | None) -> str:
    """A transcript's timestamp as prompts_of() writes it (`iso`)."""
    try:
        return dt.datetime.fromisoformat((ts or "").replace("Z", "+00:00")).astimezone().isoformat(timespec="seconds")
    except ValueError:
        return ""


# Per day: session logs below a session's folder that tokens_of() does not
# know (a new layout of Claude Code), as "folder/name" without the ids. The
# collector reports them as an error; nothing of them is published.
UNKNOWN_LOGS: dict[str, list[str]] = {}
NO_SESSION_LOG = "journal.jsonl"  # a workflow's own record, no model messages
# The calls that shorten a long conversation, a record of its own: known and
# not counted, on no day (about 1 to 3 % of a day; ART-PROJECT 2.4).
NOT_COUNTED = ("subagents/model-calls/calls.jsonl.record",)
TOOL_OUTPUT = "tool-results"      # what a tool printed, kept by Claude Code


def holds_usage(f: Path) -> bool:
    """Whether the file has a model message with its token usage."""
    for line in C.read_lines(f):
        if '"usage"' in line and '"assistant"' in line:
            try:
                d = json.loads(line)
            except ValueError:
                continue
            if isinstance(d, dict) and d.get("type") == "assistant" and (d.get("message") or {}).get("usage"):
                return True
    return False


def session_logs(f: Path) -> tuple[list[Path], list[Path]]:
    """The agents' logs of the main session `f` (agent-*.jsonl at any depth
    below its subagents/ folder, the nearest first) and every other log below
    the session's folder that may hold model messages nobody counts."""
    folder = f.parent / f.stem
    agents, others = [], []
    for p in sorted(folder.rglob("*.jsonl*"), key=lambda p: (len(p.parts), str(p))):
        parts = p.relative_to(folder).parts
        if parts[0] == TOOL_OUTPUT or "/".join(parts) in NOT_COUNTED or not p.is_file():
            continue
        if parts[0] == "subagents" and p.name.startswith("agent-") and p.suffix == ".jsonl":
            agents.append(p)
        else:
            others.append(p)
    return agents, others


def unknown_logs(files: list[Path], day: str) -> list[str]:
    """Of the logs session_logs() does not count: those written since `day`,
    without the workflows' records that hold no model message."""
    out = []
    for p in files:
        if written_since(p, day) and (p.name != NO_SESSION_LOG or holds_usage(p)):
            out.append(re.sub(r"[0-9a-f-]{8,}", "*", f"{p.parent.name}/{p.name}"))
    return out


DAY_CHECK = "check of finished days"
DAY_CHECK_RE = re.compile(r"(?:privacy|check)\d+:")


def agent_task(a: Path) -> str:
    """An agent's task: the description of its meta file, else the log's name.
    The art project's own checks of finished days are one task."""
    meta = a.with_suffix(".meta.json")
    try:
        d = json.loads(meta.read_text())
    except (OSError, ValueError):
        return a.stem
    task = str((d.get("description") if isinstance(d, dict) else "") or a.stem)
    return DAY_CHECK if DAY_CHECK_RE.match(task) else task


def tokens_of(day: str) -> dict:
    root = Path(TRANSCRIPTS)
    seen = set()
    shown = {p_["iso"]: p_["text"] for p_ in prompts_of(day)}
    total, per_task, per_feature, per_model = {}, {}, {}, {}
    sources, unknown = [], []
    for f in transcript_files(root):
        sources.append((f, None))
        agents, others = session_logs(f)
        sources += [(a, agent_task(a)) for a in agents]
        unknown += unknown_logs(others, day)
    UNKNOWN_LOGS[day] = unknown
    if unknown:
        log(f"WARNING: {day}: {unknown_text(unknown)}")
    for f, agent in sources:
        if not written_since(f, day):
            continue
        last_prompt = last_at = None
        for line in C.read_lines(f):
            if agent is None and ('"user"' in line or "queued_command" in line):
                try:
                    d = json.loads(line)
                except ValueError:
                    continue
                text = None
                if d.get("type") == "user" and isinstance((d.get("message") or {}).get("content"), str):
                    text = prompt_text(d["message"]["content"])
                elif d.get("type") == "attachment":
                    a_ = d.get("attachment") or {}
                    if a_.get("type") == "queued_command" and (a_.get("origin") or {}).get("kind") == "human":
                        text = prompt_text(str(a_.get("prompt", "")))
                if text:
                    last_prompt, last_at = text, d.get("timestamp", "")
                continue
            if '"usage"' not in line or '"assistant"' not in line:
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            if d.get("type") != "assistant":
                continue
            m = d.get("message") or {}
            key = (m.get("id"), d.get("requestId"))
            if key in seen or not m.get("usage"):
                continue
            seen.add(key)
            ts = d.get("timestamp", "")
            try:
                local = dt.datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone()
            except ValueError:
                continue
            if local.strftime("%Y-%m-%d") != day:
                continue
            u = _usage(m["usage"])
            if agent is not None:
                task = "agent: " + agent
            else:
                # Only a prompt the day's journal shows is quoted: none of
                # another day, none left out (skip_prompts, 3.25).
                quoted = " ".join(shown.get(_local_second(last_at), "").split())
                task = "coordination" + (f": {quoted[:80]}{'…' if len(quoted) > 80 else ''}" if quoted else "")
            feat = feature_of(agent if agent is not None else (last_prompt or ""))
            _add(total, u)
            _add(per_task.setdefault(task, {"feature": feat}), u)
            _add(per_feature.setdefault(feat, {}), u)
            _add(per_model.setdefault(m.get("model", "?"), {}), u)
    return {"day": day, "total": total, "tasks": per_task, "features": per_feature, "models": per_model}


def unknown_text(names: list[str]) -> str:
    return (f"{len(names)} session log(s) the token count does not know, their tokens are missing "
            f"(ocwart/prompts.py session_logs): {', '.join(sorted(set(names))[:5])}")


def kept_tokens(day: str) -> dict:
    """The day's tokens.json as it is ({}: none)."""
    try:
        t = json.loads((C.HIST / day / "tokens.json").read_text())
    except (OSError, ValueError):
        return {}
    return t if isinstance(t, dict) else {}


def _sum(t: dict) -> int:
    return int((t.get("total") or {}).get("total") or 0)


def counted(day: str) -> dict:
    """tokens_of(), but never less than the kept tokens.json: Claude Code
    deletes old session logs, and a day counted again without them would
    shrink. Then the kept numbers stay, with a warning
    (OCW_ART_TOKENS_LOWER=1 takes the lower count)."""
    t, old = tokens_of(day), kept_tokens(day)
    if _sum(t) < _sum(old) and os.environ.get("OCW_ART_TOKENS_LOWER") != "1":
        log(f"WARNING: {day}: only {_sum(t):,} tokens are left in the session logs, tokens.json has "
            f"{_sum(old):,}: the kept numbers stay (OCW_ART_TOKENS_LOWER=1 takes the lower count)")
        return {k: v for k, v in old.items() if k != "co2"}
    if old.get("video"):  # what the day's video shows (recount)
        t["video"] = old["video"]
    return t


def tokens(day: str) -> dict:
    t = counted(day)
    # The CO2 footprint estimate of the tokens and the build (ART-PROJECT 2.4.1).
    from .co2 import for_day
    t["co2"] = for_day(day, t)
    d = C.HIST / day
    d.mkdir(parents=True, exist_ok=True)
    write_tracked(d / "tokens.json", json.dumps(t, indent=1, ensure_ascii=False))
    log(f"{day}: {t['total'].get('total', 0):,} tokens in {t['total'].get('messages', 0)} messages")
    return t


def fmt_tokens(n: int) -> str:
    return f"{n / 1e9:.2f} B" if n >= 1e9 else f"{n / 1e6:.1f} M" if n >= 1e6 else f"{n / 1e3:.0f} k"
