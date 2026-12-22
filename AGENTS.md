# SoiaDeck Releases (`soia-team/soiadeck-releases`)

Public signed binary distribution repository for the SoiaDeck desktop application and CLI.

## Language

This file is English. Write PR descriptions and commit subjects in Simplified Chinese; keep technical terms, version strings, paths and commands in English. Code comments, logs and CLI output stay English.

## Repository map

- `keys/`: public Ed25519 release verification key metadata and channel bindings (public keys only; never private keys).
- `tools/verify_repo.py`: stdlib-only hygiene gate (blocks binaries, private keys, local paths and symlinks).
- `.github/workflows/ci.yml`: PR and `main` verification workflow (`verify`).
- GitHub Releases (`releases/download/...`): the sole home for signed DMG/ZIP/CLI archives, `manifest.json`, `.sig` files and release notes.

## Versioning policy (SemVer 2.0)

- Milestone releases: `X.Y.Z`, `X.Y.Z-alpha.N`, `X.Y.Z-rc.N` (no leading zeros, no `+` metadata; tags prefixed with `v`, e.g. `v0.0.1-alpha.1`).
- Daily / test builds: `<base>.dev.<YYYYMMDD>.<seq>` (UTC date, e.g. `0.0.1-alpha.0.dev.20261222.1`), strictly ordered before the next milestone and never uploaded to `desktop-stable`.

## Boundaries

- **No release binaries in Git history**: Never commit `.dmg`, `.zip`, `.tar.gz`, `.blockmap`, `.sig` or `.sha256` files to Git; they belong exclusively on GitHub Releases.
- **Offline signing only**: Never read, print, commit, log or embed Ed25519 private keys, signing passphrases or tokens.
- **Strict verification & immutable tags**: Never upload placeholder-signed or unverified manifests; never overwrite or delete an already-published release tag.
- **Keep code out**: Never add application source code, plugin source code or internal planning documents here.
- **Public hygiene**: Never commit local machine absolute paths (`/Users/<name>`), personal usernames or internal task IDs. Keep `README.md` (Chinese) and `README.en.md` (English) aligned.
- **Protected `main`**: Always work on feature branches and submit PRs (`verify` CI + 1 approving review required, no force-push, no deletion). Commit exact scoped files with `git commit --only <files>`.

## Verification

```bash
python3 tools/verify_repo.py
git diff --check
```
