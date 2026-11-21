"""Lightweight smoke tests for Stealth-Eye scripts."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "script"))

import analyze  # noqa: E402
import numpy as np  # noqa: E402


class SmokeTests(unittest.TestCase):
    def test_extract_is_deterministic_and_460_dim(self) -> None:
        sample = (
            "The model answered the prompt clearly. It used short sentences, "
            "plain structure, and steady pacing across two paragraphs.\n\n"
            "However, small differences in punctuation and word choice still appear."
        )
        vec1, words1, _ = analyze.extract(sample)
        vec2, words2, _ = analyze.extract(sample)

        self.assertEqual(vec1.shape, (460,))
        self.assertTrue(np.all(np.isfinite(vec1)))
        self.assertTrue(np.array_equal(vec1, vec2))
        self.assertEqual(words1, words2)

    def test_new_study_scaffolds_template(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "sample-study"
            result = subprocess.run(
                [sys.executable, str(ROOT / "script" / "new_study.py"), str(target)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, msg=result.stderr)
            for name in ("study.json", "manifest.csv", "models.json", "prompts.md"):
                self.assertTrue((target / name).is_file(), msg=f"Missing {name}")

    def test_example_ox_alpha_validates(self) -> None:
        result = subprocess.run(
            [
                sys.executable,
                str(ROOT / "script" / "analyze.py"),
                "--study",
                str(ROOT / "example" / "ox-alpha"),
                "validate",
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, msg=result.stderr)


if __name__ == "__main__":
    unittest.main()
