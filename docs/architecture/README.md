# Architecture Docs

Use this folder for design and structure:

- System/component architecture
- Interfaces and ownership boundaries
- Data flow and control flow
- Technical constraints and non-functional requirements

If a design choice is finalized, capture it as an ADR in `../adr/`.

Current entry points:

- [`step0-overview.md`](step0-overview.md): Step 0 package, CLI, and naming freeze for the repository.
- [`../../src/eedigits/schemas/exported/`](../../src/eedigits/schemas/exported): generated JSON Schema files for the frozen PR2 data contracts.
