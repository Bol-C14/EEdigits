from __future__ import annotations

from ..core.enums import RunStatus, StageStatus
from ..core.io import dump_model, load_model
from ..core.models import RunSummary, StageResult
from ..core.paths import RunPaths


class SummaryBuilder:
    def build(self, run_paths: RunPaths) -> RunSummary:
        summary = RunSummary(run_id=run_paths.run_dir.name, design_id=run_paths.run_dir.parent.name)
        stage_dirs = sorted([p for p in run_paths.stages_dir.iterdir() if p.is_dir()]) if run_paths.stages_dir.exists() else []
        failed = False
        succeeded = False
        for stage_dir in stage_dirs:
            result_path = stage_dir / "result.json"
            if not result_path.exists():
                continue
            result = load_model(result_path, StageResult)
            summary.stage_statuses[result.stage.value] = result.status.value
            summary.artifact_index.extend(result.artifacts)
            for key, value in result.metrics.items():
                summary.metric_index[f"{result.stage.value}.{key}"] = value
            if result.status == StageStatus.FAILED:
                failed = True
            if result.status == StageStatus.SUCCEEDED:
                succeeded = True
        if failed:
            summary.run_status = RunStatus.FAILED
        elif succeeded:
            summary.run_status = RunStatus.PARTIAL
        else:
            summary.run_status = RunStatus.CREATED
        return summary

    def write(self, run_paths: RunPaths, summary: RunSummary) -> None:
        dump_model(run_paths.summary_dir / "run_summary.json", summary)
        md_lines = [
            f"# Run Summary: {summary.design_id}",
            "",
            f"- run_id: `{summary.run_id}`",
            f"- run_status: `{summary.run_status.value}`",
            "",
            "## Stage Status",
            "",
        ]
        if summary.stage_statuses:
            for name, status in summary.stage_statuses.items():
                md_lines.append(f"- `{name}`: **{status}**")
        else:
            md_lines.append("- No stage results found.")
        md_lines += ["", "## Metrics", ""]
        if summary.metric_index:
            for key, value in sorted(summary.metric_index.items()):
                md_lines.append(f"- `{key}`: `{value}`")
        else:
            md_lines.append("- No metrics recorded.")
        md_lines += ["", "## Artifacts", ""]
        if summary.artifact_index:
            for artifact in summary.artifact_index:
                md_lines.append(f"- `{artifact.producer_stage.value}` / `{artifact.artifact_type.value}` / `{artifact.relpath}`")
        else:
            md_lines.append("- No artifacts recorded.")
        (run_paths.summary_dir / "run_summary.md").write_text("\n".join(md_lines) + "\n")
