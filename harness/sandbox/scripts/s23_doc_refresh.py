#!/usr/bin/env python3
"""S2.3 fix-cycle doc refresh (a)-(c): the three canonical baseline docs."""
from pathlib import Path


def patch(path, old, new):
    p = Path(path)
    src = p.read_text(encoding="utf-8")
    assert src.count(old) == 1, (path, src.count(old))
    p.write_text(src.replace(old, new, 1), encoding="utf-8")
    print("patched:", path)


# (a) adversarial-consensus.md — the baseline parenthetical
patch(
    "harness/process/adversarial-consensus.md",
    """- Verdicts are judged against the **current test baseline** (**782+9
  local** on an rsync-bearing machine at the time of writing — the
  769+9 Stage-6-closure baseline + the eight net PR #10
  bond-arrival-order regression lanes, verified at the merge commit
  `3e1bde2`, + the five ledger-#13 wrong-top-level-type settings
  fallback lanes (the first S2.2 fix commit, 2026-12-04); 790 per
  POSIX CI leg / 633+158 windows (the
  785/628+158 PR #10 figures + 5 platform-independent lanes — CI
  CONFIRMED at both S2.2 heads: runs 47287391987 at `4521cb6` and
  47288403315 at `293ff49`, both 7/7 legs, API + job-list verified,
  790+1 on all four POSIX legs; the 785
  figure was CI-verified on the PR head
  `e821dff` and the merge commit, runs 47065015819 / 47066126281 /
  47066889928 + 47079311252, all 7/7 legs); the""",
    """- Verdicts are judged against the **current test baseline** (**838+9
  local** on an rsync-bearing machine at the time of writing — the
  769+9 Stage-6-closure baseline + the eight net PR #10
  bond-arrival-order regression lanes, verified at the merge commit
  `3e1bde2`, + the five ledger-#13 wrong-top-level-type settings
  fallback lanes (the first S2.2 fix commit, 2026-12-04), + the 56
  S2.3 lanes (2026-12-04: the 34-lane `tests/test_painter_allowlist.py`
  painter allow-list + raw-hex scanner battery + the 22
  `_hex_to_rgb`-hardening lanes in `tests/test_md3.py`); 846 per
  POSIX CI leg / 689+158 windows expected at the S2.3 push (the
  790/633+158 S2.2 figures + 56 platform-independent lanes — CI
  CONFIRMED at both S2.2 heads: runs 47287391987 at `4521cb6` and
  47288403315 at `293ff49`, both 7/7 legs, API + job-list verified,
  790+1 on all four POSIX legs; the 785
  figure was CI-verified on the PR head
  `e821dff` and the merge commit, runs 47065015819 / 47066126281 /
  47066889928 + 47079311252, all 7/7 legs; the S2.3 confirmation run
  is recorded in `memory/00-project-state.md`); the""",
)

# (c) 02-lessons.md — the Baseline line (prepend the S2.3 refresh)
patch(
    "harness/memory/02-lessons.md",
    """- Baseline (after the first S2.2 fix commit — the ledger-#13
  settings-loader dict-type guard, 2026-12-04): local **782 passed +
  9 skipped** on an rsync-bearing machine (the 777+9 PR #10 baseline +
  the five parametrized wrong-top-level-type fallback lanes in
  tests/test_settings.py — `[]`/`null`/`"str"`/`42`/`true` all return
  `Settings()` defaults; CI CONFIRMED 790+1 × 4 POSIX legs, 633+158
  windows (runs 47287391987 at `4521cb6` and 47288403315 at
  `293ff49`, both 7/7 legs); the prior PR #10 figures""",
    """- Baseline (after the S2.3 commit — the #2+#7+#14 painter allow-list
  + raw-hex ban + `_hex_to_rgb` hardening bundle, 2026-12-04): local
  **838 passed + 9 skipped** on an rsync-bearing machine (the 782+9
  S2.2 baseline + the 34-lane `tests/test_painter_allowlist.py`
  scanner battery — the six-name ImportFrom allow-list (theme.py
  only), the three-module raw-hex ban, the synthetic-offender
  negative proofs, the semantic_colors module contract — and the 22
  `_hex_to_rgb`-hardening lanes in `tests/test_md3.py`; 846+1 × 4
  POSIX legs / 689+158 windows expected at the S2.3 push — CI
  confirmation pending, recorded in 00-project-state.md at the
  session close); prior: after the first S2.2 fix commit — the
  ledger-#13 settings-loader dict-type guard, 2026-12-04 — local
  **782 passed + 9 skipped** on an rsync-bearing machine (the 777+9
  PR #10 baseline + the five parametrized wrong-top-level-type
  fallback lanes in tests/test_settings.py — `[]`/`null`/`"str"`/
  `42`/`true` all return `Settings()` defaults; CI CONFIRMED 790+1 ×
  4 POSIX legs, 633+158 windows (runs 47287391987 at `4521cb6` and
  47288403315 at `293ff49`, both 7/7 legs); the prior PR #10 figures""",
)

print("all doc patches applied")
