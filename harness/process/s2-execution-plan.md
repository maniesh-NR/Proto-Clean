# S2 execution plan — release v0.6.3 (consolidated, judge-able pre-gate deliverable)

Authored: 2026-12-03 (the Execution 9 planning session, docs-only) on
main `afc2aad9d403b90d4f7cd001992cc4ec87291cb0` (local == origin,
clean tree; CI run 47091354180, 7/7 legs, API-verified this session).
Input: `harness/process/s2-pregate-packet.md` (the readiness packet,
landed `f8149f2` + addenda). Per `harness/process/execution-plan-
template.md`; stage S2 of `harness/roadmap.md`.

**Revised 2026-12-04** (the S2 pre-gate's iteration-1 remediation;
see `memory/consensus-log/2026-12-04-s2-pre-gate.md`): D2/D4/D5/D6/
D7/D8 amended and the §6/§9/§11/§13/§15 specs updated per the
iteration-1 verdicts (the RT-C1 critical + the RT/Arch/S majors + 22
minor IDs — Arch-m8 absorbed into the RT-M1 disposition — all
dispositioned in the record); NO scope
change — the eight-row set, the two headline mechanics, the
sequencing skeleton, and the master table's S2-R1…S2-R22 IDs stand.
**Revised again 2026-12-04 (the iteration-2 closure, SAME commit as
the record's FINAL OUTCOME: CONSENSUS REACHED line):** the D4
residual rewrite (Arch-M1-i2), the D6 12-pair corpus extension + the
RAISED-floor negative proof (Arch-M2-i2 + RT-M1-i2), the version-lane
extension order (S-M3-i2), the header/§18.6/§20 governance-state
refresh (S-M1-i2/RT-m1-i2), the §10 duplicate residue (S-M2-i2), and
the remaining minors — every iteration-2 finding dispositioned in
the record's closure section.

**What this is:** the consolidated, implementation-ready S2 execution
plan — the gate's judge-able deliverable per the S8 precedent (the
pre-gate judges the stage's PLAN before work starts; deliverables land
BEFORE the gate). It consolidates the S2 scope from the authoritative
sources, resolves or explicitly dispositions the readiness packet's §5
open design questions, defines measurable acceptance criteria, and
fixes the implementation and verification sequencing.

**What this is NOT:** a gate record, an authorization, or an
implementation — and it does not carry the gate's outcome either: the
S2 adversarial pre-gate HAS run (2026-12-04; authorization discharged
per §17.1; record `memory/consensus-log/2026-12-04-s2-pre-gate.md` —
iteration 1 NO CONSENSUS, remediated in PR #12; iteration 2 CONSENSUS
REACHED with every finding dispositioned in that record's closure
section — stated here only in the SAME commit as the record's closure
line, never before). Nothing here flips any roadmap glyph (that
happens ONLY at the S2.11 results gate), closes or reclassifies any
ledger row.

## 1. Purpose and scope

Ship v0.6.3: the Material You deliverable residuals + the PR #10
bonding fix ride a normal patch release, with the two headline
additions the gates ordered (SHA-256 asset checksums; the WCAG
contrast property test gating the tag). Scope is EXACTLY the
authoritative derivation below — no more, no less:

- The EIGHT S2-gated deferred-findings rows: **#1, #2, #3, #4, #7,
  #13, #14, #16** (ledger `memory/deferred-findings.md`, "Gate before"
  column — the ledger is AUTHORITATIVE per runbook §2's own warning;
  the runbook's transcribed "#1–#4+#7" list predates the S1-closing
  additions and does NOT narrow the set).
- The CONDITIONAL row **#19** — explicitly dispositioned in §5.D2
  below (EXCLUDED from S2, with the documented reason).
- The release mechanics: SHA-256 checksums (13 assets), the WCAG
  contrast property test, the release-body refresh, the seven-file
  version bump in ONE commit, 12/12 release jobs, the macOS
  release-watch, and the runbook §5 close-out.

