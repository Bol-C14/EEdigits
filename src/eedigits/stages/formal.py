from __future__ import annotations

import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from ..core.enums import ArtifactType, StageName, StageStatus
from ..core.io import dump_json
from ..core.models import FailureRecord, StageResult
from ..core.paths import RunPaths
from ..core.stage import StageAdapter


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


class FormalStageAdapter(StageAdapter):
    stage_name = StageName.FORMAL

    def _legacy_script(self) -> Path:
        return self.repo_root / "manage_formal.py"

    def plan(self, run_paths: RunPaths, request):
        copied = self.copy_inputs_to_workspace(run_paths, request)
        parsed_plan = {
            "top_module": request.top_module,
            "rtl_files": [str(p.relative_to(run_paths.run_dir)) for p in copied["rtl"]],
            "harness_files": [str(p.relative_to(run_paths.run_dir)) for p in copied["harness"]],
            "formal_mode": request.params.get("formal_mode", "generate_sby"),
            "k_depth": request.params.get("k_depth", request.task_spec.parameters.get("k_depth", 20)),
        }
        dump_json(run_paths.stage_parsed_dir(self.stage_name) / "plan.json", parsed_plan)
        artifacts = [
            self.make_artifact(run_paths, run_paths.stage_parsed_dir(self.stage_name) / "plan.json", ArtifactType.JSON, "Formal planning payload", "json")
        ]
        return StageResult(
            run_id=request.run_id,
            design_id=request.design_id,
            stage=self.stage_name,
            status=StageStatus.PLANNED,
            metrics={"k_depth": parsed_plan["k_depth"], "rtl_count": len(copied["rtl"]), "harness_count": len(copied["harness"]), "execute": False},
            warnings=["Formal stage planned only. Workspace populated but legacy tools were not invoked."],
            artifacts=artifacts,
        )

    def execute(self, run_paths: RunPaths, request):
        run_paths.ensure_stage_layout(self.stage_name)
        copied = self.copy_inputs_to_workspace(run_paths, request)
        legacy_script = self._legacy_script()
        if not legacy_script.exists():
            return StageResult(
                run_id=request.run_id,
                design_id=request.design_id,
                stage=self.stage_name,
                status=StageStatus.FAILED,
                errors=[f"Legacy script not found: {legacy_script}"],
                failure=FailureRecord(category="missing_legacy_script", message="manage_formal.py could not be found.")
            )

        k_depth = int(request.params.get("k_depth", request.task_spec.parameters.get("k_depth", 20)))
        formal_top = request.params.get("formal_top") or request.task_spec.stage_overrides.get("formal", {}).get("formal_top")
        prep_flags = request.params.get("prep_flags", "")
        formal_mode = request.params.get("formal_mode") or request.task_spec.stage_overrides.get("formal", {}).get("formal_mode", "generate_sby")

        rtl_files = [str(p) for p in copied["rtl"]]
        harness = copied["harness"][0] if copied["harness"] else None
        command = [sys.executable, str(legacy_script), request.top_module, str(k_depth), *rtl_files]
        if harness:
            command += ["--formal_sv", str(harness)]
        if formal_top:
            command += ["--formal_top", str(formal_top)]
        if prep_flags:
            command += ["--prep_flags", str(prep_flags)]

        stdout_path = run_paths.stage_raw_dir(self.stage_name) / "legacy_manage_formal.stdout.log"
        stderr_path = run_paths.stage_raw_dir(self.stage_name) / "legacy_manage_formal.stderr.log"

        started = utc_now_iso()
        completed = subprocess.run(command, capture_output=True, text=True, cwd=run_paths.stage_workspace_dir(self.stage_name))
        stdout_path.write_text(completed.stdout)
        stderr_path.write_text(completed.stderr)
        ended = utc_now_iso()

        if completed.returncode != 0:
            return StageResult(
                run_id=request.run_id,
                design_id=request.design_id,
                stage=self.stage_name,
                status=StageStatus.FAILED,
                started_at=started,
                ended_at=ended,
                command=command,
                errors=["Legacy formal adapter failed."],
                failure=FailureRecord(
                    category="legacy_formal_failure",
                    message="manage_formal.py returned a non-zero exit code.",
                    probable_cause="External Yosys or helper script failure.",
                    hint="Inspect raw logs under stages/formal/raw/.",
                ),
            )

        workspace = run_paths.stage_workspace_dir(self.stage_name) / "src"
        generated = []
        for pattern in ["**/design_stats.json", "**/*_auto.sby", "**/design_dump.log", "**/temp_stats.ys"]:
            for src in workspace.glob(pattern):
                dest = run_paths.stage_artifacts_dir(self.stage_name) / src.name
                shutil.copy2(src, dest)
                generated.append(dest)

        artifacts = [
            self.make_artifact(run_paths, stdout_path, ArtifactType.LOG, "Legacy manage_formal stdout", "log"),
            self.make_artifact(run_paths, stderr_path, ArtifactType.LOG, "Legacy manage_formal stderr", "log"),
        ]
        for artifact_path in generated:
            suffix = artifact_path.suffix.lower()
            if suffix == '.json':
                atype = ArtifactType.JSON
            elif suffix == '.sby':
                atype = ArtifactType.SBY
            elif suffix in {'.ys'}:
                atype = ArtifactType.SCRIPT
            elif suffix in {'.log'}:
                atype = ArtifactType.LOG
            else:
                atype = ArtifactType.OTHER
            artifacts.append(self.make_artifact(run_paths, artifact_path, atype, fmt=suffix.lstrip('.')))

        metrics = {
            "k_depth": k_depth,
            "formal_mode": formal_mode,
            "rtl_count": len(rtl_files),
            "harness_count": len(copied["harness"]),
            "generated_artifact_count": len(generated),
        }

        # Optional SBY execution.
        sby_results = []
        if formal_mode == "run_sby":
            sby_files = [p for p in generated if p.suffix == '.sby']
            if not sby_files:
                return StageResult(
                    run_id=request.run_id,
                    design_id=request.design_id,
                    stage=self.stage_name,
                    status=StageStatus.FAILED,
                    started_at=started,
                    ended_at=ended,
                    command=command,
                    artifacts=artifacts,
                    metrics=metrics,
                    errors=["Requested run_sby mode but no generated .sby file was found."],
                    failure=FailureRecord(category="missing_sby", message="No generated .sby file found to execute.")
                )
            sby = shutil.which("sby")
            if not sby:
                return StageResult(
                    run_id=request.run_id,
                    design_id=request.design_id,
                    stage=self.stage_name,
                    status=StageStatus.FAILED,
                    started_at=started,
                    ended_at=ended,
                    command=command,
                    artifacts=artifacts,
                    metrics=metrics,
                    errors=["SymbiYosys (sby) not found on PATH."],
                    failure=FailureRecord(category="missing_tool", message="sby is required for formal_mode=run_sby.")
                )
            for sby_path in sby_files:
                proc = subprocess.run([sby, "-f", str(sby_path)], capture_output=True, text=True, cwd=sby_path.parent)
                log_path = run_paths.stage_raw_dir(self.stage_name) / f"{sby_path.stem}.sby.stdout.log"
                err_path = run_paths.stage_raw_dir(self.stage_name) / f"{sby_path.stem}.sby.stderr.log"
                log_path.write_text(proc.stdout)
                err_path.write_text(proc.stderr)
                artifacts.append(self.make_artifact(run_paths, log_path, ArtifactType.LOG, "sby stdout", "log"))
                artifacts.append(self.make_artifact(run_paths, err_path, ArtifactType.LOG, "sby stderr", "log"))
                sby_results.append({"file": sby_path.name, "returncode": proc.returncode})
            metrics["sby_runs"] = sby_results

        parsed = {
            "top_module": request.top_module,
            "generated_artifacts": [str(p.relative_to(run_paths.run_dir)) for p in generated],
            "command": command,
            "formal_mode": formal_mode,
        }
        dump_json(run_paths.stage_parsed_dir(self.stage_name) / "formal_summary.json", parsed)
        artifacts.append(self.make_artifact(run_paths, run_paths.stage_parsed_dir(self.stage_name) / "formal_summary.json", ArtifactType.JSON, "Formal parsed summary", "json"))

        return StageResult(
            run_id=request.run_id,
            design_id=request.design_id,
            stage=self.stage_name,
            status=StageStatus.SUCCEEDED,
            started_at=started,
            ended_at=ended,
            command=command,
            artifacts=artifacts,
            metrics=metrics,
        )
