"""Masking (ART-PROJECT §2.3, §2.5): build machines' hosts and users, home
directories, e-mail and private IP addresses, API tokens and keys; from day 27
on what mentions a private source is left out (ocwart/private.py, ART-PROJECT
3.18); the tracked text files and check-masked."""

from __future__ import annotations

import json
import os
import tomllib
import re
from pathlib import Path

from . import core as C
from . import private as P
from .core import log, run

TRACKED_TOP = ("index.md", "SHA256SUMS", "MANIFEST.tsv")
TRACKED_DAY = ("journal.md", "journal.json", "tokens.json", "incidents.md")


def tracked_files() -> list[Path]:
    out = [C.HIST / n for n in TRACKED_TOP]
    for d in sorted(C.HIST.glob("????-??-??")):
        if d.is_dir() and re.fullmatch(r"\d{4}-\d{2}-\d{2}", d.name):
            out += [d / n for n in TRACKED_DAY]
    return [f for f in out if f.is_file()]


def write_tracked(path: Path, text: str, secrets=None):
    """Writes a tracked text file of the archive, masked (§2.3); a day
    folder's file is masked as of its day (3.18)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(mask(text, secrets, day=day_of(path)))


def day_of(path: Path) -> str | None:
    """The day (YYYY-MM-DD) of a day folder's file or of a day script
    (days/YYYY-MM-DD*.toml), else None."""
    for part in (path.parent.name, path.stem[:10]):
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", part):
            return part
    return None


def day_scripts() -> list[Path]:
    """The day scripts (days/*.toml) from day 27 (private.REPO_FROM) on:
    their texts become subtitles and cards (3.18); older ones stay as
    published. Only next to the archive checked (a test patches core.DAYS)."""
    if C.DAYS.parent != C.HIST.parent or not C.DAYS.is_dir():
        return []
    return [f for f in sorted(C.DAYS.glob("????-??-??*.toml")) if P.on(day_of(f))]


MEDIA_NAMES = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".mp4", ".webm", ".mkv", ".mov", ".wav"}


def check_masked(fix: bool = False, secrets=None) -> list[str]:
    """Findings ("path:line: kind") in the tracked text files and in the
    names of the day folders' media; with `fix` the text files are masked in
    place first (a file name is never renamed). Never prints a private value."""
    secrets = secrets if secrets is not None else _secrets()
    out = []
    for f in [*tracked_files(), *day_scripts()]:
        text = f.read_text(errors="replace")
        day = day_of(f)
        rel = f.relative_to(C.HIST) if f.is_relative_to(C.HIST) else f.relative_to(C.DAYS.parent)
        if fix:
            masked = mask(text, secrets, day=day)
            if masked != text:
                f.write_text(masked)
                log(f"masked {rel}")
                text = masked
        for n, kind in private_findings(text, secrets, day=day):
            out.append(f"{rel}:{n}: {kind}")
    # The generated README (public on github.com).
    readme = C.ART / "README.md"
    if readme.is_file() and C.HIST == C.ART / "build-history":
        for n, kind in private_findings(readme.read_text(errors="replace"), secrets):
            out.append(f"README.md:{n}: {kind}")
    # The media's file names: public in Git LFS, the gallery and the day zips
    # (§2.8). Reported masked, so the value is never shown.
    for d in sorted(C.HIST.glob("????-??-??")):
        if not d.is_dir():
            continue
        for f in sorted(d.iterdir()):
            if f.is_file() and f.suffix.lower() in MEDIA_NAMES:
                for _, kind in private_findings(f.name, secrets, day=d.name):
                    shown = mask(f.name, secrets, day=d.name) or "(name withheld)"
                    out.append(f"{d.name}/{shown}: {kind} in the file name")
    return out


# user@domain.tld (not `icon@2x.png`, not `react@18.3.1`).
EMAIL_RE = re.compile(r"[\w.+-]+@(?!\d+x\.)[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}\b")
# Private network addresses (10/8, 172.16/12, 192.168/16, 100.64/10).
PRIVATE_IP_RE = re.compile(
    r"\b(?:10\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])|192\.168|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7]))"
    r"\.\d{1,3}\.\d{1,3}\b")


# API tokens pasted into a prompt (2026-11-26: a Vercel and a Fly.io token):
# Vercel (vck_…), Fly.io (FlyV1 fm2_…,fm2_…; fm1_, fo1_), GitHub (ghp_…,
# github_pat_…), Anthropic and OpenAI style (sk-…), Slack (xox?-…), AWS key ids.
TOKEN_RE = re.compile(
    r"\bFlyV1\s+[A-Za-z0-9_+/=,.-]{16,}"
    r"|\b(?:vck|fm[12]|fo1)_[A-Za-z0-9_+/=-]{16,}"
    r"|\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})"
    r"|\bsk-(?:ant-)?[A-Za-z0-9_-]{20,}"
    r"|\bxox[abprs]-[A-Za-z0-9-]{10,}"
    r"|\bAKIA[0-9A-Z]{16}\b")
TOKEN_REP = "<token>"
SECRET_REP = "<secret>"

_SECRETS: list[tuple[str, str]] | None = None


def machines_conf() -> Path | None:
    """config/machines.toml of this checkout, else of the main checkout (an
    agent worktree has none; scripts/remote.sh looks there too). Running in
    a worktree without this fallback once wrote journals without the users
    masked (2026-11-15)."""
    for root in (C.ROOT, main_checkout()):
        if root is not None and (root / "config" / "machines.toml").is_file():
            return root / "config" / "machines.toml"
    return None


def main_checkout() -> Path | None:
    r = run(["git", "-C", C.ROOT, "rev-parse", "--path-format=absolute", "--git-common-dir"],
            capture_output=True, text=True, check=False)
    common = r.stdout.strip()
    return Path(common).parent if r.returncode == 0 and common else None


_PLACEHOLDER = re.compile(r"(?i)todo|\.invalid$|(^|\.)example\.(org|com|net)$|^(192\.0\.2|198\.51\.100|203\.0\.113)\.")


def placeholder(value: str) -> bool:
    """A machines.toml value that is not a real host or user yet (TODO,
    *.invalid, *.example.org, documentation addresses): never a mask word –
    such words would match all over the archive (2026-11-29: a placeholder
    user of the deploy server's entry made 1,435 false findings). A machine
    with `enabled = false` but real values is still masked."""
    return bool(_PLACEHOLDER.search(value))


def _secrets() -> list[tuple[str, str]]:
    """(text, replacement) pairs: every build machine's host (replaced by the
    machine's name) and user ("user"; asked from scripts/remote.sh, which
    reads config/machines.toml) and the home directory ("~"). Asked once per
    run. Never printed."""
    global _SECRETS
    if _SECRETS is not None:
        return _SECRETS
    out = []
    conf = machines_conf()
    if conf is None:
        if os.environ.get("OCW_ART_NO_MACHINES") != "1":
            raise SystemExit("config/machines.toml not found (here or in the main checkout): without it the "
                             "build machines' hosts and users cannot be masked (ART-PROJECT §2.5). "
                             "OCW_ART_NO_MACHINES=1 masks without them (tests only).")
        names = []
    else:
        names = re.findall(r'^\s*name\s*=\s*"([^"]+)"', conf.read_text(), re.M)
    def field(name, k):
        return run([C.ROOT / "scripts" / "remote.sh", name, "field", k], capture_output=True,
                   text=True, check=False).stdout.strip()

    # A deploy server (OCW spec 11.6) names its public domains (the game
    # server, the art site, the downloads): they are on the public web and
    # may appear (user, 2026-11-30), so they are never mask
    # words. Its address (`public_host`) is masked as <ip>.
    public = {field(name, k).lower() for name in names for k in PUBLIC_DOMAIN_FIELDS} - {""}
    for name in names:
        for k in ("host", "user", "public_host"):
            v = field(name, k)
            if len(v) >= 3 and not placeholder(v) and not (k == "host" and v.lower() in public):
                out.append((v, {"host": name, "user": "user"}.get(k, IP_REP)))
    out.append((str(Path.home()), "~"))
    out += _private_words()
    # A value that is part of a replacement (a host named like its machine)
    # is public and would never mask away.
    reps = {r for _, r in out}
    out = [(v, r) for v, r in out if not any(v in r_ for r_ in reps)]
    # Added after that filter: a machine name is public by default, these not.
    out += _hidden_machines()
    _SECRETS = sorted(set(out), key=lambda kv: -len(kv[0]))
    return _SECRETS


NAME_REP = "<name>"
BRAND_REP = "<brand>"
IP_REP = "<ip>"
MACHINE_REP = "<machine>"
SERVER_REP = "<server>"
# A deploy server's public domains in config/machines.toml (OCW spec 11.6).
PUBLIC_DOMAIN_FIELDS = ("game_domain", "art_domain", "files_domain")


def _hidden_machines() -> list[tuple[str, str]]:
    """`mask_machines` of ocw-art.toml: build machines' names that must not be
    published (e.g. one added that day), masked as "<machine>"."""
    if not C.CONFIG.is_file():
        return []
    try:
        conf = tomllib.loads(C.CONFIG.read_text())
    except tomllib.TOMLDecodeError as e:
        raise SystemExit(f"{C.CONFIG.name}: {e}") from None
    return [(n, MACHINE_REP) for n in conf.get("mask_machines", []) if len(n) >= 3]


def _private_words() -> list[tuple[str, str]]:
    """More private words from the git-ignored ocw-art.toml (never printed):
    `mask_users`, user names that are no build machine's (e.g. the
    coordinator's former user on deb), masked as "user"; `mask_names`, real
    people's names that reached a prompt or a commit, masked as "<name>"
    (test data uses only made-up names, §2.5); `mask_secrets`, keys that
    must never be published (e.g. the ANT+ network key, which may not be
    published under its terms), masked as "<secret>" – a hex key also when
    written with spaces, colons, commas or 0x between its bytes; `mask_brands`,
    other companies' brand names that reached a prompt (e.g. a kit maker the
    user asked to leave out), masked as "<brand>" in any case."""
    if not C.CONFIG.is_file():
        return []
    try:
        conf = tomllib.loads(C.CONFIG.read_text())
    except tomllib.TOMLDecodeError as e:
        raise SystemExit(f"{C.CONFIG.name}: {e}") from None
    guard = Path.home() / ".config" / "ocw-guard" / "blocked-terms"
    blocked = []
    if guard.is_file():  # the push guard's terms (outside every repository) are masked too
        blocked = [t.strip() for t in guard.read_text().splitlines()
                   if t.strip() and not t.lstrip().startswith("#")]
    conf = dict(conf, mask_names=list(conf.get("mask_names", [])) + [t for t in blocked if t not in conf.get("mask_names", [])])
    return ([(u, "user") for u in conf.get("mask_users", []) if len(u) >= 3]
            + [(n, NAME_REP) for n in conf.get("mask_names", []) if len(n) >= 3]
            + [(k, SECRET_REP) for k in conf.get("mask_secrets", []) if len(k) >= 8]
            + [(b, BRAND_REP) for b in conf.get("mask_brands", []) if len(b) >= 3])


def _secret_re(value: str) -> re.Pattern:
    """A secret as written; a hex key (an even number of hex digits) also
    byte by byte with separators or 0x prefixes, in any case."""
    hexd = re.sub(r"(?i)0x|[\s:,_-]", "", value)
    if len(hexd) >= 8 and len(hexd) % 2 == 0 and re.fullmatch(r"[0-9A-Fa-f]+", hexd):
        sep = r"(?:\s*[:,_-]?\s*(?:0x)?)"
        body = sep.join(re.escape(hexd[i:i + 2]) for i in range(0, len(hexd), 2))
        return re.compile(r"(?i)(?<![0-9a-f])(?:0x)?" + body + r"(?![0-9a-f])")
    return re.compile(re.escape(value))


# Any home directory (Linux, macOS, Windows; also JSON-escaped backslashes).
HOME_RE = re.compile(r"(?<![\w.-])(?:/home|/Users)/[A-Za-z0-9._-]+"
                     r"|\b[A-Za-z]:(?:\\\\|\\|/)Users(?:\\\\|\\|/)[A-Za-z0-9._-]+")


def _user_re(user: str) -> re.Pattern:
    """A build machine's user name as a word of its own (`claude@host`,
    `"claude"`, `user claude`), not inside a path or name such as
    `~/.claude/` or `claude.ai`."""
    return re.compile(r"(?<![\w./\\])" + re.escape(user) + r"(?![\w/]|\.\w)")


def _win_user_re(user: str) -> re.Pattern:
    """Windows' MACHINE\\user (also with JSON-escaped backslashes): the
    network name goes with the user name. Not inside a longer path."""
    return re.compile(r"(?i)(?<![\w.\\/:-])[a-z0-9][\w-]{0,62}\\{1,4}" + re.escape(user) + r"(?![\w\\/-]|\.\w)")


# The network name Windows gives a computer by itself.
WIN_NAME_RE = re.compile(r"\b(?:DESKTOP|LAPTOP|WIN)-(?=[A-Z0-9]*\d)[A-Z0-9]{7,11}\b")
# macOS keeps each account's temporary files in /var/folders/XX/ID/: the ID
# belongs to the account.
MAC_TMP_RE = re.compile(r"(?:/private)?/var/folders/[^/\s\"'\\]+/[^/\s\"'\\]+(?:/[TC0X](?![\w.-]))?")

# The address in ssh's own messages.
SSH_HOST_RE = re.compile(r"(?i)(\btimeout, server |\bconnect to host |\bconnection to |\bresolve hostname "
                         r"|\bconnection (?:closed|reset|refused|timed out) by )(?!localhost\b|127\.|<)"
                         r"((?:[a-z0-9-]+\.)+[a-z]{2,}|\[?[0-9a-f.:]{7,}\]?)"
                         r"(?=:? (?:not responding|port \d|closed|timed out|name or service|nodename|temporary failure))")


def _mask_steps(secrets):
    """(kind, function) of every masking step, in order: hosts and home
    directories first (a user name is part of both), then the users, then
    the generic patterns."""
    hosts = [("build-machine host", lambda t, v=v, r=r: re.sub(re.escape(v), lambda _m: r, t, flags=re.I))
             for v, r in secrets if r not in ("user", "~", NAME_REP, SECRET_REP, BRAND_REP)]
    keys = [("a token or key", lambda t, rx=_secret_re(v): rx.sub(SECRET_REP, t))
            for v, r in secrets if r == SECRET_REP]
    keys.append(("a token or key", lambda t: TOKEN_RE.sub(TOKEN_REP, t)))
    names = [("a real person's name", lambda t, v=v: re.sub(re.escape(v), NAME_REP, t, flags=re.I))
             for v, r in secrets if r == NAME_REP]
    brands = [("another company's brand", lambda t, v=v: re.sub(r"(?<![A-Za-z])" + re.escape(v) + r"(?![A-Za-z])", BRAND_REP, t, flags=re.I))
              for v, r in secrets if r == BRAND_REP]
    words = [v for v, r in secrets if r in (NAME_REP, BRAND_REP)]
    if words:  # a URL that holds a masked name or brand goes whole (user 2026-12-13)
        url_rx = re.compile(r"(?:https?://|www\.)[^\s<>\"'`)\]]+", re.I)
        word_rx = re.compile("|".join(re.escape(w) for w in words), re.I)
        urls = [("a link with a masked name", lambda t: url_rx.sub(lambda m: "[link removed]" if word_rx.search(m.group(0)) else m.group(0), t))]
    else:
        urls = []
    homes = [("home directory", lambda t, v=v: t.replace(v, "~")) for v, r in secrets if r == "~"]
    homes.append(("home directory", lambda t: HOME_RE.sub("~", t)))
    homes.append(("a macOS account's folder", lambda t: MAC_TMP_RE.sub("<tmp>", t)))
    homes += [("build-machine user", lambda t, rx=_win_user_re(v): rx.sub("user", t))
              for v, r in secrets if r == "user"]
    homes.append(("a computer's network name", lambda t: WIN_NAME_RE.sub(MACHINE_REP, t)))
    homes.append(("a machine named by ssh", lambda t: SSH_HOST_RE.sub(r"\1" + SERVER_REP, t)))
    users = [("build-machine user", lambda t, rx=_user_re(v): rx.sub("user", t))
             for v, r in secrets if r == "user"]
    return [*keys, *hosts, *homes, *users, *urls, *names, *brands,
            ("e-mail address", lambda t: EMAIL_RE.sub("<e-mail>", t)),
            ("private IP address", lambda t: PRIVATE_IP_RE.sub("<ip>", t))]


PRIVATE_KIND = "a private source"


def leave_out(text: str) -> str:
    """`text` without what mentions a private source (3.18): a JSON document
    without the list items, keys and strings that do (written again in its
    style: indent 1 when it spans lines, else one line), any other text
    without the lines that do."""
    if not P.mentions(text):
        return text
    body = text.strip()
    if body[:1] in ("{", "["):
        try:
            obj = json.loads(body)
        except ValueError:
            pass
        else:
            out = json.dumps(P.drop_json(obj), ensure_ascii=False, indent=1 if "\n" in body else None)
            return out + ("\n" if text.endswith("\n") else "")
    return P.drop_lines(text)


# Where the build accounts keep their checkouts on a machine's data disk:
# shown like a home folder, from day 43 on (older texts stay as published).
STORE_RE = re.compile(r"(?<![\w.-])/(?:data|srv)/build(?![\w-])")
STORE_FROM = "2026-12-23"
# How much room a build machine has left (the world builds' and the memory
# guard's lines): its state, no part of the diary, also from day 43 on.
FREE_RE = re.compile(r"(?i)(?<![\w.])\d[\d.,]*(?=\s?(?:[GT]i?B)\s+(?:of memory\s+)?free\b)")
_SERVERS: re.Pattern | bool | None = None


def _names_re(names) -> re.Pattern | bool:
    """Whole names, also in an address inside an address (`%2F%2FNAME`) and
    after a line break written as `\\n` in a log."""
    names = sorted((n for n in names if len(n) >= 3), key=len, reverse=True)
    return re.compile(r"(?i)(?:(?<![\w.-])|(?<=%[0-9a-f]{2})|(?<=%25[0-9a-f]{2})|(?<=\\[nrt]))(?:"
                      + "|".join(map(re.escape, names)) + r")(?![\w-])") if names else False


def _server_re() -> re.Pattern | None:
    """`mask_servers` of ocw-art.toml: names of servers that are not for the
    public (a test server), masked as "<server>" from day 43 on."""
    global _SERVERS
    if _SERVERS is None:
        names = tomllib.loads(C.CONFIG.read_text()).get("mask_servers", []) if C.CONFIG.is_file() else []
        _SERVERS = _names_re(names)
    return _SERVERS or None


def _since_43(text: str, day: str | None) -> str:
    if not day or day < STORE_FROM:
        return text
    rx = _server_re()
    text = FREE_RE.sub("<n>", STORE_RE.sub("~", text))
    return rx.sub(SERVER_REP, text) if rx else text


def mask(text: str, secrets=None, day: str | None = None) -> str:
    """`text` masked; `day`: its day (default: made now). From day 27 on
    what mentions a private source is left out first (3.18)."""
    if P.on(day):
        text = leave_out(text)
    for _, f in _mask_steps(secrets if secrets is not None else _secrets()):
        text = f(text)
    return _since_43(text, day)


def private_findings(text: str, secrets=None, day: str | None = None) -> list[tuple[int, str]]:
    """(line number, kind) of every private pattern in the text: what mask()
    would change. The values themselves are never reported."""
    steps = _mask_steps(secrets if secrets is not None else _secrets())
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        if P.on(day) and P.mentions(line):
            out.append((n, PRIVATE_KIND))
        for kind, f in steps:
            if f(line) != line and (n, kind) not in out:
                out.append((n, kind))
        if _since_43(line, day) != line:
            out.append((n, "a build account's folder, a machine's free space or a server that is not public"))
    return out
