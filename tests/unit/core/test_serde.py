import tempfile
import unittest
from pathlib import Path

from eedigits.core.serde import dump_json_model, dump_yaml_model, load_json_model, load_yaml_model
from eedigits.models import TaskSpec


def _sample_task_spec() -> TaskSpec:
    return TaskSpec.model_validate(
        {
            "task_id": "task_uart_tx_formal_baseline",
            "design_id": "uart_tx",
            "top_module": "uart_tx",
            "entry_stage": "formal",
            "target_stage": "formal",
            "required_stages": ["formal"],
            "optional_stages": [],
            "formal": {"k_depth": 20, "formal_top": "uart_tx_formal", "prep_flags": None},
            "tech": {"pdk": None, "std_cell_library": None},
            "metadata": {"created_by": "manual", "notes": "step0 formal baseline"},
        }
    )


class SerdeTests(unittest.TestCase):
    def test_json_roundtrip(self) -> None:
        model = _sample_task_spec()
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = Path(tmp_dir) / "task_spec.json"
            dump_json_model(path, model)
            loaded = load_json_model(path, TaskSpec)
        self.assertEqual(loaded.model_dump(mode="json"), model.model_dump(mode="json"))

    def test_yaml_roundtrip(self) -> None:
        model = _sample_task_spec()
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = Path(tmp_dir) / "task_spec.yaml"
            dump_yaml_model(path, model)
            loaded = load_yaml_model(path, TaskSpec)
        self.assertEqual(loaded.model_dump(mode="json"), model.model_dump(mode="json"))


if __name__ == "__main__":
    unittest.main()
