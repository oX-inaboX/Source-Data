import os
import shutil
from pathlib import Path

base = Path('/home/ox/Projects/Source-Data/taskflow/skill-storage')

new_cats = [
    '1_rd_and_planning',
    '2_backend_build',
    '3_frontend_build',
    '4_code_reviews',
    '5_security',
    '6_infrastructure_and_devops',
    '7_testing_and_qa',
    '8_agentic_and_meta',
    '9_media_and_pipelines'
]

# Step 1: Create dirs
for c in new_cats:
    (base / c).mkdir(exist_ok=True)

frontend_keywords = ['ui', 'frontend', 'react', 'css', 'html', 'web', 'browser', 'chrome', 'layout', 'tailwind', 'style', 'components']
security_keywords = ['security', 'auth', 'harden', 'vuln', 'attack', 'crypto', 'oauth', 'token']

def determine_new_cat(skill_dir, old_cat):
    name = skill_dir.name.lower()
    
    # Priority overrides based on keywords
    if any(k in name for k in security_keywords):
        return '5_security'
    if any(k in name for k in frontend_keywords):
        return '3_frontend_build'
        
    # Map from old category
    if '00-' in old_cat: return '8_agentic_and_meta'
    if '01-' in old_cat or '02-' in old_cat or '07-' in old_cat: return '1_rd_and_planning'
    if '04-' in old_cat: return '7_testing_and_qa'
    if '05-' in old_cat: return '4_code_reviews'
    if '06-' in old_cat or '11-' in old_cat: return '6_infrastructure_and_devops'
    if '08-' in old_cat or '09-' in old_cat: return '9_media_and_pipelines'
    if '03-' in old_cat or '10-' in old_cat: return '2_backend_build'
    
    return '1_rd_and_planning'

# Step 2 & 3: Move skills
old_cats = [d for d in base.iterdir() if d.is_dir() and d.name[0].isdigit() and '-' in d.name and d.name not in new_cats]

for old_cat in old_cats:
    for skill_dir in old_cat.iterdir():
        if not skill_dir.is_dir(): continue
        
        new_cat = determine_new_cat(skill_dir, old_cat.name)
        dest = base / new_cat / skill_dir.name
        
        # If dest exists, purge the duplicate (since we already did dupe check)
        if dest.exists():
            shutil.rmtree(skill_dir)
        else:
            shutil.move(str(skill_dir), str(dest))

# Step 4: Purge old categories
for old_cat in old_cats:
    shutil.rmtree(old_cat)

print("Reorganization complete.")
