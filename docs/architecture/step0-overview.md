# Design Doc: EEdigits Step 0 Skeleton Freeze

## Purpose

Freeze the repository's first unified runtime skeleton so new long-lived code lands under a stable package, CLI, and naming scheme before additional stages are implemented.

## Scope

Included in Step 0 PR1 and PR2:

- Establish the `src/eedigits/` package root and official `eed` CLI.
- Freeze top-level naming: `EEdigits` for the product and `PRAMANA` for the formal pack.
- Define the initial object-model and schema contracts in PR2.

Explicitly excluded in this document's implementation boundary:

- Migrating `manage_formal.py` behavior into a stage runtime.
- Creating `runs/` directories or append-only lifecycle logic.
- Adding new synthesis, STA, or PNR business logic.

## Inputs and Prerequisites

- Existing proof-centric repository layout with top-level scripts such as `manage_formal.py`.
- Repository-wide documentation rules in [`../../AGENTS.md`](../../AGENTS.md).

## Background

The repository currently behaves like a collection of research scripts centered on formal flows. That structure has been productive for experimentation, but it makes naming, ownership, and future stage integration ambiguous. The Step 0 package defines a different priority: freeze the package root, CLI entry, object boundaries, and documentation language first, then wire in formal as the first standardized stage.

PR1 addresses repository identity and scaffolding only. PR2 follows by freezing schema and enum contracts. Later PRs can then add storage layout, stage execution, and summaries without re-litigating naming or package boundaries.

## Proposed Design

### Repository identity

- Treat `EEdigits` as the repository and product name.
- Treat `PRAMANA` as the formal-verification pack inside that product.
- Reframe existing top-level scripts as legacy formal utilities that remain supported during migration.

### Official code entry points

- All new long-lived Python code goes under `src/eedigits/`.
- The official CLI entry point is `eed`.
- PR1 only exposes `eed run` and `eed stage` command trees as placeholders.
- PR2 adds `eed schema export` as the first contract-oriented extension.
- `report` remains planned until summary generation exists.

### Step 0 sequencing

- PR1 freezes package structure, CLI skeleton, and repository-facing documentation.
- PR2 freezes enums, models, JSON/YAML contracts, and schema export.
- PR3 and later consume those contracts to build run storage and stage execution.

### Canonical wire contracts

- The committed contract surface is the pydantic model layer under `src/eedigits/models/`.
- The committed machine-readable schema surface is the exported JSON Schema set under `src/eedigits/schemas/exported/`.
- The JSON examples under `tests/fixtures/schema_examples/` are validation fixtures only. They are not the canonical documentation source.
- Richer runtime-only metadata and alternative summaries are deferred until PR3 or later so downstream stages build on one stable contract surface.

## Expected Outputs

- A package-installable repository with `pyproject.toml` and `src/eedigits/`.
- A discoverable architecture doc that anchors Step 0 intent and boundaries.
- A stable handoff point for PR2 schema work without more naming churn.
- Exported JSON Schema files under `src/eedigits/schemas/exported/`.

## Alternatives Considered

- Keep `PRAMANA` as the repository-wide name: rejected because future synth/STA/PNR stages would keep fighting the top-level product language.
- Delay packaging until formal stage execution exists: rejected because storage and schema work would then land without a stable import path or CLI contract.
- Move old scripts immediately into the package: rejected for PR1 to avoid mixing scaffolding with behavioral migration.

## Assumptions and Constraints

- The repository keeps legacy scripts in place until at least PR4.
- No project-level Markdown files are added at the repository root.
- Documentation updates must remain discoverable through `docs/README.md` and the relevant folder index.
- PR1 uses `unittest` only; test framework migration is deferred.

## Risks and Mitigations

- Risk: contributors keep adding new root-level scripts.
  Mitigation: codify `src/eedigits/` as the required home for new long-lived code in README and architecture docs.
- Risk: future PRs re-open naming debates.
  Mitigation: state the `EEdigits`/`PRAMANA` split explicitly in the canonical docs now.
- Risk: placeholder CLI commands are mistaken for working runtime behavior.
  Mitigation: make them fail loudly with a fixed "Not implemented in PR1 scaffold" message and exit code.

## Validation Plan

- `python -m pip install -e .`
- `python -m unittest discover -s tests/unit -p 'test_*.py'`
- `python -m eedigits --help`
- `python -m eedigits run --help`
- `python -m eedigits stage --help`
- `eed --help`

## Change Log

- 2026-04-16: Added the Step 0 architecture overview for PR1/PR2 skeleton freeze planning and implementation.
- 2026-04-16: Updated the document to mark committed models and exported schemas as the canonical PR2 contract surface and to record `eed schema export`.
