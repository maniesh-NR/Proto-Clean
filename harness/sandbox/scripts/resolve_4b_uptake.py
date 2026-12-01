#!/usr/bin/env python3
"""Resolve the 4b-uptake merge doc conflicts (4 files) for the
integrated 4a-uptake + 4b line. Run mid-merge on the 4b branch.
"""
import os
import re

os.chdir("/home/z/my-project/download/Proto-Clean")


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def write(p, t):
    with open(p, "w", encoding="utf-8") as f:
        f.write(t)


def conflict_span(t, idx=0):
    s = t.index("<<<<<<< HEAD\n", idx)
    m = t.index("\n=======\n", s)
    e = t.index("\n>>>>>>> origin/main\n", m)
    return s, m, e


# ---- 1. adversarial-consensus.md ------------------------------------
p = "harness/process/adversarial-consensus.md"
t = read(p)
prefix = "- Verdicts are judged against the **current test baseline** (769 per\n"
s, m, e = conflict_span(t)
assert t[s - len(prefix):s] == prefix, "prefix mismatch"
new = ("- Verdicts are judged against the **current test baseline** (771 per\n"
       "  POSIX CI leg expected on the 4b-uptake line — the pre-uptake 4b\n"
       "  line was CI-verified at 769, run 46459636835, API-verified\n"
       "  2026-11-30 — / 763+9 local on an rsync-bearing machine at the\n"
       "  time of writing; the uptake rides the two 3c defect-fix lanes\n"
       "  into the 4b line — the S8 STAGE-3a\n"
       "  module battery added 19, the S8 STAGE-3b lanes +5 net, the S8\n"
       "  STAGE-3c E34 twin +1, the 3c defect-fix lanes +2, the S8 STAGE-4a\n"
       "  matrix ports +6, the S8 STAGE-4b push-time-recan lanes +2; see\n")
t = t[:s - len(prefix)] + new + t[e + len("\n>>>>>>> origin/main\n"):]
write(p, t)
print("resolved", p)

# ---- 2. 02-lessons.md ------------------------------------------------
p = "harness/memory/02-lessons.md"
t = read(p)
s, m, e = conflict_span(t)
new = ("- Baseline (after the S8 STAGE-4b push-time recan + the 4b-uptake "
       "of\n  the 4a/3c line): local **763\n"
       "  passed + 9 skipped** on an rsync-bearing machine (728 +\n"
       "  the 25-test backup_core module battery — 19 at 3a, +5 net at 3b,\n"
       "  +1 at 3c with v10 E34's pytest twin — + the six 4a matrix ports\n"
       "  in tests/test_backup_matrices_ported.py + the two 4b recan lanes\n"
       "  (the planted-alias driver + the structural call-site pin) +\n"
       "  2 3c defect-fix lanes in the integrity suite via the uptake;\n"
       "  rsync-less machines show 745+13 with the 12 disclosed rc-127\n"
       "  entrypoint-lane failures); CI on the 4b-uptake line expected\n"
       "  771+1 × 4 POSIX legs, 617+155 windows (the pre-uptake 4b line\n"
       "  CONFIRMED 769+1 ×4 POSIX, 617+153 windows — API-verified run\n"
       "  46459636835, 7/7 legs — the windows skip prediction was off by\n"
       "  one, corrected with the derivation; the 4a-uptake line CONFIRMED\n"
       "  769+1, 616+154 — run 46588494107;\n")
t = t[:s] + new + t[e + len("\n>>>>>>> origin/main\n"):]
write(p, t)
print("resolved", p)

# ---- 3. 00-project-state.md ------------------------------------------
p = "harness/memory/00-project-state.md"
t = read(p)
# conflict 1: the Test-baseline opening
s, m, e = conflict_span(t)
new1 = ("- **Test baseline**: local sandbox **763 passed + 9 skipped** on an\n"
        "  rsync-bearing machine (the 728 baseline + the 25-test\n")
t = t[:s] + new1 + t[e + len("\n>>>>>>> origin/main\n"):]
# conflict 2: the battery composition
s, m, e = conflict_span(t)
new2 = ("  driven through the real CLI delivery path with the clock seam);\n"
        "  + the six 4a matrix ports in `tests/test_backup_matrices_ported.py`\n"
        "  (E1/E2/E6/E8 rsync-gated — skip, never fail, on rsync-less\n"
        "  machines; E4/E5 run pre-rsync anywhere bash runs); + the two 4b\n"
        "  push-time-recan lanes in `tests/test_backup_core.py` (the\n"
        "  planted-alias judge-seam driver — POSIX, an E30-style LOUD skip\n"
        "  where the production .git anchor is absent — and the structural\n"
        "  call-site pin, Windows-runnable); +2 at the 3c\n"
        "  defect-fix line in the integrity suite — the relative-invocation\n"
        "  PC_MODULE lane and the alarm-seam exit-7 lane, both POSIX +\n"
        "  rsync-gated; the integrity suite is 18 through the uptake).\n"
        "  Matrices post-4b:\n")
