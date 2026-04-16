# Devlog Entry: PR1 CLI Scaffold

- Commit: `TBD - feat(cli): add root eed CLI with run and stage placeholders`
- Date: `2026-04-16`
- Author: `Codex`

## Purpose

Define the first official CLI surface for EEdigits without claiming runtime behavior that does not exist yet.

## Scope

Included:

- root `eed` application
- `run` and `stage` command trees
- placeholder `init` and `run` commands with fixed failure behavior

Excluded:

- `schema` and `report` commands
- any invocation of legacy formal scripts

## Key Changes

- Added a Typer-based root CLI with `no_args_is_help=True`.
- Added `eed run init` and `eed stage run` placeholders.
- Standardized the PR1 placeholder failure message and exit code.

## Affected Files/Modules

- `src/eedigits/cli/app.py`
- `src/eedigits/cli/run.py`
- `src/eedigits/cli/stage.py`

## Validation

- `python -m eedigits --help`
- `python -m eedigits run --help`
- `python -m eedigits stage --help`

## Risks and Follow-ups

- Risk: users may expect the placeholder commands to perform work.
- Mitigation: the commands print a fixed not-implemented message and exit with code `3`.
- Follow-up: wire `eed run init` to storage creation in PR3.

## References

- [`../architecture/step0-overview.md`](../architecture/step0-overview.md)
- [`../../README.md`](../../README.md)
