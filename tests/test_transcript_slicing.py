import pytest
from video_kb.models import Section, TranscriptSegment
from video_kb.transcript_slicing import slice_segments, render_transcript_md


def make_section(start_s: float, end_s: float) -> Section:
    return Section(
        section_number=1,
        ticket_id="001-test",
        title="Test Section",
        start_time="00:00:00",
        end_time="00:10:00",
        start_seconds=start_s,
        end_seconds=end_s,
        source_url="https://maven.com/test",
    )


def make_seg(start: float, end: float, text: str = "hello", speaker: str | None = "Speaker 1") -> TranscriptSegment:
    return TranscriptSegment(start_seconds=start, end_seconds=end, speaker=speaker, text=text)


def test_slice_includes_segment_within_range():
    section = make_section(100.0, 200.0)
    seg = make_seg(120.0, 140.0)
    result = slice_segments([seg], section, boundary_buffer_seconds=0)
    assert seg in result


def test_slice_excludes_segment_outside_range():
    section = make_section(100.0, 200.0)
    seg = make_seg(210.0, 240.0)
    result = slice_segments([seg], section, boundary_buffer_seconds=0)
    assert seg not in result


def test_slice_includes_segment_within_buffer():
    section = make_section(100.0, 200.0)
    seg = make_seg(205.0, 225.0)  # 5s past end, within 30s buffer
    result = slice_segments([seg], section, boundary_buffer_seconds=30)
    assert seg in result


def test_slice_excludes_segment_beyond_buffer():
    section = make_section(100.0, 200.0)
    seg = make_seg(250.0, 270.0)  # 50s past end, beyond 30s buffer
    result = slice_segments([seg], section, boundary_buffer_seconds=30)
    assert seg not in result


def test_render_includes_speaker_label():
    section = make_section(0.0, 60.0)
    segs = [make_seg(5.0, 10.0, "Hello world", "Speaker 1")]
    md = render_transcript_md(section, segs)
    assert "Speaker 1:" in md
    assert "Hello world" in md


def test_render_no_speaker():
    section = make_section(0.0, 60.0)
    segs = [make_seg(5.0, 10.0, "No speaker here", speaker=None)]
    md = render_transcript_md(section, segs)
    assert "No speaker here" in md
    assert "None" not in md


def test_render_includes_header():
    section = make_section(0.0, 60.0)
    md = render_transcript_md(section, [])
    assert "# Transcript: Test Section" in md
    assert "001-test" in md
