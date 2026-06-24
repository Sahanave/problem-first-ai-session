Here’s a first-pass spec document you can copy into a repo issue, PRD, or implementation ticket.

# Spec: Video-to-Ticket Knowledge Base Generator

> **Version: v0.** Accepted risk: Maven chapter timestamps are assumed to align to the user-provided video's timeline. No offset calibration is done in v0, so some section boundaries may be slightly off. This is acceptable for v0 — the 30s boundary buffer (see Stage 4) is intended to absorb most misalignment in the transcripts.

## 1. Overview

Build a local repo-generation tool that converts a long technical video and a Maven lesson page into a structured, section-level knowledge base.

The tool takes:

* A Maven lesson URL containing chapter timestamps.
* A user-provided video file corresponding to that Maven lesson.
* An ElevenLabs API key for transcription.

It outputs a repository where each Maven chapter becomes a “ticket” directory. Each ticket contains a timestamp-aligned transcript, a structured summary, and metadata. The generated repo also includes a root-level prompt and index so future assistants can answer questions by first searching summaries, then reading the relevant transcript sections.

---

## 2. Goals

### Primary goals

1. Parse a Maven lesson page and extract chapter titles and start timestamps.
2. Transcribe the user-provided video using ElevenLabs.
3. Split the full transcript into chapter-level transcripts using Maven timestamps.
4. Generate one directory per chapter.
5. Generate a structured `summary.md` for each chapter.
6. Generate a root-level `index.json` for retrieval.
7. Generate a root-level `PROMPT.md` that instructs an assistant how to use the repo.

### Non-goals for MVP

The MVP will not include:

* A web UI.
* Full semantic search or vector database.
* Human review interface.
* Automatic screenshot selection.
* Mermaid diagram generation from video frames.
* Multi-video course-level indexing.
* Real-time transcription.

These can be added in later versions.

---

## 3. Inputs

### 3.1 Maven lesson URL

Example:

```text
https://maven.com/p/321dc3/1-designing-agentic-ai-systems-for-enterprise-use-cases
```

The Maven page is used as the canonical source for:

* Lesson title.
* Chapter titles.
* Chapter start timestamps.

The Maven page is not assumed to provide the full transcript or downloadable video.

### 3.2 User-provided video file

The user provides a local video file, for example:

```text
input/designing-agentic-ai-systems-for-enterprise-use-cases.mp4
```

The video file is used as the source for:

* Audio extraction.
* Full-video transcription.
* Final video duration.
* Future screenshot extraction.

### 3.3 Environment variables

Required:

```bash
ELEVENLABS_API_KEY=...
```

Optional:

```bash
OPENAI_API_KEY=...
```

The summarization provider can be configurable, but the MVP may assume one default LLM provider.

---

## 4. Outputs

The tool generates a repo with this structure:

```text
video-kb/
  README.md
  PROMPT.md
  index.json
  source/
    maven_page.json
    sections.json
    transcript_full.json
  tickets/
    001-pre-session-banter-technical-checks/
      metadata.json
      transcript.md
      summary.md
    002-welcome-introduction-to-the-problem-first-approach/
      metadata.json
      transcript.md
      summary.md
    003-the-musketeers-automating-healthcare-claims-processing/
      metadata.json
      transcript.md
      summary.md
```

---

## 5. Core Concepts

### 5.1 Ticket

A ticket is a directory representing one logical video chapter.

Each ticket corresponds to one Maven chapter.

A ticket is not a GitHub/Jira/Linear ticket. In this project, “ticket” simply means a structured directory containing generated knowledge artifacts for a section of the video.

### 5.2 Section

A section is a chapter extracted from the Maven page.

Each section has:

* Stable numeric ordering.
* Slugified ticket ID.
* Human-readable title.
* Start timestamp.
* End timestamp.
* Source URL.
* Corresponding transcript slice.

### 5.3 Transcript

A transcript is timestamp-aligned text generated from the video.

The full video should be transcribed once. The tool should then split the transcript into section-level transcript files.

The transcript should include timestamps and speaker labels when available.

