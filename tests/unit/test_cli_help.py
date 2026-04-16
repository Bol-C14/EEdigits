import os
import subprocess
import sys
import unittest
from pathlib import Path

SRC_ROOT = Path(__file__).resolve().parents[2] / "src"


class CliHelpTests(unittest.TestCase):
    def run_module(self, *args: str) -> subprocess.CompletedProcess[str]:
        env = os.environ.copy()
        pythonpath = env.get("PYTHONPATH")
        env["PYTHONPATH"] = str(SRC_ROOT) if not pythonpath else f"{SRC_ROOT}:{pythonpath}"
        return subprocess.run(
            [sys.executable, "-m", "eedigits", *args],
            capture_output=True,
            text=True,
            check=False,
            env=env,
        )

    def test_root_help(self) -> None:
        result = self.run_module("--help")

        self.assertEqual(result.returncode, 0)
        self.assertIn("EEdigits unified CLI.", result.stdout)
        self.assertIn("run", result.stdout)
        self.assertIn("stage", result.stdout)

    def test_run_help(self) -> None:
        result = self.run_module("run", "--help")

        self.assertEqual(result.returncode, 0)
        self.assertIn("Run-level commands.", result.stdout)
        self.assertIn("init", result.stdout)

    def test_schema_help(self) -> None:
        result = self.run_module("schema", "--help")

        self.assertEqual(result.returncode, 0)
        self.assertIn("Schema export and inspection commands.", result.stdout)
        self.assertIn("export", result.stdout)

    def test_stage_help(self) -> None:
        result = self.run_module("stage", "--help")

        self.assertEqual(result.returncode, 0)
        self.assertIn("Stage-level commands.", result.stdout)
        self.assertIn("run", result.stdout)


if __name__ == "__main__":
    unittest.main()
