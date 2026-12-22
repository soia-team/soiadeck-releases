---
trigger: always_on
description: Load on every task in the soia-team/soiadeck-releases repository
---
<!-- 生成物：真源在规则仓 projects/soiadeck-releases/agent-00-governance.md，改真源勿手改。source-sha256: 54ad4507f3c3783fe6f703364ee67a742e730c7d4930af7ae09099da96c58b42 -->

# SoiaDeck Releases governance and red lines

Language: rules and `AGENTS.md` are English; replies to the user, briefs, reports, PR descriptions and commit subjects stay Simplified Chinese, with technical terms, versions, paths and commands as-is. Code comments, logs and CLI output stay English.

## Roles and limits

1. **Three layers**: Owner (offline signing key custody, release authorization, public key rotation) -> **controller** (reviews PRs, merges `main`, executes offline-signed GitHub Release uploads under Owner authorization) -> **contributors / verifiers** (open PRs for tooling, docs or public key metadata only; never publish releases directly).
2. **Branch protection is mandatory**: `main` is the protected default branch on `soia-team/soiadeck-releases` (PR required, at least 1 approving review, stale reviews dismissed, CI `verify` required, no force-push, no branch deletion). Never push directly to `main`, never self-merge, and never change GitHub repository or branch protection settings without explicit Owner instruction.
3. **Pure distribution repository**: This repository holds only public verification keys (`keys/`), release-hygiene tooling (`tools/`), documentation (`README.md`, `AGENTS.md`) and GitHub Release binary assets (`releases/download/...`). Never add application source code, plugin source code or internal task boards here.

## Public-repo hygiene

4. **This repository is public**: Never commit Ed25519 private keys, signing passphrases, tokens, cookies, local machine paths (`/Users/<name>`), personal usernames, partner real names, internal private repository paths, private task-board identifiers or reference-project names into any tracked file, workflow or commit message.
5. **Clean git hygiene**: Never use `git add -A`, `git commit -a`, `git stash`, `git clean -fdx`, or `git reset --hard`. Commit exact scoped files with `git commit --only <files>`. Never hand-edit `.agents/rules/` or `.claude/rules/`; edit the source of truth in the rules repository and re-export.

## Verification and delivery

6. **Verify standalone**: Run `python3 tools/verify_repo.py` and `git diff --check` standalone and read raw exit codes before opening a PR.
