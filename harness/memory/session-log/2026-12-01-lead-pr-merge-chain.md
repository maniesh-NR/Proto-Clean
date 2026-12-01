# Session 2026-12-01 — LEAD review + merge of the S8 PR chain (#4/#5/#6)

Owner chat directive (highest priority, executed before any queued
brief work): **"review and merge PRs #4, #5 and #6"** — the three
parallel-agent S8 stage deliveries (STAGE 3c / 4a / 4b).

## The review method (what "review" meant here)

Every PR head was independently re-verified on the LEAD's
rsync-bearing machine — closing the loop the rsync-less authoring
sandboxes could not (their 12 entrypoint lanes and all six matrices
were disclosed as not-runnable there, with CI as the authoritative
confirmation):

- **PR #4 (3c) head `4559795`**: suite 755+9 (the 12 entrypoint
  lanes all executed and green locally), integrity 18, matrices
  122/0, CI 7/7 (run 46474355137 — the run at the HEAD commit
  itself, not just the remediation line).
- **PR #5 (4a) head `ea0c8a4`** (pre-uptake): suite 759+9,
  integrity 16, matrices 122/0, CI 7/7 (run 46443466323).
- **PR #6 (4b) head `f5fbfc6`** (pre-uptake): suite 761+9,
  integrity 16, matrices 20/23/25/19/26 green + **v10 8 passed /
  1 FAILED** — the review finding below.

Diff review of all three: the 3c cutover ports are
behavior-preserving (recovery/migration/note/seq/streak; four
parseability branches; KEYS-and-VALUES scrub; union-prefers-OURS;
the clock seam validated, loud, append-only); the 4a ports drive
the REAL entrypoint exactly as their bash originals (honest
rsync-gating; pre-mutation anchor asserts; the E8 hook-rejection
streak half); the 4b recan is TEST-mode-gated with the three
pinned call sites and the refusal ordering pinned by the
planted-alias driver.

## The stacking problem and the uptake merges

The 4a/4b branches were cut from `f42373d` — BEFORE the two 3c
defect fixes (`db6b308` PC_MODULE absolute resolution, `cc8de16`
`_alarms` returns-1) landed on PR #4's branch. Naive merges would
have conflicted in the docs and, worse, silently dropped the
defect fixes from the 4b line's moved `_alarms`. Resolution, all
on the PR branches pre-merge (the house pattern):

1. **PR #4 merged first** (`e4e7653`, merge commit, evidence chain
   preserved). Local main reset; verified.
2. **4a UPTAKE (`6ad232a`)**: main taken into the 4a line; the
   script and integrity tests took main's side cleanly (4a never
   touched them); the four canonical doc baselines reconciled to
   the integrated numbers (local 761+9, integrity 18, CI expected
   769+1 ×4 POSIX / 616+154 windows). Battery at the uptake head:
   suite 761+9, integrity 18, matrices 122/0. CI: run 46588494107,
   7/7 — **769+1 ×4 POSIX, 616+154 windows, both predictions
   exact**. Addendum `30a845d` (run 46589332729, 7/7). **PR #5
   merged** (`83ec1d1`).
3. **4b UPTAKE (`8af2573`)**: the critical semantic merge — the 4b
   MOVE of `_alarms` combined with main's cc8de16 FIX: the old
   position deleted (the move stands), the moved copy's anomaly
   path re-applied to the echo + return 1 form, `local` list
   drops the unused `_flagged`, comment documents the RETURN
   semantics with the uptake provenance; `bash -n` green; exactly
   one `_alarms` definition; the alarm-seam exit-7 regression lane
   now pins the MOVED, FIXED copy.

## The review finding: the v10 E31 matrix lane (remediation `21d8dcc`)

