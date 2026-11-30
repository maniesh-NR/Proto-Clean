# Session log — S8 STAGE 4b: guarded-pusher hardening + the CI-forcing decision (2026-11-30)

## Context

Owner directive (chat): "Merge PR #4 first, then let's proceed with STAGE 4b."
PR #4 (STAGE 3c) remained OPEN with `mergeStateStatus: CLEAN`, CI 7/7 green —
merging is not possible from this environment (the `gh` CLI and the merge
connector both refuse: "Merging pull requests is not allowed"); bypassing via
raw API was refused as out of bounds. The owner must click merge on the web UI
(rebase-merge recommended, to preserve the per-commit evidence chain). PR #5
(STAGE 4a + addendum) is likewise open and clean. STAGE 4b therefore landed on
the working line that already contains 3c + 4a (branch
`vibe/stage-4a-matrix-audit-b27976`, delivered as its own PR per the
stage-per-PR delivery contract).

## What landed (own commit, the ledgered 4b edit list)

1. **`_pc_recan_push_target`** (`scripts/sandbox_backup.sh`): the PUSH-TIME
   RE-CANONICALIZATION. The guard (`_pc_judge_target`) judges `$PUSH_URL` once,
   before step 1; the recan re-runs the SAME judge seam on the SAME operand at
   push time. No module change was needed — and this is the design point, not
   an omission: `judge_target`'s `_canonicalize` is the ancestor-canonicalized
   `os.path.realpath` (the deepest EXISTING chain), so re-running the seam at
   push time IS the re-canonicalization; an alias planted after the guard's
   judgment resolves at push time and refuses (exit 6).
2. **TEST-mode gate**: `[ "$TEST_MODE" = 1 ] || return 0`. In PROD the recan is
   inert — `PUSH_URL` defaults to `origin` (a github remote), the exact target
   the inverted allowlist exists to REFUSE in TEST and ALLOW in PROD; a PROD
   recan would break every production backup.
3. **Neutralize pass-through**: the recan passes `--test-neutralize=$_PC_NEUT`
   exactly like the guard. The E20/E25/E29/E31-class lanes judge
   relative/insteadOf operands through the neutralization seam — a recan that
   dropped the flag would re-refuse their operands mid-run and brick the lanes.
   Same seam, same flags, only the timing differs.
4. **THREE pinned call sites** (plan 4b (c)/A-m3): inside `_push_main` as the
   first statement (naturally pre-append — step 1 precedes 5c); the
   PRE-APPEND gate between 5b and 5c (the pinned placement: the refusal fires
   BEFORE the manifest append — nothing is recorded for the refused push);
   inside `_push_branch` as the first statement (the fail-closed backstop for
   the tighter gate→push window; covers the healed-merge retry push).
5. **The refusal path's pinned ordering**: the module's refusal surface (stdout
   of the seam, printed to stderr — it never echoes the operand) + the loud 4b
   banner → `BRANCH_PUSH="failed"` → `_alarms || true` → `exit 6`.
6. **`_alarms` MOVED UP** before the push helpers: its first use is now the
   recan's refusal path at step 1 (the old definition sat after 5c — the
   first call would have preceded it). Its body consumes only symbols already
   defined at the new position (`fetch_branch`, `_GITDIR`, `RBRANCH`, `BRANCH`,
   `FETCH_OK`) or assigned before any call (`BRANCH_PUSH`, `MAINPUSH_ALARM`).
   `MAINPUSH_ALARM=0` initialized beside `MAIN_PUSH="ok"` — the `set -u`
   early path (a step-1 or pre-append-gate refusal) reads it before 5c's
   case statement ever runs.
