#!/usr/bin/env python3
"""
Stateless Skill Orchestrator

Enforces context-destroying execution. Each skill runs in a completely
fresh session — no chat history, no other skills, no accumulated context.

Flow:
  1. TRIAGE: Load manifest only (no SKILL.md content). Agent picks applicable skills.
  2. APPROVE: User confirms triage JSON. Context is wiped.
  3. EXECUTE: For each approved skill, boot a fresh session with ONLY that SKILL.md.
  4. CAPTURE: Save output. Kill session.
  5. RELAY: Next skill gets previous output as its input. Repeat.

Usage:
  python orchestrator.py --bundle 02-feature-build --goal "Build a user auth system"
  python orchestrator.py --skills taskflow,state-isolation,tdd --goal "Fix login bug"
"""

import argparse
import json
import pathlib
import subprocess
import sys
import tempfile
import os

# Paths
# ACTIVE skills only — this is the only directory the agent can access
ACTIVE_SKILLS = pathlib.Path.home() / 'Projects' / 'Source-Data' / 'taskflow' / 'agent-skills' / 'skills'

# WAREHOUSE — not accessible to agent, used only by loader/orchestrator for manifest/index
WAREHOUSE = pathlib.Path.home() / 'Projects' / 'Source-Data' / 'taskflow' / 'skill-storage'
BUNDLE_MANIFEST = WAREHOUSE / 'loader' / 'bundle-manifest.json'
SKILL_INDEX = WAREHOUSE / 'loader' / 'index.json'
PHASE_MAP = WAREHOUSE / 'loader' / 'phase-map.json'


def load_json(path):
    if path.exists():
        return json.loads(path.read_text())
    return {}


def find_skill(name):
    """Find a skill's SKILL.md in the ACTIVE skills directory only.
    The agent has NO access to skill-storage/ — only agent-skills/skills/."""
    # Only search the active taskflow skills directory
    md = ACTIVE_SKILLS / name / 'SKILL.md'
    if md.exists():
        return md
    return None


def run_triage(bundle_name, goal):
    """
    Phase 1: Triage. Load manifest, not content. Agent picks skills.
    Returns triage JSON.
    """
    manifest = load_json(BUNDLE_MANIFEST)
    index = load_json(SKILL_INDEX)

    bundle = manifest.get('bundles', {}).get(bundle_name, {})
    if not bundle:
        # Try to find by partial match
        for k, v in manifest.get('bundles', {}).items():
            if bundle_name in k:
                bundle = v
                break

    if not bundle:
        print(f"Bundle '{bundle_name}' not found in manifest.")
        print(f"Available: {list(manifest.get('bundles', {}).keys())}")
        sys.exit(1)

    # Build lightweight triage payload (manifest only, no SKILL.md content)
    triage_skills = []
    for s in bundle.get('skills', []):
        sname = s['name'] if isinstance(s, dict) else s
        sdesc = s.get('description', '') if isinstance(s, dict) else ''
        scat = s.get('category', '') if isinstance(s, dict) else ''
        triage_skills.append({
            'name': sname,
            'description': sdesc,
            'category': scat,
        })

    triage_payload = {
        'bundle': bundle_name,
        'bundle_description': bundle.get('description', ''),
        'goal': goal,
        'skills': triage_skills,
    }

    # Output triage request
    print("=" * 60)
    print("PHASE 1: TRIAGE")
    print("=" * 60)
    print(f"Bundle: {bundle_name}")
    print(f"Goal: {goal}")
    print(f"Skills to triage: {len(triage_skills)}")
    print()
    print("Review each skill. Output JSON with applicable/NA status.")
    print("Format: {\"applicable\": [...], \"na\": [...]}")
    print()

    # Output the triage JSON for the agent
    print(json.dumps(triage_payload, indent=2))
    return triage_payload


