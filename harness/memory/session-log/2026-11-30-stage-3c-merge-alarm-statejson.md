# Session 2026-11-30 — S8 STAGE 3c: merge/alarm/state.json cutover (decision #24 execution chain)

## Context

Executed **STAGE 3c — MERGE/ALARM/STATE.JSON CUTOVER** per
`harness/process/s8-execution-plan.md` (the combined 3c surface:
the three Python heredocs + the 52-line `_alarms` body + the
clock seam), in its OWN commit, continuing the decision-#24 port
chain (3a → 3b → **3c** → 4a → 4b → 5 → the STAGE-6 closing gate).

Delivery note: this session ran OUTSIDE the project's original
sandbox, driven through a pull-request delivery contract (the
stage lands as a PR branch — the first PR-based stage delivery in
the chain; the branch-record convention is otherwise unchanged).

## Session-start ritual

- Repo state: HEAD `c8064a1` cloned fresh from origin/main; working
  tree clean. `update_memory.py` runnable (the post-commit hook is
  LOCAL-ONLY in this sandbox — it is not cloned; noted below).
- Baseline re-verified BEFORE any edit: full suite → **740 passed +
  9 skipped + 12 failed** — all 12 failures are the rsync-dependent
  entrypoint lanes (see the environment disclosure); identical to
  the pre-change set throughout the session (no new failure at any
  step).

## ENVIRONMENT DISCLOSURE (the verification boundary, stated honestly)

- This sandbox has **no `rsync` binary** and its installation is
  blocked by the sandbox policy. The backup entrypoint's harness
  refresh (step 5, sandbox_backup.sh rsync line) and the scripts
  snapshot use rsync, so EVERY entrypoint-driven lane — 7 battery
  lanes + 5 integrity/machine lanes — and ALL SIX matrices cannot
  execute in this environment (rc 127 `rsync: command not found`).
- No substitute was provided and no sandbox restriction was
  circumvented: a local-copy stand-in was considered and DISCARDED
  (the name-based policy is respected; masking the name would be
  evasion).
- Consequence, stated honestly: the local stage-boundary
  verification covers the pure/module subset (741 passed + 9
  skipped — the +1 is the E34 twin) + `bash -n` syntax checks +
  direct CLI smokes of the four new subcommands; the
  **CI legs (which have rsync) are the authoritative full-suite
  confirmation** for the 12 env-limited lanes, and the six
  matrices are NOT re-run in this environment (they stay
  re-runnable and green on any rsync-bearing machine; the only
  matrix edit is v10 E34's TS-pin retirement, which the E34 pytest
  twin exercises through the same seam mechanism).
- The 20:00 UTC session chain and the production backup push are
  tied to the project's original sandbox (`/home/z/...`); this
  session cannot run the production entrypoint (the default REPO
  path does not exist here, and production is opt-in). The
  manifest-continuity ledger is unchanged by this session; the
  stage's backup rule is discharged by the PR branch push itself
  (the work is NOT unpushed).

## The stage work

