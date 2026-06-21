#!/usr/bin/env fish
# Stateless Skill Orchestrator — Fish Shell Version
#
# Context policy: DESTROY between every node. No accumulated state.
# Each skill runs in a completely fresh session.
#
# Usage:
#   ./bundle.fish 02-feature-build "Build auth system"
#   ./bundle.fish --skills taskflow,state-isolation,tdd "Fix login bug"
#   ./bundle.fish --triage 02-feature-build "Build auth system"

set SCRIPT_DIR (dirname (status -f))
set SKILL_STORAGE "$HOME/Projects/Source-Data/taskflow/skill-storage"
set REWRITTEN "$SKILL_STORAGE/rewritten"
set BUNDLE_MANIFEST "$SKILL_STORAGE/loader/bundle-manifest.json"
set SKILL_INDEX "$SKILL_STORAGE/loader/index.json"
set OUTPUT_DIR "/tmp/orchestrator-outputs"

# ACTIVE skills only — agent has NO access to skill-storage/
set ACTIVE_SKILLS "$HOME/Projects/Source-Data/taskflow/agent-skills/skills"

function find_skill
    set skill_name $argv[1]
    # Only search the active taskflow skills directory
    if test -f "$ACTIVE_SKILLS/$skill_name/SKILL.md"
        echo "$ACTIVE_SKILLS/$skill_name/SKILL.md"
        return 0
    end
    return 1
end

function execute_node
    set skill_name $argv[1]
    set input_payload $argv[2]
    set node_num $argv[3]
    set total_nodes $argv[4]

    echo ""
    echo "=========================================="
    echo "NODE $node_num/$total_nodes: $skill_name"
    echo "=========================================="

    set skill_path (find_skill "$skill_name")
    if test $status -ne 0
        echo "  SKIP: $skill_name not found"
        return 1
    end

    set skill_size (wc -c < "$skill_path")
    echo "  Loading {$skill_size}B: $skill_path"

    # Stateless: system prompt = ONLY this skill's content
    set system_content (cat "$skill_path")

    # User prompt = previous output (or goal for node 1)
    set user_content $input_payload

    # Execute via llm-cli (replace with your actual CLI)
    # This is the ONLY thing in context — no history, no other skills
    set output (echo "$user_content" | llm-cli --system "$system_content" 2>/dev/null)

    # Capture and destroy
    mkdir -p "$OUTPUT_DIR"
    echo "$output" > "$OUTPUT_DIR/(printf '%02d' $node_num)-$skill_name.txt"

    echo "  Complete. "(echo "$output" | wc -c)" chars. Context purged."
    echo "$output"
end

function run_workflow
    set skills $argv[1]
    set goal $argv[2]

    set total (count $skills)
    set current "$goal"

    for i in (seq $total)
        set skill_name $skills[$i]
        set current (execute_node "$skill_name" "$current" $i $total)
        # Context destroyed. Only $current survives.
    end

    echo ""
    echo "WORKFLOW COMPLETE"
    echo "Output: $OUTPUT_DIR/"
end

# Parse args
if test (count $argv) -lt 2
    echo "Usage: bundle.fish <bundle-name> <goal>"
    echo "       bundle.fish --skills <a,b,c> <goal>"
    echo "       bundle.fish --triage <bundle-name> <goal>"
    exit 1
end

set mode "bundle"
set target ""
set goal ""

if test "$argv[1]" = "--skills"
    set mode "direct"
    set target (string split ',' "$argv[2]")
    set goal "$argv[3]"
else if test "$argv[1]" = "--triage"
    set mode "triage"
    set target "$argv[2]"
    set goal "$argv[3]"
else
    set target "$argv[1]"
    set goal "$argv[2]"
end

echo "STATELESS SKILL ORCHESTRATOR (Fish)"
echo "Mode: $mode | Target: $target | Goal: $goal"
echo ""

if test "$mode" = "triage"
    # Phase 1: Output triage manifest (no SKILL.md content)
    echo "PHASE 1: TRIAGE"
    jq ".bundles[\"$target\"]" "$BUNDLE_MANIFEST"
    echo ""
    echo "Approve skill list, then run with --execute <file>"

else if test "$mode" = "bundle"
    # Load skill names from bundle manifest
    set skill_names (jq -r ".bundles[\"$target\"].skills | .[].name" "$BUNDLE_MANIFEST")
    run_workflow $skill_names "$goal"

else if test "$mode" = "direct"
    run_workflow $target "$goal"
end
