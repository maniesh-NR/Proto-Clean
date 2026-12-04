# Adversarial Consensus Gate (mandatory for every stage)

Status: **ACTIVE** — directed by the project owner on 2026-11-13.
Every stage of work — past-work assessment, roadmap planning, feature
implementation, release — must pass this gate before proceeding.

## Principle

No single agent grades its own homework. Independent adversarial
agents examine the work; only unanimous independent verdicts of
PROCEED unlock the next stage. Findings are fixed (not waved away)
and the gate re-runs on the fixes.

## Roles (launched in parallel, no shared context)

| Role | Mandate | Biases toward |
|---|---|---|
| **Red Team** (attacker) | Break the work: find bugs, regressions, security/privacy holes, untested paths, requirement gaps | BLOCK |
| **Devil's Architect** (critic) | Challenge design and roadmap: wrong abstractions, hidden coupling, maintenance cost, "will this scale/last" | BLOCK |
| **Ship Steward** (quality) | Protect delivery: test coverage vs baseline, CI matrix impact, docs/memory accuracy, release risk | BLOCK |

Each agent MUST return a structured verdict:

```
VERDICT: PROCEED | PROCEED-WITH-FINDINGS | BLOCK
CRITICAL: [list or none]   — must-fix before proceeding
MAJOR:     [list or none]   — must-fix in this stage or explicitly deferred w/ reason
MINOR:     [list or none]   — fix-or-file
```

## Consensus rule

- **Consensus = all agents independently return PROCEED or
  PROCEED-WITH-FINDINGS** after findings are addressed (fix, or
  defer with an explicit recorded reason a steward accepts).
- One BLOCK = no consensus = the stage does NOT proceed. Fix and
  re-run the gate.
- Agents must not see each other's verdicts before publishing their
  own (independence). The orchestrator collects, then reconciles.
