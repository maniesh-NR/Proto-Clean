#!/usr/bin/env python3
"""Resolve the 4a-uptake merge doc conflicts (all four files) for the
integrated 3c-defect-fix + 4a line. Run from the repo root, mid-merge
(after `git merge --no-ff --no-commit origin/main`).
The adversarial-consensus parenthetical keeps the baseline pair within
250 chars of the canonical marker (the doc-consistency lane's window).
"""
import os

os.chdir("/home/z/my-project/download/Proto-Clean")

from pathlib import Path


def resolve_simple(path, old, new):
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    assert old in t, f"{path}: pattern not found"
    t = t.replace(old, new)
    p.write_text(t, encoding="utf-8")
    print(f"resolved {path}")


# 1. adversarial-consensus.md - SHORTENED so "761+9 local" sits inside
#    the 250-char window after "current test baseline".
resolve_simple(
    "harness/process/adversarial-consensus.md",
    """<<<<<<< HEAD
- Verdicts are judged against the **current test baseline** (767 per
  POSIX CI leg — CI-verified on the 4a line, run 46442363933,
  7/7 legs, API-verified 2026-11-30 — /
  743+13 local on the rsync-less sandbox, the 12 rsync-lane
  failures disclosed at 3c unchanged — the S8 STAGE-3a
  module battery added 19, the S8 STAGE-3b lanes +5 net, the S8
  STAGE-3c E34 twin +1, the S8 STAGE-4a matrix ports +6; see
=======
- Verdicts are judged against the **current test baseline** (763 per
  POSIX CI leg — CI-verified on the 3c defect-fix line, run
  46473525000, 7/7 legs, API-verified 2026-11-30 — / 755+9 local on an
  rsync-bearing machine at the time of writing — the S8 STAGE-3a
  module battery added 19, the S8 STAGE-3b lanes +5 net, the S8
  STAGE-3c E34 twin +1, the 3c defect-fix lanes +2; see
>>>>>>> origin/main""",
    """- Verdicts are judged against the **current test baseline** (769 per
  POSIX CI leg expected on the 4a-uptake line — the pre-uptake 4a
  line was CI-verified at 767, run 46442363933, API-verified
  2026-11-30 — / 761+9 local on an rsync-bearing machine at the
  time of writing; the uptake rides in the two 3c defect-fix lanes
  the 4a branch was cut before — the S8 STAGE-3a
  module battery added 19, the S8 STAGE-3b lanes +5 net, the S8
  STAGE-3c E34 twin +1, the 3c defect-fix lanes +2, the S8 STAGE-4a
  matrix ports +6; see""",
)

# 2. 02-lessons.md - the Baseline line.
resolve_simple(
    "harness/memory/02-lessons.md",
    """<<<<<<< HEAD
- Baseline (after the S8 STAGE-4a matrix ports): local **743
  passed + 13 skipped** on the rsync-less execution sandbox (728 +
  the 25-test backup_core module battery — 19 at 3a, +5 net at 3b,
  +1 at 3c with v10 E34's pytest twin — + the six 4a matrix ports;
  E1/E2/E6/E8 skip for the rsync step, E4/E5 run pre-rsync; the 12
  rsync-dependent entrypoint lanes fail rc 127 — the disclosed 3c
  set; rsync-bearing machines show the pair 759+9); CI on the 3c
  line CONFIRMED 761+1 × 4 POSIX legs, 616+146 windows
  (API-verified run 46430463337; recorded in the state file), 4a
  CONFIRMED 767+1 ×4 POSIX, 616+152 windows (API-verified run
  46442363933, 7/7 legs — recorded in the state file). A
=======
- Baseline (after the S8 STAGE-3c merge/alarm/state.json cutover
  session + the 3c defect-fix line): local 755
  passed + 9 skipped (728 + the 25-test backup_core module battery —
  19 at 3a, +5 net at 3b, +1 at 3c with v10 E34's pytest twin, +2
  defect-fix lanes); CI
  763 passed + 1 skipped × 4 POSIX legs, 616 passed + 148 skipped
  windows (3c: API-verified run 46430463337; the defect-fix line:
  CI-verified run 46473525000, 7/7 legs, API-verified 2026-11-30;
  recorded in the state file). A
>>>>>>> origin/main""",
    """- Baseline (after the S8 STAGE-4a matrix ports + the 4a-uptake of
  the 3c defect-fix line): local **761
  passed + 9 skipped** on an rsync-bearing machine (728 +
  the 25-test backup_core module battery — 19 at 3a, +5 net at 3b,
  +1 at 3c with v10 E34's pytest twin — + the six 4a matrix ports
  in tests/test_backup_matrices_ported.py +
  2 3c defect-fix lanes in the integrity suite via the uptake;
  rsync-less machines show 743+13 with the 12 disclosed rc-127
  entrypoint-lane failures); CI on the 4a-uptake line expected
  769+1 × 4 POSIX legs, 616+154 windows (the pre-uptake 4a line
  CONFIRMED 767+1 ×4 POSIX, 616+152 windows — API-verified run
  46442363933, 7/7 legs; the 3c defect-fix line CONFIRMED 763+1,
  run 46473525000; recorded in the state file). A""",
)

