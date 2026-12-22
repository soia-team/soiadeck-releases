# SoiaDeck Releases (`soia-team/soiadeck-releases`)

Public distribution repository for signed SoiaDeck Desktop and CLI installers, channel manifests, and official Ed25519 verification public keys.

## Repository Map

- `keys/`: Official Ed25519 public verification keys and channel policy (public keys only).
- `tools/verify_repo.py`: Stdlib-only repository hygiene and boundary verification gate.
- `.github/workflows/ci.yml`: Automated PR and push verification workflow.
- `.agents/rules/`, `.claude/rules/`: Exported repository rules (never hand-edit; update the rule source and re-export).

## Run & Verify

```bash
python3 tools/verify_repo.py
git diff --check
```

## Mandatory Rules

Read `.agents/rules/agent-00-governance.md` and `.agents/rules/agent-10-release-signing.md` before making changes:

- **No release binaries in Git**: `.dmg`, `.zip`, `.tar.gz`, `.blockmap`, `.sig`, `.sha256` belong exclusively on GitHub Releases.
- **No private keys or secrets**: Ed25519 signing keys remain strictly offline outside Git, CI and logs.
- **Public hygiene**: Never commit local machine paths, personal usernames, private repo paths, internal task IDs or reference-project names.
- **Branch protection**: `main` requires pull requests, review approval and green `verify` CI. Commit exact scoped files with `git commit --only <files>`.
- **SemVer 2.0 & immutability**: Formal tags use `vX.Y.Z`, `vX.Y.Z-alpha.N`, or `vX.Y.Z-rc.N`; daily test builds use `<base>.dev.<YYYYMMDD>.<seq>`. Never overwrite published releases.
