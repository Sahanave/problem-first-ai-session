# video-kb

Convert a long technical video and a Maven lesson page into a structured, section-level knowledge base.

Each Maven chapter becomes a "ticket" directory containing a timestamp-aligned transcript, a structured summary, and metadata. A root `index.json` and `PROMPT.md` let a future assistant answer questions by searching summaries first, then reading the relevant transcript sections.

## Requirements

- Python 3.11+
- `ffmpeg` and `ffprobe` (for audio extraction)
- An [ElevenLabs](https://elevenlabs.io) API key (for transcription)
- An [OpenAI](https://platform.openai.com) or [Anthropic](https://console.anthropic.com) API key (for summaries)

Install ffmpeg on macOS:
```bash
brew install ffmpeg
```

## Installation

```bash
pip install -e .
```

## Configuration

Create a `.env` file in the project root (or export variables in your shell):

```bash
ELEVENLABS_API_KEY=your_elevenlabs_key_here
OPENAI_API_KEY=your_openai_key_here      # if using openai for summaries (default)
ANTHROPIC_API_KEY=your_anthropic_key_here # if using anthropic for summaries
```

## Usage

### Basic run

```bash
video-kb build \
  --maven-url "https://maven.com/p/321dc3/1-designing-agentic-ai-systems-for-enterprise-use-cases" \
  --video-file "input/my-lesson.mp4" \
  --output-dir "video-kb"
```

This runs the full pipeline:
1. Fetches the Maven page and extracts chapter timestamps
2. Extracts audio from the video via ffmpeg
3. Transcribes the full audio with ElevenLabs
4. Slices the transcript into one `transcript.md` per chapter
5. Writes `metadata.json` for each chapter
6. Generates a structured `summary.md` for each chapter via an LLM
7. Builds a root `index.json` and `PROMPT.md`
8. Validates the output and writes `validation_report.json`

### Output structure

```
video-kb/
  README.md
  PROMPT.md
  index.json
  validation_report.json
  source/
    maven_page.json
    sections.json
    transcript_full.json
  tickets/
    001-pre-session-banter-technical-checks/
      metadata.json
      transcript.md
      summary.md
    002-welcome-introduction/
      ...
```

### All flags

| Flag | Default | Description |
|------|---------|-------------|
| `--maven-url` | required | Maven lesson URL with chapter timestamps |
| `--video-file` | required | Local video file path |
| `--output-dir` | required | Directory to write the knowledge base |
| `--boundary-buffer-seconds` | `30` | Seconds of overlap around section boundaries in transcripts |
| `--force` | off | Overwrite existing output directory |
| `--skip-transcription` | off | Reuse existing `source/transcript_full.json` |
| `--skip-summaries` | off | Skip LLM summary generation |
| `--transcript-json` | — | Path to an existing transcript JSON to use instead of calling ElevenLabs |
| `--summarizer-provider` | `openai` | LLM provider for summaries: `openai` or `anthropic` |
| `--transcription-provider` | `elevenlabs` | Label recorded in metadata (informational) |

### Re-running without re-transcribing

Transcription is the slowest and most expensive step. Skip it on subsequent runs:

```bash
video-kb build \
  --maven-url "https://maven.com/p/..." \
  --video-file "input/my-lesson.mp4" \
  --output-dir "video-kb" \
  --force \
  --skip-transcription
```

### Using Anthropic for summaries

```bash
video-kb build \
  --maven-url "https://maven.com/p/..." \
  --video-file "input/my-lesson.mp4" \
  --output-dir "video-kb" \
  --summarizer-provider anthropic
```

### Using an existing transcript file

If you already have a raw ElevenLabs JSON response saved:

```bash
video-kb build \
  --maven-url "https://maven.com/p/..." \
  --video-file "input/my-lesson.mp4" \
  --output-dir "video-kb" \
  --transcript-json path/to/transcript.json
```

## Querying the knowledge base

After building, open `PROMPT.md` in the output directory. It contains instructions for using the knowledge base with an LLM assistant.

The recommended workflow is:
1. Point an assistant at the output directory
2. Ask it to read `index.json` first
3. It searches `summary.md` files to find relevant tickets
4. It reads `transcript.md` only for the relevant tickets
5. It cites ticket IDs and timestamps in its answers

## Running tests

```bash
pip install pytest
pytest tests/ -v
```


video-kb build \
  --maven-url "https://maven.com/p/321dc3" \
  --video-file "videos/session1/GMT20260307-165816.mp4" \
  --output-dir "videos/session1" \
