# Devlog Entry: Schema Contracts And Export

- Commit: `TBD - feat(schema): freeze contracts and add schema export`
- Date: `2026-04-16`
- Author: `Codex`

## Purpose

Freeze the public PR2 contract surface, add schema export through the official CLI, and document the committed schema/reference layout without relying on a temporary local planning bundle.

## Scope

Included:

- core enum, id, model, and serde primitives
- frozen pydantic contracts for task, design, run, stage, and summary objects
- `eed schema export` and committed JSON Schema artifacts
- validation fixtures under `tests/fixtures/schema_examples/`
- unit tests and reference docs for the schema surface

Excluded:

- run lifecycle storage
- stage runtime execution
- summary builder and report generation

## Key Changes

- Added strict PR2 contract models under `src/eedigits/models/` and shared validation helpers under `src/eedigits/core/`.
- Added `eed schema export`, the schema export registry, and committed exported schema files.
- Moved contract example JSONs into `tests/fixtures/schema_examples/` and updated tests/docs to treat them as validation fixtures rather than canonical docs.
- Added a reference-doc template and a schema reference page under `docs/reference/`.

## Affected Files/Modules

- `src/eedigits/core/`
- `src/eedigits/models/`
- `src/eedigits/schemas/`
- `src/eedigits/cli/schema.py`
- `tests/fixtures/schema_examples/`
- `tests/unit/`
- `docs/architecture/step0-overview.md`
- `docs/reference/schema-contracts.md`

## Validation

- `python -m pip install -e .`
- `python -m unittest discover -s tests/unit -p 'test_*.py' -v` -> 30 tests passed
- `python -m eedigits schema --help`
- `python -m eedigits schema export`
- repo-wide grep over committed docs/code/tests for the temporary planning bundle path returned no matches

## Risks and Follow-ups

- Risk: exported JSON Schema files can drift from the committed copies if models change without regeneration.
- Follow-up: keep regenerating `src/eedigits/schemas/exported/` as part of future contract changes.
- Follow-up: delete the temporary local planning bundle after its role is finished.
- Rollback note (if needed)

## References

- [`../architecture/step0-overview.md`](../architecture/step0-overview.md)
- [`../reference/schema-contracts.md`](../reference/schema-contracts.md)
- [`../../README.md`](../../README.md)
