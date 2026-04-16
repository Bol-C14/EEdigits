from __future__ import annotations

import json
from pathlib import Path
from typing import TypeVar

import yaml
from pydantic import BaseModel

T = TypeVar("T", bound=BaseModel)


def load_json_model(path: Path, model_type: type[T]) -> T:
    data = json.loads(path.read_text(encoding="utf-8"))
    return model_type.model_validate(data)


def dump_json_model(path: Path, model: BaseModel) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = model.model_dump(mode="json", exclude_none=False)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def load_yaml_model(path: Path, model_type: type[T]) -> T:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return model_type.model_validate(data)


def dump_yaml_model(path: Path, model: BaseModel) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = model.model_dump(mode="json", exclude_none=False)
    path.write_text(yaml.safe_dump(payload, sort_keys=False, allow_unicode=False), encoding="utf-8")
