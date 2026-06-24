"""Stage 5: Write ticket metadata.json for each section."""

import json
from pathlib import Path

from .models import Section, TicketMetadata


def build_metadata(
    section: Section,
    source_video: str,
    transcription_provider: str,
    has_speaker_diarization: bool,
    has_word_timestamps: bool,
) -> TicketMetadata:
    return TicketMetadata(
        ticket_id=section.ticket_id,
        section_number=section.section_number,
        title=section.title,
        source_url=section.source_url,
        source_video=source_video,
        start_time=section.start_time,
        end_time=section.end_time,
        start_seconds=section.start_seconds,
        end_seconds=section.end_seconds,
        transcription_provider=transcription_provider,
        has_speaker_diarization=has_speaker_diarization,
        has_word_timestamps=has_word_timestamps,
    )


def run(
    sections: list[Section],
    source_video: str,
    transcription_provider: str,
    has_speaker_diarization: bool,
    has_word_timestamps: bool,
    output_dir: Path,
) -> list[TicketMetadata]:
    """Stage 5 entry point. Write metadata.json for each section."""
    tickets_dir = output_dir / "tickets"
    all_metadata: list[TicketMetadata] = []

    for section in sections:
        ticket_dir = tickets_dir / section.ticket_id
        ticket_dir.mkdir(parents=True, exist_ok=True)

        meta = build_metadata(
            section,
            source_video,
            transcription_provider,
            has_speaker_diarization,
            has_word_timestamps,
        )
        (ticket_dir / "metadata.json").write_text(
            json.dumps(meta.to_dict(), indent=2, ensure_ascii=False)
        )
        all_metadata.append(meta)

    return all_metadata
