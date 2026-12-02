# S8 execution plan — harness subsystem hardening + Python port

Per `harness/process/execution-plan-template.md`. Stage S8 (decision
#19; activated by the owner disposition, decision #21, 2026-11-19).
Scheduling per decision #18: the port lands BEFORE S2's stage gate.
Ledger rows #9 and deferred #12 ride this stage (#10 deferred out
— below). **AMENDED at S8-PG1 iteration 1 and at cap closure
(2026-11-19, record `memory/consensus-log/2026-11-19-s8-pre-gate.md`):
every structural change below cites its finding. Iteration-1
amendments: STAGE 3 split 3a/3b; module contract; exit-criterion
mechanism primitive; Seq spec; platform constraints; coverage
arithmetic; cap contingency. Cap-closure amendments (all three
roles BLOCKed on new criticals): the 3a edit list re-scoped (the
five anchor-demo lanes re-home AT 3a); exit-criterion item 2
re-specified as ancestor-canonicalized containment; item 7
re-scoped to a bash-side `_git` wrapper with an honest
network-only claim; STAGE 3c added (merge/alarm/state.json
cutover); STAGE 4 split 4a/4b; matrix retirement moved to/after
STAGE 6; the Seq field DEFERRED OUT of S8; pattern-parity lanes
pin the live bash scrub/sed; module location decided; coverage
table made derivable; the seam protocol
         fail-closed.** **AMENDED at S8-PG1-iter3 iteration 1
         (2026-11-25, record
         `memory/consensus-log/2026-11-25-s8-pre-gate-iter3.md` —
         RT BLOCK 2C + 1M, the coverage off-by-one derived
         independently by ALL THREE roles): the 3a module-LOOKUP
         rule pinned $0-relative with module-copy steps at the
         four mutated-copy probe sites (RT-C1); exit-criterion
         item 2's later-materialized-alias claim corrected to the
         honest form — NOT covered at push time, recorded as the
         filesystem face of frozen residual item 3, closed at the
         port by the push helpers' push-time re-canonicalization
         (a STAGE 4b commitment) (RT-C2/Arch-M2); the coverage
         table corrected to 122 after 3b (v6 23) with the lane map
         (RT-M1/Arch-M1/Steward-M1); the 3b list gains the matrix
         twin sites (RT-m1) and the `_git` wrapper rewiring
         (Arch-m2); the neutralization-hook delivery path through
         the shim specified (Arch-m1); E34's pytest twin re-staged
         to 3c (Arch-m3); the STAGE-2 text superseded by decision
         #22 (Arch-m4); the STAGE-5 retirement blast radius
         completed (Arch-m6); the 3c alarm-surface wording
         corrected (Steward-m1); the stale-citation edit moved
         into the ledgered 3a list (RT-m2).**
**AMENDED at the S8-PG1-iter3 CAP CLOSURE (2026-11-25, same
commit as the iteration-2 record): the four mutated-copy sites
re-ledgered as PROBE-DIR RELOCATIONS with the honest
proof-scope statement (i2-RT-C1/i2-Arch-C1 — the copy-beside
shape was jointly unsatisfiable with the pinned lookup and
identity rules); the seam-protocol invocation re-spelled
$0-relative (i2-RT-M1); STAGE 4b gains the push-time
re-canonicalization as a named deliverable with a LEDGERED
planted-alias lane (i2-RT-m1/i2-Arch-M1); the `_alarms`
magnitude corrected to the 52-line function with the region
figure relabeled the combined 3c surface (i2-RT-m2/i2-Arch-m1);
the 3b "need NO edits" sentence scoped 3b-relative (i2-RT-m3).**
**LANDED — STAGE 3a EXECUTED (2026-11-29, decision #24 "d1:a",
commit per the session log `session-log/2026-11-29-decision-24-port-start.md`):
`scripts/backup_core.py` (3.8-clean, stdlib-only, repo-only) +
the SAME-commit bash delegation ($0-relative lookup, key=value
line protocol, fail-closed exit-6 seam-anomaly taxonomy,
PC_TEST_NEUTRALIZE TEST-mode-only delivery, the PROD_CHECKOUT
constant DELETED) + the COMPLETE ledgered 3a edit list items
(1)–(6) + `tests/conftest.py` (the import seam DECIDED at 3a: the
conftest inserts the repo root AND scripts/ on sys.path so
`import backup_core` works on every leg) + the 19-test
`tests/test_backup_core.py` battery (module units
Windows-runnable; the seam-anomaly lane; the E20/E25/E29/E31
neutralization twins; the item-(6) root-scope-protection lane;
the clean-lane parity proof). ACTUAL numbers at the stage
boundary: suite 747 passed + 9 skipped (728 + 19; 108.00 s),
integrity 16, matrices v5–v10 = 20/22/25/19/26/9 = **121 checks
0 failed — the 121 arithmetic preserved exactly** (the item-(6)
lane is the ledgered integrity-lane +1, not a matrix lane). CI on
the 3a line: expected 756 × 4 POSIX legs / 614 passed + 142
skipped windows (9 pure/CLI-runnable of the 19; 10 POSIX-marked
end-to-end lanes) — API confirmation recorded in the state file
as it lands.

