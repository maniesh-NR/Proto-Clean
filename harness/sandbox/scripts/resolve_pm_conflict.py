#!/usr/bin/env python3
"""Resolve the PROJECT_MEMORY.md auto-section merge conflict:
union of both sides, main's (newer) records first.
Usage: python3 resolve_pm_conflict.py   (run from the repo root, mid-merge)
"""
from pathlib import Path

p = Path("PROJECT_MEMORY.md")
text = p.read_text(encoding="utf-8")
start = text.index("<<<<<<< HEAD\n")
mid = text.index("\n=======\n", start)
end = text.index("\n>>>>>>> origin/main\n", mid)
head_side = text[start + len("<<<<<<< HEAD\n"):mid]
main_side = text[mid + len("\n=======\n"):end]
# main's records (the 3c defect-fix line, 16:50-17:31) are NEWER than
# HEAD's (the 4a line, <=14:50) - main first, newest-first overall.
resolved = main_side.rstrip("\n") + "\n\n" + head_side.rstrip("\n") + "\n"
text = text[:start] + resolved + text[end + len("\n>>>>>>> origin/main\n"):]
p.write_text(text, encoding="utf-8")
print("resolved; remaining markers:",
      text.count("<<<<<<<"), text.count(">>>>>>>"))
