import os
import re
from pathlib import Path

target_dirs = [
    Path('/home/ox/Projects/Source-Data/taskflow/skill-storage'),
    Path('/home/ox/Projects/Source-Data/taskflow/agent-skills/skills')
]

ANTI_RAT_CLAUSE = "> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.\n"

def extract_frontmatter(content):
    m = re.match(r'^---\s*\n(.*?)\n---\s*\n', content, re.S)
    if m:
        fm_text = m.group(1)
        fm = {}
        for line in fm_text.splitlines():
            line = line.strip()
            if ':' in line and not line.startswith('#'):
                key, _, val = line.partition(':')
                fm[key.strip()] = val.strip().strip('"').strip("'")
        return fm
    return {}

processed = 0

for root_dir in target_dirs:
    for root, dirs, files in os.walk(root_dir):
        if 'SKILL.md' in files or 'skill.md' in files:
            skill_path = Path(root) / ('SKILL.md' if 'SKILL.md' in files else 'skill.md')
            if skill_path.is_symlink(): continue
            
            try:
                content = skill_path.read_text(encoding='utf-8')
            except:
                continue
                
            fm = extract_frontmatter(content)
            name = fm.get('name', Path(root).name)
            desc = fm.get('description', 'A skill node for the workflow.')
            
            # Inject Anti-Rationalization Clause
            if "ANTI-RATIONALIZATION RULE" not in content:
                if "## Verification" in content:
                    content = content.replace("## Verification\n", f"## Verification\n\n{ANTI_RAT_CLAUSE}\n")
                else:
                    content += f"\n\n## Verification\n\n{ANTI_RAT_CLAUSE}\n- [ ] Task outputs conform exactly to the required specification.\n"
                
                skill_path.write_text(content, encoding='utf-8')
            
            # Generate Summary.md
            summary_path = Path(root) / 'Summary.md'
            if not summary_path.exists():
                summary_content = f"""# Summary: {name}

## What it does
{desc}

## When to use it
Triggered sequentially by the workflow routing script.

## Examples
See SKILL.md process workflow.

## Use with
As dictated by the overarching meta-skill state machine.

## Bundle list
Included in matching architectural bundles.

## Use instead if
If the gatecheck fails, loop back to this node. If the objective changes, load an alternative node.
"""
                summary_path.write_text(summary_content, encoding='utf-8')
            processed += 1

print(f"Enforced content standards and generated summaries for {processed} skills.")
