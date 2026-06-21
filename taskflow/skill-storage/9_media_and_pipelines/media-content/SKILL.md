---
name: media-content
description: "Media content fetching and transformation: YouTube transcripts to summaries/threads/blogs, GIF search via Tenor API. Covers transcript extraction, content reformatting, and GIF discovery."
version: 1.0.0
author: ox
---

# Media & Content

Umbrella skill for media content fetching and transformation.

## Subsections

### 1. YouTube Content (`youtube-content`)
Extract transcripts from YouTube videos and convert to summaries, threads, blogs, chapters. See `references/youtube-content.md`.

**When:** YouTube URL shared, summarize a video, extract transcript.
**Setup:** `pip install youtube-transcript-api`
**Scripts:** `scripts/fetch_transcript.py`
**Key refs:** `references/youtube-output-formats.md`

### 2. GIF Search (`gif-search`)
Search and download GIFs from Tenor API via curl. See `references/gif-search.md`.

**When:** Finding reaction GIFs, visual content for chat.
**Auth:** `$TENOR_API_KEY` environment variable.
**Free tier:** Generous rate limits, no cost.

## Shared Media Principles

1. **Validate before transforming.** Always check the source content is non-empty before processing.
2. **Preserve original data.** Don't paraphrase or alter source statistics/quotes.
3. **Format for the audience.** Twitter threads need different structure than blog posts.


## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
