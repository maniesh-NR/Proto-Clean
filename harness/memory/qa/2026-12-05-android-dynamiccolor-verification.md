# Android dynamic-color verification record — source + automated +
build evidence for ledger row #1 (decision #30's revised criteria)

Date: 2026-12-05 (Execution 17). Record type: SOURCE-CODE
VERIFICATION + AUTOMATED VERIFICATION + BUILD VERIFICATION under the
owner-approved revised acceptance criteria recorded as decision #30
(`harness/memory/01-decisions.md`). This record supersedes NONE of the
historical D3 manual-QA-record requirement — that requirement was
superseded by the owner's decision; the manual, on-device pass remains
the recorded post-release follow-up (see §5). No physical-device or
emulator QA was executed for this record, and none is claimed.

## 1. Source-code verification (revised criterion 1)

Every path below was traced through the actual production code at the
verification commit (no behavior assumed from names or comments).

| Requirement | Verified path (file:line at this commit) | Finding |
|---|---|---|
| Dynamic-color acquisition on supported Android versions | `ui/Theme.kt:166-169` — `useDynamicColorScheme(dynamicColor, Build.VERSION.SDK_INT)` gating `dynamicDarkColorScheme(context)` / `dynamicLightColorScheme(context)` (the Material You wallpaper-derived schemes; `androidx.compose.material3`) | Acquisition goes through the Compose Material3 dynamic-scheme constructors, which read the live system `Resources`; it cannot execute off a real Android runtime — the predicate that selects it is pure and unit-tested (§2) |
| The dynamic-color preference and its default | `data/Settings.kt:148` — `AppSettings.dynamicColor: Boolean = true` (default ON); the key at `data/Settings.kt:202` — `booleanPreferencesKey("dynamic_color")` | Default is ON |
| DataStore persistence | `data/Settings.kt:279-349` — `update()` edits the preferences DataStore and writes `p[Keys.dynamicColor] = n.dynamicColor` at `:349`; the DataStore file is the process-wide singleton `proto_clean_settings` created by the `preferencesDataStore` delegate at `data/Settings.kt:18` | The toggle write path is `ui/SettingsScreen.kt:37-43` (the Switch bound to `settings.dynamicColor`, onChange `vm.updateSettings { s -> s.copy(dynamicColor = it) }`) → `AppViewModel.kt:683-685` (`viewModelScope.launch { settings.update(transform) }`) → `Settings.update`; `ProtoCleanApp.kt:27` owns the single `SettingsStore` instance |
| Reading the persisted value after application restart | `data/Settings.kt:221-255` — the `settings` Flow maps `p[Keys.dynamicColor] ?: true` at `:255`; `MainActivity.kt:39-41` collects it (`collectAsState(initial = AppSettings())`) and passes `settings.dynamicColor` to `ProtoCleanTheme` | Cold-start read: the Flow emits from the DataStore file on disk; the UI first renders with the `AppSettings()` default (dynamic ON) then recomposes when the persisted value arrives |
| Theme recomposition/application after changing the setting | `MainActivity.kt:39-41` — `collectAsState` on the `settings` Flow; a write through `update()` re-emits the mapped `AppSettings`, recomposing `ProtoCleanTheme(dynamicColor = ...)` | The recomposition mechanism is Compose state observation — runtime behavior on a live device, verified on-device at the follow-up pass; the persistence layer feeding it is what §2's tests pin |
| Behavior when dynamic colors are disabled | `ui/Theme.kt:170-172` — `darkTheme -> DarkColors; else -> LightColors` (the static pine-green Proto palette defined at `Theme.kt:20-141`) | Opt-out selects the static brand palette in both light and dark |
| Behavior on unsupported Android versions | `ui/Theme.kt:153-154` + `:166` — the predicate requires `sdkInt >= Build.VERSION_CODES.S` (31); below Android 12 the `when` falls through to the static palette even with the preference ON | Fallback confirmed at the predicate level (unit-tested, §2); the visual rendering on a live Android 11 device is the follow-up pass |
| Fallback to the intended static/brand color scheme | same `Theme.kt:170-172` branches; `DarkColors`/`LightColors` are the Proto brand palettes (`Pine`/`PineBright` primaries, `Theme.kt:20-23`) | Confirmed |
| Error handling and missing/invalid persisted settings | `data/Settings.kt:255` — `p[Keys.dynamicColor] ?: true` (absent key → default ON; this is the fresh-install state — `update()` materializes every key on any first write). "Invalid" persisted values cannot occur for this key: the DataStore preferences type system stores `dynamic_color` as a Boolean only; a physically corrupt file is handled by the DataStore corruption handler (framework-level, replace-with-default) | Missing-key fallback unit-tested (§2); type-safety argument recorded as the invalid-value answer |

## 2. Automated verification (revised criterion 2)

Infrastructure first (per the execution instruction): the Android app
has ONE test source set — JVM unit tests at
`android/app/src/test/` (JUnit 4.13.2; OkHttp + org.json +
kotlinx-coroutines-test on the test classpath), executed by
`gradle testDebugUnitTest` in CI (`ci.yml:171`). There is NO
androidTest (instrumented) source set and no emulator in CI — so the
"appropriate mechanism already present" is the JVM unit test. No new
testing framework was introduced.

What was added (all in the existing JUnit4 JVM style):

