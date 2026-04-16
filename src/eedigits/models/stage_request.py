from __future__ import annotations

from pydantic import Field

from eedigits.core.enums import StageName
from eedigits.core.ids import DesignId, RunId
from eedigits.core.model import JSONDict, StrictModel
from eedigits.models.artifact import ArtifactRef


class StageRequest(StrictModel):
    run_id: RunId
    stage_name: StageName
    design_id: DesignId
    input_artifacts: list[ArtifactRef] = Field(default_factory=list)
    config: JSONDict = Field(default_factory=dict)
