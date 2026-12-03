# S2 Pre-Gate Packet — v0.6.3 Readiness (PREPARATION, not a gate record)

Landed: 2026-12-03 (the S2-readiness session, docs-only, on main
`dbc6c1e41ac1956adf0fa2da7b79c478dcc136ee`).

**What this is:** the readiness input for S2 — the traceable
per-requirement checklist, the pre-gate requirements audit, the
current-state evidence, and the missing prerequisites.

**What this is NOT:** a gate record. No S2 adversarial pre-gate has
run (no `Stage: S2` record exists in `memory/consensus-log/` —
verified 2026-12-03: 11 records, all declaring S1 or S8). No gate
outcome is pre-recorded here, and none may be (the no-pre-recording
rule). This packet does not mark S2 ready; several requirements are
unimplemented (see §3).

**Evidence tags:** [API] verified via the GitHub API this session ·
[LOC] executed in this sandbox at `dbc6c1e` · [DOC] read from the
named repository document · [CODE] read at the named file:line on
main `dbc6c1e`.

## 1. Governance chain to S2 — predecessor gates all closed

- **S1 CLOSED** (2026-11-25, S1-closing gate, CONSENSUS REACHED;
  record `memory/consensus-log/2026-11-25-S1-closing-gate.md`):
  Material You deliverable closed; residuals ledgered — #1–#4 + #7
  → S2, #5 → S5, #13–#16 → S2/S5 (individually #13/#14/#16 → S2,
  #15 → S5).
