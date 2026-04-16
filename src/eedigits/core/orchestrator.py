from __future__ import annotations

from pathlib import Path

from .enums import StageName
from .io import load_model
from .models import DesignManifest, TaskSpec, TechBundle
from .paths import RunPaths
from .run_store import RunStore
from .stage import PlaceholderStageAdapter
from ..reporting.summary import SummaryBuilder
from ..stages.formal import FormalStageAdapter


def locate_repo_root(start: Path | None = None) -> Path:
    current = (start or Path.cwd()).resolve()
    for candidate in [current, *current.parents]:
        if (candidate / "pyproject.toml").exists() and (candidate / "manage_formal.py").exists():
            return candidate
    raise FileNotFoundError("Could not locate EEdigits repository root from current path.")


class Orchestrator:
    def __init__(self, repo_root: Path | None = None, runs_root: Path | None = None):
        self.repo_root = locate_repo_root(repo_root or Path.cwd())
        self.store = RunStore(self.repo_root, runs_root=runs_root)
        self.adapters = {
            StageName.FORMAL: FormalStageAdapter(self.repo_root),
            StageName.SYNTH: PlaceholderStageAdapter(self.repo_root, StageName.SYNTH),
            StageName.STA_POST_SYNTH: PlaceholderStageAdapter(self.repo_root, StageName.STA_POST_SYNTH),
            StageName.PNR: PlaceholderStageAdapter(self.repo_root, StageName.PNR),
            StageName.STA_POST_PNR: PlaceholderStageAdapter(self.repo_root, StageName.STA_POST_PNR),
        }

    def init_run(self, task_path: Path, design_path: Path, tech_path: Path | None = None, run_label: str | None = None):
        task = load_model(task_path, TaskSpec)
        design = load_model(design_path, DesignManifest)
        tech = load_model(tech_path, TechBundle) if tech_path else None
        return self.store.init_run(task, design, tech, run_label=run_label)

    def _run_paths(self, run_dir: Path) -> RunPaths:
        run_dir = run_dir.resolve()
        return RunPaths(repo_root=self.repo_root, runs_root=self.store.runs_root, run_dir=run_dir)

    def run_stage(self, run_dir: Path, stage: StageName, *, execute: bool = False, params: dict | None = None):
        run_paths = self._run_paths(run_dir)
        run_paths.ensure_stage_layout(stage)
        task = self.store.load_task_spec(run_dir)
        design = self.store.load_design_manifest(run_dir)
        tech = self.store.load_tech_bundle(run_dir)
        adapter = self.adapters[stage]
        request = adapter.build_request(run_paths, task, design, tech, params or {})
        return adapter.run(run_paths, request, execute=execute)

    def summarize(self, run_dir: Path):
        run_paths = self._run_paths(run_dir)
        builder = SummaryBuilder()
        summary = builder.build(run_paths)
        builder.write(run_paths, summary)
        return summary
