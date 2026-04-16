from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field

from .enums import ArtifactType, RunStatus, StageName, StageStatus


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", validate_assignment=True)


class ClockDef(StrictModel):
    name: str
    period_ns: float
    waveform: list[float] | None = None


class TaskSpec(StrictModel):
    schema_version: str = "step0/v1"
    design_id: str
    description: str | None = None
    top_module: str
    entry_stage: StageName = StageName.FORMAL
    target_stage: StageName = StageName.FORMAL
    clock_defs: list[ClockDef] = Field(default_factory=list)
    pdk: str | None = None
    std_cell_library: str | None = None
    tags: list[str] = Field(default_factory=list)
    parameters: dict[str, Any] = Field(default_factory=dict)
    stage_overrides: dict[str, dict[str, Any]] = Field(default_factory=dict)


class DesignManifest(StrictModel):
    schema_version: str = "step0/v1"
    design_id: str
    top_module: str
    rtl_files: list[Path]
    harness_files: list[Path] = Field(default_factory=list)
    testbench_files: list[Path] = Field(default_factory=list)
    constraint_files: list[Path] = Field(default_factory=list)
    include_dirs: list[Path] = Field(default_factory=list)
    notes: str | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)


class TechBundle(StrictModel):
    schema_version: str = "step0/v1"
    pdk: str | None = None
    variant: str | None = None
    liberty_files: list[Path] = Field(default_factory=list)
    lef_files: list[Path] = Field(default_factory=list)
    techlef_files: list[Path] = Field(default_factory=list)
    openlane_config_files: list[Path] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)


class RunMeta(StrictModel):
    schema_version: str = "step0/v1"
    run_id: str
    design_id: str
    created_at: str = Field(default_factory=utc_now_iso)
    entry_stage: StageName
    target_stage: StageName
    status: RunStatus = RunStatus.CREATED
    runtime_version: str = "0.1.0"
    notes: list[str] = Field(default_factory=list)


class ArtifactRef(StrictModel):
    artifact_id: str = Field(default_factory=lambda: uuid4().hex)
    artifact_type: ArtifactType
    relpath: Path
    producer_stage: StageName
    description: str | None = None
    format: str | None = None


class FailureRecord(StrictModel):
    category: str
    message: str
    probable_cause: str | None = None
    hint: str | None = None


class StageRequest(StrictModel):
    schema_version: str = "step0/v1"
    run_id: str
    design_id: str
    stage: StageName
    top_module: str
    working_dir: Path
    task_spec: TaskSpec
    design_manifest: DesignManifest
    tech_bundle: TechBundle | None = None
    params: dict[str, Any] = Field(default_factory=dict)
    created_at: str = Field(default_factory=utc_now_iso)


class StageResult(StrictModel):
    schema_version: str = "step0/v1"
    run_id: str
    design_id: str
    stage: StageName
    status: StageStatus
    started_at: str = Field(default_factory=utc_now_iso)
    ended_at: str | None = None
    command: list[str] = Field(default_factory=list)
    artifacts: list[ArtifactRef] = Field(default_factory=list)
    metrics: dict[str, Any] = Field(default_factory=dict)
    warnings: list[str] = Field(default_factory=list)
    errors: list[str] = Field(default_factory=list)
    failure: FailureRecord | None = None


class RunSummary(StrictModel):
    schema_version: str = "step0/v1"
    run_id: str
    design_id: str
    generated_at: str = Field(default_factory=utc_now_iso)
    run_status: RunStatus = RunStatus.CREATED
    stage_statuses: dict[str, str] = Field(default_factory=dict)
    artifact_index: list[ArtifactRef] = Field(default_factory=list)
    metric_index: dict[str, Any] = Field(default_factory=dict)
    notes: list[str] = Field(default_factory=list)