The LEAD's local matrix re-run (which the 4b authoring sandbox
could not do) found **the v10 E31 mechanism-demo lane broken by
4b**: it still expected the PRE-4b behavior — the checkpoint
landing in the unjudged rewrite target (the executed proof that
the guard's include refusal is load-bearing) — but 4b's push-time
recan correctly REFUSES the includeIf-materialized pushInsteadOf
(rc 6, `reason=pushinsteadof`, the STAGE-4B banner, nothing
appended, nothing pushed). Observed: v10 8 passed / 1 failed. The
4b landing's "(e) the matrices UNTOUCHED — 4b assigns them no
edit" claim was WRONG for this lane; corrected in the
execution-plan note and stated in the remediation commit. The fix
mirrors the pytest twin's `26f965d` update: the demo now asserts
the guard's blind spot passed (the NEUTRALIZED CHECK marker
consumed) + the recan's retained-scan refusal + the inverted
landing assert (a landing is labeled a 4b regression); the
compound check preserves the lane's single slot — v10 stays 9,
matrices stay 122. v10 re-run green 9/9.

## The 4b closing line and PR #6 merge

Battery at `21d8dcc`: suite **763+9**, integrity **18**, matrices
**122/0** (v10 9/9). CI run 46593142995: 7/7 — **771+1 ×4 POSIX,
617+155 windows, both predictions exact**; the macOS leg's first
attempt hit the DOCUMENTED bond-desktop byte-blob runner-variance
flake (eb459b1/44536786320 class, NOT a 4b surface) and was
recovered by the failed-job API re-run per the documented pattern
(disclosed in the addendum `fdb2ee4`; its own run 46596814669,
7/7). **PR #6 merged** (`fbb290e`).

## Merged main verification (the closing battery)

At `fbb290e`: suite **763 passed + 9 skipped** (the environment
needed the documented post-recycle reinstalls: dnslib, aioquic,
qrcode, pillow, segno, zxing-cpp — all QR/interop deps, unrelated
to the port surface), integrity **18**, matrices **122/0**. The
three main merge commits each CI-verified 7/7 (runs 46585257172 /
46590625153 / 46610104339).

## Process notes (disclosed)

- The first 4a-uptake merge resolution (discarded, never pushed)
  placed the adversarial-consensus parenthetical's baseline pair
  outside the doc-consistency lane's 250-char window — caught by
  the pre-push battery; the committed resolution shortens the
  parenthetical. Lesson: when reconciling canonical baselines in a
  merge, run the doc-consistency lane against the RESOLVED tree
  before committing.
- The entrypoint lanes' clones require the source checkout to sit
  on a local `main` branch (the ci.yml attach step handles this on
  PR events; locally, `git checkout -B main <sha>` before any
  battery — a detached or feature-branch checkout reproduces the
  branchless-clone failure class, which is environmental, not a
  code defect).
- Verification-order discipline held: the 4a-uptake merge commit
  phrased its verification as a pre-push execution with actuals
  recorded in the addendum (no pre-recorded results).

## Decisions + state

- Decision **#26** recorded (the owner directive + the merge
  dispositions). Decision #25 (PORTED-PYTEST-ONLY) landed with 4b.
- 00-project-state header: the merge-chain block; NEXT → STAGE 5.
- PROJECT_MEMORY §2 already carries 3c/4a/4b [x] + NEXT · STAGE 5
  (rode in with the merges); the auto-section refreshed.

## NEXT

STAGE 5 (shim-or-retire — open decision 4), then the STAGE-6
closing gate (adversarial-consensus 3-role; the parity-oracle
question is decided there). The daily 20:00 UTC cron chain's brief
is refreshed to this state by this session.

## Cron chain

The daily 20:00 UTC chain (owner standing directive, decision #24):
555022 (deleted by the prior session) → 555461 (deleted by this
session AFTER its replacement existed) → **557615** (created
2026-12-01, same name/schedule `0 0 20 * * ?`/tz UTC/priority 10,
brief updated to the post-merge state: baselines 763+9 / 18 /
122-0, the post-recycle dep-reinstall list, the
local-main-materialization and doc-window lessons, NEXT = STAGE 5
shim-or-retire with the PR-based delivery contract, then the
STAGE-6 closing gate as its own session).
