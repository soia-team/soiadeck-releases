# Release Verification Public Keys

This directory holds **public** Ed25519 verification keys and channel metadata used to verify SoiaDeck desktop and CLI release manifests (`manifest.json.sig`) and artifact signatures (`*.sig`).

## Rules

- Store **public keys only** (`SPKI` PEM or structured JSON metadata).
- **Never** store, commit, log or attach any Ed25519 private key in this repository.
- Official stable channel public keys are registered here and mirrored into the SoiaDeck desktop updater (`BUILTIN_PUBLIC_KEYS.stable`) under explicit Owner authorization prior to the first public release.
