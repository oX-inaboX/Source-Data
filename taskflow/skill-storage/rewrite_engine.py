#!/usr/bin/env python3
"""
Skill Rewrite Engine
Rewrites all stored SKILL.md files to match the taskflow canonical format.

Canonical format:
---
name: <skill-name>
description: <what it does>. Use when <trigger conditions>.
---

# <Skill Name>

## Overview
<what it does, why it matters>

## When to Use
- <trigger 1>
- <trigger 2>

**When NOT to use:**
- <anti-trigger>

## Core Principles / The Process / How It Works
<numbered steps, sub-sections, code examples>

## Common Rationalizations
| Rationalization | Reality |
|----------------|---------|

## Red Flags
- <red flag 1>

## Verification
- [ ] <checklist item 1>
"""

import pathlib, re, sys, os

STORAGE = pathlib.Path('/home/ox/Projects/Source-Data/taskflow/skill-storage')
REWRITTEN = STORAGE / 'rewritten'
REWRITTEN.mkdir(exist_ok=True)

# GUARD: Never touch the active taskflow skills directory
PROTECTED_DIRS = {
    pathlib.Path('/home/ox/Projects/Source-Data/taskflow/agent-skills/skills'),
    pathlib.Path('/home/ox/.hermes/skills'),
}
for pd in PROTECTED_DIRS:
    assert not str(REWRITTEN).startswith(str(pd)), f"FATAL: output dir {REWRITTEN} would write to protected {pd}"

def extract_frontmatter(text):
    m = re.match(r'^---\s*\n(.*?)\n---\s*\n', text, re.S)
    if m:
        fm_text = m.group(1)
        body = text[m.end():]
        fm = {}
        for line in fm_text.splitlines():
            line = line.strip()
            if ':' in line and not line.startswith('#'):
                key, _, val = line.partition(':')
                fm[key.strip()] = val.strip().strip('"').strip("'")
        return fm, body
    return {}, text

def extract_sections(body):
    """Extract all ## and ### sections from body."""
    sections = {}
    # Split on ## headers
    parts = re.split(r'\n(?=#{2,3}\s+)', body)
    for part in parts:
        h_match = re.match(r'^(#{2,3})\s+(.+)', part)
        if h_match:
            level = h_match.group(1)
            heading = h_match.group(2).strip()
            sec_body = part[h_match.end():].strip()
            key = heading.lower()
            # Keep the longest version of each section
            if key not in sections or len(sec_body) > len(sections[key]['body']):
                sections[key] = {'heading': heading, 'body': sec_body, 'level': level}
    return sections

def clean_description(desc, max_len=300):
    """Clean and truncate description."""
    if not desc:
        return ''
    # Remove markdown links
    desc = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', desc)
    # Remove extra whitespace
    desc = re.sub(r'\s+', ' ', desc).strip()
    # Truncate
    if len(desc) > max_len:
        desc = desc[:max_len-3].rsplit(' ', 1)[0] + '...'
    return desc

