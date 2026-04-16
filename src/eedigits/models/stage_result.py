from __future__ import annotations

from datetime import datetime

from pydantic import Field, field_validator, model_validator

from eedigits.core.enums import StageName, StageStatus
from eedigits.core.ids import RunId
from eedigits.core.model import JSONScalar, StrictModel, normalize_utc_datetime
from eedigits.models.artifact import ArtifactRef
from eedigits.models.failure_record import FailureRecord


class StageResult(StrictModel):
    run_id: RunId
    stage_name: StageName
    status: StageStatus
    started_at: datetime
    finished_at: datetime | None = None
    output_artifacts: list[ArtifactRef] = Field(default_factory=list)
    metrics: dict[str, JSONScalar] = Field(default_factory=dict)
    failures: list[FailureRecord] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)

    @field_validator("started_at", "finished_at")
    @classmethod
    def normalize_datetimes(cls, value: datetime | None) -> datetime | None:
        if value is None:
            return None
        return normalize_utc_datetime(value)

    @model_validator(mode="after")
    def validate_result(self) -> "StageResult":
        if self.finished_at is not None and self.finished_at < self.started_at:
            raise ValueError("finished_at must be greater than or equal to started_at")
        if self.status == StageStatus.failed and not self.failures:
            raise ValueError("failures must not be empty when status is failed")
        return self
