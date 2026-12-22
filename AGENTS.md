# SoiaDeck Releases (`soia-team/soiadeck-releases`)

`soia-team/soiadeck-releases` is the public signed binary distribution repository for the SoiaDeck desktop application and CLI. It serves immutable GitHub Release artifacts (`.dmg`, `.zip`, `.tar.gz`, `.sha256`, `manifest.json`, `.sig`) for anonymous download and in-app / CLI automatic updates, while keeping application source code, plugin source code and internal development governance strictly out of this repository.

## Language

This file and `.agents/rules/` are English. Reply to the user and write briefs, reports, PR descriptions and commit subjects in Simplified Chinese; keep technical terms, version strings, paths and commands in English. Code comments, logs and CLI output stay English.

## Repository map

- `keys/`: public Ed25519 release verification key metadata and channel bindings (public keys only; never private keys).
- `tools/verify_repo.py`: stdlib-only repository hygiene gate (blocks binaries, private keys, local paths, symlinks and forbidden internal identifiers).
- `.github/workflows/ci.yml`: PR and `main` verification workflow (`verify`).
- `.agents/rules/`, `.claude/rules/`: exported project rules (source of truth is `projects/soiadeck-releases/` in the rules repository; never hand-edit).
- GitHub Releases (`releases/download/...`): the sole home for signed DMG/ZIP/CLI archives, `manifest.json`, `.sig` files and published release notes.

## Versioning policy (aligned with SemVer 2.0)

- Milestone releases: `X.Y.Z`, `X.Y.Z-alpha.N`, `X.Y.Z-rc.N` (no leading zeros, no `+` metadata; tags prefixed with `v`, e.g. `v0.0.1-alpha.1`).
- Daily / test builds: `<base>.dev.<YYYYMMDD>.<seq>` (UTC date, e.g. `0.0.1-alpha.0.dev.20261222.1`), strictly ordered before the next milestone release; never uploaded to `desktop-stable`.

## Run and verify

Run every command standalone and read its raw exit code:

```bash
python3 tools/verify_repo.py
git diff --check
```

## Never

- **Commit `.dmg`, `.zip`, `.tar.gz`, `.blockmap`, `.sig`, `.sha256` release binaries to Git history**. Release files belong strictly on GitHub Releases.
- **Read, print, commit, log or embed Ed25519 private keys, signing passphrases or tokens** anywhere in this repository or CI workflows.
- **Upload placeholder-signed or unverified manifests**, or publish any release without explicit Owner authorization and `--strict-release` verification.
- **Overwrite or delete already-published release tags**. Ship a higher version or publish a revocation entry instead.
- **Add application source code, plugin source code (`soiadeck-plugins`), or internal task-board files (`soiadeck-docs`)** to this repository.
- **Commit local machine paths, personal usernames, partner real names, internal private repository paths, private task-board IDs or reference-project names**. This repository is public.
- **Push directly to `main`, self-merge, or change branch protection settings**. `main` is protected (PR + 1 approving review + `verify` CI + no force-push + no deletion). Commit exact scoped files with `git commit --only <files>`.
- **Hand-edit `.agents/rules/` or `.claude/rules/`**. Edit the source of truth in the rules repository and re-export.
