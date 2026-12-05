# Decision Log (ADR-lite)

Format: **decision** — context — date. Newest last.

1. **Clean-room GPL-3.0 implementation** — the project re-implements
   ProtonVPN client behaviour from scratch (no upstream code), so
   GPL-3.0 with no proprietary dependencies. (project start)

2. **PySide6 primary, PySide2-Qt5 fallback via `qtcompat`** — keeps
   legacy distro Pythons (3.8) supported; CI has dedicated legacy legs.
   (early)

3. **Qt-free-at-import `ui/md3.py`** — the MD3 color engine works on
   plain hex strings/dicts so the test suite can validate color math
   headlessly (no Qt binding import needed). (v0.6.x theming work)

4. **HCT approximated via CIELAB** — Google's material-color-utilities
   is Apache-2.0 and its HCT solve is complex; we approximate HCT→sRGB
   as HCT→CIELAB→XYZ(D65)→sRGB with binary-search chroma clamping.
   Good perceptual fidelity, no dependency, GPL-clean. (v0.6.x)

5. **Blocklist defaults = uBlock Origin out-of-the-box set** — parity
   with the most widely-trusted consumer default; verified 1:1 against
   `gorhill/uAssets` assets.json. (v0.6.2, PR #2)

6. **Bond chunk retry on next member, seq advances only on confirmed
   send** — flushes out the "adapter dies mid-send kills the stream"
   bug; premature seq advance left a permanent reassembly gap.
   (2026-11-07, `53afc6c`)

7. **Desktop bond E2E strategy: real on Linux, discovery-replayed +
   real sessions on macOS/Windows, CI-native everywhere** — CI runners
   provide real sources on all three OSes (Windows via the
   primary-address fallback for its strong host model); skip counts
   compared before/after prove nothing silently skipped. (2026-11-07)

8. **Event-driven backups, not interval-driven** — backups run as the
   LAST step of every execution plan / prompt output, pushed to the
   `sandbox/backups` branch; `harness/` memory itself lives on `main`.
   (2026-11-13, per project owner directive)

9. **Adversarial consensus gate for every stage** — independent
   adversarial-agent roles must all return PROCEED (findings addressed)
   before any stage proceeds; verdicts recorded in
   `memory/consensus-log/`. (2026-11-13, per project owner directive)

10. **Material You = MD3 + dynamic color seed** — the desktop derives
    the whole scheme from a seed (brand green / OS accent / custom);
    Android uses `dynamicColorScheme()` on 12+ with the Proto palette
    as fallback. **Defaults diverge by platform, deliberately** (amended
    at gate G1): desktop defaults to brand green (OS accents are a
    weaker identity signal there and detection is DE-dependent);
    Android 12+ defaults to wallpaper dynamic color (the platform
    convention users expect). Either is a one-tap setting away.
    (2026-11-13)
11. **Backup script v2: append-only, worktree-isolated** — the first
    design (manifest self-recording its commit SHA via amend +
    force-push, writing state into the main checkout) was BLOCKED by
    the G1 gate: it could leak secrets, brick itself on one transient
    push failure, and dirty main's tree into release commits. v2
    builds all state inside a temporary worktree on the
    `sandbox/backups` branch, one plain commit per backup, never
    rewrites history, secret-scans twice, and serializes with a lock.
    (2026-11-13, G1)
12. **Credentials never live in scripts** — poll/release helpers read
    the token from `GITHUB_TOKEN` or the git remote. Any script that
    could be copied by a backup/collect flow gets a secret scan with
    hard failure. (2026-11-13, G1 — near-miss, nothing leaked)
13. **Chroma model is a deliberate M3 variant** — `scheme_from_seed`
    keeps muted seeds muted: primary chroma `min(seed_chroma, 48)`
    rather than Google tonal-spot's flat 36 (which would boost a muted
    seed like GNOME slate to full color). Contrast is tone-driven and
    unaffected (the G1-iter3 Architect ad-hoc ran the planned S2
    contrast property test: 4,000 checks, worst 6.42:1). Documented in
    the `scheme_from_seed` docstring. (2026-11-13, G1-iter3)
