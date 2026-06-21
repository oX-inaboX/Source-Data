---
name: wiki-ingest
description: Ingest documents into the Hodgeywood Studios wiki — read, approve, create raw sources + wiki pages, update index and log
---

# Wiki Ingest Skill

## Trigger Conditions

- User asks to ingest documents into the wiki
- User points to a folder of documents to merge into existing documentation
- User says "ingest" with reference to wiki content

## Key Principle

**Present approval plan BEFORE ingesting.** Show the user what you found, what you propose to create/update, and wait for explicit greenlight before writing any files.

## Wiki Location

- Vault root: `/home/ox/Work/Hermes/`
- Wiki pages: `concepts/`, `entities/`, `comparisons/`, `queries/`
- Raw sources: `raw/sops/`, `raw/articles/`, `raw/papers/`, `raw/transcripts/`
- Index: `index.md`
- Log: `log.md`
- Schema: `SCHEMA.md`
- Tasks: `tasks.md`

## [YYYY-MM-DD] ingest | <brief description>

- <N> documents ingested from <source> with frontmatter:
  - raw/sops/file-name.md — <one-line description>
- <N> new wiki pages created:
  - concepts/page-name.md — <one-line description>
- <N> wiki pages updated:
  - concepts/page-name.md — <what changed>
- index.md updated: <old> -> <new> total pages
```

## Frontmatter Tag Taxonomy

Pipeline: story, scoring, gen-play, story-architect, imaging, voicing, assembly, episode, launch, post, tracking, archive
Content: premise, character, arc, dialogue, visual-style, music, voiceover
Platform: tiktok, instagram, youtube-shorts, platform-strategy
Meta: sop, workflow, pipeline, research, template, tool
Quality: review, revision, approval, rejection, dna, continuity
Actors: human, ai-agent, supervisor, creator

## Pitfalls

**Reading all documents before presenting.** Do NOT start writing files after reading only the first document. Read everything, then present the full plan.

**Approval is per-document.** Even when user says "all go," they approved each document individually in the presentation.

**Revised versions in ingest folder.** If a "REVISED" file appears for a document already ingested, treat it as a new ingest requiring separate approval.

**Raw files get frontmatter prepended, not replaced.** The original content follows the frontmatter block. Never discard the body.

**Wiki pages are condensations, not copies.** Raw sources preserve the full text; wiki pages make it navigable.

**Always update index.md and log.md.** Skipping either degrades the wiki.

**sha256 is of the original file content.** Compute before prepending frontmatter. Use `sha256sum` on the original file.

**Canvas/diagram file ingestion.** When a `.canvas` file is found in `raw/assets/`:
1. Parse the JSON — extract nodes[] and edges[]
2. Build a node map: group by workflow phase, identify agent nodes (red), HITL gates (color 5), file references (type=file), and supporting agents
3. Trace edges to determine flow direction and dependencies
4. Convert to a structured wiki page with workflow overview, node map, HITL gates summary, agent definitions, key files
5. Flag any gaps between the canvas workflow and existing SOPs
6. Store raw canvas in `raw/assets/`, wiki page in `concepts/`

**Agent definition files.** When ingesting from `raw/transcripts/`:
1. Store with frontmatter: `type: agent-definition`, tags for agent's role and layer
2. Create operational checklist at `studiofiles/docs/<pipeline>/checklists/<agent>/checklist.md`
3. Transcript = source; checklist = working document

**Workflow diagrams as a source type.** Canvas files are authoritative process documentation. If canvas differs from SOP, canvas wins and SOP needs updating.

## Pitfalls

**Reading all documents before presenting.** Do NOT start writing files after reading only the first document. Read everything, then present the full plan.

**Approval is per-document.** Even when user says "all go," they approved each document individually in the presentation.

**Revised versions in ingest folder.** If a "REVISED" file appears for a document already ingested, treat it as a new ingest requiring separate approval.

**Raw files get frontmatter prepended, not replaced.** The original content follows the frontmatter block. Never discard the body.

**Wiki pages are condensations, not copies.** Raw sources preserve the full text; wiki pages make it navigable.

**Always update index.md and log.md.** Skipping either degrades the wiki.

**sha256 is of the original file content.** Compute before prepending frontmatter. Use `sha256sum` on the original file.

**Canvas/diagram file ingestion.** When a `.canvas` file is found in `raw/assets/`:
1. Parse the JSON — extract nodes[] and edges[]
2. Build a node map: group by workflow phase, identify agent nodes (red), HITL gates (color 5), file references (type=file), and supporting agents
3. Trace edges to determine flow direction and dependencies
4. Convert to a structured wiki page with workflow overview, node map, HITL gates summary, agent definitions, key files
5. Flag any gaps between the canvas workflow and existing SOPs
6. Store raw canvas in `raw/assets/`, wiki page in `concepts/`

**Agent definition files.** When ingesting from `raw/transcripts/`:
1. Store with frontmatter: `type: agent-definition`, tags for agent's role and layer
2. Create operational checklist at `studiofiles/docs/<pipeline>/checklists/<agent>/checklist.md`
3. Transcript = source; checklist = working document

**Workflow diagrams as a source type.** Canvas files are authoritative process documentation. If canvas differs from SOP, canvas wins and SOP needs updating.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