def run_skill_session(skill_name, input_payload, skill_content):
    """
    Phase 3-5: Execute a single skill in a stateless session.
    Returns the output string.
    """
    # Build the stateless prompt
    system_prompt = skill_content

    user_prompt = f"""{input_payload}

---
Execute this skill's process on the above input. Output only the result — no preamble, no postamble.
"""

    # Write to temp files for the LLM call
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as sys_f:
        sys_f.write(system_prompt)
        sys_path = sys_f.name

    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as usr_f:
        usr_f.write(user_prompt)
        usr_path = usr_f.name

    try:
        # Call llm-cli (or hermes) with system prompt and user prompt
        # This is a placeholder — actual invocation depends on your CLI tool
        result = subprocess.run(
            ['hermes', 'prompt', '--system-file', sys_path, '--file', usr_path],
            capture_output=True, text=True, timeout=300
        )
        output = result.stdout.strip()
        if result.returncode != 0:
            output = f"ERROR: {result.stderr.strip()}"
    except FileNotFoundError:
        # Fallback: output the prompt for manual execution
        output = f"[MANUAL MODE]\nSystem: {sys_path}\nUser: {usr_path}"
    except subprocess.TimeoutExpired:
        output = "ERROR: Timeout after 300s"
    finally:
        os.unlink(sys_path)
        os.unlink(usr_path)

    return output


def execute_workflow(approved_skills, goal):
    """
    Execute a list of skills in sequence.
    Each skill gets the previous output as its input.
    """
    current_payload = goal
    results = {}

    for i, skill_name in enumerate(approved_skills):
        print(f"\n{'=' * 60}")
        print(f"NODE {i + 1}/{len(approved_skills)}: {skill_name}")
        print(f"{'=' * 60}")

        # Find the skill
        skill_md = find_skill(skill_name)
        if not skill_md:
            print(f"  SKIP: Skill '{skill_name}' not found")
            results[skill_name] = {'status': 'not_found', 'output': ''}
            continue

        skill_content = skill_md.read_text(errors='replace')

        # Execute (stateless — this is a fresh session every time)
        print(f"  Loading {len(skill_content)}B from {skill_md}")
        output = run_skill_session(skill_name, current_payload, skill_content)

        # Capture and destroy
        results[skill_name] = {'status': 'complete', 'output': output}
        current_payload = output  # Relay to next node

        # Save intermediate result
        out_dir = pathlib.Path('/tmp/orchestrator-outputs')
        out_dir.mkdir(exist_ok=True)
        (out_dir / f'{i:02d}-{skill_name}.txt').write_text(output)

        print(f"  Complete. Output: {len(output)} chars. Context purged.")

    return results


def main():
    parser = argparse.ArgumentParser(description='Stateless Skill Orchestrator')
    parser.add_argument('--bundle', type=str, help='Bundle name to triage')
    parser.add_argument('--skills', type=str, help='Comma-separated skill names (skip triage)')
    parser.add_argument('--goal', type=str, required=True, description='The macro-goal for this workflow')
    parser.add_argument('--triage-only', action='store_true', help='Only run triage, output manifest')
    parser.add_argument('--execute', type=str, help='Path to triage JSON from previous run')
    args = parser.parse_args()

    print("STATELESS SKILL ORCHESTRATOR")
    print("Context policy: DESTROY between every node")
    print()

    if args.triage_only and args.bundle:
        # Only output triage manifest
        run_triage(args.bundle, args.goal)
        return

    if args.execute:
        # Execute from saved triage
        triage_data = json.loads(pathlib.Path(args.execute).read_text())
        approved = triage_data.get('applicable', [])
        if not approved:
            print("No approved skills in triage JSON.")
            sys.exit(1)
        print(f"Executing {len(approved)} approved skills: {approved}")
        results = execute_workflow(approved, args.goal)
        print(f"\n{'=' * 60}")
        print("WORKFLOW COMPLETE")
        print(f"{'=' * 60}")
        for name, r in results.items():
            print(f"  {name}: {r['status']} ({len(r['output'])} chars)")
        return

    if args.skills:
        # Direct skill list, no triage
        skill_list = [s.strip() for s in args.skills.split(',')]
        print(f"Direct execution: {skill_list}")
        results = execute_workflow(skill_list, args.goal)
        print(f"\n{'=' * 60}")
        print("WORKFLOW COMPLETE")
        print(f"{'=' * 60}")
        return

    if args.bundle:
        # Full flow: triage -> approve -> execute
        triage = run_triage(args.bundle, args.goal)
        print()
        print("Save the triage output JSON and re-run with --execute <file>")
        print("After reviewing/approving the skill list.")
        return

    parser.print_help()


if __name__ == '__main__':
    main()
