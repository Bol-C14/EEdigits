from __future__ import annotations

from pydantic import Field, field_validator

from eedigits.core.ids import DesignId
from eedigits.core.model import StrictModel, validate_relative_path


def _validate_path_list(values: list[str], *, field_name: str) -> list[str]:
    return [validate_relative_path(value, field_name=field_name) for value in values]


class DesignManifest(StrictModel):
    design_id: DesignId
    top_module: str
    rtl_files: list[str]
    harness_files: list[str] = Field(default_factory=list)
    constraint_files: list[str] = Field(default_factory=list)
    include_dirs: list[str] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)

    @field_validator("rtl_files", "harness_files", "constraint_files", "include_dirs")
    @classmethod
    def validate_paths(cls, values: list[str], info) -> list[str]:
        return _validate_path_list(values, field_name=info.field_name)
