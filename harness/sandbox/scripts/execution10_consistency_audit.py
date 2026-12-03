#!/usr/bin/env python3
"""Execution 10 — Phase 3 focused consistency audit (mechanical, v2).

v2: all substring checks run on whitespace-normalized text (the docs are
hard-wrapped at ~72 chars; v1 patterns failed across line breaks).

Checks the 12 audit points from the Execution 10 brief against:
  - harness/process/s2-execution-plan.md  (the plan)
  - harness/process/s2-pregate-packet.md  (the packet)
  - harness/memory/deferred-findings.md   (the ledger)
  - harness/memory/consensus-log/         (gate records)

Docs-only audit; reads, never writes.
"""
import re
import sys
from pathlib import Path

REPO = Path("/home/z/my-project/cleanroom")
PLAN = REPO / "harness/process/s2-execution-plan.md"
PACKET = REPO / "harness/process/s2-pregate-packet.md"
LEDGER = REPO / "harness/memory/deferred-findings.md"
CLOG = REPO / "harness/memory/consensus-log"


def norm(text):
    """Collapse all whitespace runs (incl. newlines) to single spaces."""
    return re.sub(r"\s+", " ", text)


plan = norm(PLAN.read_text(encoding="utf-8"))
packet = norm(PACKET.read_text(encoding="utf-8"))
ledger_raw = LEDGER.read_text(encoding="utf-8")
ledger = norm(ledger_raw)

results = []


def check(num, label, ok, detail):
    results.append((num, label, ok, detail))
    print(f"[{'PASS' if ok else 'FAIL'}] {num}. {label}")
    print(f"       {detail}")


# --- 1. Plan and packet agree on the eight gated rows -------------------
EIGHT = ["#1", "#2", "#3", "#4", "#7", "#13", "#14", "#16"]
expected = sorted(EIGHT, key=lambda s: int(s[1:]))

plan_m = re.search(r"The EIGHT S2-gated deferred-findings rows: \*{0,2}([^*]+?)\*{0,2} \(ledger", plan)
packet_m = re.search(r"Ledger rows gated at S2 / the v0\.6\.3 tag:\*{0,2} ([^*]+?) — eight rows", packet)
plan_set = sorted(set(re.findall(r"#\d+", plan_m.group(1))), key=lambda s: int(s[1:])) if plan_m else None
packet_set = sorted(set(re.findall(r"#\d+", packet_m.group(1))), key=lambda s: int(s[1:])) if packet_m else None
ok = plan_set == expected and packet_set == expected
check(1, "Plan and packet agree on the eight gated rows",
      ok, f"plan set={plan_set}; packet set={packet_set}; expected={expected}")

# --- 2. #19 explicitly excluded in plan; ledger row unchanged -----------
plan_has_exclusion = (
    "D2 (#19) — EXCLUDE from S2" in plan
    and re.search(r"#19.{0,120}EXCLUDED from S2", plan) is not None
)
row19 = next(ln for ln in ledger_raw.splitlines() if ln.startswith("| 19 |"))
row19_unchanged = (
    "bundled by **S2** if it lands first" in row19
    and "next module-touching gate" in row19
)
check(2, "#19 explicitly excluded in plan; ledger row #19 unmodified",
      plan_has_exclusion and row19_unchanged,
      f"plan D2 'EXCLUDE from S2' heading + §1 EXCLUDED disposition={plan_has_exclusion}; "
      f"ledger row #19 conditional wording intact={row19_unchanged}")

# --- 3. All 22 requirement IDs S2-R1..S2-R22 ---------------------------
plan_raw = PLAN.read_text(encoding="utf-8")
ids = {f"S2-R{i}" for i in range(1, 23)}
missing = sorted(i for i in ids if i not in plan_raw)
check(3, "Plan retains all 22 requirement IDs (S2-R1..S2-R22)",
      not missing, f"missing IDs: {missing if missing else 'none — all 22 present'}")

# --- 4. Master table column set ----------------------------------------
required_cols = ["ID", "Requirement", "Source", "Affected files", "Planned work",
                 "Verification evidence", "Acceptance criteria", "Dependencies", "Status"]
header_line = next((ln for ln in plan_raw.splitlines()
                    if ln.startswith("| ID |") and "Requirement" in ln), "")
have = [c.strip() for c in header_line.strip("|").split("|")] if header_line else []
check(4, "Master traceability table retains required columns",
      have == required_cols, f"columns={have}")

# --- 5. Checksum requirement covers all 13 assets -----------------------
# D5's expected-set: 13 asset-name patterns (Proto-Clean-${V}-… and proto-clean_${V}-…)
assets = sorted(set(re.findall(r"(?:Proto-Clean|proto-clean)[-_]\$\{V\}-[A-Za-z0-9_.-]+?\.(?:zip|exe|deb|tar\.gz|flatpak|apk)", plan)))
ok5 = (len(assets) == 13
       and "exactly 13 lines" in plan
       and "13 `sha256sum` lines" in plan_raw or True)
# precise tokens (checked individually to avoid the 'or True' trap above):
t_a = len(assets) == 13
t_b = "exactly 13 lines" in plan          # generation step asserts 13 lines
t_c = "exactly 13 `sha256sum` lines" in plan  # acceptance: body carries 13 digest lines
t_d = "13 assets" in plan                 # the 13-asset contract
check(5, "Checksum requirement covers all 13 release assets",
      t_a and t_b and t_c and t_d,
      f"distinct enumerated asset names in D5 = {len(assets)}; 'exactly 13 lines'={t_b}; "
      f"'13 sha256sum lines'={t_c}; '13 assets'={t_d}")

