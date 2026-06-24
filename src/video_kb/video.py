"""Stage 2: Extract audio from video using ffmpeg."""

import json
import subprocess
import sys
from pathlib import Path


def validate_video(video_path: Path) -> None:
    if not video_path.exists():
        raise SystemExit(f"Error: video file not found: {video_path}")
    if not video_path.is_file():
        raise SystemExit(f"Error: not a file: {video_path}")


def get_video_duration(video_path: Path) -> float:
    """Return video duration in seconds using ffprobe."""
    try:
        result = subprocess.run(
            [
                "ffprobe",
                "-v", "quiet",
                "-print_format", "json",
                "-show_format",
                str(video_path),
            ],
            capture_output=True,
            text=True,
            check=True,
        )
    except FileNotFoundError:
        raise SystemExit("Error: ffprobe not found. Please install ffmpeg.")
    except subprocess.CalledProcessError as e:
        raise SystemExit(f"Error: ffprobe failed: {e.stderr}") from e

    try:
        data = json.loads(result.stdout)
        return float(data["format"]["duration"])
    except (KeyError, ValueError, json.JSONDecodeError) as e:
        raise SystemExit(f"Error: could not extract video duration: {e}") from e


def extract_audio(video_path: Path, audio_path: Path) -> None:
    """Extract mono 16 kHz WAV audio from video using ffmpeg."""
    audio_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        subprocess.run(
            [
                "ffmpeg",
                "-i", str(video_path),
                "-vn",
                "-acodec", "pcm_s16le",
                "-ar", "16000",
                "-ac", "1",
                str(audio_path),
                "-y",
            ],
            check=True,
            capture_output=True,
        )
    except FileNotFoundError:
        raise SystemExit("Error: ffmpeg not found. Please install ffmpeg.")
    except subprocess.CalledProcessError as e:
        raise SystemExit(
            f"Error: audio extraction failed:\n{e.stderr.decode(errors='replace')}"
        ) from e


def run(video_path: Path, work_dir: Path) -> tuple[float, Path]:
    """
    Stage 2 entry point.
    Validates the video, extracts duration and audio.
    Returns (duration_seconds, audio_path).
    """
    validate_video(video_path)
    duration = get_video_duration(video_path)
    audio_path = work_dir / "audio.wav"
    extract_audio(video_path, audio_path)
    return duration, audio_path
