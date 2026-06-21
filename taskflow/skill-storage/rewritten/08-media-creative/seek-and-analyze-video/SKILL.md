---
name: seek-and-analyze-video
description: Seek and analyze video content using Memories.ai Large Visual Memory Model for persistent video intelligence
---

# Seek And Analyze Video

## Overview

The skill wraps 21 API commands into workflow-oriented reference guides that agents load on demand. A routing table in SKILL.md maps user intent to the right workflow automatically.

## When to Use

Use this skill when the user wants to search for, import, or analyze video content from TikTok, YouTube, or Instagram, summarize meetings or lectures from recordings, build a searchable knowledge base from video content, or research social media trends and creators.

# Seek and Analyze Video

## When to Use This Skill

- Use when analyzing or asking questions about a video from a URL
- Use when searching for videos on TikTok, YouTube, or Instagram by topic, hashtag, or creator
- Use when summarizing meetings, lectures, or webinars from recordings
- Use when building a searchable knowledge base from video content and text memories
- Use when researching social media content trends, influencers, or viral patterns
- Use when analyzing or describing images with AI vision

## Best Practices

- Always wait for video processing to complete before querying
- Use caption_video for quick analysis (no upload needed)
- Use chat_video for deep, multi-turn analysis (requires upload)
- Use search_audio to find specific moments or quotes in a video
- Use memory_add to store important findings for later retrieval

## Common Pitfalls

- **Problem:** Querying a video before processing completes
  **Solution:** Always use the `wait` command after upload before any analysis

- **Problem:** Uploading a video when only a quick caption is needed
  **Solution:** Use `caption_video` for one-off analysis; only upload for repeated queries

## Limitations

- Video processing takes 1-5 minutes depending on length
- Free tier limited to 100 credits
- Social media import requires public content
- Audio search only works on processed videos

## Related Skills

- Video analysis tools for one-shot analysis
- Web search skills for non-video content research



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
