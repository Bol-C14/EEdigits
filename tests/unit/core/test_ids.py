import unittest

from pydantic import ValidationError

from eedigits.core.ids import DesignId, RunId, TaskId, is_design_id, is_run_id, is_task_id, validate_design_id, validate_run_id, validate_task_id


class IdTests(unittest.TestCase):
    def test_valid_ids_pass(self) -> None:
        self.assertEqual(validate_design_id("uart_tx"), "uart_tx")
        self.assertEqual(validate_task_id("task_uart_tx_formal"), "task_uart_tx_formal")
        self.assertEqual(validate_run_id("run_20260415_211530_uart_tx_6f21ab4e"), "run_20260415_211530_uart_tx_6f21ab4e")

    def test_is_helpers_match_patterns(self) -> None:
        self.assertTrue(is_design_id("generic_fifo_lfsr"))
        self.assertTrue(is_task_id("task_demo"))
        self.assertTrue(is_run_id("run_20260415_211530_uart_tx_6f21ab4e"))
        self.assertFalse(is_design_id("UART_TX"))
        self.assertFalse(is_task_id("demo"))
        self.assertFalse(is_run_id("run_bad"))

    def test_invalid_ids_raise_validation_error(self) -> None:
        with self.assertRaises(ValidationError):
            validate_design_id("bad-id")
        with self.assertRaises(ValidationError):
            validate_task_id("uart_tx")
        with self.assertRaises(ValidationError):
            validate_run_id("run_2026_bad")

    def test_annotated_aliases_are_importable(self) -> None:
        self.assertIsNotNone(DesignId)
        self.assertIsNotNone(TaskId)
        self.assertIsNotNone(RunId)


if __name__ == "__main__":
    unittest.main()