- **Iteration cap: 2.** If consensus is not reached after the second
  iteration, the stage halts and the decision escalates to the
  project owner (with both iterations' records). Re-runs happen only
  after fixes; every re-run counts against the cap and is recorded.
- **Owner-side escalation rule (adopted G1-iter6, Architect major
  #3):** when TWO consecutive cap-exhaustions on the same stage are
  concentrated in one subsystem (five of five S1 gates were decided
  by backup/harness findings while the stage's deliverable stayed
  green), the owner's escalation options DEFAULT to SPLITTING that
  subsystem into its own stage with its own gate (closing the parent
  stage on its deliverable once that deliverable's own findings are
  fixed) rather than another same-scope re-gate — the re-gate ladder
  is how S1 accumulated five cap-exhaustions. The split is recorded
  as a roadmap edit + a decision-log entry; a fresh gate may still be
  ordered, but it must be justified against the split default.
- **No pre-recording gate outcomes.** A gate's result is written only
  after the independent verdicts return — a session log or roadmap
  line that asserts a consensus before it exists is an audit-trail
  violation (G1-iter2 caught exactly this).
- Every gate record **pins the reviewed commit SHAs** and lists each
  finding's resolution (fixed / deferred with ledger entry /
  accepted with reason). Deferred findings go to
  `memory/deferred-findings.md` and are re-examined at the next gate.
- Verdicts are judged against the **current test baseline** (**853+13
  local** on an rsync-bearing machine at the time of writing — the
  769+9 Stage-6-closure baseline + the eight net PR #10
  bond-arrival-order regression lanes, verified at the merge commit
  `3e1bde2`, + the five ledger-#13 wrong-top-level-type settings
  fallback lanes (the first S2.2 fix commit, 2026-12-04), + the 56
  S2.3 lanes (2026-12-04: the 34-lane `tests/test_painter_allowlist.py`
  painter allow-list + raw-hex scanner battery + the 22
  `_hex_to_rgb`-hardening lanes in `tests/test_md3.py`), + the 14
  S2.4 ledger-#3 lanes (2026-12-04: the accent-probe cache +
  invalidation + `_restyle` listener-wiring battery in
  `tests/test_material_you.py` — 10 headless lanes pass locally, the
  4 Qt-gated flip lanes skip on the no-Qt sandbox), + the 1 S2.5
  ledger-#4 lane (2026-12-05: the flatpak-manifest finish-args lint
  `test_flatpak_manifest_finish_args_carry_dconf_talk_name` in
  `tests/test_harness_integrity.py` — JSON validity + the dconf
  talk-name + the exact-set security-surface pin; platform-
  independent, passes headless), + the 4 S2.6 lanes (2026-12-05: the
  three-lane `tests/test_contrast.py` WCAG contrast property battery —
  the reference-value pins, the corpus-shape determinism lane, the
  4,800-check corpus lane — + the release-side version-agreement
  extension `test_release_side_version_strings_agree` in the
  integrity suite, the S-M3-i2 all-seven-files extension; all four
  platform-independent, pure Python, Qt-free); 865 per
  POSIX CI leg / 708+158 windows, CI CONFIRMED at the S2.6 heads:
  runs 47402757871 at `cd71f56` (the S2.6 test commit) and 47403526282
  at `b8ad514` (the checksum-workflow commit), both 7/7 legs, API +
  job-list + per-leg verified, 865+1 on all four POSIX legs /
  708+158 windows (the
  861/704+158 S2.5 figures + 4 platform-independent lanes); the
  S2.5 figures were CI CONFIRMED at the S2.5 head:
  run 47392147316 at `d44ee87`, 7/7 legs, API + job-list + per-leg
  verified, 861+1 on all four POSIX legs (the
  860/703+158 S2.4 figures + 1 platform-independent lane); the
  S2.4 figures were CI CONFIRMED at the S2.4 head:
  run 47382122281 at `0e16b88`, 7/7 legs, API + job-list + per-leg
  verified, 860+1 on all four POSIX legs (the
  846/689+158 S2.3 figures + 14 platform-independent lanes; the
  S2.3 figures were CI CONFIRMED at run
  47335056198 at `ccf601c`, 7/7 legs, API + job-list + per-leg
  verified, 846+1 on all four POSIX legs — the
  790/633+158 S2.2 figures + 56 platform-independent lanes;
  CI CONFIRMED at both S2.2 heads: runs 47287391987 at `4521cb6` and
  47288403315 at `293ff49`, both 7/7 legs, API + job-list verified,
  790+1 on all four POSIX legs; the 785
  figure was CI-verified on the PR head
  `e821dff` and the merge commit, runs 47065015819 / 47066126281 /
  47066889928 + 47079311252, all 7/7 legs); the
  Stage-5-uptake figure was 777/leg, run 46735848910, and the
  landed Stage-5 line 776/leg, run 46701633223 — historical; the landed Stage-5 shim-contract lanes added 5
  (battery 27 → 32) and the Stage-5 uptake's remote-plumbing
  redaction-parity lane adds 1 (battery 32 → 33) — the S8 STAGE-3a
  module battery added 19, the S8 STAGE-3b lanes +5 net, the S8
  STAGE-3c E34 twin +1, the 3c defect-fix lanes +2, the S8 STAGE-4a
  matrix ports +6, the S8 STAGE-4b push-time-recan lanes +2; the
  4b-uptake line was CI-verified 771/leg, run 46593142995, 7/7 legs,
  API-verified 2026-12-01; see
  `memory/00-project-state.md` for the live number).