14. **Backup script v4: self-testing scan + test isolation** — G1-iter3
    proved by execution that v3's canary self-test missed 3 of 7
    pattern alternations and never exercised the production grep
    invocation (a flag drift left it blind), and that env overrides
    did not control the push target (a test run against a clone of the
    real repo pushed test commits toward github — reproduced
    accidentally during fix-cycle verification, disclosed in the
    consensus log). v4: one scan function everywhere, per-alternation
    canaries through that function, exit-6 production-origin guard for
    any override run, atomic locks, manifest recovery from git
    history, divergence auto-merge with manifest union, harness/
    refresh per checkpoint, 2+-failure main-push alarm. Machine-checked
    by tests/test_harness_integrity.py. (2026-11-13, G1-iter3)
15. **Gate caps escalate; remediation does not equal closure** —
    G1-iter3 exhausted its 2-iteration cap with a Red Team BLOCK on
    iteration 2 (scan-coverage critical on the harness/ refresh
    surface, proven by execution; plus isolation, alarm and GIT_TRACE
    majors). Per the process doc the stage halts and escalates to the
    owner; all findings were remediated and scratch-verified in the
    same cycle (full-harness scan coverage, any-target production
    refusal, branch-push streak alarm with `prev_branch_push` manifest
    field, GIT_TRACE unset + stderr redaction, per-field identity
    fallback, shaped-filename tree exclusion), but S1 is NOT closed: a
    fresh gate (G1-iter4) ordered by the owner must re-judge the
    remediation commit. Alongside: consensus records now carry a
    machine-parseable `FINAL OUTCOME:` line, and a roadmap ☑ requires
    a `FINAL OUTCOME: CONSENSUS REACHED` record naming the stage
    (enforced by tests/test_harness_integrity.py). (2026-11-14,
    G1-iter3-i2)
16. **Backup script v5: production is opt-in; the guard normalizes;
    the merge never takes remote content** — G1-iter4 proved by
    execution that v4's production-as-default caused two accidental
    production pushes across two gates (manifest seq 3 and 5), that
    the exit-6 guard was a spelling blocklist (case/:443///scp
    variants reached github in scratch), that the branch-push alarm
    froze under persistent unreachability, that the divergence
    content-merge pushed unscanned remote content (and a poisoned
    manifest then bricked every future run), and that the
    FINAL-OUTCOME machine check was satisfied by its own documentation
    prose. v5: production requires `PC_BACKUP_ALLOW_PRODUCTION=1`
    (refusal exit 6 before any action otherwise), TEST runs refuse
    every github host however spelled (canonicalized compare), the
    branch-push streak counts failed pushes even unreachable,
    divergence merges take `-s ours` + a sanitized manifest union +
    a pre-commit re-scan, every push is captured and
    credential-redacted (TRACE2 family unset), shaped names are
    excluded and counted across all of harness/, inputs are validated,
    both rsyncs are checksummed, and the FINAL-OUTCOME check is
    line-anchored, exactly-one and self-falsified. (2026-11-15,
    G1-iter4)

17. **Backup script v6 + gate-record authority model (G1-iter4-i2,
    2026-11-16).** Defenses are PATTERN-matched, never enumerated:
   the trace/config env scrub sweeps every `GIT_TRACE*` variant plus
   `GIT_CURL_VERBOSE` and git's env-config injection
   (`GIT_CONFIG_KEY*`/`VALUE*`/`COUNT`/`PARAMETERS`) off the live
   environment; the github refusal matches the target HOST against
   `github.com|*.github.com` (every subdomain) after canonicalization.
   Overrides are ALL-THREE or NONE (a partial set refuses exit 2) and
   a TEST run never operates on the production checkout. EVERY push
   — main and branch — goes through a guarded helper with userinfo +
   token-shape redaction. The divergence-union scrub covers dict keys
   as well as values. Gate-record authority is DECLARATION-bound: a
   record carries `Stage: S<n>` lines, its closure line is its last
   non-empty line after fence-stripping, undated records back
   nothing, and stage matching is exact — replacing the
   incidence-based check the G1-iter4-i2 Red Team forged four ways.
   Closure choreography (verdicts → closure line → same-commit glyph
   flip → state/session docs → push → event backup) is defined in
   `process/adversarial-consensus.md`. (2026-11-16, G1-iter4-i2)

