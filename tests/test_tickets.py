import json
import pytest
from pathlib import Path

from video_kb.models import Section
from video_kb import tickets


def make_section(n: int = 1) -> Section:
    return Section(
        section_number=n,
        ticket_id=f"00{n}-test-section",
        title="Test Section",
        start_time="00:00:00",
        end_time="00:10:00",
        start_seconds=0.0,
        end_seconds=600.0,
        source_url="https://maven.com/test",
    )


def test_metadata_written(tmp_path):
    sections = [make_section(1)]
    tickets.run(sections, "input/video.mp4", "elevenlabs", True, True, tmp_path)
    meta_path = tmp_path / "tickets" / "001-test-section" / "metadata.json"
    assert meta_path.exists()
    meta = json.loads(meta_path.read_text())
    assert meta["ticket_id"] == "001-test-section"
    assert meta["start_time"] == "00:00:00"
    assert meta["end_time"] == "00:10:00"
    assert meta["transcription_provider"] == "elevenlabs"
    assert meta["has_speaker_diarization"] is True


def test_all_fields_present(tmp_path):
    sections = [make_section(2)]
    results = tickets.run(sections, "input/video.mp4", "elevenlabs", False, False, tmp_path)
    meta = results[0].to_dict()
    required = [
        "ticket_id", "section_number", "title", "source_url", "source_video",
        "start_time", "end_time", "start_seconds", "end_seconds",
        "transcription_provider", "has_speaker_diarization", "has_word_timestamps",
    ]
    for field in required:
        assert field in meta, f"Missing field: {field}"
