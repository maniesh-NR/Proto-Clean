# Project State (living snapshot)

Last updated: 2026-12-06, latest session (**S2 COMPLETE — THE S2.11
RESULTS GATE REACHED CONSENSUS (Execution 23): the glyph flipped
☐→☑ in the SAME commit as the backing record; S2 CLOSED; S3 NOT
started**): scope S2.11 ONLY (the final acceptance evaluation of
milestone S2 — NOT a documentation close-out and NOT permission to
begin S3). PREFLIGHT all green with zero discrepancy: `main` at the
Execution 22 postscript **`45191b7`** (local == origin/main, 0/0;
tree clean except the disclosed `update_memory.py` activity rotation
— diff inspected, rotation-only); the `v0.6.3` tag → the remediation
commit **`9b9b9ad`** (local + remote); the release **id 471001899**
published, not draft/prerelease, exactly 13 assets, every asset
digest matching the body Checksums; the backups-branch **entry #58**
verified (seq 58, git_head `fa4a14b`, message "release v0.6.3",
append-only, branch tip `4e9f38a`); S2.11 not previously executed
(the only `Stage: S2` record = the 2026-12-04 pre-gate); the S2 glyph
☐; decisions still end at #30; zero scripts/ commits across the
33-commit S2 line. Baseline reproduced BEFORE any change (deps
restored after the recycle — zxing-cpp **3.1.1**; suite
**853+13/0**, 136.31 s; integrity **20/20**; matrix v10 spot 9/0).
THE GATE per `harness/process/adversarial-consensus.md` (the
authoritative S2.11 procedure — the roadmap preamble's
results-covering gate; the plan's §5/§15/§16 definitions; the
S1-closing-gate precedent): three independent roles launched in
parallel, no shared context, verdict-blind briefs (launch-mechanics
disclosure: the initial Architect/Steward launches exceeded the
harness task deadline without returning reports — their orphaned
scratch processes were observed and terminated, zero repository
effect; both relaunched with identical briefs, the Red Team's verdict
not disclosed). All three roles independently: reproduced the
baseline (suite **853+13/0** ×3; integrity **20/20** ×3; the six
matrices **122/0** — the Steward serially, the Red Team in battery);
verified the release evidence end-to-end (run **47624290517 12/12**;
**13 assets, 13/13 digest matches**; the **D5.4 spot check
re-executed by download** by two roles — sha256 86371a4e… verified;
the 15-run CI table; the Exec-17 android per-test evidence — 37 unit
tests PASSED BY NAME incl. the 8 row-#1 lanes); re-attacked every
ledger-row resolution with hostile batteries (all held — both
planted-offender negative proofs re-executed); audited the
33-commit S2 line for sneaked changes (zero scripts/ touches;
`9b9b9ad` = exactly 2 files; the workflows limited to the two
authorized commits); and confirmed no pre-recording (the census
clean). VERDICTS: **Red Team PROCEED-WITH-FINDINGS (0 critical / 0
major / 2 minor), Devil's Architect PROCEED-WITH-FINDINGS (0/1/2),
Ship Steward PROCEED (0/0/0) — CONSENSUS REACHED at iteration 1,
zero blocks, zero criticals** (the 2-iteration cap not approached).
FINDINGS DISPOSITIONED: **Arch-F1/RT-m1** (PROJECT_MEMORY §1's
"v0.6.2/684 tests" + §3's full-suite "777+9 @ `3e1bde2`" stale)
**FIXED in the closing commit**; **Arch-F2** (the zxing-cpp
cap-lift condition lives only in session-log prose; the 20A report
not repo-resident) **FILED — ledger row #20 created (gate-before
S6)**; **Arch-F3** (the runbook §2 transcribed set + count example
two releases stale) **FIXED in the closing commit**; **RT-m2** (the
bump commit `4d14ac5` carries the disclosed PM §4 riding refresh as
an eighth file) **ACCEPTED with reason** (D8's operative requirement
satisfied; the checklist phrasing corrected in the record). Record:
**`memory/consensus-log/2026-12-06-s2-results-gate.md`** (Stage: S2;
the date constraint 2026-12-06 > 2026-12-04 verified — no tie).
CLOSURE CHOREOGRAPHY in ONE commit (the machine-enforced rule): the
gate record + the roadmap S2 glyph flip ☐→☑ + this project-state
record + the Execution 23 session log
(`session-log/2026-12-06-exec23-s2.11-results-gate.md`) +
PROJECT_MEMORY §2's S2 completion + the §1/§3 baseline-contract
refresh (Arch-F1) + ledger row #20 (Arch-F2) + the runbook §2
re-stamp (Arch-F3) — docs-only, zero lanes; the modified tree
re-validated before the commit (suite **853+13/0** identical,
integrity **20/20**). POST-PUSH CONFIRMATION EXECUTED (carried by
this postscript): the closure commit **`516d4f2`** pushed
(`45191b7..516d4f2`) and **CI-CONFIRMED — run 47655557406, 7/7 jobs
all attempt 1** (the ubuntu leg **865 passed, 1 skipped** verified
from the job log — docs-only zero lanes); the opt-in event backup
per the choreography step (6) **with a DEVIATION disclosed and
remediated in-session** (the entry-#48/#57 ordering-lesson class):
the first run produced **manifest entry #59** (backup commit
`6be679b`) with a **stale git_head `fa4a14b`** and without the
closure docs — the backup's REPO operand is the CLEANROOM at
`/home/z/my-project/cleanroom` (`scripts/sandbox_backup.sh:172`),
which still sat at the Exec-22 close commit because the session's
reconcile had touched only the production checkout; remediated: the
cleanroom reconciled to `516d4f2` and the backup re-run with the
disclosure in the message → **manifest entry #60** (backup commit
**`9bebff9`**, ts 2026-12-06T13:37:44Z, **git_head `516d4f2`**,
main_push ok, branch push ok — the closure docs carried onto the
branch, 9 files / 875 insertions incl. the gate record + the
flipped roadmap; the chain append-only: #58 `4e9f38a` → #59
`6be679b` (the stale-head entry, preserved un-rewritten) → #60
`9bebff9`); all six matrices re-run serially **20/23/25/19/26/9 =
122/0, zero skips**; local == origin/main == `516d4f2`; the
tag/release untouched; decisions end at #30. NO S3 work (blocked by S6; separate owner authorization
required); NO tag/release/asset/checksum change; NO code/test/
workflow change; no force-push; NO historical record rewritten;
decision #30 unchanged, no new decision; row #1's post-release
device-QA follow-up remains open. **NEXT: owner review of the
Execution 23 outcome → the next roadmap stage per the owner's
separate authorization (S3 blocked by S6; S5/S6/S7 per the
roadmap).**

[2026-12-06 prior session — the Execution 22 record, retained as the
prior operative state (full text:
`session-log/2026-12-06-exec22-s2.10-release-close-out.md`): S2.10
RELEASE CLOSE-OUT COMPLETE — the runbook §5 close-out of the
published-and-verified v0.6.3: the living docs updated (docs-only,
re-validated suite 853+13/0 + integrity 20/20); the close commit
`fa4a14b` pushed + CI-confirmed (run 47632806163, 7/7, the ubuntu
leg 865+1 from the job log); the cleanroom reconciled FIRST; the
exact runbook command `PC_BACKUP_ALLOW_PRODUCTION=1
scripts/sandbox_backup.sh "release v0.6.3"` → exit 0, **manifest
entry #58** on `sandbox/backups` (backup commit `4e9f38a`, repo HEAD
`fa4a14b`, main_push ok — verified ON the backups branch,
append-only); all six matrices re-run serially **20/23/25/19/26/9 =
122/0**, zero skips; S2.11 NOT started; glyph ☐ unchanged at that
point; the postscript `45191b7` carried the confirmed records.]

[2026-12-06 prior session — the Execution 21 record, retained as the
prior operative state (full text:
`session-log/2026-12-06-exec21-zxing-cpp-remediation-and-release.md`):
S2.9 RE-EXECUTED AND COMPLETE VIA THE OWNER-AUTHORIZED OPTION A
REMEDIATION — the v0.6.3 RELEASE PUBLISHED AND VERIFIED. The cap
`zxing-cpp>=2.1,<3.2` committed at `9b9b9ad` (requirements.txt +
pyproject.toml ONLY, 2 files / 2 lines; the py3.8 declaration, the
Windows legacy `==2.2.0` pin, the Catalina omission and the Flatpak
exclusion preserved); validated (the resolution matrix reproduced
Execution 20A with zero contradiction; a real `pip install -e .`
resolved 3.1.1; QR interop 6/6 + the functional/regression battery 9/9
— the #1205 class does not reproduce; suite 853+13/0; integrity 20/20);
main CI 47623837172 7/7 (the 3.1.1 wheel on every 3.12 leg, the pinned
2.2.0 on both 3.8 legs); the v0.6.3 tag REPLACED at `9b9b9ad` (the
original `d18b8fb` target + the failed run 47526997265 preserved
un-rewritten); the replacement-tag release run 47624290517 12/12
SUCCESS — the release PUBLISHED (id 471001899, 13 assets, not
draft/prerelease, ALL 13 SHA-256 verified, D5.4 PASS); the close commit
`953f5d6` carries the session log + this record's former header +
PROJECT_MEMORY + the roadmap addendum; CI on `953f5d6` confirmed by its
own run. NO S2.10/S2.11 executed in that session; glyph ☐ unchanged.]

[2026-12-05/06 prior sessions — the Execution 19 record, retained
as the prior operative state (full text:
`session-log/2026-12-05-s2-impl-stage29.md`): S2.9 first executed
as an authorized release — the tag `v0.6.3` created at main HEAD
`d18b8fb`, pushed; the release run 47526997265 reached TERMINAL
FAILURE (the Linux job on upstream zxing-cpp drift — 3.2.1
sdist-only for cp310; Publish skipped); NO release, assets or
checksums published; the release STOPPED for owner review with the
three remediation options A/B/C; the 2026-12-06 wait-state session
then re-checked owner input (none) and the upstream drift
(persistent) before the owner's Execution 21 authorization arrived.]

[2026-12-06 wait-state session (cron job 563833) — **NO OWNER INPUT;
the release REMAINS stopped for owner review**: the brief's GATING step
re-executed — `01-decisions.md` still ends at **#30** (no #31); no chat
instruction (cron-triggered session); remote API-verified unchanged
(fetch: local == origin/main == `942d546`, 0/0; releases still headed by
v0.6.2/13 assets — NO v0.6.3 release or draft; tag `v0.6.3` → `d18b8fb`;
no owner remediation branch; only the pre-existing Dependabot issue open).
Baseline reproduced after the recycle: suite **853+13 / 0 failed**
(134.44 s), integrity **20**, matrices **122/0** serial (the mode-bit
noise neutralized; deps reinstalled; `update_memory.py` run). Upstream
intelligence for the pending decision: zxing-cpp re-checked 2026-12-06 —
**3.2.1 still publishes ZERO cp310 manylinux x86_64 wheels** (3.1.1
remains the last wheel-bearing release) — the drift PERSISTS, the Linux
failure stays deterministic, option C's defer-branch unscheduled.
Disposition per the brief's no-owner-input branch: NO workflow edit, NO
tag move/delete, NO release re-run, NO version change (all seven files
0.6.3/versionCode 9), NO S2.10/S2.11, NO glyph flip, NO backup. The wait
state recorded in the stage29 log addendum; the chain kept alive. Close
docs `e07033b` (CI 47563637787, 7/7 jobs, the per-leg ubuntu count 865+1
verified from the job log — docs-only zero lanes; the android job's 37
per-test PASSED lines intact); cron chain 563833 (deleted) → **564226**
(same name/schedule/priority, the brief updated to the wait-state
outcome). The snapshot above (the Execution 19 record) remains the
operative state —
nothing changed except the passage of the wait.]

[2026-12-05 prior session — the Execution 18 record, retained as the
snapshot's prior state: **S2.8 COMPLETE — THE SEVEN-FILE v0.6.3
VERSION BUMP COMMITTED AND CI-VERIFIED; NO TAG OR RELEASE CREATED**:
the release gate green on all six conditions at `119956b`; baseline
reproduced BEFORE the bump (suite 853+13 / 0 failed, integrity 20,
matrices 122/0 serial); **the bump commit `4d14ac5`** — pyproject +
`__init__` + build.gradle.kts versionCode 8→9 + versionName +
Info.plist + installer.iss + the metainfo APPEND (dated 2026-12-05,
all six old entries kept) + release.yml env.VERSION/body (the "New
in v0.6.3: Material You across all OSes" headline; both stale counts
re-stamped 865 from the S2.7 run 47419751790; all 13
download-table filenames, 14 occurrences) in ONE commit per D8 —
the LAST code commit before the tag; verification: both version
lanes green, TWO executed negative proofs (planted stale
installer.iss / planted stale env.VERSION each FAIL their lane,
restored + sha256-verified), the D5.5 dry-run battery 33/33,
YAML/metainfo valid, 3.8-clean, wheel proto_clean-0.6.3-py3-none-
any.whl built + smoke-tested, full suite 853+13 / 0 failed
IDENTICAL to baseline (zero lanes), matrices 122/0; **CI on the
bump: run 47514465566 at `4d14ac5` — 7/7, per-leg 865+1 × 4 POSIX
/ 708+158 windows identical to the S2.7 head (the stamped 865
CONFIRMED), the android job 37 unit tests PASSED BY NAME (the 8
row-#1 lanes included), the wheel job green.** Close docs at
`390ec35` (CI 47515167944, 7/7); backup manifest entry #57 (backup
commit `b68eaa3` on sandbox/backups, repo HEAD `390ec35`, the
cleanroom reconciled first, the entry verified ON the backups
branch); cron chain 563281 → 563687 (the replacement, brief updated
to the S2.8-complete state + S2.9/S2.10/S2.11 as the next mandated
work; 563281 deleted after the replacement existed). Session log
`session-log/2026-12-05-s2-impl-stage28.md`.]


[2026-12-05 prior session — the Execution 17 record, retained as the
snapshot's prior state: **OWNER DISPOSITION DECISION #30 — FINDING #1
RE-SCOPED UNDER THE OWNER-APPROVED REVISED CRITERIA AND RESOLVED;
THE RELEASE GATE ELIGIBLE FOR S2.8/S2.9 — NO RELEASE PERFORMED**:
the owner selected the halt-branch escalation's option (b) — the
five revised criteria recorded verbatim as decision #30 in
`01-decisions.md` (source verification; automated tests where the
existing infrastructure supports them; build checks; honest residual
with device QA as a POST-RELEASE follow-up; device QA no longer a
release prerequisite — an owner action, NOT evidence any occurred).
The verification work: the production trace in
`harness/memory/qa/2026-12-05-android-dynamiccolor-verification.md`;
the 8 new JVM unit-test lanes (SettingsStoreTest ×5 +
ThemeSelectionTest ×3) in the existing JUnit4 set, executed IN CI
with per-test evidence (runs 47484259450 on `83abbc3` + 47484789003
on `1297fd5`, both 7/7; the android job 145563802313 listing all 37
unit tests PASSED BY NAME); the build checks green on both heads;
the residual documented verbatim. Local battery 853+13/20/122-0
pre- and post-change. Row #1 RESOLVED; the roadmap S2 bullet + the
plan's D7 halt-branch addendum + the §17.2 risk row updated (dated,
additive); the release gate ELIGIBLE for S2.8 — NOT performed in
that execution per the owner's sequencing restriction. Backup
manifest entry #56 (backup commit `849960a` on sandbox/backups, repo
HEAD `357567b`, the cleanroom reconciled first); CI on the close
commit 47485692470 at `357567b` (7/7). Cron chain: 562909 → 563281
(the replacement, brief updated to the release-eligible state +
S2.8→S2.11 as the next mandated work; 562909 deleted after the
replacement existed). Session log
`session-log/2026-12-05-exec17-finding1-rescope.md`.]

