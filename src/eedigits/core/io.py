from __future__ import annotations

import json
from pathlib import Path
from typing import TypeVar

import yaml
from pydantic import BaseModel

T = TypeVar("T", bound=BaseModel)


def _normalize_data(data):
    if isinstance(data, dict):
        return {k: _normalize_data(v) for k, v in data.items()}
    if isinstance(data, list):
        return [_normalize_data(v) for v in data]
    if isinstance(data, Path):
        return str(data)
    return data


def load_data(path: Path):
    text = path.read_text()
    if path.suffix.lower() in {".yaml", ".yml"}:
        return yaml.safe_load(text)
    return json.loads(text)


def load_model(path: Path, model_cls: type[T]) -> T:
    return model_cls.model_validate(load_data(path))


def dump_model(path: Path, model: BaseModel) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    data = _normalize_data(model.model_dump(mode="json"))
    if path.suffix.lower() in {".yaml", ".yml"}:
        path.write_text(yaml.safe_dump(data, sort_keys=False))
    else:
        path.write_text(json.dumps(data, indent=2, sort_keys=True))


def dump_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(_normalize_data(data), indent=2, sort_keys=True))
