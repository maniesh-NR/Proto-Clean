# Session 2026-11-29 — Owner disposition of the S8-PG1-iter4 cap-closure escalation (decision #24): the port starts

## Context

The S8-PG1-iter4 fresh pre-gate (decision #23, "d1:b") ran both
iterations on 2026-11-29 and closed AT its OWN 2-iteration cap —
**NO CONSENSUS**, the THIRD consecutive cap-exhaustion on the same
pre-gate (S8-PG1 → iter3 → iter4). The closing commit `79fb4e2`
re-tabled the three options per the owner-side escalation rule:
(a) further split — START THE PORT, (b) another fresh gate
S8-PG1-iter5, (c) owner-descoped S8→S2 ordering. Per the owner's
standing directive, the daily 20:00 UTC session chain had paused
(NO remaining roadmap item was owner-input-free while the
escalation was pending).

The owner's message, received in the project chat on 2026-11-29:

> d1:a
> Fold the dependency bumps into s6

## The disposition (recorded verbatim as decision #24)

- **D1 = (a) — START THE PORT.** The split default's shape, now
  owner-ordered: S8-PG1's pre-gate function is DISCHARGED (four
  gate rounds — S8-PG1, iter3, iter4 — judged the two STAGE-1
  deliverables to convergence of the spec line; every iter4-i1
  finding was resolved in substance with both technical roles
  EXECUTING the amended spec, and the sole iter4-i2 BLOCK was a
  landing-placement defect of already-agreed pins, fixed in the
  closing remediation that landed with the record). Further
  pre-gate rounds are NOT ordered. The port stages — STAGE 3a
  (parity port + delegation, per the ledgered 3a edit list items
  (1)–(6)), 3b, 3c, 4a, 4b, 5 — execute per the amended
  `harness/process/s8-execution-plan.md` with per-stage-boundary
  verification (full suite + all six matrices + the module unit
  tests at each stage commit); the parity-oracle question becomes
  an executed green/red fact per stage boundary, judged by the
  **STAGE-6 closing gate** (S8's own gate, before S2's stage
  gate). The daily 20:00 UTC session chain RESUMES from the
  execution session.
- **D2 = the dependency bumps fold into S6.** The 54 dependabot
  vulnerabilities GitHub reports on the default branch (4 critical
  / 34 high / 16 moderate; dependabot PR branches exist, none
  merged — disclosed to the owner as an owner-side note in the
  iter4 execution session log) are folded into S6's
  security/threat-model review scope: triage the advisories, land
  the bumps, verify — riding S6's own gate. Nothing bumps sooner
  absent a further owner order.

Recorded as **decision #24** (`memory/01-decisions.md`); the
roadmap S8 narrative and the S6 row carry the same record. NO
outcome for any stage is pre-recorded here (hard rule 7).

## What this session does

1. **This commit:** the disposition record — decision #24, the
   roadmap S8 + S6 amendments, project-state refresh,
   `PROJECT_MEMORY.md` playbook update, this session log.
   Documents only; no port code in this commit.
