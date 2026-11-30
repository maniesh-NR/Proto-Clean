# Session 2026-11-30 — S8 STAGE 4a: matrix conversion + per-lane mechanism audit (deferred #12)

## Context

Executed **STAGE 4a — MATRIX CONVERSION + PER-LANE MECHANISM
AUDIT** per `harness/process/s8-execution-plan.md`, in its OWN
commit, continuing the decision-#24 port chain (3a → 3b → 3c →
**4a** → 4b → 5 → the STAGE-6 closing gate). Delivered on the same
pull-request branch as the 3c stage (PR #4) while main carries the
identical content — the 4a work tree sits exactly on the PR head
`f42373d`, so a rebase onto post-merge main is content-null.

## Session-start ritual

- Repo state: branch `vibe/stage-4a-matrix-audit-b27976` at `f42373d`
  (the 3c CI-confirmation addendum), working tree clean.
- PR #4 merge request from the owner: the execution environment
  refuses merges BOTH via the `gh` CLI ("Merging pull requests via
  CLI is not allowed") AND via the GitHub App connector ("Merging
  pull requests is not allowed") — surfaced to the owner, not
  bypassed; the owner merges on the web UI. STAGE 4a proceeded on
  the identical-content branch per the owner's instruction.

## What 4a did

1. **Full per-lane audit of all 122 matrix checks (E1–E35)** against
   the live pytest suite. 29 of 35 lanes already have mechanism-
   proving homes (the guard-spellings lane alone carries the E9/
   E14/E19/E23/E24/E26/E28 spelling families, the physical
   production compares, the insteadOf/pushInsteadOf/includeIf
   refusals, the git-dir identity, the fetch-side divergence, the
   symlinked-.git, the relative refusals; the E2E union cycles at
   `union_scrubs_dict_keys` + the E34 twin; the hygiene lane's
   refusal-surface + zero-trace asserts; the refusal-echo lane;
   the index-rescan position pin; the E11b twin; the redact units).
2. **The six home-less lanes ported** as
   `tests/test_backup_matrices_ported.py`, each driving the REAL
   entrypoint exactly as its bash original does (same lane shape,
   same scratch clone + bare + sandbox-home layout, runtime-built
   tokens):
   - **E1** (5 checks): the poisoned remote manifest VALUE through a
     full divergence reconcile — run1→bare1, run2→bare2 (divergence
     created), machine B pushes a manifest entry whose MESSAGE is
     credential-shaped, machine A reconciles rc 0; the pushed
     manifest carries NO token, the `[REDACTED]` marker, and the
     `merge_scrubbed_entries` audit marker; the next run appends
     cleanly (no exit-8 brick). The KEY-shaped variant of the same
     cycle already lives at `union_scrubs_dict_keys` — the map
     records both.
   - **E2** (3): a remote-only file OUTSIDE `harness/` planted at
     the branch root of the remote's sandbox/backups never enters
     the merged tree; the token is reachable nowhere on the pushed
     branch.
   - **E4** (2): both canary-sabotage shapes (gho_ pattern
     re-spelled; -rEn flags drifted) exit 5 with the self-test
     abort, from a probe directory that DEPTH-MIRRORS the repo
     layout (the RT-i4-C1/A-C1 rule: flat probe layouts derive the
     operand parent as the location identity and the guard refuses
     the lane's own operands rc 6 ≠ 5). Mutation anchors asserted
     present pre-mutation (a vacuous lane is a failed lane).
   - **E5** (2): bare repo → exit 2 "working-tree"; unborn HEAD →
     exit 2 "no HEAD commit".
   - **E6** (1): a same-size roadmap glyph flip lands in the SAME
     run's checkpoint (the refresh is checksum-based).
   - **E8** (2): a rejecting pre-receive hook — fetch OK, push
     rejected — records rc 0 on run 1 and alarms exit 7 + the
     banner on run 2 (the OTHER half of the streak semantics; the
     fetch-FAILED half already has
     `test_backup_script_alarm_survives_unreachable_remote`).
3. **Gating honesty**: E1/E2/E6/E8 drive the entrypoint through its
   rsync step → `skipif rsync absent` (skip, never fail — the CI
   POSIX legs ship rsync). E4's self-test (L584) and E5's
   validation (L415) fire BEFORE the script's rsync step (L792) →
   no gate; they run anywhere bash runs.
4. **The bash matrices untouched** — the per-lane map is the count
   map; the matrices stay re-runnable and green through the STAGE-6
   closing gate (Arch-M5 unchanged). Only v5's header comment
   gained the 4a disclosure pointer.

## Verification

- Local (rsync-less sandbox): `pytest tests/test_backup_matrices_ported.py`
  = 2 passed (E4, E5) + 4 skipped (E1, E2, E6, E8, rsync-gated);
  full suite = **743 passed + 13 skipped + 12 failed — the 12 are
  EXACTLY the rsync-dependent entrypoint lanes disclosed at 3c
  (rc 127, identical set pre- and post-change)**; collection 768 =
  762 + 6.
- `bash -n` on the touched matrix script: green.
- CI expectation for the 4a line: **767 passed + 1 skipped ×4 POSIX
  legs / 616 passed + 152 skipped windows** (all six new lanes run
  on the POSIX legs; the file is POSIX-marked so windows adds 6
  skips). To be confirmed on this line's CI run.

## Lessons

- **Pre-rsync vs post-rsync is the runnable/skip boundary** in an
  rsync-less sandbox: two of the six "blocked" lanes were actually
  runnable all along — the 3c disclosure's "the matrices are not
  re-runnable" was true at matrix granularity (every matrix lane
  file drives rsync in its clean controls) but not at lane
  granularity (E4/E5 exit before L792). Gate per-lane, not per-file.
- **Loop-compressed check counts**: textual `ok` counts in a bash
  matrix undercount lanes whose asserts sit in for-loops (E9/E14/
  E19/E23/E24/E28); the per-lane map records EXECUTED counts
  (loop bodies × target count), verified against the per-matrix
  totals 20/23/25/19/26/9 = 122.

## NEXT

STAGE 4b (own commit): the push-time target re-canonicalization +
the LEDGERED planted-alias lane (ordering observable, containment
discipline, mid-run exit-6 semantics) + the CI-forcing decision.

## CI CONFIRMATION (docs-only addendum, same pattern as the 3c addendum)

Run **46442363933** on the 4a line (`9d104a9`, pull_request event,
PR #5): **7/7 legs success, API-verified 2026-11-30** —

- ubuntu 3.12: **767 passed + 1 skipped**
- macos 3.12: **767 passed + 1 skipped**
- legacy python:3.8-slim (PySide2-Qt5): **767 passed + 1 skipped**
- legacy python:3.8-slim (PySide6-6.2): **767 passed + 1 skipped**
- windows 3.12: **616 passed + 152 skipped**
- Build wheel: pass. Android compile check: pass.

The 4a prediction (767+1 ×4 POSIX / 616+152 windows) is CONFIRMED
EXACTLY — every leg's actual matches the derivation (761 CI + 6
ports on the POSIX legs; 146+6 windows skips). The rsync-gated
lanes (E1/E2/E6/E8) executed on all five test legs — the four
no-longer-skipped entrypoint-lane twins ran the REAL entrypoint
end-to-end on CI, closing the loop the local sandbox could not.
The hedges are converted to the actuals everywhere they were
written (checklist (a) adversarial-consensus, (b) 00-project-state,
(c) 02-lessons, (f) plan landing note + coverage cell, roadmap,
PROJECT_MEMORY).
