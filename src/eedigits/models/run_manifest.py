from __future__ import annotations

from datetime import datetime

from pydantic import Field, field_validator, model_validator

from eedigits.core.enums import RunStatus, StageName, validate_stage_sequence
from eedigits.core.ids import DesignId, RunId, TaskId
from eedigits.core.model import StrictModel, normalize_utc_datetime


class RunManifest(StrictModel):
    run_id: RunId
    task_id: TaskId
    design_id: DesignId
    status: RunStatus
    created_at: datetime
    updated_at: datetime
    repo_commit: str | None = None
    toolchain: dict[str, str] = Field(default_factory=dict)
    stage_order: list[StageName]
    current_stage: StageName | None = None

    @field_validator("created_at", "updated_at")
    @classmethod
    def normalize_datetimes(cls, value: datetime) -> datetime:
        return normalize_utc_datetime(value)

    @field_validator("stage_order")
    @classmethod
    def validate_stage_order(cls, values: list[StageName]) -> list[StageName]:
        return validate_stage_sequence(values, field_name="stage_order")

    @model_validator(mode="after")
    def validate_state(self) -> "RunManifest":
        if self.current_stage is not None and self.current_stage not in self.stage_order:
            raise ValueError("current_stage must appear in stage_order")
        if self.status == RunStatus.running and self.current_stage is None:
            raise ValueError("current_stage is required when status is running")
        if self.updated_at < self.created_at:
            raise ValueError("updated_at must be greater than or equal to created_at")
        return self
