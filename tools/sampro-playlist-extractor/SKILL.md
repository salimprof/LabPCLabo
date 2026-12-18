---
name: sampro-playlist-extractor
description: Extract all individually verified YouTube video links from a playlist in playlist order, with titles, optional durations and a copy-ready link list for NotebookLM or other study tools. Use whenever asked to list, extract, export, copy or récupérer les liens d'une playlist YouTube, including educational playlists and French or Arabic requests.
---

# SamPro Playlist Extractor

1. Parse the supplied YouTube playlist URL and preserve its playlist ID. Prefer read-only service tools that can enumerate the playlist; try web search/open for the public page. Do not treat a search result containing only the playlist title as the list of videos.
2. If public search succeeds but lacks entries, use the available browser according to its skill and policies. Open the exact playlist, inspect the visible list, capture individual watch links and titles, and load later entries via normal scrolling when necessary. Check the reported playlist count against the collected positions. Prefer a browser's permitted read-only link extraction when many entries are present. If browser access is unavailable, use the bundled CLI if yt-dlp is already installed and allowed by the environment; never circumvent access restrictions or request credentials unnecessarily.
3. Preserve playlist order, including repeated videos; strip playlist/tracking parameters from each verified watch URL, keeping only the original video ID. Record unavailable/deleted/private positions as unavailable, never reconstruct an ID or title by guessing. Compare the number of observed entries against the reported count when available; distinguish observed count, unavailable entries, and unknown omissions. If incomplete, clearly say so; do not claim completeness.
4. Present a numbered list or a table of titles, verified direct URLs, and durations when observed. Translate or shorten titles only when useful, without changing their meaning. Provide a second newline-separated block of bare links for easy copying, especially for NotebookLM. If unrelated entries are clearly present, list them separately, include them in the complete results, and optionally provide a study-only block excluding them with the exclusions explained. Never silently omit videos. Validate the total duration arithmetically if included.
5. Respond in the user's language. Do not download videos or transcripts unless separately requested and permitted. Do not promise that NotebookLM accepts every source; transcript availability and import restrictions can vary.

For an independent export, use `scripts/extract_playlist.py` with a Python environment and yt-dlp installed. It extracts metadata only and supports TXT, CSV, JSON and Markdown. Example:

```bash
python scripts/extract_playlist.py 'https://www.youtube.com/playlist?list=PL...' --format txt
```

The CLI reports missing IDs and count discrepancies on stderr. If its output is incomplete, communicate that; do not present it as verified complete. Use the browser fallback only when permitted and do not bypass a confirmed site block.