18. **Backup script v7 + the harness subsystem's bounded exit
    criterion (G1-iter5, 2026-11-19).** The v7 remediations (every
    one executed end-to-end in scratch before commit):
    empty-credential URL spellings (`https://@github.com/…`,
    `github.com:/…`, scp `git@github.com:/…`) normalize away in
    `_norm_url`; the production-path compares are PHYSICAL (`pwd -P`
    + leading-`//` collapse) and cover the push TARGET (and its
    `.git`), not just the repo operand; the push target is RESOLVED
    the way git resolves it (`remote get-url --push` for remote
    names, `ls-remote --get-url` for URL/path operands —
    insteadOf-aware) before it is judged; `GIT_CONFIG_GLOBAL` and
    `GIT_CONFIG_SYSTEM` join the pattern env scrub (config-by-FILE
    injection via env is inert); every pre-push `git add` is followed
    by an INDEX re-scan (`git grep --cached` — anything committed was
    staged and scanned); the scrub is mutation-covered by a
    zero-trace-lines observability lane; and the ☑-backing check
    gained stale-consensus withdrawal (a newer non-consensus record
    retracts the glyph) plus the id-less-☑-outside-Shipped rule.
    Alongside (the Architect's bounded-exit recommendation, adopted):
    (a) the bash script's capability set is FROZEN — only
    refusal-class fixes and port prep until the port; (b) the
    merge/alarm/guard core ports to a tested Python module BEFORE
    S2's stage gate (the 16 machine tests + the 112 matrix checks
    across v5–v9 — repo-resident since G1-iter6 — pin the behavior
    to port better than it will ever be pinned again); (c) a FROZEN residual-threat list
    (backups README) bounds what future gates judge against — each
    gate no longer re-derives the attack surface from scratch, and
    adding to the list requires a gate finding. (2026-11-19,
    G1-iter5)

