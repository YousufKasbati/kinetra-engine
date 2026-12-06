
"""Wan 2.2 local AI video generation runtime for Kinetra."""

import os
import subprocess
import sys
from pathlib import Path
from uuid import uuid4

from ..engine import VideoJob, VideoRequest


class WanModelRunner:
    """Runs the official Wan 2.2 TI2V-5B generator locally."""

    def __init__(
        self,
        repo_dir=None,
        checkpoint_dir=None,
        output_dir=None,
        python_executable=None,
    ):
        self.repo_dir = Path(
            repo_dir or os.getenv("KINETRA_WAN_REPO", "")
        )

        self.checkpoint_dir = Path(
            checkpoint_dir
            or os.getenv("KINETRA_WAN_CHECKPOINTS", "")
        )

        self.output_dir = Path(
            output_dir
            or os.getenv("KINETRA_OUTPUT_DIR", "outputs")
        )

        self.python_executable = (
            python_executable or sys.executable
        )

    def _frame_count(self, duration_seconds):
        """Wan requires the number of frames to be 4n + 1."""

        requested_frames = duration_seconds * 24

        return max(
            5,
            round((requested_frames - 1) / 4) * 4 + 1,
        )

    def generate(self, request: VideoRequest) -> VideoJob:
        """Generate a video using the local Wan installation."""

        job_id = str(uuid4())

        try:
            request.validate()

            script = self.repo_dir / "generate.py"

            if not script.is_file():
                raise FileNotFoundError(
                    f"Wan generate.py not found: {script}"
                )

            if not self.checkpoint_dir.is_dir():
                raise FileNotFoundError(
                    "Wan model checkpoints not found: "
                    f"{self.checkpoint_dir}"
                )

            self.output_dir.mkdir(
                parents=True,
                exist_ok=True,
            )

            output_file = (
                self.output_dir / f"kinetra_{job_id}.mp4"
            )

            if request.aspect_ratio == "16:9":
                size = "1280*704"
            elif request.aspect_ratio == "9:16":
                size = "704*1280"
            else:
                raise ValueError(
                    "Supported aspect ratios: 16:9 and 9:16."
                )

            frame_num = self._frame_count(
                request.duration_seconds
            )

            command = [
                self.python_executable,
                str(script),
                "--task", "ti2v-5B",
                "--size", size,
                "--ckpt_dir", str(self.checkpoint_dir),
                "--frame_num", str(frame_num),
                "--offload_model", "True",
                "--convert_model_dtype",
                "--t5_cpu",
                "--prompt", request.prompt,
                "--save_file", str(output_file),
            ]

            timeout = int(
                os.getenv(
                    "KINETRA_WAN_TIMEOUT_SECONDS",
                    "3600",
                )
            )

            result = subprocess.run(
                command,
                cwd=str(self.repo_dir),
                capture_output=True,
                text=True,
                timeout=timeout,
                check=False,
            )

            if result.returncode != 0:
                raise RuntimeError(
                    result.stderr[-4000:]
                    or "Wan generation process failed."
                )

            if not output_file.is_file():
                raise RuntimeError(
                    "Wan finished without producing an MP4 file."
                )

            if output_file.stat().st_size == 0:
                raise RuntimeError(
                    "Wan produced an empty video file."
                )

            return VideoJob(
                job_id=job_id,
                status="completed",
                output_path=str(output_file.resolve()),
            )

        except subprocess.TimeoutExpired:
            return VideoJob(
                job_id=job_id,
                status="failed",
                error="Wan generation exceeded its time limit.",
            )

                except Exception as error:
            return VideoJob(
                job_id=job_id,
                status="failed",
                error=str(error),
            )
      
