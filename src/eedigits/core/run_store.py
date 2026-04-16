from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from .io import dump_model, load_model
from .models import DesignManifest, RunMeta, TaskSpec, TechBundle
from .paths import RunPaths


def make_run_id(design_id: str, label: str | None = None) -> str:
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    suffix = label or "run"
    return f"{ts}-{design_id}-{suffix}"


class RunStore:
    def __init__(self, repo_root: Path, runs_root: Path | None = None):
        self.repo_root = repo_root.resolve()
        self.runs_root = (runs_root or self.repo_root / "runs").resolve()

    def init_run(
        self,
        task_spec: TaskSpec,
        design_manifest: DesignManifest,
        tech_bundle: TechBundle | None = None,
        run_label: str | None = None,
    ) -> RunPaths:
        run_id = make_run_id(task_spec.design_id, run_label)
        run_dir = self.runs_root / task_spec.design_id / run_id
        paths = RunPaths(repo_root=self.repo_root, runs_root=self.runs_root, run_dir=run_dir)
        paths.ensure_base_layout()

        run_meta = RunMeta(
            run_id=run_id,
            design_id=task_spec.design_id,
            entry_stage=task_spec.entry_stage,
            target_stage=task_spec.target_stage,
        )

        dump_model(paths.inputs_dir / "task_spec.json", task_spec)
        dump_model(paths.inputs_dir / "task_spec.yaml", task_spec)
        dump_model(paths.inputs_dir / "design_manifest.json", design_manifest)
        dump_model(paths.inputs_dir / "design_manifest.yaml", design_manifest)
        if tech_bundle is not None:
            dump_model(paths.inputs_dir / "tech_bundle.json", tech_bundle)
            dump_model(paths.inputs_dir / "tech_bundle.yaml", tech_bundle)
        dump_model(paths.run_dir / "run_meta.json", run_meta)
        return paths

    def load_task_spec(self, run_dir: Path) -> TaskSpec:
        return load_model(run_dir / "inputs" / "task_spec.json", TaskSpec)

    def load_design_manifest(self, run_dir: Path) -> DesignManifest:
        return load_model(run_dir / "inputs" / "design_manifest.json", DesignManifest)

    def load_tech_bundle(self, run_dir: Path) -> TechBundle | None:
        path = run_dir / "inputs" / "tech_bundle.json"
        if not path.exists():
            return None
        return load_model(path, TechBundle)

    def load_run_meta(self, run_dir: Path) -> RunMeta:
        return load_model(run_dir / "run_meta.json", RunMeta)
