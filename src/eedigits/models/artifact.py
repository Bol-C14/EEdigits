from __future__ import annotations

from pydantic import field_validator

from eedigits.core.enums import ArtifactType
from eedigits.core.model import StrictModel, validate_relative_path


class ArtifactRef(StrictModel):
    artifact_id: str | None = None
    artifact_type: ArtifactType
    path: str

    @field_validator("path")
    @classmethod
    def validate_path(cls, value: str) -> str:
        return validate_relative_path(value, field_name="path")
