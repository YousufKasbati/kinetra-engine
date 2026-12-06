
"""Tests for the Kinetra video engine."""

import unittest

from kinetra.engine import (
    VideoBackend,
    VideoEngine,
    VideoJob,
    VideoRequest,
)


class MockBackend(VideoBackend):

    def generate(self, request):
        return VideoJob(
            job_id="test-001",
            status="completed",
            output_path="outputs/test.mp4",
        )


class TestVideoEngine(unittest.TestCase):

    def test_valid_request(self):
        request = VideoRequest(prompt="A cinematic sunset")
        request.validate()

    def test_empty_prompt_rejected(self):
        request = VideoRequest(prompt="")

        with self.assertRaises(ValueError):
            request.validate()

    def test_whitespace_prompt_rejected(self):
        request = VideoRequest(prompt="   ")

        with self.assertRaises(ValueError):
            request.validate()

    def test_invalid_duration_rejected(self):
        request = VideoRequest(
            prompt="A cinematic sunset",
            duration_seconds=0,
        )

        with self.assertRaises(ValueError):
            request.validate()

    def test_negative_duration_rejected(self):
        request = VideoRequest(
            prompt="A cinematic sunset",
            duration_seconds=-5,
        )

        with self.assertRaises(ValueError):
            request.validate()

    def test_non_integer_duration_rejected(self):
        request = VideoRequest(
            prompt="A cinematic sunset",
            duration_seconds=5.5,
        )

        with self.assertRaises(ValueError):
            request.validate()

    def test_boolean_duration_rejected(self):
        request = VideoRequest(
            prompt="A cinematic sunset",
            duration_seconds=True,
        )

        with self.assertRaises(ValueError):
            request.validate()

    def test_invalid_aspect_ratio_rejected(self):
        request = VideoRequest(
            prompt="A cinematic sunset",
            aspect_ratio="4:3",
        )

        with self.assertRaises(ValueError):
            request.validate()

    def test_vertical_aspect_ratio_accepted(self):
        request = VideoRequest(
            prompt="A cinematic sunset",
            aspect_ratio="9:16",
        )

        request.validate()

    def test_engine_generates_job(self):
        engine = VideoEngine(MockBackend())

        request = VideoRequest(
            prompt="A cinematic sunset"
        )

        result = engine.generate(request)

        self.assertEqual(result.status, "completed")
        self.assertEqual(result.job_id, "test-001")
        self.assertEqual(
            result.output_path,
            "outputs/test.mp4",
        )


if __name__ == "__main__":
    unittest.main()
