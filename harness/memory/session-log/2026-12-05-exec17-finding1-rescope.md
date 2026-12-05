# Session Log — 2026-12-05: Owner disposition decision #30 — Finding #1 re-scoped and resolved; the release gate eligible, no release performed (Execution 17, cron job 562909)

Cron chain 555022 → 555461 → 557615 (deleted) → 558475 (deleted) →
560054 (deleted) → 561577 (deleted) → **562909** (this session's
standing job), with the session driven by the OWNER'S DIRECT
EXECUTION INSTRUCTION ("Execution 17 — Proto-Clean: Owner-Approved
Re-scope of Finding #1 and Android Verification") answering the S2.7
halt-branch escalation of Execution 16.

## Preflight (fetch-first honored)

- `git fetch origin`: local == origin/main == `8578acc`
  (`8578accd8b70a1048f462685502bdc5526982ced`) — exactly the
  previously verified baseline, 0/0 divergence, no intervening
  changes; remote identity verified (PAT never printed).
- Working tree: 135 files showed mode-bit noise ONLY (0644→0755, a
  sandbox-recycle artifact; `git diff --stat` = 0 insertions / 0
  deletions; no reverse-direction changes; the legitimately-755
  tracked files untouched) — restored per-file with chmod 644; tree
  clean afterward.
- Mandated reading done: PROJECT_MEMORY §1-3, 00-project-state
  header, the 01-decisions tail (**next free dynamically verified:
  #29 was the last entry, so this session's disposition = #30**),
  deferred-findings (row #1 + the resolved rows), roadmap, the S2
  plan (D3/D7/D8/§13-§17), the S2.5/S2.6/S2.7 session logs, the
  owner-decision chain (#21-#24), and the Android source + test
  infrastructure.
- `python3 update_memory.py` run; dependency re-install after the
  sandbox recycle (dnslib/aioquic/segno/zxing-cpp + editable
  install).
- Baseline BEFORE any change: suite **853 passed + 13 skipped / 0
  failed** (134.57 s), integrity **20**, matrices
  **20/23/25/19/26/9 = 122/0** (serial) — the stage27 record
  reproduced exactly.

## The owner disposition (decision #30)

The owner explicitly selected the escalation's option (b) ("Option
B"). Recorded as decision #30 in `harness/memory/01-decisions.md`
(the next free number verified dynamically, not assumed): the
original mandatory pre-release Android 12+ device/emulator QA for
ledger row #1 is superseded by five revised acceptance criteria —
source-code verification; automated tests wherever the EXISTING
Android test infrastructure supports them; the available build
checks; honest residual documentation (device QA as a POST-RELEASE
follow-up); device QA no longer a release prerequisite. Recorded
explicitly: an owner action, not an inference; NOT evidence that
device QA occurred (none has); historical records preserved
unrewritten; the execution agent authorized to update row #1 + the
associated records. The carrying instruction scoped this session to
governance + verification ONLY — no bump, no tag, no release, no S2
completion, no #19 change.

## The verification work (revised criteria 1-3)

**Criterion 1 — source-code verification.** The complete production
trace recorded in
`harness/memory/qa/2026-12-05-android-dynamiccolor-verification.md`
§1 (the NEW `harness/memory/qa/` directory, per the plan's D3
naming): the toggle (`ui/SettingsScreen.kt:37-43`) →
`AppViewModel.updateSettings` (`AppViewModel.kt:683-685`) →
`SettingsStore.update` writing `p[Keys.dynamicColor]`
(`data/Settings.kt:349`, key :202, default ON `AppSettings` :148);
the read Flow `p[Keys.dynamicColor] ?: true` (:255 — the
missing-key fresh-install fallback); `MainActivity.kt:39-41`
(`collectAsState(initial = AppSettings())` →
`ProtoCleanTheme(dynamicColor = ...)`); the scheme branch
`ui/Theme.kt:166-172` — the Android-12 (`SDK_INT >= S`) gate on the
dynamic constructors, with BOTH static-Proto-palette fallbacks
(below-12 and opt-out); the process-wide `proto_clean_settings`
DataStore (the `preferencesDataStore` delegate, `Settings.kt:18`).
Invalid-value safety argued by type: the preferences DataStore
stores the key as Boolean only.

**Criterion 2 — automated tests.** Infrastructure inspected first:
ONE test source set (JVM unit tests, JUnit 4.13.2 + okhttp + org.json
+ coroutines-test), executed by `gradle testDebugUnitTest` in CI;
NO androidTest set, NO emulator — so the JVM unit test is the
appropriate existing mechanism; NO new framework introduced. Added:
- `android/app/src/test/java/app/protoclean/data/SettingsStoreTest.kt`
  — 5 lanes through the NEW test seam (the `SettingsStore` internal
  DataStore constructor; the production Context constructor, the
  delegate and the file name unchanged — zero production behavior
  change): fresh-install default + missing-key fallback; disable
  round-trip; re-enable; **DataStore recreation both directions**
  (write OFF → scope cancel+join → a NEW DataStore over the SAME
  file → read OFF back; flip ON → repeat — the persistence-layer
  force-kill+relaunch simulation); update preserves the preference
  when other fields change.
- `android/app/src/test/java/app/protoclean/ui/ThemeSelectionTest.kt`
  — 3 lanes pinning the truth table of `useDynamicColorScheme`
  (extracted at `Theme.kt:143-154` from the previous inline `when`
  condition — behavior-preserving; `Build.VERSION_CODES.S` is a
  compile-time constant so the predicate makes no Android runtime
  call): 31/33/34+ON → dynamic; 30 and minSdk-26+ON → static; OFF on
  31/34 → static.

**Criterion 3 — build verification.** The CI android-compile job
(`ci.yml:146-176`): `gradle assembleDebug compileReleaseSources
testDebugUnitTest` (JDK 17 / gradle 8.9) — green on both heads.

**Honest scoping throughout:** local execution of the Kotlin tests
IMPOSSIBLE (gradle/adb/emulator/sdkmanager all ABSENT in the
sandbox, re-verified) — CI is the execution vehicle; the Compose
recomposition path, the `dynamic*ColorScheme` construction and the
rendered result are NOT JVM-testable with the existing
infrastructure and stay device-QA items (QA record §5). Compile is
not runtime behavior.

## Evidence legibility incident (disclosed, then closed)

Run 47484259450 on `83abbc3` proved the tests compiled and the test
task EXECUTED fresh (59/59 actionable tasks; not
UP-TO-DATE/SKIPPED/FROM-CACHE) with BUILD SUCCESSFUL — but gradle's
DEFAULT logging prints no per-test lines, so the log could not show
WHICH tests ran (the aggregate-green-is-not-proof lesson class).
Closed by the evidence-legibility commit `1297fd5`: the standard
`tasks.withType<Test> { testLogging { events("passed", "skipped",
"failed") } }` block added to `app/build.gradle.kts` (additive
config; the versionCode/versionName lines untouched — the S2.8 bump
region; zero behavior change). Run 47484789003 on `1297fd5` then
delivered the per-test evidence.

## CI verification (both heads, API + job-list + logs)

- Run **47484259450** on `83abbc3` (the decision-#30 + implementation
  + tests + QA-record commit): completed SUCCESS, **7/7 jobs**
  (145562119266 Android compile / 145562119461 macOS 3.12 /
  145562119483 3.8-PySide6 / 145562119514 ubuntu 3.12 /
  145562119518 3.8-PySide2 / 145562119531 windows 3.12 /
  145562119533 wheel).
- Run **47484789003** on `1297fd5` (the testLogging commit):
  completed SUCCESS, **7/7 jobs** (145563802313 Android compile /
  145563802558 wheel / 145563802598 macOS / 145563802610 3.8-PySide2
  / 145563802641 windows / 145563802696 ubuntu / 145563802724
  3.8-PySide6); no macOS variance flake either run.
- **Per-test unit evidence** (job 145563802313's log): **37/37 unit
  tests PASSED BY NAME** — the 8 new lanes
  (`SettingsStoreTest` ×5 incl.
  `dynamicColorSurvivesDataStoreRecreationBothDirections`;
  `ThemeSelectionTest` ×3) plus the 29 pre-existing lanes.
- **Per-leg Python counts** (job logs): ubuntu 865+1 / macOS 865+1 /
  windows 708+158 / 3.8-PySide6 865+1 / 3.8-PySide2 865+1 —
  **865+1 × 4 POSIX / 708+158 windows**, identical to the S2.6/S2.7
  heads (zero Python lanes added; both commits Android/docs-only).
- Local battery post-change: 853+13 / 20 / 122-0 — identical to the
  pre-change baseline.

## The ledger disposition

Row #1 RESOLVED under the revised criteria (the full evidence text
in the row): decision-#30 reference; per-criterion evidence (the QA
record §1 trace; the 8 CI-executed lanes with per-test evidence; the
build checks; the verbatim residual); the release gate ELIGIBLE for
S2.8/S2.9 — and the explicit statement that device QA remains
OUTSTANDING as a post-release follow-up (the original D3 manual-pass
shape, `<date>-android-dynamiccolor.md` under `harness/memory/qa/`,
plus one Android 11- device). The #19 disposition, the backup
surface and all other rows untouched.

## Prohibitions honored (the instruction's §8 list)

No version bump (all seven version files still 0.6.2; the version
lane green). No `v0.6.3` tag. No release or assets. No S2.8/S2.9
execution. No S2 completion marking (the roadmap glyph stays ☐ until
the S2.11 results gate). No unrelated-finding changes; #19
untouched. No integrity-check or release-safeguard weakening (the
testLogging block is additive evidence config; the checksum guard,
the contrast battery and every existing test untouched). No history
rewrite. No claim that physical-device QA occurred — the residual
documented verbatim instead.

## Session end

00-project-state header + PROJECT_MEMORY (§2 S2 item + §3 CI bullet)
+ this log landed with the close commit; the roadmap S2 bullet + the
plan's D7 halt-branch addendum + the §17.2 risk row updated (dated,
additive). Cleanroom reconciled FIRST, then the backup push
(manifest entry in the backups chain). The replacement cron job
created with the brief updated to this outcome AFTER the backup push
(manifest entry #56, backup commit 849960a, the cleanroom reconciled
to 357567b first): **job 563281** (created 2026-12-05, same
schedule '0 0 20 * * ?' UTC, priority 10; the brief carries the
release-eligible state + S2.8/S2.9/S2.10/S2.11 as the next mandated
work + the Exec-17 environment lessons incl. the per-test
testLogging evidence pattern); 562909 deleted AFTER the replacement
existed, per the chain discipline. Chain: 555022 → 555461 → 557615
→ 558475 → 560054 → 561577 → 562909 → **563281**.

**NEXT (the next session's first work):** S2.8 — the seven-file
version bump in ONE commit per the amended plan's D8 (counts stamped
from the S2.7 pre-tag run 47419751790's actual per-leg counts:
865+1 × 4 POSIX / 708+158 windows; the bump adds zero lanes) →
S2.9 the tag + release watch → S2.10 close-out → S2.11 the S2
results gate. The post-release device-QA follow-up stays open
(ledger row #1).
