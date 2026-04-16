from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .enums import StageName


@dataclass(frozen=True)
class RunPaths:
    repo_root: Path
    runs_root: Path
    run_dir: Path

    @property
    def inputs_dir(self) -> Path:
        return self.run_dir / "inputs"

    @property
    def stages_dir(self) -> Path:
        return self.run_dir / "stages"

    @property
    def summary_dir(self) -> Path:
        return self.run_dir / "summary"

    def stage_dir(self, stage: StageName) -> Path:
        return self.stages_dir / stage.value

    def stage_raw_dir(self, stage: StageName) -> Path:
        return self.stage_dir(stage) / "raw"

    def stage_parsed_dir(self, stage: StageName) -> Path:
        return self.stage_dir(stage) / "parsed"

    def stage_artifacts_dir(self, stage: StageName) -> Path:
        return self.stage_dir(stage) / "artifacts"

    def stage_workspace_dir(self, stage: StageName) -> Path:
        return self.stage_dir(stage) / "workspace"

    def ensure_base_layout(self) -> None:
        self.inputs_dir.mkdir(parents=True, exist_ok=True)
        self.stages_dir.mkdir(parents=True, exist_ok=True)
        self.summary_dir.mkdir(parents=True, exist_ok=True)

    def ensure_stage_layout(self, stage: StageName) -> Path:
        stage_dir = self.stage_dir(stage)
        for sub in [stage_dir, self.stage_raw_dir(stage), self.stage_parsed_dir(stage), self.stage_artifacts_dir(stage), self.stage_workspace_dir(stage)]:
            sub.mkdir(parents=True, exist_ok=True)
        return stage_dir
