# Reference Doc: Schema Contracts And Export

## Purpose

Provide a lookup-style reference for the frozen PR2 contract surface, the `eed schema export` command, and the role of committed validation fixtures.

## Scope

Included:

- the official contract surfaces committed in the repository
- the schema export command and default output location
- the exported schema filenames
- the validation fixture location used by tests

Excluded:

- run lifecycle directories
- stage execution behavior
- summary generation rules

## Inputs or Prerequisites

- Python 3.11+
- editable install of the repository with `python -m pip install -e .`

## Outputs or Expected Result

- A stable map of where contract definitions live
- A repeatable way to regenerate committed JSON Schema files
- A clear distinction between canonical schemas and test-only fixtures

## Reference

- Canonical model surface: `src/eedigits/models/`
- Canonical exported schema surface: `src/eedigits/schemas/exported/`
- Validation fixture location: `tests/fixtures/schema_examples/`
- CLI command:

```bash
eed schema export
eed schema export --output-dir /tmp/eedigits-schemas
```

- Default export destination:

```text
src/eedigits/schemas/exported/
```

- Exported files:
- `task_spec.schema.json`
- `design_manifest.schema.json`
- `run_manifest.schema.json`
- `artifact_ref.schema.json`
- `failure_record.schema.json`
- `stage_request.schema.json`
- `stage_result.schema.json`
- `run_summary.schema.json`

## Assumptions or Constraints

- The JSON examples in `tests/fixtures/schema_examples/` are for validation only and are not the canonical documentation source.
- The contract intentionally mirrors the frozen Step 0 public wire format.
- Richer runtime metadata and additional command surfaces are deferred to later PRs.

## Change Log

- 2026-04-16: Added the initial schema contract and export reference.
