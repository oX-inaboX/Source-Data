import os
import shutil
from pathlib import Path

base = Path('/home/ox/Projects/Source-Data/taskflow/skill-storage')
candidates = base / '99-review-purge-candidates'
promoted_dir = base / '12-promoted-skills'
promoted_dir.mkdir(exist_ok=True)

if not candidates.exists():
    print("No candidates found.")
    exit(0)

promoted = 0
purged = 0

for skill_dir in candidates.iterdir():
    if not skill_dir.is_dir():
        continue
    
    skill_md = skill_dir / 'SKILL.md'
    if not skill_md.exists():
        shutil.rmtree(skill_dir)
        purged += 1
        continue
        
    size = skill_md.stat().st_size
    
    if size < 1024:
        # Purge small/stub skills
        shutil.rmtree(skill_dir)
        purged += 1
    else:
        # Promote real skills
        dest = promoted_dir / skill_dir.name
        shutil.move(str(skill_dir), str(dest))
        promoted += 1

print(f"Promoted: {promoted}")
print(f"Purged: {purged}")
