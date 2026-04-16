from __future__ import annotations

import shutil
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any

from .enums import ArtifactType, StageName, StageStatus
from .io import dump_model, dump_json
from .models import ArtifactRef, FailureRecord, StageRequest, StageResult
from .paths import RunPaths


class StageAdapter(ABC):
    stage_name: StageName

    def __init__(self, repo_root: Path):
        self.repo_root = repo_root.resolve()

    def build_request(
        self,
        run_paths: RunPaths,
        task_spec,
        design_manifest,
        tech_bundle,
        params: dict[str, Any] | None = None,
    ) -> StageRequest:
        return StageRequest(
            run_id=run_paths.run_dir.name,
            design_id=task_spec.design_id,
            stage=self.stage_name,
            top_module=task_spec.top_module,
            working_dir=run_paths.stage_dir(self.stage_name),
            task_spec=task_spec,
            design_manifest=design_manifest,
            tech_bundle=tech_bundle,
            params=params or {},
        )

    def persist_request(self, run_paths: RunPaths, request: StageRequest) -> None:
        run_paths.ensure_stage_layout(self.stage_name)
        dump_model(run_paths.stage_dir(self.stage_name) / "request.json", request)

    def persist_result(self, run_paths: RunPaths, result: StageResult) -> StageResult:
        dump_model(run_paths.stage_dir(self.stage_name) / "result.json", result)
        return result

    def run(
        self,
        run_paths: RunPaths,
        request: StageRequest,
        *,
        execute: bool,
    ) -> StageResult:
        self.persist_request(run_paths, request)
        if not execute:
            result = self.plan(run_paths, request)
        else:
            result = self.execute(run_paths, request)
        return self.persist_result(run_paths, result)

    def plan(self, run_paths: RunPaths, request: StageRequest) -> StageResult:
        return StageResult(
            run_id=request.run_id,
            design_id=request.design_id,
            stage=self.stage_name,
            status=StageStatus.PLANNED,
            metrics={"execute": False},
            warnings=["Stage planned only; no external tools were invoked."],
        )

    @abstractmethod
    def execute(self, run_paths: RunPaths, request: StageRequest) -> StageResult:
        raise NotImplementedError

    def copy_inputs_to_workspace(
        self,
        run_paths: RunPaths,
        request: StageRequest,
        extra_paths: list[Path] | None = None,
    ) -> dict[str, list[Path]]:
        workspace_src = run_paths.stage_workspace_dir(self.stage_name) / "src"
        workspace_src.mkdir(parents=True, exist_ok=True)
        copied = {"rtl": [], "harness": [], "tb": [], "constraint": [], "extra": []}

        def copy_group(paths: list[Path], key: str):
            for src in paths:
                resolved = (self.repo_root / src).resolve() if not src.is_absolute() else src.resolve()
                try:
                    rel = resolved.relative_to(self.repo_root)
                except ValueError:
                    rel = Path(resolved.name)
                dest = workspace_src / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(resolved, dest)
                copied[key].append(dest)

        copy_group(list(request.design_manifest.rtl_files), "rtl")
        copy_group(list(request.design_manifest.harness_files), "harness")
        copy_group(list(request.design_manifest.testbench_files), "tb")
        copy_group(list(request.design_manifest.constraint_files), "constraint")
        copy_group(extra_paths or [], "extra")

        dump_json(run_paths.stage_parsed_dir(self.stage_name) / "workspace_manifest.json", {
            key: [str(p.relative_to(run_paths.run_dir)) for p in paths] for key, paths in copied.items()
        })
        return copied

    def make_artifact(self, run_paths: RunPaths, path: Path, artifact_type: ArtifactType, description: str | None = None, fmt: str | None = None) -> ArtifactRef:
        return ArtifactRef(
            artifact_type=artifact_type,
            relpath=path.relative_to(run_paths.run_dir),
            producer_stage=self.stage_name,
            description=description,
            format=fmt,
        )


class PlaceholderStageAdapter(StageAdapter):
    def __init__(self, repo_root: Path, stage_name: StageName):
        super().__init__(repo_root)
        self.stage_name = stage_name

    def execute(self, run_paths: RunPaths, request: StageRequest) -> StageResult:
        return StageResult(
            run_id=request.run_id,
            design_id=request.design_id,
            stage=self.stage_name,
            status=StageStatus.NOT_IMPLEMENTED,
            errors=[f"Stage '{self.stage_name.value}' is not implemented in Step 0."],
            failure=FailureRecord(
                category="not_implemented",
                message=f"Stage '{self.stage_name.value}' is reserved but not implemented yet.",
                probable_cause="Step 0 freezes contracts only.",
                hint="Use --no-execute to create a planned placeholder or implement the stage in a later PR.",
            ),
        )
