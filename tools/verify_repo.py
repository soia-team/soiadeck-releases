#!/usr/bin/env python3
"""Stdlib-only hygiene and boundary gate for soia-team/soiadeck-releases."""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = (
    "AGENTS.md",
    "README.md",
    "README.en.md",
    "LICENSE",
    ".gitignore",
    "keys/README.md",
    "tools/verify_repo.py",
    ".github/workflows/ci.yml",
)

FORBIDDEN_EXTENSIONS = (
    ".dmg",
    ".zip",
    ".tar.gz",
    ".tgz",
    ".whl",
    ".blockmap",
    ".sig",
    ".sha256",
    ".key",
    ".p12",
    ".p8",
)

PRIVATE_KEY_MARKERS = (
    "BEGIN PRIVATE KEY",
    "BEGIN EC PRIVATE KEY",
    "BEGIN RSA PRIVATE KEY",
    "BEGIN OPENSSH PRIVATE KEY",
    "BEGIN ENCRYPTED PRIVATE KEY",
)

PRIVATE_RULE_MARKERS = (
    "soia-private-ai-agent-rules",
)

FORBIDDEN_CLOSED_SOURCE_RE = re.compile(
    r"(?:^|/)(?:soiadeck-)?(?:account|relay)(?:[-_.]|$)",
    re.IGNORECASE,
)

LOCAL_PATH_RE = re.compile(
    r"(?:/Users/[A-Za-z0-9._-]+/|/home/[A-Za-z0-9._-]+/|[A-Za-z]:\\Users\\)"
)
PRIVATE_GOAL_RE = re.compile(r"\bG0\.0\.4\.\d+(?:\.\d+)*\b")


def tracked_files() -> list[Path]:
    proc = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files", "-z"],
        capture_output=True,
        check=True,
    )
    items = [p for p in proc.stdout.decode("utf-8").split("\0") if p]
    if items:
        return [ROOT / item for item in items]
    # Fallback before initial commit: walk working tree excluding .git
    found: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in (".git", "__pycache__")]
        for fname in filenames:
            found.append(Path(dirpath) / fname)
    return found


def main() -> int:
    errors: list[str] = []

    for rel in REQUIRED_FILES:
        p = ROOT / rel
        if not p.is_file() or p.is_symlink():
            errors.append(f"missing required regular file: {rel}")

    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in (".git", "__pycache__")]
        rel_dir = Path(dirpath).relative_to(ROOT).as_posix()
        for d in dirnames:
            rel_entry = d if rel_dir == "." else f"{rel_dir}/{d}"
            if FORBIDDEN_CLOSED_SOURCE_RE.search(rel_entry):
                errors.append(f"forbidden closed-source directory in public release repo: {rel_entry}")
        for fname in filenames:
            rel_entry = fname if rel_dir == "." else f"{rel_dir}/{fname}"
            if FORBIDDEN_CLOSED_SOURCE_RE.search(rel_entry):
                errors.append(f"forbidden closed-source artifact in public release repo: {rel_entry}")

    files = tracked_files()
    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        if path.is_symlink():
            errors.append(f"symlink not allowed: {rel}")
            continue
        lower = rel.lower()
        for ext in FORBIDDEN_EXTENSIONS:
            if lower.endswith(ext):
                errors.append(f"forbidden binary/signature/key extension in Git: {rel}")
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"non-UTF-8 binary file committed to Git: {rel}")
            continue
        if rel != "tools/verify_repo.py":
            for marker in PRIVATE_KEY_MARKERS:
                if marker in text:
                    errors.append(f"private key header detected in {rel}: {marker}")
            for marker in PRIVATE_RULE_MARKERS:
                if marker in text:
                    errors.append(f"private rules marker detected in {rel}: {marker}")
            if LOCAL_PATH_RE.search(text):
                errors.append(f"local machine absolute path detected in {rel}")
            if PRIVATE_GOAL_RE.search(text):
                errors.append(f"internal private goal node ID detected in {rel}")

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        print(f"VERIFY_REPO: FAIL ({len(errors)} errors)", file=sys.stderr)
        return 1

    print(f"VERIFY_REPO: OK ({len(files)} files checked)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
