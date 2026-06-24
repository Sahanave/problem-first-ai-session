import json
import pytest
from unittest.mock import patch, MagicMock

from video_kb.maven import (
    parse_maven_page,
    build_sections,
    _parse_time_value,
)


SAMPLE_HTML = """
<html>
<head>
  <title>Designing Agentic AI Systems</title>
  <meta property="og:title" content="Lesson 1: Designing Agentic AI Systems" />
</head>
<body>
  <ul>
    <li>00:00:00 Pre-session Banter &amp; Technical Checks</li>
    <li>00:08:56 Welcome &amp; Introduction to the Problem-First Approach</li>
    <li>00:15:02 The Musketeers: Automating Healthcare Claims Processing</li>
  </ul>
</body>
</html>
"""


def test_parse_time_value_hms():
    assert _parse_time_value("01:23:45") == pytest.approx(5025.0)


def test_parse_time_value_ms():
    assert _parse_time_value("08:56") == pytest.approx(536.0)


def test_parse_time_value_seconds():
    assert _parse_time_value("120") == pytest.approx(120.0)


def test_parse_time_value_invalid():
    assert _parse_time_value("not-a-time") is None


def test_parse_maven_page_og_title():
    title, chapters = parse_maven_page("https://maven.com/test", SAMPLE_HTML)
    assert "Agentic AI Systems" in title


def test_parse_maven_page_finds_chapters():
    _, chapters = parse_maven_page("https://maven.com/test", SAMPLE_HTML)
    assert len(chapters) == 3


def test_build_sections_count():
    chapters = [
        {"title": "Intro", "raw_time": "00:00:00"},
        {"title": "Main Topic", "raw_time": "00:10:00"},
        {"title": "Wrap Up", "raw_time": "00:50:00"},
    ]
    sections = build_sections(chapters, "https://maven.com/test", 3700.0)
    assert len(sections) == 3


def test_build_sections_end_times():
    chapters = [
        {"title": "Intro", "raw_time": "00:00:00"},
        {"title": "Part Two", "raw_time": "00:10:00"},
    ]
    sections = build_sections(chapters, "https://maven.com/test", 1200.0)
    assert sections[0].end_seconds == pytest.approx(600.0)
    assert sections[1].end_seconds == pytest.approx(1200.0)


def test_build_sections_ticket_id_format():
    chapters = [{"title": "Hello World!", "raw_time": "00:00:00"}]
    sections = build_sections(chapters, "https://maven.com/test", 300.0)
    assert sections[0].ticket_id == "001-hello-world"


def test_build_sections_rejects_non_increasing():
    # Duplicate timestamps are not strictly increasing
    chapters = [
        {"title": "First", "raw_time": "00:10:00"},
        {"title": "Second", "raw_time": "00:10:00"},
    ]
    with pytest.raises(SystemExit, match="not strictly increasing"):
        build_sections(chapters, "https://maven.com/test", 1200.0)


def test_build_sections_rejects_last_beyond_duration():
    chapters = [{"title": "Way too late", "raw_time": "02:00:00"}]
    with pytest.raises(SystemExit, match=">="):
        build_sections(chapters, "https://maven.com/test", 3600.0)
