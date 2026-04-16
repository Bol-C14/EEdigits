from datetime import datetime
import unittest

from pydantic import ValidationError

from eedigits.models import ArtifactRef, DesignManifest, FailureRecord, RunManifest, RunSummary, StageRequest, StageResult, TaskSpec


class ModelTests(unittest.TestCase):
    def test_task_spec_validates_minimal_contract(self) -> None:
        task = TaskSpec.model_validate(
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
                "metadata": {"created_by": "manual"},
            }
        )
        self.assertEqual(task.entry_stage.value, "formal")

    def test_task_spec_rejects_out_of_order_required_stages(self) -> None:
        with self.assertRaisesRegex(ValidationError, "canonical stage order"):
            TaskSpec.model_validate(
                {
                    "task_id": "task_uart_tx_flow",
                    "design_id": "uart_tx",
                    "top_module": "uart_tx",
                    "entry_stage": "formal",
                    "target_stage": "pnr",
                    "required_stages": ["pnr", "formal"],
                    "optional_stages": [],
                    "formal": {"k_depth": 20, "formal_top": None, "prep_flags": None},
                    "tech": {"pdk": None, "std_cell_library": None},
                    "metadata": {},
                }
            )

    def test_design_manifest_rejects_absolute_and_escape_paths(self) -> None:
        with self.assertRaises(ValidationError):
            DesignManifest.model_validate(
                {
                    "design_id": "uart_tx",
                    "top_module": "uart_tx",
                    "rtl_files": ["/abs/path.v"],
                    "harness_files": [],
                    "constraint_files": [],
                    "include_dirs": [],
                    "tags": [],
                }
            )
        with self.assertRaises(ValidationError):
            DesignManifest.model_validate(
                {
                    "design_id": "uart_tx",
                    "top_module": "uart_tx",
                    "rtl_files": ["../escape.v"],
                    "harness_files": [],
                    "constraint_files": [],
                    "include_dirs": [],
                    "tags": [],
                }
            )

    def test_run_manifest_requires_current_stage_when_running(self) -> None:
        with self.assertRaisesRegex(ValidationError, "current_stage is required"):
            RunManifest.model_validate(
                {
                    "run_id": "run_20260415_211530_uart_tx_6f21ab4e",
                    "task_id": "task_uart_tx_formal_baseline",
                    "design_id": "uart_tx",
                    "status": "running",
                    "created_at": "2026-04-15T21:15:30Z",
                    "updated_at": "2026-04-15T21:15:41Z",
                    "repo_commit": "6f21ab4e",
                    "toolchain": {"python": "3.12.0"},
                    "stage_order": ["formal"],
                    "current_stage": None,
                }
            )

    def test_artifact_ref_allows_missing_artifact_id_for_summary(self) -> None:
        artifact = ArtifactRef.model_validate(
            {
                "artifact_type": "sby_config",
                "path": "runs/uart_tx/run_20260415_211530_uart_tx_6f21ab4e/stages/00_formal/artifacts/auto.sby",
            }
        )
        self.assertIsNone(artifact.artifact_id)

    def test_stage_request_rejects_extra_fields(self) -> None:
        with self.assertRaises(ValidationError):
            StageRequest.model_validate(
                {
                    "run_id": "run_20260415_211530_uart_tx_6f21ab4e",
                    "stage_name": "formal",
                    "design_id": "uart_tx",
                    "input_artifacts": [],
                    "config": {},
                    "requested_at": "2026-04-15T21:15:41Z",
                }
            )

    def test_stage_result_requires_failure_record_when_failed(self) -> None:
        with self.assertRaisesRegex(ValidationError, "failures must not be empty"):
            StageResult.model_validate(
                {
                    "run_id": "run_20260415_211530_uart_tx_6f21ab4e",
                    "stage_name": "formal",
                    "status": "failed",
                    "started_at": "2026-04-15T21:15:41Z",
                    "finished_at": "2026-04-15T21:16:12Z",
                    "output_artifacts": [],
                    "metrics": {},
                    "failures": [],
                    "warnings": [],
                }
            )

    def test_stage_result_normalizes_datetime_to_utc(self) -> None:
        result = StageResult.model_validate(
            {
                "run_id": "run_20260415_211530_uart_tx_6f21ab4e",
                "stage_name": "formal",
                "status": "succeeded",
                "started_at": datetime(2026, 4, 15, 21, 15, 41),
                "finished_at": "2026-04-15T21:16:12Z",
                "output_artifacts": [],
                "metrics": {"formal_status": "ready_to_run"},
                "failures": [],
                "warnings": [],
            }
        )
        self.assertEqual(result.model_dump(mode="json")["started_at"], "2026-04-15T21:15:41Z")

    def test_run_summary_uses_structured_status_values(self) -> None:
        summary = RunSummary.model_validate(
            {
                "run_id": "run_20260415_211530_uart_tx_6f21ab4e",
                "design_id": "uart_tx",
                "status": "succeeded",
                "completed_stages": ["formal"],
                "stage_statuses": {"formal": "succeeded"},
                "headline_metrics": {"formal_status": "ready_to_run"},
                "final_artifacts": [
                    {
                        "artifact_type": "sby_config",
                        "path": "runs/uart_tx/run_20260415_211530_uart_tx_6f21ab4e/stages/00_formal/artifacts/auto.sby",
                    }
                ],
                "human_summary": "Formal preparation completed.",
            }
        )
        self.assertEqual(summary.stage_statuses.popitem()[1].value, "succeeded")

    def test_failure_record_minimal_shape(self) -> None:
        failure = FailureRecord.model_validate({"category": "solver", "message": "solver failed"})
        self.assertEqual(failure.category, "solver")


if __name__ == "__main__":
    unittest.main()
