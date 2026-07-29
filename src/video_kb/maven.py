"""Stage 1: Parse Maven lesson page to extract chapters and timestamps."""

import json
import re
import sys
from pathlib import Path
from typing import Optional

import requests
from bs4 import BeautifulSoup

from .models import Section
from .utils import make_ticket_id, seconds_to_time, time_to_seconds


def fetch_maven_page(url: str) -> str:
    """Fetch the raw HTML of a Maven lesson page."""
    try:
        resp = requests.get(url, timeout=30, headers={"User-Agent": "video-kb/0.1"})
        resp.raise_for_status()
        return resp.text
    except requests.RequestException as e:
        raise SystemExit(f"Error: could not fetch Maven URL '{url}': {e}") from e


def _parse_next_data(html: str) -> Optional[dict]:
    """Try to extract JSON from Next.js __NEXT_DATA__ script tag."""
    soup = BeautifulSoup(html, "lxml")
    script = soup.find("script", id="__NEXT_DATA__")
    if script and script.string:
        try:
            return json.loads(script.string)
        except json.JSONDecodeError:
            return None
    return None


def _find_chapters_in_next_data(data: dict) -> list[dict]:
    """
    Recursively search the Next.js page props for chapter/timestamp data.
    Returns a list of dicts with 'title' and 'start_time' keys when found.
    """
    results: list[dict] = []

    def walk(node):
        if isinstance(node, dict):
            # Look for keys that suggest chapter/lesson content
            for key in ("chapters", "lessons", "sections", "agenda", "curriculum"):
                if key in node and isinstance(node[key], list):
                    for item in node[key]:
                        title = (
                            item.get("title")
                            or item.get("name")
                            or item.get("label")
                        )
                        ts = (
                            item.get("timestamp")
                            or item.get("startTime")
                            or item.get("start_time")
                            or item.get("time")
                            or item.get("start")
                        )
                        if title and ts is not None:
                            results.append({"title": title, "raw_time": str(ts)})
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(data)
    return results


def _parse_time_value(raw: str) -> Optional[float]:
    """
    Parse a timestamp that may be:
      - "HH:MM:SS" / "MM:SS"
      - an integer/float number of seconds
      - a string like "5m30s"
    Returns seconds as float, or None on failure.
    """
    raw = raw.strip()
    # HH:MM:SS or MM:SS
    if re.match(r"^\d{1,2}:\d{2}(:\d{2})?$", raw):
        return time_to_seconds(raw)
    # Pure number of seconds
    try:
        return float(raw)
    except ValueError:
        pass
    # "Xm Ys" format
    m = re.match(r"(?:(\d+)m\s*)?(?:(\d+)s)?", raw)
    if m and (m.group(1) or m.group(2)):
        minutes = int(m.group(1) or 0)
        secs = int(m.group(2) or 0)
        return minutes * 60 + secs
    return None


def _parse_chapters_from_html(html: str, source_url: str) -> list[dict]:
    """
    Fallback: find the chapter list in the rendered HTML.

    Strategy 1: locate the smallest element that contains "In this video" text
    and at least 3 timestamps — this is the chapter container on Maven pages.
    Splits on timestamps to extract title/time pairs.

    Strategy 2: scan small leaf elements, cap title length to reject nav blobs,
    and deduplicate by timestamp.
    """
    soup = BeautifulSoup(html, "lxml")
    timestamp_re = re.compile(r"\b(\d{1,2}:\d{2}(?::\d{2})?)\b")

    # Strategy 1: target the "In this video" chapter container
    best_text: str | None = None
    best_len = float("inf")
    for el in soup.find_all(True):
        text = el.get_text(" ", strip=True)
        if (
            re.search(r"in this video", text, re.IGNORECASE)
            and len(timestamp_re.findall(text)) >= 3
            and len(text) < best_len
        ):
            best_text = text
            best_len = len(text)

    if best_text:
        # Split on timestamps: [preamble, ts1, text1, ts2, text2, ...]
        parts = timestamp_re.split(best_text)
        chapters: list[dict] = []
        i = 1
        while i + 1 < len(parts):
            ts = parts[i].strip()
            raw_title = parts[i + 1]
            # Title ends at a structural marker or next timestamp boundary
            title = re.split(r"View all|Collapse|\n", raw_title)[0]
            title = re.sub(r"\s+", " ", title).strip(" :-–|[]")
            if title and len(title) > 3:
                chapters.append({"title": title, "raw_time": ts})
            i += 2
        if chapters:
            return chapters

    # Strategy 2: scan leaf-like elements; cap title length to reject nav blobs
    chapters = []
    seen_timestamps: set[str] = set()
    for el in soup.find_all(["li", "p", "span", "h3", "h4"]):
        text = el.get_text(" ", strip=True)
        m = timestamp_re.search(text)
        if not m:
            continue
        ts = m.group(1)
        if ts in seen_timestamps:
            continue
        title = timestamp_re.sub("", text).strip(" :-–|[]")
        title = re.sub(r"\s+", " ", title)
        if title and 3 < len(title) < 150:
            seen_timestamps.add(ts)
            chapters.append({"title": title, "raw_time": ts})

    return chapters


