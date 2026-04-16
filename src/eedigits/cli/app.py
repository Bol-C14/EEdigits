import typer

from eedigits.cli.run import app as run_app
from eedigits.cli.schema import app as schema_app
from eedigits.cli.stage import app as stage_app

app = typer.Typer(
    help="EEdigits unified CLI.",
    no_args_is_help=True,
    add_completion=False,
)
app.add_typer(run_app, name="run")
app.add_typer(schema_app, name="schema")
app.add_typer(stage_app, name="stage")


def main() -> None:
    app()
