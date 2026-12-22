---
trigger: always_on
description: Load when publishing, verifying, rotating keys, or changing release metadata in soia-team/soiadeck-releases
---
<!-- 生成物：真源在规则仓 projects/soiadeck-releases/agent-10-release-signing.md，改真源勿手改。source-sha256: 6f2603efb21fb4b68d0800f84039a2ba45c27de71bd96eca5f7941b1bb3a0c4d -->

# SoiaDeck release signing, versioning and immutability rules

## Binary and signature boundaries

1. **No release binaries in Git history**: Never commit `.dmg`, `.zip`, `.tar.gz`, `.blockmap`, `.sig`, or `.sha256` release bundles into Git commits. All release artifacts and detached signatures belong exclusively on GitHub Releases.
2. **Offline signing only**: Ed25519 private keys live strictly offline on Owner-controlled custody outside all Git repositories, CI secrets, logs and chat transcripts. Never read, print, copy or embed private key contents.
3. **Public keys only under `keys/`**: Tracked key files under `keys/` must contain only Ed25519 public keys, key IDs, channel bindings and revocation status. Rotating or revoking a key requires explicit Owner authorization.

## Versioning and immutability

4. **Strict SemVer 2.0 (aligned with SoiaCode)**:
   - Published milestone tags accept only `vX.Y.Z`, `vX.Y.Z-alpha.N`, or `vX.Y.Z-rc.N` (no leading zeros such as `0.0.001`, no `+` build metadata).
   - Daily / test builds use `<base>.dev.<YYYYMMDD>.<seq>` (e.g. `0.0.1-alpha.0.dev.20261222.1`) and never create stable GitHub Releases or rewrite stable channel manifests.
5. **Strict manifest verification before publish**: Every uploaded release must pass `update_manifest.js verify --strict-release` (valid Ed25519 signature, zero placeholder signatures, monotonic `sequence`, verified artifact SHA-256 and archive inspection) before publishing to a channel release (`desktop-stable`, etc.).
6. **Immutable published tags**: Never overwrite or delete an already-published version tag or silently alter release notes of a shipped version; ship a higher version or publish a revocation entry instead.
