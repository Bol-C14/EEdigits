# EEdigits Step 0 Planning

## Goal

Freeze a single run/stage/summary skeleton before adding more implementation stages.

## Decisions locked in

- Top-level identity is **EEdigits**, not PRAMANA.
- New code lives under `src/eedigits/`.
- The immutable runtime unit is a **run**.
- Stage names are frozen to:
  - `formal`
  - `synth`
  - `sta_post_synth`
  - `pnr`
  - `sta_post_pnr`
  - `summary`
- All stage outputs must be written under `runs/<design>/<run_id>/stages/<stage>/...`
- Every stage has `request.json`, `result.json`, `raw/`, `parsed/`, `artifacts/`, and `workspace/`.

## Non-goals

- Full synthesis / timing / PNR implementation
- LLM-driven optimization
- Database-backed run storage
- Rewriting legacy formal logic

## Why this matters

The repository already has useful formal, synthesis-smoke, and PNR-smoke assets, but they are diverging around scripts rather than shared contracts. Step 0 stops that drift.