**LANDED — S8 STAGE 3b, THE INVERSION + LANE CONVERSION
(2026-11-30, decision #24 execution; own commit per the plan):**
the ledgered 3b edit list (a)-(e) COMPLETE: (a) the loopback-
observability QUARTET converted — v5 E3 + v9 E28 + machine-r2
re-target the refusal surface in place (the v5-E8 resilience
mapping recorded for the STAGE-4 audit), v6 E11 re-homed as TWO
local lanes BOTH inside v6 (E11a hostile-trace success, E11b
hook-rejection failure with the runtime fake-token witness);
(b) the message-token rule holds — every listed assert (tests
L989/L1153/L1189, v8 E20, v9 E29, v10 E32) stayed green UNEDITED;
(c) the file:// behavior change (exit-criterion item 6) — the REPO
strip is gone, a file:// REPO spelling refuses, prod-under-file://
keeps the `production checkout` message (v7 E15 + machine-L962
asserted it UNEDITED); (d) the scrub/redaction PATTERN-PARITY lanes
+ unit pins (the live bash case-list and BOTH helpers' sed programs
extracted at test time and compared against sanitize_env/redact);
(e) the `_git` wrapper (exit-criterion item 7) — every TEST-mode
git invocation wrapped with protocol.allow=never + the explicit
per-protocol lines + protocol.file.allow=always, pinned
load-bearing by the sabotage lane (the flag-stripped depth-mirrored
probe copy attempts the connection). EXIT-CRITERION ITEM 4 DECIDED:
device/inode-identity containment IMPLEMENTED (not residual-listed)
— the mechanics pinned in the module and the synthetic-identity
namespace lane (loud skip where unavailable); recorded in the
evaluation + README. RETIRED with the inversion: `_norm_url` and
the host rules (the module units converted to the inverted
semantics; the module battery 19 → 24 tests: the two parity lanes,
the wrapper-sabotage lane, the device/inode lane, the E11b twin,
the file-token unit — net +5). ACTUAL numbers at the stage
boundary: suite **752 passed + 9 skipped** (728 + 24; 108.15 s),
integrity 16, matrices v5–v10 = 20/**23**/25/19/26/9 = **122
checks 0 failed** (v6 22 → 23 per the E11 two-lane re-homing; the
quartet's other three lanes converted in place — no count change).
CI expected ~761 × 4 POSIX legs — API confirmation recorded in the
state file as it lands. NEXT: STAGE 3c.**

**AMENDED at S8-PG1-iter4 ITERATION 1 (2026-11-29, record
`memory/consensus-log/2026-11-29-s8-pre-gate-iter4.md` — RT BLOCK +
Architect BLOCK, both probe-backed on the same derivation class;
Steward PROCEED-WITH-FINDINGS with two minors; ALL THREE roles
confirmed every iter3 finding resolved and the coverage table
derives exactly): the probe-dir relocation LAYOUT pinned
DEPTH-MIRRORING, $lane/probe/scripts/{sandbox_backup.sh,
backup_core.py} (RT-i4-C1/A-C1 — the flat spelling was
unsatisfiable as written: the third recurrence of the
jointly-unsatisfiable-pinning class on the same four sites);
`resolve_prod_checkout`'s DERIVATION ARITHMETIC pinned (two-up
repo-root pattern, fail-closed; one-up FORBIDDEN — the
scripts/-narrowing is parity-oracle-invisible); NEW ledgered 3a
item (6): the root-scope-protection integrity lane — a push
operand inside the real checkout but outside scripts/ refuses
(A-C1: the mechanical detector for the narrowing class); the E11
replacement lane gains a RUNTIME-ASSEMBLED fake-token witness
(RT-i4-M1: a hook-rejecting local bare carries no credential
material, so the "zero credential material" assert pinned
nothing); the STAGE-4b planted-alias lane gains its plant/judgment
ORDERING OBSERVABLE (RT-i4-m3) and its CONTAINMENT DISCIPLINE with
the explicitly accepted regression face (A-M1: post-3a there is no
patchable PROD constant, so the stand-in pattern is unavailable);
the push-time re-canonicalization's MID-RUN EXIT-6 semantics
pinned (fires BEFORE the manifest append; feeds `_alarms`/the
exit-7 streak — A-m3); the combined-3c-surface figure relabeled
honestly (269 non-contiguous lines = the 52-line `_alarms` + the
three heredocs 217; the L1052→L1310 region spans 259 and excludes
heredocs 1–2 — RT-i4-m2); the coverage table's After-3c integrity
cell corrected to "+1: v10 E34's twin" (A-m2 — it contradicted the
After-3a cell's staging); the STAGE-2 narrative superseded through
decision #23 + the iter4-i1 outcome (RT-i4-m1/A-m1/S-S1).**

```
PLAN: S8 — harness subsystem hardening + Python port
STAGE 1: Pre-gate deliverables (DONE): harness/backups/
         allowlist-inversion-evaluation.md (decision #20b: ADOPT,
         family-by-family disposition + loopback QUARTET conversion
         — amended at S8-PG1) + this plan.
STAGE 2: Adversarial consensus PRE-GATE (3 roles judge the
         evaluation + this plan; per process/adversarial-
         consensus.md — 2-iteration cap, owner escalation).
         Iteration 1 (2026-11-19, on 82fb63c): NO CONSENSUS —
         RT BLOCK + Architect BLOCK + Steward PWF; remediation
         landed (eb459b1). Iteration 2 (2026-11-19, on eb459b1):
         NO CONSENSUS AT THE CAP — RT BLOCK (3C) + Architect
         BLOCK (2C) + Steward BLOCK (2C) on NEW criticals of the
         same boundary-contradiction class; all three roles
         confirmed the iteration-1 findings resolved in substance.
         The gate closed cap-exhausted and ESCALATED to the
         project owner; the closing remediation (this document's
         cap-closure amendments) landed with the record. No port
         work has started (documents only throughout); the next
         step was the owner's disposition — DISPOSITIONED
         2026-11-25 (decision #22, "D1:a"): the fresh gate
         S8-PG1-iter3 ran BOTH iterations and its iteration 2 (on
         `7c3bd4b`) closed AT THE 2-ITERATION CAP — NO CONSENSUS,
         escalated (record:
         `memory/consensus-log/2026-11-25-s8-pre-gate-iter3.md`);
         DISPOSITIONED again 2026-11-27 (decision #23, "d1:b"):
         the fresh gate S8-PG1-iter4, whose iteration 1
         (2026-11-29, on `3beb3d1`) concluded NO CONSENSUS (RT
         BLOCK + Architect BLOCK — remediation cycle per the
         record), iteration 2 re-judges the remediation line —
         FINAL within this gate's own cap (record:
         `memory/consensus-log/2026-11-29-s8-pre-gate-iter4.md`).
         (SUPERSEDED-STATUS CLAUSE, S8-PG1-iter4-i1 RT-i4-m1/
         A-m1/S-S1: this stage block's narrative now names every
         gate event through the iter4 remediation; the operative
         contract below is the iteration-2 re-judgment target.)
STAGE 3a: PARITY PORT + DELEGATION (own commit; S8-PG1 Arch-C2/
         M6, RT-M1/M2; edit list RE-SCOPED at cap closure —
         RT-C2/Arch-C1/Steward-C1: the earlier "zero edits"
         oracle was unsatisfiable because the delegation breaks
         the five anchor-patching mechanism-demo lanes):
         - scripts/backup_core.py implements the GUARD + IDENTITY
           core BEHAVIOR-PRESERVING (denylist semantics unchanged;
           merge/alarm/state.json cut over at STAGE 3c).
         - scripts/sandbox_backup.sh DELEGATES its guard block to
           the module in the SAME commit (the bash PROD_CHECKOUT
           constant is DELETED; the module derives the guarded
           identity — decision #19c holds from this commit, not
           from a later shim). MODULE-LOOKUP RULE (PINNED at
           S8-PG1-iter3 — RT-C1: unspecified before, and no
           CI-compatible identity-correct resolution existed for
           module-free mutated copies): the script invokes the
           module $0-RELATIVE — "$(dirname "$0")/backup_core.py" —
           identity-from-module-location holds, repo-residency
           holds, CI legs resolve it (no absolute paths, no
           cwd-dependence); a missing module maps to the
           fail-closed refusal exit 6 (seam protocol).
         - LEDGERED 3a EDIT LIST (exhaustive — nothing else
           changes):
           (1) `_prod_checkout()` (tests) and matrix v9 E30
               re-point at the module (the exactly-once derivation
               follows the identity);
           (2) v6 E10 and v7 E15 de-hardcode their hand-copied
               PROD paths to the derived identity (moved here
               from STAGE 4 — Arch-M6: the identity moves at 3a;
               leaving hand-copies falsifies the single-identity
               invariant across the 3a→4 window);
           (3) the five anchor-patching mechanism-demo lanes
               (v8 E20, v9 E25, v9 E29, v10 E31, v10 E34) re-home
               to module-seam stub form IN THIS COMMIT — their
               bash anchors (the PROD literal + the refusal
               blocks) are exactly what the delegation deletes;
               the module contract's injection seams + test hook
               exist for this (Arch-C1/Steward-C1: deferring them
               to STAGE 4 leaves a window with ZERO mutation
               probes); v5 E4 and v7 E18's ASSERTIONS and script
               mutations survive unedited (their anchors stay in
               bash) — their lane scripts gain ONLY the
               probe-dir relocation of item (4) (the copy
               destination changes; nothing asserted changes).
           (4) (ADDED at S8-PG1-iter3 iteration 1; RE-LEDGERED at
               the iter3 cap closure — i2-RT-C1/i2-Arch-C1, both
               executed the same falsification: the iteration-1
               "copy the module BESIDE the mutated script copy"
               shape re-homes the location-derived identity onto
               the lane area, so the guard refuses the lanes' own
               operands (rc 6 ≠ the expected 5/4) and would allow
               production-adjacent operands from the re-homed
               probe — the three constraints ($0-relative lookup,
               identity-from-module-location,
               copy-beside-its-operands) are jointly
               unsatisfiable) the four mutated-copy probe sites
               (v5 E4's two sed/cp copies, v7 E18's two) re-locate
               as PROBE-DIR RELOCATIONS with the probe LAYOUT
               PINNED at S8-PG1-iter4-i1 (RT-i4-C1/A-C1 — both
               executed the same falsification on the flat
               spelling): the mutated script copy AND the module
               copy land together in a probe subdirectory that
               DEPTH-MIRRORS the repo layout — $lane/probe/
               scripts/{sandbox_backup.sh,backup_core.py} — so the
               location-derived identity (two-up from the module
               = $lane/probe) stays DISJOINT from the lane's
               operands (the operands stay siblings of probe/ —
               $lane/clone, $lane/nope.git, $lane/bare.git — NOT
               descendants of $lane/probe). A FLAT probe layout
               (the module directly in $lane/probe/) is FORBIDDEN:
               two-up from it derives $lane (the operand parent),
               the guard refuses the lanes' own operands
               (rc 6 ≠ the expected 5/4) and would allow
               prod-adjacent operands — the identical
               falsification both iter3 iterations BLOCKed on,
               surviving the cure because the depth was unstated.
               With the mirrored depth the $0-relative lookup
               resolves the module AND the location-derived
               identity (the probe dir) never contains the
               operands → the guard passes them and the run
               reaches the sabotaged stage (E4's exit 5, E18's
               exit 4). PROOF-SCOPE, stated honestly (per
               i2-RT-C1(c), the inverted-protection finding):
               these lanes prove the SABOTAGE-DETECTION mechanisms
               — the self-test canary catch (E4) and the index
               re-scan (E18) — NOT the guard's production
               protection; production protection is pinned
               separately by the repo-resident script's refusal
               lanes (E10/E33 + the machine refusal lanes) and
               the re-homed module-seam lanes of item (3). The
               seam-anomaly lane stubs the SAME probe-dir shape
               (a garbage module in the probe dir beside a copy
               of the script → module found, crashes → exit 6)
               and asserts its label, keeping its observable
               distinct from the green-path exits.
           (6) (ADDED at S8-PG1-iter4-i1 — A-C1: the narrowing
               class the parity oracle cannot see — every lane's
               operand re-derives from the same identity, so a
               derivation that shrank the guarded area would go
               green vacuously) ONE integrity lane pins
               ROOT-SCOPE PROTECTION: a push operand inside the
               REAL production checkout but OUTSIDE scripts/
               (e.g. <prod>/harness/x) must REFUSE. The lane
               anchors the checkout root INDEPENDENTLY of the
               module (the git toplevel at the lane's own repo
               position — not the module's derivation), so the
               narrowing defect class (a wrong derivation
               shrinking the guarded area to scripts/, with
               <scripts>/harness and <scripts>/.git vacuously
               green) is detected MECHANICALLY. Ledgered as an
               INTEGRITY lane (the pytest battery), NOT a matrix
               lane — the corrected matrix arithmetic below
               (121 → 122) is preserved; runs only where
               production exists (a refusal probe: the guard
               judges BEFORE any action, zero production contact
               — the machine refusal-lane pattern), with the
               E30-style LOUD skip (counted, labeled) when
               production is absent — never a silent pass.
           (5) (ADDED at S8-PG1-iter3 — RT-m2: the port-time note
               said "fix at 3a" but the exhaustive list omitted
               it) the stale citation comment at
               sandbox_backup.sh ~L1132
               ("scripts/verify_backup_v7.sh") is corrected in
               THIS commit.
         - PARITY ORACLE, restated honestly: the SURVIVING checks
           (everything except the ledgered re-homes above) green
           with zero expectation edits = the equivalence proof;
           the re-homed lanes prove the same mechanisms against
           the module (stubbed seam lying = sabotaged guard). No
           quartet lane needs a 3a edit (none references the
           guarded identity — RT-m2/Steward-m6).
STAGE 3b: INVERSION + LANE CONVERSION (own commit): the allowlist
         inversion lands per the amended evaluation (family-by-
         family; pushInsteadOf + include/includeIf content +
         symlinked-.git/git-dir containment SURVIVE; the
         transport-allowlist backstop lands as a BASH-SIDE `_git`
         wrapper per the cap-closure re-scope — see the module
         contract + exit-criterion item 7); the loopback QUARTET
         (v5 E3, v6 E11, v9 E28, machine-r2 — NOT a trio) converts
         per the evaluation's amended §conversion; the scrub and
         redaction unit-pins + the PATTERN-PARITY lanes land.
         LEDGERED 3b EDIT LIST (exhaustive — RT-M2/Steward-C2:
         the inversion's semantic-change surface, completed at
         cap closure): (a) the quartet lanes (URL operands
         refuse; E3/E28/r2 re-target refusal surfaces; E11's
         two-lane re-homing per the evaluation); (b) the
         message-anchored asserts on RETIRING families — tests
         L989 ("RELATIVE"), L1151 ("fetch"), L1187 ("push") AND
         their matrix twins (v8 E20 L91 and v9 E29 L242 grep
         "RELATIVE", v10 E32 L136 greps "fetch" — ADDED at
         S8-PG1-iter3, RT-m1: the "exhaustive" site enumeration
         undercounted; the same token rule covers them): the
         module's type-inversion refusal message is REQUIRED to
         carry the family keyword (message-token preservation by
         fiat) so the asserts stay green unedited — recorded as a
         3b pinned behavior, with the alternative (editing the
         asserts) rejected to keep 3b's diff surface minimal;
         (c) the file://-REPO behavior change (exit-criterion
         item 6): the file://+prod lane (tests L1364–1369) keeps
         its "production checkout" assertion — the file:// refusal
         message must also carry "production checkout" for
         prod-under-file:// spellings (same message-token rule);
         (d) the scrub/redaction parity lanes + unit pins; (e)
         (ADDED at S8-PG1-iter3 — Arch-m2: the "exhaustive" label
         did not cover it) the BASH-SIDE REWIRING for the `_git`
         wrapper — every TEST-mode git invocation the script
         spawns is re-routed through the wrapper (the largest
         bash edit of 3b; named in the STAGE 3b prose and the
         stays-in-bash list, now ledgered here too). The
         non-existent-operand resilience lanes (machine alarm,
         key-scrub run 2, v5 E4, v6 E12 run 2) need no 3B EDITS
         (scoped at the iter3 cap closure, i2-RT-m3: v5 E4's
         lane script already gains the 3a item-(4) probe-dir
         relocation — the 3b stage adds nothing to it): the
         corrected exit-criterion item 2 keeps them green by
         design (ancestor-canonicalized containment).
STAGE 3c: MERGE/ALARM/STATE.JSON CUTOVER (own commit; added at
         cap closure — Arch-M2: "transitively pinned" overstated;
         the per-function cutover was unnamed): append_manifest,
         merge_union, and the state.json serialization move from
         the three Python heredocs (L895/L947/L1168) into the
         module — AND the alarm machinery proper: the `_alarms`
         BASH FUNCTION (the function proper L1059–1110 = 52
         lines, invoked at L1165/1263/1275/1284/1310; the
         COMBINED 3c surface is 269 lines and NON-CONTIGUOUS —
         the 52-line function + the three heredocs 42+83+92 =
         217 lines at L895–936/L947–1029/L1168–1259; the
         L1052→L1310 REGION spans 259 lines and EXCLUDES
         heredocs 1–2, so the prior single-region equation was
         arithmetically and spatially wrong — relabeled honestly
         at S8-PG1-iter4-i1, RT-i4-m2) plus the
         alarms_check/alarm_raise semantics; the existing
         machine tests that exercise
         merge/alarm/manifest behavior (the union-scrubs lanes,
         the alarm lane, the manifest lanes) pin the module
         functions from this commit — stated per-function: guard
         + identity pinned from 3a; merge/alarm/state.json
         pinned from 3c; the heredocs DELETE in this commit (no
         dual implementations).
         **LANDED 2026-11-30 (the decision-#24 execution chain,
         own commit): the module gained `state_inventory`,
         `append_manifest`, `merge_union` (all behavior-preserving
         ports of the three heredocs — the git-history recovery,
         the schema migration KEEPING prior entries, the
         idempotent note normalization, the KEYS-and-VALUES scrub,
         the union that prefers OURS on a same-triple collision
         with the audited `merge_triple_conflicts` /
         `merge_scrubbed_entries` markers) and
         `alarms_check`/`alarm_raise` (the failcount streak
         semantics + the exact banners; bash gathers the FACTS
         through the `_git` wrapper and delegates the semantics —
         a seam anomaly in the alarm path fails LOUD and FLAGGED,
         the fail-safe direction; the exit-8 abort sites keep
         their outcomes). The CLOCK SEAM landed per the module
         contract: `utc_now()` default + `--test-clock=<iso>`
         (translated from the TEST-mode-only `PC_TEST_CLOCK`,
         refused in PROD, validated against the ISO-8601 spelling,
         printed loudly) — the v10 E34 lane's bash TS patch
         RETIRED into the seam (the lane runs the REAL entrypoint
         with the env pin, no source patching). The
         MAIN-PUSH-ALARM message token is preserved (the bash
         detects the alarm on the module's stdout line — the
         machine alarm/redaction lanes pin it unedited). The
         heredocs DELETE (grep "<<'PY'" = 0 in the script). The
         battery +1: v10 E34's pytest twin (merge_union
         union-prefers-OURS + the keys-and-values scrub + the
         clock seam, through the real CLI delivery path —
         Windows-runnable). ACTUAL numbers at the stage boundary:
         the local execution sandbox has NO rsync and its
         installation is blocked by the sandbox policy, so the 12
         rsync-dependent entrypoint lanes could not execute
         locally (IDENTICAL failure set pre- and post-change:
         740→741 passed + 9 skipped, the +1 the twin; disclosed in
         the session log) — CI on the 3c line is the
         authoritative full-suite confirmation (ACTUAL: 7/7 legs,
         run 46430463337 — 761+1 × 4 POSIX legs / 616+146 windows); the six matrices are not
         re-runnable in this environment (every lane drives the
         entrypoint through its rsync step) — they stay re-runnable
         and green on any rsync-bearing machine, with the E34 lane
         now seam-pinned. NEXT: STAGE 4a.**
         **STAGE 4a (matrix conversion + per-lane MECHANISM audit) —
         LANDED 2026-11-30 (own commit): the six home-less lanes
         ported as `tests/test_backup_matrices_ported.py` (E1 the
         value-poison E2E + the `merge_scrubbed_entries` marker, E2
         out-of-harness exclusion, E4 canary sabotage ×2, E5 input
         validation, E6 rsync -c, E8 hook-rejection alarm — driving
         the REAL entrypoint the same way the bash lanes do); E1/E2/
         E6/E8 are rsync-gated (skip, never fail, on the rsync-less
         sandbox — the disclosed environmental boundary), E4/E5 fire
         pre-rsync and run anywhere bash runs; all 35 lanes'
         post-conversion homes recorded in the per-lane mechanism
         map below; the bash matrices UNTOUCHED and stay re-runnable
         and green through the STAGE-6 closing gate (CORRECTED
         2026-12-01 at the 4b uptake: the 4b landing's
         "matrices untouched" claim was wrong for ONE lane — the
         v10 E31 mechanism demo still expected the PRE-4b unjudged
         landing and FAILED on rsync-bearing machines under the
         push-time recan; the lane takes its post-4b expectation
         in the 4b-uptake line, mirroring the pytest twin's
         26f965d update — check count unchanged, 122 preserved);
         suite local
         743+13 (the 12 rsync-lane failures disclosed at 3c
         unchanged), CI **CONFIRMED — run 46442363933, 7/7 legs,
         API-verified 2026-11-30: 767+1 ×4 POSIX legs / 616+152
         windows, wheel + Android green — the predicted numbers
         CONFIRMED exactly**. NEXT: STAGE 4b.**
         **STAGE 4b (guarded-pusher hardening + the CI-forcing
         decision) — LANDED 2026-11-30 (own commit): the guarded
         push helpers gain `_pc_recan_push_target` — the SAME
         judge seam re-run on the same operand AT PUSH TIME
         (judge_target's ancestor-canonicalized realpath IS the
         re-canonicalization: an alias planted after the guard's
         judgment resolves at push time and refuses, exit 6);
         TEST-mode-gated (a PROD recan would refuse the
         legitimate `origin` the guard exists to allow); the
         neutralize hook passes through unchanged (same seam,
         same flags, only the timing differs); `_alarms` MOVED UP
         before the push helpers (the recan's refusal path feeds
         it — first use is now step 1); `MAINPUSH_ALARM=0`
         initialized beside `MAIN_PUSH="ok"` (the `set -u` early
         path). THREE call sites, pinned per (c)/A-m3: inside
         `_push_main` (first statement — naturally pre-append),
         the PRE-APPEND gate between 5b and 5c (nothing is
         recorded for a refused push), and inside `_push_branch`
         (first statement — the fail-closed backstop, covering
         the healed-merge retry). The refusal path's pinned
         ordering: the module's refusal surface (never echoes
         the operand) + the loud 4b banner → `BRANCH_PUSH=
         "failed"` → `_alarms` → exit 6. LANDED AS A LANE per
         (a)/(b): the planted-alias driver
         (`test_4b_planted_alias_push_time_recan_refuses` —
         consumes the guard's verdict as the ordering marker,
         plants the suffix symlink into the production .git AFTER
         judgment with the lstat+readlink loud verification,
         drives the LIVE-extracted recan with `_alarms` stubbed
         to record the feed; asserts exit 6 + `verdict=refuse` +
         the `production checkout` criterion + the banner +
         `alarms-fed branch_push=failed`; the E30-style LOUD
         skip where the production anchor is absent; the plant
         targets SCRATCH operands only — containment discipline
         (b) honored, zero push, zero mutation) + the structural
         call-site pin (`test_4b_recan_call_site_positions` —
         Windows-runnable, the index-rescan lane's honest
         position-pin label). THE PUSH-TIME MATERIALIZATION
         CONSEQUENCE (CI remediation round 1, run 46456871451,
         5/7): the recan re-runs ALL retained checks — not only
         the canonicalization — so the E31-class push-time CONFIG
         materialization (an includeIf-carried pushInsteadOf
         active ONLY in the backup worktree, invisible to the
         guard) is REFUSED at the recan; the E31 twin's pre-4b
         expectation (the unjudged landing) was UPDATED in the
         remediation to the post-4b reality (nothing lands
         unjudged — the recan catching strictly more than the
         guard is the fail-closed direction; seam-level +
         script-level verification in the session log).
         (2) The CI-forcing DECISION:
         PORTED-PYTEST-ONLY — recorded as decision #25 in
         `memory/01-decisions.md`; the bash matrices stay the
         outside-in oracle (Arch-M5), retiring BY the STAGE-6
         gate. Deferred #12 fully RESOLVED. Suite local 745+13
         (the 12 rsync-lane failures disclosed at 3c unchanged),
         CI **CONFIRMED — run 46459636835, 7/7 legs,
         API-verified 2026-11-30: 769+1 ×4 POSIX legs / 617+153
         windows (the windows prediction was 617+152 — off by
         one skip: the planted-alias lane's POSIX skip counts on
         windows too; corrected with the derivation), wheel +
         Android green — the POSIX prediction confirmed
         exactly**. NEXT: STAGE 5.**
STAGE 4a: Matrix conversion + per-lane MECHANISM audit (deferred
         #12): every matrix lane maps to a ported test that still
         proves the MECHANISM, not just the outcome; the per-lane
         table records each lane's post-conversion home (v5 E3's
         failed-push resilience → the v5-E8 hook-rejection class);
         the bash matrices STAY RE-RUNNABLE and green through the
         STAGE 6 closing gate (retirement moved to/after STAGE 6 —
         Arch-M5: retiring the outside-in oracle before the gate
         that needs it destroys the gate's independence; "retire
         with a gate finding" now means BY a finding of the
         STAGE-6 gate or later).
STAGE 4b: GUARDED-PUSHER HARDENING + CI-forcing decision (own
         commit; split from 4a at cap closure — Arch-m6; the
         first deliverable ADDED at the iter3 cap closure —
         i2-RT-m1/i2-Arch-M1: the push-time re-canonicalization
         was a prose-only commitment absent from this block):
         (1) the guarded push helpers gain the PUSH-TIME TARGET
         RE-CANONICALIZATION (see the module contract +
         exit-criterion item 2 — closes the later-materialized-
         alias filesystem face of residual item 3), LEDGERED as a
         lane: the planted-alias scenario — plant a suffix
         symlink at a non-existent scratch operand AFTER
         judgment; assert the push refuses exit 6 — the lane
         rides the 4b edit list and the coverage table's
         integrity row. PINNED (specified at S8-PG1-iter4-i1,
         RT-i4i2-M1/A-C2 caught the header-only landing; LANDED
         IN THIS OPERATIVE BLOCK at the iter4-i2 closure):
         (a) ORDERING OBSERVABLE (RT-i4-m3 — "AFTER judgment" is
         a named mechanism, not prose): the lane consumes the
         guard's judgment verdict (the judged-target verdict
         line/exit status of the pre-push judgment) as the
         ordering marker, THEN plants the suffix symlink and
         verifies the plant LOUDLY (lstat + readlink asserted; a
         missing anchor = an inconclusive probe, never a silent
         skip) BEFORE invoking the push helper;
         (b) CONTAINMENT DISCIPLINE (A-M1 — post-3a the identity
         is module-derived with no TEST-mode env override, so the
         iter3 both-sides stand-in pattern is unavailable as
         specified): the plant targets SCRATCH operands only;
         where a production checkout exists the lane runs the
         E30-style LOUD skip (counted, labeled) instead of the
         plant; the RESIDUAL REGRESSION FACE is stated and
         ACCEPTED here, explicitly, with its bound: on a
         re-canonicalization regression, a machine WITH
         production could land the checkpoint in the real
         production .git — the lane's scratch-only plant +
         skip-where-absent bounds that face to the regression
         case itself, and production machines are guarded in the
         ordinary path by the same re-canonicalization the lane
         exists to prove;
         (c) MID-RUN EXIT-6 SEMANTICS (A-m3): a push-time
         re-canonicalization refusal fires BEFORE the manifest
         append (nothing is recorded for the refused push) and
         feeds `_alarms`/the exit-7 streak like any guarded-push
         refusal — pinned here so the 4b implementation cannot
         reorder the failure path;
         (2) the CI-forcing decision: ported-pytest-only vs
         ported-pytest + bash-matrix CI job until retirement —
         today ci.yml runs pytest only, so the E4-class
         stale-lane drift can recur between gates; the ported
         suite running IN CI closes exactly this.
STAGE 5: scripts/sandbox_backup.sh becomes a thin shim over the
         module (or retires — open decision 4, blast radius: every
         one of the 16 tests + 6 matrices invokes this entrypoint;
         retirement also deletes the last bash surface the README
         documents); the bash capability freeze (decision #18)
         ends at the port; the frozen residual list shrinks by
         gate finding. AT THE RETIREMENT COMMIT, checklist item
         (e) of process/adversarial-consensus.md AND the backups
         README are amended in the SAME commit to point at the
         ported suite (S8-PG1 Arch-M4 — otherwise every later fix
         cycle is checklist-noncompliant against a retired
         artifact). Retirement blast radius COMPLETED at
         S8-PG1-iter3 (Arch-m6): the same-commit amendment set
         also re-points every OTHER invocation site of the bash
         entrypoint — execution-plan-template.md FINAL STAGE,
         the process doc's closure choreography step 6, the
         release runbook's event-backup step, and harness/README
         — all name scripts/sandbox_backup.sh and must flip to
         the ported equivalent in the SAME retire commit; the
         SHIM option (open decision 4's default lean) avoids the
         entire radius.
         **LANDED — S8 STAGE 5, THE SHIM DECISION (2026-12-02, own
         commit on the PR branch): open decision 4 DECIDED — SHIM
         (decision #27). The entrypoint STAYS as the thin
         compatibility layer: the 3a–3c cutovers already single-sourced
         every ported mechanism in the module, and the module
         contract's stays-in-bash list IS the minimum necessary
         compatibility surface (orchestration, lock, CLI/env parsing,
         secret scan + self-test, env scrub, guarded push helpers,
         the _git wrapper, the 4b recan call sites) — the Stage-5
         audit found NO duplicated business logic to remove (zero
         python heredocs / inline python; every python3 call through
         "$PC_MODULE"; the invoked subcommand set equals the module's
         dispatch set; PROD_CHECKOUT/_norm_url/the bash _judge_target
         stay deleted; the module owns every state write; _alarms
         delegates with no bash streak arithmetic). NO script change,
         NO matrix change, NO invocation-site change — the SHIM option
         avoids the entire Arch-m6 retirement radius, and checklist
         item (e) + the backups README keep pointing at the matrices
         (the same-commit amendment obligation attaches only to a
         future retirement commit). The architecture is now PINNED
         mechanically: +5 lanes in tests/test_backup_core.py (battery
         27 → 32) — the thin-shim/no-duplicated-core structural pin +
         the seam-resolution/hook-guard/exit-code contract pin (both
         Windows-runnable), the clock-hook PROD-refusal lane + the
         unknown-neutralize fail-closed E2E lane (both pre-rsync
         POSIX), and the clock+message forwarding E2E lane (rsync-gated
         POSIX). The bash capability freeze (decision #18) ENDS with
         the port's landing here — post-port changes ride the ordinary
         gates; the matrices stay re-runnable and green THROUGH the
         STAGE-6 closing gate (Arch-M5), retiring BY its finding or
         later. Stage-boundary verification: the full battery (suite +
         integrity + all six matrices) executes at this head PRE-PUSH
         with local main materialized. ACTUALS at 6c401eb on an
         rsync-bearing machine (rsync 3.1.3 + git 2.30.2): integrity
         **18 passed**, module battery + ported **38 passed**, all six
         matrices **20/23/25/19/26/9 = 122/0**; the derived full-suite
         local baseline is 768+9 (763+9 + the 5 Stage-5 lanes, all
         green within the 38). CI CONFIRMED — run 46701633223 at
         6c401eb, 7/7 legs success, API + job-log verified 2026-12-02:
         **776+1 ×4 POSIX / 619+158 windows**, wheel + Android green
         (the derivation confirmed exactly); the Stage-5 UPTAKE (PR #7
         merged at `02c51cc`) adds the third redaction-parity lane
         (+1, battery 32 → 33): local **769+9**, CI 777+1 ×4 POSIX /
         620+158 windows (run 46735848910 at the uptake commit
         `bfbd427`, API + job-log verified 2026-12-02 — the parity
         lane ran on windows, not skipped). NEXT: the STAGE-6 closing
         gate.**
STAGE 6: Adversarial consensus gate on the port's RESULTS (S8's
         closing gate; before S2's stage gate). The bash matrices
         retire BY this gate's finding (or later) — never before
         it. CAP CONTINGENCY
         (S8-PG1 Steward-M5): at a 2-iteration cap-exhaustion,
         S8 escalates to the owner with the port results and named
         options — (a) further split (port vs matrix conversion),
         (b) owner-descoped S8→S2 ordering, (c) fresh gate on the
         remediation line (the G1→G1-iter3 precedent); an explicit
         deferral with reason is also acceptable. A control with
         no terminal state is an escalation ladder (lesson 02-255).
         2026-12-03 remediation disposition: the matrices are
         RETAINED as the standing outside-in oracle with the
         re-run trigger/owner/rot-risk named (the backups README +
         the gate record); retirement stays available to a later
         gate's finding. (The gate's FINAL OUTCOME lands only in its
         consensus-log record.)
FINAL STAGE: Sandbox backup (event-driven, always last).
```

## Module contract (S8-PG1 Arch-C3 — a port without a specified API
is a rewrite with extra steps)

`scripts/backup_core.py` (location DECIDED at cap closure — open
decision 3 resolved: adjacent to the script it ports, repo-only;
floor and import seam below), Python 3.8-compatible, stdlib-only:

- **Public functions** (the ported surface):
  - `judge_target(operand, *, config_ctx=None, runner=None,
    neutralize=None) -> Verdict` (the two keyword seams added at
    3a/3b, ledgered; the signature amended to the landed artifact at
    the S8 STAGE-6 gate, 2026-12-03 — Arch-m1) — the
    operand guard: both-directions resolution (push view per
    operand shape: typed spelling for URL/path, `remote get-url
    --push` for names; fetch view: `ls-remote --get-url`
    semantics), the allowlist type check, containment, and the
    retained content-level config scan (pushInsteadOf keys;
    include/includeIf file content across repo + global + XDG +
    system). **`config_ctx` semantics (pinned at cap closure —
    RT-M3/Arch-M3): the PRODUCTION path is the module-INTERNAL
    default reader (git-config-derived, all four scopes) — the
    bash shim passes ONLY the operand, never config content; a
    caller-supplied `config_ctx` (paths + an injectable reader,
    never pre-read content) exists ONLY as the test seam.** A
    lane pins the production wiring (a config file planted in the
    four scopes is seen by the default reader).
  - `resolve_prod_checkout()` — returns the canonical root as `str`
    (the plan's original `-> Path` pin amended to the landed artifact
    at the S8 STAGE-6 gate, 2026-12-03 — RT-m3; tests wrap in Path
    where a Path is needed) — the single-source guarded
    identity, derived from the module's own file location (the
    E30 derivation pattern generalized; derivation source pinned
    at cap closure — Arch-m2; no env override in TEST mode).
    DERIVATION ARITHMETIC PINNED at S8-PG1-iter4-i1 (RT-i4-C1/
    A-C1 — the unpinned arithmetic was the third recurrence of
    the jointly-unsatisfiable-pinning class): identity =
    canonicalized dirname(dirname(<module file>)) — the TWO-UP
    repo-root pattern, ancestor-canonicalized, fail-closed
    (seam-anomaly exit 6) when the derivation cannot resolve a
    directory. The ONE-UP derivation (identity = the containing
    scripts/ directory) is FORBIDDEN: it would silently narrow
    the guarded area from the checkout root to scripts/
    (<scripts>/harness and <scripts>/.git would replace
    <prod>/harness and <prod>/.git as the containment targets),
    and the narrowing is invisible to the parity oracle —
    detected only by the new item-(6) root-scope-protection
    lane.
  - `sanitize_env(env) -> dict` — the env scrub (pure function;
    unit-pinned: drops `GIT_TRACE*` / `GIT_CURL_VERBOSE` /
    `GIT_CONFIG_*` / `GIT_DIR` families).
  - `redact(text) -> str` — the redaction filter (pure function;
    unit-pinned — the structural witness for the curl-verbose
    class after the loopback lanes convert).
  - `append_manifest(...)`, `merge_union(...)` — the merge core
    (already Python heredocs today: manifest append, divergence
    union; cut over at STAGE 3c).
  - `alarms_check(...) / alarm_raise(...)` — the alarm machinery +
    failcount (cut over at STAGE 3c).
