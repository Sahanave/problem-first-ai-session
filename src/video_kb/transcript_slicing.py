"""Stage 4: Slice full transcript into per-section transcript.md files."""

from pathlib import Path

from .models import Section, TranscriptSegment
from .utils import seconds_to_time


def _format_timestamp(seconds: float) -> str:
    return f"[{seconds_to_time(seconds)}]"


def slice_segments(
    segments: list[TranscriptSegment],
    section: Section,
    boundary_buffer_seconds: float = 30.0,
) -> list[TranscriptSegment]:
    """Return segments that overlap the buffered section window."""
    lo = section.start_seconds - boundary_buffer_seconds
    hi = section.end_seconds + boundary_buffer_seconds
    return [s for s in segments if s.end_seconds >= lo and s.start_seconds <= hi]


def render_transcript_md(
    section: Section,
    segments: list[TranscriptSegment],
) -> str:
    lines: list[str] = [
        f"# Transcript: {section.title}",
        "",
        f"Source: {section.source_url}  ",
        f"Section: {section.start_time}–{section.end_time}  ",
        f"Ticket ID: {section.ticket_id}",
        "",
        "## Transcript",
        "",
    ]

    if not segments:
        lines.append("*(No transcript segments in this section.)*")
    else:
        for seg in segments:
            ts = _format_timestamp(seg.start_seconds)
            if seg.speaker:
                lines.append(f"{ts} {seg.speaker}: {seg.text}")
            else:
                lines.append(f"{ts} {seg.text}")

    return "\n".join(lines) + "\n"


def run(
    sections: list[Section],
    segments: list[TranscriptSegment],
    output_dir: Path,
    boundary_buffer_seconds: float = 30.0,
) -> None:
    """Stage 4 entry point. Write transcript.md for each section."""
    tickets_dir = output_dir / "tickets"

    for section in sections:
        ticket_dir = tickets_dir / section.ticket_id
        ticket_dir.mkdir(parents=True, exist_ok=True)

        sliced = slice_segments(segments, section, boundary_buffer_seconds)
        md = render_transcript_md(section, sliced)
        (ticket_dir / "transcript.md").write_text(md, encoding="utf-8")
