# EEdigits

EEdigits is a **stage-based orchestration shell for digital design evidence**.

This Step 0 landing freezes the repository around a single operating model:

- one **task** describes what we want to do,
- one **run** stores an immutable execution record,
- each **stage** has a standard request/result contract,
- one **summary** aggregates machine-readable evidence for humans and future LLM layers.

At this point the repository still contains the original PRAMANA / legacy formal scripts, but they are now treated as **legacy implementation assets** that can be wrapped by the new EEdigits runtime.

## What Step 0 delivers

- A Python package under `src/eedigits/`
- Frozen contracts for `TaskSpec`, `DesignManifest`, `TechBundle`, `StageRequest`, `StageResult`, `RunSummary`
- An append-only run layout under `runs/<design_id>/<run_id>/...`
- A `formal` stage adapter that can **plan** a run today and optionally shell out to the legacy `manage_formal.py`
- Placeholder adapters for future stages: `synth`, `sta_post_synth`, `pnr`, `sta_post_pnr`
- A single CLI entrypoint: `eed`
- Sample contracts under `examples/contracts/`
- Tests for the frozen schema and run lifecycle

## Step 0 scope

This is deliberately **not** a full synthesis / STA / PNR implementation.
The goal is to stop the repo from growing new one-off scripts and instead force all future work through the same run/stage/summary skeleton.

## Repository layout

```text
src/eedigits/           # New package code
examples/contracts/     # Task / design / tech examples
runs/                   # Generated immutable runs (gitignored)
docs/step0/             # Planning, PR list, acceptance

docs/legacy/README_PRAMANA_legacy.md  # Original long-form PRAMANA README
manage_formal.py        # Legacy PSP script kept for compatibility
mgr/                    # Legacy mutation-guided refinement assets
```

## Quick start

Create a virtual environment and install the editable package:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
```

Create a run using the sample UART TX contracts:

```bash
eed init-run   --task examples/contracts/uart_tx.task.yaml   --design examples/contracts/uart_tx.design.yaml
```

Plan the formal stage without requiring Yosys / SymbiYosys on the machine:

```bash
eed run-stage   --run-dir runs/uart_tx/<RUN_ID>   --stage formal   --no-execute
```

Build the summary:

```bash
eed summarize --run-dir runs/uart_tx/<RUN_ID>
```

If Yosys and SymbiYosys are installed, you can try the legacy-backed formal adapter:

```bash
eed run-stage   --run-dir runs/uart_tx/<RUN_ID>   --stage formal   --execute   --k-depth 20   --formal-mode generate_sby
```

## Stage names

These names are now frozen and must be used everywhere:

- `formal`
- `synth`
- `sta_post_synth`
- `pnr`
- `sta_post_pnr`
- `summary`

## Design principles

1. **Runs are append-only.** A rerun means a new `run_id` or a new attempt directory, not overwriting old results.
2. **Stages only communicate through contracts.** Raw logs remain raw; parsed summaries are stored separately.
3. **Legacy assets are wrapped, not trusted as architecture.**
4. **LLMs sit above evidence, not below it.** They should consume normalized summaries later, not raw tool logs first.

## Where the old README went

The original PRAMANA README is preserved at:

`docs/legacy/README_PRAMANA_legacy.md`

That content remains useful as documentation for the current formal subsystem, but it is no longer the top-level product identity of the repository.
