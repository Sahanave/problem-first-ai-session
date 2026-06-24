"""Stages 7 & 8: Build root index.json and PROMPT.md."""

import json
import re
from pathlib import Path

from .models import Section


PROMPT_MD = """\
# Retrieval Prompt

You are answering questions using this video knowledge base.

When a user asks a question:

1. Read `index.json`.
2. Search the `summary.md` files first.
3. Identify the most relevant tickets.
4. Read the `transcript.md` files only for the relevant tickets.
5. Prefer tickets whose problem statement, proposed approach, architecture, examples, \
metrics, or failure modes match the user's question.
6. When making claims, cite the ticket ID and transcript timestamp where possible.
7. If no strong match exists, say that no strong match was found.
8. Do not invent architecture, metrics, evaluation results, or user claims that are \
not present in the transcript or summary.

Answer format:

- Direct answer
- Relevant examples
- Supporting transcript references
- Caveats or missing information
"""


def _extract_keywords(section: Section, summary_path: Path) -> list[str]:
    """
    Extract keywords from the section title and the Retrieval notes section
    of the summary.
    """
    keywords: set[str] = set()

    # Words from title (≥4 chars)
    for word in re.findall(r"[a-zA-Z]{4,}", section.title):
        keywords.add(word.lower())

    if summary_path.exists():
        text = summary_path.read_text(encoding="utf-8")
        # Extract the Retrieval notes section
        m = re.search(
            r"##\s+Retrieval notes\s*\n(.*?)(?:\n##|\Z)",
            text,
            re.DOTALL | re.IGNORECASE,
        )
        if m:
            notes = m.group(1)
            # Pull out bullet items and words
            for word in re.findall(r"[a-zA-Z]{4,}", notes):
                keywords.add(word.lower())

    return sorted(keywords)


def build_index(sections: list[Section], output_dir: Path) -> list[dict]:
    entries: list[dict] = []
    tickets_dir = output_dir / "tickets"

    for section in sections:
        ticket_dir = tickets_dir / section.ticket_id
        summary_path = ticket_dir / "summary.md"
        transcript_path = ticket_dir / "transcript.md"

        keywords = _extract_keywords(section, summary_path)

        entries.append(
            {
                "ticket_id": section.ticket_id,
                "title": section.title,
                "start_time": section.start_time,
                "end_time": section.end_time,
                "summary_path": str(
                    summary_path.relative_to(output_dir)
                ),
                "transcript_path": str(
                    transcript_path.relative_to(output_dir)
                ),
                "keywords": keywords,
            }
        )

    return entries


def run(sections: list[Section], output_dir: Path) -> None:
    """Stages 7 & 8 entry point. Write index.json and PROMPT.md."""
    index = build_index(sections, output_dir)
    (output_dir / "index.json").write_text(
        json.dumps(index, indent=2, ensure_ascii=False)
    )
    (output_dir / "PROMPT.md").write_text(PROMPT_MD, encoding="utf-8")
