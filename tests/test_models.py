from pathlib import Path

from eedigits.core.enums import StageName
from eedigits.core.models import DesignManifest, TaskSpec


def test_task_spec_defaults():
    task = TaskSpec(design_id="demo", top_module="demo_top")
    assert task.entry_stage == StageName.FORMAL
    assert task.target_stage == StageName.FORMAL


def test_design_manifest_paths_parse():
    design = DesignManifest(
        design_id="demo",
        top_module="demo_top",
        rtl_files=[Path("examples/demo/demo.v")],
    )
    assert design.rtl_files[0].as_posix() == "examples/demo/demo.v"