Out of scope (hard): everything the ledger gates elsewhere (#5, #15 →
S5; #8, #17, #18 → S6; #9's review half → S6; #10 → next record-format
change; #6 standing), the S6 dependency-bump fold (54 dependabot
alerts — decision #24 D2), S3/S4/S5 work, any harness/backup-surface
change, any roadmap re-sequencing, and any change to historical
consensus records or decisions.

## 2. Baseline and authoritative references

Pinned at `afc2aad` unless noted:

| Source | Authority for |
|---|---|
| `harness/memory/deferred-findings.md` | the S2-gated finding set (authoritative; every row re-verified unfixed at the packet's `dbc6c1e` audit and re-anchored at `afc2aad` this session — the three commits between are docs-only) |
| `harness/roadmap.md` S2 row | scope folding, the pre-gate-required note, the release-watch item, PR #10 landed-toward |
| `harness/memory/03-release-runbook.md` | §1 version bump, §2 pre-tag gates, §3 tag mechanics, §4 release watch, §5 close-out |
| `harness/process/adversarial-consensus.md` | the pre-gate protocol (roles, verdicts, cap, record format, choreography) |
| `harness/process/s2-pregate-packet.md` | the 17-row readiness checklist + §5 open design questions this plan resolves |
| `memory/consensus-log/2026-11-25-S1-closing-gate.md` | findings #13/#14/#16 verbatim; the release-watch fact (Steward m1) |
| `memory/consensus-log/2026-11-13-S1-material-you-gate-iter3.md` | the contrast ad-hoc anchor (4,000 checks, worst 6.42:1; decision #13) |
| `memory/consensus-log/2026-12-03-s8-stage6.md` | decision #29, the #19 bundle provenance (RT-m4/m5/m6/m8, Arch-m2) |
| Baseline numbers | suite **777 passed + 9 skipped** local (rsync-bearing, at `3e1bde2`; the `dbc6c1e` packet run reproduced it exactly); CI **785+1 per POSIX leg / 628+158 windows**, 7/7 legs; integrity **18**; matrices **20/23/25/19/26/9 = 122/0**; version 0.6.2 / versionCode 8; latest release v0.6.2, exactly 13 assets (API-verified 2026-12-03) |

## 3. In-scope / out-of-scope (explicit)

**In scope** (each carries a stable ID in the master table, §19):

1. The eight findings (S2-R1…S2-R8 = ledger #1, #2, #3, #4, #7, #13,
   #14, #16) — implementation + tests + per-row ledger clearance.
2. The #19 exclusion declaration (S2-R9) — a declaration, not work.
3. SHA-256 checksums: generation + verification in the release
   workflow (S2-R10) and publication in the release body (S2-R11).
4. The WCAG contrast property test (S2-R12).
5. Release-body counts + download-table filenames (S2-R13).
6. The coordinated seven-file version bump in one commit (S2-R14).
7. 12/12 release jobs + 13 assets (S2-R15/S2-R16) — verification only.
8. The macOS-leg release-watch protocol (S2-R17).
9. Runbook §5 close-out incl. matrices re-run + production backup
   (S2-R18).
10. PR #10 as landed-toward-scope (S2-R19) — verification only.
11. Ledger clearance before the tag (S2-R20) + baseline growth green
    at every stage commit (S2-R21).
12. The S2 results gate AFTER the release, before the next stage
    (S2-R22) — sequencing note only; a separate gate.

**Out of scope:** every ledger row gated elsewhere; the S6 fold;
S3–S7; #19's five code fixes; a second checksum asset file (rejected
in §5.D5); retiring or editing the six backup matrices; ANY change to
consensus records, decisions, the append-only backup history, or the
roadmap glyphs; unrelated refactoring; bumping anything before the
pre-gate authorizes S2 work.

## 4. Requirement-to-file traceability matrix

| ID | Ledger/source | Affected files (production) | Affected tests/docs |
|---|---|---|---|
| S2-R1 (#1) | G1-iter1 Steward M1 | none (QA evidence; optionally `android/…/SettingsScreen.kt` label only if QA forces it) | NEW dated QA record under `harness/memory/qa/` (file `<date>-android-dynamiccolor.md`, created when executed); ledger row #1 |
| S2-R2 (#2) | G1-iter1 Architect M1 | none (test enforces architecture) | NEW `tests/test_painter_allowlist.py`; ledger row #2 |
| S2-R3 (#3) | G1-iter1 Architect M3 + G1-iter4 A-m9 + S1-closing RT battery C | `proto_clean/ui/theme.py` (cache + invalidation + listener registry), `proto_clean/ui/main_window.py` (register `_restyle`) | `tests/test_theme.py` + `tests/test_material_you.py` (Qt-gated lanes); ledger row #3 |
| S2-R4 (#4) | G1-iter1 Architect M3 | `packaging/flatpak/app.protoclean.ProtoClean.json` (finish-args), `proto_clean/ui/settings_dialog.py` (radio help text) | flatpak build verification (release linux job at the tag; pre-tag local build if available); ledger row #4 |
| S2-R5 (#7) | G1-iter2 Steward m7 | NEW `proto_clean/ui/semantic_colors.py`; `proto_clean/ui/resources.py` (import the named constants; drop the 6 literal sites) | `tests/test_painter_allowlist.py` (same file as S2-R2); ledger row #7 |
| S2-R6 (#13) | S1-closing RT M1 | `proto_clean/settings.py` (`load_settings` dict guard) | `tests/test_settings.py` (regression lanes beside `test_corrupt_file_falls_back_to_defaults`); ledger row #13 |
| S2-R7 (#14) | S1-closing RT m1 | `proto_clean/ui/md3.py` (`_hex_to_rgb` strict) | `tests/test_md3.py` (hostile-input lanes); ledger row #14 |
| S2-R8 (#16) | S1-closing Arch m3/m4 | `proto_clean/ui/md3.py:671` (delete dead line), `proto_clean/ui/theme.py:433` (fix comment) | suite re-run (no new lane needed; QSS-text lanes if any reference the block — verified none do, §6.8) |
| S2-R9 (#19) | S8 STAGE-6 RT-m4/m5/m6/m8, Arch-m2 | none | this plan §5.D2 + ledger row #19 (unchanged; the disposition is the plan's declaration) |
| S2-R10 | runbook §2 | `.github/workflows/release.yml` publish job | workflow guard steps; release run |
| S2-R11 | runbook §2 | `.github/workflows/release.yml` (body construction + `body_path`) | release-body inspection at the tag |
| S2-R12 | runbook §2; G1-iter3 ad-hoc | none (test-only) | NEW `tests/test_contrast.py` |
| S2-R13 | runbook §2 / §1 | `.github/workflows/release.yml` body (counts; 13 filenames; v0.6.3 headline) | release-body inspection |
| S2-R14 | runbook §1 | the SEVEN version files (§5.D8) | `test_version_strings_agree` (existing lane) |
| S2-R15/S2-R16 | runbook §4 | none (watch) | release run evidence |
| S2-R17 | roadmap S2 row; S1-closing Steward m1 | none (watch protocol) | release-watch record in the session log |
| S2-R18 | runbook §5 | docs only | state, session log, backup, matrices |
| S2-R19 | roadmap S2 row | none (already merged at `3e1bde2`) | baseline arithmetic includes its +8 lanes |
| S2-R20 | runbook §2 | `harness/memory/deferred-findings.md` (eight rows resolved-at markers) | ledger lane in integrity suite |
| S2-R21 | governance | none | suite + CI green at every stage commit |
| S2-R22 | roadmap preamble | none | the post-release results gate (NOT this plan's execution) |

## 5. Design decisions (resolving the readiness packet §5)

Each decision: recommendation — rationale — alternatives — acceptance
criteria. D-numbers are stable decision IDs for the pre-gate.

### D1 (#7 shape) — named semantic constants + an AST ban; do NOT accessor-ize the traffic-light colors

**Recommendation.** Introduce `proto_clean/ui/semantic_colors.py`
holding ONLY named constants: `LOAD_OK = "#22c55e"`,
`LOAD_WARN = "#f59e0b"`, `LOAD_HIGH = "#ef4444"` (load-bar traffic
lights, keyed to load thresholds 50/75), `CHECKMARK_FG = "#ffffff"`
(the check overlay on the status icon's colored disc),
`TRACK_FALLBACK_DARK = "#262a33"` / `TRACK_FALLBACK_LIGHT =
"#dfe3ea"` (the no-scheme-resolved track fallback). `resources.py`
imports them and its six literal sites (`:36`, `:67`, `:72`, `:74`,
`:76`, `:1189` — the complete inventory, re-verified at `afc2aad`;
`tray.py` and `main_window.py` carry ZERO raw hex) switch to the
names; `bolt_icon`'s default parameter becomes `LOAD_WARN` (bound at
def time — correct, the constant is semantic and never scheme-derived).
The allow-list test (§6.2 below, same file as S2-R2) bans hex-shaped
string literals from the three painter modules' runtime paths — the
scan is scoped to those three modules, so `semantic_colors.py`
(outside the scan) needs no exception (the pre-gate's Arch-m4
remediation: the original exception sentence was vacuous).

**Rationale.** The ledger's own note: the load-bar colors are SEMANTIC
traffic-light constants, not scheme colors — a "high load" bar must be
red regardless of the user's accent. The original tray-bug class (the
reason #2/#7 exist) was THEME colors not following the scheme; the
traffic lights deliberately don't. Accessor-izing them through
`effective_scheme()` would be a semantic regression; a bare allow-list
of literal strings scattered through `resources.py` keeps the
future-edit trap #7 exists to close. Named constants single-source the
values and give the AST ban exactly one sanctioned home.

**Alternatives considered.** (a) Accessor-ize everything through the
scheme — rejected: changes visual semantics (load bars would follow
the accent). (b) Allow-list the six literal sites by line — rejected:
line anchors rot on every edit; a module is a stable target. (c) The
CI-only Qt-gated Tray test the ledger offers as an alternative —
rejected as the PRIMARY mechanism (the AST test runs headless on every
CI leg including Windows; Qt-gated lanes skip where Qt is absent).

**Acceptance criteria.** (1) `grep -n '"#' proto_clean/ui/tray.py
proto_clean/ui/main_window.py proto_clean/ui/resources.py` returns
zero matches at the fix commit. (2) `semantic_colors.py` contains only
the six named constants (plus docstring); every value byte-identical
to today's literals. (3) The new AST lane fails when a hex literal is
planted in any of the three modules and passes on the fix tree. (4)
Full suite green; no visual change (the constants are the same bytes).

### D2 (#19) — EXCLUDE from S2; the bundle rides the next module-touching gate

**Recommendation.** S2 does NOT bundle ledger #19. Declaration: S2's
scope (the eight rows + release mechanics, §3) touches ZERO lines of
`scripts/backup_core.py` or `scripts/sandbox_backup.sh`; the close-out
re-runs the matrices and the event backup but modifies no backup
code. Ledger row #19 quoted VERBATIM — its two operative columns
carry a tension this declaration resolves ON THE RECORD rather than
paraphrasing away (the pre-gate's RT-M2 remediation): deferred
action — "Bundle at the next ordinary module touch (the bash
capability freeze ended with Stage 5; post-port changes ride the
ordinary gates)"; gate-before — "next module-touching gate; bundled
by **S2** if it lands first". The gate-before column carries NO
module-touch qualifier, and S2's gate IS the next gate in sequence —
so a plain reading of that column alone would bundle #19 here. The
ADOPTED READING: the deferred-action column is the operative bundle
TRIGGER ("the next ordinary module touch"), and the gate-before
column's "bundled by S2 if it lands first" is conditional on that
trigger firing — S2 is not a module touch, so the condition is not
met and the bundle rides the next gate that actually edits the
module.

**Rationale.** Why this reading: the five #19 fixes (CoreError exit-1,
append_manifest seq, union scrub key-collision + dead assignment, `::`
over-refusal, inode-set memoization) were filed by the S8 STAGE-6
gate as fix-or-file MINORS — loud, fail-closed, or cosmetic in the
delivered path, none ordered into a release. Bundling them into S2
would widen a release stage's blast radius into the backup core for
zero release-relevant benefit — exactly the bundling pattern decision
#19 (2026-11-19) split S8 out to stop. The tension and the adopted
reading are presented to the gate for the Ship Steward's EXPLICIT
acceptance (acceptance criterion 3 below); a steward rejecting the
reading re-scopes S2 before work starts, not after. Scheduling note
(the Arch-m5-i2 remediation): no currently-scheduled roadmap stage
edits `scripts/backup_core.py` (S3–S5 touch other subsystems; S6
reviews the backup surface without editing it), so the trigger may
not fire for some time — the row stays RE-EXAMINED at every gate per
the ledger's own rule, and S6 is the natural bundling point if a
steward prefers review-accompanied bundling.

**Alternatives considered.** Include the five fixes in S2 — rejected
(scope creep into the backup subsystem inside a release stage; the
capability freeze ended but post-port changes still ride ordinary
gates, and S2's gate judges the release scope). 

**Acceptance criteria.** (1) The S2 diff (all stage commits through
the tag) contains no change under `scripts/`. (2) Ledger row #19
unchanged by S2. (3) This declaration is presented to the pre-gate;
the gate's Ship Steward acceptance of it is recorded IN THE GATE
RECORD when the gate runs (not pre-recorded here).

### D3 (#1 form) — documented manual QA pass is the required evidence; no instrumented test in S2

**Recommendation.** Clear #1 with a dated manual QA record — a
new file `<date>-android-dynamiccolor.md` created under
`harness/memory/qa/` at execution time (the directory is new too) —
executed on a
real device or emulator (API level recorded; Android 12+ required for
the dynamic path, and one run on an 11- device exercises the Proto
fallback). The record must capture, verbatim per the ledger row:
toggle `dynamicColor` OFF in Settings → force-kill the app → relaunch
→ verify the toggle state PERSISTED (DataStore read at
`Settings.kt:242` `p[Keys.dynamicColor] ?: true`) and is HONORED
(`MainActivity.kt:41` passes it to `ProtoCleanTheme`; `ui/Theme.kt`
145–153 branches on it) → toggle ON → force-kill → relaunch → verify
both directions. Evidence: the record lists device/API, app build
(commit SHA of the installed APK), the observed toggle state after
each relaunch, and screenshots (or adb uiautomator dumps) of the
Settings screen before/after.

**Rationale.** The ledger accepts "instrumented/emulator test OR
documented manual QA pass". The repository has NO androidTest source
set (only unit tests at `android/app/src/test/`), the CI Android job
runs compile + JVM unit tests only, and no emulator exists in CI — an
instrumented test written now would be dead code that never executes
on any runner, violating the "no test may be reported as passing
without execution" discipline. The manual QA pass is the minimal
REPRODUCIBLE evidence the ledger names.

**Alternatives considered.** (a) Add an instrumented test +
emulator CI job — out of S2's scope (new CI infrastructure); recorded
as a future option the owner may order separately. (b) A Robolectric
shim test of DataStore — not a real persistence proof (Robolectric's
DataStore semantics differ from device), rejected as
evidence-theater.

**Acceptance criteria.** The QA record exists at the named path,
carries device/API/build-SHA/steps/observations/screenshots for BOTH
toggle directions, and explicitly states the persisted-and-honored
outcome. Ledger row #1 is marked resolved-at-S2 pointing at the record
and the QA execution commit.

### D4 (#3 approach) — cache + `colorSchemeChanged` invalidation + a listener registry for `_restyle`; NO worker thread

**Recommendation.** In `theme.py`: (a) cache the system-accent probe —
module state `_system_accent_cache`/`_system_accent_probed`;
`_resolve_seed("system")` probes once, then serves the cache (falls
back to `_BRAND_SEED` when the probe yields None, as today). (b)
Invalidate the cache at exactly TWO points: (i) `set_accent(…)` when
the source is "system" (the explicit re-apply path — this makes the
specified legacy-leg semantics true: "a settings re-apply picks up a
changed accent"); (ii) `_on_scheme_changed` (Qt ≥ 6.5
`colorSchemeChanged`) BEFORE it re-applies, so a desktop light/dark
flip also refreshes a concurrently-changed accent. (c) Wire the third
restyle path: a listener registry — `add_theme_listener(fn)` storing
`weakref.WeakMethod` entries (NO strong references; dead entries
purged on every invocation) — invoked after the scheme flip in
`_on_scheme_changed`; `MainWindow.__init__` registers
`self._restyle`, and the weakref semantics release destroyed windows
without an explicit unregister (the production rationale: a scheme
flip must reach the LIVE session window over its whole lifetime, and
dialogs or future windows may register — a strong-ref list would
retain widget graphs of any destroyed window and invoke stale
listeners on them; the pre-gate's RT-M1/Arch-m8 remediation). The two existing
restyle paths (`_change_theme`, the settings-dialog path) already call
`_restyle` and are NOT touched (idempotent repaint; no double-wiring).
(d) Refresh, in the SAME fix, the two docstrings the cache falsifies
(the pre-gate's Arch-m1 remediation): `theme.py:324-326` ("'system'
probes the OS accent color each time…") and the `_resolve_seed`
docstring (`:243-244`) now describe the probe-once/cache-serve
behavior.

Cache lifetime: process lifetime; not invalidated at runtime on Qt <
6.5 legs (no signal exists — the SPECIFIED semantics per G1-iter3-i2
Architect minor, already recorded in ledger #3). Behavior when the
desktop environment changes mid-session: on Qt ≥ 6.5 the flip signal
re-resolves (mode + accent); on legacy legs the seed stays cached
until the user re-applies settings or restarts. The TRUE residual
shape (the iteration-2 Arch-M1-i2 remediation — the original "single
startup probe" claim was FALSE and would have seeded a false ledger
resolution note): `apply_saved_theme` unconditionally calls
`set_accent(s.accent_source, …)` (`theme.py:293-303`), and invalidation
point (i) fires whenever the source is "system" — so ONE accent probe
runs per settings/theme RE-APPLY and per scheme flip (each probe
time-boxed 2.0 s; plus the 3 s scheme probe where no platform hint
exists) — a ~5 s recurring worst case on a hung host vs today's ~7 s
(which runs TWO accent probes per re-apply, the class ledger #3
defects). What the cache eliminates: the redundant SECOND probe
inside each apply, and back-to-back applies are fully cache-served
(what the test lanes exercise; no production path makes them). The
per-re-apply re-probe is MANDATED by the row's own legacy-leg
sentence ("a settings re-apply picks up a changed accent") — an
intentional, specified property: the ledger resolution note and §8
MUST state the residual in exactly this shape so the S2.11 results
gate measures the row against the true residual.

**Rationale.** The ledger's primary form IS "cache probe result +
invalidate on colorSchemeChanged"; the worker-thread alternative was
its second form. The worker thread buys only the first-probe freeze
(and only on pathological hosts) at the cost of a thread + a
cross-thread Qt signal bridge through `qtcompat` (PySide2-Qt5 and
PySide6-6.2 legacy legs), a re-apply race against user actions, and a
visible theme "pop-in" at startup — high regression risk in exactly
the theme-switching surface #3 is about, for a bounded benefit. The
cache is 15 lines and testable headlessly.

**Alternatives considered.** Worker-thread probe + signal re-apply —
rejected (above). TTL-based cache — rejected (invents semantics no
ledger row specifies; invalidation events are the specified model).

**Acceptance criteria.** (1) A probe-count test: monkeypatch
`system_accent_color` with a counter; `set_accent("system")` +
`apply_theme` ×2 in sequence → exactly ONE probe. (2)
a stale cache is re-probed at `set_accent("system")` ITSELF — it
returns `_resolve_seed()` (`theme.py:253-267`), so the counter
increments DURING the call; applies after `set_accent` serve the
fresh cache (0 probes) (the pre-gate's RT-m4/S-m7 remediation).
(3) The public invalidation hook (or
`_on_scheme_changed` directly where a QApplication exists) clears the
cache — covered by a lane that calls it and asserts the counter
increments on the next resolve. (4) A Qt-gated lane: register a
listener, trigger the scheme-flip path, assert the listener ran
(QApplication instance; skips headless — CI legs with Qt run it, the
`test_live_restyle_*` precedent). (5) Legacy-leg lane: on a leg
without `colorSchemeChanged` (getattr None) the registry is inert —
asserted headlessly. (6) Full suite green on all 7 CI legs (the two
3.8 legacy legs are the compatibility proof). (7) No theme-switching
regression: the existing `test_live_restyle_*` and
`test_change_theme_routes_through_restyle` lanes stay green unedited.
(8) Registry hygiene: a listener bound to a window that is then
destroyed (`del` + `gc.collect()`) is NOT invoked by a later flip and
raises nothing (the WeakMethod purge — the RT-M1 remediation lane).
(9) Listener invocation is exception-isolated: each listener runs
under try/except, a raising listener is DROPPED and the flip path
continues (PySide2 vs PySide6 slot-exception behavior differs across
the legacy legs), and the Qt-C++-deleted-widget case (a WeakMethod
that still resolves while the QObject is gone → RuntimeError inside
`_restyle`) is covered by the same isolation and documented in the
row's resolution note (the Arch-m2-i2 remediation). Criterion (3)'s
mechanism is NAMED: the lane calls `_on_scheme_changed` directly
under a QApplication — it IS invalidation point (ii).

### D5 (SHA-256 mechanics) — 13 asserted assets, sorted digests, body-only publication, no checksum asset file

**Recommendation.** In `release.yml`'s publish job, between
`download-artifact` and the release step:

1. **Asset-set guard step** (NEW, before any hashing): compute the
   EXPECTED 13 filenames from `${VERSION}` (the fixed v0.6.2-derived
   patterns: `Proto-Clean-${V}-win7-x64-portable.zip`,
   `Proto-Clean-${V}-win7-x86-portable.zip`,
   `Proto-Clean-${V}-win-x64-portable.zip`,
   `Proto-Clean-${V}-win-x64-setup.exe`,
   `Proto-Clean-${V}-macos-10.15-catalina-x86_64-portable.zip`,
   `Proto-Clean-${V}-macos-11.0-arm64-portable.zip`,
   `proto-clean_${V}-mint21-ubuntu22.04_amd64.deb`,
   `proto-clean_${V}-mint22-ubuntu24.04_amd64.deb`,
   `proto-clean_${V}-debian12_amd64.deb`,
   `Proto-Clean-${V}-linux-x86_64-portable.tar.gz`,
   `Proto-Clean-${V}-x86_64.flatpak`,
   `Proto-Clean-${V}-android-armeabi-v7a.apk`,
   `Proto-Clean-${V}-android-arm64-v8a.apk`); diff the PUBLISHED set
   against it. The published set is NOT all of `dist/` — the
   pre-gate's RT-C1 finding (critical, LEAD-verified): the publish
   job's `download-artifact@v4` step (`merge-multiple: true`, no
   `pattern:`) merges EVERY run artifact into `dist/`, including the
   known-benign lantern-box residue (the binaries,
   `lantern-box-LICENSE.GPL-3.0`, the two `liblanternbox.so`
   payloads) that the six `files:` globs then filter out; a guard
   keyed on ALL of `dist/` would fail every real run on that residue.
   The guard therefore diffs the set of `dist/` entries matching the
   six `files:` glob classes (`.tar.gz`, `.deb`, `.flatpak`, `.zip`,
   `*-setup.exe`, `.apk`) — exactly the set the release step can
   upload — against the expected 13: FAIL (exit 1) on any missing or
   unexpected glob-matching file. Duplicate names are UNDETECTABLE at
   this layer (`merge-multiple` overwrites same-named files into one
   directory before any step runs) — the duplicate fail condition is
   DROPPED (the pre-gate's S-m4/Arch-m5 remediation); the overwrite
   risk is bounded upstream by the one-artifact-per-job upload layout
   and `if-no-files-found: error`, and an overwrite that replaces a
   DIFFERENT asset's file surfaces as missing+unexpected. The
   existing `fail_on_unmatched_files: true` already catches empty
   glob classes; this step catches per-file gaps the globs can't.
2. **Checksum generation step** (NEW): `cd dist && sha256sum <the 13
   expected names, sorted> > checksums.txt` (deterministic order);
   assert the file has exactly 13 lines and each line's file exists.
   `checksums.txt` is written INSIDE `dist/` — correct and intended:
   the digest lines carry bare filenames (the body's Checksums
   section requires filenames that match the released assets), and
   `checksums.txt` matches none of the six `files:` globs, so it is
   NOT uploaded (the pre-gate's S-m1 remediation — the original
   step and rationale contradicted each other).
3. **Body construction** (RESTRUCTURE): move the inline `body:` text
   into a step that writes `body.md` (verbatim current content,
   refreshed per S2-R13/D8), then append a `## Checksums` section
   containing the 13 `sha256sum`-format lines
   (`<digest>  <filename>`) in a fenced code block, and pass
   `body_path: body.md` to `softprops/action-gh-release@v2`
   (supported). The `files:` globs stay byte-identical.
4. **Release body presents**: the fenced Checksums block at the END
   of `body.md` — the append places it after the Downloads table and
   the attribution footer; the runbook requires the section IN the
   body, not a specific position (the iteration-2 RT-m3-i2
   remediation).

**Why no SHA256SUMS asset:** every pin (runbook §4, packet, roadmap
watch) says "13 assets uploaded"; a checksum file would make 14 and
change the watched contract. The body section satisfies the ordered
requirement ("Checksums section in the release body"). A checksum-file
asset remains available to a later owner order.

**How incompleteness/mismatch is prevented:** the guard step runs
BEFORE release creation and fails the job on any published-set
deviation; hashing and upload address the same `dist/` files BY NAME
(the guard pins the glob-matched set; the residue the globs filter is
inert); digests and filenames come from one `sha256sum` invocation
whose output format binds them unambiguously. Accepted coupling,
documented (the pre-gate's Arch-m5 remediation): the 13 asset names
exist in FOUR synchronized places — the guard's expected list, the
per-job build/rename steps, the `files:` globs, the body's download
table — a future platform/asset rename must touch all four, and the
expected-set equality plus the body-table cross-check are the drift
tripwires.

**Acceptance criteria.** (1) The workflow diff shows the guard +
generation steps before the release step and `body_path` wired. (2) At
the v0.6.3 tag the publish job is green with 12/12 jobs, 13 assets.
(3) The release body contains a Checksums section with exactly 13
`sha256sum` lines; every filename matches a released asset. (4)
Post-release spot verification: download at least one asset (the
linux portable tar.gz) and `sha256sum -c` its line — match recorded in
the session log. (5) A dry-run of the guard step's logic (locally) models the REAL
publish-job `dist/`: the 13 ${V}-named assets PLUS the lantern-box
residue entries (the RT-C1 model correction) — the dry run PASSES on
that model, and fails on a planted 12-file set (one asset missing)
and a planted 14-glob-matching-file set (one extra asset-class file);
planted non-glob-matching extras (the residue class) do NOT fail —
the negative proof, executed pre-tag.

### D6 (contrast-test shape) — 12 fixed CONTENT pairs (the 10 + the two painted on_surface_variant pairs), 200 deterministic seeds, both modes, pure Python

**Recommendation.** NEW `tests/test_contrast.py`, Qt-free (imports
only `proto_clean.ui.md3` — decision #3's headless architecture).
Corpus: 200 seeds generated deterministically as
`hct_to_rgb(hue_deg=i*3.6, chroma=c, tone=50)` → `_rgb_to_hex`, for
i in 0..99 and c in {4.0 (muted), 48.0 (vivid)} — 100 hue steps × 2
chroma families = 200 seeds covering the full hue wheel and both
seed-chroma regimes (chroma 48 is the `min(seed_chroma, 48)` ceiling;
4 approximates a muted GNOME-slate seed). Documented corpus property
(the pre-gate's Arch-m6 remediation): at tone 50 the vivid family
clips at the sRGB gamut boundary over part of the hue wheel (the
corpus still exercises BOTH sides of the `min(seed_chroma, 48)`
branch) and the muted family collapses to fewer distinct colors —
both harmless: every derived scheme remains distinct and every check
stays deterministic. Modes: light AND dark
(`scheme_from_seed(seed, is_dark)` both ways). Pairs: EXACTLY the 10
fixed CONTENT pairs — `on_primary`/`primary`,
`on_primary_container`/`primary_container`,
`on_secondary`/`secondary`,
`on_secondary_container`/`secondary_container`,
`on_tertiary`/`tertiary`,
`on_tertiary_container`/`tertiary_container`,
`on_error`/`error`, `on_error_container`/`error_container`,
`on_background`/`background`, `on_surface`/`surface`, PLUS the two
painted `on_surface_variant` pairs ordered by the iteration-2
Arch-M2-i2 major (the shipped UI's dominant secondary-text role —
subtitle/banner/note/table-header/tab/status-bar text — was ungated):
`on_surface_variant`/`background` and
`on_surface_variant`/`surface_container_high` — 200 × 2 × 12 =
4,800 checks, an EXTENSION of the G1-iter3 ad-hoc's recorded 4,000
scale (the ad-hoc's corpus construction was not recorded — the record
and decision #13 carry only "4,000 checks, worst 6.42:1"; the packet
labels the arithmetic an inference, so this design RE-DERIVES the
scale and extends it — the pre-gate's RT-m2 remediation). Decorative
pairs (outline/outline_variant, scrim, shadow, inverse_*, surface_dim/
bright, the remaining surface_container_* tiers) are EXCLUDED BY
DESIGN (runbook §2), and the LITERAL pair
`on_surface_variant`/`surface_variant` is excluded on a painted-UI
FACT, verified in-role by two independent greps:
`scheme.surface_variant` is used as a background NOWHERE in the
shipped `md3_qss`/`md3_palette_qss`/`resources.py`, so text-on-
surface_variant never occurs; the two PAINTED on_surface_variant
combinations NOT in the corpus are
`on_surface_variant`/`surface_container_highest` (the PlaceholderText
runtime override, `theme.py:372-376`) — documented here as a known
ungated combo passing by wide tone margins (in-role arithmetic ≥ 7:1),
available to a later gate without re-scoping. Ratio: WCAG 2.x relative
luminance on the
sRGB-linearized channels, `(L1+0.05)/(L2+0.05)`, assert ≥ 4.5:1.
Failure diagnostics: every assertion reports seed index + seed hex +
mode + pair name + both hex values + the computed ratio (a formatted
assert message or per-pair parametrize ids). Determinism: pure
arithmetic — no RNG, no Qt, no platform variance; every pytest-bearing
leg runs it (5 of 7 — see the acceptance criteria).

**Rationale.** The runbook pins the pair families ("on_X/X,
containers, surfaces"), the ~200-seed scale, the 4.5:1 floor and both
modes; the 12-pair list is that reading PLUS the two painted
`on_surface_variant` combinations the runbook's own family language
also covers (an on_X/surface pair and an on_X/container-family pair),
ordered by the gate so the most-used text role is permanently gated.
An in-role corpus run reproduced the ad-hoc's recorded worst 6.42:1
to within 0.01 on the base 10 pairs, supporting the reading. The
G1-iter3
ad-hoc's worst case (6.42:1) leaves 1.92:1 of headroom over the
4.5:1 floor, so the gate is a regression tripwire, not a redesign
(decision #13: contrast is tone-driven; the chroma variant cannot
move tones).

**Alternatives considered.** Keeping 10 pairs with a documented
scope limit — rejected: the two added pairs are painted content text
in the shipped UI today and pass with wide margins, so gating them
costs nothing and closes the regression tripwire gap the Architect
identified. Adding the literal `on_surface_variant`/`surface_variant`
pair — rejected: the pair is never painted as text-on-that-surface in
the shipped UI (verified above), so it would gate an unpainted
combination. Hash-derived seeds —
rejected: hue-sweep is inspectable and reproducible by hand.

**Acceptance criteria.** (1) The file exists, is pure-Python (no Qt
import), and adds its lanes to every pytest-bearing CI leg — 5 of 7
(ubuntu/macos/windows 3.12 + both 3.8 legacy legs); the wheel and
Android-compile legs execute no pytest (the pre-gate's S-m3
remediation). (2) The corpus
lane asserts 200 seeds × 2 modes × 12 pairs = 4,800 checks per run
(the count itself is asserted, so silent pair-loss fails). (3) A
planted-battery negative proof pre-tag: RAISING the floor to a value
above the corpus minimum (e.g., 7.0:1 against the ≈ 6.4:1 minimum)
FAILS the test — the mutation direction is RAISE, not lower (the
original "lowering the floor between 4.5 and the corpus minimum"
wording was arithmetically impossible: every value in that range
passes — the iteration-2 RT-M1-i2 remediation), executed locally
once, recorded in the session log. (4) The suite baseline grows by
the new lanes and CI stays 7/7.

### D7 (sequencing) — pre-gate first; findings before mechanics; the bump commit LAST; the results gate after the release

Stage order (each stage = own commit(s), suite green at each; CI
green on each pushed head):

- **S2.0** — (authorization, not a commit) the owner orders the
  pre-gate. **S2.1** — the S2 adversarial pre-gate (3 roles) judges
  THIS plan pinned at its commit SHA + the packet. Consensus required
  before ANY S2 work (roadmap: "required before work starts").
- **S2.2** — independent small fixes, one commit each (or one commit,
  two lanes — the pre-gate may re-order): #13 (S2-R6), #16 (S2-R8).
  Each commit updates its ledger row (S2-R20).
- **S2.3** — #2 + #7 + #14 together (S2-R2 + S2-R5 + S2-R7): the
  semantic-constants module + the AST allow-list/raw-hex test + the
  `_hex_to_rgb` hardening in one commit — honoring ledger #14's
  explicit "bundle with the #2/#7 accessor/raw-hex hardening"
  instruction (the pre-gate's RT-m3 remediation; the iteration-1
  draft had #14 in S2.2 without a recorded deviation).
- **S2.4** — #3 (S2-R3): the cache + invalidation + `_restyle`
  listener wiring.
- **S2.5** — #4 (S2-R4): the finish-args fix + the settings-UI
  disclosure; #1's QA record lands when executed (may precede or ride
  this commit; MUST land before S2.8 — the halt branch below).
- **S2.6** — the release mechanics: the contrast test (S2-R12) and
  the checksum workflow restructure (S2-R10/S2-R11). Two commits
  (test vs workflow) preferred for reviewability. MAY PROCEED IN
  PARALLEL with S2.5 (independent files) so a late QA environment
  does not idle the mechanics work — the parallelism applies to CODE
  files only; the §13 (a)-(c) doc refresh serializes per landing
  commit (the Arch-m1-i2 remediation).
- **S2.7** — pre-tag verification: full suite + integrity + all six
  matrices (122/0) + the ledger sweep (all eight rows resolved; #19
  disposition stands) + the guard-step dry runs (D5.5, D6.3).
- **S2.8** — THE VERSION-BUMP COMMIT (S2-R13/S2-R14): all seven files
  + the release-body headline/counts/filenames in ONE commit (runbook
  §1). LAST code commit before the tag.
- **S2.9** — tag `v0.6.3`, push, release.yml runs (12 jobs, S2-R15/
  S2-R16); release-watch incl. the macOS variance protocol (S2-R17)
  and the checksum spot check (D5.4).
- **S2.10** — close-out (S2-R18): state, session log, production
  backup, matrices re-run, release evidence. The roadmap S2 glyph
  flips ONLY at the results gate's consensus (S2.11), per the closure
  choreography.
- **S2.11** — the S2 RESULTS gate (a separate adversarial gate)
  before the next stage proceeds (roadmap preamble). Not part of this
  plan's execution.

**The #1 halt branch (the pre-gate's Arch-M2 remediation):** the
release's only non-synthesizable input is the S2-R1 QA environment
(device/emulator, §17.2). S2.8 (the bump) and S2.9 (the tag) are
BLOCKED until the QA record lands; if the environment cannot be
provided by S2.7, the stage HALTS before the bump — no tag with
ledger row #1 uncleared (runbook §2 forbids clearing-by-passing) —
and the session escalates to the owner with the partial evidence and
the named options (provide the environment; or an owner disposition
re-scoping #1). Everything through S2.7 (all code fixes + both
headline mechanics) proceeds normally and remains landed value.

**[Owner disposition addendum, 2026-12-05 — the halt branch's
condition is discharged by decision #30.]** The halt FIRED at S2.7
(Execution 16: the environment verified absent, rows 7/8, escalation
with the two named options). The owner selected option (b): decision
#30 re-scopes ledger row #1's acceptance criteria (the five revised
criteria recorded verbatim in `harness/memory/01-decisions.md`), with
device/emulator QA becoming a post-release follow-up. All five
revised criteria were satisfied at Execution 17 (2026-12-05): the
source trace + automated JVM tests + build checks + the honest
residual are recorded in
`harness/memory/qa/2026-12-05-android-dynamiccolor-verification.md`,
with the 8 new unit-test lanes PASSED BY NAME in CI (runs 47484259450
on `83abbc3`, 47484789003 on `1297fd5`). Row #1 is RESOLVED — the
"no tag with ledger row #1 uncleared" condition no longer blocks —
and S2.8/S2.9 are eligible to proceed per the D7 sequence, starting
with the NEXT execution session (the owner's carrying instruction
scoped Execution 17 to the governance change + verification work
ONLY; no bump/tag/release was performed in it). The D3 QA-record
shape survives as the POST-RELEASE follow-up (QA record §5). This
addendum amends the operative state only; the historical halt-branch
text above is preserved unrewritten per the owner's instruction.

### D8 (version bump + release body) — the seven files, one commit; body content rules

The seven files (runbook §1, anchors verified at `afc2aad`):
`pyproject.toml:7` (`version = "0.6.3"`), `proto_clean/__init__.py:11`
(`__version__`), `android/app/build.gradle.kts:14-15` (versionCode
8 → 9 AND versionName "0.6.3"), `packaging/macos/Info.plist:10`
(CFBundleShortVersionString), `packaging/windows/installer.iss:6`
(`#define AppVersion "0.6.3"`), the flatpak metainfo
(`packaging/flatpak/app.protoclean.ProtoClean.metainfo.xml` — APPEND
`<release version="0.6.3" date="<release date>">` with a short
caption; old entries KEPT), `.github/workflows/release.yml` (env.VERSION
at `:12`, the body, the download table, the counts).
`test_version_strings_agree` (integrity suite) holds FOUR of the
seven files in agreement today (pyproject, `__init__`, installer.iss,
Info.plist — the lane's actual scope, verified at
`tests/test_harness_integrity.py:615-632`); the remaining THREE
(`android/app/build.gradle.kts` versionName/versionCode, the flatpak
metainfo `<release>` entry, `release.yml:12` env.VERSION) get the
same mechanical check in-stage: the lane is EXTENDED to all seven in
an S2.6-window commit (the integrity count grows accordingly and the
baseline docs refresh in the same commit per §13; a stale env.VERSION
would otherwise slip past the D5 guard too — the guard derives the
expected names from the same ${VERSION}) — the bump itself adds zero
lanes (the iteration-2 RT-m2-i2/S-M3-i2 remediation).

Release body content rules (same commit): (1) a NEW "New in v0.6.3"
headline section (Material You across all OSes — dynamic-color seeds,
OS accent detection; the bond handshake arrival-order fix; the S2
hardening set at one line each); (2) the stale counts fixed — `:633`
"684 tests passing" and `:684` "678 automated tests" both become the
release-time count, defined as the per-POSIX-CI-leg passed count of
the S2.7 pre-tag verification run (the LAST pre-bump CI run — the
bump commit adds ZERO test lanes, so its own per-leg count is
provably identical; the bump commit's own run then CONFIRMS the
number and both run IDs are recorded in the session log). This is
the resolution of the stamping chicken-and-egg (the pre-gate's
Arch-M1 remediation): the body text IS the bump commit, the number
comes from the S2.7 run's actual, and no post-bump amendment is
needed (predicted scale ≈ 785 + the S2.2–S2.6 lane additions; the
stamped number is the actual, never estimated in prose); (3) all 13
download-table filenames re-stamped 0.6.2 → 0.6.3 — 13 filenames,
14 table occurrences (the Flatpak Notes cell repeats the bundle
name, `release.yml:648`); the headline is a separate replacement
under rule (1); the guard step's expected set is the cross-check
(the pre-gate's S-m2 remediation); (4) the Checksums section is
appended at runtime (D5).

## 6. Finding-by-finding implementation specifications

Each: ledger text (verbatim anchor) → root cause → implementation →
tests → acceptance → risks. Files/lines re-verified at `afc2aad`.

### 6.1 S2-R1 / ledger #1 — Android `dynamicColor` QA

Ledger: "Instrumented/emulator test or documented manual QA pass:
toggle in Settings, force-kill, relaunch, verify persisted + honored.
Gate before: v0.6.3 tag (S2)." Root cause: the DataStore key
`dynamic_color` (`Settings.kt:189`, read `:242`) has no QA evidence.
Implementation: NONE (decision D3) — the code is correct per the S1
judgment; the gap is evidence. Work: execute + land the QA record
(template in D3). Tests: n/a (the record IS the evidence).
Acceptance: D3's criteria. Risks: none to code; execution needs a
device/emulator (owner-provided environment — see §17).

### 6.2 S2-R2 / ledger #2 — accessor allow-list test

Ledger: "Add a test allow-listing which modules may import
`DARK_SCHEME`/`STATE_COLORS`/`QSS` constants. Gate before: S2."
Root cause: nothing enforces that runtime painters use the accessors
(`effective_scheme` / `state_color` / `stylesheet_for` / `is_dark`)
instead of md3's ALWAYS-BRAND module constants (`DARK_SCHEME`,
`LIGHT_SCHEME`, `DARK_QSS`, `LIGHT_QSS`, `STATE_COLORS`) — the
import-by-value staleness class the theme.py:22 docstring warns about
(theme rebinds its own names; md3's never move). Today's painters are
clean (`tray.py:10`, `main_window.py:26-28`, `resources.py:11-12,63`
import accessors plus `PROTO_BRAND_SEED` — a FIXED constant, allowed;
`settings_dialog.py:786` imports
`PROTO_BRAND_SEED` too). Implementation: NEW
`tests/test_painter_allowlist.py` — AST-parse every
`proto_clean/ui/*.py`; collect ImportFrom nodes sourcing the six
scheme-derived names from `.md3`/`proto_clean.ui.md3` OR from
`.theme`/`proto_clean.ui.theme` (theme re-exports are equally
stale-capturing by value); assert the importing module ∈ the
allow-list: `theme.py` (the rebinding owner) ONLY — no
`semantic_colors.py` entry (it imports none of the six names, and a
vacuous entry would open a drift door; the pre-gate's Arch-m4
remediation). Tests import freely (test code, different tree). The dev
preview `scripts/render_md3_preview.py` is outside `proto_clean/` and
unaffected. Tests for the test: a planted-battery lane (write a temp
module under `proto_clean/ui/` — no: never mutate the package in a
test; instead the lane asserts the scanner function itself flags a
synthetic AST source string). Acceptance: the lane passes on the fix
tree; the scanner demonstrably flags synthetic offenders
(`from .md3 import DARK_SCHEME` in a fake source). Risks: false
positives if new legitimate always-brand consumers appear — they
join the allow-list by an explicit, reviewed edit.

Known limits, documented (the pre-gate's RT-m6/Arch-m2 remediation):
the scanner flags ImportFrom of the six names and hex-shaped string
literals in the three modules; it does NOT flag module-alias
attribute access (`import proto_clean.ui.md3 as m` +
`m.DARK_SCHEME`), dynamic imports, or hex built at runtime via
f-strings/concatenation/`format`/bytes — today's painters are clean
(verified by both iteration-1 roles), the ban's primary target is
the accidental import-by-value class the ledger names, and the
attribute-access extension is available to a later gate without
re-scoping this one.

### 6.3 S2-R3 / ledger #3 — accent-probe caching + legacy legs + `_restyle` wiring

Ledger (abridged; the row is long): re-probe on EVERY apply
(worst-case ~7 s GUI-thread freeze, macOS/Windows, two 2.0 s
time-boxed accent probes + the 3 s color-scheme probe; Linux 3+2 s);
deferred action "Cache probe result + invalidate on
`colorSchemeChanged`; or probe on a worker thread and re-apply via
signal"; legacy legs (Qt < 6.5): cache simply not invalidated at
runtime, a settings re-apply picks up a changed accent — the
SPECIFIED semantics; AND (G1-iter4 A-m9) wire `MainWindow._restyle`
into the system light/dark-flip path (`colorSchemeChanged` →
`apply_theme` re-applies QSS but never repaints tray/status dot).
Root cause: `theme.py:243-251` `_resolve_seed("system")` calls
`system_accent_color()` (subprocess probes, `:150-231`) on every
apply; `_on_scheme_changed` (`:424-430`) calls only
`apply_theme(app, "system")`. Implementation: D4 (cache + two
invalidation points + listener registry; `main_window.py` registers
`_restyle`). Tests: D4's seven criteria. Acceptance: D4's list +
ledger row #3 resolved-at-S2. Risks: double-repaint if a future path
calls both a listener and `_restyle` directly — idempotent by
construction (`_restyle` only repaints); noted in the row.

### 6.4 S2-R4 / ledger #4 — Flatpak dconf

Ledger: "Verify + fix finish-args (`--talk-name=ca.desrt.dconf` or
settings portal) or document the limitation in the settings UI. Gate
before: S2." Root cause: the Flatpak manifest's finish-args
(`packaging/flatpak/app.protoclean.ProtoClean.json`) carry no dconf
talk-name — inside the sandbox `gsettings` reads the sandboxed dconf,
so the GNOME accent probe silently no-ops and "Follow my system
accent" falls back to brand. Implementation: (1) append
`--talk-name=ca.desrt.dconf` to finish-args; (2) the settings-UI
disclosure: the system-accent radio's help text
(`settings_dialog.py:766-770`) gains one sentence — inside a Flatpak
sandbox the system accent needs host dconf access (granted by this
build); otherwise it falls back to Proto green. The sentence is
accurate with or without the permission. Verification: the release
workflow's linux job already builds the flatpak at the tag
(`release.yml:205`); pre-tag, run `flatpak-builder` locally if the
tooling exists in the execution sandbox, else disclose the
environment limit and rely on the release-job build as the manifest
validity check (the dconf READ against a live GNOME 47+ host is a
manual QA observation, recorded in the QA record family of S2-R1 if
executed, else disclosed as not-executed with the finish-args diff as
the landed evidence). Acceptance: finish-args carries the talk-name
(diff-verifiable); the flatpak build succeeds from the amended
manifest; the UI text lands; ledger row #4 resolved-at-S2 with the
verification evidence named (build run + manual observation or the
disclosed limit). Risks: host-dconf reading depends on the host
schema/layout — that is why the UI disclosure ships regardless. The
grant's breadth, stated plainly (the pre-gate's RT-m5 remediation):
`--talk-name=ca.desrt.dconf` exposes the session dconf service's
full API — read AND write of arbitrary user preferences — not
accent-only access; ledger #4 sanctions this grant explicitly, and
the portal-based probe (no permission widening) remains the narrow
S5-family alternative (row #5's UX pass). A pre-tag manifest
validity lint is MANDATORY when `flatpak-builder` is unavailable
(the pre-gate's Arch-m7 remediation): S2.7 parses the amended
manifest as JSON and asserts the finish-args carry the talk-name —
the first real build must not be the tag run itself.

### 6.5 S2-R5 / ledger #7 — raw-hex ban in painter runtime paths

Ledger: "Extend the S2 allow-list test to ban raw hex color literals
in `ui/tray.py`, `ui/main_window.py`, `ui/resources.py` runtime paths
(or add a CI-only Qt-gated Tray test)." Root cause + inventory: six
literal sites, all in `resources.py` (`:36` checkmark white, `:67`
track fallback pair, `:72/74/76` load-bar traffic lights, `:1189`
bolt default); tray/main_window clean. Implementation: D1 (the
semantic-constants module + the import switch + the AST ban in
`tests/test_painter_allowlist.py`, sharing the scanner with S2-R2).
Tests: the hex-ban lane + the synthetic-offender negative proof.
Acceptance: D1's four criteria + ledger row #7 resolved-at-S2.
Risks: byte-diff of rendered icons must be zero (same constants) —
the suite's existing pixmap-comparison lanes
(`test_live_restyle_repaints_painted_surfaces` compares rendered
dots) cover the repaint path; a manual visual sanity pass is a
cheap belt-and-braces note in the session log, not a requirement.

### 6.6 S2-R6 / ledger #13 — `load_settings()` dict-type guard

Ledger: "Guard `isinstance(raw, dict)` or broaden the except clause +
a regression test alongside `test_corrupt_file_falls_back_to_defaults`.
Gate before: v0.6.3 tag (S2)." Root cause (S1-closing RT M1,
executed): `settings.py:496-513` — `raw = json.loads(...)`; the
except catches only `JSONDecodeError, OSError`; a top-level `[]`/
`null` (valid JSON, wrong type) reaches `raw.get(...)` →
`AttributeError` → propagates through `apply_saved_theme` → failed
startup until the config file is removed. Pre-S1 defect (blamed
`80cff25`), not a Material You regression. Implementation: after the
`try/except` json.loads block, `if not isinstance(raw, dict): return
Settings()` (the guard, preferred over broadening the except — it
states the type contract instead of catching a symptom). Tests:
parametrized lanes beside `test_corrupt_file_falls_back_to_defaults`
in `tests/test_settings.py`: top level `[]`, `null` (None via JSON
`null`), `"str"`, `42`, `true` → `load_settings()` returns `Settings()`
defaults (assert a sentinel field), no exception. Acceptance: lanes
green; a planted un-guarded loader fails them (negative proof); ledger
row #13 resolved-at-S2. Risks: none identified — the guard only
converts a crash into the designed fallback.

### 6.7 S2-R7 / ledger #14 — `_hex_to_rgb` hardening

Ledger: "Harden `_hex_to_rgb` (strip-then-lstrip, strict validation)
at the public API boundary; bundle with the #2/#7 accessor/raw-hex
hardening. Gate before: S2." Root cause (S1-closing RT m1, executed):
`md3.py:255-256` — `lstrip("#")` runs BEFORE `strip()`, so
`" #2f6d3f"` leaves the `#` and raises; no strict validation, so
`"#2f 6d3f"` silently misparses to `(47, 6, 211)` and a negative
channel parses. NOT production-reachable (every production entry
point normalizes first — traced: `theme.py:266/333` via
`normalize_hex_color`, `settings.py:512/604`; OS probes emit
well-formed hex from fixed maps). Implementation: `s =
hex_str.strip().lstrip("#")`; strict validation: the remainder must
fullmatch `[0-9a-fA-F]{3}` or `[0-9a-fA-F]{6}` (after 3-digit
expansion, 6); anything else raises `ValueError` with a message
naming the input class. Because `scheme_from_seed` (`:355`) and the
palette path call `_hex_to_rgb` directly, strictness lands at the
public API boundary exactly as the row requires. Tests (in
`tests/test_md3.py`): the S1-closing hostile classes — `" #2f6d3f"`
(leading ws), trailing ws, `"0x2f6d3f"`, `""`, `"#"`, `"rgb(1,2,3)"`,
`"#2f6dzz"`, `"#2f 6d3f"` (MUST raise now, not misparse),
`"#-2f6d3f"` (negative channel), plus the valid forms `#0f8`
(3-digit expansion), `#2F6D3F` (case), `2f6d3f` (bare). Acceptance:
all lanes green; `scheme_from_seed(" #2f6d3f", True)` raises
ValueError (the public-boundary lane); no existing lane regresses
(the suite's current `_hex_to_rgb` inputs are well-formed — verified
by the green pre-change suite). Risks: a hypothetical in-tree caller
feeding sloppy hex — none exists (grep + the entry-point trace); the
guard would surface it loudly at test time.

### 6.8 S2-R8 / ledger #16 — the two cosmetic nits

Ledger: "Delete the dead declaration; fix the comment. Gate before:
S2." (a) `md3.py:671` — `color: on_surface_variant` inside the
generated `QLabel#Plan` rule, superseded by `:673`
(`color: on_secondary_container`) under the QSS cascade (last
declaration wins): DELETE `:671` (and only it). Visual no-op by the
cascade rule; the `md3_palette_qss` mirror (`:833-857`) maps Qt
palette roles and does NOT contain a QLabel#Plan entry (verified at
`afc2aad`) — no mirror edit needed; no committed test asserts the
dead line (grep-verified: no lane references `on_surface_variant`
inside a QLabel#Plan context). (b) `theme.py:433` — comment "State →
(dot color, text color, label)" vs the actual 2-tuple (color, label)
(md3.py:863-878; consumers unpack 2 — `main_window.py:489`, also
:248): correct
the comment to "State → (dot color, label)". Tests: none new — the
suite's QSS lanes + the visual no-op rationale; the diff is
one-line-delete + one-comment-edit. Acceptance: both diffs landed;
suite green; ledger row #16 resolved-at-S2. Risks: none identified
(dead line + comment).

## 7. Android QA requirements (S2-R1)

Consolidated from D3/§6.1: the QA record path, the both-directions
toggle/force-kill/relaunch procedure, device+API+build-SHA
provenance, screenshot or uiautomator evidence, and the Android-11-
fallback observation (optional but recommended — it exercises the
Proto-palette branch of `ui/Theme.kt`). The instrumented-test
alternative is NOT part of S2. Execution environment: a device or
emulator with Android 12+ (the dynamic-color path); owner-provided
or lead-session-provided (§17 lists it as the one S2 input the
repository cannot synthesize).

## 8. Theme caching and compatibility requirements (S2-R3)

Consolidated from D4/§6.3: the cache + the two invalidation points;
the specified legacy-leg (Qt < 6.5) semantics verbatim from the
ledger row (not invalidated at runtime; a settings re-apply picks up
a changed accent); the `_restyle` listener wiring on the
system-flip path; the documented residual (ONE time-boxed accent
probe per settings/theme re-apply and per scheme flip — ~5 s
recurring worst case on a hung host vs today's ~7 s; the per-re-apply
re-probe is the row's own specified legacy-leg semantics, an
intentional property — the Arch-M1-i2 remediation); the explicit
no-regression contract on the
existing restyle lanes; the 7-leg CI matrix as the compatibility
proof (both 3.8 legacy legs included).

## 9. Semantic-color enforcement requirements (S2-R2 + S2-R5)

Consolidated from D1/§6.2/§6.5: the six-name ban set
(`DARK_SCHEME`, `LIGHT_SCHEME`, `DARK_QSS`, `LIGHT_QSS`,
`STATE_COLORS`, `QSS`-as-name), the allow-list (`theme.py` only, in
`proto_clean/ui/`), the hex-literal ban across the three painter
modules with `semantic_colors.py` as the single sanctioned home, the
AST scanner + synthetic-offender negative proofs, and the byte-value
preservation contract (the named constants equal today's literals
exactly). The documented scanner limits apply (§6.2 — the Arch-m2
remediation: attribute-access/dynamic-import/hex-construction classes
unflagged), and md3's own `state_colors` traffic-light literals stay
literal this stage — outside ledger #7's three-module scope; routing
them through `semantic_colors.py` is an S5-family option (the
Arch-m3 remediation) — the same boundary covers `theme.py`'s
OS-accent probe tables (`:198-232`) and the `state_color` fallback
(`:313`), which also stay literal this stage (the Arch-m3-i2
remediation: name every out-of-scope hex home so the next
painter-feature author does not rediscover the map by lint failure).

## 10. Checksum and release-body requirements (S2-R10/R11/R13)

Consolidated from D5/D8: the 13-asset enumerated set; the guard
step's fail conditions (missing/unexpected GLOB-MATCHING files → job
fails BEFORE release creation; duplicates UNDETECTABLE post-merge —
the clause dropped and documented per D5 — the S-M2-i2 remediation);
the sorted deterministic digest order; the
`body_path` restructure with the fenced Checksums section after the
Downloads table; NO checksum asset file (13-asset contract kept);
the post-release sha256 spot check; the body content rules (new
v0.6.3 headline, both stale counts → the release-time per-leg
number, 13 filename re-stamps); and the one-commit version bump
(the seven files, runbook §1, `test_version_strings_agree` green).

## 11. WCAG contrast test design (S2-R12)

Consolidated from D6: the 12 fixed CONTENT pairs (the 10 enumerated
plus the two painted `on_surface_variant` pairs); both
modes; the 200-seed deterministic corpus (100 hues × 2 chroma
families at tone 50 via `hct_to_rgb`); the ≥ 4.5:1 WCAG ratio with
the standard relative-luminance formula; the 4,800-check count
asserted; failure diagnostics carrying seed/mode/pair/hexes/ratio;
pure-Python (no Qt) so every pytest-bearing leg (5 of 7) runs it; the
planted-floor
negative proof pre-tag; the design anchor (G1-iter3 ad-hoc: 4,000
checks, worst 6.42:1 — a regression gate, not a redesign, decision
#13).

## 12. Version-bump and release workflow requirements (S2-R14/R15/R16)

The seven files in ONE commit (D8's list with anchors); versionCode
8 → 9; the metainfo APPEND rule (old entries kept); env.VERSION; the
tag mechanics per runbook §3 (`git tag v0.6.3 && git push origin
v0.6.3` triggers release.yml); the 12-job expectation (4 lantern-box
matrix legs + linux + windows-modern + 2 windows-legacy + 2 macos +
android + publish — the workflow's job layout verified at `afc2aad`);
13 assets via the six `files:` globs with
`fail_on_unmatched_files: true` plus the new guard step.

## 13. CI and platform verification matrix

| Checkpoint | Matrix | Evidence required |
|---|---|---|
| Every S2.2–S2.8 stage commit (pushed) | ci.yml: 7 legs (ubuntu/macos/windows 3.12; 3.8 PySide2-Qt5; 3.8 PySide6-6.2; wheel; Android compile) | run ID + 7/7 conclusion, API-verified; per-leg passed counts recorded where they set baselines |
| S2.7 pre-tag | full suite local (rsync-bearing) + integrity (the current 18 + the S2.6-window version-lane extension) + six matrices 122/0 + guard dry runs | executed outputs in the session log |
| S2.9 tag | release.yml: 12 jobs, 13 assets | run ID; job list; asset list; checksum section |
| Post-release | checksum spot check (≥1 asset) | sha256sum -c output recorded |

The contrast test and the allow-list test must be in the suite BEFORE
the bump commit (they gate the tag per runbook §2). The two 3.8
legacy legs are the #3 compatibility proof and the #14 3.8-clean
proof.

**Fix-cycle doc refresh (the consensus process's own rule,
`adversarial-consensus.md` fix-cycle checklist items (a)-(c) — the
pre-gate's S-M1 remediation):** every lane-adding S2.2–S2.6 commit
refreshes, in the SAME commit — (a) the baseline parenthetical in
`harness/process/adversarial-consensus.md`, (b) `00-project-state.md`'s
numbers and CI confirmations, (c) `02-lessons.md`'s Baseline line —
items (d)-(f) are declared NO-OPS for S2 (D2: zero backup-surface
change; the matrices re-run is covered by S2.7 and the close-out).
The release-time refresh of all three docs folds into close-out step
(1) (§15).

## 14. Release-watch requirements (S2-R17)

The macOS-latest 3.12 leg's byte-blob runner-variance class (eb459b1
/ run 44536786320 — sole failing leg on a documents-only diff,
recovered next push; also 46740714008, 46593142995) is SEPARATE from
the fixed server-side arrival-order race (PR #10, merged `3e1bde2`).
Protocol at the tag: if the macOS leg fails, (1) identify the failing
lane; (2) if it is the bond-desktop byte-blob variance class —
re-run the failed job via the API (the documented recovery pattern,
used at runs 46740714008 and 46593142995) and record the re-run; (3)
if it fails again or the lane is outside the variance class — halt
the release watch, escalate to the owner (no second self-serve
re-run); (4) never attribute a macOS flake to the PR #10 fix without
lane-level evidence (its own evidence: three 7/7 head runs incl.
macOS ×3 at 785+1). PR #10 rides this release LANDED-TOWARD-SCOPE,
not a stage flip (roadmap records it; no glyph action at S2.10).

## 15. Close-out and backup requirements (S2-R18/S2-R20)

Runbook §5, in order: (1) `harness/memory/00-project-state.md` —
version 0.6.3, the new baseline (suite + per-leg CI counts at the
tag) — together with the SAME-commit refresh of the consensus-process
baseline parenthetical and the `02-lessons.md` Baseline line (the
fix-cycle rule, §13); (2) the dated session log with the release evidence (run IDs,
asset list, checksum spot check, the macOS-watch outcome); (3)
`PC_BACKUP_ALLOW_PRODUCTION=1 scripts/sandbox_backup.sh "release
v0.6.3"` (opt-in production backup; the REPO operand reconciled to
the pushed HEAD FIRST — the entry-#48 ordering lesson); (4) all six
matrices re-run (a named standing trigger of the outside-in oracle —
20/23/25/19/26/9 = 122/0); (5) the ledger sweep: all eight S2 rows
resolved-at markers verified (each landed with its fix commit per
S2-R20); #19's disposition stands recorded. The roadmap S2 glyph
flips ONLY at the S2.11 results gate's consensus, in the same commit
as its backing record (closure choreography) — NOT at S2.10.

## 16. Dependencies and execution order

The dependency DAG (arrows = must precede):

- Authorization (§17) → S2.1 pre-gate → everything else.
- S2.2 (#13/#16) — independent of each other and of S2.3–S2.5.
- S2.3 (#2+#7+#14) — independent of S2.2; MUST precede nothing else
  (but one commit with S2.2 is acceptable if the pre-gate doesn't
  object).
- S2.4 (#3) — independent; the only cross-module coupling is
  `theme.py` (also touched by S2.2's #16(b) comment fix at
  `theme.py:433` — land S2.2 before S2.4 or rebase trivially).
- S2.5 (#4 + #1's record) — independent; the QA record needs the
  environment (§17) and is a HARD BLOCKER for S2.8/S2.9 (the halt
  branch in §5.D7); S2.6 may proceed in parallel.
- S2.6 (contrast test + checksum workflow) — the contrast test
  MUST precede S2.8 (gates the tag); the checksum workflow MUST
  precede S2.8 (the bump edits the same file region — release.yml —
  so S2.6-then-S2.8 avoids a conflict).
- S2.7 (pre-tag verification) — after S2.2–S2.6, before S2.8.
- S2.8 (the bump) — LAST code commit; after S2.7 AND after the
  S2-R1 QA record has landed (the halt branch).
- S2.9 (tag + watch) — after S2.8.
- S2.10 (close-out) — after S2.9.
- S2.11 (results gate) — after S2.10; before any next-stage work.

## 17. Risks, unresolved questions, decision ownership

| # | Item | Status | Owner |
|---|---|---|---|
| 1 | Owner authorization to run the S2 pre-gate | RESOLVED 2026-12-04 — discharged by the owner's standing-directive cron brief (job 560054, the decision-#24 chain), which orders the pre-gate verbatim; the gate's iteration 1 ran the same day (record `memory/consensus-log/2026-12-04-s2-pre-gate.md`) | resolved by the owner's brief |
| 2 | The Android QA execution environment (device/emulator, API 12+) | RESOLVED AS RE-SCOPED 2026-12-05 — the owner selected the halt-branch escalation's option (b): decision #30 supersedes the mandatory pre-release device/emulator requirement with the five revised acceptance criteria (source verification + automated tests + build checks + honest residual + device QA as post-release follow-up); all five satisfied at Execution 17 (the QA record + the CI per-test evidence; the residual honestly recorded: NO device/emulator QA executed or claimed) — the on-device follow-up pass remains open post-release (ledger row #1) | resolved by the owner's disposition (decision #30); follow-up execution: the post-release QA pass |
| 3 | The flatpak host-dconf observation (does the talk-name deliver the host accent on GNOME 47+?) | OPEN OBSERVATION — the finish-args diff + build verification are the landed evidence; the host-side read is a manual QA observation, recorded if executed, disclosed if not (§6.4) | the S2 executing session |
| 4 | Release-time test count | DERIVED AT S2.7/S2.8 — stamped from the S2.7 pre-tag run's actual per-leg count (identical test set: the bump adds zero lanes), confirmed by the bump commit's own run; never estimated in prose (the Arch-M1 remediation) | the S2 executing session |
| 5 | macOS byte-blob variance recurrence at the tag | WATCHED — protocol §14; recurrence beyond one API re-run escalates | the S2 executing session → owner on escalation |
| 6 | #19 steward acceptance | AT THE GATE — this plan declares the exclusion (D2); the Ship Steward's acceptance is recorded in the gate record when the pre-gate runs | the pre-gate's Ship Steward |
| 7 | All other packet §5 questions | RESOLVED HERE — D1–D8 (contrast pairs, corpus, checksum mechanics, sequencing, #3 approach, #1 form, #7 shape, #19) | closed by this plan, subject to pre-gate judgment |

No other open design questions remain from the packet's §5 list.

## 18. Pre-gate deliverable checklist

What the three roles judge (pinned to this plan's commit SHA + the
packet + the ledger), per the S8 precedent (the pre-gate judges the
stage's PLAN):

1. Scope fidelity: every S2-gated ledger row (#1–#4, #7, #13, #14,
   #16) present with an implementation + acceptance spec (§6); #19
   dispositioned explicitly (D2); nothing outside §3's in-scope list.
2. The design decisions D1–D8: each with rationale, alternatives,
   and testable acceptance criteria.
3. The release sequence (D7) and the watch protocol (§14).
4. Traceability: the master table (§19) source→file→work→evidence.
5. Consistency with the runbook, the roadmap, the adversarial-
   consensus process, and the historical decisions (no governance
   alteration — §20).
6. The two prerequisites the packet identified: this plan (landed)
   and the owner's authorization (DISCHARGED 2026-12-04 — §17.1).

## 19. Master requirements table

Stable IDs; Status column at authoring time (afc2aad): NOT-DONE
(verified unfixed, code matches each ledgered defect) / RELEASE-ONLY
(correctly unstarted until the release commit) / DECISION (resolved
by this plan) / WATCH.

| ID | Requirement | Source | Affected files | Planned work | Verification evidence | Acceptance criteria | Dependencies | Status |
|---|---|---|---|---|---|---|---|---|
| S2-R1 | Android dynamicColor QA evidence | ledger #1 | `harness/memory/qa/` + `<date>-android-dynamiccolor.md` (new at execution) | D3: manual QA record, both toggle directions | the dated record (device/API/build-SHA/steps/screenshots) | record exists with both directions + persisted-and-honored outcome | environment (§17.2) | NOT-DONE |
| S2-R2 | Accessor allow-list test | ledger #2 | `tests/test_painter_allowlist.py` (new) | D1/§6.2: AST scanner, 6-name ban, allow-list = theme.py | new lane + synthetic-offender negative proof | lane green on fix tree; scanner flags synthetic offender | S2.1 | NOT-DONE |
| S2-R3 | Accent-probe cache + invalidation + `_restyle` wiring + legacy-leg semantics | ledger #3 | `theme.py`, `main_window.py` | D4: cache, 2 invalidation points, listener registry | probe-count, invalidation, listener, legacy lanes (7 criteria) | 1 probe per apply; set_accent/scheme-flip re-probe; flip repaints dot+tray; legacy legs specified; existing restyle lanes green unedited | S2.1 | NOT-DONE |
| S2-R4 | Flatpak dconf finish-args + UI disclosure | ledger #4 | flatpak json, `settings_dialog.py` | §6.4: `--talk-name=ca.desrt.dconf` + radio help sentence | finish-args diff; flatpak build (release linux job / local); host observation or disclosed limit | talk-name in finish-args; build green from amended manifest; UI text landed | S2.1 | NOT-DONE |
| S2-R5 | Raw-hex ban in painter runtime paths | ledger #7 | `semantic_colors.py` (new), `resources.py`, `tests/test_painter_allowlist.py` | D1: named constants + AST hex ban | zero `'#…'` in the 3 modules; constants byte-equal; planted-literal negative proof | grep zero; ban lane green; no visual change | S2-R2 (same test file) | NOT-DONE |
| S2-R6 | `load_settings` dict guard | ledger #13 | `settings.py` | §6.6: `isinstance(raw, dict)` guard | parametrized regression lanes + negative proof | `[]`/`null`/str/num/bool top levels → defaults, no raise | S2.1 | NOT-DONE |
| S2-R7 | `_hex_to_rgb` strict | ledger #14 | `md3.py` | §6.7: strip-then-lstrip + fullmatch validation | hostile-class lanes incl. misparse/negative classes now raising | all S1-closing hostile classes raise ValueError; valid forms parse; public boundary raises | S2.1; lands in the S2.3 commit with S2-R2/S2-R5 (the #14 bundling instruction) | NOT-DONE |
| S2-R8 | The two cosmetic nits | ledger #16 | `md3.py:671`, `theme.py:433` | §6.8: delete dead line; fix comment | diffs + suite green | dead line gone; comment matches the 2-tuple; no test references the dead line | S2.1 | NOT-DONE |
| S2-R9 | #19 disposition | ledger #19 | none (declaration) | D2: EXCLUDE — S2 touches zero backup-module lines; bundle rides the next module-touching gate | the S2 diff (no `scripts/` changes); row unchanged | declaration presented to the gate; steward acceptance recorded in the gate record | S2.1 | DECISION (made) |
| S2-R10 | Checksum generation + verification in workflow | runbook §2 | `release.yml` publish job | D5: guard step (13-name assert) + sorted sha256sum step | workflow diff; dry-run negatives (12-file, 14-file sets fail; residue modeled); tag run green | guard fails the job on missing/unexpected glob-matching files before release creation (duplicates undetectable post-merge — dropped, documented) | S2.1; before S2-R14 | NOT-DONE (workflow) |
| S2-R11 | Checksums in the release body | runbook §2 | `release.yml` (body_path + Checksums section) | D5: fenced 13-line section after Downloads table | body inspection at the tag; spot check | body carries exactly 13 digest lines matching released assets; ≥1 asset sha256-verified post-release | S2-R10 | NOT-DONE (release-only content) |
| S2-R12 | WCAG contrast property test | runbook §2; G1-iter3 ad-hoc | `tests/test_contrast.py` (new) | D6: 12 pairs × 200 seeds × 2 modes = 4,800 checks, ≥ 4.5:1, pure Python | new lanes on every pytest-bearing leg (5 of 7); count asserted (4,800); planted-floor negative proof (RAISED floor) | 4,800-check count asserted; ratio floor holds; diagnostics carry seed/mode/pair/hexes/ratio | S2.1; before S2-R14 | NOT-DONE |
| S2-R13 | Release-body counts + 13 filenames + v0.6.3 headline | runbook §2/§1 | `release.yml` body | D8: stale 684/678 → release-time per-leg count; 13 re-stamps; new headline | body inspection at the tag | both counts = the stamped actual; 13 filenames 0.6.3; headline present | S2-R14 (same commit) | RELEASE-ONLY |
| S2-R14 | Seven-file version bump, ONE commit | runbook §1 | the 7 files (D8 anchors) | D8: 0.6.3 + versionCode 9 + metainfo append | the extended seven-file version lane green; single-commit diff | all 7 in one commit; versionCode 9; old metainfo entries kept | S2.1–S2.7 done | RELEASE-ONLY |
| S2-R15 | 12/12 release jobs | runbook §4 | none (watch) | §13: watch the tag run | run ID + job list | 12/12 success | S2-R14, tag push | WATCH |
| S2-R16 | 13 assets uploaded | runbook §4 | none (watch) | §13: asset list vs expected set | release asset list | exactly the 13 expected names | S2-R15 | WATCH |
| S2-R17 | macOS release-watch protocol | roadmap S2 row; S1CG Steward m1 | none (protocol) | §14: lane-identify → variance-class re-run → escalate; never misattribute to PR #10 | watch record in the session log | protocol followed and recorded (or no flake occurred) | S2-R15 | WATCH |
| S2-R18 | Close-out: state, session log, backup, matrices, evidence | runbook §5 | docs only | §15: the five ordered steps | state file; session log; backup manifest entry; 122/0 matrices | all five steps executed + recorded | S2-R15/R16/R17 | RELEASE-ONLY |
| S2-R19 | PR #10 rides the release (landed-toward) | roadmap S2 row | none (merged at `3e1bde2`) | verification only: its +8 lanes in the release-time baseline | baseline arithmetic (777+9 local / 785 POSIX leg) | fix ships in v0.6.3; NO stage flip; release-watch item stands | — | LANDED, NOT GATE-ACCEPTED |
| S2-R20 | Ledger clearance before the tag | runbook §2 | `deferred-findings.md` | each fix commit marks its row resolved-at-S2 + SHA; S2.7 sweeps all 8 | ledger lane (integrity suite) green; sweep record | all eight rows resolved before tag; #19 disposition stands; no row reclassified silently | S2-R1…R8 | NOT-DONE |
| S2-R21 | Suite green + baseline growth at every stage commit | governance | none | run the full battery at each boundary + the fix-cycle doc refresh (§13) | run IDs + local outputs | 7/7 legs at each pushed head; baseline grows only by the new lanes; 0 failures; every lane-adding commit refreshes the three canonical baseline docs in the SAME commit | all stages | GREEN today; growth pending |
| S2-R22 | S2 results gate after the release | roadmap preamble | none (separate gate) | sequencing note: a SECOND gate covers S2's results before the next stage | its own record (when run) | not part of this plan's completion | S2.10 | QUEUED (not this plan) |

## 20. Governance preservation (this plan's own boundary)

This plan changes no application source, no test, no workflow, no
ledger row, no roadmap glyph, no consensus record, no decision, no
backup history. It creates one new document (this file), updates the
roadmap S2 row with a pointer to it, refreshes living state docs
(00-project-state top block, PROJECT_MEMORY playbook line), and adds
a dated session log — all documentation. Historical records stay
append-only; the ledger stays authoritative; the pre-gate's outcomes
are recorded ONLY in `memory/consensus-log/2026-12-04-s2-pre-gate.md`
(this document's header and §17.1 state the gate's run and the
authorization as FACTS, written in the same commit as the record's
closure line — recording, not pre-recording). S2 is NOT declared
ready: eight ledger rows are unfixed and both headline additions are
unimplemented (the packet §3 audit stands; statuses in §19 are
current at `afc2aad`).
