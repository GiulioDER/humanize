"""Check the repository's Markdown documents.

Adapted from claude-session-control (MIT).

Run: python scripts/doc_check.py   (exit 1 on any problem)

- every Markdown file has a kind by rule: a record when it matches [contract] record_patterns in
  docs/features.toml, evidence when it matches evidence_patterns, and live otherwise (both lists
  are empty by default). A pattern ending in / is a path prefix, a pattern with a / is a glob on
  the whole path, and a pattern without one is a glob on the file name. Every record carries its
  banner in its first five lines (CHANGELOG.md excepted);
- in a live document, no relative link points at a file that does not exist;
- in a live document, no path in backticks names a file that does not exist, unless
  docs/doc-check-allowlist.toml lists it with a reason. A backticked span counts as a path only
  when it has no whitespace and its first segment is a top-level file or directory of the
  repository, so `origin/main` or `application/json` is not one.

Every problem ends with "; fix: " and the one change that removes it.
"""

from __future__ import annotations

import posixpath
import re
import sys
import tomllib
from fnmatch import fnmatchcase
from pathlib import Path, PurePosixPath

sys.path.insert(0, str(Path(__file__).parent))

from repo_files import MAP, expand, matches, read_contract, repo_files  # noqa: E402 the path line above makes the sibling module importable

ROOT = Path(__file__).resolve().parent.parent
ALLOWLIST = "docs/doc-check-allowlist.toml"
BANNER = "This is a record, true as of"
FENCE = re.compile(r"^(```|~~~)")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
CODE_SPAN = re.compile(r"`([^`\n]+)`")


def prose_lines(text: str):
    """(line number, line) outside fenced code blocks."""
    fenced = False
    for n, line in enumerate(text.splitlines(), 1):
        if FENCE.match(line.lstrip()):
            fenced = not fenced
            continue
        if not fenced:
            yield n, line


def clean(span: str) -> str:
    """The span without an anchor, a :line suffix or a trailing /."""
    return re.sub(r":\d+$", "", span.split("#")[0]).rstrip("/")


def path_candidate(span: str, top: set[str]) -> str | None:
    """The repository path a code span names, or None when it is not a repository path."""
    if re.search(r"\s", span):
        return None
    span = clean(span)
    return span if span.split("/")[0] in top else None


def matches_rule(pattern: str, doc: str) -> bool:
    """True when a record or evidence pattern names doc: a prefix, a path glob or a name glob."""
    if pattern.endswith("/"):
        return doc.startswith(pattern)
    if "/" in pattern:
        return doc == pattern or matches(pattern, doc)
    return fnmatchcase(PurePosixPath(doc).name, pattern)


def kind_of(doc: str, contract: dict) -> str:
    """record, evidence or live, by the [contract] patterns; live when no pattern names doc."""
    if any(matches_rule(p, doc) for p in contract["record_patterns"]):
        return "record"
    if any(matches_rule(p, doc) for p in contract["evidence_patterns"]):
        return "evidence"
    return "live"


def check(root: Path = ROOT) -> list[str]:
    files = repo_files(root)
    docs = [f for f in files if f.endswith(".md")]
    problems: list[str] = []

    contract = read_contract(root)[0]
    top = {f.split("/")[0] for f in files}

    allowed: dict[str, bool] = {}
    if (root / ALLOWLIST).is_file():
        allow = tomllib.loads((root / ALLOWLIST).read_text(encoding="utf-8")).get("allow", [])
        for entry in allow:
            if not str(entry.get("reason", "")).strip():
                problems.append(f"{ALLOWLIST}: {entry.get('path')} has no reason; "
                                f"fix: add reason = \"<why the path is not in the repository>\" to its entry")
            allowed[entry.get("path")] = False

    texts = {doc: (root / doc).read_text(encoding="utf-8") for doc in docs}
    kinds = {doc: kind_of(doc, contract) for doc in docs}

    for doc in docs:
        text = texts[doc]
        kind = kinds[doc]
        if kind == "record" and PurePosixPath(doc).name != "CHANGELOG.md" \
                and BANNER not in "\n".join(text.splitlines()[:5]):
            problems.append(f"{doc}: a record needs the banner '{BANNER} <date>' in its first five lines; "
                            f"fix: add '{BANNER} <date>; the code may have moved on.' as one of its first five lines")

        for n, line in prose_lines(text) if kind == "live" else ():
            for target in LINK.findall(line):
                if re.match(r"^[a-z]+:|^#", target):
                    continue
                path = posixpath.normpath(posixpath.join(posixpath.dirname(doc), target.split("#")[0]))
                if path.startswith("..") or not expand(path, files):
                    problems.append(f"{doc}:{n}: broken link to {target}; fix: point the link at a file that exists, or remove it")
            for span in CODE_SPAN.findall(line):
                if clean(span) in allowed:
                    allowed[clean(span)] = True
                    continue
                path = path_candidate(span, top)
                if path is not None and not expand(path, files):
                    problems.append(f"{doc}:{n}: `{span}` names no file in the repository; "
                                    f"fix: correct the path, or add it with a reason to {ALLOWLIST}")

    for path, used in allowed.items():
        if not used:
            problems.append(f"{ALLOWLIST}: {path} is no longer named by any document; fix: delete its entry")
    return problems


def main() -> int:
    problems = check()
    for p in problems:
        print(f"doc check: {p}")
    print("doc check: " + (f"{len(problems)} problems" if problems else "clean"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
