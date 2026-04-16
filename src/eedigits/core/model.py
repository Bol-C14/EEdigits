from __future__ import annotations

from datetime import UTC, datetime
from pathlib import PurePosixPath

from pydantic import BaseModel, ConfigDict
from typing_extensions import TypeAliasType

JSONScalar = None | bool | int | float | str
JSONValue = TypeAliasType(
    "JSONValue",
    JSONScalar | list["JSONValue"] | dict[str, "JSONValue"],
)
JSONDict = dict[str, JSONValue]


def normalize_utc_datetime(value: datetime) -> datetime:
    if value.tzinfo is None:
        return value.replace(tzinfo=UTC)
    return value.astimezone(UTC)


def serialize_utc_datetime(value: datetime) -> str:
    normalized = normalize_utc_datetime(value)
    return normalized.isoformat().replace("+00:00", "Z")


def validate_relative_path(value: str, *, field_name: str) -> str:
    path = PurePosixPath(value)
    if not value:
        raise ValueError(f"{field_name} must not be empty")
    if path.is_absolute():
        raise ValueError(f"{field_name} must be a relative path")
    if ".." in path.parts:
        raise ValueError(f"{field_name} must not escape the repository root")
    if "." in path.parts:
        raise ValueError(f"{field_name} must not contain dot path segments")
    return str(path)


class StrictModel(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        validate_assignment=True,
        str_strip_whitespace=True,
        json_encoders={datetime: serialize_utc_datetime},
    )