- **S8 CLOSED** (2026-12-03, STAGE-6 closing gate, CONSENSUS REACHED,
  decision #29; record `memory/consensus-log/2026-12-03-s8-stage6.md`):
  the harness port chain 3a→6 complete. Decision #18's schedule —
  "the port lands BEFORE S2's stage gate" and "S8's own gate before
  S2's stage gate" — is SATISFIED. The six matrices remain the
  standing outside-in oracle (rot-risk + trigger + owner named in the
  STAGE-6 record).
- **Decision #22's chain** (S8-PG1-iter3 → the port + its own gate →
  S2) is complete. The next gate in the sequence is **S2's
  adversarial pre-gate** (roadmap: "required before work starts —
  none has run yet"; verified still true).

**NOT satisfied — the two prerequisites this packet identifies:**

1. **Authorization.** No recorded owner disposition orders the S2
   pre-gate to run. Every prior gate was owner-initiated or executed
   under a recorded disposition: G1 (directed by the owner
   2026-11-13), S8-PG1 (decision #20b's plan), S8-PG1-iter3
   (decision #22), iter4 (decision #23), the port + STAGE-6
   (decision #24's amended plan), the S1-closing gate (decisions
   #21/#22). Decision #29's tail records "NEXT: S2 … whose
   adversarial pre-gate has not run" — a status statement, not an
   order. Until the owner orders the pre-gate (or an execution brief
   carries that authorization), the gate must not be launched.
2. **The gate's judge-able deliverable.** The S8 precedent: pre-gate
   deliverables (the decision-#20b evaluation + the execution plan)
   landed BEFORE the gate judged them. The S2 analog — a consolidated
   **S2 execution plan** (per-finding clearing designs, checksum +
   contrast-test design, release sequence, release-watch protocol,
   the #19 bundle decision) — does not exist; the S2 scope is
   currently distributed across the roadmap S2 row, runbook §1–§5,
   and the ledger. This packet is the readiness input for authoring
   that plan, not the plan itself.

## 2. The S2 scope — authoritative derivation

The ledger (`memory/deferred-findings.md`) is AUTHORITATIVE for the
S2-gated finding set (runbook §2's own warning; G1-iter3 Steward
major #2 — transcribed lists drift). The complete set, derived from
the ledger's "Gate before" column on 2026-12-03:

**Ledger rows gated at S2 / the v0.6.3 tag:** #1, #2, #3, #4, #7,
#13, #14, #16 — eight rows. **Conditional:** #19 ("bundled by S2 if
it lands first" — S2's gate is the next gate after the STAGE-6
closure; whether S2 "lands first" over a module-touching gate is a
declaration the S2 plan must make). **Not S2:** #5, #15 (S5), #6
(standing), #8, #17, #18 (S6), #9 (port half discharged by S8's
closure; review half rides S6), #10 (next record-format change),
#11/#12 (resolved).

**Runbook §2 headline additions** (G1-iter3 Steward major #3, echoed
by RT finding #3 — "neither exists yet"): SHA-256 asset checksums;
the WCAG contrast property test; the release-body count/filename
refresh. **Runbook §1:** the seven-file version bump in ONE commit.
**Runbook §4–§5:** 12/12 release jobs, 13 assets, close-out (state,
session log, production backup, six matrices re-run). **Roadmap S2
row:** the macOS-leg release-watch; PR #10 rides the release (landed
toward scope, not a stage flip).

## 3. Readiness checklist (traceable, audited at `dbc6c1e`)

Statuses: DONE / LANDED-TOWARD (implemented, not gate-accepted) /
NOT-DONE / RELEASE-ONLY (correctly unstarted until the release
commit) / DECISION (a declaration the plan/gate must make).

| # | Requirement (source) | Status at `dbc6c1e` | Evidence | Acceptance criteria |
|---|---|---|---|---|
| 1 | Android `dynamicColor` DataStore persistence QA (ledger #1) | NOT-DONE | [CODE] key `dynamic_color` at `android/app/src/main/java/app/protoclean/data/Settings.kt:189,242`; toggle honored at `MainActivity.kt:41`, `Theme.kt:145-153`; NO instrumented test (no androidTest source set; only unit tests exist) and NO documented manual QA pass | Instrumented/emulator test OR a documented manual QA pass: toggle in Settings, force-kill, relaunch, verify persisted + honored |
| 2 | Accessor allow-list test (ledger #2) | NOT-DONE | [CODE] no test allow-lists which modules may import `DARK_SCHEME`/`STATE_COLORS`/`QSS` (test_material_you/test_theme/test_md3 carry no such lane) | A test allow-listing the modules permitted to import the always-brand constants; runs in CI; fails on a new offender |
| 3 | Accent-probe caching + legacy-leg spec + `_restyle` wiring (ledger #3) | NOT-DONE (both halves) | [CODE] `theme.py:243-251` `_resolve_seed("system")` → `system_accent_color()` on EVERY apply (docstring documents re-probe-each-time; worst case ~7 s GUI-thread freeze per the S1-closing amendment); `theme.py:424-430` `_on_scheme_changed` → `apply_theme` only — `MainWindow._restyle` (`main_window.py:480-498`, called at :499/:549 paths) NOT wired into the system light/dark-flip path (G1-iter4 A-m9) | Cache + `colorSchemeChanged` invalidation (or worker-thread probe + signal re-apply); legacy legs (Qt < 6.5): cache simply not invalidated at runtime — the SPECIFIED semantics; tray/status-dot repaint on the flip; tests |
| 4 | Flatpak dconf access (ledger #4) | NOT-DONE | [CODE] `packaging/flatpak/app.protoclean.ProtoClean.json` finish-args carry NO `--talk-name=ca.desrt.dconf` (or portal); no settings-UI limitation text | Verified finish-args fix (Flatpak build) OR the limitation documented in the settings UI |
| 5 | Raw-hex ban in painter runtime paths (ledger #7) | NOT-DONE | [CODE] `resources.py:36` `#ffffff`; `:67` fallback `#262a33`/`#dfe3ea`; `:72-76` `#22c55e`/`#f59e0b`/`#ef4444`; `:1189` `bolt_icon` default `#f59e0b`. `tray.py` and `main_window.py` currently carry ZERO raw hex | The #2 test extended to ban raw hex in the three painter modules' runtime paths (or the CI-only Qt-gated Tray test). NOTE for the plan: the load-bar colors are semantic traffic-light constants, not scheme colors — accessor-ize vs. explicit allow-list is a design decision |
| 6 | `load_settings()` dict-type guard (ledger #13) | NOT-DONE | [CODE] `settings.py:497-513` — `raw = json.loads(...)` then `raw.get(...)`; the except catches only `JSONDecodeError, OSError`; a `[]`/`null` top level raises `AttributeError` through `apply_saved_theme` to failed startup | `isinstance(raw, dict)` guard (or broadened except) + regression test alongside `test_corrupt_file_falls_back_to_defaults` |
| 7 | `_hex_to_rgb` hardening (ledger #14) | NOT-DONE | [CODE] `ui/md3.py:255-256` — `lstrip("#")` runs BEFORE `strip()`; no strict validation. NOT production-reachable (entry points normalize first) | strip-then-lstrip + strict validation at the public API boundary (`scheme_from_seed`/`md3_qss`); tests for the hostile-input classes |
| 8 | Cosmetic nits (ledger #16) | NOT-DONE | [CODE] `ui/md3.py:671` dead `color: on_surface_variant` superseded by `:673` under the QSS cascade; `ui/theme.py:433` comment says "(dot color, text color, label)" vs the actual 2-tuple | Dead declaration deleted; comment corrected |
| 9 | backup_core minor bundle (ledger #19) | DECISION + NOT-DONE | [CODE spot-check] no memoization on `_identity_inode_set` (`scripts/backup_core.py:368`). The bundle: judge-target `CoreError` exit-1 traceback; `append_manifest` seq bricking; union scrub dict-key collision + dead `note` assignment; `::` substring over-refusal + message token; the 4×-per-run inode-set recompute | The S2 plan DECLARES whether #19 bundles (S2 lands before any other module-touching gate only if S2 itself touches the module — otherwise the bundle rides the next module touch) |
| 10 | SHA-256 asset checksums (runbook §2; G1-iter3 RT #3 / Steward M3) | NOT-DONE | [CODE] `.github/workflows/release.yml` contains ZERO sha256/checksum references (grep: 0 matches); the publish job (`:536+`) has no checksum step; the release body has no Checksums section | Checksum generation in the publish job over ALL 13 assets + a Checksums section in the release body. The 13-asset list is enumerable from the v0.6.2 release (API-verified 2026-12-03): 4 windows (win7-x64/x86 portable, win-x64 portable/setup) + 2 macos zips + 5 linux (3 debs + portable tar.gz + flatpak) + 2 android APKs |
| 11 | WCAG contrast property test (runbook §2) | NOT-DONE | [CODE] no contrast test anywhere in `tests/`; the only mention is the `ui/md3.py:365` docstring forward-reference to "the seed-corpus contrast property test" (added at the G1-iter3 fix cycle `7e54aa1` — it cites the ad-hoc run) | Seed-corpus test asserting ≥ 4.5:1 on the fixed CONTENT tone pairs (on_X/X, containers, surfaces — decorative pairs like outline-vs-surface excluded BY DESIGN) across ~200 seeds, BOTH modes; gates the tag. Design anchor: the G1-iter3 ad-hoc — 4,000 checks, worst 6.42:1 (record `memory/consensus-log/2026-11-13-S1-material-you-gate-iter3.md`; decision #13) — a regression gate, NOT a redesign. (Arithmetic hint, an inference not a spec: 200 seeds × 2 modes × ~10 pairs ≈ the ad-hoc's 4,000 checks) [erratum 2026-12-04, the S2 pre-gate's S-m6: a tone-ORDERING contrast lane DOES exist at `tests/test_md3.py:112-121` (`test_scheme_primary_vs_on_primary_contrast`, one seed, both modes — not a WCAG ≥ 4.5:1 seed-corpus gate); the substantive absence claim stands] |
| 12 | Release-body counts + download-table filenames (runbook §2) | NOT-DONE (release-only content) | [CODE] `release.yml:633` "684 tests passing", `:684` "678 automated tests" — stale (current: 777+9 local / 785 per POSIX CI leg); 13 hardcoded `0.6.2` filenames in the body's download table | Counts updated to the release-time baseline; the 13 filenames re-stamped for 0.6.3 |
| 13 | Version bump 0.6.2 → 0.6.3, seven files ONE commit (runbook §1) | RELEASE-ONLY (correctly unstarted) | [CODE] all at 0.6.2 today: `pyproject.toml:7`, `proto_clean/__init__.py:11`, `android/app/build.gradle.kts:14-15` (versionCode 8 → 9 AND versionName), `packaging/macos/Info.plist:10`, `packaging/windows/installer.iss:6`, the flatpak metainfo (APPEND a `<release>`), `release.yml:12` env.VERSION — the `test_version_strings_agree` lane holds them in agreement outside a bump | All seven move in the same commit at the release; versionCode increments; metainfo entry appended (old ones kept) |
| 14 | macOS-latest 3.12 leg release-watch (roadmap S2 row; S1-closing Steward m1) | STANDING (watch item) | [DOC/ROADMAP] the byte-blob runner-variance class (`eb459b1` / run 44536786320 — sole failing leg, recovered next push; also 46740714008, 46593142995) is SEPARATE from the fixed server-side arrival-order race | At the tag: if that leg flakes on a byte-blob lane, attribute per the variance class (re-run/verify) — do not misattribute to the PR #10 fix; PR #10's own evidence is three 7/7 head runs incl. macOS ×3 at 785+1 |
| 15 | Bonding fix rides the release (roadmap S2 row — PR #10, LANDED-TOWARD) | LANDED, NOT GATE-ACCEPTED | [API] merged at `3e1bde2` (head `e821dff`, 2026-12-03T09:46:06Z, exactly 3 files, +368/−21); [CODE] the arrival-order contract suite at `tests/test_bondserver.py:298-486` + the reversed-arrival e2e at `tests/test_bond_desktop.py:258` + the untouched two-adapter lane `:234` — all on main | The fix ships with v0.6.3; its regression lanes are part of the release-time baseline; NOT a stage flip (roadmap records it as landed toward scope) |
| 16 | Full-suite green + baseline growth (roadmap/governance) | GREEN today; growth pending | [LOC] 777 passed + 9 skipped, 0 failed at `dbc6c1e` (135 s, local-branch main); [API] CI 785+1 ×4 POSIX legs / 628+158 windows | Every findings fix adds its regression lane to the baseline; the contrast + allow-list tests join the suite; CI stays 7/7 at each stage commit |
| 17 | Release execution evidence (runbook §3–§5) | RELEASE-ONLY | [DOC] runbook §3 tag push triggers release.yml; §4 12/12 jobs (4 lantern-box + linux + windows-modern + 2 windows-legacy + 2 macos + android + publish — job layout verified in the workflow [CODE]); §5 close-out: state version+baseline, session log, OPT-IN production backup, six matrices re-run | 12/12 jobs, 13 assets uploaded, close-out steps executed, matrices 122/0 |

## 4. The S2 pre-gate — requirements audit (from `process/adversarial-consensus.md`; nothing invented here)

1. **Roles:** Red Team (attacker, biases BLOCK) · Devil's Architect
   (critic, BLOCK) · Ship Steward (quality, BLOCK) — launched in
   parallel with NO shared context; independence enforced (agents
   must not see each other's verdicts before publishing).
2. **Verdict format (structured, required):**
   `VERDICT: PROCEED | PROCEED-WITH-FINDINGS | BLOCK` plus
   CRITICAL (must-fix before proceeding) / MAJOR (must-fix in-stage
   or explicitly deferred w/ reason) / MINOR (fix-or-file) lists.
3. **Classification:** criticals block; majors must be fixed in-stage
   or deferred with an explicit recorded reason a steward accepts;
   minors are fix-or-file (the ledger is the file).
4. **Consensus:** ALL THREE independently PROCEED or
   PROCEED-WITH-FINDINGS after findings are addressed. ONE BLOCK =
   no consensus = the stage does not proceed; fix and re-run.
5. **Iteration cap: 2.** No consensus after the second iteration →
   the stage halts and escalates to the owner with both iterations'
   records; every re-run counts against the cap and is recorded.
   Owner-side escalation rule (two consecutive cap-exhaustions
   concentrated in one subsystem → split default). Nine total
   cap-exhaustions occurred across S1 + the S8 pre-gates — the
   re-gate ladder is a documented anti-pattern.
6. **Record-before-fix cycle** (G1-iter6-i2, A-m4): the iteration-1
   record lands in its OWN commit BEFORE the fix cycle starts.
7. **Record format** (machine-enforced by
   `tests/test_harness_integrity.py`, 18 lanes): a `Stage: S2`
   declaration line (REQUIRED for records dated ≥ 2026-11-16; exact
   stage-id match — S20 does not back S2); exactly ONE line-anchored
   `FINAL OUTCOME: …` closure line as the record's LAST non-empty
   line; effective date = max(filename, `Date:` header); multi-
   iteration records carry only the LATEST outcome; no record = gate
   didn't happen.
8. **Closure choreography** (one commit, this order): verdicts
   recorded → FINAL OUTCOME line → roadmap glyph flip in the SAME
   commit as the backing record → state + session log → push →
   event backup. No pre-recording outcomes anywhere.
9. **Scope of review per gate:** the stage's diff/plan vs stated
   intent; regression risk against the current baseline (**777+9
   local / 785 per POSIX CI leg** — the three-way-agreed number) and
   the CI matrix; work done so far (drift/debt/rot); the roadmap.
10. **What the S2 pre-gate judges** (by the S8 precedent — the gate
    judges the stage's PLAN before work starts): the S2 execution
    plan's deliverable set vs this packet's checklist; the per-row
    clearing designs; the checksum + contrast-test designs; the
    release sequence and watch protocol; the #19 declaration — all
    pinned to reviewed commit SHAs. A SECOND gate then covers S2's
    RESULTS before the next stage proceeds.

## 5. Open design questions for the S2 execution plan (not exhaustive — the plan owns them)

- #7 scope shape: accessor-ize the semantic load-bar colors vs. an
  explicit allow-list of traffic-light constants (the original
  tray-bug class was THEME colors not following the scheme).
- #19: does S2 touch `scripts/backup_core.py`? If not, the plan
  should DECLARE that the bundle rides the next module-touching gate
  (with the steward's acceptance recorded).
- #1 form: instrumented test vs. documented manual QA (emulator
  availability in CI is the constraint; the Android job today is a
  compile check only).
- #3 approach: cache + `colorSchemeChanged` invalidation vs.
  worker-thread probe + signal (the legacy-leg semantics are already
  specified either way); how `_restyle` wires into the third path.
- Checksum mechanics: generation step placement in the publish job;
  coverage proof for all 13 assets (a count assert, not a hope).
- Contrast-test shape: the exact fixed CONTENT pair list; seed
  corpus derivation (deterministic — the ad-hoc's 4,000 checks imply
  ~10 pairs × 200 seeds × 2 modes); pure-Python (no Qt) so every CI
  leg runs it.
- Sequencing inside S2: findings first, then release mechanics; the
  version-bump commit is LAST (runbook §1–§3); where the pre-gate
  sits (before ANY S2 work starts, per the roadmap).
- Release-watch protocol at the tag: the macOS byte-blob variance
  class's re-run/verify procedure.

## 6. Current-state evidence (all verified 2026-12-03, this session)

- **Branch/HEAD:** `main` at `dbc6c1e41ac1956adf0fa2da7b79c478dcc136ee`,
  local == origin (fetched), working tree CLEAN, local-branch main
  checkout (the entrypoint-lane requirement). No commits after
  `dbc6c1e` (it is the PR #10 records-sync docs commit).
- **PR #10:** merged — `merged: true`, `merged_at`
  2026-12-03T09:46:06Z, merge commit `3e1bde2` (parents `0dfc43ef` +
  head `e821dff`), exactly 3 files, +368/−21 [API].
- **CI on main:** run `47083929898` (`dbc6c1e`, push) — 7/7 jobs
  success, job list verified [API]; run `47079311252` (`3e1bde2`) —
  7/7 [API, prior session + record]. Prior PR-head runs
  47065015819 / 47066126281 / 47066889928 all 7/7.
- **Local battery at `dbc6c1e`:** full suite `python -m pytest tests/
  -q -p no:asyncio` → **777 passed + 9 skipped, 0 failed** (135 s)
  [LOC]; integrity standalone → **18 passed** [LOC]; all six
  matrices `verify_backup_v5…v10` → **20/23/25/19/26/9 = 122/0**
  [LOC]. Matches the recorded baseline exactly — no drift.
- **Version state:** every version file at 0.6.2
  (`test_version_strings_agree` green); versionCode 8; latest
  release v0.6.2 (published 2026-11-06) with exactly 13 assets
  [API].
- **Gate-record state:** 11 consensus records, all declaring S1 or
  S8; NO `Stage: S2` record; roadmap S2 glyph ☐ (queued) — truthful.
- **Checksums/contrast:** zero checksum references in release.yml;
  no contrast test in the suite [CODE].

## 7. Boundary held by the session that landed this packet

No release, no tag, no version change (v0.6.2 stands), no publish,
no roadmap glyph change, no S2-complete claim, no deferred finding
closed, no source code touched (docs-only), no governance record
modified. Historical records preserved append-only.
