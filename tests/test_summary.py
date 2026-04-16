from pathlib import Path

from eedigits.core.enums import StageName, StageStatus
from eedigits.core.io import dump_model
from eedigits.core.models import StageResult
from eedigits.core.paths import RunPaths
from eedigits.reporting.summary import SummaryBuilder


def test_summary_builder_collects_stage_metrics(tmp_path):
    repo_root = tmp_path / "repo"
    run_dir = repo_root / "runs" / "demo" / "run1"
    paths = RunPaths(repo_root=repo_root, runs_root=repo_root / "runs", run_dir=run_dir)
    paths.ensure_base_layout()
    paths.ensure_stage_layout(StageName.FORMAL)
    result = StageResult(
        run_id="run1",
        design_id="demo",
        stage=StageName.FORMAL,
        status=StageStatus.PLANNED,
        metrics={"k_depth": 20},
    )
    dump_model(paths.stage_dir(StageName.FORMAL) / "result.json", result)

    builder = SummaryBuilder()
    summary = builder.build(paths)
    builder.write(paths, summary)

    assert summary.stage_statuses["formal"] == "planned"
    assert summary.metric_index["formal.k_depth"] == 20
    assert (paths.summary_dir / "run_summary.json").exists()
    assert (paths.summary_dir / "run_summary.md").exists()
