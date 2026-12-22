<div align="center">

# SoiaDeck Releases

**Official public signed binary distribution repository for SoiaDeck Desktop and CLI**

Hosts immutable signed installers, update manifests and public verification keys with zero application source code

English · [中文](README.md)

<p align="center">
  <img alt="platform" src="https://img.shields.io/badge/platform-macOS%20arm64-blue">
  <img alt="signing" src="https://img.shields.io/badge/signing-Ed25519%20Offline-brightgreen">
  <img alt="license" src="https://img.shields.io/github/license/soia-team/soiadeck-releases?color=blue">
</p>

</div>

---

## Contents

This repository contains no application or plugin source code. It provides:
- **GitHub Release assets**: signed desktop `.dmg` / `.zip`, CLI `.tar.gz`, `.sha256` checksums, `manifest.json` and detached Ed25519 `.sig` files;
- **`keys/`**: official Ed25519 public verification keys and channel policy (public keys only; never private keys);
- **`tools/verify_repo.py`**: stdlib-only repository hygiene gate.

## Versioning Policy (SemVer 2.0)

- **Milestone releases**: `X.Y.Z`, `X.Y.Z-alpha.N`, `X.Y.Z-rc.N` (no leading zeros, no `+` metadata; Git tag `v<version>`, e.g. `v0.0.1-alpha.1`).
- **Daily test builds**: `<base>.dev.<YYYYMMDD>.<seq>` (UTC date, e.g. `0.0.1-alpha.0.dev.20261222.1`), strictly ordered before the next milestone and never published to `desktop-stable`.

## Update Channels

| Channel | Manifest URL Pattern | Notes |
|---|---|---|
| `stable` | `releases/download/desktop-stable/manifest.json` (+ `.sig`) | Stable channel verified against official release public keys |
| `test` | Explicitly configured on test builds only | Preview validation isolated from stable users |

## Local Verification

```bash
python3 tools/verify_repo.py
git diff --check
```

## License

Licensed under [Apache License 2.0](LICENSE).