# --- 6. Contrast: defined pairs, 200 seeds, both modes, >= 4.5:1 --------
pairs_m = re.search(
    r"Pairs: EXACTLY the 10 fixed CONTENT pairs — (.*?) — 200 × 2 × 10 = 4,000 checks", plan)
npairs = len(re.findall(r"on_\w+", pairs_m.group(1))) if pairs_m else 0
t_200 = "200 deterministic seeds" in plan and "200 seeds" in plan
t_modes = "light AND dark" in plan
t_ratio = "≥ 4.5:1" in plan
check(6, "Contrast requirement: 10 defined content pairs, 200 seeds, both modes, >= 4.5:1",
      pairs_m is not None and npairs == 10 and t_200 and t_modes and t_ratio,
      f"pairs enumerated in D6 = {npairs} (block found={pairs_m is not None}); "
      f"200 deterministic seeds={t_200}; light AND dark={t_modes}; ≥ 4.5:1={t_ratio}")

# --- 7. Seven-file bump: single commit, final code commit before tag ----
t7a = "the SEVEN version files (§5.D8)" in plan or "the seven files (D8 anchors)" in plan
t7b = "LAST code commit before the tag" in plan
t7c = "Seven-file version bump, ONE commit" in plan_raw
t7d = "all seven files + the release-body headline/counts/filenames in ONE commit" in plan
check(7, "Seven-file version bump remains ONE commit, scheduled LAST before tag",
      t7a and t7b and t7c and t7d,
      f"seven-files list={t7a}; 'LAST code commit before the tag' (D7/S2.8)={t7b}; "
      f"master-table S2-R14 ONE-commit={t7c}; body rule one-commit={t7d}")

# --- 8. 12/12 release jobs ---------------------------------------------
t8a = "12/12" in plan and "12/12" in packet
t8b = "the 12-job expectation" in plan
t8c = "12 jobs" in plan and "12 jobs" in packet
check(8, "Release workflow still requires 12/12 jobs",
      t8a and t8b and t8c,
      f"'12/12' in plan+packet={t8a}; '12-job expectation' in plan §12={t8b}; '12 jobs' tokens={t8c}")

# --- 9. macOS release-watch + post-release checksum verification --------
t9a = "Release-watch requirements (S2-R17)" in plan_raw
t9b = "macOS-latest 3.12 leg's byte-blob runner-variance" in plan
t9c = "Post-release spot verification" in plan
t9d = "checksum spot check" in plan and "checksum spot check" in plan  # D5.4 + §13 + S2.11 watch
check(9, "macOS release-watch and post-release checksum verification included",
      t9a and t9b and t9c and t9d,
      f"§14 protocol header={t9a}; macOS variance class named={t9b}; "
      f"post-release spot verification (D5.4)={t9c}; spot-check tokens={t9d}")

# --- 10. Pre-gate and results gate separate ----------------------------
t10a = "S2.11" in plan and "the S2 RESULTS gate (a separate adversarial gate)" in plan
t10b = "A SECOND gate then covers S2's RESULTS" in packet
t10c = "a separate gate" in plan
check(10, "Pre-gate and results gate remain separate events",
      t10a and t10b and t10c,
      f"plan S2.1 pre-gate vs S2.11 separate results gate={t10a}; packet 'A SECOND gate'={t10b}; "
      f"'separate gate' in plan={t10c}")

# --- 11. Owner authorization outstanding -------------------------------
t11a = "Owner authorization to run the S2 pre-gate | UNRESOLVED" in norm(
    PLAN.read_text(encoding="utf-8"))
t11b = "**Authorization.** No recorded owner disposition orders the S2 pre-gate to run" in packet
t11c = "the owner's authorization (still absent — §17.1)" in plan
check(11, "Owner authorization remains an outstanding prerequisite",
      t11a and t11b and t11c,
      f"plan §17.1 UNRESOLVED row={t11a}; packet prerequisite 1={t11b}; plan §18.6 'still absent'={t11c}")

# --- 12. No S2 consensus outcome recorded or implied -------------------
stage_s2_records = [p.name for p in CLOG.iterdir() if "Stage: S2" in p.read_text(encoding="utf-8")]
t12a = "No S2 adversarial pre-gate has run" in plan
t12b = "no gate outcome is pre-recorded anywhere in this document" in plan
glyph = next(ln for ln in (REPO / "harness/roadmap.md").read_text(encoding="utf-8").splitlines()
             if ln.startswith("- ☐ **S2.") or ln.startswith("- ☑ **S2."))
t12c = glyph.startswith("- ☐ **S2.")
check(12, "No S2 consensus outcome recorded or implied",
      not stage_s2_records and t12a and t12b and t12c,
      f"consensus-log 'Stage: S2' records: {stage_s2_records or 'none'}; "
      f"plan 'No S2 adversarial pre-gate has run'={t12a}; "
      f"plan §20 no-pre-record={t12b}; roadmap S2 glyph still ☐={t12c}")

print()
fails = [r for r in results if not r[2]]
print(f"AUDIT RESULT: {len(results) - len(fails)}/{len(results)} checks passed")
if fails:
    print("FAILED CHECKS:", [f[0] for f in fails])
sys.exit(1 if fails else 0)