### 5.4 Summary

A summary is a structured Markdown file generated from one section’s transcript.

The summary should only include information supported by the transcript. If something is not discussed, the summary should explicitly say `Not discussed`.

---

## 6. Pipeline

### Stage 1: Parse Maven lesson page

Input:

```text
maven_url
```

Output:

```text
source/maven_page.json
source/sections.json
```

Responsibilities:

1. Fetch the Maven lesson page.
2. Extract lesson title.
3. Extract chapter list.
4. Extract each chapter’s start timestamp.
5. Generate a normalized `sections.json`.

Example `sections.json`:

```json
[
  {
    "section_number": 1,
    "ticket_id": "001-pre-session-banter-technical-checks",
    "title": "Pre-session Banter & Technical Checks",
    "start_time": "00:00:00",
    "end_time": "00:08:56",
    "source_url": "https://maven.com/p/321dc3/1-designing-agentic-ai-systems-for-enterprise-use-cases"
  },
  {
    "section_number": 2,
    "ticket_id": "002-welcome-introduction-to-the-problem-first-approach",
    "title": "Welcome & Introduction to the Problem-First Approach",
    "start_time": "00:08:56",
    "end_time": "00:15:02",
    "source_url": "https://maven.com/p/321dc3/1-designing-agentic-ai-systems-for-enterprise-use-cases"
  }
]
```

End time rule:

* For each section except the last, `end_time` is the next section’s `start_time`.
* For the final section, `end_time` is the video duration extracted from the local video file.

---

### Stage 2: Extract audio from video

Input:

```text
input/video.mp4
```

Output:

```text
work/audio.wav
```

Responsibilities:

1. Validate that the video file exists.
2. Extract video duration.
3. Extract audio using `ffmpeg`.
4. Store audio in a format accepted by ElevenLabs.

Recommended audio output:

```text
work/audio.wav
```

Implementation note:

```bash
ffmpeg -i input/video.mp4 -vn -acodec pcm_s16le -ar 16000 -ac 1 work/audio.wav
```

---

### Stage 3: Transcribe full video with ElevenLabs

Input:

```text
work/audio.wav
```

Output:

```text
source/transcript_full.json
```

Responsibilities:

1. Send the full extracted audio to ElevenLabs.
2. Request timestamped transcription.
3. Request speaker diarization when available.
4. Persist the raw provider response.
5. Normalize transcript segments into an internal format.

The normalized transcript should preserve:

* Segment start time.
* Segment end time.
* Speaker label when available.
* Text.
* Word-level timestamps when available.

Example normalized segment:

```json
{
  "start_seconds": 902.4,
  "end_seconds": 917.8,
  "speaker": "Speaker 1",
  "text": "Today we are going to walk through the healthcare claims processing agent..."
}
```

---

### Stage 4: Slice transcript into sections

Input:

```text
source/sections.json
source/transcript_full.json
```

Output:

```text
tickets/<ticket_id>/transcript.md
```

Responsibilities:

1. For each section, identify transcript segments overlapping the section time range.
2. Include a small configurable buffer around boundaries.
3. Write a readable Markdown transcript for each section.

Recommended slicing rule:

```text
include segment if:
segment.end_seconds >= section.start_seconds - boundary_buffer_seconds
AND
segment.start_seconds <= section.end_seconds + boundary_buffer_seconds
```

Default boundary buffer:

```text
30 seconds
```

Note: the buffer is included in `transcript.md` for readability/context only. Because the buffer pulls in segments from neighbouring sections, summary generation (Stage 6) must **ignore** the buffered overlap and only use segments within the section's actual `[start_seconds, end_seconds]` range.

Example `transcript.md`:

```md
# Transcript: The Musketeers: Automating Healthcare Claims Processing

Source: https://maven.com/p/321dc3/1-designing-agentic-ai-systems-for-enterprise-use-cases  
Section: 00:15:02–00:24:01  
Ticket ID: 003-the-musketeers-automating-healthcare-claims-processing

## Transcript

[00:15:04] Speaker 1: Today we are going to walk through the healthcare claims processing agent.

[00:15:31] Speaker 2: The core problem is that claims teams need to reconcile inconsistent documents...
```

