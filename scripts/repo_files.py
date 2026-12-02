"""Shared helpers for the repository checks: the file list, path patterns and the [contract] table.

Adapted from claude-session-control (MIT).
"""

from __future__ import annotations

import subprocess
import tomllib
from fnmatch import fnmatchcase
from pathlib import Path

SKIPPED_DIRS = {".git", "__pycache__", "node_modules", ".claude"}
MAP = "docs/features.toml"


def repo_files(root: Path) -> list[str]:
    """Files of the repository at root (tracked, or new and not ignored), as posix paths relative to it."""
    out = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        capture_output=True, check=True,
    ).stdout.decode("utf-8")
    return sorted(p for p in out.split("\0") if p and (root / p).exists())


def matches(pattern: str, path: str) -> bool:
    """True when path matches pattern segment by segment; `*` never crosses a `/`."""
    want = pattern.strip("/").split("/")
    have = path.split("/")
    return len(want) == len(have) and all(fnmatchcase(h, w) for h, w in zip(have, want))


def expand(pattern: str, files: list[str]) -> list[str]:
    """The files a pattern names: itself, the files under it when it is a folder, or its glob."""
    pattern = pattern.strip("/")
    if pattern in files:
        return [pattern]
    under = [f for f in files if f.startswith(pattern + "/")]
    if under:
        return under
    return [f for f in files if matches(pattern, f)]


def read_contract(root: Path) -> tuple[dict, list[str]]:
    """The [contract] table of docs/features.toml with its defaults, and one problem per bad value.

    default_branch is the branch scripts/check compares against (None: find it from git).
    record_patterns and evidence_patterns name the Markdown files that are records or evidence
    (none by default, so every document is live).
    """
    contract: dict = {"default_branch": None, "record_patterns": [], "evidence_patterns": []}
    path = root / MAP
    if not path.is_file():
        return contract, []
    table = tomllib.loads(path.read_text(encoding="utf-8")).get("contract", {})
    problems: list[str] = []
    if not isinstance(table, dict):
        problems.append(f"contract is not a table; fix: write it as a [contract] table in {MAP}, or delete it")
        table = {}
    for key, value in table.items():
        if key not in contract:
            problems.append(f"[contract] has the unknown key {key!r}; fix: rename it to one of "
                            f"{', '.join(contract)} in {MAP}, or delete it")
        elif key == "default_branch":
            if isinstance(value, str) and value.strip():
                contract[key] = value.strip()
            else:
                problems.append(f"[contract] default_branch must be a branch name; "
                                f"fix: set default_branch = \"<branch>\" in {MAP}, or delete it")
        elif isinstance(value, list) and all(isinstance(v, str) for v in value):
            contract[key] = list(value)
        else:
            problems.append(f"[contract] {key} must be a list of strings; "
                            f"fix: write {key} = [\"...\"] in {MAP}, or delete it")
    return contract, problems