2. **STAGE 3a execution (the port's first stage) follows in this
   session** per the standing directive ("Implement everything on
   the roadmap that does not require my input in a single session.
   Backup after each stage is complete. Parallelize the workflow
   across as many agents as possible."): the parity port +
   delegation per the plan's ledgered 3a edit list, the stage
   boundary verification, the stage-complete backup, and the
   re-creation of the daily 20:00 UTC session chain at session
   end.

## Verification (baseline at the disposition commit)

- Repo state at session start: HEAD `79fb4e2` == origin/main
  (verified via ls-remote); the working tree carried mode-bit
  noise only (104 entries, 0 content diffs — the documented
  sandbox-restore artifact; restored from the index before any
  edit). `update_memory.py` run at session start.
- Baseline re-verified GREEN at `79fb4e2` BEFORE any edit: full
  suite `python -m pytest -q -p no:asyncio` → **728 passed + 9
  skipped** (97.17 s); integrity suite 16 passed; matrices
  v5–v10 re-run in full → **20/22/25/19/26/9 = 121 checks,
  0 failed**. (A first backgrounded suite launch was reaped by
  the tooling process group before executing any test — the
  documented infra pattern from the iter4 session — re-run
  foreground green; disclosed.)
- After the documents edits, before the commit: integrity suite
  16 passed (the roadmap/ledger edits must not violate the glyph/
  record/ledger rules).

## Next

STAGE 3a — no outcome pre-recorded; the stage's record lands with
its own commit and its own verification numbers.

## STAGE 3a execution — the parity port + delegation (this session, after the disposition commit)

Per decision #24 (D1:a) and the standing directive, the port's first
stage landed in its OWN commit:

1. **`scripts/backup_core.py`** (NEW — the module contract
   implemented): `judge_target(operand, *, config_ctx=None) ->
   Verdict` — both-directions resolution (push/fetch views per
   operand shape) + every per-target refusal ported check-for-check
   in the bash order (pushInsteadOf key, include/includeIf file
   content, helper-transport `::`, percent-encoded authority,
   every-relative, raw-IP/empty host, github suffix,
   production-path literal + canonicalized containment — with the
   exit-criterion item-2 ANCESTOR-CANONICALIZATION for non-existent
   operands: the bash `|| true` weakening is NOT inherited);
   `resolve_prod_checkout()` — canonicalized TWO-UP from the module
   file, fail-closed, ONE-UP forbidden;
   `sanitize_env(env)`/`redact(text)` — the pure-function ports
   (3b parity-pins them to the surviving bash surfaces); the
   injectable GitRunner/ConfigCtx seams (the config_ctx test seam:
   paths + an injectable reader, never pre-read content); the
   `--test-neutralize=<check>` hook (pushinsteadof / include /
   relative; unknown names refuse LOUD — a vacuous probe is worse
   than none); CLI subcommands `resolve` + `judge-target` with the
   key=value line protocol, refusal messages on stderr, verdict
   line on stdout. Python 3.8-clean, stdlib-only, repo-only.
2. **`scripts/sandbox_backup.sh`** (the delegation, SAME commit):
   the `PROD_CHECKOUT` constant is DELETED (decision #19c holds
   from this commit); `PC_MODULE` is $0-RELATIVE
   (`$(dirname "$0")/backup_core.py`); the seam helpers
   (`_pc_seam_anomaly` / `_pc_resolve_prod` / `_pc_judge_target`)
   implement the fail-closed taxonomy — module crash / python3
   missing (127) / malformed output → exit 6 with a LOUD
   seam-anomaly label; PC_TEST_NEUTRALIZE translates to the module
   flag TEST-mode-only (PROD + hook → exit 6 BEFORE any repo
   operation); the repo/git-dir checks consume `_PROD_ID` from the
   module (single-sourced); `_norm_url` + `_judge_target` + the
   both-directions block are DELETED (delegated — the five lanes'
   bash anchors are gone by construction); the ~L1132 stale
   citation fixed (ledgered item (5)). Everything else
   byte-preserved.
3. **The ledgered 3a edit list (1)–(6), COMPLETE**: (1)
   `_prod_checkout()` (tests) and v9 E30 re-pointed at the module
   (the exactly-once derivation follows the identity); (2) v6 E10 +
   v7 E15 de-hardcoded to the derived identity; (3) the five
   anchor-patching lanes re-homed — v8 E20 / v9 E25 / v9 E29 /
   v10 E31 now drive PC_TEST_NEUTRALIZE through the REAL entrypoint
   (no source string-patching), v10 E34 keeps its TS pin (3c
   surface; its pytest twin lands at 3c) with the dead PROD patch
   dropped and the patched copy + module DEPTH-MIRRORED at
   `$lane/probe/scripts/`; (4) the four mutated-copy probe sites
   (v5 E4 ×2, v7 E18 ×2) re-located DEPTH-MIRRORED
   (`$lane/probe/scripts/{copy,backup_core.py}` — the
   location-derived identity `$lane/probe` stays disjoint from the
   siblings-of-probe/ operands; FLAT forbidden); (5) the stale
   citation; (6) the root-scope-protection integrity lane (in
   tests/test_backup_core.py, independently anchored via the git
   toplevel — detects the one-up narrowing MECHANICALLY; runs where
   production exists with zero production contact; E30-style loud
   skip branch present).
4. **The battery**: `tests/conftest.py` (the import seam — decided
   at 3a: repo root + scripts/ on sys.path) +
   `tests/test_backup_core.py` — 19 tests: the module units
   (sanitize_env / redact / the normalizer host matrix / synthetic
   judge_target refusals + loopback-scratch allows /
   resolve_prod_checkout two-up + probe-dir/flat arithmetic / CLI
   resolve / unknown-neutralize refusal), the config-wiring lane
   (planted scopes seen by the DEFAULT reader), the seam-anomaly
   lane (module missing / crash / garbage / silent-6), the
   PC_TEST_NEUTRALIZE-outside-TEST refusal lane, the FOUR demo
   re-homes' pytest twins (E20 relative-lands-on-stand-in, E25
   pushInsteadOf-rewrite, E29 interior-..-sink, E31
   includeIf-materializes — each with its control), the item-(6)
   lane, and the clean-lane parity proof (fresh-create + append +
   seq 2 + clean tree).
5. **Stage-boundary verification (the parity oracle)**: full suite
   `python -m pytest -q -p no:asyncio` → **747 passed + 9 skipped**
   (728 + 19; 108.00 s); integrity suite 16; ALL SIX matrices
   re-run in full: **v5 20 · v6 22 · v7 25 · v8 19 · v9 26 · v10 9
   = 121 checks, 0 failed** — the 121 arithmetic is PRESERVED
   exactly (the re-homes changed no lane count; the item-(6) lane
   is the ledgered INTEGRITY-lane +1). CI on the 3a line: expected
   756 × 4 POSIX legs / 614 passed + 142 skipped windows (9 of 19
   module tests pure/CLI-runnable; 10 POSIX-marked lanes) — the API
   confirmation is recorded in the state file as it lands.
6. **Docs refreshed in the SAME commit** (fix-cycle checklist
   (a)–(d), (e) = the matrix re-runs above; (f) N/A — no
   guard-constant mutation probes in this cycle: the probe-dir
   relocations carry module copies, and the identity is
   module-derived so there is no constant to patch): the process
   doc baseline parenthetical, 00-project-state (header + Test
   baseline bullet), 02-lessons baseline line — all at 747+9 local;
   the backups README (the 3a port note + the exit-6 SEAM ANOMALY
   clause + the anomaly-entry PROD resolution update); the
   execution-plan landing note + coverage-table actuals; the
   roadmap 3a-landed clause; this log.

## Incident disclosure

- A first backgrounded baseline suite launch (before the
  disposition commit) was reaped by the tooling process group
  before executing any test — the documented infra pattern from the
  iter4 session; re-run foreground green (728+9, 97.17 s).
- No production contact at any point: every probe/lane operates in
  scratch; the one production-mode probe (the
  PC_TEST_NEUTRALIZE-outside-TEST lane) refuses BEFORE any repo
  operation by construction.

## Next

STAGE 3b — inversion + lane conversion (own commit, its own ledgered
edit list); no outcome pre-recorded. The daily 20:00 UTC session
chain is re-created at this session's end per the owner's standing
directive.

## CI verification + cross-platform remediation (post-push)

CI on the 3a line `f697ee9` (run 46268304373): 5 of 7 legs green
(ubuntu-latest 3.12, BOTH legacy 3.8 legs, wheel, Android) — the
module and the delegation behave identically on every POSIX leg
including the 3.8 floor. Two legs (macos-latest 3.12,
windows-latest 3.12) failed on THREE test-side platform
assumptions in `tests/test_backup_core.py` (none a module defect):

1. the synthetic scratch operand in
   `test_judge_target_allows_loopback_and_scratch_synthetic` was
   spelled POSIX-absolute (`/home/z/...`) — on Windows it carries
   no leading slash, so the every-relative refusal (correctly)
   fired. Fixed: the scratch operand is now platform-absolute
   (tempfile.gettempdir()).
2. `test_resolve_prod_checkout_is_two_up_canonical` compared the
   module's CANONICALIZED derivation against the UN-canonicalized
   lane path — macOS resolves /var → /private/var and Windows
   short-names RUNNER~1 → runneradmin, so the TEST asserted a
   spelling, not the identity. Fixed: both sides .resolve().
3. the E20 twin's stand-in lived in pytest's tmp_path
   (/var/folders on macOS — NOT under /tmp), so the remote-carried
   `harness/../../` operand resolved against the worktree's
   physical cwd (/private/tmp/...) into the WRONG path — the push
   never reached the stand-in. Fixed: the stand-in now lives
   directly under /tmp with a unique name (the E29 twin's proven
   pattern) so the relative resolves to the same physical dir on
   every platform; cleaned up in a finally block.

The remediation landed in its own commit (append-only; no amend,
no force-push), with the full battery re-run GREEN: suite 747+9
(107.89 s), integrity 16, matrices v5–v10 20/22/25/19/26/9 = 121
checks 0 failed. The decision-#24 disposition commit `046ee99` was
CI-green in the same window (run 46266334150, all 7 legs success).

## CI remediation, second round (the same session)

The first remediation `fd196ce` (run 46269678952) still failed two
legs: Windows on the same synthetic-allow lane — the
tempfile.gettempdir() spelling is Windows-shaped ("C:\\…" carries
no leading slash, so the POSIX-shaped every-relative refusal
correctly fired; the plan's own platform section words it: the
Windows-runnable judge_target lanes use SYNTHETIC POSIX-STYLE
paths — "/tmp/…" — fixed) — and macOS on
`test_bond_desktop.py::TestMacosDiscovery` (a byte-blob assert):
the DOCUMENTED runner-variance flake class (the same leg and
pattern as `eb459b1` / run 44536786320 and the 2026-11-27
disposition addendum's first attempt on `171fd9b`; the earlier
3a-specific macOS failures — the two-up comparison and the E20
twin — were fixed and did NOT recur). The POSIX-spelling fix
lands in its own commit; the flake handling follows the
documented precedent (failed-job re-run via the API, recovery
disclosed).

## CI CONFIRMED GREEN — the 3a closing line

`cb1754d` (run 46270108217): **all 7 legs success** — ubuntu 3.12,
macos 3.12, windows 3.12, BOTH legacy 3.8 legs, wheel, Android
(API-verified). The macOS bond-desktop flake from `fd196ce`'s run
did not recur (the documented "recovered on the next push" pattern
— no failed-job re-run was needed). The disposition commit
`046ee99` was CI-green in the same window (run 46266334150, 7/7).
The STAGE-3a stage boundary is COMPLETE: local suite 747+9,
integrity 16, matrices 121/0, CI 7/7 on the closing line.
