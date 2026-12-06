#!/usr/bin/env python3
"""Execution 21 - refresh 00-project-state.md header (demote the Exec-19 record)."""
from pathlib import Path

P = Path("/home/z/my-project/download/Proto-Clean/harness/memory/00-project-state.md")
text = P.read_text()

TITLE = "# Project State (living snapshot)\n\n"
MARKER = "\n[2026-12-06 wait-state session"

assert text.startswith(TITLE), "unexpected file head"
idx = text.index(MARKER)
old_header = text[len(TITLE):idx]
assert "Execution 19" in old_header and "d18b8fb" in old_header, "header sanity failed"

new_header = """Last updated: 2026-12-06, latest session (**S2.9 COMPLETE VIA THE
OWNER-AUTHORIZED OPTION A REMEDIATION — THE v0.6.3 RELEASE IS
PUBLISHED AND VERIFIED (Execution 21)**): the owner's chat
instruction authorized exactly: the repo-wide cap
`zxing-cpp>=2.1,<3.2` in `requirements.txt` + `pyproject.toml`
(commit **`9b9b9ad142df8c8451cefb58ec73d43b2b02e62e`** — 2 files,
2 insertions, 2 deletions; the py3.8 declaration, the Windows legacy
`==2.2.0` pin, the Catalina omission and the Flatpak exclusion all
preserved verbatim), validation, the replacement of the `v0.6.3` tag
at the validated commit, and the tag-push release. VALIDATION: the
live pip resolution matrix reproduced Execution 20A in full with
zero contradiction (cp310 manylinux → the 3.1.1 WHEEL with sdists
also allowed — no source build; the unpinned range still fetches the
3.2.1 sdist — the failure reproduced live; cp312 win/mac + cp313 mac
→ 3.1.1 wheels; cp38 NOT forced to 3.1.1 — 2.3.0 sdist / 2.2.0 wheel
semantics identical to pre-change; the legacy pin's cp38 wheels
verified on win32 + win_amd64; the FULL modified requirements.txt +
pyinstaller resolves entirely to wheels on cp310 manylinux); a real
`pip install -e .` resolved zxing-cpp 3.1.1; QR interop 6/6; the QR
functional/regression battery 9/9 (round-trips exact; noise /
low-res / finder-damaged / 1D-stripe / malformed inputs all degrade
gracefully with NO exception — the 3.2.1 regression #1205 class
does not reproduce on 3.1.1; the optional-dependency ProtocolErrors
intact); full suite **853+13 / 0 failed** (134.91 s — the baseline,
zero new lanes); integrity **20/20** (both version lanes by name).
MAIN CI run **47623837172** at `9b9b9ad`: **7/7** SUCCESS, no
skips, per-leg counts identical to the S2.8 heads (865+1 × 4 POSIX
/ 708+158 windows), and the job logs show the cap working — every
3.12 leg collected `zxing-cpp<3.2,>=2.1` and installed the **3.1.1
wheel**; both 3.8 legs installed the pinned **2.2.0**. TAG
REPLACEMENT (authorized): original `v0.6.3` → `d18b8fb`
(lightweight; original failed run **47526997265** — conclusion
failure, preserved un-re-run and un-rewritten) deleted local+remote,
recreated at the remediation commit `9b9b9ad`, pushed,
remote-verified (ls-remote + API git/ref); no other tag or release
touched; `main` NOT force-pushed. RELEASE WORKFLOW run
**47624290517** (tag-push event, head `9b9b9ad`): **12/12 jobs
SUCCESS incl. Publish** — the previously-failing Linux job
146002133254 green (its in-container smoke test printed 0.6.3); the
publish job's D5 guard printed "Asset set OK: exactly the 13
expected release assets". THE RELEASE
(https://github.com/maniesh-NR/Proto-Clean/releases/tag/v0.6.3, id
471001899, published 2026-12-06T07:56:39Z): not draft, not
prerelease, target `9b9b9ad`, **exactly 13 assets** all uploaded
(4 windows / 2 macos / 3 debs / linux portable tar.gz / flatpak / 2
apks); the body's Checksums section carries exactly 13 SHA-256
lines; **ALL 13 assets independently downloaded and `sha256sum -c`
verified 13/13 OK** — the D5.4 spot check (the established
procedure: the linux portable tar.gz line `86371a4e…` → OK)
**PASS**; the published Linux binary runs `--version` → 0.6.3; the
arm64 APK manifest carries versionName 0.6.3 (versionCode 9 from
the tag's verified gradle). Observations recorded in the session
log: the Linux onedir does not bundle zxing-cpp (IDENTICAL to the
accepted v0.6.2 shape — graceful degradation by design, NOT a cap
regression); the 20A §5.2 security-trade-off disclosure lives in
the governance record (the release body is workflow-owned and
Exec-21 authorizes no workflow edit); the cap-lift condition + the
S5 locking item tracked separately; the post-release device-QA
follow-up (row #1) remains open. NO S2.10/S2.11 executed; glyph ☐
unchanged (flips only at S2.11); row #1/#19 and decision #30
untouched. **NEXT: owner review of the Execution 21 outcome →
S2.10 close-out (production backup + matrices re-run per runbook
§5) → S2.11 the results gate.** Session log
`session-log/2026-12-06-exec21-zxing-cpp-remediation-and-release.md`.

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
"""

P.write_text(TITLE + new_header + text[idx:])
print("00-project-state.md header refreshed;",
      "old header was", len(old_header), "chars; new header", len(new_header), "chars")
