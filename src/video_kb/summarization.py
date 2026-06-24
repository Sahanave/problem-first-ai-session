"""Stage 6: Generate structured summary.md for each section using an LLM."""

import os
import sys
from pathlib import Path
from typing import Optional

from .models import Section, TranscriptSegment, TicketMetadata
from .utils import seconds_to_time

SUMMARY_SCHEMA = """\
# Summary: {title}

## Problem statement

## Context

## Proposed approach

## System architecture

## Key examples

## Evaluation metrics

## Failure modes and risks

## Retrieval notes

## Source references
- Ticket ID: `{ticket_id}`
- Section time: `{start_time}–{end_time}`
- Source URL: `{source_url}`"""

SYSTEM_PROMPT = """\
You are summarizing one section of a technical presentation.

Use only the provided transcript and metadata.

Do not invent details.
Do not infer metrics, architecture, risks, or implementation details unless they are \
clearly supported by the transcript.
If a field is not discussed, write exactly: Not discussed.

Return Markdown using this exact structure:

# Summary: <Section Title>

## Problem statement

## Context

## Proposed approach

## System architecture

## Key examples

## Evaluation metrics

## Failure modes and risks

## Retrieval notes

## Source references"""


def _filter_segments_for_summary(
    segments: list[TranscriptSegment],
    section: Section,
) -> list[TranscriptSegment]:
    """Return only segments within the section's actual time range (no buffer)."""
    return [
        s
        for s in segments
        if s.end_seconds >= section.start_seconds
        and s.start_seconds <= section.end_seconds
    ]


def _build_transcript_block(
    segments: list[TranscriptSegment],
    section: Section,
) -> str:
    in_range = _filter_segments_for_summary(segments, section)
    if not in_range:
        return "(No transcript content for this section.)"
    lines = []
    for seg in in_range:
        ts = f"[{seconds_to_time(seg.start_seconds)}]"
        if seg.speaker:
            lines.append(f"{ts} {seg.speaker}: {seg.text}")
        else:
            lines.append(f"{ts} {seg.text}")
    return "\n".join(lines)


def _call_openai(prompt: str, api_key: str, model: str = "gpt-4o") -> str:
    from openai import OpenAI

    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
    )
    return response.choices[0].message.content or ""


def _call_anthropic(prompt: str, api_key: str) -> str:
    import anthropic

    client = anthropic.Anthropic(api_key=api_key)
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=4096,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": prompt}],
    )
    return message.content[0].text


def _generate_summary(
    section: Section,
    transcript_block: str,
    provider: str,
) -> str:
    user_prompt = f"""\
Section title: {section.title}
Section time: {section.start_time}–{section.end_time}
Ticket ID: {section.ticket_id}
Source URL: {section.source_url}

Transcript:
{transcript_block}

Generate the structured summary following the schema in the system prompt.
Fill in the Source references section with the metadata above."""

    if provider == "openai":
        api_key = os.environ.get("OPENAI_API_KEY", "").strip()
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY is not set.")
        return _call_openai(user_prompt, api_key)
    elif provider == "anthropic":
        api_key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
        if not api_key:
            raise RuntimeError("ANTHROPIC_API_KEY is not set.")
        return _call_anthropic(user_prompt, api_key)
    else:
        raise RuntimeError(f"Unknown summarizer provider: {provider}")


def _error_summary(section: Section, error: str) -> str:
    return f"""\
# Summary: {section.title}

> **Error:** Summary generation failed.
> {error}

## Problem statement
Not discussed.

## Context
Not discussed.

## Proposed approach
Not discussed.

## System architecture
Not discussed.

## Key examples
Not discussed.

## Evaluation metrics
Not discussed.

## Failure modes and risks
Not discussed.

## Retrieval notes
Summary generation failed — see error above.

## Source references
- Ticket ID: `{section.ticket_id}`
- Section time: `{section.start_time}–{section.end_time}`
- Source URL: `{section.source_url}`
"""


def run(
    sections: list[Section],
    segments: list[TranscriptSegment],
    output_dir: Path,
    provider: str = "openai",
) -> list[str]:
    """
    Stage 6 entry point. Generate summary.md for each section.
    Returns a list of ticket_ids where generation failed.
    """
    failed: list[str] = []
    tickets_dir = output_dir / "tickets"

    for section in sections:
        ticket_dir = tickets_dir / section.ticket_id
        ticket_dir.mkdir(parents=True, exist_ok=True)
        summary_path = ticket_dir / "summary.md"

        transcript_block = _build_transcript_block(segments, section)

        try:
            summary_md = _generate_summary(section, transcript_block, provider)
        except Exception as e:
            print(
                f"  Warning: summary generation failed for '{section.ticket_id}': {e}",
                file=sys.stderr,
            )
            summary_md = _error_summary(section, str(e))
            failed.append(section.ticket_id)

        summary_path.write_text(summary_md, encoding="utf-8")

    return failed
