from __future__ import annotations

from pydantic import Field, model_validator

from eedigits.core.enums import RunStatus, StageName, StageStatus
from eedigits.core.ids import DesignId, RunId
from eedigits.core.model import JSONScalar, StrictModel
from eedigits.models.artifact import ArtifactRef


class RunSummary(StrictModel):
    run_id: RunId
    design_id: DesignId
    status: RunStatus
    completed_stages: list[StageName]
    stage_statuses: dict[StageName, StageStatus]
    headline_metrics: dict[str, JSONScalar] = Field(default_factory=dict)
    final_artifacts: list[ArtifactRef] = Field(default_factory=list)
    human_summary: str

    @model_validator(mode="after")
    def validate_summary(self) -> "RunSummary":
        completed = set(self.completed_stages)
        statuses = set(self.stage_statuses.keys())
        if not completed.issubset(statuses):
            raise ValueError("completed_stages must exist in stage_statuses")
        return self