---

### Stage 5: Generate ticket metadata

Input:

```text
source/sections.json
video metadata
transcription metadata
```

Output:

```text
tickets/<ticket_id>/metadata.json
```

Example:

```json
{
  "ticket_id": "003-the-musketeers-automating-healthcare-claims-processing",
  "section_number": 3,
  "title": "The Musketeers: Automating ealthcare Claims Processing",
  "source_url": "https://maven.com/p/321dc3/1-designing-agentic-ai-systems-for-enterprise-use-cases",
  "source_video": "input/designing-agentic-ai-systems-for-enterprise-use-cases.mp4",
  "start_time": "00:15:02",
  "end_time": "00:24:01",
  "start_seconds": 902,
  "end_seconds": 1441,
  "transcription_provider": "elevenlabs",
  "has_speaker_diarization": true,
  "has_word_timestamps": true
}
```

---

### Stage 6: Generate structured summary

Input:

```text
tickets/<ticket_id>/transcript.md
tickets/<ticket_id>/metadata.json
```

Output:

```text
tickets/<ticket_id>/summary.md
```

Each `summary.md` must follow this schema:

```md
# Summary: <Section Title>

## Problem statement

Describe the problem being addressed in this section.

If not discussed, write:

Not discussed.

## Context

Explain the relevant business, user, technical, or organizational context.

If not discussed, write:

Not discussed.

## Proposed approach

Describe the proposed solution, agent, system, workflow, product, or architecture.

If not discussed, write:

Not discussed.

## System architecture

Describe the system components and how they interact.

If not discussed, write:

Not discussed.

## Key examples

List concrete examples, demos, workflows, or use cases discussed.

If no examples are discussed, write:

Not discussed.

## Evaluation metrics

List metrics, success criteria, benchmarks, or evaluation methods.

If not discussed, write:

Not discussed.

## Failure modes and risks

List risks, edge cases, failure modes, open questions, or limitations.

If not discussed, write:

Not discussed.

## Retrieval notes

List keywords, phrases, concepts, and scenarios that should make this ticket relevant to a future user query.

## Source references

- Ticket ID: `<ticket_id>`
- Section time: `<start_time>–<end_time>`
- Source URL: `<source_url>`
```

The summary generator must not invent architecture, metrics, or risks. Missing information must be marked `Not discussed`.

The summary generator must only consume transcript segments within the section's actual `[start_seconds, end_seconds]` range. The boundary-buffer overlap that appears in `transcript.md` (see Stage 4) must be excluded from summarization so content from neighbouring sections does not bleed into the summary.

---

### Stage 7: Build root index

Input:

```text
all tickets/*/metadata.json
all tickets/*/summary.md
```

Output:

```text
index.json
```

Example:

```json
[
  {
    "ticket_id": "003-the-musketeers-automating-healthcare-claims-processing",
    "title": "The Musketeers: Automating Healthcare Claims Processing",
    "start_time": "00:15:02",
    "end_time": "00:24:01",
    "summary_path": "tickets/003-the-musketeers-automating-healthcare-claims-processing/summary.md",
    "transcript_path": "tickets/003-the-musketeers-automating-healthcare-claims-processing/transcript.md",
    "keywords": [
      "healthcare claims",
      "claims processing",
      "agentic workflow",
      "enterprise automation"
    ]
  }
]
```

The `keywords` field should be derived from the section title, summary retrieval notes, and transcript content.

---

### Stage 8: Generate root prompt

Output:

```text
PROMPT.md
```

Required contents:

```md
# Retrieval Prompt

You are answering questions using this video knowledge base.

When a user asks a question:

1. Read `index.json`.
2. Search the `summary.md` files first.
3. Identify the most relevant tickets.
4. Read the `transcript.md` files only for the relevant tickets.
5. Prefer tickets whose problem statement, proposed approach, architecture, examples, metrics, or failure modes match the user’s question.
6. When making claims, cite the ticket ID and transcript timestamp where possible.
7. If no strong match exists, say that no strong match was found.
8. Do not invent architecture, metrics, evaluation results, or user claims that are not present in the transcript or summary.

Answer format:

- Direct answer
- Relevant examples
- Supporting transcript references
- Caveats or missing information
```

