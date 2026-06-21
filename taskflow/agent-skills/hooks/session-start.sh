#!/bin/bash
# taskflow session start hook
# Injects the taskflow meta-skill into every new session

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILLS_DIR="$(dirname "$SCRIPT_DIR")/skills"
META_SKILL="$SKILLS_DIR/taskflow/SKILL.md"

if ! command -v jq >/dev/null 2>&1; then
  echo '{"priority": "INFO", "message": "taskflow: jq is required for the session-start hook but was not found on PATH. Install jq (e.g. `pacman -S jq` or `apt-get install jq`) to enable meta-skill injection. Skills remain available individually."}'
  exit 0
fi

if [ -f "$META_SKILL" ]; then
  CONTENT=$(cat "$META_SKILL")
  jq -cn \
    --arg message "taskflow loaded. Use the skill discovery flowchart to find the right skill for your task. Whiteboard Rule is active.

$CONTENT" \
    '{priority: "IMPORTANT", message: $message}'
else
  echo '{"priority": "INFO", "message": "taskflow: meta-skill not found at skills/taskflow/SKILL.md. Skills may still be available individually."}'
fi