- **Stays in bash** (completed at cap closure — Steward-M2/RT-m1:
  the original list omitted three load-bearing surfaces):
  worktree/rsync/commit orchestration; the lock; CLI/env parsing
  at the entrypoint; the shim surface; **the secret scan +
  self-test** (v5 E4's sabotage lanes keep patching it there
  until matrix retirement); **the env-scrub loop** (L111–117 — a
  child cannot scrub the parent's env; it stays and is
  PARITY-PINNED to `sanitize_env` by the 3b pattern-parity
  lane); **the guarded push helpers** (L745–770 — their sed
  redaction stays and is PARITY-PINNED to `redact`; the label
  text is pinned by the re-homed failure lane; AND at STAGE 4b
  each helper gains the PUSH-TIME TARGET RE-CANONICALIZATION
  that closes the later-materialized-alias class — S8-PG1-iter3
  RT-C2/Arch-M2, see exit-criterion item 2); **the `_git`
  wrapper** (new at 3b — injects the transport allowlist flags on
  every TEST-mode git invocation it spawns; sabotage-pinned).
- **state.json heredoc disposition** (Arch-C3): the third Python
  heredoc (inventory/state serialization) MOVES into the module
  at STAGE 3c — leaving it inline would produce a
  mixed-paradigm script that shells to Python for
  merge/alarm/guard while inlining a Python heredoc for
  inventory, a worse shape than today.
