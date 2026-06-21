import os
import shutil
from pathlib import Path

STORAGE = Path('/home/ox/Projects/Source-Data/taskflow/skill-storage/8_agentic_and_meta') # Using a valid taxonomy category
STORAGE.mkdir(exist_ok=True)

migrate_apps = [
    Path('/home/ox/.openclaude/plugins/marketplaces/claude-plugins-official'),
    Path('/home/ox/apps/kaggle-cli'),
    Path('/home/ox/oh-my-pi/.omp/skills'),
    Path('/home/ox/apps/oh-my-pi/.omp/skills')
]

for app_dir in migrate_apps:
    if not app_dir.exists(): continue
    for root, dirs, files in os.walk(app_dir):
        if 'SKILL.md' in files or 'skill.md' in files:
            skill_dir = Path(root)
            if skill_dir.is_symlink(): continue
            
            # Create a unique name using parent path components
            rel_path = skill_dir.relative_to(app_dir.parent)
            safe_name = str(rel_path).replace('/', '_').replace('skills_', '')
            
            dest = STORAGE / safe_name
            
            # Move to storage
            if not dest.exists():
                shutil.move(str(skill_dir), str(dest))
            else:
                shutil.rmtree(skill_dir)
                
            # Create symlink
            skill_dir.symlink_to(dest)
            print(f"Migrated & Symlinked: {skill_dir} -> {dest}")

print("Rogue skills handled.")
