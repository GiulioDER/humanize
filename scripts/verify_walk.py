"""Run every ```verify block of every verify/<id>.md file, from the repository root.

Adapted from claude-session-control (MIT).

Run: python scripts/verify_walk.py [id ...]          (exit 1 when a block fails)
     python scripts/verify_walk.py --report FILE     (also write a Markdown report of failures)

Each block runs in `bash -eo pipefail`, so a failing command or pipe fails the block. On Windows
that is Git Bash, found from git on PATH, never the WSL launcher in System32; set BASH to a bash
executable to choose another. Steps that need a person, a desktop app, a login or live data are
prose in the verify file, not ```verify blocks, and are not run here.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Callable, Mapping
from textwrap import indent

ROOT = Path(__file__).resolve().parent.parent
BLOCK = re.compile(r"^```verify\s*\n(.*?)^```\s*$", re.MULTILINE | re.DOTALL)
TIMEOUT_S = 600
TAIL_LINES = 40


def _under_system32(path: str, environ: Mapping[str, str]) -> bool:
    root = environ.get("SystemRoot") or environ.get("SYSTEMROOT") or r"C:\Windows"
    system32 = root.replace("\\", "/").rstrip("/").lower() + "/system32/"
    return path.replace("\\", "/").lower().startswith(system32)


def resolve_bash(platform: str = sys.platform, environ: Mapping[str, str] = os.environ,
                 which: Callable[[str], str | None] = shutil.which) -> str:
    """The bash that runs the blocks. On Windows, "bash on PATH" can be the WSL launcher in
    System32, which fails when WSL has no distribution, so Git Bash is looked for first."""
    if platform != "win32":
        found = which("bash")
        if found:
            return found
        raise SystemExit("bash was not found on PATH; install bash to run the verify blocks.")
    explicit = environ.get("BASH")
    if explicit:
        if _under_system32(explicit, environ):
            raise SystemExit(f"BASH names the WSL launcher ({explicit}); set BASH to Git Bash instead.")
        return explicit
    git = which("git")
    if git:
        folder = Path(git).parent
        for root in (folder.parent, folder.parent.parent):
            for relative in ("bin/bash.exe", "usr/bin/bash.exe"):
                if (root / relative).is_file():
                    return str(root / relative)
    for folder in environ.get("PATH", "").split(os.pathsep):
        candidate = Path(folder) / "bash.exe"
        if folder and candidate.is_file() and not _under_system32(str(candidate), environ):
            return str(candidate)
    raise SystemExit("Git Bash was not found: install Git for Windows, or set BASH to a bash executable.")


def walk(root: Path, only: list[str]) -> list[tuple[str, str, str]]:
    """(verify file, block, output) for each block that failed."""
    bash = resolve_bash()
    failures = []
    for path in sorted((root / "verify").glob("*.md")):
        if only and path.stem not in only:
            continue
        for block in BLOCK.findall(path.read_text(encoding="utf-8")):
            run = subprocess.run(
                [bash, "-eo", "pipefail", "-c", block], cwd=root,
                capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=TIMEOUT_S,
            )
            status = "ok" if run.returncode == 0 else f"FAILED ({run.returncode})"
            print(f"{path.relative_to(root).as_posix()}: {status}")
            if run.returncode != 0:
                out = (run.stdout + run.stderr)[-3000:]
                print(f"  block:\n{indent(block, '    ')}  last {TAIL_LINES} lines of output:")
                print(indent("\n".join(out.splitlines()[-TAIL_LINES:]), "    "))
                failures.append((path.relative_to(root).as_posix(), block, out))
    return failures


def main(argv: list[str]) -> int:
    report = None
    if "--report" in argv:
        at = argv.index("--report")
        report = Path(argv[at + 1])
        argv = argv[:at] + argv[at + 2:]
    failures = walk(ROOT, argv)
    if report is not None:
        parts = [f"## {name}\n\n```\n{block}```\n\nOutput (last 3000 characters):\n\n```\n{out}\n```\n"
                 for name, block, out in failures]
        report.write_text("\n".join(parts), encoding="utf-8")
    print(f"{len(failures)} verify blocks failed.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
