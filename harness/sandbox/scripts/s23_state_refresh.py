#!/usr/bin/env python3
"""S2.3 00-project-state.md refresh: top block + Test-baseline bullet."""
from pathlib import Path


def patch(path, old, new):
    p = Path(path)
    src = p.read_text(encoding="utf-8")
    assert src.count(old) == 1, (path, src.count(old))
    p.write_text(src.replace(old, new, 1), encoding="utf-8")
    print("patched:", path)


# (b1) top block: new S2.3 session paragraph, S2.2 demoted to prior
patch(
    "harness/memory/00-project-state.md",
    """Last updated: 2026-12-04, latest session (**S2 IMPLEMENTATION — stage
S2.2 COMPLETE (Execution 11, the owner-directed implementation session;
both fixes landed, pushed, and CI-verified)**: baseline verified at""",
    """Last updated: 2026-12-04, latest session (**S2 IMPLEMENTATION — stage
S2.3 COMPLETE (Execution 12, the owner-directed implementation session;
the #2+#7+#14 bundle landed, pushed; CI verification recorded below)**:
baseline verified at `49e32ff` (local == origin; the tree's only delta
the documented update_memory.py one-commit-lag refresh, reset before
the battery; CI 7/7 on the baseline head, run 47289344504; only the
unrelated dependabot PR #3 open) — full suite 782+9 / integrity 18 /
matrices 122/0 all reproduced before any edit; the six authority docs
re-read in full; ledger dispositions reconciled with the pre-gate
consensus (rows #2/#7/#14 open, #13/#16 resolved-at-S2.2, #19
excluded per D2). **The S2.3 bundle (one commit, per ledger #14's
own bundling instruction / RT-m3)**: #2 — NEW
`tests/test_painter_allowlist.py` (AST scanner over every
`proto_clean/ui/*.py`; six-name ImportFrom ban from md3/theme, aliased
+ wildcard included; allow-list `theme.py` only; synthetic-offender
negative-proof lanes + the executed planted-import proof); #7 — plan
D1: NEW `proto_clean/ui/semantic_colors.py` (six byte-identical named
constants, the single sanctioned hex home) + `resources.py`'s six
literal sites switched to the names + the shared-scanner raw-hex ban
over the three painter modules (docstrings excluded; `grep '"#'` zero;
planted-literal proof executed); #14 — `md3._hex_to_rgb` hardened
(strip-then-lstrip, strict fullmatch 3/6 validation, per-class
ValueError + non-str TypeError; 22 lanes in `tests/test_md3.py`;
planted pre-S2.3 implementation fails 12 of them — negative proof
executed). **Local battery at the S2.3 boundary: suite 838+9 / 0
failed (139.55 s; 782 + the 56 new lanes — 34 allowlist-file + 22
md3), integrity 18, matrices 20/23/25/19/26/9 = 122/0**; ledger rows
#2/#7/#14 marked resolved-at-S2.3; the fix-cycle doc refresh (a)-(c)
in-commit ((d)-(f) S2 no-ops). Plan §6.7 acceptance-example
reconciliation recorded (the padded seed PARSES under strip-then-
lstrip — the implementation spec governs; both public-boundary
behaviors pinned). NO version bump, tag, release, glyph, workflow,
or #19 change; S2.4–S2.11 NOT started; the #1 QA-environment halt
branch still governs the bump/tag. CI at the S2.3 head: 7/7 legs
EXPECTED (846+1 × 4 POSIX, 689+158 windows) — confirmation pending
at push, recorded at the session close. NEXT stage: S2.4 (#3, the
cache + invalidation + `_restyle` listener wiring).

2026-12-04, prior session (**S2 IMPLEMENTATION — stage
S2.2 COMPLETE (Execution 11, the owner-directed implementation session;
both fixes landed, pushed, and CI-verified)**: baseline verified at""",
)

# (b2) Test-baseline bullet: 782+9 -> 838+9 with the S2.3 derivation
patch(
    "harness/memory/00-project-state.md",
    """- **Test baseline**: local sandbox **782 passed + 9 skipped** on an
  rsync-bearing machine (the 769+9 Stage-6-closure baseline + the
  eight net PR #10 bond-arrival-order regression lanes — seven net
  contract lanes in `tests/test_bondserver.py` (the member-zero-first
  contract lane retired) + the deterministic reversed-arrival e2e in
  `tests/test_bond_desktop.py`, verified at the merge commit
  `3e1bde2` — plus the five ledger-#13 wrong-top-level-type fallback
  lanes in `tests/test_settings.py` at the first S2.2 fix commit
  (2026-12-04, 0 failed, 145 s; CI CONFIRMED 790+1
  on all four POSIX legs, 633+158 windows — runs 47287391987 at
  `4521cb6` and 47288403315 at `293ff49`, both 7/7 legs, API +
  job-list verified; the PR #10 figures stood 785+1""",
    """- **Test baseline**: local sandbox **838 passed + 9 skipped** on an
  rsync-bearing machine (the S2.2-close 782+9 baseline + the 56 S2.3
  lanes at the S2.3 commit (2026-12-04, 0 failed, 139.55 s): the
  34-lane `tests/test_painter_allowlist.py` scanner battery + the 22
  `_hex_to_rgb`-hardening lanes in `tests/test_md3.py` — 846+1 × 4
  POSIX legs / 689+158 windows expected at the S2.3 push, CI
  confirmation recorded at the session close; prior — the 769+9
  Stage-6-closure baseline + the
  eight net PR #10 bond-arrival-order regression lanes — seven net
  contract lanes in `tests/test_bondserver.py` (the member-zero-first
  contract lane retired) + the deterministic reversed-arrival e2e in
  `tests/test_bond_desktop.py`, verified at the merge commit
  `3e1bde2` — plus the five ledger-#13 wrong-top-level-type fallback
  lanes in `tests/test_settings.py` at the first S2.2 fix commit
  (2026-12-04, 0 failed, 145 s; CI CONFIRMED 790+1
  on all four POSIX legs, 633+158 windows — runs 47287391987 at
  `4521cb6` and 47288403315 at `293ff49`, both 7/7 legs, API +
  job-list verified; the PR #10 figures stood 785+1""",
)

print("00-project-state patched")
