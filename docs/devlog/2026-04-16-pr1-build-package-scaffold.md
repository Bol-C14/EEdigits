# Devlog Entry: PR1 Build Package Scaffold

- Commit: `TBD - build: add pyproject and editable package scaffold`
- Date: `2026-04-16`
- Author: `Codex`

## Purpose

Introduce the editable package metadata and the minimum `src/eedigits/` layout required for a stable import root.

## Scope

Included:

- `pyproject.toml`
- package `__init__` files under `src/eedigits/`
- `python -m eedigits` entrypoint wiring

Excluded:

- CLI behavior beyond importable scaffolding
- schema, run layout, and stage runtime logic

## Key Changes

- Added `pyproject.toml` with setuptools-based editable install support.
- Added the `eedigits` package root and placeholder subsystem packages.
- Exposed the package version as `0.1.0a0`.

## Affected Files/Modules

- `pyproject.toml`
- `src/eedigits/__init__.py`
- `src/eedigits/__main__.py`
- `src/eedigits/core/__init__.py`
- `src/eedigits/models/__init__.py`
- `src/eedigits/reporting/__init__.py`
- `src/eedigits/stages/__init__.py`
- `src/eedigits/storage/__init__.py`

## Validation

- `python -m pip install -e .`
- `python -m eedigits --help`

## Risks and Follow-ups

- Follow-up: add real CLI implementations in later PRs.
- Follow-up: populate the package submodules with schema and storage logic in PR2/PR3.
- Rollback note: removing `pyproject.toml` and `src/eedigits/` reverts this commit cleanly.

## References

- [`../architecture/step0-overview.md`](../architecture/step0-overview.md)
- [`../../README.md`](../../README.md)
