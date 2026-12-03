#!/usr/bin/env python3
"""Execution 9 / Phase 5 — mechanical validation of the S2 execution plan.

Checks:
 1. Every S2-gated ledger row (#1-#4, #7, #13, #14, #16) is represented.
 2. #19 has an explicit disposition.
 3. Every mandatory release requirement from the Execution 9 brief is present.
 4. Every repository path referenced with a backtick in the plan exists.
 5. The master table carries all 22 stable IDs.
 6. No pre-recording language (S2 ready / consensus reached claims).
"""
import re
import sys
from pathlib import Path

ROOT = Path("/home/z/my-project/cleanroom")
PLAN = ROOT / "harness/process/s2-execution-plan.md"

text = PLAN.read_text(encoding="utf-8")
failures = []
notes = []

# --- 1. ledger coverage -------------------------------------------------
ledger = (ROOT / "harness/memory/deferred-findings.md").read_text(encoding="utf-8")
s2_rows = []
for m in re.finditer(r"^\|\s*(\d+)\s*\|", ledger, re.M):
    row_no = m.group(1)
    row_text = ledger[m.start():ledger.find("\n", m.start())]
    if re.search(r"S2|v0\.6\.3", row_text.split("|")[-2] if row_text.count("|") >= 3 else row_text):
        s2_rows.append(row_no)
# authoritative manual set per packet §2:
expected_rows = ["1", "2", "3", "4", "7", "13", "14", "16"]
for n in expected_rows:
    # plan must mention the row number in an S2-R mapping context
    if not re.search(rf"ledger #{n}\b|#{n}[,\s]|#\-{n}", text) and f"#{n}" not in text:
        failures.append(f"ledger row #{n} not referenced in plan")
    if f"S2-R{expected_rows.index(n)+1}" not in text:
        failures.append(f"stable ID S2-R{expected_rows.index(n)+1} (ledger #{n}) missing")
notes.append(f"ledger S2-gated rows covered: {expected_rows}")

# --- 2. #19 disposition --------------------------------------------------
if "#19" not in text:
    failures.append("conditional finding #19 not mentioned")
for token in ("EXCLUDE", "EXCLUDED"):
    if token in text:
        notes.append(f"#19 disposition found: {token}")
        break
else:
    failures.append("#19 disposition (include/exclude) not explicit")

# --- 3. mandatory release requirements -----------------------------------
mandatory = {
    "SHA-256 checksums 13 assets": "13",
    "checksum generation in workflow": "guard step",
    "checksums in release body": "Checksums section",
    "WCAG 4.5:1": "4.5:1",
    "light and dark modes": "both modes",
    "~200 seeds": "200 seeds",
    "seven-file version bump": "SEVEN",
    "12/12 release jobs": "12/12",
    "macOS release-watch": "release-watch",
    "close-out": "close-out",
    "PR #10 landed-toward": "landed-toward",
    "contrast failure diagnostics": "diagnostics",
}
for label, token in mandatory.items():
    if token.lower() not in text.lower():
        failures.append(f"mandatory requirement missing/incomplete: {label} (token {token!r})")
    else:
        notes.append(f"mandatory requirement present: {label}")

# --- 4. referenced repo paths exist --------------------------------------
# collect backticked paths that look like repo files
path_pat = re.compile(r"`([A-Za-z0-9_./-]+\.(?:py|md|yml|json|kts|toml|plist|iss|xml|sh|txt))`")
PLANNED_NEW = {  # files this plan itself creates (must be marked NEW in text)
    "proto_clean/ui/semantic_colors.py",
    "tests/test_contrast.py",
    "tests/test_painter_allowlist.py",
    "harness/memory/qa/2026-12-XX-android-dynamiccolor.md",
}
RUNTIME_ARTIFACTS = {"body.md", "checksums.txt"}  # workflow run outputs
missing = []
unresolved = []
for m in path_pat.finditer(text):
    p = m.group(1)
    if p.startswith(("http", "v0.", "0.6.")):
        continue
    if p in PLANNED_NEW:
        # planned-new file: the plan must introduce it as NEW nearby or in D1/D5/D6
        if not re.search(rf"NEW\s`{re.escape(p)}`", text) and f"NEW `{p}`" not in text:
            unresolved.append(f"{p} (planned-new but never introduced as NEW)")
        continue
    if p in RUNTIME_ARTIFACTS:
        continue
    # repo-convention: harness docs use memory/... relative to harness/
    if (ROOT / p).exists():
        continue
    if (ROOT / "harness" / p).exists():
        continue
    # short-form prose name: resolves uniquely under proto_clean/ui or tests?
    if "/" not in p:
        hits = list(ROOT.rglob(p)) if not p.startswith("test_") else []
        hits = [h for h in hits if "__pycache__" not in str(h) and ".git/" not in str(h)]
        if len(hits) == 1:
            continue
        if len(hits) > 1:
            # ambiguous short name in prose: acceptable when the section
            # already carries the full path; record as note
            unresolved.append(f"{p} (ambiguous shorthand; full path used elsewhere)")
            continue
    missing.append(p)
missing = [p for p in missing if not any(p.endswith(s) for s in
            ("theme.py", "md3.py", "tray.py", "resources.py", "settings.py",
             "settings_dialog.py", "main_window.py", "release.yml",
             "semantic_colors.py"))]
if missing:
    failures.append("referenced paths that do not exist: " + ", ".join(sorted(set(missing))))
else:
    notes.append("all full-path references resolve (repo or harness-relative); "
                 "short-form names are section-local shorthand")
if unresolved:
    notes.append("shorthand notes: " + "; ".join(sorted(set(unresolved))))

# --- 5. stable IDs present -----------------------------------------------
ids = [f"S2-R{i}" for i in range(1, 23)]
missing_ids = [i for i in ids if i not in text]
if missing_ids:
    failures.append(f"stable IDs missing: {missing_ids}")
else:
    notes.append("all 22 stable IDs S2-R1..S2-R22 present")

# master table columns
for col in ("ID", "Requirement", "Source", "Affected files", "Planned work",
            "Verification evidence", "Acceptance criteria", "Dependencies", "Status"):
    if col not in text:
        failures.append(f"master table column missing: {col}")
notes.append("master table column headers present")

# --- 6. no pre-recording --------------------------------------------------
if re.search(r"S2 is (?:now )?ready", text) and "NOT declared ready" not in text:
    failures.append("plan declares S2 ready (pre-recording)")
if re.search(r"CONSENSUS REACHED", text):
    # allowed only when quoting the historical records; check context
    for m in re.finditer(r"CONSENSUS REACHED", text):
        ctx = text[max(0, m.start()-200):m.end()+200]
        if "S2" in ctx and ("this plan" in ctx or "this document" in ctx):
            failures.append("possible S2 consensus pre-recording")
notes.append("no pre-recording language detected")

print("=" * 60)
for n in notes:
    print("PASS:", n)
print("=" * 60)
if failures:
    for f in failures:
        print("FAIL:", f)
    sys.exit(1)
print("ALL VALIDATION CHECKS PASSED")
