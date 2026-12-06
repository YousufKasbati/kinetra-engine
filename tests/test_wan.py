
"""Tests for the Kinetra Wan video backend."""

import subprocess
import tempfile
import unittest

from pathlib import Path
from unittest.mock import patch

from kinetra.backends.wan import WanModelRunner
from kinetra.engine import VideoRequest


class TestWanModelRunner(unittest.TestCase):

    def test_frame_count(self):
        runner = WanModelRunner()

        frames = runner._frame_count(5)

        self.assertEqual(frames, 121)
        self.assertEqual((frames - 1) % 4, 0)

    def test_missing_generate_script(self):
        with tempfile.TemporaryDirectory() as temp:
            repo = Path(temp) / "wan"
            checkpoints = Path(temp) / "checkpoints"
            output = Path(temp) / "outputs"

            repo.mkdir()
            checkpoints.mkdir()

            runner = WanModelRunner(
                repo_dir=repo,
                checkpoint_dir=checkpoints,
                output_dir=output,
            )

            result = runner.generate(
                VideoRequest(prompt="A cinematic sunset")
            )

            self.assertEqual(result.status, "failed")
            self.assertIn(
                "generate.py not found",
                result.error,
            )

    def test_missing_checkpoints(self):
        with tempfile.TemporaryDirectory() as temp:
            repo = Path(temp) / "wan"
            checkpoints = Path(temp) / "checkpoints"

            repo.mkdir()
            (repo / "generate.py").write_text(
                "# Mock Wan generator",
                encoding="utf-8",
            )

            runner = WanModelRunner(
                repo_dir=repo,
                checkpoint_dir=checkpoints,
                output_dir=Path(temp) / "outputs",
            )

            result = runner.generate(
                VideoRequest(prompt="A cinematic sunset")
            )

            self.assertEqual(result.status, "failed")
            self.assertIn(
                "checkpoints not found",
                result.error,
            )

    @patch("kinetra.backends.wan.subprocess.run")
    def test_successful_generation(self, mock_run):
        with tempfile.TemporaryDirectory() as temp:
            repo = Path(temp) / "wan"
            checkpoints = Path(temp) / "checkpoints"
            output = Path(temp) / "outputs"

            repo.mkdir()
            checkpoints.mkdir()

            (repo / "generate.py").write_text(
                "# Mock Wan generator",
                encoding="utf-8",
            )

            def fake_generation(command, **kwargs):
                save_index = command.index("--save_file")
                output_file = Path(command[save_index + 1])

                output_file.write_bytes(b"mock-video-data")

                return subprocess.CompletedProcess(
                    command,
                    0,
                    stdout="Generation successful",
                    stderr="",
                )

            mock_run.side_effect = fake_generation

            runner = WanModelRunner(
                repo_dir=repo,
                checkpoint_dir=checkpoints,
                output_dir=output,
                python_executable="python",
            )

            result = runner.generate(
                VideoRequest(prompt="A cinematic sunset")
            )

            self.assertEqual(result.status, "completed")
            self.assertIsNotNone(result.output_path)
            self.assertTrue(Path(result.output_path).is_file())
            self.assertGreater(
                Path(result.output_path).stat().st_size,
                0,
            )

            mock_run.assert_called_once()

    @patch("kinetra.backends.wan.subprocess.run")
    def test_failed_generation(self, mock_run):
        with tempfile.TemporaryDirectory() as temp:
            repo = Path(temp) / "wan"
            checkpoints = Path(temp) / "checkpoints"

            repo.mkdir()
            checkpoints.mkdir()

            (repo / "generate.py").write_text(
                "# Mock Wan generator",
                encoding="utf-8",
            )

            mock_run.return_value = subprocess.CompletedProcess(
                [],
                1,
                stdout="",
                stderr="Mock generation failure",
            )

            runner = WanModelRunner(
                repo_dir=repo,
                checkpoint_dir=checkpoints,
                output_dir=Path(temp) / "outputs",
            )

            result = runner.generate(
                VideoRequest(prompt="A cinematic sunset")
            )

            self.assertEqual(result.status, "failed")
            self.assertIn(
                "Mock generation failure",
                result.error,
            )


if __name__ == "__main__":
    unittest.main()
      
