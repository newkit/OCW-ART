"""Private sources (ART-PROJECT 3.16, 3.18): never collected, never shown.

Some work of the project happens in places the diary does not show. Nothing
of them is read into the journal, the archive, the videos or the site – no
counts either – and from day 27 (2026-12-07, REPO_FROM) on a line, prompt or
commit that mentions one is left out entirely (`mentions`, `drop_lines`,
`drop_json`, applied by ocwart/mask.py and the journal).

What is private is configured only in the git-ignored ocw-art.toml, never in
this repository:

    private_repo = "PATH"           # a private checkout (relative to this one);
                                    # its deploy kit publishes, its test-output
                                    # is never an archive source
    mask_private_repos = ["OWNER/NAME", ...]   # names whose mentions are left out

OCW_ART_PRIVATE_DIR overrides `private_repo`.
"""

from __future__ import annotations

import os
import re
import tomllib
from pathlib import Path

from . import core as C

REPO_FROM = "2026-12-07"


def _conf() -> dict:
    if not C.CONFIG.is_file():
        return {}
    try:
        return tomllib.loads(C.CONFIG.read_text())
    except tomllib.TOMLDecodeError as e:
        raise SystemExit(f"{C.CONFIG.name}: {e}") from None


def private_dir() -> Path | None:
    """The private checkout (OCW_ART_PRIVATE_DIR, else `private_repo` in
    ocw-art.toml), or None."""
    env = os.environ.get("OCW_ART_PRIVATE_DIR")
    if env:
        return Path(env).expanduser().resolve()
    v = _conf().get("private_repo")
    return (C.ART / Path(v).expanduser()).resolve() if v else None


# Compiled patterns of the configured names; tests set it directly.
_RES: list[re.Pattern] | None = None


def name_res(names: list[str]) -> list[re.Pattern]:
    """The patterns that mean the repository OWNER/NAME: OWNER/NAME (also in
    a github.com URL and with .git), NAME.git, its checkout paths
    (~/src/NAME, ~/NAME, /home/U/src/NAME, /Users/U/src/NAME, ../NAME,
    X:\\src\\NAME), NAME next to "repo" / "repository", its build-machine
    checkouts (NAME-BRANCH/…) and a title that begins with NAME and a word.
    The bare NAME is not matched: it may also be a public program's name."""
    out = []
    for full in names:
        if "/" not in full:
            continue
        owner, name = (re.escape(x) for x in full.strip("/").split("/", 1))
        out += [
            re.compile(r"(?i)(?<![\w-])" + owner + "/" + name + r"(?![\w-])"),
            re.compile(r"(?i)(?<![\w./])" + name + r"\.git(?![\w-])"),
            re.compile(r"(?i)(?:~/(?:src/)?|(?:/home|/Users)/[^/\s]+/(?:src/)?|(?<![\w.])\.\./"
                       r"|\b[A-Za-z]:(?:\\\\|\\|/)src(?:\\\\|\\|/))" + name + r"(?![\w-])"),
            re.compile(r"(?i)\b(?:repo|repository)\s+`?" + name + r"(?![\w-])"),
            re.compile(r"(?i)(?<![\w./-])`?" + name + r"`?\s+(?:git(?:hub)?\s+)?(?:repo|repository)\b"),
            # Its checkouts on the build machines (NAME-BRANCH/target, the
            # janitor's rows); a public program's path never has NAME-X/.
            re.compile(r"(?i)(?<![\w./-])" + name + r"-[\w.-]+(?=[/\\])"),
            # … and named in a sentence of the clean-up log ("no checkout
            # NAME-BRANCH", with nothing after it).
            re.compile(r"(?i)\b(?:checkout|worktree)s?:?\s+[`'\"]?" + name + r"-\w[\w.-]*"),
            # … and under a home folder with nothing after it
            # (~/src/NAME-BRANCH at a line's end, day 50).
            re.compile(r"(?i)(?:~/(?:src/)?|(?:/home|/Users)/[^/\s]+/(?:src/)?)" + name + r"-\w[\w.-]*"),
            # A title that begins with NAME and a word ("NAME workshop
            # redirect": an agent job, a task, a table cell); a command
            # ("NAME --listen", "-p NAME") or "NAME:" stays.
            re.compile(r"(?im)(?:^|\|\s*|\"\s*|\b(?:agent|coordination|task):\s*)`?" + name
                       + r"`?\s+(?=[a-z])"),
        ]
    return out


# Mentions without a name (3.18, extended for day 27): "the private repo",
# "privare repo" (typed so), "private hosting repository", "mask private
# repo name", "art-mask-private". Not the config keys (mask_private_repos).
GENERIC_RES = [
    re.compile(r"(?i)\bpriva[a-z]*\s+(?:[a-z-]+\s+)?repo(?:s|sitory|sitories)?\b"),
    re.compile(r"(?i)\bmask(?:ing|ed)?[-\s]+(?:the\s+)?private\b"),
]


def _res() -> list[re.Pattern]:
    global _RES
    if _RES is None:
        _RES = name_res([n for n in _conf().get("mask_private_repos", []) if isinstance(n, str)])
    return _RES


def on(day: str | None) -> bool:
    """Whether mentions are left out of a text of `day` (None: made now).
    Day 26 (2026-12-06) and earlier stay as published."""
    return day is None or day >= REPO_FROM


def mentions(text: str) -> bool:
    """Whether `text` mentions a private repository."""
    d = private_dir()
    if d is not None and str(d) in text:
        return True
    return any(rx.search(text) for rx in (*_res(), *GENERIC_RES))


def drop_lines(text: str) -> str:
    """`text` without the lines that mention a private repository."""
    if not mentions(text):
        return text
    return "".join(line for line in text.splitlines(keepends=True) if not mentions(line))


def drop_json(obj):
    """`obj` without what mentions a private repository: a list item that
    mentions one anywhere is left out, a dict key that does is left out,
    any other string that does becomes ""."""
    if isinstance(obj, list):
        return [drop_json(x) for x in obj if not mentions(_flat(x))]
    if isinstance(obj, dict):
        return {k: drop_json(v) for k, v in obj.items() if not mentions(str(k))}
    if isinstance(obj, str) and mentions(obj):
        return ""
    return obj


def _flat(x) -> str:
    if isinstance(x, dict):
        return "\n".join(f"{k}\n{_flat(v)}" for k, v in x.items())
    if isinstance(x, list):
        return "\n".join(_flat(v) for v in x)
    return str(x)