1. **The module 3c surface** (`scripts/backup_core.py`):
   - `state_inventory(...)` — heredoc 1 verbatim (the credential-WORD
     + credential-SHAPE filename filters, the COUNTS as the audit
     trail, sort_keys=True, atomic write, trailing newline).
   - `append_manifest(...)` — heredoc 2 verbatim: the working-copy
     parse, the git-history recovery walk (last 15 commits of the
     manifest path, newest first, never a silent reset), the schema
     migration KEEPING prior entries, the idempotent note
     normalization (G1-iter4-i2 Steward minor #2), the seq
     derivation, the entry provenance fields
     (`manifest_recovered_from` / `manifest_reset`), the atomic
     write, the main-push-failure streak + the `MAIN-PUSH-ALARM:`
     token line.
   - `merge_union(...)` — heredoc 3 verbatim: `_manifest_at` (the
     schema-2 + backups-list validation), the four parseability
     branches (both-None reset / ours-None / theirs-None / the
     union), the `_scrub` recursion over VALUES AND KEYS
     (G1-iter4-i2 RT minor #1), the REMOTE-first iteration so a
     same-triple collision keeps the LOCAL entry (v10 E34's
     mechanism), the audited `merge_triple_conflicts` +
     `merge_scrubbed_entries` markers + their stderr lines, the
     atomic write, the `== manifest divergence-merged:` line.
   - `alarms_check(...)` / `alarm_raise(...)` — the `_alarms`
     semantics split: the streak arithmetic (fetch ok + ahead>0 → +1;
     fetch ok + not ahead → reset; fetch failed + this run's push
     failed → +1 (G1-iter4 RT major #3); fetch failed + push ok →
     unchanged), the atomic failcount write, and the EXACT banner
     texts; `AlarmsResult.flagged` is the return verdict.
   - The CLOCK SEAM (the module contract's third injectable):
     `utc_now()` (UTC ISO-8601, the `date -u` spelling) +
     `--test-clock=<iso>` — validated against the ISO-8601 spelling
     (a bad spelling refuses; a vacuous probe is worse than none),
     honored ONLY by `manifest-append`, refused for other
     subcommands, printed LOUDLY (stderr notice + a `clock=` stdout
     line).
   - CLI subcommands on the SAME key=value line protocol:
     `state-inventory`, `manifest-append` (stdout:
     `== manifest entry #N: msg` + the MAIN-PUSH-ALARM token line +
     `entry=`/`streak=`/`main_alarm=`), `manifest-union` (stdout:
     the divergence-merged line + `union_entries=`/`union_conflicts=`/
     `union_scrubbed=`), `alarms-check` (stderr banners via
     `alarm_raise`; stdout `count=`/`branch_alarm=`/`main_alarm=`/
     `flagged=`). Failures exit 6 (the bash maps the union's to the
     UNCHANGED exit-8 abort path).
2. **The bash delegation** (`scripts/sandbox_backup.sh`):
   - `PC_TEST_CLOCK` shim (mirror of the PC_TEST_NEUTRALIZE block):
     TEST-mode-only, refused in PROD, translated to `--test-clock`.
   - Heredoc 1 (state.json) DELETED → the `state-inventory` seam
     call, fail-closed (`_pc_seam_anomaly`).
   - Heredoc 2 (manifest append) DELETED → the `manifest-append`
     seam call (with `--test-clock` when pinned); the
     `.manifest-out` temp file is gone (the output is captured
     directly); the MAIN-PUSH-ALARM detection keeps its message
     token.
   - `_alarms` body DELETED (52 lines) → fact-gathering through the
     `_git` wrapper (fetch ok / prev count / ahead) + the
     `alarms-check` seam call; the function returns the module's
     `flagged=` verdict; a seam anomaly fails LOUD and FLAGGED (the
     fail-safe direction — documented in the function).
   - Heredoc 3 (divergence union) DELETED → the `manifest-union`
     seam call inside the UNCHANGED `if !` abort structure (merge
     --abort, the loud label, `_alarms`, exit 8).
   - `grep "<<'PY'"` on the script = **0** — no dual
     implementations.
3. **v10 E34's TS pin retired into the module seam**
   (`harness/backups/matrices/verify_backup_v10.sh`): the bash TS
   patcher (the `TS="$(date -u ...)"` string patch + the
   patched-e34.sh copy) is DELETED; the lane copies the REAL
   entrypoint + module into the UNCHANGED DEPTH-MIRRORED probe dir
   and pins the clock via `PC_TEST_CLOCK=2077-01-01T00:00:00Z` on
   all three runs — the same-triple mechanism through the seam, no
   source patching. Lane count unchanged (the coverage table's
   122 preserved).
4. **The battery +1** (`tests/test_backup_core.py`):
   `test_e34_twin_merge_union_prefers_ours` — the coverage table's
   After-3c cell (staged since the After-3a cell, S8-PG1-iter3
   Arch-m3): builds a scratch repo with a same-triple divergence
   (different git_head), drives `manifest-union` through the real
   CLI delivery path, asserts union-prefers-OURS
   (`merge_triple_conflicts == 1`, the LOCAL entry's git_head wins,
   the remote variant absent from the collided triple), the
   KEYS-and-VALUES scrub (a token-shaped VALUE and a token-shaped
   KEY in a non-colliding theirs entry both redacted;
   `merge_scrubbed_entries == 1`), and the CLOCK SEAM on the append
   path (the pinned timestamp lands in the entry; the unpinned
   append carries no 2077 stamp; a bad spelling refuses exit 6).
   Windows-runnable (no bash).

## Verification (the boundary, exactly as run)

- `bash -n scripts/sandbox_backup.sh` → OK (after every edit).
- Module smokes: `utc_now`, `_CLOCK_RE`, `alarms_check` (reset /
  double-failure escalation), `alarm_raise` (the banners + the
  flagged verdict).
- Full suite (local, rsync-limited): **741 passed + 9 skipped**
  (740 baseline + the twin), the SAME 12 env-limited failures —
  no new failure. The battery alone: 18 passed (25 total, 7
  env-limited).
- The doc-consistency integrity lane (canonical baselines) passes
  with the refreshed 753+9 triple (process doc / state file /
  lessons).
- NOT runnable here (disclosed): the 12 rsync-dependent lanes, the
  six matrices, any production backup. CI on the PR branch is the
  authoritative full-suite confirmation; the expected numbers:
  ~762 × 4 POSIX legs / ~619+142 windows (the twin is
  Windows-runnable), wheel + Android green.

## Docs refreshed in the SAME commit (fix-cycle checklist)

(a) the process-doc baseline parenthetical (762/753+9, provenance
+the 3c twin); (b) `00-project-state.md` header (the 3c block) +
Test baseline bullet (753+9, battery 25, matrices 122/0, CI
to-be-confirmed); (c) `02-lessons.md` baseline line; (d) the
backups README (the 3c landing block beside the 3a/3b ones); (e)
the matrices are NOT re-runnable in this environment — disclosed
above and in the roadmap/plan landing notes (they stay green on
rsync-bearing machines; CI covers the suite); (f) the roadmap 3c
clause + the execution-plan landing note + the coverage table's
After-3c actuals + this log + PROJECT_MEMORY (§2 NEXT → STAGE 4a,
§3 contracts).

## NEXT

STAGE 4a (matrix conversion + the per-lane MECHANISM audit,
deferred #12), then 4b (the guarded-pusher hardening + the
planted-alias lane + the CI-forcing decision), 5 (shim-or-retire),
and the STAGE-6 closing gate. The daily 20:00 UTC session chain
re-creation remains tied to the project's original sandbox.

## CI CONFIRMATION (follow-up commits on the PR branch, same session)

The 3c stage line needed THREE remediation rounds on the PR branch
(`1739b4f` stage -> `942ce52` -> `3958b8e` -> `3f1035a`), all
own-commit, all disclosed:

- **Run 46425118036 (5/7)** — the repo's FIRST pull_request-event CI
  run (the PR-based delivery contract's debut): (a) the hermetic
  lanes' `git clone` of the DETACHED PR checkout produced branchless
  clones — "fatal: invalid reference: main" at the script's
  first-run branch creation, exactly the 12-lane set that was
  rsync-blocked locally (failure point BEFORE any 3c seam call — not
  a delegation defect); (b) windows failed ONLY the NEW e34 twin — a
  REAL 3c Windows port defect the twin existed to catch:
  `os.path.join` backslashes vs git's '/'-separated `rev:path`
  grammar (`git show HEAD:harness\backups\manifest.json` matches no
  tree entry) bricked BOTH union sides -> the reset path. Fixes:
  ci.yml checkout step materializing main; forward-slash literals +
  `os.sep -> "/"` normalization in the module's git-consuming
  helpers (`_manifest_at`, `_manifest_from_history`).
- **Run 46427466195 (5/7; windows + wheel + Android GREEN)** — the
  POSIX lanes got past branch creation on the VM legs and hit a
  SECOND real 3c defect: the alarms-check seam parse used BARE
  `case` patterns (`flagged=0)`), which match the WHOLE captured
  string, while the module's stdout is four `key=value` lines —
  every healthy check was misrouted to the fail-closed seam anomaly
  (exit 6). The legacy container legs stayed at "invalid reference:
  main" — the round-1 step's `git branch main` was swallowed by the
  container's git ownership guard. Fixes: wildcard-anchored parse
  (`*flagged=0` / `*flagged=1`, the 3a precedent); the step now
  ATTACHES HEAD (`git checkout -q -B main`) so clones see the
  push-run ref shape regardless of git version.
- **Run 46429511958 (5/7; ubuntu/macos/windows/wheel/Android
  GREEN)** — the container legs failed in the checkout step itself:
  "detected dubious ownership" (the workspace mount's UID vs the
  container process). Fix: `git config --global --add safe.directory
  "$GITHUB_WORKSPACE"` before the attach; the step no longer swallows
  failures.
- **Run 46430463337 — 7/7 legs success, API-verified: 761 passed +
  1 skipped × 4 POSIX legs (both legacy 3.8 legs run the FULL 761),
  616 passed + 146 skipped windows, wheel + Android green.** All
  expectations met; the doc hedges replaced with these actuals
  (state file, lessons, process-doc parenthetical, plan landing note
  + coverage table, PROJECT_MEMORY).

LESSON (new, for the next stage): the PR-event checkout is a
DIFFERENT environment from the push-event checkout (detached HEAD,
container UID mapping) — the hermetic lanes' assumptions were
push-run-shaped; any future lane that clones the checkout inherits
the ci.yml attach step, which now runs in both test jobs.
