# Roadmap (consensus-gated)

Every stage below requires an adversarial consensus gate BEFORE work
starts (see `process/adversarial-consensus.md`) and another covering
its results before the NEXT stage proceeds. Status legend:
☐ queued · ◐ gated/in-progress · ☑ done+gated.

## Shipped (retrospectively assessed at gate G1 — zero findings against the released line; see consensus-log)

- ☑ v0.6.0–v0.6.2 line: interop hardening, perf/stability pass,
  region-grouped servers, guest-mode fixes, uBO-parity blocklists
- ☑ Link bonding across desktop platforms (bond/balance, failover,
  self-host server) + E2E desktop test matrix + shutdown fixes
- ☑ **S1. Material You across all OSes** — desktop dynamic-color seed
  (brand / system accent / custom hex), OS accent detection (GNOME 47
  accent-color, Windows DWM AccentColor, macOS AppleHighlightColor),
  full-scheme re-derivation, settings UI + persistence; Android
  `dynamicColorScheme()` on 12+ with a DataStore toggle (defaults:
  brand green desktop, wallpaper dynamic color Android 12+ — decision
  #10). The deliverable shipped green in the first gate iteration and
  stayed green through every re-verification since — the six G1-line
  cap-exhaustions were all decided by backup/harness-subsystem
  findings, split to S8 per decision #19; the deliverable itself never
  drew a finding. CLOSED by the S1-closing gate (2026-11-25, CONSENSUS
  REACHED — Red Team / Devil's Architect / Ship Steward all
  PROCEED-WITH-FINDINGS, zero criticals; record:
  `memory/consensus-log/2026-11-25-S1-closing-gate.md`; scope per
  decision #21 — deliverable closure + split boundary correctness +
  disposition recording, NOT harness re-judgment; ordered first per
  decision #22). Deliverable residuals ledgered: #1–#4 + #7 → S2
  (v0.6.3 tag), #5 → S5, #13–#16 → S2/S5. Title narrowed and the
  harness sub-bullet removed at this flip per deferred #11.
  Sequencing from here (decision #22, full chain per #18/#19):
  S8-PG1-iter3 (fresh pre-gate) → S8's port + its own gate → S2.

## Near term

- ☑ **S8. Harness subsystem hardening + Python port** (decision #19,
  split out of S1 at G1-iter6 after five subsystem-concentrated
  cap-exhaustions) — port the backup merge/alarm/guard core to a
  tested Python module against the PROPERTY-based exit criterion
  (a TEST run addresses ONLY local absolute filesystem paths,
  physically disjoint from the production checkout; production
  opt-in; nothing exits the machine in TEST mode; the allowlist
  inversion is MANDATED per decision #20 and its ADOPT evaluation
  is amended at S8-PG1 — family-by-family disposition: the
  pushInsteadOf / includeIf-content / symlinked-.git refusals
  SURVIVE the inversion; loopback QUARTET converts); single-source
  the guarded identity so the one-sided-patch accident class is
  structurally impossible; ledger #10 (glyph-check date-semantics
  residuals) DEFERRED OUT of S8 at the cap closure — next
  record-format change; keep the repo-resident
  matrices v5–v10 green (122 checks — corrected from the stale 121
  at STAGE 5; the post-3b arithmetic is 122, CI-verified through the
  4b-uptake merge). **Its own gate before S2's
  stage gate** (the decision-#18 port schedule, now a stage).
  **Pre-gate S8-PG1 (2026-11-19): CLOSED AT THE 2-ITERATION CAP —
  NO CONSENSUS, escalated to the project owner.** Iteration 1 (on
  `82fb63c`): RT BLOCK (2 criticals) + Devil's Architect BLOCK (3
  criticals) + Ship Steward PROCEED-WITH-FINDINGS; remediation
  `eb459b1`. Iteration 2 (on `eb459b1`): all three roles BLOCK on
  new criticals of the same boundary-contradiction class (the 3a
  parity oracle unsatisfiable — the five anchor-patching demo
  lanes break at the delegation; realpath-or-refuse red-lining
  five resilience lanes; the transport-allowlist backstop
  undeliverable as claimed) while CONFIRMING the iteration-1
  findings resolved in substance. Closing remediation landed with
  the record (documents only; no port work started): 3a edit list
  re-scoped, ancestor-canonicalized containment, bash-side `_git`
  wrapper with the honest network-only claim, STAGE 3c added, 4
  split 4a/4b, matrix retirement moved to/after the STAGE-6 gate,
  Seq deferred out (ledger #10), pattern-parity lanes, module
  location decided, seam protocol fail-closed. **Owner
  disposition RECORDED (2026-11-25, decision #22 — the owner
  instructed "D1:a, d2:a"): a fresh gate S8-PG1-iter3 (its OWN
  2-iteration cap) is ordered on the closing-remediation line
  `865580e`+, re-judging the two STAGE-1 deliverables as amended;
  it ran after the S1-closing gate (D2:a — S1 closed 2026-11-25,
  CONSENSUS REACHED, record
  `memory/consensus-log/2026-11-25-S1-closing-gate.md`).
  **S8-PG1-iter3 iteration 1 (2026-11-25, on `2ccb4fb`; deliverables
  unchanged since `865580e`): NO CONSENSUS — Red Team BLOCK (2
  criticals: the 3a module-lookup gap — E4/E18's mutated script
  copies cannot resolve the module under any CI-compatible,
  identity-correct lookup, falsifying the "survive unedited +
  exhaustive" pair; the later-materialized-alias coverage overclaim
  — executed E2E falsification landing the checkpoint in a
  stand-in production .git with all guards green) + 1 major (the
  coverage-table post-3b off-by-one: v6 22→23, total 122 — found
  independently by ALL THREE roles) vs Architect PWF (2 majors —
  the same two findings at major severity; 6 minors) and Steward
  PWF (the same off-by-one major + 1 minor). All three roles
  confirmed the S8-PG1 iteration-2 criticals (C-A/C-B/C-C) resolved
  in substance — the new BLOCKs are narrower boundary defects of
  the same class. Remediation LANDED with the record's
  resolution list (documents only): RT-C1 — the 3a module-lookup
  rule pinned $0-relative with module-copy steps at the four
  mutated-copy probe sites (E4 ×2, E18 ×2) + the stale-citation
  edit ledgered (RT-m2); RT-C2/Arch-M2 — the later-materialized-
  alias claim corrected in BOTH documents to the honest
  not-covered form, recorded as the FILESYSTEM face of frozen
  residual item 3 (README amended by gate finding), closed at the
  port by the push helpers' push-time re-canonicalization (a
  STAGE 4b commitment); the coverage table corrected to 122 after
  3b (v6 23, lane map) — RT-M1/Arch-M1/Steward-M1; the 3b list
  gains the matrix twins (RT-m1) + the `_git` rewiring (Arch-m2);
  the neutralization-hook pass-through (Arch-m1); E34's twin to
  3c (Arch-m3); STAGE-2 supersession (Arch-m4); v9 E26 wording
  (Arch-m5); the STAGE-5 retirement radius (Arch-m6); the 3c
  `_alarms` surface wording (Steward-m1). **Iteration 2
  (on the remediation `7c3bd4b`): RT BLOCK + Architect BLOCK on
  the same executed critical (the copy-both module-lookup shape
  re-homes the location-derived identity onto the lane area —
  guard refuses the lanes' own operands, rc 6 ≠ 5/4; three
  one-clause escape shapes identified) + i2 majors (the
  two-headed invocation spelling; the STAGE-4b commitment
  prose-only) vs Steward PROCEED (the coverage table derives
  exactly; the delivery contract holds) — RT-i1-C2, the coverage
  122, and all nine i1 minors CONFIRMED RESOLVED. **THE FRESH
  GATE CLOSED AT ITS 2-ITERATION CAP — NO CONSENSUS, ESCALATED
  TO THE OWNER** per decision #22's tail clause; the closing
  remediation landed with the record (documents only): the four
  sites re-ledgered as PROBE-DIR RELOCATIONS with the honest
  proof-scope statement, the seam-protocol invocation re-spelled
  $0-relative, STAGE 4b gains the push-time re-canonicalization
  deliverable + a LEDGERED planted-alias lane, the `_alarms`
  magnitude corrected, the 3b sentence scoped. TWO consecutive
  cap-exhaustions on the same pre-gate → the owner-side
  escalation rule's SPLIT DEFAULT now applies: options re-tabled
  — (a) further split (land the converged spec fixes and start
  the port, where the parity-oracle question becomes an executed
  green/red fact per stage boundary, judged by the STAGE-6
  closing gate), (b) another fresh gate (must be justified
  against the split default — eight total cap-exhaustions
  across S1 + the S8 pre-gates), (c) owner-descoped S8→S2
  ordering. Disposition RECORDED (2026-11-27, decision #23; the
  owner instructed "d1:b"): option (b) — **a fresh gate
  S8-PG1-iter4 with its OWN 2-iteration cap is ordered on the line
  `253e01c`+** (through the 2026-11-26 completeness landing
  `423230e`), re-judging the two STAGE-1 deliverables as amended;
  the owner's explicit order IS the justification against the split
  default per the owner-side escalation rule — no outcome
  pre-recorded; execution scheduled for the 20:00 UTC one-time
  autonomous session (owner instruction "Start the next session at
  8PM UTC"). Record:
  `memory/consensus-log/2026-11-25-s8-pre-gate-iter3.md`.**
  Predecessor record:
  `memory/consensus-log/2026-11-19-s8-pre-gate.md`.**
  **S8-PG1-iter4 iteration 1 (2026-11-29, on `3beb3d1`; deliverables
  unchanged since `423230e`): NO CONSENSUS — Red Team BLOCK
  (RT-i4-C1, probe-backed: the probe-dir relocation's "identity =
  the probe dir" claim is unachievable as written — a flat probe
  layout under the parity-preserving derivations makes the four
  relocated lanes refuse their own operands rc 6 ≠ 5/4 while
  prod-adjacent operands judge allow, and the only derivation that
  passes them silently narrows the guarded area to `scripts/` — the
  third recurrence of the jointly-unsatisfiable-pinning class;
  RT-i4-M1: the re-specified E11 failure lane is redaction-vacuous —
  a hook-rejecting local bare carries no credential material) +
  Devil's Architect BLOCK (A-C1: the same derivation class, executed
  arithmetic probe; A-M1: the planted-alias lane lacks containment
  discipline — the regression face is a write into the real
  production .git) vs Ship Steward PROCEED-WITH-FINDINGS (2 minors:
  the STAGE-2 stale narrative; the CI line one commit stale). All
  three roles CONFIRMED every iter3 finding resolved and the
  coverage table derives exactly (121 today / 122 after 3b). Record:
  `memory/consensus-log/2026-11-29-s8-pre-gate-iter4.md`
  (iteration-1 record landed per record-before-fix-cycle); the
  remediation (documents only) lands in the next commit; iteration
  2 — FINAL within this gate's own cap — re-judges the remediation
  line.**
  **S8-PG1-iter4 ITERATION 2 — FINAL (2026-11-29, on the
  remediation `0c372fb`): NO CONSENSUS AT THE 2-ITERATION CAP —
  Devil's Architect BLOCK on the header-only landing of the
  STAGE-4b pin cluster (the i1 remediation's operative-block
  batch edit silently failed; the header carried the pins; the
  remediation commit message's "consolidated in the 4b block"
  was FALSE as landed — disclosed, orchestrator-owned) vs Red
  Team + Ship Steward PROCEED-WITH-FINDINGS; ALL THREE roles
  confirmed EVERY iteration-1 finding resolved in substance —
  both technical roles EXECUTED the amended spec (the mirrored
  probe layout + two-up derivation satisfy all four relocated
  lanes; flat → rc 6; the one-up narrowing is reproduced and
  detected by the item-(6) independent-anchor lane; the
  fake-token witness is mechanically sound against the live
  sed). Closing remediation landed WITH the record (the
  cap-closure precedent): the operative STAGE-4b(1) (a)–(c)
  pins + the exit-criterion item-2 sequencing pin, the literal
  `\n` byte fix, the item-(6) +1 moved into the After-3a
  integrity cell, the evaluation-header provenance clause, the
  HERMETICITY CAVEAT for the global backup lock. CI green on the
  gate line (46252277067 on `c958c09`, 46253045239 on
  `0c372fb`). Record:
  `memory/consensus-log/2026-11-29-s8-pre-gate-iter4.md`.
  **ESCALATED TO THE PROJECT OWNER — the THIRD consecutive
  cap-exhaustion on this pre-gate (S8-PG1 → iter3 → iter4);
  options re-tabled per the owner-side escalation rule: (a)
  further split — START THE PORT (the spec line is converged;
  the parity-oracle question becomes an executed green/red fact
  at each stage boundary, judged by the STAGE-6 closing gate),
  (b) another fresh gate S8-PG1-iter5 (must be justified
  against the split default — nine total cap-exhaustions across
  S1 + the S8 pre-gates), (c) owner-descoped S8→S2 ordering.
  NO disposition pre-recorded; while the escalation is pending,
  NO remaining roadmap item is owner-input-free — the daily
  session chain pauses here until the owner disposes.**
  **Disposition RECORDED (2026-11-29, decision #24; the owner
  instructed "d1:a" + "Fold the dependency bumps into s6"): option
  (a) — START THE PORT.** The pre-gate's function is DISCHARGED:
  four gate rounds judged the two STAGE-1 deliverables to
  convergence of the spec line (every iter4-i1 finding resolved in
  substance with both technical roles EXECUTING the amended spec;
  the sole iter4-i2 BLOCK was a landing-placement defect of
  already-agreed pins, fixed in the closing remediation `79fb4e2`);
  further pre-gate rounds are NOT ordered. The port stages —
  STAGE 3a (parity port + delegation, per the ledgered 3a edit
  list items (1)–(6)), 3b, 3c, 4a, 4b, 5 — now execute per the
  amended `harness/process/s8-execution-plan.md` with
  per-stage-boundary verification (full suite + all six matrices +
  the module unit tests at each stage commit), and the
  parity-oracle question becomes an executed green/red fact
  judged by the **STAGE-6 closing gate** (S8's own gate, before
  S2's stage gate). The daily 20:00 UTC session chain resumes from
  the execution session. D2 of the same disposition: the
  dependency bumps fold into S6 (see the S6 row). No outcome for
  any stage is pre-recorded.**
  **STAGE 3a (the parity port + delegation) — LANDED 2026-11-29
  (the decision-#24 execution session): `scripts/backup_core.py`
  (the guard + identity core, behavior-preserving, refusal messages
  identical) + the SAME-commit bash delegation (the PROD_CHECKOUT
  constant deleted — decision #19c holds from this commit; the
  $0-relative module lookup, the key=value line protocol, the
  fail-closed exit-6 seam-anomaly taxonomy, PC_TEST_NEUTRALIZE
  TEST-mode-only) + the COMPLETE ledgered 3a edit list (1)–(6) +
  `tests/conftest.py` + the 19-test module battery. Stage-boundary
  verification GREEN: suite 747+9 (728 + 19), integrity 16, ALL SIX
  matrices 121/0 — the 121 arithmetic preserved exactly.**
  **STAGE 3b (the inversion + lane conversion) — LANDED 2026-11-30
  (the decision-#24 execution chain, own commit): the allowlist
  inversion LIVE (every non-path-typed effective target refuses;
  the loopback exemption retired), the RETAINED refusals survive,
  the production containment gained device/inode identity
  (exit-criterion item 4 DECIDED: implemented), the `_git`
  transport backstop + the REPO file:// refusal (items 6/7), the
  scrub/redaction pattern-parity lanes, the QUARTET converted (v6
  E11 → two local lanes), the message-token rule held (all listed
  asserts green UNEDITED). Stage-boundary verification GREEN:
  suite 752+9 (728 + 24), integrity 16, ALL SIX matrices
  20/23/25/19/26/9 = 122/0 — the post-3b arithmetic exactly per
  the coverage table.**
  **STAGE 3c (merge/alarm/state.json cutover) — LANDED 2026-11-30
  (the decision-#24 execution chain, own commit): the three Python
  heredocs + the 52-line `_alarms` body DELETED from the bash
  entrypoint (no dual implementations); the module owns the
  combined 3c surface (`state_inventory` / `append_manifest` /
  `merge_union` / `alarms_check`+`alarm_raise`) through the same
  $0-relative seam protocol; the CLOCK SEAM landed (`--test-clock`
  via the TEST-mode-only `PC_TEST_CLOCK` — the v10 E34 lane's bash
  TS patch retired into the seam); the MAIN-PUSH-ALARM message
  token preserved; v10 E34's pytest twin landed (+1 → suite 753+9,
  battery 25). Matrices 122/0 (unchanged — the E34 lane keeps its
  check count). Local verification DISCLOSED: the execution sandbox
  has no rsync and its installation is blocked by the sandbox
  policy — the 12 rsync-dependent entrypoint lanes could not
  execute locally (identical failure set pre- and post-change:
  740→741 passed + 9 skipped; CI is the authoritative full-suite
  confirmation) and the six matrices are not re-runnable in that
  environment. NEXT: STAGE 4a.**
  **STAGE 4a (matrix conversion + per-lane mechanism audit,
  deferred #12) — LANDED 2026-11-30 (own commit): the six home-less
  matrix lanes ported as `tests/test_backup_matrices_ported.py`
  (E1 value-poison E2E + the `merge_scrubbed_entries` marker, E2
  out-of-harness exclusion, E4 canary sabotage ×2, E5 input
  validation, E6 rsync -c, E8 hook-rejection alarm — all driving
  the REAL entrypoint); E1/E2/E6/E8 rsync-gated (skip, never fail,
  on the rsync-less sandbox), E4/E5 pre-rsync (run anywhere bash
  runs); the per-lane mechanism map records all 35 lanes'
  post-conversion homes in `harness/process/s8-execution-plan.md`;
  the bash matrices UNTOUCHED, re-runnable and green through the
  STAGE-6 closing gate (Arch-M5 holds). Local suite 743+13 (the 12
  rsync-lane failures disclosed at 3c unchanged); CI **CONFIRMED —
  run 46442363933, 7/7 legs: 767+1 ×4 POSIX / 616+152 windows,
  wheel + Android green — the prediction confirmed exactly**.
  **STAGE 4b (guarded-pusher hardening + the CI-forcing decision,
  deferred #12 closes) — LANDED 2026-11-30 (own commit):**
  the push-time target re-canonicalization LIVE in the guarded push
  helpers (`_pc_recan_push_target` — the same judge seam re-run on
  the same operand at push time; TEST-mode-gated; the neutralize
  hook passes through) at THREE pinned call sites (inside
  `_push_main`, the PRE-APPEND gate between 5b and 5c — nothing is
  recorded for a refused push (A-m3) — and inside `_push_branch` as
  the fail-closed backstop covering the healed-merge retry);
  `_alarms` moved up before the push helpers (first use is now step
  1); the LEDGERED planted-alias lane (ordering observable + the
  lstat/readlink loud plant + the stubbed-`_alarms` trace proving
  the pinned refusal ordering) + the structural call-site pin in
  `tests/test_backup_core.py`; the CI-forcing decision:
  PORTED-PYTEST-ONLY (decision #25). Suite local 745+13 (the 12
  rsync-lane failures disclosed at 3c unchanged); CI expected
  CI **CONFIRMED — run 46459636835, 7/7 legs: 769+1 ×4 POSIX /
  617+153 windows, wheel + Android green — the POSIX prediction
  confirmed exactly (the windows skip prediction was off by one —
  the planted-alias lane's POSIX skip counts on windows too —
  corrected in the addendum)**; matrices 122 untouched.
  NEXT: STAGE 5.**
  **STAGE 5 (shim-or-retire, open decision 4) — LANDED 2026-12-02
  (own commit on the PR branch): DECIDED — SHIM (decision #27). The
  bash entrypoint stays as the thin compatibility layer over
  `scripts/backup_core.py`; the 3a–3c cutovers already single-sourced
  every ported mechanism, and the Stage-5 audit found no duplicated
  business logic to remove (the remaining bash is the module
  contract's pinned stays-in-bash surface). Retirement rejected on
  the merits: all six matrices (122 checks) + every entrypoint-driving
  pytest lane invoke the entrypoint, and Arch-M5 pins the matrices as
  the outside-in oracle THROUGH the STAGE-6 gate. +5 shim-contract
  lanes (battery 27 → 32): the thin-shim/no-duplicated-core pin + the
  seam/hook/exit-code contract pin (Windows-runnable) + the clock-hook
  PROD-refusal + unknown-neutralize fail-closed E2E lanes (pre-rsync
  POSIX) + the clock+message forwarding E2E lane (rsync-gated POSIX).
  No script/matrix/invocation-site change — the SHIM option avoids the
  Arch-m6 retirement radius; checklist (e) + the README keep pointing
  at the matrices. The bash capability freeze (decision #18) ends with
  the port's landing here. Local battery at 6c401eb on an rsync-bearing
  machine: integrity 18, module battery + ported 38, matrices
  20/23/25/19/26/9 = 122/0 (full-suite local baseline 768+9 derived).
  CI CONFIRMED — run 46701633223, 7/7 legs, 776+1 ×4 POSIX / 619+158
  windows, wheel + Android green (API + job-log verified 2026-12-02). The stale high-level "121 checks" reference corrected to
  122 in this commit. STAGE-5 UPTAKE (2026-12-02, the earlier
  Stage-5 line PR #7 taken post-PR-#8): origin/main uptake-merged
  into the PR #7 branch (doc conflicts resolved in main's favor) —
  the uptake keeps PR #7's unique audit closure: the
  remote-plumbing operand-redaction sed (the THIRD redaction copy)
  parity-pinned by `test_redact_parity_remote_plumbing_sed_covers_redact`
  (battery 32 → 33; local 769+9), the shim's comments-only THIN-SHIM architecture
  header, and the kept `session-log/2026-12-01-stage-5-shim-decision.md`
  whose STAGE-6-gate disclosures (the PC_SANDBOX_HOME operand face)
  ride to the closing gate. Uptake-line CI CONFIRMED — run
  46735848910 at the uptake merge bfbd427, 7/7 legs, 777+1 ×4 POSIX /
  620+158 windows (API + job-log verified 2026-12-02; the parity lane
  ran on windows). Local battery at the uptake head: suite 769+9,
  integrity 18, matrices 122/0. STAGE 6 CLOSED (2026-12-03, decision
  #29): iteration 1 NO CONSENSUS (RT BLOCK — the REPO bind-alias
  face's false "rides the STAGE-4b recan" closure claim + the
  SANDBOX_HOME face) → remediation PR #11 (a4b1215, docs/comment-only)
  MERGED at c42c63f (residual-listed faces + honest item 5 + matrix
  ownership named) → iteration 2 CONSENSUS REACHED (3 ×
  PROCEED-WITH-FINDINGS, 0 critical / 0 major). Record:
  memory/consensus-log/2026-12-03-s8-stage6.md. NEXT: S2 (its
  adversarial pre-gate has not run).**
- ☑ **S2. Release v0.6.3** — ship Material You + bonding fixes
  (runbook: `memory/03-release-runbook.md`; adversarial pre-gate
  completed 2026-12-04 —
  `memory/consensus-log/2026-12-04-s2-pre-gate.md`; S2.11 results
  gate reached consensus 2026-12-06 —
  `memory/consensus-log/2026-12-06-s2-results-gate.md`; **S2 CLOSED —
  S3 NOT authorized or started**). Scope (folded in from old S3 per G1):
  Release-watch (S1-closing gate, Steward minor #1, 2026-11-25): the
  macOS-latest 3.12 CI leg flaked once on the documents-only `eb459b1`
  (run 44536786320, sole failing leg; recovered on the next push) —
  watch that leg at the v0.6.3 tag.
  Landed toward this scope, not a stage flip (2026-12-03,
  owner-authorized): PR #10 — the bond handshake ARRIVAL-ORDER race,
  the server-side cause behind the macOS bond-desktop flake class —
  MERGED at `3e1bde2` (PR head `e821dff`; exactly the three expected
  files; +8 net regression lanes — suite 769+9 → 777+9 local, CI
  POSIX 777 → 785/leg, windows 620 → 628; runs 47065015819 /
  47066126281 / 47066889928 on the head + 47079311252 on merged
  main, all 7/7). The release-watch item above still stands — the
  byte-blob runner-variance class (eb459b1 / 44536786320 /
  46740714008) is separate from the fixed server-side race. S2's
  adversarial pre-gate still has not run; the fix is NOT released
  (v0.6.2 stands).
  Pre-gate PREPARATION (2026-12-03, docs-only): the readiness packet
  landed at `process/s2-pregate-packet.md` — the traceable checklist
  (all eight S2-gated ledger rows audited UNFIXED at `dbc6c1e`;
  checksums + contrast test absent; version/release-evidence map),
  the pre-gate requirements audit, and the two missing prerequisites
  it identifies: owner authorization to run the pre-gate, and the S2
  execution plan as the gate's judge-able deliverable (the S8
  precedent). The pre-gate itself has still not run; no outcome is
  pre-recorded.
  The judge-able deliverable LANDED (2026-12-03, docs-only, the
  Execution 9 planning session): the consolidated S2 execution plan
  at `process/s2-execution-plan.md` — the requirement inventory (the
  eight ledger rows with per-finding implementation specs; #19
  explicitly EXCLUDED, riding the next module-touching gate per its
  own row), the resolved design decisions D1–D8 (semantic-constant
  shape, the QA-record form for #1, the cache+invalidation approach
  for #3, the 13-asset checksum guard mechanics, the 10-pair ×
  200-seed × 2-mode contrast corpus, the sequencing, the bump
  rules), the master traceability table (S2-R1…S2-R22), and the
  pre-gate deliverable checklist. The plan resolves the packet's §5
  open questions; the remaining prerequisites are unchanged: the
  owner's authorization to run the pre-gate, then the gate itself.
  - SHA-256 checksums of every asset in the release body
  - seed-corpus WCAG contrast property test (≥ 4.5 on the fixed tone
    pairs across ~200 seeds) gating the tag
  - clear every deferred-findings row gated at this tag: **#1–#4,
    #7, #13, #14 and #16** (Android dynamicColor QA, accessor
    allow-list test, accent-probe caching — legacy-leg behavior
    specified, Flatpak dconf, raw-hex ban in painter modules, the
    settings-loader dict-type guard, `_hex_to_rgb` hardening, the
    QSS/comment nits) — the ledger is authoritative; runbook §2
    derives from it
  The pre-gate RAN (2026-12-04, ordered by the owner's cron brief,
  job 560054): iteration 1 NO CONSENSUS (RT-C1 critical: the D5
  checksum asset-set guard was specified against a false model of the
  publish job's dist/ — the merge-multiple download-artifact brings
  the lantern-box residue into every run and the unexpected-file fail
  condition would fail the v0.6.3 tag; LEAD-verified) → fix cycle 1
  (PR #12, docs-only, MERGED at `eedcc24`, CI 7/7) → iteration 2
  CONSENSUS REACHED (3 × PROCEED-WITH-FINDINGS, 0 critical; the Red
  Team re-derived the D5 model as genuinely fixed; every major FIXED
  and minor FIXED/FILED in the closure commit — incl. the D6 corpus
  extended to 12 pairs / 4,800 checks and the version-lane extension
  to all seven bump files; the Ship Steward ACCEPTED the #19
  exclusion per D2 criterion 3). Record:
  memory/consensus-log/2026-12-04-s2-pre-gate.md. NEXT: S2 implementation
  (S2.2 onward) per the amended plan; the #1 QA-environment halt
  branch governs the bump/tag. **Stage progress (Executions 11-16,
  2026-12-04/05; details in PROJECT_MEMORY §2 + the session logs):
  S2.2→S2.6 ALL LANDED on main (#13/#16, #2/#7/#14, #3, #4, the
  contrast test + the checksum workflow + the version-lane
  extension); S2.7 pre-tag verification EXECUTED green (baseline
  reproduced, ledger sweep 7/8) — the halt branch FIRED on row #1
  and escalated.** **#1 RE-SCOPED BY OWNER DECISION #30 (2026-12-05,
  the halt-branch escalation's option (b)): the mandatory
  pre-release device/emulator QA is superseded by the five revised
  criteria (source verification + automated JVM tests + build
  checks + honest residual + device QA as a post-release
  follow-up); all five satisfied at Execution 17 (evidence:
  `harness/memory/qa/2026-12-05-android-dynamiccolor-verification.md`;
  CI runs 47484259450 on `83abbc3` + 47484789003 on `1297fd5`, the
  8 new unit-test lanes PASSED BY NAME in the android-compile job
  log) — row #1 RESOLVED; the release gate is ELIGIBLE for
  S2.8/S2.9, which remain to be EXECUTED per the amended plan (NOT
  performed in Execution 17 per the owner's sequencing
  restriction); the post-release device-QA follow-up stays open
  (ledger row #1).** Glyph ☐ UNCHANGED — it flips only at the S2.11
  results gate.
  **Stage progress (Execution 18, 2026-12-05; details in
  PROJECT_MEMORY §2 + the session log
  `session-log/2026-12-05-s2-impl-stage28.md`): S2.8 EXECUTED — the
  seven-file v0.6.3 version bump in ONE commit per D8 at `4d14ac5`
  (versionCode 8 → 9; the metainfo APPEND with all old entries kept;
  the release-body "New in v0.6.3" headline + both stale counts
  re-stamped to 865 from the S2.7 run 47419751790 + all 13
  download-table filenames) — CI-verified by its own run 47514465566
  (7/7 legs; per-leg 865+1 × 4 POSIX / 708+158 windows, identical to
  the S2.7 head — the stamped count confirmed; the android job's
  37/37 per-test unit evidence intact). NO tag or release created —
  S2.9 (tag `v0.6.3` + the 12-job release watch incl. the macOS
  variance protocol + the post-release checksum spot check) is the
  next mandated execution. Glyph ☐ UNCHANGED — it flips only at the
  S2.11 results gate.**
  **Stage progress (Execution 19, 2026-12-05; details in
  PROJECT_MEMORY §2 + the session log
  `session-log/2026-12-05-s2-impl-stage29.md`): S2.9 EXECUTED AS AN
  AUTHORIZED RELEASE — the tag `v0.6.3` created at main HEAD
  `d18b8fb` (target verified before the push; remote-verified via
  ls-remote + API) and pushed; release.yml triggered (run
  47526997265) but the watch reached TERMINAL FAILURE — 10/11
  executed jobs success (lantern-box ×4, windows ×3, macos ×2
  attempt-1 green — the S2-R17 variance protocol not applicable,
  android), the **Linux job FAILED (upstream zxing-cpp dependency
  drift: 3.2.1, sdist-only for cp310 since 2026-12-03, resolves for
  the ubuntu:22.04 container's Python 3.10 → source build → missing
  python3.10-dev headers; deterministic, proven; NOT a repo
  regression — v0.6.2 predates the drift)**, Publish skipped —
  NO release, NO assets, NO checksums published. Per the execution
  instruction's §2 the release STOPPED for OWNER REVIEW (three
  remediation options recorded in the session log; no authorized
  in-execution correction exists for this class; the tag NOT
  replaced; no workflow alteration; no re-run outside the variance
  class). S2.10/S2.11 BLOCKED behind the owner review. Glyph ☐
  UNCHANGED — it flips only at the S2.11 results gate.**
  **Stage progress (Execution 21, 2026-12-06; details in
  PROJECT_MEMORY §2 + the session log
  `session-log/2026-12-06-exec21-zxing-cpp-remediation-and-release.md`):
  S2.9 RE-EXECUTED AND COMPLETE VIA THE OWNER-AUTHORIZED OPTION A
  REMEDIATION — the cap `zxing-cpp>=2.1,<3.2` committed at
  `9b9b9ad` (requirements.txt + pyproject.toml ONLY; validated: the
  resolution matrix = Execution 20A confirmed with zero
  contradiction, a real `pip install -e .` resolved 3.1.1, QR
  interop 6/6 + the functional/regression battery 9/9 (the #1205
  class does not reproduce on 3.1.1), full suite 853+13/0, integrity
  20/20; main CI 47623837172 7/7 with the 3.1.1-wheel evidence in
  the job logs), the v0.6.3 tag REPLACED at the remediation commit
  (the original `d18b8fb` target + the failed run 47526997265
  preserved un-rewritten in the records), and the replacement-tag
  release run 47624290517 **12/12 SUCCESS — THE v0.6.3 RELEASE IS
  PUBLISHED** (13 assets, not draft/prerelease; ALL 13 SHA-256
  independently verified against the body's Checksums section; the
  D5.4 spot check PASS; the Linux onedir's zxing-cpp non-bundling =
  the unchanged accepted v0.6.2 shape). S2.10 (close-out + backup)
  and S2.11 (the results gate) remain to be executed. Glyph ☐
  UNCHANGED — it flips only at the S2.11 results gate.**
  **Stage progress (Execution 22, 2026-12-06; details in
  PROJECT_MEMORY §2 + the session log
  `session-log/2026-12-06-exec22-s2.10-release-close-out.md`):
  S2.10 COMPLETE — the release close-out per runbook §5: the
  project-state record updated to the published-and-verified v0.6.3
  release; the S2.10 session log appended; the production backup
  created with the exact runbook command (the close commit
  `fa4a14b` pushed + CI-confirmed 7/7 FIRST, the cleanroom
  reconciled to it — the entry-#27/#57 ordering lesson;
  `PC_BACKUP_ALLOW_PRODUCTION=1 scripts/sandbox_backup.sh "release
  v0.6.3"` → exit 0; **manifest entry #58** on `sandbox/backups`,
  backup commit `4e9f38a`, repo HEAD `fa4a14b`, main_push ok, branch
  push ok — verified ON the backups branch); all six standing
  matrices re-run serially **20/23/25/19/26/9 = 122/0**, zero skips
  (the release-runbook event-backup standing trigger). S2.11 (the
  results gate) remains — separate owner authorization required.
  Glyph ☐ UNCHANGED — it flips only at the S2.11 results gate.**
  **Stage progress (Execution 23, 2026-12-06; details in
  PROJECT_MEMORY §2 + the session log
  `session-log/2026-12-06-exec23-s2.11-results-gate.md`): S2.11
  EXECUTED — THE S2 RESULTS GATE: CONSENSUS REACHED at iteration 1
  (Red Team PROCEED-WITH-FINDINGS / Devil's Architect
  PROCEED-WITH-FINDINGS / Ship Steward PROCEED; zero criticals, zero
  blocks). Record:
  `memory/consensus-log/2026-12-06-s2-results-gate.md`. All three
  roles independently reproduced the baseline (suite 853+13/0,
  integrity 20/20, matrices 122/0) and verified the release evidence
  end-to-end (12/12, 13 assets, 13/13 digest matches, the D5.4 spot
  check re-executed by download); every ledger-row resolution held
  under hostile re-execution; the #19 exclusion held (zero scripts/
  commits across the 33-commit S2 line); no pre-recording found.
  Findings all dispositioned: the PROJECT_MEMORY baseline-contract
  refresh FIXED in-commit (Arch-F1/RT-m1), ledger row #20 FILED for
  the zxing-cpp cap-lift condition at S6 (Arch-F2), the runbook §2
  transcription re-stamped (Arch-F3), the bump-commit eighth-file
  phrasing corrected with reason (RT-m2). The glyph flipped ☐→☑ in
  the SAME commit as the backing record per the closure
  choreography. S2 CLOSED. Residuals tracked: the post-release
  device-QA follow-up (row #1) stays open; #5/#15 → S5;
  #8/#17/#18 + the dependency-bump fold + row #20 → S6; #19 → the
  next module-touching gate. S3 NOT started (blocked by S6;
  separate owner authorization required). Post-push confirmed (the
  postscript): CI **47655557406, 7/7 on `516d4f2`** (the ubuntu leg
  865+1 from the job log); the event backup **entry #60** (backup
  commit `9bebff9`, git_head `516d4f2`) after the in-session **#59
  stale-cleanroom-head deviation was disclosed and remediated** (the
  backup's cleanroom REPO operand had not been reconciled — the
  entry-#48/#57 ordering-lesson class; the chain append-only, #59
  preserved with the deviation disclosed in the #60 message); the
  six matrices re-run **122/0**.**
- ☐ **S3. Bond server packaging + docs** — one-command self-host
  (docker image or static binary), token guidance. **Blocked by S6**
  (security review): do not promote the attack surface before
  reviewing it.
- ☐ **S4. Split-tunneling parity on Android** (per-app exclusions
  exist; verify site/IP rules parity with desktop)

## Mid term (each gets its own gate before starting)

- ☐ **S5. Accessibility pass** — keyboard nav, screen-reader labels,
  "accent not detected" UX for KDE/XFCE (deferred findings #5 and
  #15 — the Windows accent-fallback hardening joins this pass)
- ☐ **S6. Security/threat-model review** — helper privileges, DNS
  server surface, blocklist download chain, **backup-branch tamper
  evidence (deferred finding #8: second remote or manifest
  entry-count continuity check)**, **bond server exposure
  (must gate or accompany S3's packaging work — do not promote the
  attack surface before reviewing it)**, **the account/auth chain
  (G1-iter6 Architect minor #5): credential storage at rest (keyring
  + the chmod-0600 JSON fallback), TOTP secret storage, session
  persistence, the browser-scrape login relay, API TLS
  verification**; **the DEPENDENCY-BUMP FOLD (decision #24 D2,
  2026-11-29): the 54 dependabot vulnerabilities GitHub reports on
  the default branch (4 critical / 34 high / 16 moderate;
  dependabot PR branches exist, none merged) ride THIS stage's
  gate — triage the advisories, land the bumps, and verify as part
  of the security pass; nothing bumps sooner absent a further
  owner order**; the bash→Python port of the backup
  merge/alarm/guard core is stage **S8** (split out at G1-iter6,
  decision #19; corrected at G1-iter6-i2 — Architect major #3):
  ledger row #9, the property-based exit criterion (decisions
  #19b/#20 — the allowlist inversion mandated), the repo-resident
  matrices, and ledger #12 (port-time per-lane mechanism audit)
  ride S8's own gate
- ☐ **S7. Legacy-stack sunset decision** — Python 3.8 is EOL; decide
  keep/drop for the PySide2-Qt5 / PySide6-6.2 legs (every UI change
  pays the compat tax until decided). Decision due by v0.7 — S2's
  deferred-#3 fix must (and does, per its plan) specify legacy-leg
  behavior that works without Qt ≥6.5 signals.

## Long term / candidates

- ☐ WireGuard native kernel module support on Linux (performance)
- ☐ Multi-hop chaining (Proton Secure Core behaviour)
- ☐ Auto-updater story for desktop packages — deferred, but stale VPN
  clients are a **security** liability, not just convenience
  (deferred-findings #6); revisit after S7
- ☐ Localization (i18n) infrastructure

## Parking lot (explicitly deferred, with reasons)

- Copilot PR review automation — instructions staged, but no PRs to
  review yet; revisit when a PR arrives.
- Play Protect/Play Store listing — outside repo scope for now.
