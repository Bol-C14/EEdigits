# Documentation Hub

This `docs/` directory is the canonical home for project-level documentation.

## Directory Map

- `overview/`: project narrative, glossary, and onboarding context.
- `architecture/`: system design, component boundaries, and data/control flow.
- `agents/`: agent responsibilities, contracts, and collaboration rules.
- `workflows/`: operational playbooks for development, formal runs, and release tasks.
- `reference/`: command references, environment notes, and tool configuration docs.
- `devlog/`: detailed per-commit engineering logs.
- `adr/`: Architecture Decision Records.
- `templates/`: authoring templates for new docs.
- `archive/`: superseded docs kept only for historical traceability.

## Key Entry Points

- [`architecture/step0-overview.md`](architecture/step0-overview.md): Step 0 skeleton freeze plan and repository identity baseline.
- [`reference/schema-contracts.md`](reference/schema-contracts.md): schema export command, canonical contract surfaces, and validation fixture location.
- [`devlog/README.md`](devlog/README.md): how to record commit-level engineering notes.

## Placement Rules

1. Put project-wide docs in `docs/`, not in the repository root.
2. Keep example-specific docs inside `examples/*` to stay close to the code they describe.
3. Store architecture and policy decisions in `docs/adr/` with one ADR per decision.
4. Prefer updating an existing page over creating near-duplicate pages.
5. Record commit-level implementation details in `docs/devlog/`.

## Writing Defaults

- Primary language: English.
- Include a clear purpose and scope at the top of every new document.
- Cross-link related docs using relative Markdown links.
- Start from a template in `docs/templates/` when creating a new formal document.
