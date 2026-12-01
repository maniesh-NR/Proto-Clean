#!/usr/bin/env python3
"""4a-uptake CI-confirmation addendum: replace the to-be-confirmed
hedges with the actuals of run 46588494107 (7/7 legs, API-verified
2026-12-01: 769+1 x4 POSIX, 616+154 windows), then refresh the
PROJECT_MEMORY auto-section (update_memory.py stat ride-along).
"""
import os
import subprocess

os.chdir("/home/z/my-project/download/Proto-Clean")

REPL = [
    # (a) the process-doc baseline parenthetical
    ("harness/process/adversarial-consensus.md",
     """(769 per
  POSIX CI leg expected on the 4a-uptake line — the pre-uptake 4a
  line was CI-verified at 767, run 46442363933, API-verified
  2026-11-30 — / 761+9 local""",
     """(769 per
  POSIX CI leg — CI-verified on the 4a-uptake line, run 46588494107,
  7/7 legs, API-verified 2026-12-01 — / 761+9 local"""),
    # (b) 00-project-state 4a-UPTAKE block
    ("harness/memory/00-project-state.md",
     """CI on the uptake line expected **769+1 × 4
  POSIX legs / 616+154 windows** (the two defect-fix lanes ride
  in; to be confirmed on this line's run).""",
     """CI on the uptake line **CONFIRMED — run
  46588494107, 7/7 legs success, API-verified 2026-12-01: 769
  passed + 1 skipped × 4 POSIX legs (ubuntu/macos 3.12 AND both
  python:3.8-slim legacy legs), 616 passed + 154 skipped on
  windows, wheel + Android green** (the two defect-fix lanes ride
  in; the derived numbers confirmed exactly)."""),
    # (c) the lessons baseline line
    ("harness/memory/02-lessons.md",
     """CI on the 4a-uptake line expected
  769+1 × 4 POSIX legs, 616+154 windows (the pre-uptake 4a line
  CONFIRMED 767+1 ×4 POSIX, 616+152 windows — API-verified run
  46442363933, 7/7 legs; the 3c defect-fix line CONFIRMED 763+1,
  run 46473525000; recorded in the state file).""",
     """CI on the 4a-uptake line CONFIRMED
  769+1 × 4 POSIX legs, 616+154 windows (run 46588494107, 7/7
  legs, API-verified 2026-12-01 — exact; the pre-uptake 4a line
  stood CONFIRMED at 767+1 ×4 POSIX, 616+152 windows — run
  46442363933; the 3c defect-fix line at 763+1, run 46473525000;
  recorded in the state file)."""),
    # PROJECT_MEMORY §3 suite contract
    ("PROJECT_MEMORY.md",
     "the 4a-uptake line (this "
     "merge: the two 3c defect-fix lanes ride into the 4a line) expected "
     "**769+1 × 4 POSIX legs / 616+154 Windows** — to be confirmed on "
     "this line's run;",
     "the 4a-uptake line (this "
     "merge: the two 3c defect-fix lanes ride into the 4a line) CONFIRMED "
     "**769+1 × 4 POSIX legs / 616+154 Windows** (run 46588494107, 7/7 "
     "legs, API-verified 2026-12-01);"),
]

for path, old, new in REPL:
    with open(path, encoding="utf-8") as f:
        t = f.read()
    if old not in t:
        print("MISS in %s: %r..." % (path, old[:60]))
        continue
    t = t.replace(old, new)
    with open(path, "w", encoding="utf-8") as f:
        f.write(t)
    print("updated", path)

# the stat ride-along (one-commit lag by design)
r = subprocess.run(["python3", "update_memory.py"],
                   capture_output=True, text=True)
print(r.stdout.strip() or r.stderr.strip())
