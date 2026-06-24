from dataclasses import dataclass, asdict
from typing import Optional


@dataclass
class Section:
    section_number: int
    ticket_id: str
    title: str
    start_time: str
    end_time: str
    start_seconds: float
    end_seconds: float
    source_url: str

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class TranscriptSegment:
    start_seconds: float
    end_seconds: float
    speaker: Optional[str]
    text: str

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class TicketMetadata:
    ticket_id: str
    section_number: int
    title: str
    source_url: str
    source_video: str
    start_time: str
    end_time: str
    start_seconds: float
    end_seconds: float
    transcription_provider: str
    has_speaker_diarization: bool
    has_word_timestamps: bool

    def to_dict(self) -> dict:
        return asdict(self)
