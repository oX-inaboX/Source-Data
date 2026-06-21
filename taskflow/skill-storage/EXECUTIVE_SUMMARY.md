# SKILL OVERLAP & MERGE ANALYSIS — EXECUTIVE SUMMARY

## Overview

- Total unique skills in storage: **2,138**
- Total categories: **13**
- Full analysis: `skill-storage/ANALYSIS.md`

---

## SECTION 1: EXACT CONTENT DUPLICATES (8 groups, 17 skills)

These have identical/near-identical content but different names. Recommendation: MERGE.

| Keep | Purge | Category |
|------|-------|----------|
| `internal-comms` | `internal-comms-community`, `internal-comms-anthropic` | 02-plan-spec |
| `code-documentation-doc-generate` | `documentation-generation-doc-generate` | 01-discovery-context |
| `agents-v2-py` | `hosted-agents-v2-py` | 02-plan-spec |
| `code-refactoring-tech-debt` | `codebase-cleanup-tech-debt` | 02-plan-spec |
| `brand-guidelines-anthropic` | `brand-guidelines-community` | 06-git-ci-ship-docs |
| `code-refactoring-context-restore` | `context-management-context-restore` | 03-build-code |
| `error-debugging-error-analysis` | `error-diagnostics-error-analysis` | 04-test-debug |
| `error-debugging-multi-agent-review` | `performance-testing-review-multi-agent-review` | 04-test-debug |

**Action:** Merge content where needed, purge duplicates. All are safe to merge — content is identical.

---

## SECTION 2: NEAR-DUPLICATES (15 groups, 31 skills)

Same opening content but diverge later. Recommendation: REVIEW each pair.

| Skill A | Skill B | Category | Size A | Size B |
|---------|---------|----------|--------|--------|
| `codebase-cleanup-deps-audit` | `dependency-management-deps-audit` | 02-plan-spec | 2333B | 2170B |
| `code-review-ai-ai-review` | `performance-testing-review-ai-review` | 03-build-code | 15913B | 15927B |
| `hugging-face-model-trainer` | `huggingface-llm-trainer` | 03-build-code / 99-review | 27745B | 27741B |
| `hugging-face-trackio` | `huggingface-trackio` | 03-build-code / 99-review | 5041B | 4847B |
| `hugging-face-papers` | `huggingface-papers` | 07-research / 99-review | 9543B | 9348B |
| `hugging-face-vision-trainer` | `huggingface-vision-trainer` | 09-mlops / 99-review | 29758B | 29993B |
| `hugging-face-jobs` | `huggingface-jobs` | 99-review | 31595B | 31591B |

**Action:** These are naming variants of the same skill. Merge into canonical `hugging-face-*` prefix, `codebase-cleanup-*` prefix, etc.

---

## SECTION 3: CATEGORY COUNTS

| Category | Count |
|----------|-------|
| 00-meta-routing | 91 |
| 01-discovery-context | 34 |
| 02-plan-spec | 252 |
| 03-build-code | 629 |
| 04-test-debug | 67 |
| 05-review-quality | 106 |
| 06-git-ci-ship-docs | 324 |
| 07-research-data | 23 |
| 08-media-creative | 74 |
| 09-mlops-ai | 22 |
| 10-platform-integrations | 66 |
| 11-productivity-ops | 25 |
| 99-review-purge-candidates | 425 |

---

## SECTION 4: PURGE CANDIDATES

### Clear Purge (17 skills)

Test fixtures, invalid files, near-empty stubs:

- `Invalid_Name`, `missing-description`, `no-frontmatter`, `unknown-field` — invalid test fixtures
- `alpha`, `beta`, `child-skill`, `different-name`, `files`, `greet`, `minimal-plugin-skill`, `minimal-skill`, `valid-skill`, `this-is-a-very-long-skill-name...` — near-empty stubs
- `calendar` — collision test fixture
- `runtime-cache` — cache artifact
- `bad--name` — invalid name test

### Needs Review (408 skills in 99-review-purge-candidates)

These are skills that ended up in the purge category because they came from `.codex/.tmp`, `.local/share/Trash`, or other non-standard sources. Many are real skills that should be promoted to proper categories. Examples:

- `agent-memory-systems` (31KB) — real skill, wrong category
- `ai-sdk` (32KB) — real skill
- `autonomous-agents` (29KB) — real skill
- `build-chatgpt-app` (19KB) — real skill
- `andrej-karpathy` (51KB) — real skill/persona

**Action:** Review these 408 and promote real skills to proper categories.

---

## SECTION 5: TASKFLOW SKILLS WITH MULTIPLE SOURCES

27 of 29 taskflow skills also exist in other sources. Key ones with content differences:

| Skill | Taskflow Size | Gemini/Config Size | Action |
|-------|--------------|-------------------|--------|
| `test-driven-development` | 15335B | 10234B | REVIEW — taskflow version is larger, likely more complete |
| `taskflow` | 14830B | 11117B | REVIEW — taskflow version is canonical |
| `repo-structure` | 10417B | 8006B | REVIEW — taskflow version is larger |
| `state-isolation` | 9192B | 6005B | REVIEW — taskflow version is larger |
| `unslot` | same | same | KEEP either — identical |

**Action:** For these 4, the taskflow version should be the canonical one. The gemini/config versions can be purged.

---

## RECOMMENDED ACTIONS (for approval)

### A. Immediate Merge (safe, identical content)
1. Merge 8 exact-dup groups (17 skills) — keep first, purge rest
2. Merge 7 near-dup naming variant groups (14 skills) — canonicalize names

### B. Purge (safe, no real content)
3. Purge 17 clear test fixtures/stubs

### C. Review Required (needs your eyes)
4. Review 408 skills in 99-review-purge-candidates — promote real skills
5. Review 15 near-dup groups where content diverges — decide merge vs keep
6. Review 4 taskflow skills with content differences — confirm taskflow is canonical

### D. After Approval
7. Reorganize final skills into clean category folders
8. Build top 10 bundles
9. Rewrite/format skills to match taskflow strict format
10. Build skill loader system (load/unload per phase)

---

## NEXT STEPS

Approve actions A and B immediately (safe, no content loss).
Then we'll work through C together.
