#!/usr/bin/env python3
"""Rewrite the 00-project-state.md header: Exec-19 snapshot on top,
Exec-18 record demoted to a prior block (the established pattern)."""
import re, sys

P = "/home/z/my-project/download/Proto-Clean/harness/memory/00-project-state.md"
src = open(P).read()

# The current header: from 'Last updated:' up to (incl.) the stage28 log line
start_anchor = "Last updated: 2026-12-05, latest session (**S2.8 COMPLETE — THE"
end_anchor = "Session log\n`session-log/2026-12-05-s2-impl-stage28.md`."
i = src.index(start_anchor)
j = src.index(end_anchor) + len(end_anchor)
old_block = src[i:j]

NEW_HEADER = """Last updated: 2026-12-05, latest session (**S2.9 EXECUTED — THE
v0.6.3 TAG CREATED AND PUSHED AT `d18b8fb`; THE RELEASE WORKFLOW
FAILED ON THE LINUX JOB (UPSTREAM zxing-cpp DEPENDENCY DRIFT) — NO
RELEASE PUBLISHED, OWNER REVIEW REQUIRED (Execution 19)**): the
release gate verified green on all eight conditions (S2.8 recorded
complete; all seven version files 0.6.3, versionCode 9; row #1
RESOLVED under decision #30 with the post-release device-QA
follow-up open; #19 untouched — zero backup-surface commits since
the pre-gate audit; glyph ☐; no pre-existing tag/release). Preflight
fetch-first: local == origin/main == `d18b8fb` (0/0); the 140-file
mode-bit noise restored; integrity **20/20** green locally (both
version lanes by name) + the head's own CI 47515674902 7/7. **THE
TAG (runbook §3):** `git tag v0.6.3` at HEAD — target verified
BEFORE the push (`d18b8fb` = HEAD = origin/main, the intended
release commit; the two post-bump commits are docs-only) — pushed
~13:47Z; remote verification: ls-remote + API `git/ref/tags/v0.6.3`
→ `d18b8fb` (commit); release.yml triggered by the tag event — run
**47526997265** ("Release" #36, event push, head_branch v0.6.3).
**THE WATCH (§4): TERMINAL FAILURE — 10/11 executed jobs success,
1 failure, 1 skipped (NOT the required 12/12):** lantern-box ×4,
windows-modern, windows-legacy ×2, macos ×2 (BOTH macOS legs green
attempt 1 — the S2-R17 variance protocol NOT applicable), android
all SUCCESS; **Linux (portable + debs + flatpak) job 145695649510
FAILED in 41 s**; Publish skipped (needs: linux). **ROOT CAUSE
(the complete job log inspected): upstream dependency drift —
zxing-cpp 3.2.1 (sdist uploaded 2026-12-03) and 3.2.0/3.2.0.post1
publish ZERO cp310 manylinux x86_64 wheels (last wheel-bearing
release 3.1.1, 2026-07-29); 3.2.1 requires-python >=3.10 matches
the ubuntu:22.04 container's 3.10.12, so `pip install -r
requirements.txt` (unpinned `zxing-cpp>=2.1`) resolves 3.2.1 →
SDIST → scikit-build/CMake fails at find_package(Python
Development.Module): `/usr/include/python3.10` absent (the container
installs `libpython3.10`, no `python3.10-dev`). DETERMINISTIC
(executed proof: `pip download --python-version 3.10 --abi cp310
"zxing-cpp>=2.1"` fetches `zxing_cpp-3.2.1.tar.gz`; the same with
--only-binary falls back to 3.1.1's wheel); v0.6.2 (2026-11-06)
predates 3.2.0 — 3.1.1 was newest then (binary install, success);
the CI legs (3.12/3.8) have wheels — why every run since stayed
green and only the tag-triggered Linux job surfaced it. NO re-run
executed (outside the S2-R17 macOS variance class; deterministic).
Per the execution instruction's §2 the release STOPPED for owner
review — NO authorized correction exists in the plan for this
class; three options recorded in the session log (A: workflow-only
pin + delete/re-create the tag; B: fix on main + workflow_dispatch
publish, tag stays — provenance deviation; C: owner-directed
alternative). NO release/assets/checksums published (API-verified:
releases list still headed by v0.6.2/13; the D5.4 spot check not
applicable); the tag NOT deleted/moved/replaced; NO workflow
alteration; NO version change; NO glyph flip (S2 ☐ until S2.11);
NO S2.10/S2.11 execution (S2.10 blocked behind the owner review);
row #1 / decision #30 / row #19 untouched verbatim. Release-date
deviation: the metainfo cut date 2026-12-05 matches the TAG date;
the RELEASE date is now owner-dependent (record at the re-run).
**NEXT: OWNER REVIEW of the remediation options → the authorized
fix path in the next session (fetch-first; owner-input check
first), the release watch re-run to 12/12 + the 13-asset/
Checksums verification + the D5.4 spot check → S2.10 close-out →
S2.11 the results gate.** Session log
`session-log/2026-12-05-s2-impl-stage29.md`."""

PRIOR_BLOCK = """[2026-12-05 prior session — the Execution 18 record, retained as the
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
"""

new_src = src[:i] + NEW_HEADER + "\n\n" + PRIOR_BLOCK + src[j:]
open(P, "w").write(new_src)
print("header rewritten OK")
# sanity: prior Exec-17 block still present exactly once
assert src.count("the Execution 17 record, retained as the") == 1
print("prior blocks intact")
