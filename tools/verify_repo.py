#!/usr/bin/env python3
"""Stdlib-only hygiene and boundary gate for soia-team/soiadeck-releases."""

from __future__ import annotations

import base64
import hashlib
import json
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
    "keys/stable-ed25519.pub.pem",
    "keys/stable-backup-ed25519.pub.pem",
    "keys/stable-public-keys.json",
    "tools/verify_repo.py",
    ".github/workflows/ci.yml",
)

ED25519_SPKI_PREFIX = bytes.fromhex("302a300506032b6570032100")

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

    verify_stable_public_keys(errors)

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        print(f"VERIFY_REPO: FAIL ({len(errors)} errors)", file=sys.stderr)
        return 1

    print(f"VERIFY_REPO: OK ({len(files)} files checked)")
    return 0


def _decode_ed25519_spki(pem_text: str) -> bytes | None:
    lines = [ln.strip() for ln in pem_text.strip().splitlines() if ln.strip()]
    if len(lines) < 3 or lines[0] != "-----BEGIN PUBLIC KEY-----" or lines[-1] != "-----END PUBLIC KEY-----":
        return None
    try:
        der = base64.b64decode("".join(lines[1:-1]), validate=True)
    except Exception:
        return None
    if len(der) != 44 or not der.startswith(ED25519_SPKI_PREFIX):
        return None
    return der


def verify_stable_public_keys(errors: list[str]) -> None:
    json_path = ROOT / "keys/stable-public-keys.json"
    if not json_path.is_file():
        return
    try:
        data = json.loads(json_path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"invalid keys/stable-public-keys.json: {exc}")
        return
    if not isinstance(data, dict) or len(data) < 2:
        errors.append("keys/stable-public-keys.json must register primary and backup Ed25519 keys")
        return
    roles: dict[str, str] = {}
    for key_id, entry in data.items():
        if not isinstance(entry, dict):
            errors.append(f"invalid key entry for {key_id}")
            continue
        pem = entry.get("public_key_pem")
        role = entry.get("role")
        if not isinstance(pem, str):
            errors.append(f"missing public_key_pem for {key_id}")
            continue
        der = _decode_ed25519_spki(pem)
        if der is None:
            errors.append(f"invalid Ed25519 SPKI PEM for {key_id}")
            continue
        fp = hashlib.sha256(der).hexdigest()[:12]
        if not key_id.endswith(f"-{fp}"):
            errors.append(f"key_id fingerprint mismatch for {key_id} (expected suffix -{fp})")
        if isinstance(role, str):
            roles[role] = pem.strip()
    for role, fname in (("primary", "keys/stable-ed25519.pub.pem"), ("backup", "keys/stable-backup-ed25519.pub.pem")):
        p = ROOT / fname
        if not p.is_file():
            continue
        if role not in roles:
            errors.append(f"keys/stable-public-keys.json missing role={role}")
        elif p.read_text(encoding="utf-8").strip() != roles[role]:
            errors.append(f"{fname} does not match keys/stable-public-keys.json role={role}")


if __name__ == "__main__":
    raise SystemExit(main())
