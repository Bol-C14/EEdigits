# Devlog Entry: PR1 Repository Identity Docs

- Commit: `TBD - docs: redefine repository identity as EEdigits with PRAMANA formal pack`
- Date: `2026-04-16`
- Author: `Codex`

## Purpose

Align the canonical documentation with the Step 0 naming decision so future stages grow under a stable product identity.

## Scope

Included:

- root README narrative rewrite
- Step 0 architecture overview
- documentation index updates

Excluded:

- moving root-level install guides into `docs/`
- deprecating or wrapping existing legacy scripts

## Key Changes

- Reframed the repository as `EEdigits`, with `PRAMANA` positioned as the formal pack.
- Added a Step 0 architecture overview document under `docs/architecture/`.
- Updated documentation indexes so the new architecture page is discoverable.

## Affected Files/Modules

- `README.md`
- `docs/README.md`
- `docs/architecture/README.md`
- `docs/architecture/step0-overview.md`

## Validation

- Manual review of README top-level narrative and repository structure snippet.
- Manual review of `docs/README.md`, `docs/architecture/README.md`, and `docs/architecture/step0-overview.md`.

## Risks and Follow-ups

- Risk: some README sections still document legacy script usage.
- Mitigation: keep those sections but describe them as legacy/formal utilities until PR4 migration work.
- Follow-up: add legacy-to-stage migration documentation in PR7.

## References

- [`../architecture/step0-overview.md`](../architecture/step0-overview.md)
- [`../../README.md`](../../README.md)
