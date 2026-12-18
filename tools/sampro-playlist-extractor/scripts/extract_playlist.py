#!/usr/bin/env python3
"""Export public YouTube playlist metadata, never video/audio files."""
import argparse
import csv
import json
import re
import subprocess
import sys
from urllib.parse import parse_qs, urlparse

ID = re.compile(r"[A-Za-z0-9_-]{11}\Z")
LIST_ID = re.compile(r"[A-Za-z0-9_-]+\Z")

def normalize_url(value):
    parsed = urlparse(value)
    if parsed.scheme not in ("http", "https") or parsed.hostname not in (
        "youtube.com", "www.youtube.com", "m.youtube.com", "music.youtube.com", "youtu.be"
    ):
        raise ValueError("Provide a YouTube playlist URL.")
    ids = parse_qs(parsed.query).get("list", [])
    if len(ids) != 1 or not LIST_ID.fullmatch(ids[0]):
        raise ValueError("Missing or invalid playlist ID.")
    return "https://www.youtube.com/playlist?list=" + ids[0]

def parse_entries(data):
    rows = []
    for pos, item in enumerate(data.get("entries") or [], 1):
        item = item or {}
        video_id = item.get("id") or ""
        status = item.get("availability")
        valid = isinstance(video_id, str) and ID.fullmatch(video_id)
        unavailable = status in ("private", "subscriber_only", "premium_only", "needs_auth")
        title = item.get("title") or ""
        unavailable = unavailable or title.casefold().strip("[]") in ("private video", "deleted video")
        rows.append({"position": pos, "title": title, "duration_seconds": item.get("duration"),
                     "url": "https://www.youtube.com/watch?v=" + video_id if valid and not unavailable else "",
                     "status": "available" if valid and not unavailable else "unavailable"})
    return rows

def output(rows, fmt, stream):
    if fmt == "json":
        json.dump(rows, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    elif fmt == "csv":
        writer = csv.DictWriter(stream, fieldnames=["position", "title", "duration_seconds", "url", "status"])
        writer.writeheader()
        writer.writerows(rows)
    elif fmt == "md":
        for r in rows:
            title = r["title"].replace("\n", " ").replace("[", r"\[").replace("]", r"\]")
            print(f'{r["position"]}. [{title or "YouTube"}]({r["url"]})' if r["url"] else
                  f'{r["position"]}. {title or "Unavailable"} (unavailable)', file=stream)
    else:
        for r in rows:
            if r["url"]:
                print(r["url"], file=stream)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("url", help="YouTube playlist URL")
    p.add_argument("--format", choices=("txt", "csv", "json", "md"), default="txt")
    p.add_argument("-o", "--output", help="Output file (default: stdout)")
    a = p.parse_args()
    try:
        url = normalize_url(a.url)
        result = subprocess.run([sys.executable, "-m", "yt_dlp", "--flat-playlist",
                                 "--skip-download", "--dump-single-json", "--", url],
                                capture_output=True, text=True, encoding="utf-8", timeout=180)
        if result.stderr:
            print(result.stderr.strip(), file=sys.stderr)
        if result.returncode:
            return 1
        data = json.loads(result.stdout)
        rows = parse_entries(data)
        if not rows:
            raise ValueError("No playlist entries returned.")
        unavailable = sum(not r["url"] for r in rows)
        expected = data.get("playlist_count")
        mismatch = isinstance(expected, int) and expected != len(rows)
        if a.output:
            with open(a.output, "w", encoding="utf-8", newline="") as f:
                output(rows, a.format, f)
        else:
            output(rows, a.format, sys.stdout)
        print(f"Observed: {len(rows)}; links: {len(rows)-unavailable}; unavailable: {unavailable}; reported count: {expected if expected is not None else 'unknown'}", file=sys.stderr)
        if mismatch:
            print("Warning: observed count differs from reported count.", file=sys.stderr)
        if expected is None:
            print("Warning: total count unknown; completeness not independently verified.", file=sys.stderr)
        return 2 if mismatch or unavailable or expected is None else 0
    except (ValueError, OSError, subprocess.TimeoutExpired) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
