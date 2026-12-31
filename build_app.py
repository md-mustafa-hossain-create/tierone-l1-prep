"""Synchronize historical mirrors from the canonical DeskTier public site.

The original generator is preserved in Git history. Running it would revert
the hosted improvements, so this replacement never overwrites public files.
"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PUBLIC = ROOT / "deskready-site" / "public"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true", help="Validate without writing")
args = parser.parse_args()
html = (PUBLIC / "index.html").read_bytes()
match = re.search(rb'<script[^>]*id=["\']academy-data["\'][^>]*>(.*?)</script>', html, re.S)
if match is None:
    raise SystemExit("Missing embedded academy data")
data = json.loads(match.group(1))
if not all(isinstance(data.get(k), list) and data[k] for k in ("topics", "questions", "phases")):
    raise SystemExit("Invalid academy data")
for path in ("services/aiNotes.js", "robots.txt", "sitemap.xml",
             "desktop-support-commands-ports-cheatsheet.html",
             "l1-desktop-support-course-roadmap.html",
             "l1-desktop-support-interview-questions.html",
             "assets/logos/logo-icon.svg", "assets/og-banner.jpg"):
    if not (PUBLIC / path).is_file():
        raise SystemExit(f"Missing public file: {path}")
if not args.check:
    (ROOT / "deskready-site/index.html").write_bytes(html)
    service = (PUBLIC / "services/aiNotes.js").read_bytes()
    for name in ("services/aiNotes.js", "deskready-site/services/aiNotes.js"):
        (ROOT / name).write_bytes(service)
    (ROOT / "academy-data.json").write_bytes((json.dumps(data, ensure_ascii=False, indent=2)+"\n").encode())
print(f"Validated {len(data['topics'])} topics and {len(data['questions'])} interview questions.")
