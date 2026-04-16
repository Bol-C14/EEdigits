from __future__ import annotations

from pathlib import Path

import typer

from .core.enums import StageName
from .core.orchestrator import Orchestrator

app = typer.Typer(help="EEdigits Step 0 CLI")


@app.command("init-run")
def init_run(
    task: Path = typer.Option(..., exists=True, dir_okay=False, help="Path to task spec YAML/JSON"),
    design: Path = typer.Option(..., exists=True, dir_okay=False, help="Path to design manifest YAML/JSON"),
    tech: Path | None = typer.Option(None, exists=True, dir_okay=False, help="Optional tech bundle YAML/JSON"),
    run_label: str | None = typer.Option(None, help="Optional suffix for run_id"),
):
    orch = Orchestrator()
    run_paths = orch.init_run(task, design, tech, run_label=run_label)
    typer.echo(run_paths.run_dir)


@app.command("run-stage")
def run_stage(
    run_dir: Path = typer.Option(..., exists=True, file_okay=False, help="Path to an initialized run directory"),
    stage: StageName = typer.Option(..., help="Stage name to run"),
    execute: bool = typer.Option(False, "--execute/--no-execute", help="Invoke external tools or create a plan only"),
    k_depth: int = typer.Option(20, help="Formal BMC depth for the legacy formal wrapper"),
    formal_mode: str = typer.Option("generate_sby", help="Formal adapter mode: generate_sby or run_sby"),
    formal_top: str | None = typer.Option(None, help="Optional top module inside the formal harness"),
    prep_flags: str = typer.Option("", help="Extra legacy prep flags passed to manage_formal.py"),
):
    orch = Orchestrator()
    params = {
        "k_depth": k_depth,
        "formal_mode": formal_mode,
        "formal_top": formal_top,
        "prep_flags": prep_flags,
    }
    result = orch.run_stage(run_dir, stage, execute=execute, params=params)
    typer.echo((run_dir / "stages" / stage.value / "result.json"))
    typer.echo(result.status.value)


@app.command("summarize")
def summarize(
    run_dir: Path = typer.Option(..., exists=True, file_okay=False, help="Path to an initialized run directory"),
):
    orch = Orchestrator()
    summary = orch.summarize(run_dir)
    typer.echo(run_dir / "summary" / "run_summary.json")
    typer.echo(summary.run_status.value)


if __name__ == "__main__":
    app()