- **Injection seams for the ported mechanism demos** (Arch-C3,
  extended at cap closure — Arch-M3): today's mechanism lanes
  prove refusals load-bearing by patching bash SOURCE text. The
  module takes injectable dependencies — target resolver,
  config reader, clock — AND an explicit **refusal-neutralization
  test hook** (a loud `--test-neutralize=<check>` flag, refused
  outside TEST mode, whose use is printed loudly in output): the
  ported E25/E29/E31/E34-class lanes neutralize ONE retained
  check through the hook and assert the incident reproduces —
  the exact ported equivalent of deleting a refusal block, with
  no source string-patching. DELIVERY PATH through the bash
  entrypoint (ADDED at S8-PG1-iter3 — Arch-m1: the hook flag
  must reach the module THROUGH scripts/sandbox_backup.sh for
  the end-to-end lanes): the shim surface translates a
  TEST-mode-only environment variable
  `PC_TEST_NEUTRALIZE=<check>` into the module flag — honored
  ONLY when the script itself is in TEST mode (never PROD;
  refuse otherwise), passed as one extra argv token on the
  delegation — so the E20/E25/E29/E31-class lanes drive the hook
  end-to-end through the real entrypoint.
- **Shim invocation + seam protocol** (pinned at cap closure —
  Arch-M1; invocation spelling CORRECTED at the iter3 cap
  closure — i2-RT-M1: the cwd-relative `python3 scripts/
  backup_core.py` form is the lookup candidate (b) the
  iteration-1 falsification rejected, and it would red v5 E5
  (cd / && run) — a SURVIVING check — at 3a; the $0-relative
  MODULE-LOOKUP RULE governs here too): the script invokes
  `python3 "$(dirname "$0")/backup_core.py" <subcommand>` with a
  FIXED-SCHEMA line protocol on stdout (one `key=value` pair per
  line — no jq dependency on the legacy legs; bash reads lines
  directly). **Fail-closed taxonomy: ANY seam anomaly — module
  crash (non-zero python exit), python3 missing (127),
  malformed/truncated output — maps to the refusal exit 6 with a
  loud seam-anomaly label.** The exit-code contract is the FULL
  documented set 0/2/3/4/5/6/7/8 (+1/128 pass-through, README
  L264–280) — not just 0/2/6; exit 7 is lane-asserted (v5 L188,
  tests L1313). A seam-anomaly lane pins the fail-closed
  behavior (a stubbed module that emits garbage → exit 6).