7. **TWO LANES** (`tests/test_backup_core.py`), per plan 4b (a)/(b):
   - `test_4b_planted_alias_push_time_recan_refuses` (POSIX): the ORDERING
     OBSERVABLE — (1) the guard's judgment verdict is consumed FIRST (the
     judge seam allows the non-existent scratch operand — the ordering
     marker); (2) the suffix symlink into the production checkout's `.git` is
     planted AT the operand AFTER judgment, verified LOUDLY (`os.lstat`
     S_ISLNK + `os.readlink` asserted; a missing anchor is an INCONCLUSIVE
     probe and FAILS the lane, never skips silently); (3) the recan is driven
     by the instrumented extraction driver (the house pattern: the functions
     extracted from the LIVE script by boundaries, `_alarms` stubbed to
     record the feed) — asserts rc 6, `verdict=refuse`, the module's
     `production checkout` refusal criterion, the banner, NO seam-anomaly
     label, and the stub trace `alarms-fed branch_push=failed` (the pinned
     ordering, proven). CONTAINMENT (b): the plant targets a SCRATCH operand
     only; the production checkout's sole contact is the read-only realpath
     resolution; the lane executes NO push — zero mutation; where the
     production anchor is ABSENT the lane takes the E30-style LOUD skip
     (counted, labeled — the E30 matrix convention: the production checkout
     is not present on this machine).
   - `test_4b_recan_call_site_positions` (Windows-runnable): the structural
     pin (the index-rescan lane's honest position-pin label — grep-based, not
     behavioral): `_alarms` before the recan, the recan before BOTH push
     helpers, the recan as each helper's first statement, the gate between
     the 5b seam check and the 5c manifest-append delegation, the TEST-mode
     gate string, and the refusal path's ordering inside the function.
8. **The CI-forcing DECISION (4b item 2): PORTED-PYTEST-ONLY** — recorded as
   decision #25 in `harness/memory/01-decisions.md`. Since 4a the ported suite
   runs the full matrix mechanism set on every CI leg of every run, closing the
   between-gate stale-lane window the deferred entry describes; the bash
   matrices stay the outside-in oracle (Arch-M5), re-runnable on rsync-bearing
   machines, retiring BY the STAGE-6 gate's finding. **Deferred finding #12 is
   fully RESOLVED** (4a landed the mechanism-audit half, 4b the decision).

## Verification (disclosed honestly)

- `bash -n scripts/sandbox_backup.sh` green after the edit.
- New lanes: 2 passed.
- Full local suite: **745 passed + 13 skipped + 12 failed** — the 12 are the
  disclosed environmental set, verified IDENTICAL pre/post change by stashing
  the 4b edits and re-running the same 12 (they fail on this sandbox with or
  without 4b: the working checkout sits on the feature branch so clones of it
  come up branchless, and the sandbox has no rsync). CI is the authoritative
  confirmation for those.
- Collection: 770 = 768 + 2. CI expected: **769+1 ×4 POSIX legs /
  617+152 windows** (the structural pin is Windows-runnable → windows +1).
- The doc-consistency lane's canonical baselines all refreshed to 745+13 in
  the SAME commit.
- Matrices untouched (122) — re-runnable through the STAGE-6 gate.

## Fix-cycle checklist (a)-(f) — same commit

(a) `harness/process/adversarial-consensus.md` — the baseline parenthetical
    (CI-EXPECTED 769 on the 4b line / 745+13 local, the +2 tallied);
(b) `harness/memory/00-project-state.md` — the Test baseline bullet + the 4b
    block;
