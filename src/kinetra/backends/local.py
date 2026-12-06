
"""Local video generation backend for Kinetra."""

from uuid import uuid4

from ..engine import VideoBackend, VideoJob, VideoRequest
from .wan import WanModelRunner


class LocalVideoBackend(VideoBackend):
    """Connects Kinetra to a local AI video model."""

    def __init__(self, model_runner=None):
        self.model_runner = model_runner or WanModelRunner()

    def generate(self, request: VideoRequest) -> VideoJob:
        request.validate()

        if self.model_runner is None:
            return VideoJob(
                job_id=str(uuid4()),
                status="unavailable",
                error="No local AI model runtime is configured yet."
            )

        return self.model_runner.generate(request)