19. **Harness subsystem split + the port's PROPERTY-based exit
    criterion (G1-iter6, 2026-11-19).** Five consecutive S1 gates
    closed at their caps, every closing finding concentrated in the
    backup/harness subsystem while the stage's deliverable (Material
    You) stayed green and fully ledgered — the monolithic stage let a
    subsystem hold the deliverable hostage (G1-iter6 Devil's
    Architect major #3, remediated same cycle). (a) **S1 closes on
    its deliverable** (Material You verified green across five gates;
    residual items ledgered to S2/S5); the harness subsystem — the
    backup script port, its property re-specification, the matrix
    upkeep — becomes its own roadmap stage (**S8**), gated before
    S2's stage gate (the decision-#18 port schedule, now with its own
    gate). (b) **The port's exit criterion is PROPERTY-based, not
    behavior-preserving** (Architect major #2): a TEST run addresses
    ONLY local absolute filesystem paths, physically disjoint from
    the production checkout (containment, not equality); production
    is opt-in; nothing exits the machine in TEST mode. The port must
    EVALUATE the allowlist inversion (v9's denylist+refusal families
    exist because TEST mode retains any-host capability that no
    consumer uses — every legitimate TEST lane pushes to a local
    scratch bare); the frozen residual list then shrinks by gate
    finding. (c) **Identity single-sourcing is part of the exit**:
    the guarded identity derives from the script under test
    (machine lanes already do, G1-iter6; the port's config must make
    the one-sided-patch accident structurally impossible — Architect
    major #1). (d) The owner-side escalation default (split after two
    consecutive subsystem-concentrated cap-exhaustions) is recorded
    in `process/adversarial-consensus.md`. (2026-11-19, G1-iter6)

20. **The port ADOPTS the allowlist inversion — the evaluation
    becomes a named S8 pre-gate deliverable, not a clause
    (G1-iter6-i2, 2026-11-19).** Decision #19b's "EVALUATE the
    allowlist inversion" was a hedge (G1-iter6-i2 Devil's Architect
    major #1): the criterion's first clause — a TEST run addresses
    ONLY local absolute filesystem paths — already IS the inversion,
    semantically; "nothing exits the machine in TEST mode" is
    mechanically testable only under it (feed a non-local operand,
    expect refusal — a matrix lane, not a prose argument); and every
    denylist-family bypass across six gates (percent-encoded hosts,
    `ext::` transports, `:22:` spellings, raw-IP, trailing dots,
    multi-@ userinfo, pushInsteadOf, includeIf-conditional config,
    the fetch side of named remotes) was a spelling chase the
    inversion makes structurally impossible. (a) S8's exit criterion
    now MANDATES: TEST mode addresses ONLY local absolute filesystem
    paths, physically disjoint from the production checkout;
    production is opt-in; the denylist refusal families retire as
    their matrix lanes convert to allowlist lanes. (b) The evaluation
    survives as a NAMED S8 pre-gate deliverable: a written
    adopt/reject decision carrying the consumer inventory (the
    "every legitimate TEST lane pushes to a local scratch bare"
    claim, re-verified at the port) — a REJECTION requires an owner
    decision at S8's gate, not prose. (c) The v10 both-directions
    judgment and the residual list's third-party-egress entry
    (backups README item 1, added by the same gate finding) document
    exactly what the inversion closes. (2026-11-19, G1-iter6-i2)

21. **Owner disposition of the G1-iter6-i2 escalation — the split
    default takes effect; S1 closes on its deliverable via a scoped
    closing gate; S8 activates for its pre-gate deliverables
    (2026-11-19).** Presented with the escalation at the pstack
    handoff (commit `89b1d70`), the owner instructed "Continue" —
    no override of the split default was ordered, so per the
    owner-side escalation rule (process doc, adopted G1-iter6) the
    decision-#19 split is OPERATIVE: S1 closes on its deliverable
    (Material You green through six gates, zero deliverable
    findings; residuals ledgered to S2/S5), and the harness findings
    are owned by S8's own gate. (a) **Mechanics of the S1 close:**
    the done-glyph flip requires a backing record declaring S1 that
    closes CONSENSUS REACHED (decisions #15/#17/#18,
    machine-enforced), and that record must be dated STRICTLY AFTER
    2026-11-19 — the iter6-i2 record (same date, NO CONSENSUS,
    declares S1) withdraws a same-date close under the fail-safe tie
    rule (G1-iter5 RT minor #1). The S1-closing gate is therefore
    scheduled for 2026-11-20+ on the remediation line (`7a13645` and
    later), per the G1→G1-iter3 fresh-gate precedent, SCOPED to the
    split: S1's deliverable closure, the split's boundary
    correctness, and this disposition's recording — NOT a
    re-judgment of the harness findings (S8 owns those; the narrowed
    scope is the fresh gate's justification against the split
    default). The roadmap title narrows to the deliverable at the
    flip, same commit (deferred #11). (b) **S8 activates now** for
    its named pre-gate deliverables (decision #20b): the written
    allowlist-inversion adopt/reject evaluation carrying the
    re-verified consumer inventory, and the S8 execution plan (port
    design; property-based exit criterion; identity single-sourcing;
    per-lane mechanism audit + CI-forcing decision per deferred #12;
    record sequence field per deferred #10). No gate outcome is
    pre-recorded. (2026-11-19, owner disposition on the G1-iter6-i2
    escalation)

22. **Owner disposition of the S8-PG1 escalation — a fresh pre-gate
    is ordered on the closing-remediation line, and the S1-closing
    gate runs FIRST (2026-11-25).** Presented with the S8-PG1
    cap-closure escalation (commit `865580e`, closing remediation
    landed with the record — documents only, no port code changed)
    and its three tabled options — (a) a fresh gate on the
    closing-remediation line per the G1→G1-iter3 precedent, (b)
    further splitting S8 (spec line vs port implementation), (c)
    owner-descoped S8→S2 ordering — the owner instructed
    **"D1:a, d2:a"**: **D1 = option (a)** — S8-PG1-iter3, a fresh
    pre-gate with its OWN 2-iteration cap, re-judging the two
    STAGE-1 deliverables (the allowlist-inversion evaluation + the
    S8 execution plan) as amended through the S8-PG1 closing
    remediation, pinned on the line `865580e` and later; **D2 = the
    S1-closing gate runs FIRST** (the first-listed sequencing
    option: S1-close before the S8 fresh gate), so the execution
    order is S1-closing gate → S8-PG1-iter3 → S2. The S1-closing
    gate's scope stays exactly as decision #21 defines it (the
    deliverable's closure + the split's boundary correctness + the
    dispositions' recording — NOT a re-judgment of the harness
    findings, which S8's own gate owns); the date constraint is
    satisfied (2026-11-25 > 2026-11-19, the iter6-i2 record's
    date). No outcome for either gate is pre-recorded; if the
    fresh gate again exhausts its cap, the escalation returns to
    the owner with the split/descope options re-tabled per the
    owner-side escalation rule. (2026-11-25, owner disposition on
    the S8-PG1 escalation)

23. **Owner disposition of the S8-PG1-iter3 cap-closure escalation —
    another fresh pre-gate is ordered, the owner's explicit override
    of the split default (2026-11-27).** Presented with the
    S8-PG1-iter3 cap-closure escalation (commit `253e01c`, closing
    remediation landed with the record — documents only, no port code
    changed; self-contained packet
    `session-log/2026-11-26-decision-23-packet.md`, prepared
    2026-11-26 by the owner-input-free session) and its three
    re-tabled options — (a) further split (land the converged spec
    fixes and start the port, where the parity-oracle question
    becomes an executed green/red fact per stage boundary, judged by
    the STAGE-6 closing gate — the split default's shape), (b)
    another fresh gate (must be justified against the split default —
    eight total cap-exhaustions across S1 + the S8 pre-gates), (c)
    owner-descoped S8→S2 ordering — the owner instructed **"d1:b"**
    (chat, 2026-11-27, alongside "Start the next session at 8PM
    UTC"): **D1 = option (b)** — **S8-PG1-iter4**, a fresh pre-gate
    with its OWN 2-iteration cap, re-judging the two STAGE-1
    deliverables (the allowlist-inversion evaluation + the S8
    execution plan) as amended through the S8-PG1-iter3 closing
    remediation and the 2026-11-26 post-cap completeness landing
    (`423230e`), pinned on the line `253e01c` and later. The owner's
    explicit order IS the justification against the split default
    that the owner-side escalation rule (process doc, adopted
    G1-iter6) requires — the rule binds the agent-side default, and
    the override is the owner's to make; the packet's recorded
    consequences for (b) stand acknowledged: documents-only again,
    the iteration-2 BLOCK is a jointly-unsatisfiable-pinning
    contradiction, and the fresh gate re-judges the same deliverables
    with the landed escape-shape / probe-dir material as its input.
    Per the owner's accompanying instruction, execution is scheduled
    for the one-time autonomous session at 20:00 UTC 2026-11-27,
    which also carries the standing
    implement-everything-owner-input-free directive. No outcome for
    S8-PG1-iter4 is pre-recorded; if it again exhausts its cap, the
    escalation returns to the owner with the split/descope options
    re-tabled per the owner-side escalation rule. (2026-11-27, owner
    disposition on the S8-PG1-iter3 cap-closure escalation)

24. **Owner disposition of the S8-PG1-iter4 cap-closure escalation —
    the SPLIT DEFAULT is ordered: the port starts; the dependency
    bumps fold into S6 (2026-11-29).** Presented with the
    S8-PG1-iter4 cap-closure escalation (commit `79fb4e2` — the
    third consecutive cap-exhaustion on the same pre-gate, options
    re-tabled per the owner-side escalation rule), the owner
    instructed **"d1:a"** plus **"Fold the dependency bumps into
    s6"** (chat, 2026-11-29, alongside the standing daily-session
    directive): **D1 = option (a)** — further split: START THE PORT.
    S8-PG1's pre-gate function is DISCHARGED (four gate rounds —
    S8-PG1, iter3, iter4 — judged the two STAGE-1 deliverables to
    convergence of the spec line; every iter4-i1 finding resolved in
    substance with the roles EXECUTING the amended spec, and the
    sole iter4-i2 BLOCK was a landing-placement defect of
    already-agreed pins, fixed in the closing remediation that
    landed with the record); the port stages (STAGE 3a → 5 of
    `harness/process/s8-execution-plan.md`) now execute per the
    amended plan with their per-stage-boundary verification (full
    suite + all six matrices + the module unit tests at each stage
    commit), and the parity-oracle question becomes an executed
    green/red fact per stage boundary, judged by the **STAGE-6
    closing gate** (S8's own gate, before S2's stage gate). The
    daily 20:00 UTC session chain resumes from the execution
    session per the owner's standing directive. **D2 = the
    dependency bumps fold into S6**: the 54 dependabot
    vulnerabilities GitHub reports on the default branch (4
    critical / 34 high / 16 moderate; dependabot PR branches exist,
    none merged — disclosed to the owner in the iter4 execution
    session log) are folded into S6's security/threat-model review
    scope; dependency-bump handling rides S6's own gate; nothing
    bumps sooner absent a further owner order. No outcome for any
    stage is pre-recorded (hard rule 7). (2026-11-29, owner
    disposition on the S8-PG1-iter4 cap-closure escalation)

25. **The STAGE-4b CI-forcing decision: PORTED-PYTEST-ONLY** — the
   E4-class stale-lane drift the deferred entry describes closes
   through the port, not through a second CI job: since STAGE 4a the
   ported suite runs the FULL matrix mechanism set (the guard
   spellings, the pattern parity, the extraction drivers, the
   planted-alias recan) on every CI leg of every run, so the
   between-gate window in which a matrix lane could silently rot no
   longer exists for any mechanism the battery carries. The bash
   matrices stay the outside-in oracle exactly as Arch-M5 pinned —
   re-runnable by hand on rsync-bearing machines, retiring BY the
   STAGE-6 closing gate's finding, never before it — and a dedicated
   bash-matrix CI job would spend a leg per run re-executing an
   oracle whose every mechanism the ported battery now carries and
   whose entrypoint lanes already drive the real script in CI.
   (2026-11-30, STAGE 4b — closes deferred #12)

26. **Owner chat directive executed: "review and merge PRs #4, #5
   and #6" (the S8 STAGE-3c/4a/4b delivery contract's first full
   cycle, 2026-12-01)** — the LEAD reviewed all three PRs with FULL
   independent verification on an rsync-bearing machine (the loop
   the rsync-less authoring sandboxes could not close: the 12
   entrypoint lanes and all six matrices executed locally at every
   verified head), then merged #4 → #5 → #6 in order, each as a
   MERGE COMMIT (not squash/rebase) to preserve the branch
   SHA↔CI-run evidence chains under the append-only discipline.
   Integration work the review forced, all on the PR branches
   pre-merge (the 4a/4b branches were cut from `f42373d`, BEFORE
   the two 3c defect fixes `db6b308`/`cc8de16` landed on #4's
   branch): the 4a UPTAKE (`6ad232a`) and the 4b UPTAKE (`8af2573`)
   merges of main — the 4b uptake's critical semantic merge re-applies
   the cc8de16 return-1 anomaly path to the MOVED `_alarms` — plus
   the MATRIX REMEDIATION (`21d8dcc`): a REAL review finding, the
   v10 E31 mechanism-demo lane still expected the PRE-4b unjudged
   landing and FAILED 8/1 on rsync-bearing machines under the
   push-time recan (the 4b landing's "matrices untouched" claim was
   wrong for that lane); the lane now pins the post-4b refusal,
   mirroring its pytest twin's `26f965d` update, check count
   preserved at 122. Every merged line CI-verified 7/7 (runs
   46474355137, 46588494107/46589332729, 46593142995/46596814669,
   and the main merge commits 46585257172/46590625153/46610104339);
   the macOS leg's single flake (the documented bond-desktop
   byte-blob class) recovered by the failed-job API re-run, as the
   documented pattern prescribes. Merged main verified at
   `fbb290e`: suite 763+9, integrity 18, matrices 122/0. The S8
   port chain now stands 3a→3b→3c→4a→4b LANDED; NEXT: STAGE 5
   (shim-or-retire, open decision 4), then the STAGE-6 closing
   gate. (2026-12-01, LEAD execution of the owner's chat directive)

27. **The STAGE-5 shim-or-retire decision: SHIM — the bash entrypoint
   stays as the thin compatibility layer over `backup_core.py`
   (2026-12-02, S8 STAGE 5 — closes the execution plan's open
   decision 4).** The plan's default lean was the shim, and the
   repository's actual architecture confirms it: after 3a–3c the
   ported core (guard/identity, state inventory, manifest append,
   divergence union, alarms) is ALREADY single-sourced in the module
   through the $0-relative fail-closed seam, and the module contract
   PINS the remaining bash surfaces (worktree/rsync/commit
   orchestration, the lock, CLI/env parsing, the secret scan +
   self-test, the env-scrub loop, the guarded push helpers with their
   parity-pinned sed redaction, the `_git` transport wrapper, the 4b
   push-time recan call sites) as the stays-in-bash compatibility
   layer — they are not duplicated business logic. RETIRE is
   rejected on the merits, not on file count: (a) all six bash
   matrices (122 checks) and every entrypoint-driving pytest lane
   invoke `scripts/sandbox_backup.sh`, and Arch-M5 pins the matrices
   as the outside-in oracle, re-runnable and green THROUGH the
   STAGE-6 closing gate — retiring their entrypoint before that gate
   destroys the gate's independence; (b) retirement's same-commit
   blast radius (the Arch-m6 set: the process-doc checklist item (e),
   the backups README, execution-plan-template FINAL STAGE, the
   closure choreography step 6, the release runbook's event-backup
   step, harness/README, plus every invoking test/matrix) buys
   nothing the shim does not already provide — the dual-implementation
   class is closed by the 3c cutover, verified mechanically by the
   Stage-5 thin-shim lane. The shim preserves the documented
   argument/env/exit-code/output contracts (0/2/3/4/5/6/7/8 + 1/128
   pass-through), the TEST/PROD separation, the TEST-mode-only hook
   delivery (PC_TEST_NEUTRALIZE / PC_TEST_CLOCK), and the fail-closed
   seam taxonomy. The decision is pinned mechanically: the Stage-5
   lanes in tests/test_backup_core.py prove no inline python / no
   heredocs / every python3 call through "$PC_MODULE" / the invoked
   subcommand set equals the module's dispatch set / the retired
   bash surfaces stay deleted / the module owns every state write /
   _alarms delegates with no bash streak arithmetic, plus the
   seam-resolution, hook-guard and exit-code contract pins and the
   forwarding/fail-closed behavioral lanes. The bash capability
   freeze (decision #18) ENDS with the port's landing at this stage —
   post-port changes ride the ordinary consensus gates; the matrices
   still retire BY the STAGE-6 gate's finding (or later), never
   before it, and checklist item (e) + the backups README keep
   pointing at them (the same-commit amendment obligation attaches
   only to a future retirement commit, should the gate order one).
   (2026-12-02, S8 STAGE 5)

28. **Owner chat directive executed: "implement recommendations" —
   the S8 STAGE-5 completion recommendations carried out and PR #8
   MERGED (2026-12-02).** The clean local battery (ALL SIX matrices
   in one consistent pass on an rsync-bearing machine, rsync 3.1.3 +
   git 2.30.2: 20/23/25/19/26/9 = 122/0, integrity 18, module battery
   + ported 38; the first-pass v8 17/2 was the disclosed 504 MB-rootfs
   "No space left on device" ENVIRONMENTAL failure, recovered — not a
   code defect); the CI-CONFIRMATION + LOCAL-BATTERY addendum
   `2417635` (run 46701633223 at `6c401eb` 7/7, 776+1 ×4 POSIX /
   619+158 windows, derivation confirmed exactly; CI re-confirmed 7/7
   at the addendum head, run 46710835606); the LEAD review of PR #8
   (docs + the five additive lanes only — no script/matrix/
   invocation-site change, no existing-test weakening) and its MERGE
   as a MERGE COMMIT `cffa1a8` (decision-#26 precedent, preserving the
   SHA↔CI-run evidence chains). The S8 port chain 3a→3b→3c→4a→4b→5
   now stands LANDED ON MAIN. STAGE 6 NOT run / NOT marked complete —
   the closing gate is NEXT; the matrices stay re-runnable and green
   THROUGH it, retiring BY its finding or later. (2026-12-02,
   execution of the owner's "implement recommendations" directive)

29. **The S8 STAGE-6 closing gate: CONSENSUS REACHED (2026-12-03) —
   the S8 port chain 3a→3b→3c→4a→4b→5→6 is COMPLETE.** Executed as
   its own session per the owner's standing directive (decision #24,
   the cron chain). Iteration 1 (record `04e380f`, on main
   `bb60794`, CI run 46743455542 7/7): three independent roles —
   Red Team BLOCK (two majors: the REPO-operand bind-alias face's
   "rides the STAGE-4b recan" closure claim is FALSE — the recan
   judges only $PUSH_URL; and the PC_SANDBOX_HOME face unjudged),
   Devil's Architect PROCEED-WITH-FINDINGS (the same two + the
   matrices' post-gate disposition must be closed by the gate's
   finding), Ship Steward PROCEED-WITH-FINDINGS (its SHA-pin major
   dissolved by API evidence — run 46735848910's head is `bfbd427…`,
   the repo records were correct, the orchestrator briefs carried the
   transposition; and its SANDBOX_HOME major: the Stage-5 disclosure
   ACCEPTED and DEFERRED with recorded reason). Record-before-fix-cycle
   honored (the iteration-1 record landed BEFORE the remediation).
   Remediation (PR #11, commit `a4b1215`, docs/comment-only, zero
   behavior change, MERGED at `c42c63f`): the four false claim sites
   corrected in place with dated markers; the two faces RESIDUAL-LISTED
   BY the gate's finding (README frozen items 7/8 + deferred-findings
   #17/#18, gate-before S6 security review); the plan's exit-criterion
   item 5 amended to the honest not-covered form; the six matrices
   RETAINED as the standing outside-in oracle with trigger/owner/
   rot-risk NAMED (retirement stays available to a later gate); the
   minors swept or filed (ledger #19). Battery at `a4b1215`: suite
   769+9 / 0 failed, integrity 18, matrices 122/0; CI 7/7 at the
   record commit (46965399392), the PR head (46967642809, first
   attempt) and merged main (46968442099, attempt 1). Iteration 2
   (three fresh roles): ALL THREE PROCEED-WITH-FINDINGS, 0 critical /
   0 major — the Red Team explicitly accepted the dispositions ("the
   security claim is now honest end-to-end"); the Steward certified
   the closure choreography. Roadmap S8 flipped ◐→☑ in the SAME
   commit as this record's closure (the machine-enforced rule).
   NEXT: S2 (release v0.6.3), whose adversarial pre-gate has not run.
   (2026-12-03, the S8 STAGE-6 gate session, cron job 558475)

30. **Owner disposition of the S2.7 halt-branch escalation — Finding
    #1 RE-SCOPED under owner-approved revised acceptance criteria;
    physical-device/emulator QA becomes a post-release follow-up, no
    longer a mandatory pre-release condition (2026-12-05).** Presented
    with the S2.7 halt-branch escalation (Execution 16, the 7/8
    ledger sweep with row #1 open; record in
    `session-log/2026-12-05-s2-impl-stage27.md` + the close commit
    `91beb78`/postscript `8578acc`) and its two named options — (a)
    provide the Android 12+ device/emulator QA environment so the D3
    manual QA record can be executed and row #1 cleared before the
    tag, or (b) an owner disposition re-scoping #1 — the owner
    explicitly selected **option (b), "Option B"** (owner instruction,
    2026-12-05, "Execution 17"): the original mandatory pre-release
    device/emulator requirement for ledger row #1 is SUPERSEDED by
    the following owner-approved revised acceptance criteria:
    (1) **source-code verification** — trace and verify the actual
    production code paths for Android dynamic-color acquisition, the
    settings state and its default, DataStore persistence, settings
    reload, theme application, and fallback behavior; (2)
    **automated verification** — add or run automated tests covering
    persistence, reload, enable/disable behavior, and fallback
    behavior wherever the EXISTING Android test infrastructure
    supports these checks (no new testing framework introduced merely
    for this task); (3) **build verification** — the available Android
    compile/build checks executed successfully; (4) **honest residual
    documentation** — actual Android 12+ physical-device/emulator
    behavior remains UNVERIFIED and must be explicitly documented as a
    post-release follow-up; (5) **release acceptance** —
    physical-device/emulator QA is NO LONGER a mandatory pre-release
    condition; the remaining revised criteria above must still be
    satisfied with evidence before Finding #1 can be closed.
    Explicitly recorded: this is an owner-approved change to the
    acceptance criteria, not an inference or an execution-agent
    decision (re-scoping row #1's criteria is an OWNER action per the
    halt-branch text); it does NOT constitute evidence that
    physical-device QA occurred (none has occurred); the execution
    agent is authorized to update the Finding #1 ledger entry and the
    associated project records (project state, PROJECT_MEMORY,
    roadmap/plan references, this decision chain) accordingly; all
    historical records are preserved unrewritten (prior consensus
    records, prior session logs, historical descriptions of the
    original criteria). The carrying execution instruction scoped this
    disposition's execution to the governance change + the
    verification work ONLY: no version bump, no v0.6.3 tag, no
    release, no S2 completion marking, no change to #19's disposition,
    no weakening of integrity checks or release safeguards — the
    release gate is REPORTED eligible to proceed to the next
    prescribed stage (S2.8) once the revised criteria are satisfied,
    but the next stage is NOT performed in that execution. (2026-12-05,
    owner disposition on the S2.7 halt-branch escalation)