(c) `harness/memory/02-lessons.md` — the Baseline line (4b expected, to be
    confirmed on this line's run);
(d) `harness/backups/README.md` — the 4b landing block + residual-list item 3's
    filesystem face CLOSED (the "STAGE 4b" prose commitment completed to the
    honest implemented shape: the pre-append gate fires first, the helpers
    re-check as backstop, the recan is TEST-mode-gated);
(e) the matrices untouched (4b assigns them no edit — stated, not silent);
(f) `harness/roadmap.md` (the 4b clause, NEXT → STAGE 5) +
    `harness/process/s8-execution-plan.md` (the 4b landing note + the coverage
    table's integrity cell) + this session log + `PROJECT_MEMORY.md` (4b
    `[x]`, NEXT → STAGE 5) + `harness/memory/deferred-findings.md` (#12
    RESOLVED) + decision #25 in `harness/memory/01-decisions.md`.

## NEXT

STAGE 5 (shim-or-retire, open decision 4), then the STAGE-6 closing gate.
PR #4 (STAGE 3c) and PR #5 (STAGE 4a) still need the owner's manual merge —
the environment cannot merge.

## CI REMEDIATION ROUND 1 (run 46456871451: 5/7 — windows/wheel/Android green; the FOUR POSIX legs failed ONE lane)

- `test_neutralized_includeif_materializes_rewrite` (the E31 twin)
  failed on all four POSIX legs. ROOT CAUSE (evidence-backed, not
  guessed): the lane's hazard shape is a branch-conditional
  `includeIf onbranch:sandbox/backups` include carrying a
  `url.*.pushInsteadOf` rewrite. At GUARD time (pre-worktree, HEAD on
  main) the include is INACTIVE — the guard (with the hook consuming
  the include check) correctly ALLOWS. The recan, however, runs
  INSIDE the backup worktree where the include IS ACTIVE: the
  materialized `url.*.pushInsteadOf` key becomes visible and the
  RETAINED fail-closed pushinsteadof scan (the hook neutralizes ONE
  check, not the family) refuses — the pinned refusal path fires
  (rc 6, nothing appended, nothing pushed). The recan was doing
  exactly its job: the E31 hazard (a push-time materialization
  landing the checkpoint in an unjudged target) is CLOSED by 4b —
  the lane's PRE-4b expectation (the unjudged landing) documented the
  hazard shape the recan now prevents.
- SEAM-LEVEL VERIFICATION (this rsync-less sandbox cannot run the
  lane's full flow): the judge seam on the SAME operand in the
  guard-time state (repo root, HEAD main) returns `verdict=allow`
  rc 0, and in the push-time state (worktree on `sandbox/backups`)
  returns `verdict=refuse` / `reason=pushinsteadof` rc 6 — the
  recan's full re-judgment catches strictly more than the guard by
  construction, which is the fail-closed direction.
- SCRIPT-LEVEL VERIFICATION: a self-contained reproduction (a source
  repo with `main`, the evil.inc includeIf shape, an rsync shim for
  the rsync-less sandbox) runs the REAL entrypoint end-to-end: the
  hooked run exits 6 with exactly ONE 4b banner at the pre-append
  gate, the retained pushinsteadof refusal, NOTHING appended, and
  the rewrite target stays empty; the control (hook unset) still
  refuses at the guard with the `[include` refusal.
- FIX: the E31 twin's expectation UPDATED to the post-4b reality —
  it now proves BOTH halves (the guard's blind spot — the run got
  PAST the guard, evidenced by reaching the post-guard recan call
  sites — AND the recan catching the push-time materialization with
  the unjudged-landing assert INVERTED, labeled a 4b regression if
  it ever lands). The control is unchanged. No script change, no
  module change, no matrix change — the recan behavior is CORRECT;
  only the lane's documented expectation moved.
- All other lanes green on all five test legs. CI expected on the
  next run: 769+1 ×4 POSIX / 617+152 windows.

## CI-CONFIRMATION (run 46459636835 at the remediation commit, 7/7 legs success, API-verified 2026-11-30)

- ALL FOUR POSIX legs (ubuntu/macos 3.12 AND both python:3.8-slim
  legacy legs): **769 passed + 1 skipped** — the POSIX prediction
  (769+1) CONFIRMED EXACTLY.
- windows: **617 passed + 153 skipped** — the prediction said
  617+152: off by ONE on the skip count. Derivation of the miss: at
  4a the windows pair 616+152 already counted every POSIX-gated
  skip; the 4b collection adds TWO lanes — the structural pin
  (Windows-runnable → +1 passed) and the planted-alias driver
  (@POSIX → +1 SKIPPED on windows too). 616+1=617 passed,
  152+1=153 skipped; collection 770 = 617 + 153, exact. Corrected
  in the same addendum everywhere the 617+152 hedge stood.
- wheel + Android green. The E31 twin's updated expectation is
  green on all four POSIX legs — the recan's push-time refusal of
  the materialized pushInsteadOf is CI-verified behavior now.
- The 4b stage-boundary numbers stand as CI-verified; NEXT: STAGE 5.