# 3. 00-project-state.md - conflict 1 (Test baseline opening).
resolve_simple(
    "harness/memory/00-project-state.md",
    """<<<<<<< HEAD
- **Test baseline**: local sandbox **743 passed + 13 skipped** on the
  rsync-less execution sandbox (728 + the 25-test
  `tests/test_backup_core.py` module
=======
- **Test baseline**: local sandbox **755 passed + 9 skipped** (the
  728 baseline + the 25-test `tests/test_backup_core.py` module
>>>>>>> origin/main""",
    """- **Test baseline**: local sandbox **761 passed + 9 skipped** on an
  rsync-bearing machine (the 728 baseline + the 25-test
  `tests/test_backup_core.py` module""",
)

# 4. 00-project-state.md - conflict 2 (battery composition).
resolve_simple(
    "harness/memory/00-project-state.md",
    """<<<<<<< HEAD
  driven through the real CLI delivery path with the clock seam),
  and at 4a by the six matrix ports in
  `tests/test_backup_matrices_ported.py` (E1/E2/E6/E8 skip for the
  rsync step, E4/E5 run pre-rsync; the 12 rsync-dependent
  entrypoint lanes fail rc 127 on this sandbox — the disclosed 3c
  set; an rsync-bearing machine shows the pair 759+9); the 16
  integrity tests unchanged). Matrices post-4a:
  20/23/25/19/26/9 = 122 (untouched — re-runnable through the
  STAGE-6 gate). CI on
=======
  driven through the real CLI delivery path with the clock seam);
  the 16 integrity tests unchanged; +2 at the 3c defect-fix line —
  the relative-invocation PC_MODULE lane and the alarm-seam
  exit-7 lane, both POSIX + rsync-gated). Matrices post-3c:
  20/23/25/19/26/9 = 122 (unchanged — the E34 lane keeps its check
  count; its TS pin retired into the module's clock seam). CI on
>>>>>>> origin/main""",
    """  driven through the real CLI delivery path with the clock seam);
  + the six 4a matrix ports in `tests/test_backup_matrices_ported.py`
  (E1/E2/E6/E8 rsync-gated — skip, never fail, on rsync-less
  machines; E4/E5 run pre-rsync anywhere bash runs); +2 at the 3c
  defect-fix line in the integrity suite — the relative-invocation
  PC_MODULE lane and the alarm-seam exit-7 lane, both POSIX +
  rsync-gated; the integrity suite is 18 through the 4a uptake).
  Matrices post-4a:
  20/23/25/19/26/9 = 122 (untouched — re-runnable through the
  STAGE-6 gate). CI on""",
)

