# Session 2026-12-01 — S8 STAGE 5: the shim-or-retire decision

Owner instruction: execute STAGE 5 per the authoritative plan
(`harness/process/s8-execution-plan.md`), the roadmap, the
architecture decisions, and the existing verification requirements.
Delivery contract: PR-based (branch
`vibe/stage-5-shim-decision-b27976`, not a direct main push).

## The decision (open decision 4 → decision #27: SHIM)

`scripts/sandbox_backup.sh` is RETAINED as the thin entrypoint shim
over `scripts/backup_core.py`; the retirement path was evaluated
and rejected on four binding constraints:

1. **The module contract's stays-in-bash list** (cap closure,
   Steward-M2/RT-m1): worktree/rsync/commit orchestration, the
   lock, CLI/env parsing, the secret scan + canary self-test, the
   env-scrub loop (a child process cannot scrub the parent's
   environment), the guarded push helpers + the 4b push-time recan,
   the `_git` transport-allowlist wrapper. The entrypoint IS bash:
   retiring it means either porting all of that to Python (a
   rewrite no stage authorizes — the rewrite-with-extra-steps class
   the module contract exists to prevent) or keeping the file under
   another name (a rename with the full blast radius, zero gain).
2. **Arch-M5**: the six bash matrices (122 checks) retire BY the
   STAGE-6 closing gate's finding, never before it — and every one
   of their checks drives THIS entrypoint. Retiring it pre-gate
   destroys the outside-in oracle the closing gate exists to judge
   the port with.
3. **The E4/E18 sabotage classes** prove their mechanisms (the
   canary self-test catch; the index re-scan) by patching bash
   SOURCE text — retirement breaks the lanes before the gate.
4. **Arch-M6's same-commit re-pointing radius**: the
   adversarial-consensus checklist (e), the backups README, the
   execution-plan-template FINAL STAGE, the process doc's closure
   choreography step 6, the release runbook's event-backup step,
   harness/README, and every entrypoint-invoking test and matrix.
   The plan's own default lean; the SHIM avoids the entire radius.

The decision-#18 bash capability freeze ENDS at this stage (the
plan's Stage-5 line: "the bash capability freeze ends at the
port" — the port is complete).

## The shim audit (the no-un-pinned-duplication requirement)

Invocation-site inventory: `tests/test_harness_integrity.py` (the
18-test battery), `tests/test_backup_core.py` (SCRIPT constant +
probe copies), `tests/test_backup_matrices_ported.py`, the six
matrices `verify_backup_v5..v10.sh`, `harness/README.md`,
`harness/backups/README.md`, the release runbook's event-backup
step, the execution-plan template's FINAL STAGE, the process doc's
closure choreography step 6, the s8 plan, PROJECT_MEMORY, the
state file (historical session/consensus logs excluded). CI
invokes the entrypoint only through the ported pytest lanes. Under
the SHIM decision ZERO invocation sites change.

Duplicated logic found in the shim, post-3a→4b:

- the env-scrub loop ↔ `sanitize_env` — PARITY-PINNED since 3b (a
  child cannot scrub the parent's env; the copy must stay).
- the two push helpers' sed ↔ `redact` — parity-pinned since 3b.
- **the remote-plumbing pre-check's operand-redaction sed — a
  THIRD redaction copy, NOT covered by the parity lane's
  two-copy extractor (the program spans two source lines, so the
  `"sed -E " + "ghp_"` line filter never sees it). THE AUDIT'S ONE
  FINDING.** Closed in this commit with a new parity lane
  (`test_redact_parity_remote_plumbing_sed_covers_redact`):
  agreement with `redact()` on the shared families (URL-position
  userinfo, token shapes), the honest operand-shape superset
  (its userinfo rule is line-anchored, so a lone
  `user:pass@host:x` operand — the exact `printf '%s\n' "$PUSH_URL"`
  echo shape — is redacted whole where `redact()`'s
  whitespace-anchored rule would not match at the line start),
  no over-redaction of a clean operand name (the E22 shape), and
  the structural input-shape coupling (the sed only ever sees the
  lone-operand line). The pre-check itself stays: it is v8-E22's
  pinned fail-closed surface (rc 6, no token echo) and bash-side
  CLI validation, belt-and-braces with the module's own
  unresolvable/relative refusals — in the fail-closed direction.

Bypass audit: every TEST-mode push path re-judged at push time
(the recan at its three pinned call sites); no push outside the two
helpers; the seam functions fail closed on every anomaly shape;
PROD mode delegates the same five module subcommands with the
guard/recan inert by contract.

## Disclosed for the STAGE-6 gate (not self-fixed, not
residual-listed — list additions require a gate finding)

