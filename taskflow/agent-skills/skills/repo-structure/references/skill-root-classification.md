# Skill Root Classification Notes

Session: system-wide `SKILL.md` inventory across `/home/ox`.

Key finding: a broad inventory found 7,344 `SKILL.md` files, but many were duplicates, backups, caches, trash, or test fixtures. Do not treat every `SKILL.md` as an active skill.

## Classification examples

### Live skill roots

- `.hermes/skills` — active Hermes profile skills.
- `.hermes/profiles/homeslice/skills` — alternate Hermes profile skills; many duplicate active profile skills.
- `.hermes/hermes-agent` — installed Hermes Agent built-in/optional skills.
- `.gemini/config/skills` and `.gemini/config/plugins/.../skills` — Gemini CLI/Antigravity config skills and plugin skills.
- `.codex/skills` — Codex system skills.
- `.agents/skills` — OpenClaw/local agent skills, including the `ok-skills` repo.
- `Projects/Gen11-Media/skills` — Gen11 studio/project skills.
- `Projects/Source-Data/taskflow/agent-skills` — taskflow/agent-skills source library.
- `hermes-workspace/skills` — Hermes workspace dispatch skills.
- `Work/Universe-Prod/directory-agent/skills` — Universe Prod project-specific skill.

### App/plugin bundles

- `.openclaude/plugins` — OpenClaude plugin marketplace skills.
- `apps/Antigravity IDE/resources/app/extensions/.../skills` — installed Antigravity SecureCoder extension skills.
- `apps/kaggle-cli/skills` — Kaggle CLI skill.
- `.hermes/plugins/hermes-skill-factory/...` — Hermes skill-factory plugin and generated example.

### Mirrors/backups

- `.gemini/antigravity-ide` — mostly byte-identical mirror of `.gemini/config/skills`, plus SecureCoder plugin skills.
- `.gemini/antigravity-backup` — byte-identical backup of the 1,409 core `.gemini/config/skills`.
- `Work/universe/.ai/skills/awesome` — byte-identical to the `.gemini/config/skills` core set.
- `Work/universe/.ai/skills/local` — byte-identical to `.agents/skills/ok-skills`.
- `.antigravity-ide/extensions` and `.antigravity/extensions` — byte-identical VS Code extension dev skills.
- `apps/oh-my-pi` and `oh-my-pi` — duplicate Oh My Pi checkouts with identical `.omp` and test fixture skills.
- `Work/hermes/skills`, `Work/hermes/profiles/tools`, and `Work/hermes/trash/ops-1777942843482/skills` — Hermes skill copies/trash snapshot; sampled files were byte-identical.

### Caches

- `.codex/.tmp/plugins/.../skills` — Codex plugin cache/install artifacts; large count, not source-of-truth.
- `.cache/uv/.../.agents/skills` — Python `uv` package cache skills, e.g. FastAPI/Typer.
- `.local/share/uv/.../.agents/skills` — installed `uv` tool package skill cache.

### Trash/old snapshots

- `.local/share/Trash/files/.../SKILL.md` — deleted files in system trash.
- `.hermes/trash/tools-1778861590120/skills` — old Hermes tools/profile snapshot.
- `Work/hermes/trash/ops-1777942843482/skills` — old Hermes profile/tools snapshot.

### Test fixtures

- `apps/oh-my-pi/packages/coding-agent/test/fixtures/skills/...`
- `oh-my-pi/packages/coding-agent/test/fixtures/skills/...`

These validate skill loading/collision behavior and should not be counted as real user/project skills.

## Practical inventory rules

1. Preserve duplicates in raw output unless dedupe is explicitly requested.
2. Group by source root/system, not only by skill name.
3. Compare suspicious duplicate roots by representative file hash before calling them independent.
4. If the inventory is too large for chat, write complete untrimmed files and report paths/counts.
5. On follow-up, explain why each root exists and whether it should count as live inventory.
