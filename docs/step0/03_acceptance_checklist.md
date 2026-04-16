# Step 0 Acceptance Checklist

## Contracts
- [ ] `TaskSpec` can be loaded from YAML or JSON
- [ ] `DesignManifest` can be loaded from YAML or JSON
- [ ] `StageRequest` and `StageResult` serialize deterministically
- [ ] Stage names are frozen and validated

## Run lifecycle
- [ ] `eed init-run` creates an immutable run directory
- [ ] input contracts are copied into the run directory
- [ ] `run_meta.json` is created
- [ ] stage directories are created on demand

## Stage behavior
- [ ] `formal` stage supports dry-run planning
- [ ] placeholder stages can create planned results for future work
- [ ] stage request and result files are emitted in standard locations

## Summary
- [ ] `eed summarize` emits `summary/run_summary.json`
- [ ] `eed summarize` emits `summary/run_summary.md`
- [ ] summary aggregates stage status and key artifacts

## DX
- [ ] editable install works with `pip install -e .[dev]`
- [ ] `pytest` passes without external EDA tools
