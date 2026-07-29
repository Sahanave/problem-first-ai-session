# Codebase Research Document: video-kb

## High-level summary

This repository is the **video-kb** Python package (`0.1.0`): a CLI that converts one Maven lesson URL and one local video file into a structured, section-level knowledge base. The pipeline extracts audio with ffmpeg, transcribes with ElevenLabs, slices by Maven chapter timestamps into per-chapter “ticket” directories (`metadata.json`, `transcript.md`, `summary.md`), then writes root `index.json`, `PROMPT.md`, `README.md`, and `validation_report.json`. Package code lives under [`src/video_kb/`](src/video_kb/) (12 modules); tests under [`tests/`](tests/) (5 modules); a first-pass product spec is in [`design.md`](design.md); usage docs are in [`README.md`](README.md). Under [`videos/`](videos/), four completed Demo Day sessions (`cohort5_session1/2`, `cohort6_session1/2`) each contain an `agent/` knowledge base (12–17 tickets, all with `validation_report.json` status `"passed"`), plus raw MP4s and a Demo Day zip.

---

## Repository layout

```
problem-first-ai-session/
  pyproject.toml          # package video-kb, entry point video-kb
  README.md               # install / CLI usage
  design.md               # v0 product/spec document
  .gitignore
  src/video_kb/           # implementation
  tests/                  # pytest suite
  videos/                 # input videos + generated agent KBs
  lf-test/                # local Python venv (not package source)
```

**Package config** ([`pyproject.toml`](pyproject.toml)): Python `>=3.11`; deps `click`, `requests`, `beautifulsoup4`, `lxml`, `openai`, `python-dotenv`; console script `video-kb = "video_kb.cli:cli"`.

**Git commits present:** `9846e4f` Implement video-to-ticket knowledge base generator → `a40720c` Add .gitignore → `be2b62b` Add README → `b8b4859` add.

---

## Data flow (as implemented)

```mermaid
flowchart LR
  MavenURL[Maven lesson URL] --> maven
  VideoFile[Local MP4] --> video
  video -->|"duration, work/audio.wav"| maven
  video --> transcription
  maven -->|"sections + source/*.json"| slicing
  transcription -->|"segments + transcript_full.json"| slicing
  transcription --> tickets
  slicing -->|"tickets/*/transcript.md"| tickets
  tickets -->|"metadata.json"| summarization
  transcription --> summarization
  summarization -->|"summary.md"| indexing
  tickets --> indexing
  indexing -->|"index.json + PROMPT.md"| validation
  validation -->|"validation_report.json"| done[Output dir]
  cli[_write_readme] --> done
```

Actual CLI stage order in [`cli.py`](src/video_kb/cli.py): Stage 2 (video) → Stage 1 (maven) → Stage 3 (transcription) → Stage 4 (slice) → Stage 5 (metadata) → Stage 6 (summaries) → Stages 7–8 (index/PROMPT) → validation → README. Exit code `2` if validation status ≠ `"passed"`.

---

## Detailed findings by area

### 1. Shared models and utils

[`models.py`](src/video_kb/models.py) defines three dataclasses, each with `to_dict()` via `asdict`:

- `Section` — `section_number`, `ticket_id`, `title`, `start_time`, `end_time`, `start_seconds`, `end_seconds`, `source_url`
- `TranscriptSegment` — `start_seconds`, `end_seconds`, `speaker`, `text`
- `TicketMetadata` — section fields plus `source_video`, `transcription_provider`, `has_speaker_diarization`, `has_word_timestamps`

[`utils.py`](src/video_kb/utils.py): `time_to_seconds`, `seconds_to_time` (always `HH:MM:SS`), `slugify` (max 80 chars), `make_ticket_id` → `"{NNN}-{slug}"`.

[`__init__.py`](src/video_kb/__init__.py) is empty.

---

### 2. CLI orchestration

[`cli.py`](src/video_kb/cli.py) — Click group `cli`, command `build`.

| Flag | Default / role |
|------|----------------|
| `--maven-url`, `--video-file`, `--output-dir` | required |
| `--boundary-buffer-seconds` | `30.0` |
| `--force` | allow existing output dir |
| `--skip-transcription` | reuse `source/transcript_full.json` |
| `--skip-summaries` | skip Stage 6 |
| `--transcript-json` | alternate transcript path |
| `--summarizer-provider` | `openai` \| `anthropic` |
| `--transcription-provider` | label only (default `elevenlabs`) |

