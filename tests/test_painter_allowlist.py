"""Painter allow-list enforcement (S2.3 — ledger #2 + #7, plan §6.2/§6.5/D1).

Two bans share this file and its scanner machinery:

1. **Accessor allow-list (ledger #2 / S2-R2):** runtime painters must
   consume scheme-derived state through the accessors
   (``effective_scheme`` / ``state_color`` / ``stylesheet_for`` /
   ``is_dark``), never by importing md3's ALWAYS-BRAND module
   constants (``DARK_SCHEME`` / ``LIGHT_SCHEME`` / ``DARK_QSS`` /
   ``LIGHT_QSS`` / ``STATE_COLORS`` / ``QSS``) — theme rebinds its own
   names when the seed changes, md3's never move, so an import-by-value
   capture goes stale (the theme.py docstring warning).  The only
   sanctioned importer is ``theme.py`` itself (the rebinding owner).
   ``PROTO_BRAND_SEED`` is a FIXED constant and always allowed.

2. **Raw-hex ban (ledger #7 / S2-R5):** the three painter modules
   (``tray.py``, ``main_window.py``, ``resources.py``) must not carry
   raw hex color literals in their runtime paths — the original tray
   bug class.  The single sanctioned home for hex values is
   ``proto_clean/ui/semantic_colors.py`` (plan D1), which is
   deliberately OUTSIDE this scan; md3's own state-dot literals and
   theme.py's OS-accent probe tables are likewise out of scope this
   stage (plan §9's deliberate boundary).

Known, documented scanner limits (plan §6.2, the pre-gate's
RT-m6/Arch-m2 remediation): module-alias attribute access
(``import proto_clean.ui.md3 as m`` + ``m.DARK_SCHEME``), dynamic
imports, and hex constructed at runtime (f-string interpolation,
concatenation, ``format``, bytes) are NOT flagged — extension to the
attribute-access class is available to a later gate.  A single-part
f-string containing a complete hex literal (``f"#22c55e"``) IS a
literal and IS flagged.  Bare six-digit strings are flagged (the
``_hex_to_rgb``-accepted form); bare three/four-digit strings are not
(English-word collisions: "Add", "Beef", …); a future legitimate
six-hex-letter word ("decade") would trip the lane and is resolved by
a reviewed edit, not by weakening the ban.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path

import pytest

import proto_clean.ui
from proto_clean.ui import semantic_colors

# --------------------------------------------------------------------------
# Scanner constants (plan §9: the six-name ban set + theme.py-only allow-list)
# --------------------------------------------------------------------------

BANNED_SCHEME_NAMES = frozenset({
    "DARK_SCHEME",
    "LIGHT_SCHEME",
    "DARK_QSS",
    "LIGHT_QSS",
    "STATE_COLORS",
    "QSS",
})

#: the only ``proto_clean/ui/`` module sanctioned to import the six
#: scheme-derived names — the rebinding owner.  No ``semantic_colors.py``
#: entry: it imports none of the six names, and a vacuous entry would
#: open a drift door (the pre-gate's Arch-m4 remediation).
IMPORT_ALLOWLIST = frozenset({"theme.py"})

#: ImportFrom sources whose by-value capture of scheme-derived names is
#: stale (md3 directly, or theme's re-exports — equally stale by value).
_SCHEME_SOURCE_MODULES = frozenset({
    "md3", "proto_clean.ui.md3",
    "theme", "proto_clean.ui.theme",
})

#: the painter runtime-path modules covered by the raw-hex ban (ledger #7).
PAINTER_MODULES = ("tray.py", "main_window.py", "resources.py")

#: hex-shaped color string literal: ``#`` + 3/4/6/8 hex digits (the Qt
#: QColor forms) or a bare six-digit group (the ``_hex_to_rgb`` form).
_HEX_COLOR_RE = re.compile(
    r"#[0-9a-fA-F]{3,4}|#[0-9a-fA-F]{6}|#[0-9a-fA-F]{8}|[0-9a-fA-F]{6}"
)

_UI_DIR = Path(proto_clean.ui.__file__).resolve().parent


def _ui_module_sources():
    """Yield ``(module_name, source_text)`` for every proto_clean/ui module."""
    for path in sorted(_UI_DIR.glob("*.py")):
        yield path.name, path.read_text(encoding="utf-8")


def find_banned_scheme_imports(source: str):
    """Yield ``(imported_name, lineno)`` for stale-capturing imports.

    Flags ``ast.ImportFrom`` nodes sourcing any of the six scheme-derived
    names from md3/theme (relative or absolute spelling), including
    aliased imports (``as`` still captures the value) and wildcard
    imports (``from .md3 import *`` sources all six).  Attribute access
    (``from . import md3`` + ``md3.DARK_SCHEME``) and dynamic imports
    are the documented non-targets.
    """
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if not isinstance(node, ast.ImportFrom):
            continue
        if node.module not in _SCHEME_SOURCE_MODULES:
            continue
        for alias in node.names:
            if alias.name == "*":
                yield ("*", node.lineno)
            elif alias.name in BANNED_SCHEME_NAMES:
                yield (alias.name, node.lineno)


def _docstring_node_ids(tree: ast.AST):
    """Ids of the docstring ``Constant`` nodes (module/class/def first
    statements) — documentation, not runtime literals."""
    ids = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef,
                             ast.FunctionDef, ast.AsyncFunctionDef)):
            body = node.body
            if (body and isinstance(body[0], ast.Expr)
                    and isinstance(body[0].value, ast.Constant)
                    and isinstance(body[0].value.value, str)):
                ids.add(id(body[0].value))
    return ids


def find_raw_hex_literals(source: str):
    """Yield ``(literal_value, lineno)`` for hex-shaped color literals.

    Docstrings are excluded (documentation).  ``ast.walk`` reaches the
    constant parts of f-strings, so a complete literal disguised as a
    single-part f-string (``f"#22c55e"``) is flagged, while genuinely
    constructed hex (``f"#{x}"``, ``"#22" + "c55e"``) is not — the
    documented runtime-construction limit.
    """
    tree = ast.parse(source)
    doc_ids = _docstring_node_ids(tree)
    for node in ast.walk(tree):
        if (isinstance(node, ast.Constant)
                and isinstance(node.value, str)
                and id(node) not in doc_ids
                and _HEX_COLOR_RE.fullmatch(node.value)):
            yield (node.value, node.lineno)


# --------------------------------------------------------------------------
# Ledger #2 / S2-R2 — the accessor allow-list
# --------------------------------------------------------------------------

def test_runtime_painters_import_only_sanctioned_scheme_names():
    """Every proto_clean/ui module importing the six scheme-derived
    names must be the allow-listed rebinding owner (theme.py)."""
    offenders = {}
    for name, source in _ui_module_sources():
        bad = list(find_banned_scheme_imports(source))
        if bad and name not in IMPORT_ALLOWLIST:
            offenders[name] = bad
    assert not offenders, (
        "modules outside the allow-list {} import scheme-derived "
        "constants by value (stale-capture class, ledger #2): "
        "{}".format(sorted(IMPORT_ALLOWLIST), offenders))


def test_allowlist_scan_is_not_vacuous():
    """The scanner must actually see theme.py's sanctioned imports —
    a broken scanner returning nothing everywhere must fail here."""
    theme_src = (_UI_DIR / "theme.py").read_text(encoding="utf-8")
    found = {name for name, _ in find_banned_scheme_imports(theme_src)}
    assert {"DARK_SCHEME", "LIGHT_SCHEME",
            "DARK_QSS", "LIGHT_QSS"} <= found, found


@pytest.mark.parametrize("source,expected", [
    ("from .md3 import DARK_SCHEME\n", "DARK_SCHEME"),
    ("from .md3 import LIGHT_QSS as LQ\n", "LIGHT_QSS"),
    ("from proto_clean.ui.md3 import STATE_COLORS\n", "STATE_COLORS"),
    ("from .theme import DARK_SCHEME\n", "DARK_SCHEME"),
    ("from proto_clean.ui.theme import QSS\n", "QSS"),
    ("from .theme import STATE_COLORS, other_name\n", "STATE_COLORS"),
    ("from .md3 import *\n", "*"),
])
def test_import_scanner_flags_synthetic_offenders(source, expected):
    """Negative proof: the scanner demonstrably flags synthetic
    offenders — asserted against AST source strings, never by mutating
    the package (plan §6.2)."""
    found = [name for name, _ in find_banned_scheme_imports(source)]
    assert expected in found, (source, found)


@pytest.mark.parametrize("source", [
    "from .theme import effective_scheme, state_color, is_dark\n",
    "from .theme import stylesheet_for\n",
    "from .theme import apply_saved_theme, effective_theme\n",
    "from .md3 import PROTO_BRAND_SEED\n",
    "from .semantic_colors import LOAD_OK, LOAD_WARN\n",
    "from . import resources\n",
    "import proto_clean.ui.md3 as m\n",
])
def test_import_scanner_allows_sanctioned_imports(source):
    """The accessor surface and fixed constants import freely; the
    attribute-access spellings are the documented non-targets."""
    assert list(find_banned_scheme_imports(source)) == [], source


# --------------------------------------------------------------------------
# Ledger #7 / S2-R5 — the raw-hex ban in painter runtime paths
# --------------------------------------------------------------------------

def test_painter_runtime_paths_free_of_raw_hex_literals():
    """tray.py / main_window.py / resources.py carry zero hex-shaped
    color literals — semantic_colors.py is the single sanctioned home."""
    offenders = {}
    for name in PAINTER_MODULES:
        source = (_UI_DIR / name).read_text(encoding="utf-8")
        bad = list(find_raw_hex_literals(source))
        if bad:
            offenders[name] = bad
    assert not offenders, (
        "raw hex color literals in painter runtime paths (ledger #7 — "
        "route them through proto_clean/ui/semantic_colors.py): "
        "{}".format(offenders))


@pytest.mark.parametrize("source", [
    'X = "#22c55e"\n',
    'X = QColor("#2f6d3f")\n',
    'X = f"#22c55e"\n',
    'X = "262a33"\n',
    'X = "#0f8"\n',
    'X = "#80ffffff"\n',
])
def test_hex_scanner_flags_synthetic_offenders(source):
    """Negative proof: each planted-literal form is flagged (plan D1
    criterion 3 — the lane must FAIL when a hex literal is planted)."""
    assert list(find_raw_hex_literals(source)), source


@pytest.mark.parametrize("source", [
    'X = "Add"\n',
    'X = "Beef"\n',
    'X = "#401k"\n',
    'X = "#" + code\n',
    'X = "#22" + "c55e"\n',
    'X = f"#{part}"\n',
    'X = b"#22c55e"\n',
    'X = 0x22c55e\n',
    'X = "iVBORw0KGgoAAAANSUhEUgAAAQAAAAEACAYAAABccqhm"\n',
])
def test_hex_scanner_ignores_documented_non_targets(source):
    """Bare 3/4-char words, non-hex shapes, and the documented
    construction/bytes/int-literal evasion classes are not flagged."""
    assert list(find_raw_hex_literals(source)) == [], source


def test_hex_scanner_ignores_docstrings():
    source = '"""Docs may legitimately show "#2f6d3f" examples."""\nX = 1\n'
    assert list(find_raw_hex_literals(source)) == []


# --------------------------------------------------------------------------
# Plan D1 criterion 2 — the semantic-constants module contract
# --------------------------------------------------------------------------

def test_semantic_colors_module_holds_only_the_six_named_constants():
    """semantic_colors.py is exactly the six byte-identical named
    constants plus its docstring — no imports, no drift."""
    source = (Path(semantic_colors.__file__).resolve()
              .read_text(encoding="utf-8"))
    tree = ast.parse(source)
    for node in ast.walk(tree):
        assert not isinstance(node, (ast.Import, ast.ImportFrom)), \
            "semantic_colors.py must import nothing (plan D1)"
    constants = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                assert isinstance(target, ast.Name), ast.dump(target)
                assert isinstance(node.value, ast.Constant), ast.dump(node)
                constants[target.id] = node.value.value
        else:
            assert isinstance(node, ast.Expr), \
                "only docstring + constants allowed (plan D1)"
    assert constants == {
        "LOAD_OK": "#22c55e",
        "LOAD_WARN": "#f59e0b",
        "LOAD_HIGH": "#ef4444",
        "CHECKMARK_FG": "#ffffff",
        "TRACK_FALLBACK_DARK": "#262a33",
        "TRACK_FALLBACK_LIGHT": "#dfe3ea",
    }, constants