[2026-12-05 prior session — the S2.7 record (Execution 16), retained
as the snapshot's prior state: **S2.7 PRE-TAG VERIFICATION
EXECUTED — ALL MANDATED ITEMS GREEN; THE LEDGER SWEEP 7/8 — FINDING #1
OPEN, THE HALT BRANCH FIRES (Execution 16)**: baseline reproduced at
`3705ef0` — suite **853 passed + 13 skipped / 0 failed** (140.2 s), integrity **20**,
matrices **20/23/25/19/26/9 = 122/0** (serial). The full battery: all
three green pre-tag; the D6.3 contrast negative-proof re-run EXECUTED
(the floor raised 4.5 → 7.0 — the corpus lane fails at **6.4698:1**
with full diagnostics, the reference lane fails the boundary pin;
restored sha256-verified, 3 passed); the D5.5 guard dry-run battery
re-run EXECUTED **33/33** against the workflow's OWN extracted step
scripts (structural checks, Model A the real dist/ shape with the
lantern-box residue — guard passes, 13 sorted digests independently
verified, generation deterministic, body byte-verbatim + the fenced
Checksums section at the END, checksums.txt/body.md match no
`files:` glob, the body-table drift tripwire green; the corruption +
substitution negatives — `sha256sum -c` FAILS; Model B the 12-file
set — the guard FAILS naming the missing asset + generation fails;
Model C the 14-glob-matching set — the guard FAILS naming the
unexpected asset; Model D residue-class extras — the guard does NOT
fail). **The ledger sweep: #13/#16 resolved-at-S2.2, #2/#7/#14
resolved-at-S2.3, #3 resolved-at-S2.4, #4 resolved-at-S2.5 — 7 of 8;
row #1 OPEN (its gate-before is the v0.6.3 tag); #19's exclusion
stands per D2 — the S2.8 halt branch FIRES.** Environment verified:
adb/emulator/sdkmanager/gradle/flatpak-builder all ABSENT in the
sandbox; all seven version files still 0.6.2 (the version lane green
— the bump-blocked state intact). S2.8 (the bump) and S2.9 (the tag)
remain BLOCKED per D7 — no tag with ledger row #1 uncleared; the
owner escalation stands (provide the Android QA environment, or an
owner disposition re-scoping #1). Session-start incident disclosed:
the local clone sat at `38d887a` with a stale origin/main ref (the
ritual lacked a fetch step) — a redundant S2.2 re-execution was
started and PR #13 opened before the duplication was caught at
CI-poll time; fetch revealed origin/main at `3705ef0` with
Executions 12–15 having landed S2.2–S2.6; PR #13 closed UNMERGED with
the explanation, the branch deleted, local main reset to origin/main
— zero repository effect (the duplicate commit never touched
origin/main; no history rewrite). The FETCH-FIRST lesson recorded in
`02-lessons.md`. Session log: `session-log/2026-12-05-s2-impl-stage27.md`.)
CI CONFIRMED on the close commit: run **47419751790** at `91beb78`
— completed **success, 7/7 jobs** (ubuntu/macos/windows 3.12, both
3.8 legacy legs, wheel, Android compile — job list verified via the
API; per-leg counts read from the job logs: **865+1 × 4 POSIX /
708+158 windows**, identical to the S2.6 heads — a docs-only commit
adds zero lanes; this run is the count-stamping source for the
eventual S2.8 bump). Cron chain: 560054 → **561577** (this session)
→ **562909** (the replacement, same name/expr/tz/priority, the brief
updated to the S2.7 outcome + the FETCH-FIRST lesson + the
owner-input check as mandated step 2; created BEFORE 561577 is
deleted, per the chain discipline).

[2026-12-05 prior session — the S2.6 record (Execution 15), retained
as the snapshot's prior state: **S2 IMPLEMENTATION — stage S2.6
COMPLETE (the contrast test + the checksum workflow + the S-M3-i2
version-lane extension); FINDING #1's QA RECORD still BLOCKED — the
halt branch holds**: baseline verified at `b1680cea` (local main
fast-forwarded to origin/main after the fetch — 0 ahead / 0 behind;
the tree's only delta the documented update_memory.py refresh,
preserved to evidence outside the repo and reset; the S2.5 close-out
confirmed — implementation `d44ee87` + close `fb7c0bc` + postscript
`b1680ce` all on origin/main, CI runs 47392147316 (on `d44ee87`) and
47393469909 (on `fb7c0bc`) both 7/7 in the close record) — full suite
849+13 / integrity 19 / matrices 20/23/25/19/26/9 = 122/0 all
reproduced BEFORE any edit. **The S2.6 test commit (S2-R12, plan
D6/§11)**: NEW `tests/test_contrast.py` — three lanes, Qt-free
(imports only `proto_clean.ui.md3`), fully deterministic: (1) the
WCAG reference-value pins (21.0 black/white + operand symmetry; the
#767676/#777777 AA-boundary crossing — 4.542 passes the 4.5 floor,
4.478 fails; the colored coefficient pins #ff0000/#00ff00/#0000ff on
white = 3.998/1.372/8.593 — coefficient errors cancel on grays, only
the colored pins catch them); (2) the corpus-shape determinism lane
(200 seeds rebuild identically; the two chroma families stay
separated — every muted seed less chromatic than every vivid seed;
≥ 100 distinct light/dark primaries — D6's documented distinctness
property, the muted-collapse documented in the corpus docstring);
(3) the 4,800-check corpus lane — 12 fixed CONTENT pairs (the 10
enumerated + the two painted on_surface_variant pairs per the
iteration-2 Arch-M2-i2 extension) × 200 seeds (100 hues × chroma
{4.0, 48.0} at tone 50 via `hct_to_rgb` → `_rgb_to_hex`) × 2 modes,
WCAG 2.x relative luminance `(L1+0.05)/(L2+0.05)` ≥ 4.5:1, the 4,800
count itself asserted (silent pair/seed/mode loss fails), failure
diagnostics carrying seed index + seed hex + mode + pair name + both
hex values + the computed ratio; the corpus minimum re-derived at
6.4144:1 (the G1-iter3 ad-hoc's recorded worst 6.42:1 — within 0.01
of the record). FOUR EXECUTED negative proofs (each planted, FAILED
the target lane, restored + sha256-verified): the RAISED floor 4.5 →
7.0 (the RT-M1-i2 direction — the corpus lane fails at 6.4698:1 with
full diagnostics); the planted broken scheme (`md3.py` dark
on_primary tone 20 → 75 — the corpus lane fails at 1.1611:1); the
planted wrong luminance exponent (2.4 → 2.2 — the reference lane
fails at 4.05 vs the 4.542 pin while the corpus lane's headroom
absorbs it, the lane division working as designed); the planted
stale env.VERSION 0.6.2 → 0.6.1 (the new version lane fails). **The
S-M3-i2 version-lane extension (the S2.6-window lane the iteration-2
remediation ordered, integrity 19 → 20)**: NEW
`test_release_side_version_strings_agree` in
`tests/test_harness_integrity.py` — the three release-side bump
files held to the pyproject version (build.gradle.kts `versionName`
agreement + `versionCode` well-formedness — the counter has no
counterpart to agree with, its 8 → 9 move is the bump commit's own
review item per D8; the metainfo `<release version="…">` entry;
release.yml `env.VERSION` — a stale env.VERSION would otherwise slip
past the D5 asset guard, same ${VERSION} source);
`test_version_strings_agree`'s docstring corrected to its real
4-file scope (the S-M3-i2 overclaim fix). Local battery: suite
853+13 / 0 failed (849 + 4 new lanes, 150.69 s; the standard no-Qt
shape), integrity 20, matrices 20/23/25/19/26/9 = 122/0 pre- AND
post-change (serial, under the global lock); 3.8-clean ast parse +
byte-compile on both changed .py files. CI CONFIRMED at the S2.6
heads: run 47402757871 at `cd71f56` (the test commit) and run
47403526282 at `b8ad514` (the workflow commit), both 7/7 legs, API +
job-list + per-leg verified — 865+1 × 4 POSIX / 708+158 windows (the
+4-lane derivation confirmed exactly on every leg). **Work item B
(the checksum workflow, commit `b8ad514`)**: the release.yml publish
job restructured per D5 — the asset-set guard step (the glob-matched
published set diffed against the expected 13 names from ${VERSION};
missing/unexpected fail exit 1 BEFORE release creation, both sides
named via comm; duplicates undetectable post-merge, dropped per
S-m4/Arch-m5; the lantern-box residue class does NOT fail — the
RT-C1 model), the sorted deterministic sha256 generation (the guard's
persisted expected list; the 13-line assert; checksums.txt inside
dist/, matching none of the six files globs — NOT uploaded, the
13-asset contract), and the body restructure (the VERBATIM body into
body.md via a quoted heredoc + the fenced `## Checksums` section
appended at the END after the attribution footer per RT-m3-i2;
`body_path: body.md` wired to softprops/action-gh-release@v2; the
six `files:` globs byte-identical; `fail_on_unmatched_files: true` +
`generate_release_notes: true` + permissions untouched); the D5.5
dry-run battery 20/20 EXECUTED pre-tag against the workflow's OWN
step scripts extracted from the parsed YAML (Model A the real
publish-job dist/ shape — 13 assets + the lantern-box residue —
guard/generation/body all green, digests independently verified,
generation deterministic, body byte-verbatim; the corruption +
substitution negatives — a one-byte change or a byte swap FAILS
`sha256sum -c`; Model B the planted 12-file set — the guard FAILS
naming the missing asset, the generation fails on the missing file;
Model C the planted 14-glob-matching set — the guard FAILS naming
the unexpected asset; Model D planted non-glob-matching extras — the
guard does NOT fail). Release-time acceptance (12/12 jobs at the
tag, the body's Checksums section, the post-release spot check) =
D5 items (2)-(4), S2.9 items NOT claimed now. Session log:
`session-log/2026-12-05-s2-impl-stage26.md`. NEXT: S2.7 (pre-tag
verification — the full battery + the ledger sweep + the guard
dry-run re-run) — the #1 halt branch still governs S2.8/S2.9 (the
owner escalation stands).]

2026-12-05, prior session (**S2 IMPLEMENTATION — stage
S2.5 COMPLETE FOR FINDING #4; FINDING #1's QA RECORD BLOCKED — the
halt branch holds (Execution 14)**: baseline verified at `f369824`
(local == origin/main; the tree's only delta the documented
update_memory.py one-commit-lag refresh, preserved to evidence
outside the repo and reset before the battery; CI 7/7 confirmed on
the S2.4 heads — runs 47382122281 at `0e16b88`, 47383381667 at
`15b8a10`, and the postscript head `f369824`; only the unrelated
dependabot PR #3 open) — full suite 848+13 / integrity 18 / matrices
20/23/25/19/26/9 = 122/0 all reproduced before any edit; the six
authority docs + the S2.4 session log re-read in full. **The S2.5
#4 implementation (one commit, plan §6.4 — BOTH prongs, the grant
AND the disclosure)**: (1) `--talk-name=ca.desrt.dconf` appended to
the finish-args of `packaging/flatpak/app.protoclean.ProtoClean.json`
(grouped after the other three talk-names; 10 args); (2) the
settings-UI disclosure sentence in the system-accent radio's help
text (`settings_dialog.py:766-774`) with the RT-m5 breadth clause
(the grant reaches the whole dconf settings service, not accent
settings alone); (3) the Arch-m7 pre-tag manifest validity lint as a
PERMANENT integrity lane in `tests/test_harness_integrity.py`
(`test_flatpak_manifest_finish_args_carry_dconf_talk_name`): JSON
validity + the talk-name assertion + the EXACT-set security-surface
pin (any permission widening becomes a reviewed edit to the lane).
Three EXECUTED negative proofs (the planted no-talk-name /
invalid-JSON / extra-permission manifests each FAIL the lane;
restored + byte-verified). Environment limits DISCLOSED per §6.4:
flatpak-builder UNAVAILABLE in the sandbox (the release linux job's
build at the tag, `release.yml:200`, is the build-validity check);
the host-dconf read against a live GNOME 47+ host NOT executed (no
such host) — §17.3 keeps it an OPEN OBSERVATION. Ledger row #4
resolved-at-S2.5; the fix-cycle doc refresh (a)-(c) in-commit
((d)-(f) S2 no-ops — zero backup surface touched). **#1 / S2-R1:
the QA record is BLOCKED — no Android device/emulator/SDK in the
executing sandbox (adb, emulator, sdkmanager, gradle all absent;
§17.2: the repository cannot synthesize the environment). The
independently verifiable part executed: the complete dynamic-color
flow static trace (SettingsScreen.kt:38-43 the toggle →
Settings.kt:336 the DataStore write, key :189, reads :242/:301 with
`?: true` default → MainActivity.kt:41 → Theme.kt:152-159 the
SDK>=S wallpaper branch + the Proto-palette fallback). Android code
UNTOUCHED (D3: implementation NONE — the code is correct per the S1
judgment; the gap is evidence; the instrumented-test alternative is
NOT part of S2, Robolectric rejected as evidence-theater). Row #1
UNRESOLVED; the D7 halt branch HOLDS: S2.8/S2.9 blocked until the
QA record lands; the session escalates to the owner with the named
options (provide the environment; or an owner disposition
re-scoping #1).** **CI CONFIRMED at the S2.5 head: run 47392147316
at `d44ee87`, 7/7 legs, API + job-list + per-leg verified — 861
passed + 1 skipped on all four POSIX legs incl. both 3.8 legacy
legs (860 + 1, the derivation confirmed exactly), 704 passed +
158 skipped windows (703 + 1), wheel + Android compile green; no
macOS variance flake this run.**
Session log: `session-log/2026-12-05-s2-impl-stage25.md`. NEXT: S2.6
(the contrast test + the checksum workflow — independent files, may
proceed in parallel) + the #1 environment escalation to the owner.

2026-12-04, prior session (**S2 IMPLEMENTATION — stage
S2.4 COMPLETE (Execution 13 recovery, Path C — the prior completion
claim could NOT be substantiated anywhere (main at `1d8bcb5` with
nothing after it; no branch local/remote, no stash, no dangling
commit, no working-tree delta beyond the update_memory.py refresh
carried any S2.4 work; the recovery preflight preserved and documented
all of it), so S2.4 was executed from the authorized plan: the ledger
#3 accent-probe cache + invalidation + `_restyle` listener wiring
landed, pushed; CI verification recorded below)**: baseline verified
at `1d8bcb5` (local ff-synced to origin; CI 7/7 on the baseline head,
run 47336927319; only the unrelated dependabot PR #3 open) — full
suite 847+0 (Qt-enabled via a user-space libEGL — the 838+9 shape
with the 9 Qt lanes green) / integrity 18 / matrices 122/0 all
reproduced before any edit. **The S2.4 implementation (one commit)**:
#3 / plan D4 — `theme.py`: `_system_accent_cache`/`_system_accent_probed`
module state + `_clear_system_accent_cache()`; `_resolve_seed("system")`
probes ONCE then serves the cache (None cached too — brand fallback);
invalidation point (i) `set_accent("system")` (the settings re-apply
path — the legacy-leg sentence made true), invalidation point (ii)
`_on_scheme_changed` BEFORE the re-apply; the WEAK listener registry
(`add_theme_listener`: WeakMethod/weakref entries, dead purged,
duplicate-safe, exception-isolated — a raising listener DROPPED,
the Qt-C++-deleted-widget RuntimeError contained); `main_window.py`
`__init__` registers `self._restyle` (the third restyle path,
G1-iter4 A-m9); the two docstrings the cache falsifies refreshed
(apply_theme + _resolve_seed). 14 new lanes in
`tests/test_material_you.py` (probe-once/cache-hit, re-probe DURING
set_accent, None-cached fallback, non-system keeps cache, flip
invalidates, flip notifies, MainWindow registration + flip reaches
the live window, duplicate no-op, WeakMethod purge, raising dropped,
non-callable TypeError, legacy-leg inert, signal wired once/disconnect).
Three EXECUTED negative proofs: the no-cache plant fails 5 lanes; the
pre-S2.4 flip plant fails 3; the no-notify flip plant fails 2. Local
battery: suite 848+13 / 0 failed in the standard no-Qt sandbox shape
(838+9 + 10 new passing + the 4 new Qt-gated flip lanes skipping; the
SAME tree under the Qt-enabled environment: 861+0 — all 14 green),
integrity 18, matrices 20/23/25/19/26/9 = 122/0 (pre- and
post-change, serial); 3.8-clean ast parse + byte-compile on the three
changed files. Ledger row #3 marked resolved-at-S2.4 (the residual
recorded in the row: ONE time-boxed accent probe per settings/theme
re-apply and per scheme flip — the per-re-apply re-probe is the row's
own specified legacy-leg semantics); the fix-cycle doc refresh (a)-(c)
in-commit ((d)-(f) S2 no-ops). **CI CONFIRMED at the S2.4 head:
run 47382122281 on `0e16b88`, 7/7 legs, API + job-list + per-leg
verified — 860 passed + 1 skipped × 4 POSIX legs incl. both 3.8
legacy legs (846 + 14, the derivation confirmed exactly), 703 passed
+ 158 skipped windows (689 + 14), wheel + Android green; no macOS
variance flake this run.** NO version bump,
tag, release, glyph, workflow, or #19 change; S2.5-S2.11 NOT started;
the #1 QA-environment halt branch still governs the bump/tag.
Session log: `session-log/2026-12-04-s2-impl-stage24.md`. NEXT stage:
S2.5 (#4, the Flatpak dconf fix + #1's Android QA record — the QA
environment is a HARD BLOCKER for S2.8/S2.9).

2026-12-04, prior session (**S2 IMPLEMENTATION — stage
S2.3 COMPLETE (Execution 12, the owner-directed implementation session;
the #2+#7+#14 bundle landed, pushed; CI verification recorded below)**:
baseline verified at `49e32ff` (local == origin; the tree's only delta
the documented update_memory.py one-commit-lag refresh, reset before
the battery; CI 7/7 on the baseline head, run 47289344504; only the
unrelated dependabot PR #3 open) — full suite 782+9 / integrity 18 /
matrices 122/0 all reproduced before any edit; the six authority docs
re-read in full; ledger dispositions reconciled with the pre-gate
consensus (rows #2/#7/#14 open, #13/#16 resolved-at-S2.2, #19
excluded per D2). **The S2.3 bundle (one commit, per ledger #14's
own bundling instruction / RT-m3)**: #2 — NEW
`tests/test_painter_allowlist.py` (AST scanner over every
`proto_clean/ui/*.py`; six-name ImportFrom ban from md3/theme, aliased
+ wildcard included; allow-list `theme.py` only; synthetic-offender
negative-proof lanes + the executed planted-import proof); #7 — plan
D1: NEW `proto_clean/ui/semantic_colors.py` (six byte-identical named
constants, the single sanctioned hex home) + `resources.py`'s six
literal sites switched to the names + the shared-scanner raw-hex ban
over the three painter modules (docstrings excluded; `grep '"#'` zero;
planted-literal proof executed); #14 — `md3._hex_to_rgb` hardened
(strip-then-lstrip, strict fullmatch 3/6 validation, per-class
ValueError + non-str TypeError; 22 lanes in `tests/test_md3.py`;
planted pre-S2.3 implementation fails 12 of them — negative proof
executed). **Local battery at the S2.3 boundary: suite 838+9 / 0
failed (139.55 s; 782 + the 56 new lanes — 34 allowlist-file + 22
md3), integrity 18, matrices 20/23/25/19/26/9 = 122/0**; ledger rows
#2/#7/#14 marked resolved-at-S2.3; the fix-cycle doc refresh (a)-(c)
in-commit ((d)-(f) S2 no-ops). Plan §6.7 acceptance-example
reconciliation recorded (the padded seed PARSES under strip-then-
lstrip — the implementation spec governs; both public-boundary
behaviors pinned). NO version bump, tag, release, glyph, workflow,
or #19 change; S2.4–S2.11 NOT started; the #1 QA-environment halt
branch still governs the bump/tag. **CI CONFIRMED at the S2.3 head:
run 47335056198 on `ccf601c`, 7/7 legs, API + job-list + per-leg
verified — 846 passed + 1 skipped × 4 POSIX legs (790 + 56, the
derivation confirmed exactly), 689 passed + 158 skipped windows (633
+ 56), wheel + Android green; no macOS variance flake this run.**
Session log: `session-log/2026-12-04-s2-impl-stage23.md` (CI CONFIRMED
post-push: run 47335056198 on `ccf601c` + run 47336079399 on the
session close `35a8d72`, both 7/7).

2026-12-04, prior session (**S2 IMPLEMENTATION — stage
S2.2 COMPLETE (Execution 11, the owner-directed implementation session;
both fixes landed, pushed, and CI-verified)**: baseline verified at
`38d887a` (local == origin, clean tree, CI 7/7; only the unrelated
dependabot PR #3 open) — full suite 777+9 / integrity 18 / matrices
122/0 all reproduced before any edit; plan/consensus/ledger/state/
roadmap re-read in full (the plan's stage numbering governs: its
S2.1 IS the pre-gate — closed at CONSENSUS at `dddea17` — so this
session's authorized implementation scope is the plan's S2.2: #13 +
#16, one commit each). **Fix 1 (#13, S2-R6) at `4521cb6`**: the
`isinstance(raw, dict)` guard in `load_settings()` + the five
parametrized regression lanes beside
`test_corrupt_file_falls_back_to_defaults`; negative proof EXECUTED
(the planted un-guarded loader fails all five). **Fix 2 (#16,
S2-R8) at `293ff49`**: the dead `color: on_surface_variant`
declaration deleted from the `QLabel#Plan` QSS rule (visual no-op by
the cascade; no test referenced it) + the `STATE_COLORS` comment
corrected to the actual 2-tuple. **CI CONFIRMED on both heads**:
`4521cb6` run **47287391987** and `293ff49` run **47288403315**, both
7/7 legs, API-verified, job lists verified — per-leg counts 790
passed + 1 skipped × 4 POSIX legs (785 + 5, the derivation confirmed
exactly), 633 passed + 158 skipped windows (628 + 5), wheel +
Android green. Local suite **782+9 / 0 failed** at both stage
boundaries (145 s / 142 s), integrity **18** at both; ledger rows
#13 and #16 marked resolved-at-S2.2; the fix-cycle doc refresh
(a)-(c) done in-commit at `4521cb6` (the lane-adding one; #16 adds
no lanes); (d)-(f) S2 no-ops. The integrity suite's
canonical-baseline lane CAUGHT the first attempt at the doc refresh
(the state file's Test-baseline bullet was missed — the three-way
agreement now holds at 782+9). NO version bump, tag, release, glyph,
workflow, or #19 change; S2.3 (#2+#7+#14), S2.4–S2.11 NOT started;
the #1 QA-environment halt branch still governs the bump/tag.
Session log: `session-log/2026-12-04-s2-impl-stage22.md`. NEXT
stage: S2.3 (#2 + #7 + #14 in one commit per the ledger's #14
bundling instruction).)

2026-12-04, prior session (**S2 ADVERSARIAL PRE-GATE
— CONSENSUS REACHED** (the cron-560054 session, docs-only): the
packet's two prerequisites discharged — the owner's 2026-12-04 cron
brief (job 560054, the decision-#24 chain) ORDERED the pre-gate
verbatim (prerequisite 1) and the judge-able plan had landed
(prerequisite 2, corrected by Execution 10 at `59c12b5`).
**Iteration 1** (record `c620759` on main `59c12b5`): three
independent read-only roles — Red Team **BLOCK** (RT-C1 critical:
the D5 checksum asset-set guard was specified against a false model
of the publish job's `dist/` — the `merge-multiple` download-artifact
brings the lantern-box residue into every run, so the
unexpected-file fail condition would fail the v0.6.3 tag;
LEAD-verified independently), Devil's Architect + Ship Steward
PROCEED-WITH-FINDINGS (5 majors + 22 minor IDs) → NO CONSENSUS;
record-before-fix-cycle honored. **Fix cycle 1** (PR #12, `c6abbc6`,
MERGED at `eedcc24`, CI run 47198158496 — 7/7, API-verified): every
finding dispositioned docs-only — D5's guard re-scoped to the
glob-matched PUBLISHED set with the residue modeled in the dry-runs;
D4's WeakMethod registry + hygiene lane; D2 quotes ledger #19's two
columns verbatim with the adopted reading; D8's count stamped from
the S2.7 pre-tag run; the D7 #1 halt branch before the bump; D6's
rationale corrected to painted-UI facts; the fix-cycle doc-refresh
instruction added; all minors fixed/filed. **Iteration 2** (three
FRESH roles at `eedcc24`): ALL THREE PROCEED-WITH-FINDINGS, 0
critical — the Red Team re-derived the D5 model as genuinely fixed;
the Ship Steward ACCEPTED the #19 exclusion (recorded per D2
criterion 3); 6 majors + 12 minors, every one FIXED or FILED in the
closure commit (the D6 corpus EXTENDED to 12 pairs / 4,800 checks
incl. the two painted `on_surface_variant` pairs; the D4 residual
rewritten to the true one-probe-per-re-apply shape; the D6
negative-proof direction corrected to RAISE; the version-lane
extension to all seven bump files ordered for an S2.6-window commit;
the header/§18/§20 governance state refreshed). Record:
`memory/consensus-log/2026-12-04-s2-pre-gate.md` (single FINAL
OUTCOME: CONSENSUS REACHED; the 2-iteration cap NOT exhausted —
consensus on iteration 2). The roadmap S2 glyph stays ☐ — it flips
only at the S2.11 results gate. Battery this session: suite **777+9
/ 0 failed** (132 s), integrity **18**, matrices **20/23/25/19/26/9
= 122/0** — all green before the gate; the gate and its remediations
are docs-only (zero code/test delta). NO release, tag, bump, glyph,
ledger, source, test, or workflow change. NEXT: S2 implementation
per the amended plan — S2.2 (#13+#16) → S2.3 (#2+#7+#14) → S2.4 (#3)
→ S2.5 (#4 + the #1 QA record; the device/emulator environment is
still the open §17.2 item) → S2.6 (the 12-pair contrast test + the
checksum workflow + the version-lane extension) → S2.7 pre-tag →
S2.8 bump → S2.9 tag → S2.10 close-out → S2.11 results gate; the #1
halt branch governs the bump/tag.)

2026-12-03, prior session (**S2 EXECUTION PLAN AUTHORED
— Execution 9, planning/docs-only: NEW
`harness/process/s2-execution-plan.md` — the consolidated,
implementation-ready S2 plan, the pre-gate's judge-able deliverable
per the S8 precedent (deliverables land BEFORE the gate; the packet's
prerequisite 2 now satisfied). The plan carries: the requirement
inventory — all EIGHT S2-gated ledger rows (#1, #2, #3, #4, #7, #13,
#14, #16) with per-finding implementation specs and file:line anchors
RE-VERIFIED at `afc2aad` (all eight still unfixed; the three commits
since the packet's `dbc6c1e` audit are docs-only); **#19 explicitly
EXCLUDED** (D2: S2 touches zero backup-module lines; the bundle rides
the next module-touching gate per its own row; the gate steward's
acceptance to be recorded AT the gate) — plus every mandatory release
requirement (13-asset SHA-256 checksums with a pre-release guard
step, the WCAG contrast property test, the release-body refresh, the
seven-file one-commit version bump, 12/12 jobs, the macOS
release-watch protocol, the runbook §5 close-out, PR #10
landed-toward). The packet §5 open design questions RESOLVED as
decisions D1–D8: D1 named-semantic-constants + AST ban for #7 (the
traffic lights are semantic, not scheme colors); D3 the manual-QA
record form for #1 (no instrumented test — no emulator in CI); D4
cache + `colorSchemeChanged`/`set_accent` invalidation + a listener
registry wiring `_restyle` into the system-flip path (worker-thread
probe rejected); D5 the checksum mechanics (13-name guard before
release creation, sorted digests, body_path restructure, NO checksum
asset file — the 13-asset contract stays); D6 the contrast corpus
(10 fixed CONTENT pairs × 200 deterministic seeds × both modes =
4,000 checks — the G1-iter3 ad-hoc arithmetic exactly; pure Python,
all 7 CI legs); D7 the sequencing (pre-gate → findings → release
mechanics → pre-tag verification → the bump commit LAST → tag →
watch → close-out → the separate results gate); D8 the bump/body
rules (counts stamped from the actual per-leg CI count at the bump
commit, never estimated). Master traceability table S2-R1…S2-R22.
Validation (mechanical, executed): all 8 ledger rows covered, #19
explicit, all 14 mandatory tokens present, all path references
resolve, all 22 stable IDs + the required column set present, no
pre-recording language. Verification this session at `afc2aad` +
docs deltas (env restored after a recycle — disclosed): full suite
**777 passed + 9 skipped, 0 failed** (138.4 s, the recorded baseline
exactly), integrity **18**, all six matrices **20/23/25/19/26/9 =
122/0**; the doc-reference lane CAUGHT the plan's first draft (the
future QA-record filename was a dangling reference) — fixed to the
placeholder form, the lane green after; CI on main [API]:
**47091354180** (`afc2aad`) 7/7, job list verified; this session's
pushed commit verified after push (run ID in the session log). The
one remaining pre-gate prerequisite: **the owner's authorization**
(the packet's prerequisite 1 — no recorded disposition orders the
gate; decision #29's "NEXT: S2" is a status statement, not an order).
NO release, tag, version, glyph, ledger, source, test, or workflow
change; the pre-gate NOT launched; no outcome pre-recorded. Session
log: session-log/2026-12-03-s2-execution-plan.md. NEXT: the owner
orders the S2 adversarial pre-gate (its inputs: the plan + the
packet); S2 implementation begins only on the gate's consensus.)

2026-12-03, prior session (**S2 PRE-GATE PREPARATION —
the readiness packet landed (docs-only, one commit): NEW
`harness/process/s2-pregate-packet.md` — the governance chain to S2
(S1 + S8 both closed; decision #22's chain complete; the next gate in
sequence is S2's adversarial pre-gate, verified NOT run — no
`Stage: S2` record exists), the AUTHORITATIVE scope derivation (the
ledger governs: EIGHT S2-gated rows #1–#4, #7, #13, #14, #16 +
#19 conditional; the runbook's transcribed list predates the
S1-closing additions), the 17-row traceable readiness checklist with
code-level evidence at `dbc6c1e` (ALL EIGHT ledger rows verified
UNFIXED — code matches each ledgered defect exactly; ZERO sha256/
checksum references in release.yml; NO contrast test in the suite —
the `ui/md3.py:365` docstring mention is a forward reference to the
G1-iter3 ad-hoc, 4,000 checks / worst 6.42:1; release body stale
counts 684/678 + 13 hardcoded 0.6.2 filenames; all version files at
0.6.2 / versionCode 8, in agreement; the 13-asset list enumerated
from the v0.6.2 release via the API), the pre-gate requirements
audit (roles, verdict format, 2-iteration cap, record format,
record-before-fix, closure choreography — nothing invented), open
design questions for the S2 execution plan, and the TWO missing
prerequisites the packet identifies: (1) AUTHORIZATION — no recorded
owner disposition orders the S2 pre-gate to run (every prior gate
was owner-initiated or ran under a recorded disposition; decision
#29's "NEXT: S2" is a status statement, not an order); (2) the
gate's judge-able deliverable — a consolidated S2 execution plan
(the S8 precedent: pre-gate deliverables land BEFORE the gate) —
does not exist [DISCHARGED by the session above]. The gate was
therefore NOT run and no outcome is
pre-recorded. Verification this session at `dbc6c1e` (before the doc
edits, local-branch main): full suite **777 passed + 9 skipped,
0 failed** (135 s — the recorded baseline exactly), integrity **18**,
all six matrices **20/23/25/19/26/9 = 122/0**; CI on main [API]:
`47083929898` (`dbc6c1e`) 7/7 + `47079311252` (`3e1bde2`) 7/7; THIS
session's pushed commit `f8149f2` (the packet landing): run
**47089115657** — completed success, **7/7 jobs**, job list verified
[API]; PR
#10 merged-state + the 13-asset v0.6.2 release re-verified via the
API. PROJECT_MEMORY's stale S2 bullet refreshed (it listed only
#1–#4+#7); the S8 playbook checkbox corrected [x] with a closing
note. NO release, tag, version, glyph, ledger, or source change.
Backup postscript: the FIRST event backup (manifest entry #48,
backup commit `4ca2047`) ran on an UNRECONCILED cleanroom — the
backup script's production repo (`/home/z/my-project/cleanroom`)
still stood at `285e9ff`, so entry #48's harness snapshot is stale
(missing `0dfc43e`/`dbc6c1e`/this session's records; it added only
the manifest + sandbox-home scripts). Corrected the same session:
postscript pushed, cleanroom fast-forwarded `--ff-only` to the
session HEAD, fresh production backup **entry #49** on the
reconciled cleanroom (the ordering lesson re-applied; the entry
verified ON the backups branch). See the session log's postscript.
Session log: session-log/2026-12-03-s2-pregate-preparation.md.
NEXT: the owner orders the S2 pre-gate, or an authorized session
authors the S2 execution plan first (the packet §5 holds its open
design questions).)**

2026-12-03, later session (**PR #10 — the bond handshake
ARRIVAL-ORDER fix — MERGED at `3e1bde2`** (owner-authorized normal
merge commit, parents `0dfc43ef` + PR head `e821dff`; PR closed /
merged 2026-12-03T09:46:06Z). Exactly the three expected files
merged, blob-identical to the PR head: `proto_clean/vpn/bondserver.py`,
`tests/test_bondserver.py`, `tests/test_bond_desktop.py`. The fix:
the first VALID member handshake creates the session under its actual
index (arrival-order independent — the server-side cause of the macOS
bond-desktop flake class); a joiner's member_count + destination
host:port must match the session's; indices validated against
[0, member_count) on both the creation and join path; duplicate-index
protection unchanged; `_join()` stays await-free (no lock, no client
serialization). CI on the PR head `e821dff`: 3 runs × 7/7 legs
(47065015819 pull_request, 47066126281 + 47066889928 workflow_dispatch)
— all four POSIX legs 785 passed + 1 skipped each (macOS ×3 included),
windows 628 passed + 158 skipped; post-merge main CI 7/7 at the merge
commit (run 47079311252, macOS 785+1). Suite baseline moves
769+9 → **777+9 local** (verified at the merge commit on local-branch
main, 130 s, 0 failed) — the +8 PR #10 regression lanes (net): the
arrival-order contract suite in tests/test_bondserver.py (member-0-
first, member-1-first with live data, duplicate index, invalid index,
invalid FIRST index with same-session recovery, member-count/host/port
mismatch, member_count 0) — the member-zero-first contract lane retired
— plus the deterministic reversed-arrival e2e in tests/test_bond_desktop.py
(real server-side arrival == [1, 0], both members registered, both
adapter source IPs, byte-identical 256-KiB roundtrip);
test_two_adapters_distinct_source_ips assertions untouched. Executions
5/6 verified implementation + CI but ended (session context exhausted
mid-review) BEFORE the merge action — no repository blocker existed
(unprotected main, no required reviews — the repo's PR #4-#11
convention; mergeable clean); this session completed the authorized
merge. NO release created (v0.6.2 stands; the fix rides the S2/v0.6.3
scope — S2's adversarial pre-gate has NOT run). Session log:
session-log/2026-12-03-pr10-bond-arrival-order-merge.md.
NEXT: S2.)**

2026-12-03, earlier session (**S8 CLOSED — the STAGE-6 gate reached
CONSENSUS (decision #29, this session): iteration 1 NO CONSENSUS
(RT BLOCK — the REPO bind-alias face's "rides the STAGE-4b recan"
closure claim FALSE + the PC_SANDBOX_HOME face unjudged) →
remediation PR #11 (a4b1215, docs/comment-only) MERGED at c42c63f →
iteration 2 CONSENSUS (3 × PROCEED-WITH-FINDINGS, 0 critical /
0 major). Battery at a4b1215: suite 769+9 / 0 failed, integrity 18,
matrices 122/0; CI 7/7: 46965399392 (record 04e380f), 46967642809
(PR head), 46968442099 (merged main). The two faces residual-listed
(README frozen items 7/8, ledger #17/#18, gate-before S6); the six
matrices RETAINED as the standing outside-in oracle (trigger/owner/
rot-risk named); record: memory/consensus-log/2026-12-03-s8-stage6.md;
the session log: session-log/2026-12-03-s8-stage6-gate.md.
Out-of-scope this session: Execution 3 (owner directive) — PR #10
(bond handshake arrival-order fix) OPEN, CI 7/7 on two attempts incl.
repeated macOS, NOT merged per its directive. NEXT: S2. Postscript,
later session the same date: PR #10 was MERGED at `3e1bde2` — see the
top header.)**

2026-12-02 (**S8 STAGE 5 — SHIM-OR-RETIRE —
LANDED ON MAIN (PR #8 MERGED at `cffa1a8`, a merge commit preserving
the SHA↔CI-run evidence chains — decision #28, the owner's "implement
recommendations" directive: clean local battery 122/0 + integrity 18
+ battery 38, the CI-confirmation addendum `2417635`, LEAD review +
merge). **STAGE-5 UPTAKE LANDED (PR #7 merged as the LEAD
2026-12-02): the earlier Stage-5 line taken post-PR-#8 via the
uptake merge — doc conflicts resolved in main's favor (main's
decisions #27/#28 + its session log are the authority); the uptake
keeps the earlier line's unique audit closure: the remote-plumbing
operand-redaction sed (the THIRD redaction copy) parity-pinned by
`test_redact_parity_remote_plumbing_sed_covers_redact` (battery
32 → 33, NO redaction copy in the shim left un-parity-pinned), the
shim's comments-only THIN-SHIM architecture header, and the kept
`session-log/2026-12-01-stage-5-shim-decision.md` whose
PC_SANDBOX_HOME disclosure rides to the STAGE-6 gate. Local battery
at the uptake head: suite **769 passed + 9 skipped**, integrity
**18**, matrices **20/23/25/19/26/9 = 122/0**; CI CONFIRMED — run
46735848910 at the uptake merge `bfbd427`, 7/7 legs, API + job-log
verified: **777 passed + 1 skipped on ALL FOUR POSIX legs**
(ubuntu/macos 3.12 AND both python:3.8 legacy legs), **620 passed +
158 skipped on windows** (the parity lane ran, not skipped) — both
derivations exact, no flake, no
re-run; the confirmation addendum `e194666` CI-verified run
46737403188 7/7; **PR #7 MERGED at `02c51cc`** (merge commit,
decision-#26/#28 precedent), merged-main CI run 46738209765 7/7,
backup manifest entry #42 (`70f49fa`). CORRECTION (append-only, the
session log 2026-12-02-lead-stage5-uptake-merge.md): the merge
commit message's addendum-head run id 46736059376 was a guess — the
API-verified id is 46737403188.** open decision 4 DECIDED — SHIM (decision #27). The bash entrypoint
`scripts/sandbox_backup.sh` STAYS as the thin compatibility layer
over `scripts/backup_core.py`; the 3a–3c cutovers already
single-sourced every ported mechanism, and the Stage-5 audit found
NO duplicated business logic to remove (the remaining bash is the
module contract's pinned stays-in-bash surface). Retirement rejected
on the merits — all six matrices (122 checks) + every
entrypoint-driving pytest lane invoke the entrypoint, and Arch-M5
pins the matrices as the outside-in oracle THROUGH the STAGE-6
closing gate. +5 shim-contract lanes (battery 27 → 32): the
thin-shim/no-duplicated-core structural pin + the
seam-resolution/hook-guard/exit-code contract pin (both
Windows-runnable) + the clock-hook PROD-refusal + unknown-neutralize
fail-closed E2E lanes (pre-rsync POSIX) + the clock+message
forwarding E2E lane (rsync-gated POSIX). NO script/matrix/
invocation-site change — the SHIM option avoids the Arch-m6
retirement radius; checklist (e) + the README keep pointing at the
matrices. The bash capability freeze (decision #18) ends with the
port's landing here. Stage-boundary verification: the full battery
executed at 6c401eb on an rsync-bearing machine (rsync 3.1.3 + git
2.30.2): integrity **18 passed**, module battery + ported **38
passed**, all six matrices **20/23/25/19/26/9 = 122/0**; the derived
full-suite local baseline is **768 passed + 9 skipped** (763+9 + the
5 Stage-5 lanes). CI CONFIRMED — run 46701633223 at 6c401eb, 7/7 legs
success, API + job-log verified 2026-12-02: **776+1 ×4 POSIX /
619+158 windows**, wheel + Android green (the derivation confirmed
exactly).
The stale high-level roadmap "121 checks" reference corrected to
122. The port chain stands 3a→3b→3c→4a→4b→5 LANDED ON MAIN; CI on the
branch runs 46701633223 / 46710835606 verified 7/7 (776+1 ×4 POSIX /
619+158 windows). NEXT: the STAGE-6 closing gate (S8's own gate,
before S2's stage gate) — NOT yet run, S8 stays ◐. Session log
`session-log/2026-12-02-stage-5-shim.md`; decision #28 records the
merge directive.**)

2026-12-01 (**THE S8 PR CHAIN MERGED — 3c/4a/4b ALL
LANDED ON MAIN (decision #26, the owner's "review and merge PRs
#4, #5 and #6" directive executed by the LEAD): PR #4 (STAGE 3c)
merged at `e4e7653`, PR #5 (STAGE 4a, uptake-merged) at
`83ec1d1`, PR #6 (STAGE 4b, uptake-merged + matrix remediation) at
`fbb290e` — each a MERGE COMMIT preserving the SHA↔CI-run evidence
chains; every line independently re-verified on an rsync-bearing
machine (the entrypoint lanes + all six matrices executed locally
at every verified head) and CI-verified 7/7 (the branch runs
46474355137 / 46588494107+46589332729 / 46593142995+46596814669;
the main merge runs 46585257172 / 46590625153 / 46610104339). The
review forced two uptake merges (the 4a/4b branches predated the
3c defect fixes; the 4b uptake re-applies the cc8de16 return-1
anomaly path to the MOVED `_alarms`) and one REAL matrix finding:
the v10 E31 mechanism-demo lane expected the PRE-4b unjudged
landing and failed 8/1 on rsync-bearing machines — remediated
pre-merge (`21d8dcc`, the lane now pins the post-4b refusal,
check count preserved at 122). Merged main at `fbb290e`: suite
**763 passed + 9 skipped**, integrity **18**, matrices
**20/23/25/19/26/9 = 122/0**. The port chain stands 3a→3b→3c→4a→4b;
NEXT: STAGE 5 (shim-or-retire, open decision 4), then the STAGE-6
closing gate. Session log
`session-log/2026-12-01-lead-pr-merge-chain.md`.**)

2026-11-30 (**S8 STAGE 3c — MERGE/ALARM/STATE.JSON
CUTOVER — LANDED (decision #24 execution, own commit): the three
Python heredocs (the state.json inventory, the manifest append, the
divergence union) and the 52-line `_alarms` body are DELETED from
`scripts/sandbox_backup.sh` — no dual implementations; the module
owns the combined 3c surface through the SAME $0-relative seam
protocol (`state-inventory` / `manifest-append` / `manifest-union` /
`alarms-check`): `state_inventory` (credential-WORD/SHAPE filtering
identical, the COUNT is the audit trail), `append_manifest`
(git-history recovery, schema migration keeping prior entries,
idempotent note normalization, seq derivation, the
main-push-failure streak), `merge_union` (the four parseability
branches, the KEYS-and-VALUES scrub, the union that prefers OURS on
a same-triple collision, the audited conflict/scrub markers), and
`alarms_check`/`alarm_raise` (the failcount streak semantics + the
exact banners; bash gathers the FACTS through the `_git` wrapper —
a seam anomaly in the alarm path fails LOUD and FLAGGED, the
fail-safe direction). The CLOCK SEAM landed: `utc_now()` default,
`--test-clock=<iso>` translated from the TEST-mode-only
`PC_TEST_CLOCK` (refused in PROD; validated; printed loudly) — the
v10 E34 lane's bash TS patch RETIRED into the seam (no source
patching). The MAIN-PUSH-ALARM message token is preserved (the
bash detects the alarm on the module's stdout line). v10 E34's
pytest twin landed (+1: merge_union union-prefers-OURS through the
real CLI delivery path with the clock seam exercised — the
coverage table's After-3c cell). The union's abort semantics are
unchanged (module failure → merge --abort, loud label, _alarms,
exit 8). Stage-boundary verification: full suite 741 passed + 9
skipped IN THE EXECUTION SANDBOX (no rsync present and its
installation blocked by the sandbox policy — the 12 rsync-dependent
entrypoint lanes could not execute; IDENTICAL failure set pre- and
post-change, disclosed in the session log; the CI legs are the
authoritative full-suite confirmation) — CI on the 3c line:
CONFIRMED — run 46430463337, 7/7 legs success, API-verified
2026-11-30 (the hedge replaced at the 2026-12-03 S8-closing sweep;
see the baseline section).**

2026-11-30 (**S8 STAGE 3b — THE INVERSION + LANE
CONVERSION — LANDED (decision #24 execution, own commit): the
allowlist inversion is LIVE in `scripts/backup_core.py` —
`judge_target` refuses every non-path-typed effective target
(`url-target`: no host spellings, no suffix matching, no URL forms;
the loopback exemption retired with the raw-IP family it was carved
from), the RETAINED refusals survive (the pushInsteadOf key scan,
the include/includeIf content scan, the RELATIVE refusal with its
`PC_TEST_NEUTRALIZE=relative` seam, the production-path
containment) and the containment gained DEVICE/INODE IDENTITY
(exit-criterion item 4 DECIDED at 3b: implemented, not
residual-listed — an unprivileged `unshare -rm mount --bind` alias
refuses; the mechanics pinned in the module, the synthetic-identity
namespace lane skips loudly where unavailable; the REPO-operand
face rides the STAGE-4b push-time re-canonicalization per the
plan's staging [CORRECTED 2026-12-03 at the S8 STAGE-6 gate:
FALSE — the recan judges only $PUSH_URL; the REPO bind-alias face
is residual-listed by the gate's finding (README item 7,
deferred-findings #17)]). The message-token rule held: every listed lane
assert (tests L989/L1153/L1189 + v8 E20 / v9 E29 / v10 E32 +
v7 E15 + machine-L962) stayed green UNEDITED. The `_git` transport
backstop landed (exit-criterion item 7): EVERY TEST-mode git
invocation wrapped with protocol.allow=never + the explicit
per-protocol lines + protocol.file.allow=always, pinned
load-bearing by the sabotage lane. The REPO file:// acceptance is
GONE (exit-criterion item 6). The scrub/redaction PATTERN-PARITY
lanes pin the LIVE bash case-list and BOTH helpers' sed programs
to `sanitize_env`/`redact` (extracted at test time; a regression in
either copy fails the suite). `_norm_url` + the host rules DELETED;
the module battery 19 → 24. The QUARTET converted: v5 E3 + v9 E28 +
machine-r2 re-target the refusal surface in place; v6 E11 re-homed
as TWO local lanes (E11a hostile-trace success, E11b hook-rejection
failure with the runtime fake-token witness). PARITY-ORACLE GREEN
at the stage boundary: full suite **752 passed + 9 skipped** (728 +
24; 108.15 s), integrity 16, ALL SIX matrices re-run in full
20/**23**/25/19/26/9 = **122 checks 0 failed** — the post-3b
arithmetic EXACTLY per the coverage table (v6 22 → 23). CI on the
3b line: **CONFIRMED GREEN on the closing line `3b3558b` (run
46309043645, all 7 legs success, API-verified)** — ubuntu 3.12,
macos 3.12, windows 3.12, BOTH legacy 3.8 legs, wheel, Android.
The path there (disclosed in the session log): the stage commit
`3e8e938` (run 46308017439) failed FIVE legs on ONE assert — the
doc-consistency integrity lane caught the fix-cycle checklist item
(a) doc (the process-doc baseline parenthetical) left at the 3a
numbers while the state + lessons carried the 3b numbers (the exact
stale-baseline class the checklist exists for; remediated in
`5955480`, 6/7 green) — and the windows leg then failed on ONE
test-side platform assumption in the NEW battery (the file-token
lane's file://+prod spelling is POSIX-shaped; on a drive path the
module correctly falls through to the URL refusal — the honest fix
was the POSIX mark per the plan's platform section, remediated in
`3b3558b`). NOT a module defect on either round.
Earlier 2026-11-29 (**S8 STAGE 3a — THE PARITY PORT + DELEGATION —
LANDED (decision #24, "d1:a"): `scripts/backup_core.py` (Python
3.8-clean, stdlib-only, repo-only) implements the GUARD + IDENTITY
core behavior-preserving — `judge_target` (both-directions
resolution + every per-target refusal, messages byte-identical),
`resolve_prod_checkout` (canonicalized TWO-UP from the module file,
fail-closed; ONE-UP forbidden), `sanitize_env`/`redact` pure
functions, the injectable target-resolver/config-reader seams, and
the `--test-neutralize=<check>` refusal-neutralization hook
(NEUTRALIZABLE: pushinsteadof / include / relative; unknown names
refuse loud). `scripts/sandbox_backup.sh` DELEGATES its guard block
in the SAME commit: the PROD_CHECKOUT constant is DELETED (decision
#19c holds from this commit), the $0-relative module lookup +
key=value line protocol + fail-closed exit-6 seam-anomaly taxonomy
landed, PC_TEST_NEUTRALIZE delivers TEST-mode-only (refused in
PROD), the L1132 stale citation fixed (ledgered item (5)). The
ledgered 3a edit list is COMPLETE: (1) `_prod_checkout()`/v9 E30
re-pointed at the module; (2) v6 E10 + v7 E15 de-hardcoded to the
derived identity; (3) the five anchor-patching demo lanes re-homed
— E20/E25/E29/E31 to PC_TEST_NEUTRALIZE drives through the real
entrypoint, E34 to the probe-dir + TS-pin form (its pytest twin
lands at 3c); (4) the four mutated-copy probe sites (v5 E4 ×2, v7
E18 ×2) re-located DEPTH-MIRRORED ($lane/probe/scripts/); (6) the
root-scope-protection integrity lane landed (independently
anchored via the git toplevel). The battery:
`tests/test_backup_core.py` (19 tests — module units
Windows-runnable, seam-anomaly lane, the four neutralization twins,
the item-(6) lane, the clean-lane parity proof) +
`tests/conftest.py` (the import seam — decided at 3a as the plan
requires). PARITY ORACLE GREEN: full suite **747 passed + 9
skipped** (728 + 19; 108.00 s), integrity 16, ALL SIX matrices
re-run in full **20/22/25/19/26/9 = 121 checks 0 failed** — the
121 arithmetic is PRESERVED exactly (the matrix counts unchanged;
the item-(6) lane is an integrity-lane +1 as ledgered). CI on the
3a line: **CONFIRMED GREEN on the closing line `cb1754d` (run
46270108217, all 7 legs success, API-verified)** — ubuntu 3.12,
macos 3.12, windows 3.12, BOTH legacy 3.8 legs, wheel, Android.
The path there (disclosed in the session log): the first 3a push
`f697ee9` (run 46268304373) was 5/7 — three TEST-side platform
assumptions in the new battery (a POSIX-spelled synthetic scratch
operand; the two-up comparison asserting a spelling, not the
identity, under macOS /var→/private and Windows short-name
resolution; the E20 twin's stand-in outside /tmp) — fixed in
`fd196ce` (run 46269678952: the two macOS 3a failures GONE, one
windows spelling remained) and `cb1754d` (the POSIX-style synthetic
path per the plan's own platform-section wording; the macOS sole
failure in `fd196ce`'s run was the DOCUMENTED bond-desktop
runner-variance flake — the eb459b1/44536786320 class — which
did not recur, the documented recovery pattern; no failed-job
re-run was needed). The disposition commit `046ee99` was CI-green
in the same window (run 46266334150, 7/7). Stage boundary
complete; STAGE 3b (inversion + lane conversion) is NEXT.)
Earlier 2026-11-29 (**Owner disposition of the S8-PG1-iter4
cap-closure escalation RECORDED — decision #24 (the owner
instructed "d1:a" + "Fold the dependency bumps into s6", chat,
2026-11-29): D1 = option (a) — START THE PORT. The pre-gate's
function is DISCHARGED (four gate rounds — S8-PG1, iter3, iter4 —
judged the two STAGE-1 deliverables to convergence of the spec
line; every iter4-i1 finding resolved in substance with both
technical roles EXECUTING the amended spec; the sole iter4-i2
BLOCK was a landing-placement defect of already-agreed pins, fixed
in the closing remediation `79fb4e2`); further pre-gate rounds are
NOT ordered. The port stages 3a→5 of
`harness/process/s8-execution-plan.md` now execute with
per-stage-boundary verification (full suite + all six matrices +
the module unit tests at each stage commit), the parity-oracle
question becomes an executed green/red fact judged by the STAGE-6
closing gate, and the daily 20:00 UTC session chain resumes. D2 =
the dependency bumps (54 dependabot alerts: 4 critical / 34 high /
16 moderate, PR branches unmerged) fold into S6's
security/threat-model review. Baseline at the disposition commit
re-verified GREEN: suite 728+9 (97.17 s), integrity 16, matrices
v5–v10 20/22/25/19/26/9 = 121 checks 0 failed. Execution of the
port (STAGE 3a first) follows in THIS session; its record lands in
`session-log/2026-11-29-decision-24-port-start.md`.) Earlier on
2026-11-29 (**S8-PG1-iter4 CLOSED AT ITS 2-ITERATION
CAP — NO CONSENSUS — ESCALATED TO THE PROJECT OWNER (2026-11-29):
iteration 2 on the remediation `0c372fb`: Devil's Architect BLOCK
on the header-only landing of the STAGE-4b pin cluster (the i1
remediation's operative-block batch edit silently failed; the
remediation commit message's "consolidated in the 4b block" claim
was false as landed — disclosed, orchestrator-owned) vs Red Team +
Ship Steward PROCEED-WITH-FINDINGS; ALL THREE roles confirmed
EVERY iteration-1 finding resolved in substance (executed probes:
the mirrored probe layout + two-up derivation satisfy all four
relocated lanes; flat → rc 6; the one-up narrowing is reproduced
and detected by the item-(6) independent-anchor lane; the
fake-token witness is mechanically sound). Closing remediation
landed WITH the record: the operative STAGE-4b(1) (a)–(c) pins +
the exit-criterion item-2 sequencing pin + the byte/coverage/
provenance/hermeticity fixes. CI green on the gate line (runs
46252277067 on `c958c09`, 46253045239 on `0c372fb`, API-verified).
ESCALATED — the THIRD consecutive cap-exhaustion on this pre-gate
(S8-PG1 → iter3 → iter4); options re-tabled: (a) further split —
start the port (the spec line is converged; the parity-oracle
question becomes an executed fact at each stage boundary, judged
by the STAGE-6 closing gate), (b) another fresh gate S8-PG1-iter5
(justify against the split default — nine total cap-exhaustions),
(c) owner-descoped S8→S2 ordering. While the escalation is
pending, NO remaining roadmap item is owner-input-free — the
daily session chain pauses here. Record:
`memory/consensus-log/2026-11-29-s8-pre-gate-iter4.md`; session
log `session-log/2026-11-29-s8-pg1-iter4-execution.md`.) Earlier
on 2026-11-29 (**S8-PG1-iter4 (decision #23) EXECUTED —
iteration 1 NO CONSENSUS (2026-11-29, on `3beb3d1`; deliverables
unchanged since `423230e`): Red Team BLOCK + Devil's Architect
BLOCK on the probe-copy identity-derivation satisfiability
(probe-backed on both sides — the probe-dir relocation's "identity
= the probe dir" claim is unachievable as written: a flat probe
layout under the parity-preserving derivations makes the four
relocated lanes refuse their own operands rc 6 ≠ 5/4 while
prod-adjacent operands judge allow, and the only passing derivation
silently narrows the guarded area to `scripts/` — the third
recurrence of the jointly-unsatisfiable-pinning class) + the E11
redaction-vacuous witness (RT-i4-M1) + the planted-alias containment
gap (A-M1) vs Ship Steward PROCEED-WITH-FINDINGS (2 minors); ALL
THREE roles confirmed every iter3 finding resolved and the coverage
table derives exactly (121 today / 122 after 3b). The iteration-1
record landed in its OWN commit per record-before-fix-cycle
(`memory/consensus-log/2026-11-29-s8-pre-gate-iter4.md`); the
remediation (documents only) lands in the next commit; iteration 2 —
FINAL within this gate's own cap — re-judges it. CI: run
45940488026 on `3beb3d1` completed success (API-verified
2026-11-29) — the latest confirmed run.) Prior (2026-11-27): **Owner
disposition of the S8-PG1-iter3
cap-closure escalation RECORDED — decision #23 (the owner instructed
"d1:b", chat, 2026-11-27, alongside "Start the next session at 8PM
UTC"): D1 = option (b) — a fresh pre-gate **S8-PG1-iter4** with its
OWN 2-iteration cap is ordered on the line `253e01c`+ (through the
2026-11-26 completeness landing `423230e`), re-judging the two
STAGE-1 deliverables as amended. The owner's explicit order IS the
justification against the split default required by the owner-side
escalation rule — the rule binds the agent-side default, and the
override is the owner's to make; the packet's recorded consequences
for (b) stand acknowledged (documents-only again; the
jointly-unsatisfiable-pinning BLOCK; the fresh gate re-judges the
same deliverables with the landed escape-shape / probe-dir material
as its input). Execution is scheduled for the one-time autonomous
session at 20:00 UTC 2026-11-27, which also carries the standing
implement-everything-owner-input-free directive. This commit records
the disposition ONLY — NO gate launched, no port code, no stage
work, no outcome pre-recorded. CI on this commit's line (`171fd9b`):
run 45938867875 SUCCESS on attempt 2, all 7 legs green — the first
attempt had the macOS-latest 3.12 leg fail on the documented
runner-variance flake (sole failing leg; byte-blob assert in
test_bond_desktop; `eb459b1` precedent), recovered by a failed-job
API re-run, disclosed in the disposition session log's addendum.**
Prior (2026-11-26): the
owner-input-free roadmap session — verification pass GREEN (suite
728+9 after env restore, disclosed; integrity 16; matrices v5–v10
121/0; CI `253e01c` run 45567864237 SUCCESS — the escalation commit
green on main; backup continuity clean), docs sweep `423230e`, and
the decision-#23 packet `562b392`
(`session-log/2026-11-26-decision-23-packet.md`) — the escalation
then awaited the owner; dispositioned above. Prior this session (2026-11-25): S1 CLOSED — the S1-closing gate
reached CONSENSUS at iteration 1 (all three roles
PROCEED-WITH-FINDINGS, zero criticals; record:
`memory/consensus-log/2026-11-25-S1-closing-gate.md`) and the S1
done-glyph flip + title narrowing (deferred #11) + harness-sub-bullet
removal landed in the same commit per the closure choreography.
Sequencing per decision #22 ("D1:a, d2:a", recorded at `5bf91ad`):
S8-PG1-iter3 (fresh pre-gate, own 2-iteration cap, on the
closing-remediation line `865580e`+) ran iteration 1 on `2ccb4fb`
(deliverables unchanged since `865580e`): **NO CONSENSUS — RT BLOCK
(2C: the 3a module-lookup gap; the later-materialized-alias
coverage overclaim, executed E2E) / Architect PWF / Steward PWF;
the coverage-table post-3b off-by-one (v6 22→23, total 122) found
independently by all three roles. All three confirmed the prior
iteration-2 criticals resolved in substance. Remediation landed (`7c3bd4b`, documents only); **ITERATION 2
(on `7c3bd4b`): RT BLOCK + Architect BLOCK on the same executed
critical (the copy-both shape re-homes the identity onto the
lane area — jointly unsatisfiable with the pinned rules; RT-i1-C2
+ the coverage 122 + all nine minors CONFIRMED RESOLVED; Steward
PROCEED) → THE FRESH GATE CLOSED AT ITS CAP — NO CONSENSUS,
ESCALATED TO THE OWNER** per decision #22's tail clause; the
closing remediation landed WITH the record (probe-dir
relocations + honest proof scope; the $0-relative seam spelling;
the STAGE-4b deliverable + ledgered planted-alias lane; the
magnitude/scoping minors). TWO consecutive cap-exhaustions on
the same pre-gate → the split default applies; owner options
re-tabled: (a) further split / start the port, (b) another fresh
gate (justify against the split default), (c) S8→S2 descope —
no disposition pre-recorded at the escalation (disposition RECORDED
2026-11-27: decision #23, "d1:b", see above). Record:
`memory/consensus-log/2026-11-25-s8-pre-gate-iter3.md`. Then
S8's port + its own gate → S2 (full chain per decisions #18/#19). Prior this
session: owner disposition of the S8-PG1 escalation recorded —
decision #22; the S1-closing gate ran first per D2:a, scoped per
decision #21 (deliverable closure + split boundary correctness +
disposition recording — NOT harness re-judgment; date constraint
satisfied, 2026-11-25 > 2026-11-19). Prior (2026-11-19): S8
pre-gate S8-PG1 CLOSED AT THE 2-ITERATION CAP — NO CONSENSUS,
escalated to the project owner (iteration 1 on `82fb63c`:
RT/Architect BLOCK + Steward PWF → remediation `eb459b1`;
iteration 2 on `eb459b1`: all three roles BLOCK on NEW
boundary-contradiction criticals — the 3a parity oracle
unsatisfiable via the five anchor-demo lanes, realpath-or-refuse
red-lining five resilience lanes, the transport-allowlist backstop
undeliverable as claimed — while all three CONFIRMED the
iteration-1 findings resolved in substance; closing remediation
landed with the record, documents only, no port code changed;
full record `memory/consensus-log/2026-11-19-s8-pre-gate.md`).
And prior: G1-iter6-i2 CLOSED at the cap — owner disposition #21
(2026-11-19, "Continue"): the decision-#19 split operative, S1
closing gate scheduled 2026-11-20+, S8 activated; closing v10 fix
cycle in `7a13645` (CI run 44462797163, 7/7 legs job-log-verified).)

## Identity

- **Project**: Proto Clean — clean-room, GPL-3.0 ProtonVPN client
  (Linux / Windows / macOS desktop + Android)
- **Repo**: `maniesh-NR/Proto-Clean`
- **Version**: 0.6.2 (released) — see `03-release-runbook.md`
- **Test baseline**: local sandbox **853 passed + 13 skipped** on an
  rsync-bearing machine (the S2.5-close 849+13 baseline + the 4 S2.6
  lanes at the S2.6 test commit (2026-12-05, 0 failed, 150.69 s;
  the standard no-Qt sandbox shape — the three-lane
  `tests/test_contrast.py` WCAG contrast property battery
  (reference-value pins / corpus-shape determinism / the
  4,800-check corpus lane, 12 pairs × 200 seeds × 2 modes ≥ 4.5:1,
  count asserted) + the release-side version-agreement extension
  `test_release_side_version_strings_agree` in the integrity suite
  (19 → 20; the S-M3-i2 all-seven-files extension); all four
  platform-independent, pure Python, Qt-free);
  CI CONFIRMED 865+1 × 4 POSIX legs, 708+158 windows
  (runs 47402757871 at `cd71f56` and 47403526282 at `b8ad514`, both
  7/7 legs, API + job-list + per-leg verified — the +4-lane
  derivation confirmed exactly; the 861+1/704+158 S2.5 figures + 4
  platform-independent lanes);
  prior — the S2.4-close 848+13 baseline + the 1 S2.5
  ledger-#4 lane at the S2.5 commit (2026-12-05, 0 failed, 145.31 s;
  the standard no-Qt sandbox shape — the flatpak-manifest finish-args
  lint `test_flatpak_manifest_finish_args_carry_dconf_talk_name` in
  `tests/test_harness_integrity.py`: JSON validity + the dconf
  talk-name + the exact-set security-surface pin; platform-
  independent; the SAME tree with a Qt binding enabled runs 862+0);
  CI CONFIRMED 861+1 × 4 POSIX legs, 704+158 windows
  (run 47392147316 at `d44ee87`, 7/7 legs, API + per-leg verified;
  the 860+1/703+158 S2.4 figures + 1 platform-independent lane);
  prior — the S2.3-close 838+9 baseline + the 14 S2.4
  lanes at the S2.4 commit (2026-12-04, 0 failed, 141.48 s; the
  standard no-Qt sandbox shape — 10 headless cache/registry lanes
  pass, the 4 Qt-gated flip lanes skip; the SAME tree with a Qt
  binding enabled runs 861+0, all 14 green): the accent-probe cache +
  invalidation + `_restyle` listener-wiring battery in
  `tests/test_material_you.py` — CI CONFIRMED
  860+1 × 4 POSIX legs, 703+158 windows (run 47382122281 at
  `0e16b88`, 7/7 legs, API + per-leg verified; the 846+1/689+158
  S2.3 figures + 14 platform-independent lanes); prior — the S2.2-close
  782+9 baseline + the 56 S2.3 lanes (CI CONFIRMED
  846+1 × 4 POSIX legs, 689+158 windows (run 47335056198 at
  `ccf601c`, 7/7 legs, API + per-leg verified)); prior — the 769+9
  Stage-6-closure baseline + the
  eight net PR #10 bond-arrival-order regression lanes — seven net
  contract lanes in `tests/test_bondserver.py` (the member-zero-first
  contract lane retired) + the deterministic reversed-arrival e2e in
  `tests/test_bond_desktop.py`, verified at the merge commit
  `3e1bde2` — plus the five ledger-#13 wrong-top-level-type fallback
  lanes in `tests/test_settings.py` at the first S2.2 fix commit
  (2026-12-04, 0 failed, 145 s; CI CONFIRMED 790+1
  on all four POSIX legs, 633+158 windows — runs 47287391987 at
  `4521cb6` and 47288403315 at `293ff49`, both 7/7 legs, API +
  job-list verified; the PR #10 figures stood 785+1
  on all four POSIX legs, 628+158 windows; earlier history: the 768+9 landed
  Stage-5 baseline + the Stage-5 uptake's remote-plumbing
  redaction-parity lane — the landed five S8 STAGE-5 shim-contract
  lanes took the
  `tests/test_backup_core.py`
  module battery 27 → 32, the uptake lane 32 → 33: the thin-shim/no-duplicated-core structural
  pin + the seam/hook/exit-code contract pin (Windows-runnable), the
  clock-hook PROD-refusal + unknown-neutralize fail-closed E2E lanes
  (pre-rsync POSIX), the clock+message forwarding E2E lane
  (rsync-gated); historically the 728 baseline + the 25-test
  module battery — 19 landed at S8 STAGE 3a, extended at 3b by the two
  pattern-parity lanes, the `_git`-wrapper sabotage lane, the
  device/inode containment lane, the E11b pytest twin and the
  file-token unit, with the 3a family units converted in place, and
  at 3c by v10 E34's pytest twin (merge_union union-prefers-OURS,
  driven through the real CLI delivery path with the clock seam);
  + the six 4a matrix ports in `tests/test_backup_matrices_ported.py`
  (E1/E2/E6/E8 rsync-gated — skip, never fail, on rsync-less
  machines; E4/E5 run pre-rsync anywhere bash runs); + the two 4b
  push-time-recan lanes in `tests/test_backup_core.py` (the
  planted-alias judge-seam driver — POSIX, an E30-style LOUD skip
  where the production .git anchor is absent — and the structural
  call-site pin, Windows-runnable); +2 at the 3c
  defect-fix line in the integrity suite — the relative-invocation
  PC_MODULE lane and the alarm-seam exit-7 lane, both POSIX +
  rsync-gated; the integrity suite is 18 through the uptake).
  Matrices post-4b:
  20/23/25/19/26/9 = 122 (untouched — re-runnable through the
  STAGE-6 gate). CI on
  the 3c closing line: **CONFIRMED — run 46430463337 at `3f1035a`,
  7/7 legs success, API-verified 2026-11-30: 761 passed + 1 skipped
  on ALL FOUR POSIX legs (ubuntu/macos 3.12 AND both python:3.8-slim
  legacy 3.8 legs — the legacy legs run the same 761, not the
  historically smaller count, because they now run the full
  entrypoint-lane battery), 616 passed + 146 skipped on windows,
  wheel + Android green.** The 3c defect-fix line (two lanes added
  on the PR branch pre-merge, both POSIX + rsync-gated): CI
  CONFIRMED — run 46473525000 at the defect-fix #2 commit, 7/7 legs
  success, API-verified 2026-11-30: 763 passed + 1 skipped × 4
  POSIX legs, 616 passed + 148 skipped windows, wheel + Android
  green (the derived numbers confirmed exactly). The path there (3 remediation rounds on
  the PR branch, each own-commit, delivered as the repo's FIRST
  PR-based stage): run 46425118036 (5/7) — the first pull_request-
  event CI run — exposed (a) the hermetic lanes' clones of a
  DETACHED PR checkout coming up branchless ("invalid reference:
  main"; fixed in ci.yml by attaching HEAD to a local main at the
  checked-out commit — `git checkout -q -B main`, round 2, after a
  bare `git branch main` proved insufficient on the container legs,
  plus the container's safe.directory the ownership guard demands,
  round 3) and (b) a REAL 3c Windows port defect the new e34 twin
  caught: os.path.join backslashes vs git's '/'-separated rev:path
  grammar bricked both union sides (fixed: forward-slash literals +
  os.sep normalization in the module's git-consuming helpers); run
  46427466195 (5/7) exposed the alarms-check seam parse using bare
  whole-string case patterns where the 3a precedent is
  wildcard-anchored (every healthy check misrouted to the fail-closed
  seam anomaly; fixed `*flagged=<n>`); run 46429511958 (5/7)
  isolated the container ownership guard. (The 3b closing line
  `3b3558b` run 46309043645 was 7/7 legs success, API-verified
  2026-11-29.)
  STAGE 4a (2026-11-30): the six home-less matrix lanes ported as
  `tests/test_backup_matrices_ported.py` (E1 value-poison E2E + the
  `merge_scrubbed_entries` marker, E2 out-of-harness exclusion, E4
  canary sabotage ×2, E5 input validation, E6 rsync -c, E8
  hook-rejection alarm); the per-lane mechanism map records all 35
  lanes' homes (execution plan); matrices 20/23/25/19/26/9 = 122
  (untouched, re-runnable through the STAGE-6 gate). CI on the
  pre-uptake 4a line **CONFIRMED — run 46442363933, 7/7 legs
  success, API-verified 2026-11-30: 767 passed + 1 skipped on ALL
  FOUR POSIX legs (all four run the full entrypoint-lane battery +
  the six 4a ports), 616 passed + 152 skipped on windows, wheel +
  Android green.**
  The 4a UPTAKE (2026-12-01, pre-merge on the PR branch): main
  (PR #4 merged — the two 3c defect-fix lanes `db6b308`/`cc8de16`
  and their confirmation) taken into the 4a line, which was cut
  from `f42373d` BEFORE the defect fixes; integrated numbers:
  local **761 passed + 9 skipped** on an rsync-bearing machine,
  integrity **18**, matrices **122/0** (all three re-verified at
  the uptake head); CI on the uptake line **CONFIRMED — run
  46588494107, 7/7 legs success, API-verified 2026-12-01: 769
  passed + 1 skipped × 4 POSIX legs (ubuntu/macos 3.12 AND both
  python:3.8-slim legacy legs), 616 passed + 154 skipped on
  windows, wheel + Android green** (the two defect-fix lanes ride
  in; the derived numbers confirmed exactly).
  Historical confirmations: **`1f3d1cf`** (run
  44358063985, job-log-verified): **737 × 4 POSIX legs, 605 passed
  + 132 skipped on windows**, wheel + Android green; `517ad3f`
  (docs-only) 7/7 as well, its ubuntu leg 736+1 (the documented
  bond-desktop loopback-alias skip — runner variance, not drift).
  CONFIRMED on the G1-iter5 closing line (check-runs + job logs,
  G1-iter6 pre-gate verification): `a1607ce` and `32d822f` both
  7/7 legs — 737 × 4 POSIX, 605+132 windows, exact. **CONFIRMED on
  the G1-iter6 fix-cycle commit `0c4b8f9`** (run 44458438836, all 7
  legs success, per-leg job-log-verified by the Ship Steward):
  737 × 4 POSIX, 605+132 windows, wheel + Android green — exact,
  expectation met. **CONFIRMED on the G1-iter6-i2 closing commit
  `7a13645`** (run 44462797163, all 7 legs success, per-leg
  job-log-verified): 737 × 4 POSIX, 605+132 windows, wheel + Android
  green — exact, expectation met. **CONFIRMED on the S1-closing line `5bf91ad` (run
45551538029, all 7 jobs success via the API, S1-closing-gate
Steward)**; the documents-only commits between are green except
`eb459b1` (  run 44536786320 — macOS-latest 3.12 leg only, recovered
on the next push; S2 release-watch note, roadmap S2 row). Any change must keep the suite
  green; new features add tests to the baseline.
  STAGE 4b (2026-11-30): the push-time re-canonicalization LANDED
  in the guarded push helpers (`_pc_recan_push_target` — the same
  judge seam re-run on the same operand at push time; the
  pre-append gate between 5b and 5c fires first, nothing is
  recorded for a refused push; `_push_main`/`_push_branch`
  re-check as the fail-closed backstop; TEST-mode-gated) + the
  two recan lanes (+2) + the CI-forcing decision PORTED-PYTEST-ONLY
  (decision #25; deferred #12 fully RESOLVED) — suite local
  **745 passed + 13 skipped** (the 12 rsync-lane failures
  disclosed at 3c unchanged), CI **CONFIRMED — run 46459636835 on
  the 4b line, 7/7 legs success, API-verified 2026-11-30: 769
  passed + 1 skipped on ALL FOUR POSIX legs (ubuntu/macos 3.12 AND
  both python:3.8-slim legacy legs — the POSIX prediction
  confirmed exactly), 617 passed + 153 skipped on windows — the
  windows prediction (617+152) was off by ONE skip: the
  planted-alias lane's POSIX skip counts on windows too
  (collection 770 = 617 + 153, exact), corrected here with the
  derivation; wheel + Android green.**;
  matrices 122 untouched. CI remediation round 1 (run 46456871451,
  5/7 — windows/wheel/Android green): the FOUR POSIX legs failed
  ONE lane — the E31 twin, whose PRE-4b expectation (the unjudged
  includeIf-materialized landing) the recan now correctly REFUSES
  (the retained pushinsteadof scan fires on the config materialized
  inside the backup worktree); the twin's expectation UPDATED to
  the post-4b reality (nothing lands unjudged — the hazard is
  CLOSED), seam-level + script-level verification in the session
  log; no script/module/matrix change.
  The 4b UPTAKE (2026-12-01, pre-merge on the PR branch): main at
  83ec1d1 (PR #5 merged — the 4a-uptake line carrying the two 3c
  defect-fix lanes) taken into the 4b line, which was cut from
  the pre-uptake 4a head ea0c8a4; the moved `_alarms` RE-INHERITS
  the cc8de16 return-1 anomaly path at its new position (the
  4b move and the 3c fix combine); integrated numbers: local
  **763 passed + 9 skipped** on an rsync-bearing machine,
  integrity **18**, matrices 122 (with the v10 E31
  mechanism-demo lane's post-4b expectation update in the
  follow-up commit — the LEAD's local matrix re-run during the
  PR #6 review found the lane still expecting the PRE-4b
  unjudged landing: 8 passed / 1 failed at the pre-uptake 4b
  head); CI on the uptake line **CONFIRMED — run 46593142995, 7/7 legs
  success, API-verified 2026-12-01: 771 passed + 1 skipped × 4
  POSIX legs (ubuntu/macos 3.12 AND both python:3.8-slim legacy
  legs; the macOS leg's first attempt hit the documented
  bond-desktop byte-blob runner-variance flake — the
  eb459b1/44536786320 class — recovered by the failed-job API
  re-run per the documented pattern, disclosed), 617 passed +
  155 skipped on windows, wheel + Android green** (the two
  defect-fix lanes riding in; the derived numbers confirmed
  exactly).

## Feature inventory

- **Accounts**: Proton login (credentials + TOTP), guest mode
- **VPN cores**: WireGuard (wgconf), OpenVPN (ovpnconf), plus
  protocol covers via `vpn/protocols/` and `vpn/xray.py`
- **Link bonding** (`vpn/bond*.py`): multi-adapter "combine interfaces"
  VPN (bond + balance modes), self-hostable bond server
  (`proto-clean-bond-server` CLI), desktop-verified E2E on
  Linux/macOS/Windows (see session-log 2026-11-07)
- **Samizdat upstream** (`vpn/samizdat*.py`): lantern-box engine as an
  alternative bonding upstream
- **NetShield-style blocking** (`netshield/`): uBO-parity default
  blocklists (9 lists, matches uBlock Origin out-of-the-box set)
- **Kill switch, split tunneling, port forwarding, NAT-PMP,
  custom DNS, IPv6 leak protection, alternative routing**
- **Server list**: region-grouped tree UI, load/user indicators
- **Desktop UI**: PySide6 (PySide2-Qt5 fallback via `qtcompat`),
  Material Design 3 theme system (`ui/md3.py` + `ui/theme.py`) with
  HCT tonal palettes; **Material You dynamic color** (brand / system
  accent / custom seed) as of 2026-11-13 — desktop defaults to the
  brand green, Android 12+ defaults to wallpaper dynamic color
  (decision #10)
- **Android UI**: Jetpack Compose + Material 3, dynamic color
  (Material You) on Android 12+, DataStore-backed settings
- **Packaging**: Linux (deb + portable + flatpak), Windows (Inno
  Setup installer), macOS (portable zip), Android (release-signed
  APKs, Play-Protect-friendly)
- **CI** (`.github/workflows/ci.yml`): ubuntu/macos/windows ×
  Python 3.12 + legacy legs (Python 3.8, PySide2-Qt5 and
  PySide6-6.2), wheel build, Android compile check
- **Release** (`release.yml`): tag-push `v*` triggered, 13 assets

## Release history (short)

| Tag | Headline |
|---|---|
| v0.6.0 | interop hardening, perf/stability/memory pass (669 tests) |
| v0.6.1 | region-grouped server list, guest-mode fixes, release-signed APKs |
| v0.6.2 | uBO-parity default blocklists, region-tree expansion fix (684 tests) |
| main since | bonding failover fix, desktop bonding test matrix (700/leg), Material You UI + agent harness (728/leg POSIX, 604+124 windows at `6324a4d`), backup v5 + hardened gate-record integrity (723+9 local; G1-iter4 fix cycle), backup v6 + declaration-bound gate-record authority (727+9 local; G1-iter4-i2 fix cycle — escalated at the cap), backup v7/v8 + mutation-covered integrity suite + decision #18 bounded-exit (728+9 local; G1-iter5 both iterations, 737×4 / 605+132 CI at `1f3d1cf` — closed NO CONSENSUS at the cap, escalated), backup v9 + glyph-rule hardening + repo-resident matrices + S8 split/decision #19 (728+9 local; G1-iter6 iteration 1 fix cycle, CI 7/7 exact at `0c4b8f9`), backup v10 + both-directions judgment + include-class refusal + decision #20 allowlist mandate (728+9 local; G1-iter6-i2 closing fix cycle — gate closed at the cap, escalated) 
| S1 closed | Material You deliverable closed by the S1-closing gate — CONSENSUS REACHED (728+9 local re-verified by all three roles; CI 7/7 on `5bf91ad`; matrices 121/0; residuals ledgered #13–#16; decision #22 sequencing: S8-PG1-iter3 next) |

## Known open threads

- **S1 CLOSED (2026-11-25 — the S1-closing gate reached CONSENSUS
  at iteration 1; record:
  `memory/consensus-log/2026-11-25-S1-closing-gate.md`)** — the
  scoped closing gate per decisions #21/#22 (deliverable closure +
  split boundary correctness + disposition recording — NOT harness
  re-judgment): all three roles PROCEED-WITH-FINDINGS, zero
  criticals; the roadmap glyph flipped ◐→☑ with the narrowed title
  and the harness sub-bullet removed (deferred #11 resolved in the
  same commit); RT-M1 (pre-S1 settings-loader crash) ledgered #13,
  RT-m1/m2 → #14/#15, Arch-m3/m4 → #16; residuals #1–#4+#7→S2,
  #5→S5. Gate history before the close: G1-iter6 CLOSED at the cap
  (both iterations); owner disposition RECORDED 2026-11-19
  (decision #21) — iteration 1 (`a1607ce`+`32d822f`): RT BLOCK /
  Architect PWF / Steward PWF; the v9 fix cycle landed at
  `0c4b8f9`. Iteration 2 (`0c4b8f9`): RT BLOCK (includeIf-conditional
  pushInsteadOf + the fetch side of a named remote, both executed
  E2E; symlinked .git major) / Architect PWF (3 majors, all
  remediated) / Steward PWF (CI confirmed exact) → NO CONSENSUS at
  the cap; the v10 closing fix cycle landed with the record. Per
  the owner-side escalation default the decision-#19 split is
  already recorded: S1 may close on its deliverable with the
  harness findings owned by S8 — DECIDED 2026-11-19 (decision
  #21): the owner instructed "Continue"; the S1-closing gate is
  scheduled 2026-11-20+ (the same-date close-withdrawal tie
  constraint); per decision #22 (2026-11-25, "d2:a") the closing
  gate runs FIRST — before S8-PG1-iter3, on 2026-11-25 — its
  outcome not pre-recorded at the disposition commit. History:
  G1 → G1-iter6, six cap-exhaustions, all decided by
  backup/harness findings (records in `memory/consensus-log/`).
- **S8 (decision #19; ACTIVATED 2026-11-19 per decision #21):
  harness subsystem hardening + Python port** — property-based
  exit criterion (TEST runs address only local scratch paths
  physically disjoint from production; allowlist inversion
  MANDATED per decision #20; identity single-sourced); gated
  before S2's stage gate. Pre-gate deliverables landed 2026-11-19
  (decision #20b evaluation + execution plan). **PRE-GATE S8-PG1
  RAN BOTH ITERATIONS AND CLOSED AT THE CAP (2026-11-19): iter 1
  on `82fb63c` NO CONSENSUS (RT BLOCK 2C/4M/4m + Architect BLOCK
  3C/6M/4m + Steward PWF 2C/5M/4m; remediation `eb459b1`); iter 2
  on `eb459b1` NO CONSENSUS (RT BLOCK 3C/4M/5m + Architect BLOCK
  2C/6M/6m + Steward BLOCK 2C/2M/6m) — the iteration-1 findings
  were all confirmed resolved in substance; the new BLOCKs were
  the same class: the 3a parity oracle (anchor-demo lanes), item-2
  realpath-or-refuse (resilience lanes), the transport backstop
  claim. Closing remediation landed with the record: the 3a edit
  list re-scoped (demo lanes re-home AT 3a; v6-E10/v7-E15
  de-hardcode at 3a), item 2 → ancestor-canonicalized containment,
  item 7 → bash-side `_git` wrapper with an honest network-only
  claim + recorded local-rewrite residual, STAGE 3c (merge/alarm/
  state.json cutover), STAGE 4 split 4a/4b, matrix retirement
  moved to/after STAGE 6, Seq field DEFERRED OUT of S8 (ledger #10
  updated), pattern-parity lanes pin the live bash scrub/sed,
  module location DECIDED (scripts/backup_core.py), seam protocol
  fail-closed, coverage table derivable. ESCALATED TO THE OWNER —
  disposition RECORDED (2026-11-25, decision #22, the owner
  instructed "D1:a, d2:a"): fresh gate S8-PG1-iter3 (its own
  2-iteration cap) ordered on the closing-remediation line
  `865580e`+, ran AFTER the S1-closing gate (2026-11-25) and closed
  at its own 2-iteration cap — NO CONSENSUS, escalated to the owner;
  disposition RECORDED (2026-11-27, decision #23, the owner
  instructed "d1:b"): fresh gate S8-PG1-iter4 (its own 2-iteration
  cap) ordered on the line `253e01c`+ — execution scheduled for the
  20:00 UTC autonomous session (see the header block); no port work
  started (documents only throughout).**
- SHA-256 checksums in release body (proposed, not yet requested-done)
- Copilot PR review pass (instructions in place, unused so far)
- See `roadmap.md` for the consensus-gated forward plan
