# Session 2026-11-30 — S8 STAGE 3b: the inversion + lane conversion (decision #24 execution chain)

## Context

The daily 20:00 UTC session chain (decision #24 resumed it) picked up
from the completed STAGE-3a boundary (`3238733` HEAD == origin/main,
CI 7/7 confirmed on the closing line). This session executed **STAGE
3b — THE INVERSION + LANE CONVERSION** per
`harness/process/s8-execution-plan.md` (the ledgered 3b edit list
(a)–(e) + exit-criterion items 4/6/7), in its OWN commit.

## Session-start ritual

- Repo state: HEAD `3238733` == origin/main; the working tree carried
  mode-bit noise only (100644→100755 across ~104 files, 0 content
  diffs — the documented sandbox-restore artifact; restored from the
  index before any edit). `update_memory.py` run (the rolling
  3-commit stat refresh rides with the stage commit).
- Baseline re-verified GREEN BEFORE any edit: full suite → **747
  passed + 9 skipped** (103.40 s); integrity 16; ALL SIX matrices →
  20/22/25/19/26/9 = **121 checks, 0 failed** (serial per the
  hermeticity caveat — the global backup lock).

## The stage work (LEAD-executed precision edits; verification by run)

1. **The module inversion** (`scripts/backup_core.py`): `_judge_one`
   re-ordered to the RETAINED-then-ALLOWLIST shape — (1) the
   pushInsteadOf key refusal and (2) the include/includeIf content
   refusal RETAINED verbatim (they SURVIVE the inversion per the
   disposition table); (3) THE ALLOWLIST TYPE CHECK: `://` or `::`
   in the target → refuse `url-target` (the direction word rides the
   message per the token rule; the operand is NEVER echoed), with
   the prod-under-`file://` token check before the URL refusal (the
   v7-E15/machine-L962/lane-token rule); (4) the RELATIVE refusal
   RETAINED with its neutralization seam (`PC_TEST_NEUTRALIZE=
   relative` — the E20/E29 demos ride it; the RELATIVE token
   preserved by fiat; neutralized, the push executes from the
   worktree base — the unjudged-base demo semantics); (5) containment
   literal + canonicalized (unchanged messages) **+ the device/inode
   bind-mount containment** (exit-criterion item 4 DECIDED at 3b:
   IMPLEMENTED — `_identity_inode_set` (the identity's directory
   inodes; the `.git` subtree not descended — a push target without
   HEAD/refs fails cleanly before any write; the `.git` ROOT's
   identity IS collected) + `_inode_alias` (the operand's canonical
   ancestor chain compared FROM its divergence from the identity's
   chain against the inode set; the common prefix skipped —
   legitimate siblings stay legal; non-existent suffix components
   skip). `_norm_url` and the host rules DELETED (subsumed by the
   type check). Walk cost measured: ~7.6 ms per judge call.
2. **The `_git` wrapper** (edit (e), exit-criterion item 7):
   defined after the TEST-mode determination; `protocol.allow=never`
   (git's default for every protocol not explicitly configured —
   http, https, git, ssh, ftp, ftps, every helper spelling, present
   and future) + the explicit per-protocol lines (belt-and-braces
   against a future git changing the default's semantics) +
   `protocol.file.allow=always` (the legitimate local pushes; a
   plain-path push uses the local transport, which consults no
   protocol policy). **46 command lines rewired** (`git` → `_git`),
   matched by exact command-line content (comments, echo texts, the
   Python heredocs and the wrapper def untouched — audited by scan).
   PROD mode passes git through untouched.
3. **The REPO file:// change** (edit (c), exit-criterion item 6): the
   `REPO="${REPO#file://}"` strip (accepted since G1-iter3 major #1)
   is GONE; a `file://` REPO spelling refuses in TEST mode,
   prod-under-file:// keeping the `production checkout` message (the
   surviving lane asserted it UNEDITED).
4. **The QUARTET conversion** (edit (a)): v5 E3 + v9 E28 loopback
   re-target the refusal surface in place (v5 counts unchanged);
   machine-r2 (test_harness_integrity.py) converted to a
   refusal-expectation lane (rc 6; the redaction-label witness
   re-homes — see 6); **v6 E11 → TWO local lanes BOTH inside v6**
   (E11a the hostile-trace success lane — the v7-E17/machine-r3
   shape; E11b the hook-rejection failure lane — the v5-E8 shape
   whose pre-receive hook echoes a runtime-assembled fake token
   matching the sed pattern; the `credentials redacted` label must
   print and the sentinel must be ABSENT): v6 22 → 23, total 121 →
   **122**.
5. **The parity lanes + unit pins** (edit (d)): the bash env-scrub
   case-list extracted from the LIVE script and compared against
   `sanitize_env`'s drop predicate on a comprehensive corpus;
   BOTH push helpers' sed programs extracted (asserted identical —
   the both-copies rule), the three redaction rules behavior-compared
   against `redact` (the indent-only rule structural).
6. **The battery** (`tests/test_backup_core.py` 19 → 24): + the two
   parity lanes, the `_git`-wrapper sabotage lane (control: the
   rewritten push aborts `transport 'http' not allowed`; sabotage:
   the flag-stripped depth-mirrored probe copy attempts the
   connection — the flags proven LOAD-BEARING), the device/inode
   containment lane (judges INSIDE the private mount namespace
   against a SYNTHETIC identity — zero production contact; skips
   LOUDLY where `unshare -rm mount --bind` is unavailable), the E11b
   pytest twin (the machine suite's r2 redaction-label witness's
   re-home), the file-token unit; converted in place: the 3a family
   units → the inverted semantics (URLs refuse `url-target`; the
   loopback exempt lane flips to refuse; the relative shapes pinned;
   the fetch-view direction label pinned); `_norm_url`'s unit
   retired with the normalizer. The structural position pins
   (test_backup_script_index_rescan_positions) re-pointed at the
   wrapped spelling (the substring assert for `git grep --cached`
   still matches `_git grep --cached`).
7. **v7 E18's instrumentation anchor** updated to the wrapped
   spelling (the plant anchors on `  _git add -A harness` — the
   ledgered rewiring moved the anchored line; the assertions
   unchanged).

## Stage-boundary verification (GREEN)

- Full suite: **752 passed + 9 skipped** (728 + 24; 108.15 s).
- Integrity suite: 16.
- ALL SIX matrices re-run in full: v5 20 · v6 **23** · v7 25 · v8 19
  · v9 26 · v10 9 = **122 checks, 0 failed** — the post-3b
  arithmetic EXACTLY per the coverage table (121 → 122 via the E11
  two-lane re-homing inside v6; the quartet's other three lanes
  converted in place).
- The message-token rule verified by the unedited asserts passing:
  tests L989 (RELATIVE), L1153 (fetch), L1189 (push), v8 E20, v9
  E29, v10 E32 (fetch), v7 E15 + machine-L962 (production checkout
  incl. the file:// spellings).

## Incidents / remediations (disclosed, append-only)

- The MultiEdit that deleted `_norm_url` consumed the
  `_strip_one_trailing_slash` def line in the same atomic edit; the
  orphaned body broke the module — caught by the immediate import
  smoke test, restored in the next edit before any test run.
- The full-suite run FAILED once mid-stage:
  `test_backup_script_index_rescan_positions` (the structural
  position pin matching the exact `git add ...` spellings) and v7
  E18 (the instrumented copy anchoring its plant insertion on
  `  git add -A harness`) — BOTH are the ledgered rewiring's own
  blast radius (the anchored TEXT moved, not the pinned behavior);
  the pins re-pointed at the wrapped spelling, the suite re-run
  green. No semantic assert was touched.
- The sed-rule extraction in the redaction parity lane first matched
  the `s` of "sed" (delimiter `e`) — caught by the lane's own
  4-rule shape assert, fixed by extracting the quoted program first.

## The bind-mount REALITY decision (exit-criterion item 4)

DECIDED: **device/inode-identity containment is IMPLEMENTED, not
residual-listed.** Recorded in the inversion evaluation (the LANDING
section, mechanics + the honest boundary + the REPO-face staging)
and the backups README (the Test-isolation bullet + the 3b note).
The lane proves the mechanism against a synthetic identity inside
the private mount namespace — zero production contact.

## Next

STAGE 3c — merge/alarm/state.json cutover (own commit; the E34 twin
lands with it; the heredocs DELETE). No outcome pre-recorded. The
daily session chain re-creates itself at session end per the owner's
standing directive.


## CI verification + cross-platform remediation (post-push)

The stage commit `3e8e938` (run 46308017439): FIVE legs failed on
ONE assert — `test_harness_doc_references_resolve` (the
doc-consistency integrity lane): the fix-cycle checklist item (a)
doc (the process-doc baseline parenthetical,
adversarial-consensus.md) still carried the 3a numbers (747+9 / 756)
while the state Test-baseline bullet and the lessons line carried
the 3b numbers (752+9 / 761). The exact stale-baseline-across-
living-docs class the checklist exists to prevent; the miss was the
stage commit's own (items (b)(c) refreshed, (a) skipped). Remediated
in `5955480` (docs-only, append-only).

The remediation line `5955480` (run on `3b3558b`'s predecessor...
the second run): 6/7 legs green — the windows leg failed on ONE
test-side platform assumption in the NEW battery:
`test_judge_target_file_url_prod_token_preserved` constructs
`file://` + prod with the REAL identity — on windows-latest that is
`D:\a\...`, a spelling whose path-part has no leading slash, so
the module's POSIX-shaped prod-token check correctly falls through
to the URL refusal while the assert expected prod-path. NOT a
module defect (any file:// spelling refuses on both platforms; on
POSIX the prod path-part keeps the token, verified by the lane on
every POSIX leg). The honest fix: the POSIX mark per the plan's
platform section and the 3a remediation precedent (the lane judges
the REAL identity with a spelling class the POSIX-only bash
entrypoint would ever see). Landed in `3b3558b` (test-only).

## CI CONFIRMED GREEN — the 3b closing line

`3b3558b` (run 46309043645): **all 7 legs success** — ubuntu 3.12,
macos 3.12, windows 3.12, BOTH legacy 3.8 legs, wheel, Android
(API-verified). The STAGE-3b stage boundary is COMPLETE: local
suite 752+9, integrity 16, matrices 122/0, CI 7/7 on the closing
line. The cleanroom was re-reconciled after the closing push and
the guarded backup verified the manifest entry.

## Session disposition

The two CI rounds consumed the session's remaining execution
window; STAGE 3c (the merge/alarm/state.json cutover — the largest
remaining stage, with the heredoc deletion and the E34 twin) was
NOT started: the plan's rule — stop at a clean stage boundary,
never mid-stage — governs. The chain re-creates itself for the
next session with 3c as the next item.


## Session-chain bookkeeping

The daily 20:00 UTC cron chain re-created at session close per the
owner's standing directive: replacement job **555461** (same name,
cron '0 0 20 * * ?', tz UTC, priority 10, brief updated to the 3b
outcome — 3a+3b landed, CI 7/7 on `3b3558b`, matrices 122/0, next
STAGE 3c with the re-located heredoc line numbers L795/L847/L1072
and `_alarms` L959). The previous job **555022** deleted AFTER the
replacement existed.