def parse_maven_page(url: str, html: str) -> tuple[str, list[dict]]:
    """
    Parse lesson title and raw chapter list from Maven HTML.

    Returns (lesson_title, chapters) where chapters is a list of
    {"title": str, "raw_time": str} dicts.
    """
    soup = BeautifulSoup(html, "lxml")

    # Lesson title: try og:title, then <title>, then <h1>
    lesson_title = ""
    og = soup.find("meta", property="og:title")
    if og and og.get("content"):
        lesson_title = og["content"].strip()
    if not lesson_title:
        title_tag = soup.find("title")
        if title_tag:
            lesson_title = title_tag.get_text(strip=True)
    if not lesson_title:
        h1 = soup.find("h1")
        if h1:
            lesson_title = h1.get_text(strip=True)

    # Try Next.js data first
    next_data = _parse_next_data(html)
    chapters: list[dict] = []
    if next_data:
        chapters = _find_chapters_in_next_data(next_data)

    # Fall back to HTML scraping
    if not chapters:
        chapters = _parse_chapters_from_html(html, url)

    if not chapters:
        raise SystemExit(
            "Error: no chapter timestamps found on the Maven page. "
            "The page structure may have changed or the content is dynamically loaded."
        )

    return lesson_title, chapters


def build_sections(
    chapters: list[dict],
    source_url: str,
    video_duration_seconds: float,
) -> list[Section]:
    """
    Convert raw chapter dicts into ordered Section objects.
    End time of each section = start time of the next section.
    End time of the last section = video duration.
    """
    # Parse and sort by start time
    parsed: list[tuple[float, str]] = []
    for ch in chapters:
        t = _parse_time_value(ch["raw_time"])
        if t is None:
            print(
                f"Warning: could not parse timestamp '{ch['raw_time']}' for "
                f"chapter '{ch['title']}' — skipping.",
                file=sys.stderr,
            )
            continue
        parsed.append((t, ch["title"]))

    parsed.sort(key=lambda x: x[0])

    if not parsed:
        raise SystemExit("Error: no parseable chapter timestamps found.")

    # Validate strictly increasing
    for i in range(1, len(parsed)):
        if parsed[i][0] <= parsed[i - 1][0]:
            raise SystemExit(
                f"Error: chapter timestamps are not strictly increasing at "
                f"chapter {i + 1} ('{parsed[i][1]}'): {parsed[i][0]}s <= {parsed[i-1][0]}s"
            )

    # Validate last timestamp < video duration
    if parsed[-1][0] >= video_duration_seconds:
        raise SystemExit(
            f"Error: final Maven timestamp ({parsed[-1][0]}s) is >= video duration "
            f"({video_duration_seconds}s)."
        )

    sections: list[Section] = []
    for i, (start_s, title) in enumerate(parsed):
        section_number = i + 1
        ticket_id = make_ticket_id(section_number, title)

        if i + 1 < len(parsed):
            end_s = parsed[i + 1][0]
        else:
            end_s = video_duration_seconds

        sections.append(
            Section(
                section_number=section_number,
                ticket_id=ticket_id,
                title=title,
                start_time=seconds_to_time(start_s),
                end_time=seconds_to_time(end_s),
                start_seconds=start_s,
                end_seconds=end_s,
                source_url=source_url,
            )
        )

    return sections


def run(
    maven_url: str,
    video_duration_seconds: float,
    output_dir: Path,
) -> tuple[str, list[Section]]:
    """
    Stage 1 entry point.
    Fetches and parses the Maven page, builds sections, writes source files.
    Returns (lesson_title, sections).
    """
    source_dir = output_dir / "source"
    source_dir.mkdir(parents=True, exist_ok=True)

    html = fetch_maven_page(maven_url)
    lesson_title, chapters = parse_maven_page(maven_url, html)

    # Persist raw page data
    maven_page_data = {
        "url": maven_url,
        "lesson_title": lesson_title,
        "raw_chapters": chapters,
    }
    (source_dir / "maven_page.json").write_text(
        json.dumps(maven_page_data, indent=2, ensure_ascii=False)
    )

    sections = build_sections(chapters, maven_url, video_duration_seconds)

    sections_data = [s.to_dict() for s in sections]
    (source_dir / "sections.json").write_text(
        json.dumps(sections_data, indent=2, ensure_ascii=False)
    )

    return lesson_title, sections