`load_dotenv()` runs at import. `_write_readme` writes lesson title, Maven URL, video path, and section links to `summary.md` files.

---

### 3. Video stage ([`video.py`](src/video_kb/video.py))

- `validate_video` — file must exist
- `get_video_duration` — `ffprobe -print_format json -show_format` → `format.duration`
- `extract_audio` — `ffmpeg -vn -acodec pcm_s16le -ar 16000 -ac 1` → `work/audio.wav`
- `run(video_path, work_dir) -> (duration, audio_path)`

---

### 4. Maven stage ([`maven.py`](src/video_kb/maven.py))

- `fetch_maven_page` — HTTP GET, UA `video-kb/0.1`, timeout 30
- `parse_maven_page` — title from `og:title` / `<title>` / `<h1>`; chapters from `__NEXT_DATA__` (keys `chapters`/`lessons`/`sections`/`agenda`/`curriculum`) or HTML fallback (“In this video” container / leaf elements)
- `_parse_time_value` — `HH:MM:SS`, `MM:SS`, numeric seconds, or `XmYs`
- `build_sections` — strictly increasing starts; end of section i = start of i+1; last end = video duration; last start must be `< duration`
- `run` writes `source/maven_page.json` (`url`, `lesson_title`, `raw_chapters`) and `source/sections.json` (list of `Section.to_dict()`)

---

### 5. Transcription ([`transcription.py`](src/video_kb/transcription.py))

- API: `POST https://api.elevenlabs.io/v1/speech-to-text` with `model_id=scribe_v1`, `timestamps_granularity=word`, `diarize=true`, timeout 600; key from `ELEVENLABS_API_KEY`
- `_normalize_segments` groups `words` into utterances on speaker change → `Speaker {id}` labels
- Persists `source/transcript_full.json`: `{ raw, segments, has_speaker_diarization, has_word_timestamps }`
- `run` can load an existing JSON path instead of calling the API

---

### 6. Transcript slicing ([`transcript_slicing.py`](src/video_kb/transcript_slicing.py))

Overlap rule: include segment if `end >= start−buffer` and `start <= end+buffer` (default buffer 30s).

Writes `tickets/<ticket_id>/transcript.md` with header (`# Transcript: …`, Source, Section range, Ticket ID) and lines `[HH:MM:SS] Speaker …: text`.

---

### 7. Tickets ([`tickets.py`](src/video_kb/tickets.py))

`build_metadata` / `run` write `tickets/<ticket_id>/metadata.json` from each `Section` plus video path and transcription flags.

Example from live output (`videos/cohort5_session1/agent/tickets/003-…/metadata.json`): `ticket_id`, `section_number` 3, times `00:15:02`–`00:24:01`, `transcription_provider` `"elevenlabs"`, diarization/word timestamps `true`.

---

### 8. Summarization ([`summarization.py`](src/video_kb/summarization.py))

- Filters segments to exact `[start_seconds, end_seconds]` (no boundary buffer)
- `SYSTEM_PROMPT` + `SUMMARY_SCHEMA` require headings: Problem statement, Context, Proposed approach, System architecture, Key examples, Evaluation metrics, Failure modes and risks, Retrieval notes, Source references; absent content → exactly `Not discussed`
- Providers: OpenAI Chat Completions `gpt-4o` (`OPENAI_API_KEY`); Anthropic Messages `claude-sonnet-4-6` (`ANTHROPIC_API_KEY`, `anthropic` imported at call time — not listed in `pyproject.toml` dependencies)
- On failure: writes error placeholder summary, continues; returns list of failed `ticket_id`s

---

### 9. Indexing ([`indexing.py`](src/video_kb/indexing.py))

- `build_index` — one entry per section: `ticket_id`, `title`, `start_time`, `end_time`, `summary_path`, `transcript_path`, `keywords`
- Keywords: title words ≥4 chars + words from `## Retrieval notes` in summary if present
- Writes `index.json` and fixed `PROMPT.md` retrieval instructions (read index → search summaries → read relevant transcripts → cite ticket ID/timestamps)

---

### 10. Validation ([`validation.py`](src/video_kb/validation.py))

