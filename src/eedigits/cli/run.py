import typer

app = typer.Typer(
    help="Run-level commands.",
    no_args_is_help=True,
    add_completion=False,
)


def _not_implemented() -> None:
    typer.echo("Not implemented in PR1 scaffold", err=True)
    raise typer.Exit(code=3)


@app.command("init")
def run_init() -> None:
    _not_implemented()
