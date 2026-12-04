#!/usr/bin/env python3
"""S2.3 PROJECT_MEMORY.md S2-item refresh."""
from pathlib import Path

p = Path("PROJECT_MEMORY.md")
src = p.read_text(encoding="utf-8")

old = """Remaining rows: #1 (QA env — the halt branch), #2, #3, #4, #7, #14 + the release mechanics. NEXT: S2.3 (#2+#7+#14, one commit per the #14 bundling instruction)."""
new = """Remaining rows: #1 (QA env — the halt branch), #3, #4 + the release mechanics. **S2.3 COMPLETE (Execution 12, 2026-12-04, one bundled commit per the #14 bundling instruction)**: #2 (NEW `tests/test_painter_allowlist.py` — the six-name ImportFrom allow-list scanner, theme.py-only; synthetic-offender lanes + the executed planted-import proof), #7 (plan D1 — NEW `proto_clean/ui/semantic_colors.py`, six byte-identical constants, the single sanctioned hex home + `resources.py`'s six sites switched + the shared-scanner raw-hex ban; `grep '"#'` zero; planted-literal proof executed) and #14 (`md3._hex_to_rgb` hardened — strip-then-lstrip, strict 3/6 fullmatch, per-class ValueError + non-str TypeError; 22 `tests/test_md3.py` lanes; the planted old implementation fails 12 — negative proof executed; the §6.7 acceptance-example reconciliation recorded in the session log). Local battery: suite 838+9 / 0 failed (782 + 56 new lanes), integrity 18, matrices 122/0; rows #2/#7/#14 resolved-at-S2.3; CI at the head confirmed at the session close. NEXT: S2.4 (#3 — the accent-probe cache + invalidation + `_restyle` listener wiring)."""

assert src.count(old) == 1, src.count(old)
p.write_text(src.replace(old, new, 1), encoding="utf-8")
print("PROJECT_MEMORY S2 item refreshed")
