# Step 0 PR List

## PR 1 — Rename the product boundary
- New top-level README
- Preserve legacy PRAMANA README under `docs/legacy/`
- Add `pyproject.toml`

## PR 2 — Freeze contracts
- Add `src/eedigits/core/enums.py`
- Add `src/eedigits/core/models.py`
- Add examples/contracts

## PR 3 — Add run storage lifecycle
- Add `src/eedigits/core/paths.py`
- Add `src/eedigits/core/io.py`
- Add `src/eedigits/core/run_store.py`

## PR 4 — Add stage framework
- Add `src/eedigits/core/stage.py`
- Add `src/eedigits/core/orchestrator.py`
- Add placeholder stages

## PR 5 — Wrap formal as Stage 1
- Add `src/eedigits/stages/formal.py`
- Support dry-run and optional legacy-backed execution

## PR 6 — Add summary layer
- Add `src/eedigits/reporting/summary.py`
- Add CLI command `summarize`

## PR 7 — Add tests and examples
- Tests for models, run lifecycle, summary, placeholder stage, formal plan mode
