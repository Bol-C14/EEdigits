from __future__ import annotations

import re
from typing import Annotated

from pydantic import StringConstraints, TypeAdapter

DESIGN_ID_PATTERN = r"^[a-z][a-z0-9_]*$"
TASK_ID_PATTERN = r"^task_[a-z0-9_]+$"
RUN_ID_PATTERN = r"^run_[0-9]{8}_[0-9]{6}_[a-z0-9_]+_[a-f0-9]{8}$"

DesignId = Annotated[str, StringConstraints(pattern=DESIGN_ID_PATTERN)]
TaskId = Annotated[str, StringConstraints(pattern=TASK_ID_PATTERN)]
RunId = Annotated[str, StringConstraints(pattern=RUN_ID_PATTERN)]

_DESIGN_ID_ADAPTER = TypeAdapter(DesignId)
_TASK_ID_ADAPTER = TypeAdapter(TaskId)
_RUN_ID_ADAPTER = TypeAdapter(RunId)

_DESIGN_ID_RE = re.compile(DESIGN_ID_PATTERN)
_TASK_ID_RE = re.compile(TASK_ID_PATTERN)
_RUN_ID_RE = re.compile(RUN_ID_PATTERN)


def validate_design_id(value: str) -> str:
    return _DESIGN_ID_ADAPTER.validate_python(value)


def validate_task_id(value: str) -> str:
    return _TASK_ID_ADAPTER.validate_python(value)


def validate_run_id(value: str) -> str:
    return _RUN_ID_ADAPTER.validate_python(value)


def is_design_id(value: str) -> bool:
    return _DESIGN_ID_RE.fullmatch(value) is not None


def is_task_id(value: str) -> bool:
    return _TASK_ID_RE.fullmatch(value) is not None


def is_run_id(value: str) -> bool:
    return _RUN_ID_RE.fullmatch(value) is not None
