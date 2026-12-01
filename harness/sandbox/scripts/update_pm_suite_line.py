#!/usr/bin/env python3
"""Update PROJECT_MEMORY.md §3 suite contract line for the 4a-uptake
integrated numbers. Run from the repo root (mid-merge on the 4a branch).
"""
from pathlib import Path

p = Path("PROJECT_MEMORY.md")
t = p.read_text(encoding="utf-8")
old = ("- **Full suite**: `python -m pytest -q -p no:asyncio` from repo root → "
       "**755 passed, 9 skipped, 0 failed** on an rsync-bearing machine "
       "(728 + the 25-test backup_core module battery — 19 at S8 STAGE 3a, "
       "+5 net at 3b, +1 at 3c with v10 E34's pytest twin, +2 at the 3c "
       "defect-fix line: the relative-invocation PC_MODULE lane + the "
       "alarm-seam exit-7 lane; ~108 s). The 2026-11-30 3c execution sandbox "
       "has NO rsync (installation blocked by sandbox policy): its local run "
       "is 741+9 with 12 disclosed env-limited entrypoint-lane failures "
       "(identical set pre-/post-change) — CI is the authoritative "
       "full-suite confirmation. Matrices post-3c: 20/23/25/19/26/9 = 122 "
       "(unchanged; the E34 TS pin retired into the module's clock seam). "
       "CI CONFIRMED (run 46430463337 at `3f1035a`, 7/7 legs success, "
       "API-verified 2026-11-30): **761 passed + 1 skipped × 4 POSIX legs, "
       "616 passed + 146 skipped Windows, wheel + Android green**; the 3c "
       "defect-fix line adds two POSIX + rsync-gated lanes → 763 × 4 POSIX "
       "legs, 616+148 Windows (CI CONFIRMED, run 46473525000, 7/7 legs, "
       "API-verified 2026-11-30) — full path (3 remediation rounds: the "
       "PR-detached-checkout clone fix, the e34 twin's Windows rev:path "
       "catch, the alarms-check seam parse, the container safe.directory) "
       "recorded in `harness/memory/00-project-state.md`.")
new = ("- **Full suite**: `python -m pytest -q -p no:asyncio` from repo root → "
       "**761 passed, 9 skipped, 0 failed** on an rsync-bearing machine "
       "(728 + the 25-test backup_core module battery — 19 at S8 STAGE 3a, "
       "+5 net at 3b, +1 at 3c with v10 E34's pytest twin, +2 at the 3c "
       "defect-fix line: the relative-invocation PC_MODULE lane + the "
       "alarm-seam exit-7 lane — + the six S8 STAGE-4a matrix ports in "
       "`tests/test_backup_matrices_ported.py`; ~118 s). The 2026-11-30 "
       "execution sandboxes have NO rsync (installation blocked by sandbox "
       "policy): their local run is 743+13 with 12 disclosed env-limited "
       "entrypoint-lane failures (identical set pre-/post-change) — CI is "
       "the authoritative full-suite confirmation. Matrices post-4a: "
       "20/23/25/19/26/9 = 122 (unchanged; the E34 TS pin retired into the "
       "module's clock seam at 3c). CI CONFIRMED on the 3c closing line "
       "(run 46430463337 at `3f1035a`) and the 3c defect-fix line (run "
       "46473525000: 763+1 × 4 POSIX legs, 616+148 Windows) and the "
       "pre-uptake 4a line (run 46442363933: 767+1 × 4 POSIX legs, 616+152 "
       "Windows — all 7/7 legs, API-verified); the 4a-uptake line (this "
       "merge: the two 3c defect-fix lanes ride into the 4a line) expected "
       "**769+1 × 4 POSIX legs / 616+154 Windows** — to be confirmed on "
       "this line's run; full path (3 remediation rounds: the "
       "PR-detached-checkout clone fix, the e34 twin's Windows rev:path "
       "catch, the alarms-check seam parse, the container safe.directory) "
       "recorded in `harness/memory/00-project-state.md`.")
assert old in t, "old string not found"
t = t.replace(old, new)
p.write_text(t, encoding="utf-8")
print("PM §3 suite line updated")
