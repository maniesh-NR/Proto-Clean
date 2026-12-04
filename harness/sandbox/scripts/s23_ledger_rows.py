#!/usr/bin/env python3
"""S2.3 ledger-row resolution script: appends RESOLVED text to rows #2/#7/#14."""
from pathlib import Path

LEDGER = Path("harness/memory/deferred-findings.md")
NEW_GATE = "resolved at S2.3, 2026-12-04 (ships v0.6.3)"

RESOLUTIONS = {
    2: (
        "an AST scanner over every `proto_clean/ui/*.py` flagging "
        "ImportFrom of the six scheme-derived names (`DARK_SCHEME`/"
        "`LIGHT_SCHEME`/`DARK_QSS`/`LIGHT_QSS`/`STATE_COLORS`/`QSS`) from "
        "`.md3`/`proto_clean.ui.md3` OR `.theme`/`proto_clean.ui.theme` "
        "(aliased + wildcard forms included; module-alias attribute access, "
        "dynamic imports and runtime-constructed hex the documented scanner "
        "limits per the pre-gate's RT-m6/Arch-m2), allow-list = `theme.py` "
        "only (the rebinding owner; NO `semantic_colors.py` entry per the "
        "pre-gate's Arch-m4); the scanner proven live against synthetic "
        "offender source strings (never mutating the package) + the "
        "executed planted-import negative proof (a planted "
        "`from .md3 import DARK_SCHEME` in `tray.py` FAILS the lane; "
        "removed after, lane green); a non-vacuity lane pins that the "
        "scanner sees theme.py's real sanctioned imports; ships in v0.6.3"
    ),
    7: (
        "plan D1 — NEW `proto_clean/ui/semantic_colors.py` (the single "
        "sanctioned hex home: `LOAD_OK`/`LOAD_WARN`/`LOAD_HIGH`/"
        "`CHECKMARK_FG`/`TRACK_FALLBACK_DARK`/`TRACK_FALLBACK_LIGHT`, "
        "every value byte-identical to the six former literal sites; the "
        "module-contract lane pins exactly-six-constants + no imports) + "
        "`resources.py`'s six sites (`:36`, `:67`, `:72/74/76`, `:1189`) "
        "switched to the names (`bolt_icon`'s default bound at def time — "
        "the constant is semantic, never scheme-derived) + the AST hex ban "
        "in `tests/test_painter_allowlist.py` (shared scanner; docstrings "
        "excluded; `#`-forms 3/4/6/8 digits + bare-6 flagged; "
        "concatenation/`f\"#{x}\"`/bytes/int-literal construction classes "
        "the documented limits); `grep '\"#'` returns ZERO on the three "
        "modules; the executed planted-literal negative proof FAILS the "
        "lane; no visual change (same bytes — the suite's pixmap lanes "
        "green unedited); ships in v0.6.3"
    ),
    14: (
        "strip-then-lstrip + strict validation in `md3._hex_to_rgb` — the "
        "remainder must fullmatch 3- or 6-hex-digits, else `ValueError` "
        "naming the input class (empty / 0x-prefixed / negative / non-hex "
        "characters / wrong length); non-str input raises `TypeError`; 22 "
        "new lanes in `tests/test_md3.py` (the S1-closing hostile classes: "
        "embedded-ws `\"#2f 6d3f\"` now RAISES instead of misparsing to "
        "(47, 6, 211), negative channel raises, whitespace-padded forms "
        "now PARSE — the remediated lstrip-before-strip defect; valid "
        "`#0f8`/`#2F6D3F`/bare forms; the `scheme_from_seed` "
        "public-boundary lane with both behaviors pinned); the planted "
        "pre-S2.3 implementation FAILS 12 of the 22 lanes (negative proof "
        "executed); the plan §6.7 acceptance-example reconciliation "
        "recorded in the session log (strip-then-lstrip makes the padded "
        "seed PARSE — the plan's implementation spec and this row's own "
        "remedy wording govern over the acceptance example's "
        "padded-seed-raises wording); ships in v0.6.3"
    ),
}

lines = LEDGER.read_text(encoding="utf-8").splitlines(keepends=True)
out = []
hit = set()
for line in lines:
    replaced = False
    for num, res in RESOLUTIONS.items():
        prefix = "| {} | ".format(num)
        if line.startswith(prefix) and line.rstrip("\n").endswith("| S2 |"):
            body = line.rstrip("\n")
            assert body.endswith(" | S2 |"), body[-20:]
            core = body[: -len("| S2 |")].rstrip()  # keep finding+action cols
            # the deferred-action column ends right before " | S2 |"
            new_line = "{} RESOLVED at the S2.3 commit (2026-12-04{}): {} | {} |\n".format(
                core,
                ", one commit with #2/#7 per this row's own bundling instruction"
                if num == 14 else "",
                res,
                NEW_GATE,
            )
            out.append(new_line)
            hit.add(num)
            replaced = True
            break
    if not replaced:
        out.append(line)

assert hit == {2, 7, 14}, hit
LEDGER.write_text("".join(out), encoding="utf-8")
print("rows resolved:", sorted(hit))
