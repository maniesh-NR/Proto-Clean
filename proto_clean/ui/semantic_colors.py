"""Named semantic color constants for the runtime painters.

S2.3 / ledger #7 / plan D1: the load-bar traffic lights are SEMANTIC
traffic-light constants, not scheme colors — a "high load" bar must be
red regardless of the user's accent (the original tray-bug class was
THEME colors not following the scheme; the traffic lights deliberately
don't).  Routing them through ``effective_scheme()`` would be a
semantic regression, and scattering bare literals through
``resources.py`` keeps the future-edit trap finding #7 exists to close.

This module is the single sanctioned home for raw hex color values in
the painter runtime path: ``tests/test_painter_allowlist.py`` bans
hex-shaped string literals from ``ui/tray.py``, ``ui/main_window.py``
and ``ui/resources.py``; this module is deliberately OUTSIDE that scan
scope (plan §6.2/§9 — md3's own state-dot literals and theme.py's OS
accent probe tables are likewise out of scope this stage).
"""

LOAD_OK = "#22c55e"        # load < 50 %
LOAD_WARN = "#f59e0b"      # 50 % <= load < 75 %
LOAD_HIGH = "#ef4444"      # load >= 75 %
CHECKMARK_FG = "#ffffff"   # check overlay on the status icon's disc
TRACK_FALLBACK_DARK = "#262a33"    # no-scheme-resolved track (dark)
TRACK_FALLBACK_LIGHT = "#dfe3ea"   # no-scheme-resolved track (light)
