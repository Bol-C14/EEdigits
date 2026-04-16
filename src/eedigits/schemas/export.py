from __future__ import annotations

import json
from pathlib import Path

from pydantic import BaseModel

from eedigits.models import ArtifactRef, DesignManifest, FailureRecord, RunManifest, RunSummary, StageRequest, StageResult, TaskSpec

DEFAULT_SCHEMA_OUTPUT_DIR = Path(__file__).resolve().parent / "exported"

SCHEMA_MODELS: list[tuple[str, type[BaseModel]]] = [
    ("task_spec.schema.json", TaskSpec),
    ("design_manifest.schema.json", DesignManifest),
    ("run_manifest.schema.json", RunManifest),
    ("artifact_ref.schema.json", ArtifactRef),
    ("failure_record.schema.json", FailureRecord),
    ("stage_request.schema.json", StageRequest),
    ("stage_result.schema.json", StageResult),
    ("run_summary.schema.json", RunSummary),
]


def export_all_json_schemas(output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    for file_name, model_type in SCHEMA_MODELS:
        schema = model_type.model_json_schema()
        (output_dir / file_name).write_text(json.dumps(schema, indent=2, sort_keys=True) + "\n", encoding="utf-8")