def rewrite_skill(skill_name, content):
    """Rewrite a single skill to canonical taskflow format."""
    fm, body = extract_frontmatter(content)
    sections = extract_sections(body)
    
    # Extract description
    desc = fm.get('description', '')
    
    # Try to extract from body if no frontmatter description
    if not desc:
        # Look for first meaningful paragraph
        for key in ['overview', 'description', 'about', 'summary']:
            if key in sections:
                first_para = sections[key]['body'].split('\n\n')[0].strip()
                first_para = re.sub(r'[-*]\s+', '', first_para)
                if len(first_para) > 20:
                    desc = first_para
                    break
    
    # Clean description
    desc = clean_description(desc)
    
    # Build description with trigger if not present
    if desc and 'use when' not in desc.lower() and 'use this skill' not in desc.lower():
        # Try to extract trigger from When to Use section
        trigger = ''
        for key in ['when to use', 'triggers', 'usage']:
            if key in sections:
                first_items = re.findall(r'[-*]\s+(.+)', sections[key]['body'])
                if first_items:
                    trigger = first_items[0].strip().rstrip('.')
                    break
        if trigger:
            desc = f"{desc.rstrip('.')}. Use when {trigger[0].lower()}{trigger[1:]}."
    
    if not desc:
        desc = f"{skill_name.replace('-', ' ').title()} skill. Use when working with {skill_name.replace('-', ' ')}."
    
    # Extract title
    title_m = re.match(r'^#\s+(.+)', body)
    title = title_m.group(1).strip() if title_m else skill_name.replace('-', ' ').title()
    
    # Build output
    output = f'---\nname: {skill_name}\ndescription: {desc}\n---\n\n'
    output += f'# {title}\n\n'
    
    # Section order
    used = set()
    
    # Overview
    for key in ['overview', 'description', 'about', 'summary', 'context']:
        if key in sections and sections[key]['body'].strip():
            s = sections[key]
            output += f'## {s["heading"]}\n\n{s["body"]}\n\n'
            used.add(key)
            break
    
    # When to Use
    for key in ['when to use', 'triggers', 'usage', 'use this skill when']:
        if key in sections and sections[key]['body'].strip():
            s = sections[key]
            output += f'## {s["heading"]}\n\n{s["body"]}\n\n'
            used.add(key)
            break
    
    # Core content sections (everything between When to Use and Common Rationalizations)
    skip_keys = {'overview', 'description', 'about', 'summary', 'context',
                 'when to use', 'triggers', 'usage', 'use this skill when',
                 'common rationalizations', 'red flags', 'verification',
                 'anti-patterns to avoid', 'anti-patterns', 'notes', 'see also',
                 'references', 'links', 'changelog', 'license', 'author'}
    
    # Process remaining ## sections
    for key, s in sections.items():
        if key in used or key in skip_keys:
            continue
        if s['level'] == '##' and len(s['body'].strip()) > 50:
            output += f'## {s["heading"]}\n\n{s["body"]}\n\n'
            used.add(key)
    
    # Common Rationalizations
    for key in ['common rationalizations', 'rationalizations', 'excuses']:
        if key in sections and sections[key]['body'].strip():
            s = sections[key]
            output += f'## {s["heading"]}\n\n{s["body"]}\n\n'
            used.add(key)
            break
    
    # Red Flags
    for key in ['red flags', 'warnings', 'caution']:
        if key in sections and sections[key]['body'].strip():
            s = sections[key]
            output += f'## {s["heading"]}\n\n{s["body"]}\n\n'
            used.add(key)
            break
    
    # Anti-patterns
    for key in ['anti-patterns to avoid', 'anti-patterns', 'pitfalls', 'mistakes to avoid']:
        if key in sections and sections[key]['body'].strip():
            s = sections[key]
            output += f'## {s["heading"]}\n\n{s["body"]}\n\n'
            used.add(key)
            break
    
    # Verification
    for key in ['verification', 'checklist', 'quality checks']:
        if key in sections and sections[key]['body'].strip():
            s = sections[key]
            output += f'## {s["heading"]}\n\n{s["body"]}\n\n'
            used.add(key)
            break
    
    return output

def process_category(cat_dir):
    """Process all skills in a category directory."""
    results = {'ok': 0, 'skip': 0, 'error': 0}
    
    if not cat_dir.is_dir():
        return results
    
    cat_name = cat_dir.name
    out_cat = REWRITTEN / cat_name
    out_cat.mkdir(exist_ok=True)
    
    for skill_dir in sorted(cat_dir.iterdir()):
        if not skill_dir.is_dir():
            continue
        md = skill_dir / 'SKILL.md'
        if not md.exists():
            results['skip'] += 1
            continue
        
        try:
            content = md.read_text(errors='replace')
            if len(content) < 100:
                results['skip'] += 1
                continue
            
            rewritten = rewrite_skill(skill_dir.name, content)
            
            out_dir = out_cat / skill_dir.name
            out_dir.mkdir(exist_ok=True)
            (out_dir / 'SKILL.md').write_text(rewritten, encoding='utf-8')
            results['ok'] += 1
        except Exception as e:
            print(f'ERROR: {skill_dir.name}: {e}')
            results['error'] += 1
    
    return results

if __name__ == '__main__':
    category = sys.argv[1] if len(sys.argv) > 1 else None
    
    if category:
        cat_dir = STORAGE / category
        if cat_dir.exists():
            results = process_category(cat_dir)
            print(f'{category}: {results}')
        else:
            print(f'Category not found: {category}')
    else:
        # Process all categories
        total = {'ok': 0, 'skip': 0, 'error': 0}
        for cat_dir in sorted(STORAGE.iterdir()):
            if not cat_dir.is_dir():
                continue
            if cat_dir.name in ('rewritten', 'rewritten-merge'):
                continue
            results = process_category(cat_dir)
            print(f'{cat_dir.name}: {results}')
            for k in total:
                total[k] += results[k]
        
        print(f'\nTotal: {total}')