t = t[:s] + new2 + t[e + len("\n>>>>>>> origin/main\n"):]
# insert the 4b-UPTAKE note after the 4b block, before "## Feature inventory"
anchor = "  log; no script/module/matrix change.\n\n## Feature inventory"
assert anchor in t, "4b block anchor not found"
uptake = ("  log; no script/module/matrix change.\n"
          "  The 4b UPTAKE (2026-12-01, pre-merge on the PR branch): main at\n"
          "  83ec1d1 (PR #5 merged — the 4a-uptake line carrying the two 3c\n"
          "  defect-fix lanes) taken into the 4b line, which was cut from\n"
          "  the pre-uptake 4a head ea0c8a4; the moved `_alarms` RE-INHERITS\n"
          "  the cc8de16 return-1 anomaly path at its new position (the\n"
          "  4b move and the 3c fix combine); integrated numbers: local\n"
          "  **763 passed + 9 skipped** on an rsync-bearing machine,\n"
          "  integrity **18**, matrices 122 (with the v10 E31\n"
          "  mechanism-demo lane's post-4b expectation update in the\n"
          "  follow-up commit — the LEAD's local matrix re-run during the\n"
          "  PR #6 review found the lane still expecting the PRE-4b\n"
          "  unjudged landing: 8 passed / 1 failed at the pre-uptake 4b\n"
          "  head); CI on the uptake line expected **771+1 × 4 POSIX legs /\n"
          "  617+155 windows** (the two defect-fix lanes riding in; to be\n"
          "  confirmed on this line's run).\n"
          "\n## Feature inventory")
t = t.replace(anchor, uptake, 1)
write(p, t)
print("resolved", p)

# ---- 4. PROJECT_MEMORY.md ---------------------------------------------
p = "PROJECT_MEMORY.md"
t = read(p)
s, m, e = conflict_span(t)
head_side = t[s + len("<<<<<<< HEAD\n"):m]
main_side = t[m + len("\n=======\n"):e]
# main's records (the 12-01 uptake line) are NEWER than HEAD's (the
# 11-30 4b line): main first, then HEAD - newest-first overall.
resolved = main_side.rstrip("\n") + "\n\n" + head_side.rstrip("\n") + "\n"
t = t[:s] + resolved + t[e + len("\n>>>>>>> origin/main\n"):]
# §3 suite contract -> integrated-4b numbers
marker = "- **Full suite**: `python -m pytest -q -p no:asyncio` from repo root → "
i = t.index(marker)
j = t.index("\n- **", i)
new3 = ("- **Full suite**: `python -m pytest -q -p no:asyncio` from repo root → "
        "**763 passed, 9 skipped, 0 failed** on an rsync-bearing machine "
        "(728 + the 27-test backup_core module battery — 19 at S8 STAGE 3a, "
        "+5 net at 3b, +1 at 3c with v10 E34's pytest twin, +2 at 4b with "
        "the push-time-recan lanes — + the six S8 STAGE-4a matrix ports in "
        "`tests/test_backup_matrices_ported.py` + the two 3c defect-fix "
        "lanes in the integrity suite via the 4b uptake; ~120 s). The "
        "2026-11-30 execution sandboxes have NO rsync: their local run is "
        "745+13 with 12 disclosed env-limited entrypoint-lane failures — "
        "CI is the authoritative full-suite confirmation. Matrices post-4b: "
        "20/23/25/19/26/9 = 122 (the v10 E31 mechanism-demo lane takes its "
        "post-4b expectation update in the follow-up commit). CI CONFIRMED "
        "on the 3c closing line (run 46430463337), the 3c defect-fix line "
        "(run 46473525000: 763+1 × 4 POSIX), the pre-uptake 4a line (run "
        "46442363933: 767+1, 616+152), the 4a-uptake line (run 46588494107: "
        "769+1 × 4 POSIX, 616+154 Windows) and the pre-uptake 4b line (run "
        "46459636835: 769+1 × 4 POSIX, 617+153 Windows — all 7/7 legs, "
        "API-verified); the 4b-uptake line (this merge) expected **771+1 × "
        "4 POSIX legs / 617+155 Windows** — to be confirmed on this line's "
        "run.")
t = t[:i] + new3 + t[j:]
write(p, t)
print("resolved", p)

# ---- verify no markers remain -----------------------------------------
for p in ("harness/process/adversarial-consensus.md",
          "harness/memory/02-lessons.md",
          "harness/memory/00-project-state.md",
          "PROJECT_MEMORY.md",
          "scripts/sandbox_backup.sh"):
    assert "<<<<<<<" not in read(p) and ">>>>>>>" not in read(p), p
print("ALL 4b-UPTAKE CONFLICTS RESOLVED (script handled earlier)")
