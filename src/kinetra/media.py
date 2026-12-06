
"""Kinetra media and output management."""

from pathlib import Path


class MediaManager:
    """Manages generated video files."""

    def __init__(self, output_dir="outputs"):
        self.output_dir = Path(output_dir)

    def initialize(self):
        """Create the output directory if needed."""
        self.output_dir.mkdir(
            parents=True,
            exist_ok=True
        )
        return self.output_dir

    def get_output_path(self, filename):
        """Return a safe path inside the output directory."""

        if not filename or Path(filename).name != filename:
            raise ValueError("Invalid output filename.")

        self.initialize()

        return self.output_dir / filename

    def list_videos(self):
        """List generated MP4 videos."""

        self.initialize()

        return list(self.output_dir.glob("*.mp4"))
      