1. `android/app/src/test/java/app/protoclean/data/SettingsStoreTest.kt`
   — 5 tests, exercising the persistence layer through a new test seam
   (`SettingsStore`'s internal DataStore constructor; the production
   Context constructor and the process-wide delegate are untouched —
   same file, same DataStore name, zero production behavior change):
   - `freshInstallDefaultsToDynamicColorOn` — the default value +
     the missing-key `?: true` fallback (the fresh-install state);
   - `disablingPersistsAndIsReadBack` — enable→disable round-trip;
   - `reEnablingFromDisabledPersists` — disable→enable (both
     directions);
   - `dynamicColorSurvivesDataStoreRecreationBothDirections` — write
     OFF, fully shut the DataStore down (scope cancel + join), create
     a NEW DataStore over the SAME file, read OFF back; flip ON,
     repeat — the persistence-layer equivalent of "toggle, force-kill,
     relaunch", both directions;
   - `updatePreservesDynamicColorWhenOtherFieldsChange` — an unrelated
     field write must not disturb the preference (the toggle's actual
     write path shape).
2. `android/app/src/test/java/app/protoclean/ui/ThemeSelectionTest.kt`
   — 3 tests pinning `useDynamicColorScheme`'s truth table (extracted
   at `Theme.kt:143-154` from the previous inline `when` condition —
   a behavior-preserving extraction; the predicate is pure and makes
   no Android runtime call):
   - Android 12 (31) / 33 / 34 with the preference ON → dynamic;
   - Android 11 (30) and minSdk 26 with the preference ON → static
     Proto palette (unsupported-version fallback);
   - preference OFF on 31/34 → static Proto palette (opt-out).

Explicit limitations (recorded, not glossed): the Compose
recomposition path (`collectAsState` → `ProtoCleanTheme`), the actual
`dynamicDark/LightColorScheme` value construction, and the rendered
result are NOT JVM-testable with the existing infrastructure (they
need an Android runtime — instrumented tests or Robolectric; the
latter is a new framework, out of scope per the owner's instruction).
These remain device-QA items (§5).

Execution venue: the development sandbox has NO gradle/Android SDK
(re-verified this session: `gradle`, `adb`, `emulator`, `sdkmanager`
all absent) — the tests CANNOT execute locally. They execute in CI on
the android-compile job (`testDebugUnitTest`). CONFIRMED EXECUTION
EVIDENCE: run **47484259450** on the implementation commit `83abbc3`
(android-compile job 145562119266) — `compileDebugUnitTestKotlin`
compiled both new classes, `Task :app:testDebugUnitTest` EXECUTED
fresh (59/59 actionable tasks; not UP-TO-DATE/SKIPPED/FROM-CACHE),
BUILD SUCCESSFUL (gradle's test task fails the build on any test
failure); and run **47484789003** on `1297fd5` (job 145563802313 —
the commit that added per-test `testLogging` for exactly this
evidence-quality need) — the job log lists all **37 unit tests
PASSED BY NAME**, the 8 new lanes included:

- SettingsStoreTest: freshInstallDefaultsToDynamicColorOn,
  disablingPersistsAndIsReadBack, reEnablingFromDisabledPersists,
  dynamicColorSurvivesDataStoreRecreationBothDirections,
  updatePreservesDynamicColorWhenOtherFieldsChange — all PASSED
- ThemeSelectionTest: dynamicSchemeOnAndroid12AndNewerWhenPreferenceOn,
  belowAndroid12FallsBackToProtoPalette,
  preferenceOffFallsBackEvenOnAndroid12Plus — all PASSED

## 3. Build verification (revised criterion 3)

The available Android build checks are exactly the CI android-compile
job's steps (`ci.yml:146-176`): `gradle assembleDebug
compileReleaseSources testDebugUnitTest` on JDK 17 / gradle 8.9 —
compile of debug + release source sets, debug APK assembly, and the
JVM unit tests (which now include the tests above). CONFIRMED: the
android-compile job completed SUCCESS on BOTH this session's heads —
run 47484259450 on `83abbc3` (job 145562119266, BUILD SUCCESSFUL in
1m 3s, the debug APK artifact uploaded) and run 47484789003 on
`1297fd5` (job 145563802313, BUILD SUCCESSFUL in 58s). No other
Android build mechanism exists in this environment (no local SDK —
disclosed above; the release APK build with signing is S2.9's
release-time step, NOT performed here).

## 4. Criteria met by this record (1)-(3) + (4)

- Criterion 1 (source verification): §1 above — complete.
- Criterion 2 (automated verification): §2 — SATISFIED; the 8 new
  lanes PASSED BY NAME in CI (runs 47484259450 + 47484789003).
- Criterion 3 (build verification): §3 — SATISFIED; the android
  compile/build job green on both heads.
- Criterion 4 (honest residual): §5 below — the explicit statement.
- Criterion 5 (release acceptance): device/emulator QA is no longer a
  pre-release condition per decision #30; the release gate's
  eligibility is REPORTED (not performed) once the close-out evidence
  lands.

## 5. The residual — explicitly NOT verified (post-release follow-up)

Actual Android 12+ physical-device/emulator behavior remains
UNVERIFIED. Specifically never executed anywhere in this record's
evidence chain:

- No real device or emulator ran the app, at any API level.
- The wallpaper-derived scheme values (`dynamicDarkColorScheme` /
  `dynamicLightColorScheme` on a live Android 12+ system) were never
  constructed against real system resources.
- The on-device toggle → recomposition → visible palette change was
  never observed; nor was force-kill + relaunch on hardware (§2's
  recreation test is the persistence-layer simulation only).
- The Android 11-and-below visual fallback was never observed on
  hardware.

These items are the post-release follow-up QA pass: after the v0.6.3
release, run the D3 manual pass on an Android 12+ device (toggle
both directions, force-kill, relaunch, verify persisted + honored,
record device/API/build-SHA provenance) plus one Android 11- device
for the fallback, and record it under this directory as
`<date>-android-dynamiccolor.md` (the original D3 record shape). The
follow-up is tracked in the ledger row and the roadmap.

A successful compile and green JVM tests are NOT evidence of on-device
runtime behavior — that distinction is the point of this section.
