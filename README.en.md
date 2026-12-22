<div align="center">

# SoiaDeck Releases

**Signed installers and update manifests only — binary distribution cleanly decoupled from source code**

Official public distribution repository for SoiaDeck Desktop (macOS arm64) and CLI; zero app source code, zero private keys, anonymous downloads with offline Ed25519 verification and atomic auto-update

English · [中文](README.md)

<p align="center">
  <img alt="platform" src="https://img.shields.io/badge/platform-macOS%20arm64-blue">
  <img alt="signing" src="https://img.shields.io/badge/signing-Ed25519%20Offline-brightgreen">
  <img alt="semver" src="https://img.shields.io/badge/versioning-SemVer%202.0-purple">
  <img alt="license" src="https://img.shields.io/github/license/soia-team/soiadeck-releases?color=blue">
</p>

</div>

---

## What It Solves

Attaching desktop binaries directly to a source or plugin repository bloats Git history, blocks anonymous auto-update while source code is private, and mixes desktop installers with plugin bundles. This repository serves as a **pure public distribution channel** so desktop apps and the `sode` CLI can fetch signed manifests, verify offline Ed25519 signatures and SHA-256 digests, apply atomic replacements, and roll back automatically on failure.

```mermaid
flowchart LR
    BUILD["SoiaDeck Build Pipeline\nDMG / ZIP / CLI archives"] --> SIGN["Offline Ed25519 Signing\nPrivate keys never touch Git or CI"]
    SIGN --> REL["soiadeck-releases\nGitHub Releases + manifest.json + .sig"]
    REL --> DESK["SoiaDeck Desktop\nCheck · Verify · Atomic Replace · Rollback"]
    REL --> CLI["sode CLI\nsode app update check / install"]
```

## What's Inside

| Asset / Path | Description | Storage |
|---|---|---|
| Desktop & CLI installers | Signed `.dmg`, `.zip`, `sode` CLI `.tar.gz`, and `.sha256` checksums | GitHub Releases (never in Git commits) |
| Update manifests & signatures | `manifest.json` paired with detached Ed25519 `manifest.json.sig` | GitHub Releases (e.g. `desktop-stable`) |
| [`keys/`](keys/README.md) | Official Ed25519 public verification keys, key IDs, channel bindings and revocation status | Tracked in Git |
| [`tools/verify_repo.py`](tools/verify_repo.py) | Repository hygiene and security gate (blocks binaries, private keys, local paths) | Tracked in Git |

## Non-Goals & Boundaries

- **No application source code**: Desktop, daemon, CLI and web code live in `soia-team/soiadeck`.
- **No plugin bundles**: Official external plugins live in [`soia-team/soiadeck-plugins`](https://github.com/soia-team/soiadeck-plugins) and are never mixed with desktop releases.
- **Zero private keys**: Ed25519 signing keys stay strictly offline outside Git, CI secrets and logs.
- **No internal governance assets**: Task boards, prototypes and internal reviews do not belong here.

## Versioning (SemVer 2.0)

| Release Type | Format | Example | Enters `desktop-stable` |
|---|---|---|---|
| Formal & prerelease milestones | `X.Y.Z` / `X.Y.Z-alpha.N` / `X.Y.Z-rc.N` | `0.0.1-alpha.1` → `0.0.1-rc.1` → `0.0.1` | Per channel release policy |
| Daily test builds | `<last-version>.dev.<YYYYMMDD>.<seq>` (UTC) | `0.0.1-alpha.0.dev.20261222.1` | **No** (test channel only; sorts strictly before the next milestone) |

- Leading zeros (e.g. `0.0.001`) and `+` build metadata are forbidden so SemVer ordering stays identical across Electron, npm, PyPI and the updater.
- Published tags and manifests are **immutable**; never overwrite shipped releases in place.

## Repository Layout

```text
soiadeck-releases/
├── README.md                  # Chinese overview
├── README.en.md               # English overview (this file)
├── AGENTS.md                  # Repository collaboration boundaries and gates
├── LICENSE                    # Apache-2.0 license
├── keys/
│   └── README.md              # Public verification key registry and rotation policy
├── tools/
│   └── verify_repo.py         # Hygiene and safety verification gate
├── .agents/rules/             # Exported rule copies (do not hand-edit)
├── .claude/rules/             # Exported rule copies (do not hand-edit)
└── .github/workflows/ci.yml   # PR / Push automated verification
```

## Quick Start & Verification

Run standalone before opening a PR and confirm exit code `0`:

```bash
python3 tools/verify_repo.py
git diff --check
```

## SoiaDeck Ecosystem

| Repository | Role | License |
|---|---|---|
| `soia-team/soiadeck` | Core daemon, desktop app, CLI and built-in workbench | Apache-2.0 |
| **`soia-team/soiadeck-releases`** (this repo) | Signed installers and auto-update channels | Apache-2.0 |
| [`soia-team/soiadeck-plugins`](https://github.com/soia-team/soiadeck-plugins) | Official external plugins and marketplace index | Apache-2.0 / MIT |
| `soia-team/soiadeck-relay` | Standalone zero-knowledge E2EE relay | Apache-2.0 |
| `soia-team/soiadeck-mobile` | Cross-platform mobile companion (iOS / Android / Web) | Apache-2.0 |

## License

Licensed under the [Apache License 2.0](LICENSE).
