from __future__ import annotations

from pydantic import Field, model_validator

from eedigits.core.enums import STAGE_INDEX, StageName, validate_stage_sequence, validate_stage_uniqueness
from eedigits.core.ids import DesignId, TaskId
from eedigits.core.model import JSONDict, StrictModel


class FormalTaskConfig(StrictModel):
    k_depth: int | None = Field(default=None, ge=1)
    formal_top: str | None = None
    prep_flags: list[str] | None = None


class TechConfig(StrictModel):
    pdk: str | None = None
    std_cell_library: str | None = None


class TaskSpec(StrictModel):
    task_id: TaskId
    design_id: DesignId
    top_module: str
    entry_stage: StageName
    target_stage: StageName
    required_stages: list[StageName]
    optional_stages: list[StageName] = Field(default_factory=list)
    formal: FormalTaskConfig
    tech: TechConfig
    metadata: JSONDict = Field(default_factory=dict)

    @model_validator(mode="after")
    def validate_task(self) -> "TaskSpec":
        validate_stage_sequence(self.required_stages, field_name="required_stages")
        validate_stage_uniqueness(self.optional_stages, field_name="optional_stages")
        if STAGE_INDEX[self.entry_stage] > STAGE_INDEX[self.target_stage]:
            raise ValueError("entry_stage must not come after target_stage")
        if self.entry_stage not in self.required_stages:
            raise ValueError("required_stages must include entry_stage")
        if self.target_stage not in self.required_stages:
            raise ValueError("required_stages must include target_stage")
        overlap = set(self.required_stages) & set(self.optional_stages)
        if overlap:
            raise ValueError("optional_stages must not overlap with required_stages")
        return self
