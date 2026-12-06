# Execution 21 — zxing-cpp compatibility fix + v0.6.3 tag replacement + release (2026-12-06)

**Execution:** 21 (owner-authorized Option A remediation of the failed v0.6.3 release)
**Authorization:** the owner's Execution 21 chat instruction (Option A, per the options recorded in the stage29 log and validated by Execution 20A) — apply `zxing-cpp>=2.1,<3.2` to `requirements.txt` + `pyproject.toml` only, validate, commit to `main`, replace the `v0.6.3` tag at the validated remediation commit, push, let the tag-push release workflow run, verify the release. NOT authorized: manual release publication, manual asset upload, bypassing failed checks, S2.10/S2.11.

## 1. Preflight (all green — no discrepancy)

| Check | Expected | Verified |
|---|---|---|
| Repository identity | maniesh-NR/Proto-Clean | confirmed (credential masked) |
| `main` HEAD | `a1af7cbb…` | confirmed; local == origin/main; working tree clean |
| `v0.6.3` tag (local + remote) | `d18b8fb07e2378a9d6008921afa028582d2cbdf6` | confirmed (lightweight tag, object type commit) via `rev-parse` + `ls-remote` |
| Failed release run | `47526997265` | confirmed: Release, event push, head_branch v0.6.3, head `d18b8fb`, completed/failure, path `.github/workflows/release.yml` |
| Releases | latest v0.6.2 (13 assets); NO v0.6.3 | confirmed via API (`releases/tags/v0.6.3` → 404) |
| Dependency files | `requirements.txt` `zxing-cpp>=2.1` (line 8); `pyproject.toml` `"zxing-cpp>=2.1",` (line 20); Windows legacy pin `==2.2.0`; macOS Catalina omission (no zxing line); Flatpak non-vendoring; CI (7 jobs) + release (12 jobs) workflows | all read and verified — matches the Execution 20A environment matrix in full |
| Governance records | Exec-20 + Exec-20A reports intact; decisions end at #30; session logs through stage29 | confirmed (`exec20-owner-review-v0.6.3-release-failure.md` 27,612 B; `exec20a-dependency-compatibility-review.md` 28,827 B) |
| Baseline CI on `main` | — | run 47564178190 on `a1af7cb` completed/success |

## 2. The remediation (exactly the authorized two lines)

Commit **`9b9b9ad142df8c8451cefb58ec73d43b2b02e62e`** on `main` — "fix: cap zxing-cpp below 3.2 for Python compatibility" — 2 files changed, 2 insertions(+), 2 deletions(-):

```diff
--- a/requirements.txt
+++ b/requirements.txt
-zxing-cpp>=2.1
+zxing-cpp>=2.1,<3.2
--- a/pyproject.toml
+++ b/pyproject.toml
-    "zxing-cpp>=2.1",
+    "zxing-cpp>=2.1,<3.2",
```

Preserved verbatim (verified in the diff and post-commit static checks): `requires-python = ">=3.8"`; `packaging/windows/requirements-legacy.txt` `zxing-cpp==2.2.0`; the macOS Catalina omission (`packaging/macos/requirements-legacy.txt` carries no zxing line; the workflow still `cp`s it over `requirements.txt` for that leg); the Flatpak vendor set (no zxing-cpp); no workflow, application-code, lockfile, or governance change in the commit. Pushed: `a1af7cb..9b9b9ad main -> main`; remote HEAD verified = `9b9b9ad…`; working tree clean.

## 3. Compatibility validation (reproduces Execution 20A; zero contradiction)

Live pip 26.3 `pip download` matrix (isolated, /tmp only) + fresh PyPI metadata (2026-12-06T07:31Z — no 3.1.2/3.2.2 exists; latest still 3.2.1; requires-python: 2.2.0 `>=3.6`, 3.1.1 `>=3.9`, 3.2.x `>=3.10`; 3.2.x publish ZERO cp310/cp38 wheels):

