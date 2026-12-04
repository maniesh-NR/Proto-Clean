#!/usr/bin/env python3
"""S2.3 session-close: replace CI hedges with confirmed figures (hedge-replacement rule)."""
from pathlib import Path


def patch(path, old, new):
    p = Path(path)
    src = p.read_text(encoding="utf-8")
    assert src.count(old) == 1, (path, src.count(old))
    p.write_text(src.replace(old, new, 1), encoding="utf-8")
    print("patched:", path)


# (a) adversarial-consensus.md parenthetical
patch(
    "harness/process/adversarial-consensus.md",
    """846 per
  POSIX CI leg / 689+158 windows expected at the S2.3 push (the
  790/633+158 S2.2 figures + 56 platform-independent lanes — CI
  CONFIRMED at both S2.2 heads: runs 47287391987 at `4521cb6` and
  47288403315 at `293ff49`, both 7/7 legs, API + job-list verified,
  790+1 on all four POSIX legs; the 785
  figure was CI-verified on the PR head
  `e821dff` and the merge commit, runs 47065015819 / 47066126281 /
  47066889928 + 47079311252, all 7/7 legs; the S2.3 confirmation run
  is recorded in `memory/00-project-state.md`); the""",
    """846 per
  POSIX CI leg / 689+158 windows (the
  790/633+158 S2.2 figures + 56 platform-independent lanes — CI
  CONFIRMED at the S2.3 head: run 47335056198 at `ccf601c`, 7/7 legs,
  API + job-list + per-leg verified, 846+1 on all four POSIX legs;
  CI CONFIRMED at both S2.2 heads: runs 47287391987 at `4521cb6` and
  47288403315 at `293ff49`, both 7/7 legs, API + job-list verified,
  790+1 on all four POSIX legs; the 785
  figure was CI-verified on the PR head
  `e821dff` and the merge commit, runs 47065015819 / 47066126281 /
  47066889928 + 47079311252, all 7/7 legs); the""",
)

# (b1) 00-project-state.md top block: confirmed CI + session log reference
patch(
    "harness/memory/00-project-state.md",
    """NO version bump, tag, release, glyph, workflow,
or #19 change; S2.4–S2.11 NOT started; the #1 QA-environment halt
branch still governs the bump/tag. CI at the S2.3 head: 7/7 legs
EXPECTED (846+1 × 4 POSIX, 689+158 windows) — confirmation pending
at push, recorded at the session close. NEXT stage: S2.4 (#3, the
cache + invalidation + `_restyle` listener wiring).""",
    """NO version bump, tag, release, glyph, workflow,
or #19 change; S2.4–S2.11 NOT started; the #1 QA-environment halt
branch still governs the bump/tag. **CI CONFIRMED at the S2.3 head:
run 47335056198 on `ccf601c`, 7/7 legs, API + job-list + per-leg
verified — 846 passed + 1 skipped × 4 POSIX legs (790 + 56, the
derivation confirmed exactly), 689 passed + 158 skipped windows (633
+ 56), wheel + Android green; no macOS variance flake this run.**
Session log: `session-log/2026-12-04-s2-impl-stage23.md`. NEXT stage:
S2.4 (#3, the cache + invalidation + `_restyle` listener wiring).""",
)

# (b2) 00-project-state.md Test-baseline bullet: confirmed figures
patch(
    "harness/memory/00-project-state.md",
    """34-lane `tests/test_painter_allowlist.py` scanner battery + the 22
  `_hex_to_rgb`-hardening lanes in `tests/test_md3.py` — 846+1 × 4
  POSIX legs / 689+158 windows expected at the S2.3 push, CI
  confirmation recorded at the session close; prior — the 769+9""",
    """34-lane `tests/test_painter_allowlist.py` scanner battery + the 22
  `_hex_to_rgb`-hardening lanes in `tests/test_md3.py` — CI CONFIRMED
  846+1 × 4 POSIX legs, 689+158 windows (run 47335056198 at
  `ccf601c`, 7/7 legs, API + per-leg verified); prior — the 769+9""",
)

# (c) 02-lessons.md Baseline line: confirmed figures
patch(
    "harness/memory/02-lessons.md",
    """scanner battery — the six-name ImportFrom allow-list (theme.py
  only), the three-module raw-hex ban, the synthetic-offender
  negative proofs, the semantic_colors module contract — and the 22
  `_hex_to_rgb`-hardening lanes in `tests/test_md3.py`; 846+1 × 4
  POSIX legs / 689+158 windows expected at the S2.3 push — CI
  confirmation pending, recorded in 00-project-state.md at the
  session close); prior: after the first S2.2 fix commit""",
    """scanner battery — the six-name ImportFrom allow-list (theme.py
  only), the three-module raw-hex ban, the synthetic-offender
  negative proofs, the semantic_colors module contract — and the 22
  `_hex_to_rgb`-hardening lanes in `tests/test_md3.py`; CI CONFIRMED
  846+1 × 4 POSIX legs, 689+158 windows (run 47335056198 at
  `ccf601c`, 7/7 legs, API + per-leg verified)); prior: after the
  first S2.2 fix commit""",
)

print("hedges replaced with confirmed figures")
