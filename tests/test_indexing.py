import json
import pytest
from pathlib import Path

from video_kb.models import Section
from video_kb import indexing


def make_section(n: int) -> Section:
    return Section(
        section_number=n,
        ticket_id=f"00{n}-section-{n}",
        title=f"Section {n}",
        start_time="00:00:00",
        end_time="00:10:00",
        start_seconds=0.0,
        end_seconds=600.0,
        source_url="https://maven.com/test",
    )


def test_index_written(tmp_path):
    sections = [make_section(1), make_section(2)]
    # Create stub ticket dirs so paths resolve
    for s in sections:
        (tmp_path / "tickets" / s.ticket_id).mkdir(parents=True)
    indexing.run(sections, tmp_path)
    index_path = tmp_path / "index.json"
    assert index_path.exists()
    data = json.loads(index_path.read_text())
    assert len(data) == 2
    assert data[0]["ticket_id"] == "001-section-1"


def test_index_entry_has_required_keys(tmp_path):
    sections = [make_section(1)]
    (tmp_path / "tickets" / sections[0].ticket_id).mkdir(parents=True)
    indexing.run(sections, tmp_path)
    entry = json.loads((tmp_path / "index.json").read_text())[0]
    for key in ("ticket_id", "title", "start_time", "end_time", "summary_path", "transcript_path", "keywords"):
        assert key in entry, f"Missing key: {key}"


def test_prompt_md_written(tmp_path):
    indexing.run([], tmp_path)
    assert (tmp_path / "PROMPT.md").exists()
    content = (tmp_path / "PROMPT.md").read_text()
    assert "index.json" in content
    assert "summary.md" in content
