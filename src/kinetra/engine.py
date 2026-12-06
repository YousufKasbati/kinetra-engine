
"""Kinetra video generation engine interface."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional


@dataclass
class VideoRequest:
    prompt: str
    duration_seconds: int = 5
    aspect_ratio: str = "16:9"

    def validate(self):
        if not isinstance(self.prompt, str) or not self.prompt.strip():
            raise ValueError("Video prompt cannot be empty.")

        if (
            isinstance(self.duration_seconds, bool)
            or not isinstance(self.duration_seconds, int)
            or self.duration_seconds <= 0
        ):
            raise ValueError("Duration must be a positive integer.")

        if self.aspect_ratio not in ("16:9", "9:16"):
            raise ValueError(
                "Supported aspect ratios: 16:9 and 9:16."
            )


@dataclass
class VideoJob:
    job_id: str
    status: str = "pending"
    output_path: Optional[str] = None
    error: Optional[str] = None


class VideoBackend(ABC):
    """Base interface for all Kinetra video backends."""

    @abstractmethod
    def generate(self, request: VideoRequest) -> VideoJob:
        """Generate a video from a validated request."""
        pass


class VideoEngine:
    """Coordinates video requests with an AI backend."""

    def __init__(self, backend: VideoBackend):
        self.backend = backend

    def generate(self, request: VideoRequest) -> VideoJob:
        request.validate()
        return self.backend.generate(request)
