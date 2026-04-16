# AGENTS.md

This file defines repository-wide rules for agent-authored documentation.

## Mission

Keep documentation structured, discoverable, and current as the codebase evolves.

## Mandatory Placement Rules

1. Put all project-level docs under `docs/`.
2. Keep example-specific docs inside the related `examples/*` directory.
3. Do not create new project-level `.md` files in the repository root unless explicitly requested.
4. Put finalized architecture decisions in `docs/adr/`.
5. Put inactive documents in `docs/archive/` with a replacement note.
6. Record detailed per-commit notes in `docs/devlog/`.

## Language and Style

1. Default language is English.
2. Use concise, technical writing with explicit assumptions.
3. Avoid duplicating content; update and link existing docs where possible.
4. Use relative Markdown links for cross-references.

## Required Structure for New Formal Docs

Every new formal document must include, at minimum:

- Purpose
- Scope
- Inputs/Prerequisites or Procedure
- Outputs/Expected Result
- Assumptions or Constraints
- Update Notes or Change Log

## Template Policy

1. Start from a template in `docs/templates/` for all new design, workflow, ADR, or agent spec docs.
2. If no template fits, create one in `docs/templates/` first, then write the new doc.

## Classification Rules

- `docs/overview/`: project context and onboarding narrative.
- `docs/architecture/`: system design, interfaces, and technical structure.
- `docs/agents/`: agent ownership, I/O contracts, and collaboration boundaries.
- `docs/workflows/`: repeatable operational procedures.
- `docs/reference/`: lookup-style technical reference.
- `docs/devlog/`: per-commit engineering details and traceability logs. Using current system time with format YYYY-MM-DD-HH-MM_title
- `docs/adr/`: accepted or proposed architecture decisions.

## Update Discipline

1. When behavior changes, update docs in the same task.
2. Mark stale sections clearly if a complete update is not yet possible.
3. Prefer modifying existing canonical docs over adding parallel versions.

## Definition of Done for Doc Changes

A documentation change is complete only when:

1. The content is placed in the correct `docs/` location.
2. Required sections are present.
3. Cross-links resolve correctly.
4. The related index page (`docs/README.md` or folder README) is updated if discoverability changed.
