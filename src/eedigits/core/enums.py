from enum import Enum


class StageName(str, Enum):
    FORMAL = "formal"
    SYNTH = "synth"
    STA_POST_SYNTH = "sta_post_synth"
    PNR = "pnr"
    STA_POST_PNR = "sta_post_pnr"
    SUMMARY = "summary"


class RunStatus(str, Enum):
    CREATED = "created"
    ACTIVE = "active"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    PARTIAL = "partial"


class StageStatus(str, Enum):
    PLANNED = "planned"
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    SKIPPED = "skipped"
    NOT_IMPLEMENTED = "not_implemented"


class ArtifactType(str, Enum):
    RTL = "rtl"
    HARNESS = "harness"
    TESTBENCH = "testbench"
    CONSTRAINT = "constraint"
    SCRIPT = "script"
    CONFIG = "config"
    LOG = "log"
    REPORT = "report"
    JSON = "json"
    SBY = "sby"
    NETLIST = "netlist"
    GDS = "gds"
    OTHER = "other"
