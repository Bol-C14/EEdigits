import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SRC_ROOT = Path(__file__).resolve().parents[3] / "src"


class SchemaCliTests(unittest.TestCase):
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

    def test_schema_export_help(self) -> None:
        result = self.run_module("schema", "export", "--help")
        self.assertEqual(result.returncode, 0)
        self.assertIn("--output-dir", result.stdout)

    def test_schema_export_writes_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            result = self.run_module("schema", "export", "--output-dir", tmp_dir)
            self.assertEqual(result.returncode, 0, msg=result.stderr)
            self.assertTrue((Path(tmp_dir) / "task_spec.schema.json").exists())
            self.assertTrue((Path(tmp_dir) / "run_summary.schema.json").exists())


if __name__ == "__main__":
    unittest.main()
