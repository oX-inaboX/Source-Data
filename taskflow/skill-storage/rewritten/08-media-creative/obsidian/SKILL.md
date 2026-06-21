---
name: obsidian
description: Read, search, create, and edit notes in the Obsidian vault.
---

# Obsidian Vault

## When This Skill Activates

**ALWAYS load this skill when the user mentions:** llmwiki, obsidian, vault, ingest from the wiki, or asks to work with the Hodgeywood Studios knowledge base. The vault at `/home/ox/Work/Hermes/` IS the llmwiki — there is no separate wiki. Do not search for "llmwiki" files on disk; load this skill first and work through it.

## Vault path

Use a known or resolved vault path before calling file tools.

**Studio vault**: `/home/ox/Work/Hermes/` — active Hodgeywood Studios vault. Do not use generic fallbacks.

File tools do not expand shell variables. Always resolve to concrete absolute paths before calling file tools.

## Session-start reflex (studio sessions)

For production/studio sessions, read `tasks.md` at the vault root FIRST — before SCHEMA, before index, before anything else. This is the single task file for the studio. Update it whenever task state changes.

**Do not** create separate task files per project or per day. One file: `tasks.md` at vault root.

## Read a note

Use `read_file` with the resolved absolute path to the note. Prefer this over `cat` because it provides line numbers and pagination.

## List notes

Use `search_files` with `target: "files"` and the resolved vault path. Prefer this over `find` or `ls`.

- To list all markdown notes, use `pattern: "*.md"` under the vault path.
- To list a subfolder, search under that subfolder's absolute path.

## Search

Use `search_files` for both filename and content searches. Prefer this over `grep`, `find`, or `ls`.

- For filenames, use `search_files` with `target: "files"` and a filename `pattern`.
- For note contents, use `search_files` with `target: "content"`, the content regex as `pattern`, and `file_glob: "*.md"` when you want to restrict matches to markdown notes.

## Create a note

Use `write_file` with the resolved absolute path and the full markdown content. Prefer this over shell heredocs or `echo` because it avoids shell quoting issues and returns structured results.

## Append to a note

Prefer a native file-tool workflow when it is not awkward:

- Read the target note with `read_file`.
- Use `patch` for an anchored append when there is stable context, such as adding a section after an existing heading or appending before a known trailing block.
- Use `write_file` when rewriting the whole note is clearer than constructing a fragile patch.

For an anchored append with `patch`, replace the anchor with the anchor plus the new content.

For a simple append with no stable context, `terminal` is acceptable if it is the clearest safe option.

## Targeted edits

Use `patch` for focused note changes when the current content gives you stable context. Prefer this over shell text rewriting.

## Wikilinks

Obsidian links notes with `[[Note Name]]` syntax. When creating notes, use these to link related content.

## Vault Cleanup Protocol

When the vault has accumulated stale, superseded, or junk documentation, follow the protocol in `references/vault-cleanup.md`. Key sequence: audit broken wikilinks programmatically → delete junk → archive superseded → fix all broken links → update index → update log. Never delete without checking cross-references first.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