## Exit criterion — the mechanism primitive (S8-PG1 RT-M3/M4 /
Arch-M2; wording per decision #20 + the amended evaluation)

A TEST run addresses ONLY local absolute filesystem paths,
physically disjoint from the production checkout — enforced by:

1. **Judgment subject**: the RESOLVED EFFECTIVE targets of both
   directions (never the raw operand alone; clean remote names stay
   legal — their resolved targets must pass).
2. **Canonicalization, both sides — with
   ancestor-canonicalization for non-existent operands**
   (RE-SPECIFIED at cap closure — RT-C1/Steward-C2: the earlier
   "realpath-or-refuse for non-existent operands" red-lined five
   green resilience lanes): the operand AND the guarded identity
   canonicalize (`realpath`); for a NON-EXISTENT operand, the
   deepest EXISTING ancestor canonicalizes and the operand is
   judged against that ancestor's containment — a non-existent
   operand under a scratch ancestor stays LEGAL (the alarm /
   key-scrub / E4 / E12-run-2 resilience lanes keep their
   semantics); an operand whose existing ancestor resolves
   into/under production REFUSES; an ancestor that cannot be
   canonicalized at all REFUSES (no silent literal-only
   degradation — the current `|| true` weakening is not
   inherited); the later-materialized-alias class (a symlink
   planted at the non-existent suffix after judgment) is NOT
   covered at push time (CORRECTED at S8-PG1-iter3 — RT-C2/
   Arch-M2: the prior "covered at push time by the retained
   symlinked-.git + git-dir containment" claim was falsified by
   EXECUTED E2E — those checks are guard-time REPO-side checks;
   a planted symlink landed the full checkpoint in a stand-in
   production .git with rc 0 and zero refusal messages): the
   class is recorded as the FILESYSTEM face of frozen residual
   item 3 (README amended, by gate finding per the residual-list
   governance) — and it is CLOSED AT THE PORT (STAGE 4b): the
   guarded push helpers re-canonicalize the push target
   immediately before spawning each push (realpath of the
   operand's deepest existing ancestor AT PUSH TIME) and refuse
   exit 6 if it resolves into/under production or is a symlinked
   .git — the re-check rides with the push, closing the
   multi-second window for this class (config-rewrite faces
   remain item 3's documented residual). THE SEQUENCING IS
   PINNED (S8-PG1-iter4-i2 closure — RT-i4i2-M1/A-C2): the
   re-canonicalization refusal is exit 6, fires BEFORE the
   manifest append, and feeds `_alarms`/the exit-7 streak; the
   lane-level mechanism (ordering observable, containment
   discipline, accepted regression face) is pinned in
   STAGE 4b (1)(a)–(c).
3. **Containment**: equality-or-descendant-with-separator against
   the canonicalized identity; for the git-dir, the symlinked-.git
   refusal + git-dir containment check (retained per the
   evaluation's disposition table).
4. **Bind-mount reality** (RT-M3, demonstrated): realpath cannot
   see through `unshare -rm mount --bind`. The port either
   implements device/inode-identity containment (bind mounts
   preserve st_dev/st_ino — comparing the operand's canonical
   ancestor chain's (st_dev, st_ino) against the identity's,
   `lstat` for the symlink check and `stat` for components —
   mechanics pinned when the 3b lane is written, Arch-m5) or
   mount-namespace aliasing joins the frozen residual list by
   gate finding. Decided at STAGE 3b, recorded in the evaluation
   + README.
5. **Operand scope**: the same rule governs PC_BACKUP_PUSH_REMOTE;
   PC_BACKUP_REPO is guarded by the shim's path-spelling compares and
   PC_SANDBOX_HOME is an unjudged read-only source — the bind-alias
   face of the former and the unjudged face of the latter are
   RESIDUAL-LISTED by the S8 STAGE-6 gate's finding (2026-12-03:
   README frozen list items 7-8, deferred-findings #17/#18; the
   honest-form correction of this item, RT-M1/Arch-M1/Steward-M2 —
   the exact not-covered-form precedent is RT-C2/Arch-M2).
6. **`file://` refused** — a behavior change for the REPO operand
   (today `file:///*` is accepted); stated here so the port's
   expectation edits are explicit, not silent.
7. **Transport allowlist** (RE-SCOPED at cap closure —
   RT-C3/Arch-C2): a BASH-SIDE `_git` wrapper prefixes every
   TEST-mode git invocation it spawns with the non-file
   transports denied (`protocol.*.allow=never`; `file` stays
   permitted — the legitimate TEST pushes are local paths),
   pinned by a wrapper-sabotage lane. Scope, stated honestly: a
   NETWORK-transport-rewrite backstop only; a rewrite to a LOCAL
   path is NOT subsumed (file must stay allowed) and rests solely
   on the retained config-level refusals — the recorded residual
   (see the evaluation's defense-in-depth paragraph).
8. **Exit criterion is LANE-CHECKED, not generator-based** (S8-PG1
   Arch-m1): decision #20's own wording — "feed a non-local
   operand, expect refusal — a matrix lane, not a prose argument".
   No hypothesis dependency (the legacy CI legs install no extras).

## Record sequence field (deferred #10; DEFERRED OUT OF S8 at cap
closure — Arch-M4: the spec as drafted was incoherent with its own
purpose)

The cap-closure finding: "dates keep backing authority" contradicted
"Seq-less records sort before all Seq-ful" (the sort changes which
record is 'latest' under the withdrawal logic); the withdrawal
predicate for Seq-ful records was unspecified; and #10's motivating
defect (a future-dated filename shielding a ☑) remained unsolved.
Rather than rush a record-format change inside a port stage (the
bundling pattern that created S8), the Seq field is **deferred out
of S8 entirely**: ledger row #10 stays deferred to "the next record
format change", with the cap-closure analysis recorded there as the
starting spec (ordering-only + never touching the withdrawal
predicate + exact sort key TBD + forgery-suite classes TBD). S8
ships without it; nothing in the port depends on it.

## Platform + packaging constraints (S8-PG1 Steward-M4 / Arch-M5)

- **Python 3.8 floor**: both legacy CI legs run all of `tests/` on
  3.8 (ci.yml L54–93, `pip install pytest` + `-e . --no-deps`, no
  extras) — `scripts/backup_core.py` and its tests are
  3.8-syntax-clean (no `match`/`case`, no `dict |`, no
  `str.removeprefix`; the documented trap, 02-lessons L338–340) and
  **stdlib-only**.
- **Import seam**: no conftest.py exists today and no test imports
  from `scripts/`; the port adds `tests/conftest.py` inserting the
  repo root (or an importlib spec loader) — decided at STAGE 3a,
  recorded in the commit.
- **Packaging**: `scripts/` is repo-only (the wheel packages
  `proto_clean*` only, pyproject L31–32) — no packaging impact;
  stated so nobody "fixes" it into the wheel.
- **Windows disposition**: the bash-gated integrity lanes skip on
  Windows today (10 skipif sites, the 132 skips); the pure-Python
  module is unit-testable on Windows. STAGE 3a ADDS the module's
  unit tests as Windows-runnable where path semantics allow
  (pure functions: sanitize_env, redact, judge_target on synthetic
  POSIX-style paths) and keeps an explicit `skipif` for
  filesystem-dependent containment tests — the Windows leg count
  will rise; the coverage table below tracks it.

## Coverage arithmetic (S8-PG1 Steward-M3 — tracked so checklist
item (e) always has a stable expected number)

| Surface | Today | After 3a (expected) | After 3b (expected) | After 3c/4/5 |
|---|---|---|---|---|
| Matrix checks (bash) | v5 20 · v6 22 · v7 25 · v8 19 · v9 26 · v10 9 = 121 | 121 total preserved; the five re-homed demo lanes (v8 E20, v9 E25/E29, v10 E31/E34) re-point at module seams, still 121 | **122** total: quartet lanes re-shaped in place (E3/E28/r2 → refusal expectations); E11 → the two-lane re-homing, BOTH lanes INSIDE v6 — v6 = 22−1+2 = **23 checks** (lane map: −1 old E11, +1 success lane, +1 hook-rejection failure lane) — CORRECTED at S8-PG1-iter3, RT-M1/Arch-M1/Steward-M1: all three roles derived 122 and the prior "121 preserved / (22, re-shaped)" cell was off by one and underivable; message-token rule keeps L989/L1151/L1187 + the matrix twins green unedited | unchanged **122** through the STAGE-6 gate; retirement BY that gate's finding (or later), with the per-lane table as the count map; post-gate disposition (2026-12-03): RETAINED as the standing outside-in oracle (see the STAGE-6 block above + the backups README) |
| Integrity suite | 16 tests (728+9 local; 737×4 POSIX; 605+132 Windows) | LANDED at 3a: 16 + 19 (`tests/test_backup_core.py`) = local **747+9**; expected CI 756×4 POSIX / 614+142 windows — the module unit tests + the seam-anomaly lane + the demo re-homes' pytest twins (all FOUR at 3a: E20/E25/E29/E31); v10 E34's twin lands at 3c (its mechanism, merge_union's union-prefers-OURS, is 3c surface — S8-PG1-iter3 Arch-m3; counts recorded at each stage commit); +1 at 3a from the item-(6) root-scope-protection integrity lane (S8-PG1-iter4-i1, A-C1 — recorded at the 3a commit) | + LANDED at 3b: the battery 19 → **24** (the two pattern-parity lanes, the `_git`-wrapper sabotage lane, the device/inode containment lane, the E11b pytest twin, the file-token unit — net +5; the 3a family units CONVERTED to the inverted semantics in place; `_norm_url`'s unit retired with the normalizer) — actual recorded at the 3b commit | + LANDED at 3c: +1 — v10 E34's pytest twin (merge_union union-prefers-OURS through the real CLI delivery path + the keys-and-values scrub + the clock seam; Windows-runnable) = local **753+9** / CI CONFIRMED 761+1×4 POSIX / 616+146 windows (run 46430463337, 7/7 legs); the heredoc cutover itself behavior-preserving (actuals + the rsync-limited local-verification disclosure recorded at the 3c commit); + LANDED at 4a: +6 — the six home-less matrix lanes ported (`tests/test_backup_matrices_ported.py`: E1/E2/E6/E8 rsync-gated skips on the rsync-less sandbox, E4/E5 pre-rsync) = local **743+13** (the 12 rsync-lane failures disclosed at 3c unchanged), CI CONFIRMED **767+1×4 POSIX / 616+152 windows** (run 46442363933, 7/7 legs, API-verified 2026-11-30 — the prediction confirmed exactly); the STAGE-4b planted-alias lane (count recorded at the 4b commit) | + LANDED at 4b: +2 — the planted-alias push-time-recan driver lane (the ordering observable per 4b (a): the guard's verdict consumed first, the suffix symlink planted after judgment with the lstat+readlink loud verification, the LIVE-extracted `_pc_recan_push_target` driven with `_alarms` stubbed — exit 6 + `verdict=refuse` + the `production checkout` criterion + `alarms-fed branch_push=failed`; E30-style LOUD skip where the production anchor is absent; scratch-only plant per (b), zero push, zero mutation) + the structural call-site pin (Windows-runnable; the three call sites + the refusal-path ordering) = local **745+13** (the 12 rsync-lane failures disclosed at 3c unchanged), CI CONFIRMED **769+1 ×4 POSIX / 617+153 windows** (run 46459636835, 7/7 legs, API-verified 2026-11-30 — the POSIX prediction confirmed exactly; the windows skip prediction was off by one — the planted-alias lane's POSIX skip counts on windows too — corrected with the derivation); + LANDED at 5: +5 — the Stage-5 shim-contract lanes in tests/test_backup_core.py (battery 27 → 32): the thin-shim/no-duplicated-core structural pin + the seam-resolution/hook-guard/exit-code contract pin (both Windows-runnable) + the clock-hook PROD-refusal lane + the unknown-neutralize fail-closed E2E lane (both pre-rsync POSIX) + the clock+message forwarding E2E lane (rsync-gated POSIX) = local **768+9** derived on an rsync-bearing machine, integrity 18, matrices 122/0; CI CONFIRMED 776+1 ×4 POSIX / 619+158 windows (run 46701633223, 7/7 legs, API + job-log verified 2026-12-02 — the two structural lanes pass on windows, the three POSIX lanes skip there: 617+2=619 passed, 155+3=158 skipped, collection 777, the derivation confirmed exactly); local battery at 6c401eb integrity 18 + battery 38 + matrices 122/0; + LANDED at the Stage-5 UPTAKE: +1 — the remote-plumbing operand-redaction sed parity lane (`test_redact_parity_remote_plumbing_sed_covers_redact`, battery 32 → 33) = local **769+9**, CI CONFIRMED 777+1 ×4 POSIX / 620+158 windows (run 46735848910 at the uptake commit `bfbd427`, 7/7 legs, API + job-log verified 2026-12-02 — the parity lane ran on windows, not skipped) |
| The quartet | E3, E11, E28 rc-0/exemption lanes; machine-r2 rc-0 | unchanged (no 3a edits — no quartet lane references the identity) | E3/E28/r2 → refusal lanes; E11 → v6 two-lane re-homing (success + hook-rejection failure); scrub unit-pin + parity lanes | ported per-lane equivalents at 4a (LANDED: the quartet's homes are in the map below; the six home-less lanes ported +6) |

Every stage commit records its ACTUAL numbers beside these expected
numbers; a number that drifts without a lane map is the E4 class
(the expected cells are derivable from the ledgered 3a/3b edit
lists — corrected at cap closure, Steward-M1, and again at
S8-PG1-iter3: the post-3b cell was off by one, RT-M1/Arch-M1/
Steward-M1 — derivation: E11 1→2 inside v6 ⇒ v6 23 ⇒ total 122).

## Per-lane mechanism map (STAGE 4a — LANDED 2026-11-30)

Every matrix lane's post-conversion home. Check counts are the
EXECUTED `ok` assertions per lane (loop bodies × their target
count); the per-matrix totals stay pinned by the matrices
themselves (20/23/25/19/26/9 = 122), which remain re-runnable and
green through the STAGE-6 closing gate. **PORTED** marks the six
lanes with no prior pytest home — they live in
`tests/test_backup_matrices_ported.py` and drive the REAL
entrypoint.

| Lane (checks) | Post-conversion home |
|---|---|
| v5 E1 (5) | **PORTED** `test_e1_twin_poisoned_manifest_value_scrubbed_and_heals` (value-poison E2E + the marker) + the KEY-shaped variant already at `test_backup_script_union_scrubs_dict_keys` |
| v5 E2 (3) | **PORTED** `test_e2_twin_remote_file_outside_harness_excluded` |
| v5 E3 (3) | the 3b refusal conversion: `test_backup_script_mainpush_redaction_and_trace_hygiene` r2 (URL operand refuses rc 6, no credential, no userinfo fragment on the refusal surface) |
| v5 E4 (2) | **PORTED** `test_e4_twin_canary_sabotage_exits_five` (both mutation shapes, depth-mirrored probe) |
| v5 E5 (2) | **PORTED** `test_e5_twin_input_validation_refuses` |
| v5 E6 (1) | **PORTED** `test_e6_twin_rsync_checksum_catches_same_size_edit` |
| v5 E7 (2) | `test_backup_script_hermetic_cycle` step 3 (planted secret → exit 4, remote tip unmoved, main checkout clean) |
| v5 E8 (2) | **PORTED** `test_e8_twin_hook_rejection_alarm`; the fetch-FAILED streak variant at `test_backup_script_alarm_survives_unreachable_remote` |
| v6 E9 (8) | `test_backup_script_guard_refuses_github_spellings` (subdomain family incl. credentialed + the gist remote name + the clean local lane; the matrix's case-variant subdomain spelling exercises the same case-insensitive mechanism the apex case-variant pin proves) |
| v6 E10 (8) | `test_backup_script_overrides_all_or_none` (all 1-of-3/2-of-3 partials) + the TEST-on-production refusals at `test_backup_script_production_is_opt_in` and the guard's prod-spelling block |
| v6 E11a (1) | `test_backup_script_mainpush_redaction_and_trace_hygiene` r3 (clean lane under the hostile trace family) + the guard's clean lane |
| v6 E11b (1) | the E11b pytest twin `test_e11_failure_redaction_label_witness` |
| v6 E12 (4) | `test_backup_script_union_scrubs_dict_keys` (key-poison heal + append-only + note normalization + no brick) |
| v6 E13 (1) | `test_backup_script_refusal_never_echoes_target` |
| v7 E14 (9) | the guard's empty-credential spellings (empty userinfo/port/both, scp empty path, credentialed empty subdomain) + the `prodscpempty` remote name + the clean lane |
| v7 E15 (11) | the guard's production push-target spellings (literal, file://, trailing slash, .git, symlink, //) + the repo-operand physical compares (repolink, repolink/, parentlink, //) at `test_backup_script_production_is_opt_in` + the guard's clean lanes |
| v7 E16 (2) | the guard's insteadOf rewrite-refusal + the env-inertness block in `test_backup_script_guard_refuses_github_spellings` |
| v7 E17 (1) | the hygiene lane's zero-trace assertion (`trace:` absent from a hostile GIT_TRACE=1 clean run) |
| v7 E18 (2) | `test_backup_script_index_rescan_positions` (position pin + the pre-scan negative control) |
| v8 E19 (10) | the guard's empty-authority family + multi-@ ssh userinfo spellings + the `doublescp` remote name + the clean lane |
| v8 E20 (6) | the guard's RELATIVE refusals (../bare, ./bare, ../../prod) + the neutralized twin `test_neutralized_relative_lands_on_worktree_base` |
| v8 E21 (2) | the guard's pushurl-divergence mutation block (fetch-url innocent, pushurl github → refused) |
| v8 E22 (1) | `test_backup_script_refusal_never_echoes_target` (unresolvable credentialed scp target → rc 6, no echo, [REDACTED]) |
| v9 E23 (4) | the guard's percent-encoded host spellings (%67, %2e, subdomain) + the clean lane |
| v9 E24 (5) | the guard's ext::/fd:: spellings + the `extrans` remote name (vendor::/[::1] ride the same transport-denylist mechanism) |
| v9 E25 (3) | the guard's pushInsteadOf refusal (rewrite target untouched) + the neutralized twin `test_neutralized_pushinsteadof_lands_in_rewrite_target` |
| v9 E26 (2) | the guard's scp :22: spelling + the `scp22` remote name (the plain-remote control is the clean lane) |
| v9 E27 (3) | the guard's git-dir identity refusals (subdirectory + linked worktree) + the GIT_DIR-scrub inertness block |
| v9 E28 (5) | the guard's raw-IP + multi-dot + trailing-dot spellings + the loopback refusal (the inversion, `..._redaction_and_trace_hygiene` r2) |
| v9 E29 (2) | the guard's `relhide` remote (remote-carried interior-..) + the neutralized twin `test_neutralized_relative_reaches_unjudged_sink` |
| v9 E30 (2, conditional) | the mechanism is machine-proven synthetically at `test_inode_containment_catches_bind_alias` (device/inode identity); the production-present branch of the bash lane stays the outside-in oracle through STAGE 6 |
| v10 E31 (3) | the guard's includeIf refusal (by FILE content, rewrite target untouched) + the neutralized twin `test_neutralized_includeif_materializes_rewrite` |
| v10 E32 (2) | the guard's fetch-side divergence block (url=<github-spelled> + pushurl=<local> refused) |
| v10 E33 (2) | the guard's symlinked-.git identity refusal |
| v10 E34 (1) | the E34 pytest twin `test_e34_twin_merge_union_prefers_ours` (union-prefers-OURS + keys-and-values scrub + the clock seam) |
| v10 E35 (1) | the redact scp-echo unit (`test_redact_userinfo_and_token_shapes`) + the credentialed-refusal no-echo asserts in the guard/refusal lanes |

## Invariants held throughout

- The suite stays green at every stage (baseline 728 passed + 9
  skipped local / 737×4 POSIX, 605+132 Windows, wheel + Android
  CI); new coverage extends tests in place per the house rule.
- STAGE 3a is parity-only: the SURVIVING checks (everything
  outside the ledgered 3a edit list — identity re-pointing,
  de-hardcoding, the five demo-lane re-homes) green with zero
  semantic expectation edits is the equivalence proof; STAGE 3b
  changes semantics in its own commit, against its own ledgered
  edit list.
- Mutation probes patch BOTH SIDES (the guarded identity AND every
  real-path lane) or run only where the production path does not
  exist; probe batteries snapshot the WORKING TREE
  (sixth-incident rule); zero production contact. With the
  delegation at STAGE 3a there is exactly ONE guarded identity
  (the module's) — the both-sides rule is unambiguous from that
  commit.
- Every fix cycle refreshes the fix-cycle doc checklist (a)–(f) in
  the SAME commit, and re-runs ALL verification matrices, not just
  the new one (item (e) is amended at the STAGE 5 retirement
  commit to point at the ported suite).
- The record-before-fix-cycle rule: a gate's iteration-1 record
  lands in its OWN commit before the fix cycle starts (this plan's
  amendment cycle followed it: record `f422afe`, then this commit).

## Per-stage verification commands (S8-PG1 Steward-m4)

- STAGE 3a/3b/3c/4a/4b/5 boundaries: `python -m pytest -q -p no:asyncio`
  (full suite) + `bash harness/backups/matrices/verify_backup_
  v5.sh` … `v10.sh` (all six) + the module unit tests; STAGE 3b
  additionally: the quartet lanes' new expectations + the scrub
  unit-pin; STAGE 4: the per-lane mechanism table complete;
  STAGE 5: the amended checklist (e) + README in the same commit —
  this obligation attaches ONLY to the RETIRE option; the SHIM
  decision (decision #27) keeps checklist (e) + the README pointing
  at the matrices, which stay re-runnable through the STAGE-6 gate.
- STAGE 6: pre-gate verification per the process doc (CI on the
  closing line, check-runs + job logs).
- HERMETICITY CAVEAT (added at the S8-PG1-iter4-i2 closure —
  RT-i4i2-m3, incident-backed this session): the backup lock
  (/tmp/pc-sandbox-backup.lock, script L135) is a single global
  path, so PARALLEL three-role gate execution on one host can
  produce rc-3 "another backup is running" false-fails in suite
  tests that touch the lock (observed in the iter4-i2
  verification runs, disclosed in the gate record); re-run
  affected tests serially and disclose per the false-fail
  discipline — lock namespacing is port-stage material under
  the decision-#18 capability freeze.

## Port-time notes (ledgered from S8-PG1 minors)

- sandbox_backup.sh L1132 cites "scripts/verify_backup_v7.sh" —
  stale since G1-iter6 (the matrix lives at
  harness/backups/matrices/); LEDGERED into the 3a edit list
  item (5) at S8-PG1-iter3 (RT-m2) — fixed at STAGE 3a.
- Module Windows skip policy per the platform section above.

## Open decisions (updated at cap closure)

1. ~~The loopback-trio conversion~~ — DECIDED at S8-PG1: the QUARTET
   converts per the amended evaluation (all three roles converged;
   disagreement would have escalated).
2. CI-forcing choice for the matrices (STAGE 4b): ported-pytest-only
   vs ported-pytest + bash-matrix CI job until retirement — still
   open; decided at STAGE 4b.
3. ~~Module location~~ — DECIDED at cap closure (RT-m5: the platform
   section already reasons from it; deciding before 3a):
   `scripts/backup_core.py` — adjacent to the script it ports,
   repo-only (not in the wheel), imported via tests/conftest.py;
   `harness/` rejected because the module is the ported
   implementation, not governance process documentation.
4. ~~Shim vs retire for the bash entrypoint at STAGE 5~~ — DECIDED
   at STAGE 5 (2026-12-02, decision #27): **SHIM**. The entrypoint
   stays as the thin compatibility layer over the module; the
   ported core is already single-sourced (3a–3c) and the remaining
   bash is the module contract's pinned stays-in-bash surface, not
   duplicated business logic (the Stage-5 thin-shim lane pins this
   mechanically). Retirement was rejected on the merits: all six
   matrices (122 checks) + every entrypoint-driving pytest lane
   invoke the entrypoint, and Arch-M5 pins the matrices as the
   outside-in oracle THROUGH the STAGE-6 gate — retiring their
   entrypoint before that gate destroys the gate's independence.
   The blast radius is avoided, not migrated; a future retirement
   (if the STAGE-6 gate orders one) carries the full Arch-m6
   same-commit amendment set.
