# Skill Storage

This is the backend skill warehouse for Source-Data/taskflow.

It is **not** the active skill loading directory. Active skills remain under:

- `agent-skills/skills/`

This storage hub keeps discovered skills deduplicated by skill name, organized by category, so we can promote a skill set into the active taskflow repo only when needed.

## Build rules

- Source of truth for this pass: `/home/ox/skill_inventory.json`
- Dedupe rule: skill name, case-insensitive.
- Duplicate priority: existing taskflow skills first, then active Hermes, then Gemini config, then Antigravity IDE, then Universe, then Codex/OpenClaude/plugin/app/cache/trash sources.
- Trash/cache/test-fixture skills are not deleted. They are categorized under `99-review-purge-candidates` for review.
- No purge or merge was performed in this stage.

## Files

- `manifest.tsv` — one row per unique stored skill.
- `duplicates.tsv` — every omitted duplicate by name, with kept source and duplicate source.
- `category_counts.tsv` — category counts.
- `source_counts.tsv` — source-system counts for kept skills.

## Counts

- Total discovered SKILL.md files: 7344
- Unique skill names: 2138
- Omitted direct duplicates by name: 5206
- Categories: 13
