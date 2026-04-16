import unittest

from eedigits.core.enums import ArtifactType, RunStatus, STAGE_SEQUENCE, StageName, StageStatus, validate_stage_sequence


class EnumTests(unittest.TestCase):
    def test_stage_sequence_matches_contract(self) -> None:
        self.assertEqual(
            [stage.value for stage in STAGE_SEQUENCE],
            ["formal", "synth", "sta_post_synth", "pnr", "sta_post_pnr", "summary"],
        )

    def test_status_and_artifact_enums_expose_expected_values(self) -> None:
        self.assertEqual([status.value for status in RunStatus], ["created", "running", "succeeded", "failed", "blocked"])
        self.assertIn("failed", [status.value for status in StageStatus])
        self.assertIn("metrics_json", [artifact.value for artifact in ArtifactType])

    def test_validate_stage_sequence_rejects_duplicates(self) -> None:
        with self.assertRaisesRegex(ValueError, "duplicates"):
            validate_stage_sequence([StageName.formal, StageName.formal], field_name="required_stages")

    def test_validate_stage_sequence_rejects_out_of_order_values(self) -> None:
        with self.assertRaisesRegex(ValueError, "canonical stage order"):
            validate_stage_sequence([StageName.pnr, StageName.synth], field_name="stage_order")


if __name__ == "__main__":
    unittest.main()