---

## 7. CLI Design

The MVP should expose a CLI.

Example command:

```bash
video-kb build \
  --maven-url "https://maven.com/p/321dc3/1-designing-agentic-ai-systems-for-enterprise-use-cases" \
  --video-file "input/designing-agentic-ai-systems-for-enterprise-use-cases.mp4" \
  --output-dir "video-kb"
```

Optional flags:

```bash
--boundary-buffer-seconds 30
--force
--skip-transcription
--skip-summaries
--transcript-json source/transcript_full.json
--summarizer-provider openai
--transcription-provider elevenlabs
```

### CLI behavior

If output directory already exists:

* Default: fail safely.
* With `--force`: overwrite generated files.
* With `--skip-transcription`: reuse existing `source/transcript_full.json`.
* With `--skip-summaries`: generate transcripts and metadata only.

---

## 8. Error Handling

### Maven parsing errors

The tool should fail with a clear error if:

* The Maven URL cannot be loaded.
* No chapter timestamps are found.
* Timestamps cannot be parsed.
* Chapter timestamps are not strictly increasing.

### Video errors

The tool should fail with a clear error if:

* Video file is missing.
* Video duration cannot be extracted.
* Final Maven timestamp is greater than video duration.
* Audio extraction fails.

### Transcription errors

The tool should fail with a clear error if:

* `ELEVENLABS_API_KEY` is missing.
* ElevenLabs request fails.
* The transcription response does not include timestamps.
* The transcription response is empty.

### Summary generation errors

The tool should not silently skip failed summaries.

If summary generation fails for one section:

* Write an error placeholder to `summary.md`.
* Continue processing other sections if possible.
* Report failed sections at the end.

---

## 9. Validation

The tool should include a validation step.

Validation checks:

```text
- source/sections.json exists.
- source/transcript_full.json exists.
- index.json exists.
- PROMPT.md exists.
- Every section has exactly one ticket directory.
- Every ticket has metadata.json.
- Every ticket has transcript.md.
- Every ticket has summary.md.
- Each metadata.json has start_time and end_time.
- Section times are increasing.
- Final section end time is less than or equal to video duration.
- Transcript files are non-empty unless the source section is silent.
- Summary files follow the required schema.
```

Validation output:

```text
validation_report.json
```

Example:

```json
{
  "status": "passed",
  "ticket_count": 17,
  "missing_transcripts": [],
  "missing_summaries": [],
  "warnings": [
    {
      "ticket_id": "017-closing-remarks-cohort-group-photo",
      "message": "Transcript is shorter than expected for section duration."
    }
  ]
}
```

---

## 10. Acceptance Criteria

Given:

```text
- A Maven lesson URL with 17 chapters
- A matching local video file
- A valid ElevenLabs API key
```

The tool must:

1. Extract all visible Maven chapters.
2. Create exactly one ticket directory per chapter.
3. Derive each section’s end time from the next chapter start time.
4. Derive the final section’s end time from the video duration.
5. Transcribe the full video once.
6. Slice the transcript into section-level `transcript.md` files.
7. Preserve timestamps in each transcript.
8. Preserve speaker labels when available.
9. Generate a schema-compliant `summary.md` for each section.
10. Mark absent details as `Not discussed`.
11. Generate `metadata.json` for each ticket.
12. Generate root `index.json`.
13. Generate root `PROMPT.md`.
14. Fail clearly on missing video, missing API key, invalid timestamps, or failed transcription.
15. Be rerunnable without duplicating tickets.

---

## 11. Recommended Implementation Structure

```text
src/video_kb/
  __init__.py
  cli.py
  maven.py
  video.py
  transcription.py
  transcript_slicing.py
  summarization.py
  tickets.py
  indexing.py
  validation.py
  utils.py

tests/
  test_maven.py
  test_transcript_slicing.py
  test_tickets.py
  test_indexing.py
  test_validation.py
```

