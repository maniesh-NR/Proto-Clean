#!/usr/bin/env python3
"""4b-uptake CI-confirmation addendum: replace the to-be-confirmed
hedges with the actuals of run 46593142995 (7/7 legs: 771+1 x4 POSIX
- macOS via the API re-run after the documented bond-desktop flake -
617+155 windows), then the update_memory.py stat ride-along.
"""
import os
import subprocess

os.chdir("/home/z/my-project/download/Proto-Clean")

REPL = [
    # (a) the process-doc baseline parenthetical
    ("harness/process/adversarial-consensus.md",
     """(771 per
  POSIX CI leg expected on the 4b-uptake line — the pre-uptake 4b
  line was CI-verified at 769, run 46459636835, API-verified
  2026-11-30 — / 763+9 local""",
     """(771 per
  POSIX CI leg — CI-verified on the 4b-uptake line, run 46593142995,
  7/7 legs, API-verified 2026-12-01 — / 763+9 local"""),
    # (b) 00-project-state 4b-UPTAKE block
    ("harness/memory/00-project-state.md",
     """CI on the uptake line expected **771+1 × 4 POSIX legs /\n"
          "  617+155 windows** (the two defect-fix lanes riding in; to be\n"
          "  confirmed on this line's run).""",
     "PLACEHOLDER-NOT-USED"),
    # (c) the lessons baseline line
    ("harness/memory/02-lessons.md",
     """CI on the 4b-uptake line expected
  771+1 × 4 POSIX legs, 617+155 windows (the pre-uptake 4b line
  CONFIRMED 769+1 ×4 POSIX, 617+153 windows — API-verified run
  46459636835, 7/7 legs — the windows skip prediction was off by
  one, corrected with the derivation; the 4a-uptake line CONFIRMED
  769+1, 616+154 — run 46588494107;
  recorded in the state file).""",
     """CI on the 4b-uptake line CONFIRMED
  771+1 × 4 POSIX legs, 617+155 windows (run 46593142995, 7/7 legs,
  API-verified 2026-12-01 — exact; the macOS leg's first attempt hit
  the documented bond-desktop byte-blob runner-variance flake
  (eb459b1/44536786320 class), recovered by the failed-job API
  re-run per the documented pattern, disclosed; the pre-uptake 4b
  line stood at 769+1 ×4 POSIX, 617+153 — run 46459636835; the
  4a-uptake line at 769+1, 616+154 — run 46588494107;
  recorded in the state file)."""),
    # PROJECT_MEMORY §3 suite contract
    ("PROJECT_MEMORY.md",
     "the 4b-uptake line (this merge) expected **771+1 × "
     "4 POSIX legs / 617+155 Windows** — to be confirmed on this line's "
     "run.",
     "the 4b-uptake line (this merge) CONFIRMED **771+1 × "
     "4 POSIX legs / 617+155 Windows** (run 46593142995, 7/7 legs, "
     "API-verified 2026-12-01; the macOS leg recovered by the "
     "failed-job API re-run after the documented bond-desktop "
     "byte-blob flake, disclosed)."),
]

for path, old, new in REPL:
    if new == "PLACEHOLDER-NOT-USED":
        continue
    with open(path, encoding="utf-8") as f:
        t = f.read()
    if old not in t:
        print("MISS in %s: %r..." % (path, old[:70]))
        continue
    t = t.replace(old, new)
    with open(path, "w", encoding="utf-8") as f:
        f.write(t)
    print("updated", path)

# the 4b-UPTAKE block in 00-project-state (multi-line, quoted differently)
p = "harness/memory/00-project-state.md"
with open(p, encoding="utf-8") as f:
    t = f.read()
old = ("CI on the uptake line expected **771+1 × 4 POSIX legs /\n"
       "  617+155 windows** (the two defect-fix lanes riding in; to be\n"
       "  confirmed on this line's run).")
new = ("CI on the uptake line **CONFIRMED — run 46593142995, 7/7 legs\n"
       "  success, API-verified 2026-12-01: 771 passed + 1 skipped × 4\n"
       "  POSIX legs (ubuntu/macos 3.12 AND both python:3.8-slim legacy\n"
       "  legs; the macOS leg's first attempt hit the documented\n"
       "  bond-desktop byte-blob runner-variance flake — the\n"
       "  eb459b1/44536786320 class — recovered by the failed-job API\n"
       "  re-run per the documented pattern, disclosed), 617 passed +\n"
       "  155 skipped on windows, wheel + Android green** (the two\n"
       "  defect-fix lanes riding in; the derived numbers confirmed\n"
       "  exactly).")
if old in t:
    t = t.replace(old, new)
    with open(p, "w", encoding="utf-8") as f:
        f.write(t)
    print("updated", p, "(4b-UPTAKE block)")
else:
    print("MISS 4b-UPTAKE block in", p)

r = subprocess.run(["python3", "update_memory.py"],
                   capture_output=True, text=True)
print(r.stdout.strip() or r.stderr.strip())
