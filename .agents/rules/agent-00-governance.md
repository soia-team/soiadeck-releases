---
trigger: always_on
description: Load on every task in the soia-team/soiadeck-releases repository
---
<!-- 生成物：真源在规则仓 projects/soiadeck-releases/agent-00-governance.md，改真源勿手改。source-sha256: 3dd25b3968e83a480ab49b194f3958375260a0512351ee26b5e98210b8c8ba5c -->

# SoiaDeck Releases governance and red lines

Language: rules and `AGENTS.md` are English; replies to the user, briefs, reports, PR descriptions and commit subjects stay Simplified Chinese, with technical terms, versions, paths and commands as-is. Code comments, logs and CLI output stay English.

## Roles and branch protection

1. **Clear authority**: Release key holders own offline Ed25519 signing keys, public key rotation and release publication; maintainers review and merge pull requests on `main`; contributors submit pull requests for docs, tooling or key metadata only.
2. **Branch protection is mandatory**: `main` on `soia-team/soiadeck-releases` requires pull requests, approving review, stale review dismissal, passing `verify` CI, and forbids force-push or branch deletion. Never push directly to `main`, never self-merge, and never alter branch protection without explicit owner instruction.
3. **Pure distribution repository**: This repository holds only public verification keys (`keys/`), release-hygiene tooling (`tools/`), documentation (`README.md`, `README.en.md`, `AGENTS.md`) and GitHub Release binary assets. Never add application source code, plugin source code or internal task boards here.

## Public-repo hygiene

4. **This repository is public**: Never commit Ed25519 private keys, signing passphrases, tokens, cookies, local machine paths (`/Users/<name>`), personal usernames, private repository paths, internal task IDs or reference-project names into any tracked file, workflow or commit message.
5. **Clean git and rules hygiene**: Never use `git add -A`, `git commit -a`, `git stash`, `git clean -fdx`, or `git reset --hard`. Commit exact scoped files with `git commit --only <files>`. Never hand-edit `.agents/rules/` or `.claude/rules/`; update the source rule set and re-export.
6. **Verify standalone**: Run `python3 tools/verify_repo.py` and `git diff --check` standalone and verify exit code `0` before opening a PR.