Checks root files (`index.json`, `PROMPT.md`), source files (`sections.json`, `transcript_full.json`), per-ticket dir/`metadata.json`/`transcript.md`/`summary.md`, time ordering, final end ≤ duration+5s, summary heading presence.

Report shape written to `validation_report.json`:

```json
{
  "status": "passed|failed",
  "ticket_count": N,
  "missing_transcripts": [],
  "missing_summaries": [],
  "errors": [],
  "warnings": [{"ticket_id": "...", "message": "..."}]
}
```

Status fails if errors or missing transcripts/summaries; warnings alone do not fail.

---

### 11. Tests

| File | Covers |
|------|--------|
| [`test_maven.py`](tests/test_maven.py) | time parse, HTML parse, `build_sections` end times / ticket IDs / rejection of non-increasing or beyond-duration |
| [`test_transcript_slicing.py`](tests/test_transcript_slicing.py) | buffer include/exclude, MD render with/without speaker |
| [`test_tickets.py`](tests/test_tickets.py) | metadata file + all `TicketMetadata` fields |
| [`test_indexing.py`](tests/test_indexing.py) | `index.json` keys, `PROMPT.md` presence |
| [`test_validation.py`](tests/test_validation.py) | pass; fail on missing summary/transcript; report file written |

No `conftest.py`. Pytest configured via `[tool.pytest.ini_options]` in `pyproject.toml`.

---

### 12. Spec and docs on disk

- [`README.md`](README.md) — requirements (Python 3.11+, ffmpeg/ffprobe, ElevenLabs + OpenAI/Anthropic keys), `pip install -e .`, `video-kb build` flags, output tree, query workflow, `pytest tests/ -v`
- [`design.md`](design.md) — v0 spec mirroring the eight pipeline stages, data models, summary schema, CLI flags, validation checks, and acceptance criteria (source of the stage numbering used in `cli.py` comments)

---

### 13. Generated artifacts under `videos/`

| Session | Video | Tickets | Maven URL (from agent README/source) | Validation |
|---------|-------|---------|--------------------------------------|------------|
| `cohort5_session1` | `GMT20260307-165816.mp4` | 17 | `https://maven.com/p/321dc3` | passed |
| `cohort5_session2` | `GMT20260307-235128.mp4` | 14 | `https://maven.com/p/d13023` | passed |
| `cohort6_session1` | `GMT20260530-155743.mp4` | 13 | `https://maven.com/p/2b7917/...` | passed |
| `cohort6_session2` | `GMT20260530-235750.mp4` | 12 | `https://maven.com/p/23a1a8/...` | passed |

Each `agent/` contains: `PROMPT.md`, `README.md`, `index.json`, `validation_report.json`, `source/{maven_page,sections,transcript_full}.json`, `tickets/<id>/{metadata,summary,transcript}`, `work/audio.wav`.

Also present: `videos/Demo Day Vids/` (3 MP4s, no agent KB) and `Demo Day Vids-20260627T170017Z-3-001.zip`.

Concrete transcript sample (cohort5_session1): `transcript_full.json` has `has_speaker_diarization`/`has_word_timestamps` true; first segment speaker `"Speaker speaker_0"`, text `"Hey, Ravi."`; raw ElevenLabs fields include `language_code`, `words`, `audio_duration_secs`.

---

## Cross-component connections

| Producer | Consumer(s) | Artifact / value |
|----------|-------------|------------------|
| `video.run` | `maven.run`, `validation.run`, `transcription.run` | duration; `work/audio.wav` |
| `maven.run` | slicing, tickets, summarization, indexing, validation | `list[Section]`; `source/*.json` |
| `transcription.run` | slicing, summarization, tickets | `segments`; diarization/word flags; `transcript_full.json` |
| `transcript_slicing.run` | (filesystem) | buffered `transcript.md` |
| `tickets.run` | indexing (indirect via paths), validation | `metadata.json` |
| `summarization.run` | indexing keywords, validation schema | unbuffered-range `summary.md` |
| `indexing.run` | validation | `index.json`, `PROMPT.md` |
| `validation.run` | CLI exit code | `validation_report.json` |

Boundary-buffer behavior is split across components: slicing includes ±30s overlap in `transcript.md`; summarization filters to the exact section window so neighbor content does not enter summaries.