Exit-criterion item 5's operand scope claims "the same rule
governs PC_BACKUP_PUSH_REMOTE, PC_BACKUP_REPO, and
PC_SANDBOX_HOME". Enforcement today: PUSH_REMOTE — the module
judge (type check, relative refusal, containment + device/inode);
REPO — the bash-side literal/physical/containment + git-dir
identity + file:// checks, pinned by their lanes; **SANDBOX_HOME —
NOT judged.** Analysis: the operand is a read-only source (scan +
rsync + inventory listing) whose copied content is secret-scanned
before anything is pushed; the all-three-or-none override rule
blocks the env-loss accident shape; the only reachable exposure is
copying already-committed repo content into the sandbox branch. The
refusal-class fix (a TEST-mode containment check mirroring the
REPO block) is one small block + one lane if the gate orders it.
The Stage-5 record deliberately does NOT self-authorize a guard
capability addition or a residual-list addition.

## Implementation changes

- `scripts/sandbox_backup.sh` — COMMENTS ONLY (zero behavior
  change): a Stage-5 thin-shim architecture block at the header
  top (the delegated surfaces, the pinned bash surfaces, decision
  #27, the freeze end) + the pre-3b host-family enumeration marked
  as historical provenance superseded by the module's allowlist
  type check (the README's Test-isolation bullet is the model).
  Marker-safe against every structural pin (no "state-inventory"
  substring, no "sed -E "+"ghp_" line, no pinned function-signature
  line starts, no `case "$_tv" in`).
- `tests/test_backup_core.py` — +1 lane (the remote-plumbing
  redaction parity pin; Windows-runnable, no bash execution,
  Python-3.8-clean).
- Docs: decision #27 (`01-decisions.md`); the STAGE 5 LANDED block
  + the open-decision-4 closure + the coverage-cell +1 + the
  corrected blast-radius arithmetic (137 → 140) + the
  retirement-branch-only scoping of the checklist-(e) line
  (`s8-execution-plan.md`); the roadmap's stale `121 checks` →
  `122` + the Stage-5 landing; the backups-README Stage-5 block +
  the anomaly-note freeze-wording supersession; the canonical
  baseline trio → 764+9 (process doc, state file, lessons);
  PROJECT_MEMORY §1/§2/§3; this session log.

## Verification (the stage-boundary battery)

- `bash -n` green; the focused parity/structural lanes green.
- Full suite at the stage commit: **764 passed + 9 skipped**
  (baseline 763+9 + the parity lane; `python -m pytest -q -p
  no:asyncio`).
- Integrity subset: **18 passed**. Module battery: **28 passed**
  (27 + the new lane — the prior records' "25-test" figure was the
  3c-era count predating the two 4b lanes, corrected across the
  stage records).
- All six matrices re-run on this rsync-bearing machine:
  **v5 20 / v6 23 / v7 25 / v8 19 / v9 26 / v10 9 = 122 checks,
  0 failed.**
- The doc-consistency lane green (the canonical trio in sync).

### Disclosed environmental notes

- The first battery attempt on the feature branch hit the
  DOCUMENTED branchless-clone failure class (the merge-session
  lesson: the entrypoint lanes' clones need the source checkout on
  a local `main`; a feature-branch checkout makes the lanes'
  scratch clones default to the feature branch name, so the
  script's `worktree add … main` dies rc 128). Resolution per the
  documented pattern: commit, then attach the local `main` branch
  at the same HEAD (what ci.yml's "Attach the checkout to a local
  main branch" step does on PR events), and re-run. The failures
  were environmental, identical in class to the disclosed
  precedents, and no code change was caused by them.
- Python-3.8 cleanliness: CONFIRMED BY EXECUTION — both
  python:3.8 legacy legs ran the full suite at 772 passed + 1
  skipped (the lane is stdlib-regex only, written to the
  documented 3.8 discipline — no 3.9+ syntax).
- Windows compatibility: CONFIRMED — the windows leg ran the new
  parity lane (not skipped; 618+155, the +1 exactly as derived).

## CI — CONFIRMED

Run 46622409869 at the stage head `9781d09` (PR #7), 7/7 legs
success, API-verified 2026-12-01, per-leg job-log-verified:
**772 passed + 1 skipped on ALL FOUR POSIX legs** (ubuntu/macos
3.12 AND both python:3.8 legacy legs — the 3.8 floor proven by
execution) · **618 passed + 155 skipped on windows** (the parity
lane RAN on windows, not skipped — the +1 exactly as derived) ·
wheel + Android green. Both predictions confirmed exactly; no
flake, no re-run needed on this line.

## NEXT

The STAGE-6 closing gate (S8's own gate, adversarial-consensus
3-role, before S2's stage gate) — as its OWN session. The matrices
retire BY that gate's finding, never before it. The
`PC_SANDBOX_HOME` disclosure rides to the gate. Until the Stage-5
PR is reviewed and merged, the closing line does not exist — the
review-and-merge directive pattern of decision #26 applies.
