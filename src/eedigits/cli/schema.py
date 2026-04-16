from pathlib import Path

import typer

from eedigits.schemas.export import DEFAULT_SCHEMA_OUTPUT_DIR, export_all_json_schemas

app = typer.Typer(
    help="Schema export and inspection commands.",
    no_args_is_help=True,
    add_completion=False,
)


@app.command("export")
def export_schema(
    output_dir: Path = typer.Option(
        DEFAULT_SCHEMA_OUTPUT_DIR,
        "--output-dir",
        file_okay=False,
        dir_okay=True,
        writable=True,
        resolve_path=False,
        help="Directory that receives exported JSON Schema files.",
    ),
) -> None:
    export_all_json_schemas(output_dir)
    typer.echo(f"Exported schemas to {output_dir}")
