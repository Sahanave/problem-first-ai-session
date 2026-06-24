import json
import pytest
from pathlib import Path

from video_kb.models import Section
from video_kb import validation, indexing, tickets, transcript_slicing


def make_section(n: int, start_s: float, end_s: float) -> Section:
    return Section(
        section_number=n,
        ticket_id=f"{n:03d}-section-{n}",
        title=f"Section {n}",
        start_time="00:00:00",
        end_time="00:10:00",
        start_seconds=start_s,
        end_seconds=end_s,
        source_url="https://maven.com/test",
    )


VALID_SUMMARY = """\
# Summary: Section 1

## Problem statement
A problem.

## Context
Some context.

## Proposed approach
An approach.

## System architecture
An architecture.

## Key examples
An example.

## Evaluation metrics
A metric.

## Failure modes and risks
A risk.

## Retrieval notes
Some keywords.

## Source references
- Ticket ID: `001-section-1`
- Section time: `00:00:00–00:10:00`
- Source URL: `https://maven.com/test`
"""


def _scaffold_valid_output(tmp_path: Path, sections: list[Section]) -> None:
    """Create a minimally valid output directory."""
    source = tmp_path / "source"
    source.mkdir()
    (source / "sections.json").write_text(json.dumps([s.to_dict() for s in sections]))
    (source / "transcript_full.json").write_text(json.dumps({"segments": []}))
    (tmp_path / "index.json").write_text("[]")
    (tmp_path / "PROMPT.md").write_text("# Retrieval Prompt\n")
    for s in sections:
        d = tmp_path / "tickets" / s.ticket_id
        d.mkdir(parents=True)
        (d / "metadata.json").write_text(
            json.dumps({"start_time": s.start_time, "end_time": s.end_time, "ticket_id": s.ticket_id})
        )
        (d / "transcript.md").write_text(f"# Transcript: {s.title}\n\n[00:00:00] Speaker 1: Hello.\n")
        (d / "summary.md").write_text(VALID_SUMMARY)


def test_validation_passes(tmp_path):
    sections = [make_section(1, 0.0, 600.0)]
    _scaffold_valid_output(tmp_path, sections)
    report = validation.run(sections, tmp_path, 700.0)
    assert report["status"] == "passed"
    assert report["errors"] == []


def test_validation_fails_missing_summary(tmp_path):
    sections = [make_section(1, 0.0, 600.0)]
    _scaffold_valid_output(tmp_path, sections)
    (tmp_path / "tickets" / "001-section-1" / "summary.md").unlink()
    report = validation.run(sections, tmp_path, 700.0)
    assert report["status"] == "failed"
    assert "001-section-1" in report["missing_summaries"]


def test_validation_fails_missing_transcript(tmp_path):
    sections = [make_section(1, 0.0, 600.0)]
    _scaffold_valid_output(tmp_path, sections)
    (tmp_path / "tickets" / "001-section-1" / "transcript.md").unlink()
    report = validation.run(sections, tmp_path, 700.0)
    assert report["status"] == "failed"
    assert "001-section-1" in report["missing_transcripts"]


def test_validation_report_written(tmp_path):
    sections = [make_section(1, 0.0, 600.0)]
    _scaffold_valid_output(tmp_path, sections)
    validation.run(sections, tmp_path, 700.0)
    assert (tmp_path / "validation_report.json").exists()
