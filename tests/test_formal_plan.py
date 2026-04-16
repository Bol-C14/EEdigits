from eedigits.core.enums import StageName
from eedigits.core.orchestrator import Orchestrator


def test_formal_plan_stage(tmp_path):
    repo_root = tmp_path / "repo"
    repo_root.mkdir()
    (repo_root / "pyproject.toml").write_text("[project]\nname='eedigits'\nversion='0.1.0'\n")
    (repo_root / "manage_formal.py").write_text("print('legacy placeholder')\n")
    rtl = repo_root / "examples" / "demo" / "demo.v"
    rtl.parent.mkdir(parents=True, exist_ok=True)
    rtl.write_text("module demo(input a, output y); assign y = a; endmodule\n")
    harness = repo_root / "examples" / "demo" / "demo_formal.sv"
    harness.write_text("module demo_formal; endmodule\n")

    orch = Orchestrator(repo_root=repo_root, runs_root=repo_root / "runs")
    task = repo_root / "task.yaml"
    task.write_text("schema_version: step0/v1\ndesign_id: demo\ntop_module: demo\n")
    design = repo_root / "design.yaml"
    design.write_text(
        "schema_version: step0/v1\n"
        "design_id: demo\n"
        "top_module: demo\n"
        "rtl_files:\n  - examples/demo/demo.v\n"
        "harness_files:\n  - examples/demo/demo_formal.sv\n"
    )
    run_paths = orch.init_run(task, design)
    result = orch.run_stage(run_paths.run_dir, stage=StageName.FORMAL, execute=False)
    assert result.status.value == "planned"
    assert (run_paths.run_dir / "stages" / "formal" / "result.json").exists()
