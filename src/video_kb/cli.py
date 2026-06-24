"""CLI entry point for video-kb."""

import json
import sys
from pathlib import Path

import click
from dotenv import load_dotenv

from . import indexing, maven, summarization, tickets, transcript_slicing, transcription, validation, video

load_dotenv()


@click.group()
def cli():
    """Video-to-Ticket Knowledge Base Generator."""


@cli.command()
@click.option("--maven-url", required=True, help="Maven lesson URL with chapter timestamps.")
@click.option(
    "--video-file",
    required=True,
    type=click.Path(exists=True, path_type=Path),
    help="Local video file to transcribe.",
)
@click.option("--output-dir", required=True, type=click.Path(path_type=Path), help="Output directory.")
@click.option("--boundary-buffer-seconds", default=30.0, show_default=True, help="Buffer around section boundaries (seconds).")
@click.option("--force", is_flag=True, help="Overwrite existing output files.")
@click.option("--skip-transcription", is_flag=True, help="Reuse existing source/transcript_full.json.")
@click.option("--skip-summaries", is_flag=True, help="Skip summary generation.")
@click.option("--transcript-json", type=click.Path(path_type=Path), default=None, help="Use an existing transcript JSON instead of calling ElevenLabs.")
@click.option("--summarizer-provider", default="openai", show_default=True, type=click.Choice(["openai", "anthropic"]), help="LLM provider for summaries.")
@click.option("--transcription-provider", default="elevenlabs", show_default=True, help="Transcription provider label (informational).")
def build(
    maven_url: str,
    video_file: Path,
    output_dir: Path,
    boundary_buffer_seconds: float,
    force: bool,
    skip_transcription: bool,
    skip_summaries: bool,
    transcript_json: Path | None,
    summarizer_provider: str,
    transcription_provider: str,
):
    """Build a video knowledge base from a Maven lesson URL and local video file."""

    # Guard existing output dir
    if output_dir.exists() and not force:
        click.echo(
            f"Error: output directory '{output_dir}' already exists. "
            "Use --force to overwrite.",
            err=True,
        )
        sys.exit(1)

    output_dir.mkdir(parents=True, exist_ok=True)
    work_dir = output_dir / "work"
    work_dir.mkdir(parents=True, exist_ok=True)

    # ── Stage 2: Extract audio & duration ─────────────────────────────────────
    click.echo(f"Stage 2: Extracting audio from {video_file} …")
    duration, audio_path = video.run(video_file, work_dir)
    click.echo(f"  Video duration: {duration:.1f}s  Audio: {audio_path}")

    # ── Stage 1: Parse Maven page ──────────────────────────────────────────────
    click.echo(f"Stage 1: Fetching Maven page {maven_url} …")
    lesson_title, sections = maven.run(maven_url, duration, output_dir)
    click.echo(f"  Lesson: {lesson_title!r}  Sections: {len(sections)}")

    # ── Stage 3: Transcription ─────────────────────────────────────────────────
    existing_path: Path | None = None
    if skip_transcription or transcript_json:
        if transcript_json:
            existing_path = transcript_json
        else:
            existing_path = output_dir / "source" / "transcript_full.json"
        click.echo(f"Stage 3: Loading transcript from {existing_path} …")
    else:
        click.echo("Stage 3: Transcribing audio with ElevenLabs …")

    segments, has_diarization, has_word_ts = transcription.run(
        audio_path, output_dir, existing_path
    )
    click.echo(
        f"  Segments: {len(segments)}  "
        f"Diarization: {has_diarization}  Word timestamps: {has_word_ts}"
    )

    # ── Stage 4: Slice transcripts ─────────────────────────────────────────────
    click.echo("Stage 4: Slicing transcript into sections …")
    transcript_slicing.run(sections, segments, output_dir, boundary_buffer_seconds)

    # ── Stage 5: Ticket metadata ───────────────────────────────────────────────
    click.echo("Stage 5: Writing ticket metadata …")
    tickets.run(
        sections,
        str(video_file),
        transcription_provider,
        has_diarization,
        has_word_ts,
        output_dir,
    )

    # ── Stage 6: Summaries ─────────────────────────────────────────────────────
    failed_summaries: list[str] = []
    if skip_summaries:
        click.echo("Stage 6: Skipped (--skip-summaries).")
    else:
        click.echo(f"Stage 6: Generating summaries with {summarizer_provider} …")
        failed_summaries = summarization.run(
            sections, segments, output_dir, summarizer_provider
        )
        if failed_summaries:
            click.echo(
                f"  Warning: {len(failed_summaries)} summary/summaries failed: "
                + ", ".join(failed_summaries),
                err=True,
            )

    # ── Stages 7 & 8: Index + PROMPT ──────────────────────────────────────────
    click.echo("Stages 7–8: Building index and PROMPT.md …")
    indexing.run(sections, output_dir)

    # ── Validation ────────────────────────────────────────────────────────────
    click.echo("Validation: checking output …")
    report = validation.run(sections, output_dir, duration)
    click.echo(
        f"  Status: {report['status']}  "
        f"Tickets: {report['ticket_count']}  "
        f"Warnings: {len(report['warnings'])}"
    )
    if report["errors"]:
        click.echo("  Errors:", err=True)
        for err in report["errors"]:
            click.echo(f"    - {err}", err=True)

    # ── Write README ──────────────────────────────────────────────────────────
    _write_readme(output_dir, lesson_title, sections, maven_url, str(video_file))

    click.echo(f"\nDone. Knowledge base written to: {output_dir}")
    if failed_summaries:
        click.echo(
            f"Note: {len(failed_summaries)} sections have error placeholder summaries.",
            err=True,
        )
    if report["status"] != "passed":
        sys.exit(2)


def _write_readme(
    output_dir: Path,
    lesson_title: str,
    sections,
    maven_url: str,
    video_file: str,
) -> None:
    lines = [
        f"# {lesson_title}",
        "",
        "Generated by [video-kb](https://github.com/your-org/video-kb).",
        "",
        f"**Source:** {maven_url}  ",
        f"**Video:** {video_file}",
        "",
        "## How to use",
        "",
        "See [PROMPT.md](PROMPT.md) for retrieval instructions.",
        "See [index.json](index.json) for section metadata.",
        "",
        "## Sections",
        "",
    ]
    for s in sections:
        lines.append(
            f"- [{s.section_number:03d}. {s.title}]"
            f"(tickets/{s.ticket_id}/summary.md) "
            f"`{s.start_time}–{s.end_time}`"
        )
    (output_dir / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
