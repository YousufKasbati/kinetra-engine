
from pathlib import Path
import shutil
import subprocess


class VideoRenderer:
    """Render image sequences into MP4 videos using FFmpeg."""

    def __init__(self, ffmpeg_path=None):
        self.ffmpeg = ffmpeg_path or shutil.which("ffmpeg")

        if not self.ffmpeg:
            raise RuntimeError(
                "FFmpeg was not found. Please install FFmpeg."
            )

    def render(
        self,
        images,
        output_path,
        fps=24,
        duration_per_image=3,
        audio_path=None,
        width=1280,
        height=720,
    ):
        """Create an MP4 video from a sequence of images."""

        if not images:
            raise ValueError("At least one image is required.")

        if fps <= 0 or duration_per_image <= 0:
            raise ValueError("FPS and duration must be positive.")

        image_paths = [Path(image) for image in images]

        for image in image_paths:
            if not image.is_file():
                raise FileNotFoundError(
                    f"Image not found: {image}"
                )

        output = Path(output_path)
        output.parent.mkdir(parents=True, exist_ok=True)

        command = [self.ffmpeg, "-y"]

        for image in image_paths:
            command.extend([
                "-loop", "1",
                "-t", str(duration_per_image),
                "-i", str(image.resolve()),
            ])

        audio = None

        if audio_path is not None:
            audio = Path(audio_path)

            if not audio.is_file():
                raise FileNotFoundError(
                    f"Audio file not found: {audio}"
                )

            command.extend(["-i", str(audio.resolve())])

        filters = []

        for index in range(len(image_paths)):
            filters.append(
                f"[{index}:v]"
                f"scale={width}:{height}:"
                "force_original_aspect_ratio=decrease,"
                f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,"
                f"setsar=1,fps={fps},format=yuv420p"
                f"[v{index}]"
            )

        inputs = "".join(
            f"[v{index}]"
            for index in range(len(image_paths))
        )

        filters.append(
            f"{inputs}concat=n={len(image_paths)}:v=1:a=0[outv]"
        )

        command.extend([
            "-filter_complex", ";".join(filters),
            "-map", "[outv]",
        ])

        if audio is not None:
            command.extend([
                "-map", f"{len(image_paths)}:a:0",
                "-c:a", "aac",
                "-shortest",
            ])
        else:
            command.append("-an")

        command.extend([
            "-c:v", "libx264",
            "-pix_fmt", "yuv420p",
            "-movflags", "+faststart",
            str(output.resolve()),
        ])

        try:
            subprocess.run(
                command,
                check=True,
                capture_output=True,
                text=True,
            )
        except subprocess.CalledProcessError as error:
            raise RuntimeError(
                f"Video rendering failed: {error.stderr}"
            ) from error

        if not output.is_file():
            raise RuntimeError("Video output was not created.")

        return output
          
