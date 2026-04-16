import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

from eedigits.models import DesignManifest, RunSummary, StageRequest, StageResult, TaskSpec

REPO_ROOT = Path(__file__).resolve().parents[2]
EXAMPLE_DIR = REPO_ROOT / "tests" / "fixtures" / "schema_examples"
SCHEMA_DIR = REPO_ROOT / "src" / "eedigits" / "schemas" / "exported"


class ContractExampleTests(unittest.TestCase):
    def test_examples_validate_against_models(self) -> None:
        cases = [
            ("task_spec.example.json", TaskSpec),
            ("design_manifest.example.json", DesignManifest),
            ("stage_request.example.json", StageRequest),
            ("stage_result.example.json", StageResult),
            ("run_summary.example.json", RunSummary),
        ]
        for file_name, model_type in cases:
            with self.subTest(file_name=file_name):
                payload = json.loads((EXAMPLE_DIR / file_name).read_text(encoding="utf-8"))
                model = model_type.model_validate(payload)
                self.assertIsInstance(model, model_type)

    def test_examples_validate_against_exported_json_schemas(self) -> None:
        cases = [
            ("task_spec.example.json", "task_spec.schema.json"),
            ("design_manifest.example.json", "design_manifest.schema.json"),
            ("stage_request.example.json", "stage_request.schema.json"),
            ("stage_result.example.json", "stage_result.schema.json"),
            ("run_summary.example.json", "run_summary.schema.json"),
        ]
        for example_file, schema_file in cases:
            with self.subTest(example_file=example_file):
                example_payload = json.loads((EXAMPLE_DIR / example_file).read_text(encoding="utf-8"))
                schema_payload = json.loads((SCHEMA_DIR / schema_file).read_text(encoding="utf-8"))
                Draft202012Validator.check_schema(schema_payload)
                Draft202012Validator(schema_payload).validate(example_payload)


if __name__ == "__main__":
    unittest.main()
