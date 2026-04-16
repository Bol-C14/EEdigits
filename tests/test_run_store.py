from pathlib import Path

from eedigits.core.models import DesignManifest, TaskSpec
from eedigits.core.run_store import RunStore


def test_init_run_creates_expected_files(tmp_path):
    repo_root = tmp_path / "repo"
    repo_root.mkdir()
    runs_root = repo_root / "runs"
    store = RunStore(repo_root, runs_root=runs_root)
    task = TaskSpec(design_id="demo", top_module="demo_top")
    design = DesignManifest(design_id="demo", top_module="demo_top", rtl_files=[Path("examples/demo/demo.v")])

    run_paths = store.init_run(task, design)

    assert (run_paths.run_dir / "inputs" / "task_spec.json").exists()
    assert (run_paths.run_dir / "inputs" / "design_manifest.json").exists()
    assert (run_paths.run_dir / "run_meta.json").exists()
