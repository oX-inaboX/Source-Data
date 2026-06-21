#!/usr/bin/env python3
"""
Unslop Scanner -- Deterministic Slop Detection


Usage:
  python unslop-scanner.py path/to/file.md
  python unslop-scanner.py path/to/script.js


This script scans a file using strict regex and word lists to find mechanical slop 
(Banned Lexicon, empty catches, lazy TODOs, structural bloat) before passing it to 
an LLM for refactoring. It outputs a JSON report that autonomous agents can parse.
"""


import argparse
import json
import re
import sys
from pathlib import Path


# --- Configuration & Slop Dictionaries ---


TIER1_BANNED = {
    "delve", "utilize", "leverage", "multifaceted", "tapestry", 
    "paradigm", "synergy", "synergize", "holistic", "catalyze", 
    "plethora", "myriad", "embark", "elucidate"
}


TIER2_SUSPICIOUS = {
    "robust", "comprehensive", "seamless", "seamlessly", "cutting-edge",
    "innovative", "streamline", "empower", "foster", "underscore"
}


PROSE_FILLER_PATTERNS = [
    (r"(?i)it'?s important to note that", "Throat-clearing transition"),
    (r"(?i)it goes without saying", "Throat-clearing transition"),
    (r"(?i)^furthermore,?\s", "Robotic transition"),
    (r"(?i)in today'?s (fast-paced|digital|modern)", "AI contextual filler"),
    (r"(?i)as an ai,? ", "Robotic apology/empathy loop")
]


CODE_SLOP_PATTERNS = [
    (r"(?i)//\s*TODO:?\s+.*", "Lazy Placeholder (TODO)"),
    (r"(?i)#\s*TODO:?\s+.*", "Lazy Placeholder (TODO)"),
    (r"try\s*\{[^\}]*\}\s*catch\s*\([^\)]*\)\s*\{\s*\}", "Empty Catch Block (JS/TS)"),
    (r"except\s+Exception[^:]*:\s*\n\s*pass", "Empty Catch Block (Python)"),
    (r"console\.log\(.*error.*\)", "Print and Continue (Log instead of throw)")
]


def analyze_file(filepath):
    path = Path(filepath)
    if not path.exists():
        print(json.dumps({"error": f"File not found: {filepath}"}))
        sys.exit(1)


    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    
    # Detect Domain roughly based on extension
    ext = path.suffix.lower()
    domain = "code" if ext in ['.js', '.ts', '.py', '.java', '.go', '.cpp', '.cs'] else "prose"
    if ext in ['.tsx', '.jsx', '.css', '.html']:
        domain = "design"


    report = {
        "file": str(path),
        "domain_detected": domain,
        "slop_score": 0,
        "findings": []
    }


    words = re.findall(r'\b\w+\b', text.lower())
    word_count = len(words) or 1


    # --- 1. Structural Repo Checks ---
    # Mega-file check (> 500 lines degrades LLM context attention)
    if domain in ["code", "design"] and len(lines) > 500:
        report["findings"].append({
            "line": 0, 
            "type": "Mega-file Slop", 
            "match": f"File exceeds 500 lines ({len(lines)} lines). Break into smaller modules."
        })
        report["slop_score"] += 5


    # Deep Nesting check (> 5 directory levels)
    if len(path.parts) > 6: # e.g., root/src/app/core/utils/math/calc.js
        report["findings"].append({
            "line": 0, 
            "type": "Deep Nesting Slop", 
            "match": f"Path is deeply nested ({len(path.parts)} levels). Flatten structure."
        })
        report["slop_score"] += 3


    # --- 2. Banned Lexicon Checks ---
    for i, line in enumerate(lines, 1):
        line_words = set(re.findall(r'\b\w+\b', line.lower()))
        
        tier1_hits = line_words.intersection(TIER1_BANNED)
        for hit in tier1_hits:
            report["findings"].append({"line": i, "type": "Tier 1 Banned Word", "match": hit})
            report["slop_score"] += 2
            
        tier2_hits = line_words.intersection(TIER2_SUSPICIOUS)
        for hit in tier2_hits:
            report["findings"].append({"line": i, "type": "Tier 2 Suspicious Word", "match": hit})
            report["slop_score"] += 0.5


    # --- 3. Em-Dash Density Check (Prose) ---
    em_dashes = text.count("—") + text.count("--")
    em_dash_density = (em_dashes / word_count) * 1000
    if em_dash_density > 15:
        report["findings"].append({
            "line": 0, 
            "type": "Formatting Overload", 
            "match": f"High em-dash density: {round(em_dash_density, 1)} per 1000 words"
        })
        report["slop_score"] += 3


    # --- 4. Regex Pattern Checks ---
    patterns_to_check = PROSE_FILLER_PATTERNS if domain == "prose" else CODE_SLOP_PATTERNS
    
    for i, line in enumerate(lines, 1):
        for pattern, desc in patterns_to_check:
            if re.search(pattern, line):
                report["findings"].append({"line": i, "type": desc, "match": line.strip()})
                report["slop_score"] += 3


    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Unslop Scanner")
    parser.add_argument("file", help="File to scan")
    parser.add_argument("--human", action="store_true", help="Output human-readable text instead of JSON")
    args = parser.parse_args()


    result = analyze_file(args.file)


    if args.human:
        print(f"--- Unslop Report for {result['file']} ---")
        print(f"Detected Domain: {result['domain_detected']}")
        print(f"Total Slop Penalty: {result['slop_score']}")
        if not result['findings']:
            print("Status: CLEAN. No mechanical slop detected.")
        else:
            print("\nFindings:")
            for f in result['findings']:
                print(f"  Line {f['line']:>4} | {f['type']:<25} | {f['match'][:60]}")
    else:
        print(json.dumps(result, indent=2))