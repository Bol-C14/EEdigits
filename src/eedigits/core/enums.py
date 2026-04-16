from __future__ import annotations

from enum import StrEnum
from typing import Iterable, Sequence


class StageName(StrEnum):
    formal = "formal"
    synth = "synth"
    sta_post_synth = "sta_post_synth"
    pnr = "pnr"
    sta_post_pnr = "sta_post_pnr"
    summary = "summary"


class StageStatus(StrEnum):
    pending = "pending"
    running = "running"
    succeeded = "succeeded"
    failed = "failed"
    blocked = "blocked"
    skipped = "skipped"


class RunStatus(StrEnum):
    created = "created"
    running = "running"
    succeeded = "succeeded"
    failed = "failed"
    blocked = "blocked"


class ArtifactType(StrEnum):
    rtl = "rtl"
    harness = "harness"
    constraint_sdc = "constraint_sdc"
    yosys_script = "yosys_script"
    sby_config = "sby_config"
    netlist_gate = "netlist_gate"
    timing_report = "timing_report"
    layout_def = "layout_def"
    layout_gds = "layout_gds"
    summary_json = "summary_json"
    log_text = "log_text"
    metrics_json = "metrics_json"


STAGE_SEQUENCE: tuple[StageName, ...] = (
    StageName.formal,
    StageName.synth,
    StageName.sta_post_synth,
    StageName.pnr,
    StageName.sta_post_pnr,
    StageName.summary,
)
STAGE_INDEX = {stage: index for index, stage in enumerate(STAGE_SEQUENCE)}


def validate_stage_sequence(stage_names: Sequence[StageName], *, field_name: str) -> list[StageName]:
    values = list(stage_names)
    if not values:
        raise ValueError(f"{field_name} must not be empty")
    if len(values) != len(set(values)):
        raise ValueError(f"{field_name} must not contain duplicates")
    indexes = [STAGE_INDEX[stage] for stage in values]
    if indexes != sorted(indexes):
        raise ValueError(f"{field_name} must follow canonical stage order")
    return values


def validate_stage_uniqueness(stage_names: Iterable[StageName], *, field_name: str) -> list[StageName]:
    values = list(stage_names)
    if len(values) != len(set(values)):
        raise ValueError(f"{field_name} must not contain duplicates")
    return values
