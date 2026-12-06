# Consensus Gate — S2 results gate (S2.11, the final acceptance gate for milestone S2)

Stage: S2
Date: 2026-12-06

Reviewed commit (pinned): `45191b74847cc602943156acb89c805ddb73d1e4`
== HEAD == origin/main (the Execution 22 close-out postscript; the
deliverable code is unchanged since the remediation commit
`9b9b9ad142df8c8451cefb58ec73d43b2b02e62e` — the v0.6.3 tag target;
everything after it is documents-only). Predecessors: the S2
adversarial pre-gate (`2026-12-04-s2-pre-gate.md`, CONSENSUS REACHED
at iteration 2 — it judged the PLAN; this gate judges the RESULTS),
the S8 STAGE-6 closing gate (`2026-12-03-s8-stage6.md`), the S1
closing gate (`2026-11-25-S1-closing-gate.md` — the results-gate
precedent), decisions #24/#29/#30.
Date constraint verified: 2026-12-06 > 2026-12-04 (the pre-gate
record, CONSENSUS, declares S2 — no same-date tie; the S2-declaring
record set is exactly {the pre-gate, this record}; no other record
declares S2 or any S2x substring id).

## Authorization and scope

Ordered by the project owner's Execution 23 instruction (this
session): execute S2.11 — the Final Results Gate — and nothing
beyond it. The instruction pre-recorded no outcome, constrained no
verdict, and explicitly forbids beginning S3. Scope per the roadmap
preamble ("Every stage below requires an adversarial consensus gate
BEFORE work starts … and another covering its results before the
NEXT stage proceeds") and the plan's S2.11 definition ("the S2
RESULTS gate (a separate adversarial gate) before the next stage
proceeds; not part of this plan's execution"): S2's deliverable
closure — the eight S2-gated ledger rows (#1–#4, #7, #13, #14, #16),
the #19 exclusion's continued validity, the release mechanics
(SHA-256 checksums, the WCAG contrast corpus, the seven-file version
bump, the 12/12 release watch, the 13 assets), the S2.10 close-out,
the dispositions (#1's re-scope under decision #30), docs
consistency, and the roadmap state. NOT in scope: re-judging the
closed S8 stage (its residuals #17/#18 ride S6; ledger #10 rides the
next record-format change) — per the S1-closing-gate precedent of
judging the stage's own deliverable, not other stages' subsystems.

## Launch and verification (orchestrator)

Three roles launched as independent agents, no shared context, no
visibility into each other's verdicts before publishing; each
received a self-contained brief (pinned commit, reading list, scope,
safety rules, verdict format) containing no outcome expectation.

Launch-mechanics disclosure: the initial parallel launch of the
Devil's Architect and the Ship Steward exceeded the harness's task
deadline without returning reports (scratch processes from the dead
launches were observed mid-verification — including a live
sandbox_backup hermetic-cycle child — and were terminated; no
repository effect). Both were relaunched with IDENTICAL verdict-blind
briefs; the Red Team's verdict was not disclosed to them. All three
verdicts below were produced independently, each before seeing any
other.

Orchestrator pre-launch verification (read-only; executed BEFORE any
modification): suite 853 passed + 13 skipped / 0 failed (136.31 s);
integrity 20/20 (21.65 s); matrix v10 spot-run 9/0; HEAD ==
origin/main == `45191b7`, working tree clean except the known
update_memory.py activity rotation (diff inspected: rotation-only);
`v0.6.3` -> `9b9b9ad` local + remote (`ls-remote`); release id
471001899 published 2026-12-06T07:56:39Z (not draft, not prerelease),
exactly 13 assets, every asset digest matching the body Checksums
section; the backups-branch manifest entry #58 (seq 58, ts
2026-12-06T09:43:44Z, message "release v0.6.3", git_head `fa4a14b`,
main_push ok) on branch tip `4e9f38ac70cec51cedccaa44006a360cc05d37cd`,
entry sequence append-only; decisions end at #30; the S2 roadmap
glyph unchecked; zero commits touching scripts/ across the 33-commit
S2 implementation line (`38d887a..45191b7`).

Verification executed by the roles themselves (read-only; scratch
work in /tmp only; API GET requests only; the origin-embedded token
used per the 02-lessons extraction convention, never printed, never
stored):

- Integrity suite: **20 passed** — all three roles independently
  (22.6 s / 22.58 s / 25.16 s).
- Full suite: **853 passed + 13 skipped, 0 failed** — all three
  roles independently (128.5 s / 142.55 s / 140.42 s) — exact
  baseline match. Concurrency disclosure: the Red Team's first runs
  observed the harness's serial backup lock ("another backup is
  running; aborting") against co-located role batteries (a live
  foreign sandbox_backup process was directly observed holding the
  shared /tmp lock); every affected lane (5 integrity lanes + 9
  full-suite backup-script lanes) passed in isolation and in 11
  consecutive clean loops — the lock working as designed; zero
  production contact; not a finding (the harness is S8-closed
  scope).
- Matrices: the Ship Steward ran ALL SIX serially from the repo
  root — v5 20/0, v6 23/0, v7 25/0, v8 19/0, v9 26/0 (the E30
  production-containment lanes ran loudly), v10 9/0 = **122 checks,
  0 failed, zero skips** (13.2/10.3/9.3/5.7/9.5/6.7 s). The Red Team
  independently reproduced all six (122/0) in its battery.
- Release evidence (API + download): release id 471001899,
  published, not draft/prerelease, exactly 13 assets all state
  uploaded, byte sizes matching the Exec-21 inventory; the body
  Checksums section carries exactly 13 SHA-256 lines; all 13 asset
  digests match the body lines bidirectionally (verified by two
  roles independently); the D5.4 spot check re-executed by two roles
  (Proto-Clean-0.6.3-linux-x86_64-portable.tar.gz downloaded, 67,796,272
  bytes, sha256 = 86371a4e56c69ea09ee982aad81b57c72bd16a22c11736810eb57e73279ed37e
  — matches the body line, the API digest and the documented
  expected value); the body's counts say 865 in both occurrences,
  all 13 download-table filenames say 0.6.3, the "New in v0.6.3"
  headline present; the tag ref -> 9b9b9ad… (API + local unanimous).
- CI (API): the release run 47624290517 **12/12 success** (both
  macOS legs attempt-1 green — the S2-R17 variance class did not
  occur; the publish job's D5 guard step green, "exactly the 13
  expected release assets" in the job log); main CI 47623837172 at
  `9b9b9ad` 7/7 (per-leg 865+1 × 4 POSIX / 708+158 windows; the
  3.1.1 manylinux wheel resolving from the `<3.2` cap on every 3.12
  leg); 47632806163 at `fa4a14b` 7/7 (the ubuntu leg 865+1 verified
  from the job log); 47514465566 at `4d14ac5` 7/7 (the stamped 865
  confirmed by the bump's own run); the Exec-17 run 47484789003's
  android job log carries all 37 unit tests PASSED BY NAME incl. the
  8 row-#1 lanes; the S2.2–S2.7 head runs all success (47287391987,
  47288403315, 47335056198, 47382122281, 47392147316, 47402757871,
  47403526282, 47419751790, 47484259450); the original failed run
  47526997265 remains completed/failure at `d18b8fb`, preserved
  un-re-run.
- Close-out (API, on the sandbox/backups branch): tip `4e9f38a…`
  ("[sandbox-backup] release v0.6.3"), parent `b68eaa3` (the seq-57
  entry); the manifest's last entry = seq 58, ts 2026-12-06T09:43:44Z,
  trigger event, message "release v0.6.3", git_head `fa4a14b`,
  git_branch main, main_push ok, prev_branch_push ok; the entry
  sequence append-only (...53,54,55,56,57,58); state.json refreshed
  at 09:43:44Z with git_head `fa4a14b`; the close diff = 33 files,
  manifest +10 lines (entry #58 only).
- Hostile re-execution (Red Team, scratch clone at the pinned HEAD):
  load_settings wrong-top-type battery ([]/null/"str"/42/true plus
  float/nested/unicode extras — all fall back to defaults, zero
  exceptions); _hex_to_rgb hostile classes (padded forms PARSE — the
  remediated lstrip-before-strip defect; 0x-prefixed/empty/bare-#/
  ws-only/rgb()/non-hex/embedded-ws/negative/wrong-length all raise
  ValueError naming the input class; non-str raises TypeError); the
  raw-hex grep returns zero on the three painter modules;
  semantic_colors.py carries exactly the six documented constants;
  the allow-list scanner probed at its boundaries (aliased/wildcard/
  in-function imports FLAGGED; module-alias attribute access,
  dynamic imports, runtime-constructed hex BYPASS — all within the
  disclosed scanner limits named in the row and the test docstrings);
  both planted-offender negative proofs re-executed (a planted
  `from .md3 import DARK_SCHEME` in tray.py FAILS the lane; a planted
  `"#22c55e"` in resources.py FAILS the hex-ban lane); the D5
  guard-step hostile simulation re-executed against the workflow's
  own extracted step scripts (12-file set FAILS naming the missing
  asset; 14th glob-match FAILS naming the unexpected; lantern-box
  residue does NOT fail — the RT-C1 model; a stale-0.6.2-named set
  FAILS naming both sides); the contrast raised-floor negative proof
  re-executed (the corpus lane fails at 6.4698:1 with full
  diagnostics, identical to the S2.6/S2.7 executions); the accent
  cache residual shape re-verified (one probe over repeated reads;
  set_accent("system") invalidates; None cached with brand
  fallback); zxing-cpp 3.1.1 QR round-trip decodes exactly.
- Sneaked-changes audit (git, `38d887a..45191b7`, 33 commits, the
  boundary verified as 4521cb6's parent): zero commits touch
  scripts/ (the #19 condition holds mechanically); `9b9b9ad` touches
  exactly requirements.txt + pyproject.toml (2 lines); the bump
  `4d14ac5` carries the seven D8 version files + the disclosed PM §4
  activity refresh (see RT-m2 below); .github/workflows/ touched
  only by the authorized S2.6 checksum restructure (`b8ad514`) and
  the authorized S2.8 body edits (`4d14ac5`); ci.yml untouched.
- Pre-recording census: the roadmap S2 glyph is the unchecked box
  (single occurrence, no ◐/☑ variant); PROJECT_MEMORY §2's S2
  checkbox unchecked; the only `Stage: S2` consensus record is the
  2026-12-04 pre-gate; repo-wide greps found only conditional
  mentions ("flips only at the S2.11 results gate", "NOT started",
  "NEXT") and the historical Execution-19 wait-state line (a
  superseded past-state fact, not a pre-assertion). No doc
  pre-asserts this gate's outcome.

## Roles (independent, parallel, no shared context)

| Task | Role | Verdict | Method |
|---|---|---|---|
| S2RG-R | Red Team | **PROCEED-WITH-FINDINGS** | hostile re-execution of every ledger-row resolution + release falsification end-to-end (API, digests, D5.4 download, guard simulation) + the 33-commit sneaked-changes git audit + the pre-recording census |
| S2RG-A | Devil's Architect | PROCEED-WITH-FINDINGS | full landed-design review (semantic_colors, theme cache/registry, publish-job restructure, contrast corpus, the cap decision, the #30 re-scope boundary) + the #19 exclusion boundary + roadmap sequencing + retrospective drift + doc rot |
| S2RG-S | Ship Steward | PROCEED | baseline exact (853+13/0, integrity 20/20, ALL SIX matrices 122/0) + the 15-run CI table + release evidence 13/13 digest matches + the D5.4 spot check + the close-out/backup verification + docs accuracy + no-pre-recording |

**Consensus: REACHED at iteration 1 — all three roles independently
returned PROCEED or PROCEED-WITH-FINDINGS (zero BLOCKs, zero
criticals). Findings are addressed below (fix in this commit, file
at the ledger, or accept with recorded reason).**

## Verdicts (verbatim from the agents' verdict blocks)

### Red Team — PROCEED-WITH-FINDINGS

```
VERDICT: PROCEED-WITH-FINDINGS
CRITICAL: none
MAJOR: none
MINOR: (1) PROJECT_MEMORY.md non-canonical stale figures — §1 "v0.6.2 (released; 684 tests at tag)" and §3 full-suite bullet "777+9 @ 3e1bde2" lag the v0.6.3 / 853+13 state (canonical baseline docs are current); fix-or-file at the glyph-flip commit. (2) Bump commit 4d14ac5 carries an eighth file (PROJECT_MEMORY.md auto-activity rotation) beyond the seven D8 files — disclosed in-commit and mandated by the PM §4 riding-refresh protocol; D8's one-commit/seven-files requirement is satisfied; correct the gate-checklist phrasing, no code action.
```

Condensed evidence register (full prose in the agent's report):
RT-m1 — `PROJECT_MEMORY.md:10` ("v0.6.2 (released; 684 tests at
tag)", unchanged since the pstack bootstrap `89b1d70`) and the §3
full-suite bullet still leading with "777 passed, 9 skipped … at the
PR #10 merge head `3e1bde2`" — 80 lanes / one release stale; the
three canonical baseline docs (adversarial-consensus parenthetical,
00-project-state, 02-lessons) are current at 853+13, and
PROJECT_MEMORY's own header rule ("deep state … indexed here, never
duplicated") predicts exactly this rot of duplicated figures.
RT-m2 — `git show --stat 4d14ac5`: the seven D8 files plus
PROJECT_MEMORY.md (+31/−25), the update_memory.py auto-activity
rotation, disclosed in the commit message ("The update_memory.py
activity refresh rides with this commit per PM §4") and mandated by
the PM §4 protocol; D8's operative requirement (all seven version
files in ONE commit so no platform reports a stale version) is
satisfied — the phrasing correction is the only action.
Everything else attacked held: the hostile batteries, the release
falsification attempts (12/12, 13 assets, 13 checksum lines, digests,
tag target, byte sizes, workflow authorship, spot-check sha256 all
reproduced), the pre-recording census (clean), and the sneaked-changes
audit (scripts/ pristine across all 33 commits; workflows limited to
the two authorized commits; ci.yml untouched; 9b9b9ad exactly two
files).

### Devil's Architect — PROCEED-WITH-FINDINGS

```
VERDICT: PROCEED-WITH-FINDINGS
CRITICAL: none
MAJOR: F1 — PROJECT_MEMORY.md §3 Full-suite contract stale at 777+9 (and §1 at "v0.6.2/684 tests") while its own §3 CI bullet carries 865+1; refresh both to the current 853+13/v0.6.3 state in the gate's fix cycle, or record an explicit deferral a steward accepts.
MINOR: F2 — the zxing-cpp cap-lift condition (Exec-21 §10.3) has no ledger row/roadmap anchor and its primary record (the 20A report) is not repo-resident; file it at the ledger (gate-before S6) or a roadmap S5/S6 line. F3 — the release runbook's transcribed ledger set and stale-count examples are two releases old; drop the transcription (keep the ledger pointer) or re-stamp at the next runbook touch.
```

Condensed evidence register (full prose in the agent's report):
Arch-F1 (MAJOR) — the same two lines as RT-m1, escalated to MAJOR:
PROJECT_MEMORY is the FIRST file the session-start drill reads and §3
is the baseline-reproduction contract; a half-refreshed contract
(adjacent bullets disagreeing by 76 lanes) is exactly the
stale-baseline class the fix-cycle doc checklist was adopted to stop
after it recurred in three consecutive gates
(`adversarial-consensus.md:121-127`); the close-out edited this file
(its §2/§3 items) and left it internally inconsistent.
Arch-F2 (MINOR) — the cap `zxing-cpp>=2.1,<3.2`
(`requirements.txt:8`, `pyproject.toml:20`) has its lift condition
only in session-log prose (Exec-21 §10.3: lift only when a stable
regression-free 3.2.x (≥ 3.2.2) ships AND the Linux onedir target no
longer needs cp310 wheels), referencing the 20A investigation report
that is not repo-resident; nothing forces a future gate to re-examine
the cap once its exit matures; the ledger is the process's own
mandatory re-examination vehicle.
Arch-F3 (MINOR) — `03-release-runbook.md` §2 still transcribes the
S2-gated set as "#1, #2, #3, #4, #7" and anchors the body-count
example on the pre-S2 stale counts ("684/678"); the runbook
self-warns and the plan documents the drift, so the risk is
contained — but it will mislead the next release cycle the same way
it did before.
Design concurrence (the attacks that did not land): D1's
semantic_colors.py is the single sanctioned hex home with the AST ban
making drift structurally detectable, not a parallel-constants
module; D4's cache + weak registry matches the amended plan precisely
with the residual honestly shaped (the per-re-apply re-probe mandated
by the row's own legacy-leg sentence; the raising-listener-dropped
tradeoff is the specified, gate-remediated, tested shape); D5's
publish-job four-place asset-name coupling is documented and
tripwired; D6's corpus is a sound regression gate (silent
pair/seed/mode loss fails, formula rot fails, corpus erosion fails);
D8/§19 all landed; every deviation owner-authorized and
provenance-complete (the tag replacement recorded, the original
failed run preserved — API-verified this gate); the roadmap
post-S2 sequencing coherent (S3 blocked by S6, the 54-advisory fold
at S6, S7 by v0.7); the three canonical baseline docs agree; nothing
non-S2 swept into S2's closure; nothing S2-essential left unjudged
(S2-R1…R21 dispositioned with evidence; S2-R22 is this gate).

### Ship Steward — PROCEED

```
VERDICT: PROCEED
CRITICAL: none
MAJOR: none
MINOR: none
```

Condensed register (full prose in the agent's report): baseline
reproduced exactly (integrity 20/20 in 25.16 s; suite 853+13/0 in
140.42 s; all six matrices serially 20/23/25/19/26/9 = 122/0, zero
skips, E30 loud); the 15-run CI table all matching the records (the
release run 12/12 with job IDs matching the Exec-21 log; 47623837172
and 47632806163 7/7 with per-leg counts from the job logs — 865+1
ubuntu / 708+158 windows; the android per-test evidence 37 PASSED
lines incl. the 8 row-#1 lanes; the preserved failure confirmed);
release evidence complete (13 assets all uploaded, sizes matching,
13/13 digest matches, counts 865 ×2, zero stale filenames, the D5.4
spot check PASS on its own download); the close-out's five ordered
steps verified incl. the backups-branch entry #58 and the append-only
sequence; the three canonical baseline docs agree; 15+ session-log
headline claims spot-checked, every one mapping to verifiable
evidence; no pre-recording; historical evidence intact. Candidates
examined and dismissed with reasons: the published body's Checksums
section followed by GitHub's auto-appended changelog (the "at the
END" claim describes the workflow-constructed body.md, true at
publish; no doc claims the published body terminates with Checksums;
the D5 acceptance — exactly 13 digest lines matching assets — holds);
the three disclosed release-risk residuals (row #1's post-release
device-QA follow-up; the cap trade-off; the onedir non-bundling) are
owner-sanctioned, recorded, and ledgered — honestly tracked, not
violations.

## Findings and resolutions

All findings are addressed in this commit (fix), filed at the
ledger, or accepted with a recorded reason; none blocks the close.
Zero criticals, zero majors outstanding after resolution.

1. **Arch-F1 / RT-m1 (PROJECT_MEMORY's duplicated baseline contract
   is stale: §1's project line "v0.6.2 (released; 684 tests at tag)"
   and §3's full-suite bullet "777+9 @ `3e1bde2`" — while the same
   file's §3 CI bullet carries the current 865+1)** — **FIXED in
   this commit**: §1's project line re-stamped to v0.6.3 (865 tests
   at tag per POSIX CI leg) and §3's full-suite contract bullet
   refreshed to 853+13 at the v0.6.3 tag head with the derivation
   chain kept intact. Found independently by both technical roles
   (the Architect at MAJOR per the fix-cycle checklist's
   stale-baseline class, the Red Team at MINOR); the single fix
   discharges both.
2. **Arch-F2 (the zxing-cpp `<3.2` cap-lift condition lives only in
   session-log prose; the referenced 20A investigation report is not
   repo-resident; no ledger row or roadmap anchor forces
   re-examination once the exit condition matures)** — **FILED with
   ledger row #20** (gate-before S6 — the security/dependency review
   where the 54-advisory dependabot fold already lives per decision
   #24 D2): re-examine the cap at S6 (3.2.x cp310 wheel availability
   + the upstream #1205 regression class), lift or re-pin with
   evidence, and consider making the 20A-class resolution-matrix
   procedure repo-resident. The row lands in this commit.
3. **Arch-F3 (the release runbook §2's transcribed ledger set and
   body-count example are two releases stale)** — **FIXED in this
   commit**: the transcription re-stamped to the v0.6.3-resolved
   shape with the ledger pointer kept authoritative (the runbook's
   own "the ledger … is authoritative; do not rely on any list
   transcribed here" warning stands).
4. **RT-m2 (the S2.8 bump commit `4d14ac5` carries an eighth file —
   PROJECT_MEMORY.md — beyond the seven D8 version files)** —
   **ACCEPTED with reason**: the eighth file is the update_memory.py
   activity rotation mandated by the PM §4 riding-refresh protocol
   (every commit in the chain carries the same riding refresh),
   disclosed in the commit message itself and fully visible in the
   pushed diff; D8's operative requirement — all seven version files
   in ONE commit so no platform reports a stale version — is
   satisfied (verified: all seven carry 0.6.3/versionCode 9 at HEAD).
   Recorded correction: the gate checklist's phrasing "exactly the
   seven D8 files" should read "the seven D8 files plus at most the
   disclosed PM §4 riding refresh". No code action.

## Closure

S2 closes on its deliverable. The eight S2-gated ledger rows are
resolved with executed evidence (rows #2/#7/#14 at S2.3, #13/#16 at
S2.2, #3 at S2.4, #4 at S2.5, #1 at Execution 17 under decision
#30's five owner-approved revised criteria with the post-release
device-QA follow-up honestly tracked open); #19's exclusion held
(zero backup-module lines touched across the entire 33-commit S2
line — the pre-gate-accepted D2 disposition); the two headline
mechanics landed and gated the tag (the 4,800-check WCAG corpus; the
13-asset checksum guard + body Checksums — all 13 digests
independently verified at the release and re-verified by two roles
this gate); the seven-file version bump confirmed; the release
published and verified end-to-end (12/12, 13 assets, D5.4 PASS, the
preserved original failure intact); the S2.10 close-out complete
(production backup entry #58, matrices 122/0). The release-time
remediation (the zxing-cpp cap, the authorized tag replacement) is
fully provenance-recorded with its residual now ledgered (row #20).
Residuals tracked forward: row #1's post-release device-QA follow-up;
#5/#15 → S5; #8/#17/#18 + the dependency-bump fold + row #20 → S6;
#19 → the next module-touching gate; #10 → the next record-format
change; the macOS byte-blob variance class stays an S2-line release
watch observation. The glyph flip ☐→☑ lands in THIS commit per the
closure choreography (the machine-enforced same-commit rule),
together with this record, the project-state record, the Execution
23 session log, the PROJECT_MEMORY §2 completion + the §1/§3
baseline-contract refresh (Arch-F1), ledger row #20 (Arch-F2), and
the runbook re-stamp (Arch-F3). Sequencing per the roadmap: the next
stage is S3 (bond server packaging + docs), BLOCKED by S6 (security
review) — S3 is NOT started, and no next-stage work begins without
separate owner authorization.

FINAL OUTCOME: CONSENSUS REACHED