| Experiment | Target | Result |
|---|---|---|
| X1/X2 | cp310 manylinux (Linux release container), capped, wheels-only AND sdist-allowed | `zxing_cpp-3.1.1-cp310-cp310-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` — wheel preferred, NO source build attempted |
| X3 | cp310 manylinux, UNPINNED (old declaration) | `zxing_cpp-3.2.1.tar.gz` sdist — the release failure reproduced live |
| X4 | FULL modified `requirements.txt` + pyinstaller, cp310 manylinux, wheels-only | every dependency resolves to a wheel (PySide6 6.9.3, pillow, aioquic, pyinstaller, … incl. zxing-cpp 3.1.1) — the container pip line needs no compiler |
| X5 | cp312 win_amd64 (Windows modern) | 3.1.1 `cp312-abi3-win_amd64` wheel |
| X6 | cp312 macosx_11_0_arm64 (macOS modern) | 3.1.1 `cp312-abi3-macosx_11_0_arm64` wheel |
| X7 | cp313 macosx_11_0_arm64 (macOS modern, py3.13) | 3.1.1 wheel (abi3 forward-compat) |
| X8 | cp312 manylinux (CI test/wheel legs) | 3.1.1 `cp312-abi3-manylinux` wheel |
| X9/X10 | cp38 win_amd64, capped general declaration | sdist-allowed → 2.3.0 sdist; wheels-only → 2.2.0 cp38 wheel — **Python 3.8 is NOT forced to 3.1.1** (3.1.1's `requires-python >=3.9` excludes 3.8); resolution semantics identical to the pre-change unpinned behavior |
| X11a/b | cp38 win32 + win_amd64, the UNCHANGED legacy pin `==2.2.0` | 2.2.0 cp38 wheels on both Windows legacy arches |

Real-install proof: `pip install -e ".[dev]"` on the modified pyproject resolved **zxing-cpp 3.1.1** (the unpinned declaration would have taken 3.2.1). The cap excludes every 3.2.x release (both the cp310-wheel drop and the #1205 regression); no environment changed its dependency strategy.

## 4. Functional and regression tests (zxing-cpp 3.1.1, segno 1.6.6, pillow 11.3.0, Python 3.12.16)

- `pytest tests/test_interop.py::TestQrInterop -v` → **6/6 PASSED** (5 profile round-trips: Shadowsocks/Hysteria2/Vmess/Tuic/Warp + the chain-URL round-trip — the app's real `make_qr`/`decode_qr_file` path).
- QR functional/regression battery (the app's exact `decode_qr_image` = `zxingcpp.read_barcodes` default options) → **9/9 PASS**: share-link + 324-char long-payload round-trips exact; pure-noise image → 0 barcodes no exception; low-res blurred QR → 0 barcodes no exception; finder-damaged QR + damaged 1D-stripe (PDF417-candidate) images → 0 barcodes no exception (**the 3.2.1 regression #1205 class does not reproduce on 3.1.1**); malformed PNG → clean `UnidentifiedImageError` at the PIL boundary; blank image → 0 barcodes; zxing-cpp absent → clean `ProtocolError("QR decoding needs zxing-cpp …")`; segno absent → clean `ProtocolError("QR generation needs segno …")` (optional-dependency behavior intact).
- Full suite: `QT_QPA_PLATFORM=offscreen python -m pytest tests/ -q` → **853 passed, 13 skipped, 0 failed, 134.91 s** — identical to the recorded baseline (zero new lanes, zero failures).
- Repository integrity: `pytest tests/test_harness_integrity.py -q` → **20/20 passed**; both version lanes by name green (`test_version_strings_agree`, `test_release_side_version_strings_agree`).

## 5. Main CI on the remediation commit (before retagging)

Run **47623837172** on `9b9b9ad` (push event) — **completed/SUCCESS, 7/7 jobs, no skips**:

| Job | ID | Result | zxing-cpp log evidence | Per-leg count |
|---|---|---|---|---|
| Test (ubuntu-latest, 3.12) | 146000699466 | success | `Collecting zxing-cpp<3.2,>=2.1` → 3.1.1 cp312-abi3 manylinux wheel | 865 passed, 1 skipped |
| Test (windows-latest, 3.12) | 146000699475 | success | → 3.1.1 cp312-abi3 win_amd64 wheel | 708 passed, 158 skipped |
| Test (macos-latest, 3.12) | 146000699459 | success | → 3.1.1 cp312-abi3 macosx_11_0_arm64 wheel | 865 passed, 1 skipped |
| Test legacy (3.8, PySide6-6.2) | 146000699470 | success | `Collecting zxing-cpp==2.2.0` (legacy pin) → 2.2.0 cp38 wheel | 865 passed, 1 skipped |
| Test legacy (3.8, PySide2-Qt5) | 146000699550 | success | → 2.2.0 cp38 wheel | 865 passed, 1 skipped |
| Build wheel | 146000699489 | success | smoke install pulled 3.1.1 wheel | — |
| Android compile check | 146000699255 | success | n/a (no Python deps) | 37 unit lanes per prior runs |

Per-leg counts identical to the S2.8/S2.9 heads (865+1 × 4 POSIX / 708+158 windows) — the cap adds zero lanes; the QR interop lanes ran green against 3.1.1.

## 6. The authorized v0.6.3 tag replacement

Original provenance (recorded before any tag operation):
- Original tag target: **`d18b8fb07e2378a9d6008921afa028582d2cbdf6`** (lightweight; object type commit)
- Original failed workflow: **run 47526997265**, conclusion **failure**, head_branch v0.6.3, head `d18b8fb`
- Original failure cause: upstream zxing-cpp dependency drift in the Linux Python 3.10 release build (3.2.1 sdist-only for cp310 → scikit-build/CMake failure on the missing python3.10-dev headers)
- Confirmed absence of a v0.6.3 release before replacement (API 404, re-verified immediately before the tag push)

Operation (exact): `git tag -d v0.6.3` (was `d18b8fb`) → `git push origin :refs/tags/v0.6.3` (remote deleted) → `git tag v0.6.3 9b9b9ad142df8c8451cefb58ec73d43b2b02e62e` (lightweight, same shape) → `git push origin refs/tags/v0.6.3` → fetch → **remote tag verified = `9b9b9ad…`** (ls-remote + API `git/ref/tags/v0.6.3` → object `9b9b9ad…`, type commit). `main` NOT force-pushed (normal push only); no other tag or release touched (v0.1.0…v0.6.2 untouched); the original failed run 47526997265 remains in the workflow history, un-re-run — **the original failure record is preserved unrewritten**.

## 7. Replacement-tag release workflow

Run **47624290517** (event **push**, tag `v0.6.3`, head `9b9b9ad` — the normal tag-push trigger, NOT workflow_dispatch) — **completed/SUCCESS, 12/12 jobs, no skips**:

Port lantern-box (windows-amd64) 146002133211 · Port lantern-box (windows-386) 146002133197 · Port lantern-box (android-arm64) 146002133266 · Port lantern-box (android-arm) 146002133078 · **Linux (portable + debs + flatpak) 146002133254 — SUCCESS** (the job that failed in run 47526997265; the container's quiet `pip install -q -r requirements.txt` passed the previously-deterministic failure point; the in-container smoke test printed `0.6.3`) · macOS 11.0-arm64 146002133238 · macOS 10.15-catalina-x86_64 146002133265 · Windows 10/11 x64 146002597711 · Windows 7+ x64 146002597791 · Windows 7+ x86 146002597726 · Android 8.0+ 146002597753 · **Publish GitHub Release 146005233324**.

Publish-job log evidence: the D5 asset-set guard printed **"Asset set OK: exactly the 13 expected release assets present, no unexpected glob-matching files."**; `checksums.txt` generated with exactly 13 sorted SHA-256 digests; the Checksums section appended to the body.

## 8. Published release verification

**Release https://github.com/maniesh-NR/Proto-Clean/releases/tag/v0.6.3** (id 471001899, published 2026-12-06T07:56:39Z): tag `v0.6.3` → target `9b9b9ad…` (the validated remediation commit); **not draft, not prerelease**; **exactly 13 assets**, all `uploaded`, every expected platform artifact present:

`Proto-Clean-0.6.3-win7-x64-portable.zip` (110,248,046 B) · `Proto-Clean-0.6.3-win7-x86-portable.zip` (99,735,418 B) · `Proto-Clean-0.6.3-win-x64-portable.zip` (136,938,730 B) · `Proto-Clean-0.6.3-win-x64-setup.exe` (91,897,479 B) · `Proto-Clean-0.6.3-macos-10.15-catalina-x86_64-portable.zip` (86,902,435 B) · `Proto-Clean-0.6.3-macos-11.0-arm64-portable.zip` (114,166,006 B) · `proto-clean_0.6.3-mint21-ubuntu22.04_amd64.deb` (53,704,732 B) · `proto-clean_0.6.3-mint22-ubuntu24.04_amd64.deb` (53,177,368 B) · `proto-clean_0.6.3-debian12_amd64.deb` (48,543,428 B) · `Proto-Clean-0.6.3-linux-x86_64-portable.tar.gz` (67,796,272 B) · `Proto-Clean-0.6.3-x86_64.flatpak` (229,625,720 B) · `Proto-Clean-0.6.3-android-armeabi-v7a.apk` (78,833,936 B) · `Proto-Clean-0.6.3-android-arm64-v8a.apk` (84,734,015 B).

Metadata checks: no missing/duplicate/misnamed assets (API inventory exact + the in-workflow guard); zero stale `0.6.2` version strings in the asset names and the body's Checksums/download tables; the body carries the correct "New in v0.6.3: Material You across all OSes" headline; the published Linux onedir binary runs `--version` → `0.6.3` (verified on the downloaded artifact); the published arm64 APK's binary AndroidManifest carries versionName `0.6.3` (versionCode 9 from the tag's verified `build.gradle.kts` — unchanged since the S2.8 bump `4d14ac5`).

## 9. Checksums + D5.4 spot check

The release body's **Checksums section** (the D5 body-only publication — no checksum asset by design) carries **exactly 13 `sha256sum`-format lines**, one per expected asset. Independent verification: **all 13 assets downloaded** via the API (byte sizes match the inventory exactly) and `sha256sum -c` run against the body's 13 lines → **13/13 OK, exit 0**. This exceeds the D5.4 established procedure (s2-execution-plan D5 acceptance criterion 4: "download at least one asset (the linux portable tar.gz) and `sha256sum -c` its line — match recorded in the session log"); the mandated line itself: `86371a4e56c69ea09ee982aad81b57c72bd16a22c11736810eb57e73279ed37e  Proto-Clean-0.6.3-linux-x86_64-portable.tar.gz` → **OK**. **D5.4: PASS.**

## 10. Observations, disclosures, unresolved items (none blocking)

1. **The Linux onedir bundle does not bundle zxing-cpp** — verified IDENTICAL in shape to the accepted v0.6.2 release bundle (zero zxing files in both): a pre-existing property of the PyInstaller invocation, meaning the Linux portable build degrades gracefully (`HAVE_ZXING=False`, the same established class as Catalina/Flatpak). NOT a regression from the cap; unchanged from every prior release; the cap's function was to make the container dependency install (and hence the build) succeed.
2. **The Exec-20 plan's release-body security-trade-off disclosure (§5.2 of the 20A report) was NOT added to the release body** — Execution 21 authorizes exactly the two dependency lines and explicitly prohibits workflow edits; the disclosure therefore lives in the governance record (here + the Exec-20/20A reports): 3.1.1 forgoes the two 3.2.0 "externally reported security vulnerability" fixes (unmapped to any CVE/GHSA/OSV advisory upstream; both on paths this app does not execute — tryDenoise default-off; the stride-overflow guard unreachable at realistic image sizes — per the 20A investigation) while avoiding the confirmed, reachable #1205 read_barcodes regression; the posture is identical to every prior v0.6.x release.
3. **Cap-lift condition** (per 20A §7-10a, tracked separately): lift `<3.2` only when a stable regression-free 3.2.x (≥ 3.2.2) ships AND the Linux onedir target no longer needs cp310 wheels; release-build constraints/locking remains an S5-family governance item.
4. The wait-state baseline facts (upstream re-check 2026-12-06: 3.1.1 remains the last wheel-bearing release) were re-confirmed by the fresh metadata fetch.
5. The post-release device-QA follow-up (ledger row #1) remains open. The Dependabot default-branch banner (54 alerts) is the pre-existing known state, unchanged by this execution.

## 11. Prohibitions honored

NO S2.10/S2.11 execution; NO S2 roadmap glyph change (S2 stays ☐ — it flips only at the S2.11 results gate); row #1 and row #19 untouched; decision #30 untouched (decisions still end at #30 — the authorization was the owner's chat instruction, not a new ledger decision); no manual release publication or asset upload (the release was created solely by the tag-push workflow); no bypassed checks; no other tag/release altered; no force-push of `main`; no legacy dependency configuration modified; no application functionality changed; the original failed release history preserved unrewritten.

**NEXT: owner review of the Execution 21 outcome → S2.10 close-out (state + session log + production backup + matrices re-run per runbook §5) → S2.11 the results gate.**