- **Fix-cycle doc checklist (G1-iter5, after the same stale-baseline
  class recurred in THREE consecutive gates — G1-iter4 A-m6,
  G1-iter4-i2 A-m4/S-m1, G1-iter5 A-m3/S-m1-3):** every fix cycle
  refreshes, in the SAME commit as its remediation — (a) the
  baseline parenthetical HERE, (b) `00-project-state.md` numbers and
  CI confirmations (replace "to be confirmed" hedges once CI ran),
  (c) `02-lessons.md` baseline lines, (d) the backups-README table
  labels (script version, manifest key wording), (e) re-runs ALL
  the verification matrices (harness/backups/matrices/verify_backup_
  v5/v6/v7/v8/v9… — repo-resident since G1-iter6), not just the new
  one — the v5 E4 lanes sat stale through an entire gate because
  nobody re-ran the old matrix after v6 changed the behavior it
  probes, and the v8 E20 demo's patch anchor drifted silently through
  the v9 rework until the re-run caught it, (f) mutation
  probes of PATH-GUARD lanes patch BOTH SIDES — the guarded constant
  (PROD_CHECKOUT / default REPO / SANDBOX_HOME) AND every test lane
  that references the real protected path — or run only where the
  production path does not exist. A guard deliberately broken by
  mutation lets the lane's production-path reference through, and a
  one-sided constant patch NEUTRALIZES the refusal for every other
  real-path lane (the seq-10 and seq-1'/2'/13 incidents, G1-iter5 /
  G1-iter5-i2). **Extended at G1-iter6-i2 (the sixth incident,
  Steward minor #2):** probe batteries snapshot the WORKING TREE over
  a history clone (`git clone` + `rsync --delete` overlay), never
  bare HEAD — a probe clone taken while the fix sits uncommitted
  re-creates the one-sided patch structurally, and the fix that
  saves you (derived lanes) is exactly the part the stale clone
  lacks; patch anchors verify LOUDLY (a missing anchor is an
  inconclusive probe, never a silent skip); and a debug re-run of a
  failing production-touching probe is itself production-touching —
  re-check containment before re-running.

## Record

Every gate run writes `memory/consensus-log/<date>-<stage>.md`:
roles launched, verdicts verbatim, findings with resolutions, final
consensus decision. No record = gate didn't happen.

**Record format (adopted 2026-11-14, after G1-iter3-i2 found the
glyph integrity check passing on a pre-recorded ☑; REDESIGNED
2026-11-16 after G1-iter4-i2 proved the hardened check was still
incidence-based):** every gate record carries a `Stage: S<n>`
declaration line naming the stage(s) it gates (REQUIRED for records
dated on/after 2026-11-16 — a record backs only the stages it
DECLARES, never stages it merely mentions in prose, and stage-id
matching is exact: a record for S20 does not back S2) and exactly one
machine-parseable closure line:

```
FINAL OUTCOME: CONSENSUS REACHED
```
or
```
FINAL OUTCOME: NO CONSENSUS — <short reason>
```

Closure-line rules (all machine-enforced in
`tests/test_harness_integrity.py`, whose forgery suite
self-falsifies the check against ten violation classes):
- the line is LINE-ANCHORED at column 0, the ONLY such line in the
  record, and the record's LAST non-empty line — a mid-record line
  is prose, not outcome, and a record must not end with a fenced
  example (fenced code blocks are stripped before analysis: format
  examples inside fences are documentation and never count);
- the record's effective date is the LATER of its filename and its
  `Date:` header; records dated on/after 2026-11-14 must carry
  exactly one closure line, and records dated on/after 2026-11-16
  must declare their stage(s);
- UNDATED records never back anything (no date in filename or
  header = no closure authority);
- a multi-iteration record carries the LATEST gate outcome as its
  single closure line — when an iteration concludes, any interim
  closure line from the previous iteration is REWRITTEN to prose
  (that iteration's outcome stays in the verdict prose and git
  history; the G1-iter4 record demonstrates the pattern).

It is written ONLY after the independent verdicts return. A roadmap
stage may be marked done (☑) only if a record that DECLARES it
carries `FINAL OUTCOME: CONSENSUS REACHED` under all the rules above.
Cap-exhausted gates record
`FINAL OUTCOME: NO CONSENSUS — iteration cap reached` and escalate to
the project owner; a fresh gate may then be ordered by the owner on
the remediation commit (the G1 → G1-iter3 precedent).
**Record-before-fix-cycle (adopted G1-iter6-i2, Architect minor
#4):** a gate's iteration-1 record lands in its OWN commit BEFORE
the fix cycle starts — the verdicts, findings and an interim
closure line first, the remediation in the next commit. A context
loss mid-cycle then never needs a reconstruction (the G1-iter6
provenance disclosure is the counterexample that adopted this); the
interim closure line rewrites per the multi-iteration rule when the
next iteration concludes.

**Closure choreography (adopted 2026-11-16, G1-iter4-i2 Architect
minor #8):** when a gate reaches consensus, close it in THIS order,
in ONE commit: (1) verdicts recorded in the gate record; (2) the
FINAL OUTCOME line written/rewritten as the record's last line; (3)
the roadmap glyph flip (◐→☑) lands in the SAME commit as its backing
record — a glyph flip NEVER precedes its backing record in any push;
(4) project state + session log updated; (5) commit + push main;
(6) event backup (`scripts/sandbox_backup.sh`, opt-in). The integrity
test enforces (3) mechanically.

## Scope of review per gate

- The **current stage's** diff/plan (implementation vs stated intent)
- **Regression risk** against the test baseline (see
  `memory/00-project-state.md` for the live number) and CI matrix
- **Work done so far** (retrospective drift, tech debt, doc rot)
- **The roadmap** (sequencing, missing stages, unrealistic items)