# 5. 00-project-state.md - conflict 3 (defect-fix block; the 4a block
#    is re-inserted after the remediation narrative below).
resolve_simple(
    "harness/memory/00-project-state.md",
    """<<<<<<< HEAD
  wheel + Android green.** STAGE 4a (2026-11-30): the six home-less
  matrix lanes ported as `tests/test_backup_matrices_ported.py`
  (E1 value-poison E2E + the `merge_scrubbed_entries` marker, E2
  out-of-harness exclusion, E4 canary sabotage ×2, E5 input
  validation, E6 rsync -c, E8 hook-rejection alarm) — suite local
  **743 passed + 13 skipped** (E1/E2/E6/E8 rsync-gated skips on the
  rsync-less sandbox — skip, never fail; the 12 rsync-lane failures
  disclosed at 3c unchanged), CI **CONFIRMED — run 46442363933 on
  the 4a line, 7/7 legs success, API-verified 2026-11-30: 767
  passed + 1 skipped on ALL FOUR POSIX legs (ubuntu/macos 3.12 AND
  both python:3.8-slim legacy legs — all four run the full
  entrypoint-lane battery + the six 4a ports), 616 passed + 152
  skipped on windows, wheel + Android green.**; the per-lane
  mechanism map records all 35 lanes' homes (execution plan);
  matrices 20/23/25/19/26/9 = 122 (untouched, re-runnable through
  the STAGE-6 gate). The path there (3 remediation rounds on
=======
  wheel + Android green.** The 3c defect-fix line (two lanes added
  on the PR branch pre-merge, both POSIX + rsync-gated): CI
  CONFIRMED — run 46473525000 at the defect-fix #2 commit, 7/7 legs
  success, API-verified 2026-11-30: 763 passed + 1 skipped × 4
  POSIX legs, 616 passed + 148 skipped windows, wheel + Android
  green (the derived numbers confirmed exactly). The path there (3 remediation rounds on
>>>>>>> origin/main""",
    """  wheel + Android green.** The 3c defect-fix line (two lanes added
  on the PR branch pre-merge, both POSIX + rsync-gated): CI
  CONFIRMED — run 46473525000 at the defect-fix #2 commit, 7/7 legs
  success, API-verified 2026-11-30: 763 passed + 1 skipped × 4
  POSIX legs, 616 passed + 148 skipped windows, wheel + Android
  green (the derived numbers confirmed exactly). The path there (3 remediation rounds on""",
)

# 6. 00-project-state.md - re-insert the STAGE 4a block + uptake note
#    after the 3c remediation narrative.
resolve_simple(
    "harness/memory/00-project-state.md",
    """  isolated the container ownership guard. (The 3b closing line
  `3b3558b` run 46309043645 was 7/7 legs success, API-verified
  2026-11-29.)
  Historical confirmations: **`1f3d1cf`** (run""",
    """  isolated the container ownership guard. (The 3b closing line
  `3b3558b` run 46309043645 was 7/7 legs success, API-verified
  2026-11-29.)
  STAGE 4a (2026-11-30): the six home-less matrix lanes ported as
  `tests/test_backup_matrices_ported.py` (E1 value-poison E2E + the
  `merge_scrubbed_entries` marker, E2 out-of-harness exclusion, E4
  canary sabotage ×2, E5 input validation, E6 rsync -c, E8
  hook-rejection alarm); the per-lane mechanism map records all 35
  lanes' homes (execution plan); matrices 20/23/25/19/26/9 = 122
  (untouched, re-runnable through the STAGE-6 gate). CI on the
  pre-uptake 4a line **CONFIRMED — run 46442363933, 7/7 legs
  success, API-verified 2026-11-30: 767 passed + 1 skipped on ALL
  FOUR POSIX legs (all four run the full entrypoint-lane battery +
  the six 4a ports), 616 passed + 152 skipped on windows, wheel +
  Android green.**
  The 4a UPTAKE (2026-12-01, pre-merge on the PR branch): main
  (PR #4 merged — the two 3c defect-fix lanes `db6b308`/`cc8de16`
  and their confirmation) taken into the 4a line, which was cut
  from `f42373d` BEFORE the defect fixes; integrated numbers:
  local **761 passed + 9 skipped** on an rsync-bearing machine,
  integrity **18**, matrices **122/0** (all three re-verified at
  the uptake head); CI on the uptake line expected **769+1 × 4
  POSIX legs / 616+154 windows** (the two defect-fix lanes ride
  in; to be confirmed on this line's run).
  Historical confirmations: **`1f3d1cf`** (run""",
)

# 7. PROJECT_MEMORY.md - union of the auto-section, main's (newer)
#    records first.
p = Path("PROJECT_MEMORY.md")
text = p.read_text(encoding="utf-8")
start = text.index("<<<<<<< HEAD\n")
mid = text.index("\n=======\n", start)
end = text.index("\n>>>>>>> origin/main\n", mid)
head_side = text[start + len("<<<<<<< HEAD\n"):mid]
main_side = text[mid + len("\n=======\n"):end]
resolved = main_side.rstrip("\n") + "\n\n" + head_side.rstrip("\n") + "\n"
text = text[:start] + resolved + text[end + len("\n>>>>>>> origin/main\n"):]
p.write_text(text, encoding="utf-8")
print("resolved PROJECT_MEMORY.md (auto-section union)")

print("ALL CONFLICTS RESOLVED")