### Module responsibilities

#### `maven.py`

* Fetch Maven page.
* Parse lesson title.
* Parse chapter titles and timestamps.
* Normalize sections.

#### `video.py`

* Validate video file.
* Extract duration.
* Extract audio using `ffmpeg`.

#### `transcription.py`

* Call ElevenLabs.
* Store raw response.
* Normalize transcript segments.

#### `transcript_slicing.py`

* Convert timestamps to seconds.
* Slice transcript segments by section.
* Apply boundary buffer.
* Render `transcript.md`.

#### `summarization.py`

* Generate structured summaries.
* Enforce summary schema.
* Prevent unsupported claims.
* Exclude boundary-buffer overlap (use only the section's actual time range).

#### `tickets.py`

* Create ticket directories.
* Write `metadata.json`.
* Write `transcript.md`.
* Write `summary.md`.

#### `indexing.py`

* Build root `index.json`.
* Extract keywords.
* Write `PROMPT.md`.

#### `validation.py`

* Validate output repo.
* Write `validation_report.json`.

---

## 12. Data Models

### Section

```python
class Section:
    section_number: int
    ticket_id: str
    title: str
    start_time: str
    end_time: str
    start_seconds: float
    end_seconds: float
    source_url: str
```

### TranscriptSegment

```python
class TranscriptSegment:
    start_seconds: float
    end_seconds: float
    speaker: str | None
    text: str
```

### TicketMetadata

```python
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
```

---

## 13. Summary Generation Prompt

The implementation should use a strict prompt for summary generation.

```text
You are summarizing one section of a technical presentation.

Use only the provided transcript and metadata.

Do not invent details.
Do not infer metrics, architecture, risks, or implementation details unless they are clearly supported by the transcript.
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

## Source references
```

---

## 14. Retrieval Behavior

The generated repo should support a future assistant workflow.

When answering a user query, the assistant should:

1. Read `index.json`.
2. Search across summaries.
3. Select the top relevant ticket candidates.
4. Read the corresponding transcripts.
5. Answer using only supported information.
6. Cite ticket IDs and timestamps.

The generated repo does not need to implement this query system in MVP, but `PROMPT.md`, `index.json`, summaries, and transcripts should be designed to support it.

---

## 15. Future Enhancements

### v2

* Screenshot extraction.
* Screenshot relevance selection.
* Mermaid diagram generation.
* Embedding index.
* Query CLI.

### v3

* Multi-video course support.
* Human review and correction workflow.
* Web UI.
* Transcript editing.
* Summary regeneration by section.
* Export to Notion, GitHub, Linear, or Google Drive.

---

## 16. Open Questions

1. Which summarization provider should be used by default?
2. Should the tool support existing transcript files as an alternative to ElevenLabs?
3. Should transcript slicing use word-level timestamps or segment-level timestamps?
4. Should tickets include screenshots in MVP?
5. Should generated summaries include direct transcript quotes?
6. Should the root index include embeddings, or only plain JSON metadata?
7. Should the repo be optimized for humans, LLM retrieval, or both?
8. Should we support multiple Maven lesson URLs in one run?
9. Should failures stop the whole run or only mark individual tickets as failed?
10. Should the final system include a query command, for example `video-kb ask`?

---

## 17. Recommended MVP Decision

For the first implementation, use this scope:

```text
MVP includes:
- One Maven URL
- One local video file
- ElevenLabs transcription
- Full-video transcription once
- Timestamp-based transcript slicing
- One ticket per Maven chapter
- metadata.json
- transcript.md
- summary.md
- index.json
- PROMPT.md
- validation_report.json

MVP excludes:
- Screenshots
- Diagrams
- Embeddings
- Query CLI
- Web UI
```

This keeps the first version focused on the most important thing: creating a reliable, timestamp-aligned, section-level knowledge base from long-form technical videos.

The main design choice I’d lock in is: **transcribe the full video once, then slice by Maven timestamps.** .

