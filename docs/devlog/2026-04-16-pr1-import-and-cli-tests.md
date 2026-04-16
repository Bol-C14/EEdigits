# Devlog Entry: PR1 Import And CLI Tests

- Commit: `TBD - test: add minimal import and cli smoke tests`
- Date: `2026-04-16`
- Author: `Codex`

## Purpose

Add a minimal regression net around package import and CLI help behavior so the scaffold stays installable.

## Scope

Included:

- unit tests for package import
- subprocess-based CLI help smoke tests

Excluded:

- runtime stage execution tests
- golden tests and CI workflow changes

## Key Changes

- Added a unit test that imports `eedigits` and checks the exposed version.
- Added CLI smoke tests for root, `run`, and `stage` help output.
- Kept the test stack on the standard library `unittest` module.

## Affected Files/Modules

- `tests/unit/test_imports.py`
- `tests/unit/test_cli_help.py`

## Validation

- `python -m unittest discover -s tests/unit -p 'test_*.py'`
- subprocess help checks for root, `run`, and `stage`

## Risks and Follow-ups

- Risk: test expectations may need to track Typer help-text formatting changes.
- Follow-up: add schema and round-trip tests in PR2.
- Rollback note: deleting the two test modules reverts this commit cleanly.

## References

- [`../architecture/step0-overview.md`](../architecture/step0-overview.md)
- [`../../pyproject.toml`](../../pyproject.toml)
