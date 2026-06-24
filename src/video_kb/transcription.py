"""Stage 3: Transcribe audio using ElevenLabs Speech-to-Text."""

import json
import os
import sys
from pathlib import Path

import requests

from .models import TranscriptSegment


ELEVENLABS_STT_URL = "https://api.elevenlabs.io/v1/speech-to-text"


def _get_api_key() -> str:
    key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not key:
        raise SystemExit(
            "Error: ELEVENLABS_API_KEY environment variable is not set."
        )
    return key


def _call_elevenlabs(audio_path: Path, api_key: str) -> dict:
    """Send audio to ElevenLabs and return the raw JSON response."""
    with open(audio_path, "rb") as audio_file:
        try:
            resp = requests.post(
                ELEVENLABS_STT_URL,
                headers={"xi-api-key": api_key},
                files={"file": (audio_path.name, audio_file, "audio/wav")},
                data={
                    "model_id": "scribe_v1",
                    "timestamps_granularity": "word",
                    "diarize": "true",
                },
                timeout=600,
            )
        except requests.RequestException as e:
            raise SystemExit(f"Error: ElevenLabs request failed: {e}") from e

    if not resp.ok:
        raise SystemExit(
            f"Error: ElevenLabs returned HTTP {resp.status_code}:\n{resp.text}"
        )

    try:
        return resp.json()
    except json.JSONDecodeError as e:
        raise SystemExit(f"Error: could not parse ElevenLabs response as JSON: {e}") from e


def _normalize_segments(raw: dict) -> tuple[list[TranscriptSegment], bool, bool]:
    """
    Normalize the ElevenLabs response into TranscriptSegment objects.
    Returns (segments, has_speaker_diarization, has_word_timestamps).
    """
    segments: list[TranscriptSegment] = []
    has_diarization = False
    has_word_timestamps = False

    # ElevenLabs scribe_v1 response shape:
    # {
    #   "text": "...",
    #   "words": [{"text": "...", "type": "word"|"spacing", "start": float, "end": float, "speaker_id": "..."}],
    #   "language_code": "..."
    # }
    words = raw.get("words") or []
    if words:
        has_word_timestamps = True

    # Check if any word has a speaker_id
    speaker_ids = {w.get("speaker_id") for w in words if w.get("speaker_id")}
    has_diarization = bool(speaker_ids)

    # Group words into sentence-level segments by speaker change or long pause
    if not words:
        # No word-level data; treat the whole text as one segment
        text = raw.get("text", "").strip()
        if not text:
            raise SystemExit("Error: ElevenLabs returned an empty transcription.")
        segments.append(
            TranscriptSegment(
                start_seconds=0.0,
                end_seconds=0.0,
                speaker=None,
                text=text,
            )
        )
        return segments, has_diarization, has_word_timestamps

    # Group word tokens into utterance segments
    current_words: list[dict] = []
    current_speaker: str | None = None

    def flush(wlist: list[dict], speaker: str | None) -> None:
        if not wlist:
            return
        text_parts = []
        for w in wlist:
            if w.get("type") == "spacing":
                if text_parts:
                    text_parts[-1] += w.get("text", " ")
            else:
                text_parts.append(w.get("text", ""))
        text = "".join(text_parts).strip()
        if not text:
            return
        start = next(
            (w["start"] for w in wlist if w.get("type") == "word" and "start" in w),
            0.0,
        )
        end = next(
            (w["end"] for w in reversed(wlist) if w.get("type") == "word" and "end" in w),
            0.0,
        )
        label = f"Speaker {speaker}" if speaker else None
        segments.append(
            TranscriptSegment(
                start_seconds=float(start),
                end_seconds=float(end),
                speaker=label,
                text=text,
            )
        )

    for word in words:
        w_speaker = word.get("speaker_id") or None
        w_type = word.get("type", "word")

        # Flush on speaker change (only for actual word tokens, not spacing)
        if w_type == "word" and w_speaker != current_speaker and current_words:
            flush(current_words, current_speaker)
            current_words = []
            current_speaker = w_speaker

        if w_type == "word" and not current_words:
            current_speaker = w_speaker

        current_words.append(word)

    flush(current_words, current_speaker)

    if not segments:
        raise SystemExit("Error: ElevenLabs transcription produced no segments.")

    return segments, has_diarization, has_word_timestamps


def run(
    audio_path: Path,
    output_dir: Path,
    existing_transcript_path: Path | None = None,
) -> tuple[list[TranscriptSegment], bool, bool]:
    """
    Stage 3 entry point.
    If existing_transcript_path is given, load from disk instead of calling the API.
    Returns (segments, has_speaker_diarization, has_word_timestamps).
    """
    source_dir = output_dir / "source"
    source_dir.mkdir(parents=True, exist_ok=True)
    transcript_path = source_dir / "transcript_full.json"

    if existing_transcript_path:
        try:
            raw = json.loads(existing_transcript_path.read_text())
        except (OSError, json.JSONDecodeError) as e:
            raise SystemExit(f"Error: could not load transcript JSON: {e}") from e
    else:
        api_key = _get_api_key()
        raw = _call_elevenlabs(audio_path, api_key)

    # Validate timestamps are present
    if not raw.get("words") and not raw.get("text"):
        raise SystemExit(
            "Error: ElevenLabs response contains neither 'words' nor 'text'."
        )

    segments, has_diarization, has_word_timestamps = _normalize_segments(raw)

    # Persist: save raw response + normalized segments
    persist = {
        "raw": raw,
        "segments": [s.to_dict() for s in segments],
        "has_speaker_diarization": has_diarization,
        "has_word_timestamps": has_word_timestamps,
    }
    transcript_path.write_text(json.dumps(persist, indent=2, ensure_ascii=False))

    return segments, has_diarization, has_word_timestamps
