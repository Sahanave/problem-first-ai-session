"""Validation: check output repo and write validation_report.json."""

import json
import re
from pathlib import Path

from .models import Section

REQUIRED_SUMMARY_SECTIONS = [
    "Problem statement",
    "Context",
    "Proposed approach",
    "System architecture",
    "Key examples",
    "Evaluation metrics",
    "Failure modes and risks",
    "Retrieval notes",
    "Source references",
]


def _check_summary_schema(summary_path: Path) -> list[str]:
    """Return list of missing section headings in the summary."""
    if not summary_path.exists():
        return REQUIRED_SUMMARY_SECTIONS[:]
    text = summary_path.read_text(encoding="utf-8")
    missing = []
    for heading in REQUIRED_SUMMARY_SECTIONS:
        pattern = rf"^##\s+{re.escape(heading)}\s*$"
        if not re.search(pattern, text, re.MULTILINE | re.IGNORECASE):
            missing.append(heading)
    return missing


def run(
    sections: list[Section],
    output_dir: Path,
    video_duration_seconds: float,
) -> dict:
    """Run validation checks and write validation_report.json."""
    warnings: list[dict] = []
    missing_transcripts: list[str] = []
    missing_summaries: list[str] = []
    errors: list[str] = []

    tickets_dir = output_dir / "tickets"

    # Root-level files
    for fname in ("index.json", "PROMPT.md"):
        if not (output_dir / fname).exists():
            errors.append(f"Missing root file: {fname}")

    source_dir = output_dir / "source"
    for fname in ("sections.json", "transcript_full.json"):
        if not (source_dir / fname).exists():
            errors.append(f"Missing source file: source/{fname}")

    # Per-ticket checks
    prev_end: float | None = None
    for section in sections:
        ticket_dir = tickets_dir / section.ticket_id

        if not ticket_dir.exists():
            errors.append(f"Missing ticket directory: {section.ticket_id}")
            continue

        meta_path = ticket_dir / "metadata.json"
        transcript_path = ticket_dir / "transcript.md"
        summary_path = ticket_dir / "summary.md"

        if not meta_path.exists():
            errors.append(f"Missing metadata.json: {section.ticket_id}")
        else:
            try:
                meta = json.loads(meta_path.read_text())
                for field in ("start_time", "end_time"):
                    if field not in meta:
                        errors.append(
                            f"{section.ticket_id}/metadata.json missing field: {field}"
                        )
            except json.JSONDecodeError:
                errors.append(f"Invalid JSON in {section.ticket_id}/metadata.json")

        if not transcript_path.exists():
            missing_transcripts.append(section.ticket_id)
        elif transcript_path.stat().st_size < 10:
            warnings.append(
                {
                    "ticket_id": section.ticket_id,
                    "message": "Transcript is empty or shorter than expected.",
                }
            )

        if not summary_path.exists():
            missing_summaries.append(section.ticket_id)
        else:
            missing_headings = _check_summary_schema(summary_path)
            if missing_headings:
                warnings.append(
                    {
                        "ticket_id": section.ticket_id,
                        "message": f"Summary missing sections: {missing_headings}",
                    }
                )

        # Time ordering
        if prev_end is not None and section.start_seconds < prev_end - 1:
            errors.append(
                f"Section times not increasing at {section.ticket_id}: "
                f"start={section.start_seconds} < prev_end={prev_end}"
            )
        prev_end = section.end_seconds

    # Final section end <= video duration
    if sections:
        last = sections[-1]
        if last.end_seconds > video_duration_seconds + 5:
            errors.append(
                f"Final section end ({last.end_seconds}s) exceeds video duration "
                f"({video_duration_seconds}s)."
            )

    # Transcript content warning for very short sections
    for section in sections:
        transcript_path = tickets_dir / section.ticket_id / "transcript.md"
        section_duration = section.end_seconds - section.start_seconds
        if (
            transcript_path.exists()
            and transcript_path.stat().st_size < 100
            and section_duration > 60
        ):
            warnings.append(
                {
                    "ticket_id": section.ticket_id,
                    "message": "Transcript is shorter than expected for section duration.",
                }
            )

    status = "passed" if not errors and not missing_transcripts and not missing_summaries else "failed"

    report = {
        "status": status,
        "ticket_count": len(sections),
        "missing_transcripts": missing_transcripts,
        "missing_summaries": missing_summaries,
        "errors": errors,
        "warnings": warnings,
    }

    (output_dir / "validation_report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False)
    )
    return report
