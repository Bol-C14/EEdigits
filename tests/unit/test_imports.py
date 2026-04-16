import sys
import unittest
from pathlib import Path

SRC_ROOT = Path(__file__).resolve().parents[2] / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))


class ImportTests(unittest.TestCase):
    def test_package_import_exposes_version(self) -> None:
        import eedigits

        self.assertEqual(eedigits.__version__, "0.1.0a0")

    def test_model_import_surface(self) -> None:
        from eedigits.models import (
            ArtifactRef,
            DesignManifest,
            FailureRecord,
            RunManifest,
            RunSummary,
            StageRequest,
            StageResult,
            TaskSpec,
        )

        self.assertTrue(
            all(
                [
                    ArtifactRef,
                    DesignManifest,
                    FailureRecord,
                    RunManifest,
                    RunSummary,
                    StageRequest,
                    StageResult,
                    TaskSpec,
                ]
            )
        )


if __name__ == "__main__":
    unittest.main()
