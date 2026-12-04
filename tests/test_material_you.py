"""Material You (dynamic color) tests: settings persistence, hex
normalization, seed resolution (brand / system / custom), OS accent
detection, scheme regeneration, and the settings-dialog wiring.

The theme module's scheme constants (DARK_SCHEME, DARK_QSS, STATE_COLORS,
…) are module-level for backward compatibility, but they are REBOUND when
the seed changes — so every test that reseeds must restore the brand seed
afterwards (the ``restore_brand`` fixture) or test-ordering breaks the
existing hardcoded-color tests in test_theme.py / test_md3.py.
"""

import json
import os

import pytest

from proto_clean import settings as S

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

BRAND = "#2f6d3f"


@pytest.fixture(autouse=True)
def restore_brand():
    """Restore the brand seed + accent state after EVERY test in this
    module (autouse — the reseedable module state must never leak into
    other test files' hardcoded-color assertions, regardless of which
    tests opt in). Since S2.4 this also resets the system-accent probe
    cache and the theme-listener registry (the same isolation contract,
    extended to the new module state)."""
    from proto_clean.ui import theme as T
    yield T
    T._accent_source = "brand"
    T._accent_custom = BRAND
    T._clear_system_accent_cache()
    del T._theme_listeners[:]
    T._regenerate(BRAND)


# ------------------------------------------------------------ hex normalize
def test_normalize_hex_accepts_forms():
    from proto_clean.settings import normalize_hex_color

    assert normalize_hex_color("#2f6d3f") == "#2f6d3f"
    assert normalize_hex_color("2F6D3F") == "#2f6d3f"
    assert normalize_hex_color("  #b3261e ") == "#b3261e"
    assert normalize_hex_color("#f80") == "#ff8800"      # 3-digit expand
    assert normalize_hex_color("f80") == "#ff8800"


def test_normalize_hex_rejects_garbage():
    from proto_clean.settings import normalize_hex_color

    for bad in ("", "#12345", "#1234567", "#gggggg", "rgb(1,2,3)",
                None, 42, "#2f6d3g"):
        assert normalize_hex_color(bad) == BRAND


# ----------------------------------------------------------------- settings
def test_accent_defaults(tmp_path, monkeypatch):
    monkeypatch.setattr(S, "SETTINGS_FILE", tmp_path / "settings.json")
    s = S.load_settings()
    assert s.accent_source == "brand"
    assert s.accent_color == BRAND


def test_accent_roundtrip(tmp_path, monkeypatch):
    monkeypatch.setattr(S, "SETTINGS_FILE", tmp_path / "settings.json")
    S.update(accent_source="custom", accent_color="#b3261e")
    s = S.load_settings()
    assert s.accent_source == "custom"
    assert s.accent_color == "#b3261e"
    S.update(accent_source="system")
    assert S.load_settings().accent_source == "system"


def test_accent_invalid_values_fall_back(tmp_path, monkeypatch):
    monkeypatch.setattr(S, "SETTINGS_FILE", tmp_path / "settings.json")
    (tmp_path / "settings.json").write_text(json.dumps(
        {"accent_source": "neon", "accent_color": "zzz"}))
    s = S.load_settings()
    assert s.accent_source == "brand"
    assert s.accent_color == BRAND


def test_legacy_settings_without_accent_keys(tmp_path, monkeypatch):
    """Pre-Material-You settings files load with the brand defaults."""
    monkeypatch.setattr(S, "SETTINGS_FILE", tmp_path / "settings.json")
    (tmp_path / "settings.json").write_text(json.dumps(
        {"username": "x", "theme": "light"}))
    s = S.load_settings()
    assert s.accent_source == "brand"
    assert s.accent_color == BRAND
    assert s.theme == "light"


def test_update_normalizes_hex_before_save(tmp_path, monkeypatch):
    monkeypatch.setattr(S, "SETTINGS_FILE", tmp_path / "settings.json")
    S.update(accent_source="custom", accent_color="B3261E")
    raw = json.loads((tmp_path / "settings.json").read_text())
    assert raw["accent_color"] == "#b3261e"


# ------------------------------------------------------------ seed resolution
def test_set_accent_sources(restore_brand):
    from proto_clean.ui import theme as T

    assert T.set_accent("custom", "#0a84ff") == "#0a84ff"
    assert T.accent_source() == "custom"
    assert T.set_accent("brand") == BRAND
    assert T.accent_source() == "brand"
    # unknown source -> brand
    assert T.set_accent("neon") == BRAND
    assert T.accent_source() == "brand"
    # custom without a stored hex -> last custom seed kept/normalized
    T.set_accent("custom", "nope")            # normalized to brand
    assert T._resolve_seed() == BRAND


def test_set_accent_system_probes_os(restore_brand, monkeypatch):
    from proto_clean.ui import theme as T

    monkeypatch.setattr(T, "system_accent_color", lambda: "#3584e4")
    assert T.set_accent("system") == "#3584e4"
    # probe failure -> brand fallback
    monkeypatch.setattr(T, "system_accent_color", lambda: None)
    assert T.set_accent("system") == BRAND


def test_regenerate_changes_schemes_and_qss(restore_brand):
    from proto_clean.ui import theme as T

    brand_primary = T.DARK_SCHEME.primary
    brand_qss = T.DARK_QSS
    T.set_accent("custom", "#b3261e")
    T._regenerate("#b3261e")
    assert T.effective_seed() == "#b3261e"
    assert T.DARK_SCHEME.primary != brand_primary
    assert T.DARK_QSS != brand_qss
    # the alias stays in sync with the rebound constant
    assert T.QSS is T.DARK_QSS
    # both light and dark derive from the same seed
    from proto_clean.ui.md3 import scheme_from_seed
    assert T.DARK_SCHEME == scheme_from_seed("#b3261e", True)
    assert T.LIGHT_SCHEME == scheme_from_seed("#b3261e", False)


def test_state_color_accessor_follows_seed(restore_brand):
    from proto_clean.ui import theme as T

    brand = T.state_color("connected")
    T._regenerate("#b3261e")
    # label text is seed-independent, the color is derived
    assert T.state_color("connected")[1] == brand[1]
    assert isinstance(T.state_color("connected")[0], str)
    assert T.state_color("unknown-state")[0] == "#9aa3b2"


# ---------------------------------------------------------- OS accent probes
def test_linux_gnome_accent(monkeypatch):
    from proto_clean.ui import theme as T

    monkeypatch.setattr(T, "_run_cmd",
                        lambda argv, timeout=2.0: "'blue'\n")
    assert T._linux_accent_color() == "#3584e4"
    monkeypatch.setattr(T, "_run_cmd", lambda argv, timeout=2.0: "'teal'\n")
    assert T._linux_accent_color() == "#2190a4"
    # unknown name / empty output
    monkeypatch.setattr(T, "_run_cmd", lambda argv, timeout=2.0: "'neon'\n")
    assert T._linux_accent_color() is None
    monkeypatch.setattr(T, "_run_cmd", lambda argv, timeout=2.0: "")
    assert T._linux_accent_color() is None


def test_macos_highlight_color(monkeypatch):
    from proto_clean.ui import theme as T

    monkeypatch.setattr(
        T, "_run_cmd",
        lambda argv, timeout=2.0: "0.780392 0.882353 0.980392 \n")
    assert T._macos_accent_color() == "#c7e1fa"
    # AppleAccentColor index fallback
    monkeypatch.setattr(
        T, "_run_cmd",
        lambda argv, timeout=2.0: "4" if "Accent" in argv[-1] else "")
    assert T._macos_accent_color() == "#0a84ff"


def test_windows_dwm_accent(monkeypatch):
    from proto_clean.ui import theme as T

    reg_out = ("HKEY_CURRENT_USER\\Software\\Microsoft\\Windows\\DWM\n"
               "    AccentColor    REG_DWORD    0xffd2691e\n")
    monkeypatch.setattr(T, "_run_cmd", lambda argv, timeout=2.0: reg_out)
    # 0xffd2691e = ABGR -> R=1e G=69 B=d2
    assert T._windows_accent_color() == "#1e69d2"
    monkeypatch.setattr(T, "_run_cmd", lambda argv, timeout=2.0: "")
    assert T._windows_accent_color() is None


def test_run_cmd_swallow_errors():
    from proto_clean.ui import theme as T

    assert T._run_cmd(["/definitely/not/a/program"]) == ""


# ------------------------------------------------------------- apply + saved
def test_apply_saved_theme_reads_settings(restore_brand, monkeypatch,
                                          tmp_path):
    from proto_clean.qtcompat import qt_available

    if not qt_available():
        pytest.skip("no Qt binding available in this environment")
    from proto_clean.qtcompat import QApplication
    from proto_clean.ui import theme as T

    monkeypatch.setattr(S, "SETTINGS_FILE", tmp_path / "settings.json")
    S.update(accent_source="custom", accent_color="#0a84ff", theme="dark")
    app = QApplication.instance() or QApplication([])
    eff = T.apply_saved_theme(app)
    assert eff == "dark"
    assert T.effective_seed() == "#0a84ff"
    # the QSS really was regenerated from the blue seed
    from proto_clean.ui.md3 import scheme_from_seed
    assert T.DARK_SCHEME == scheme_from_seed("#0a84ff", True)
    assert app.styleSheet() == T.DARK_QSS
    S.update(accent_source="brand")
    T.apply_saved_theme(app)
    assert T.effective_seed() == BRAND


def test_apply_theme_explicit_seed_overrides(restore_brand, monkeypatch,
                                             tmp_path):
    from proto_clean.qtcompat import qt_available

    if not qt_available():
        pytest.skip("no Qt binding available in this environment")
    from proto_clean.qtcompat import QApplication
    from proto_clean.ui import theme as T

    monkeypatch.setattr(S, "SETTINGS_FILE", tmp_path / "settings.json")
    S.update(accent_source="brand")
    app = QApplication.instance() or QApplication([])
    T.apply_theme(app, "light", seed="#b3261e")
    assert T.effective_seed() == "#b3261e"
    assert app.styleSheet() == T.LIGHT_QSS
    # invalid explicit seed -> normalized back to brand
    T.apply_theme(app, "dark", seed="garbage")
    assert T.effective_seed() == BRAND


def test_stylesheet_for_tracks_active_seed(restore_brand):
    from proto_clean.ui import theme as T

    T._regenerate("#0a84ff")
    assert T.stylesheet_for("dark") is T.DARK_QSS
    assert T.stylesheet_for("light") is T.LIGHT_QSS


# ------------------------------------------------- live restyle (G1-iter3)
def test_live_restyle_repaints_painted_surfaces(restore_brand):
    """A live theme/accent change must repaint the status dot, the tray
    icon AND the table — not just the QSS (G1-iter3, Architect major
    #3: the dot and tray only repainted on VPN state transitions, so a
    mid-session accent change left them painted with the previous seed).
    """
    from proto_clean.qtcompat import qt_available

    if not qt_available():
        pytest.skip("no Qt binding available in this environment")
    from proto_clean.qtcompat import QApplication
    app = QApplication.instance() or QApplication([])  # noqa: F841 (QPixmap needs it)

    import types
    from proto_clean.ui import resources
    from proto_clean.ui.main_window import MainWindow
    from proto_clean.ui.theme import state_color

    calls = []
    fake = types.SimpleNamespace(
        controller=types.SimpleNamespace(
            state=types.SimpleNamespace(value="connected"),
            state_detail="via WireGuard"),
        status_dot=types.SimpleNamespace(
            setPixmap=lambda pix: calls.append(("dot", pix))),
        tray=types.SimpleNamespace(
            _on_state=lambda s, d: calls.append(("tray", s, d))),
        _refresh_table=lambda: calls.append(("table",)),
    )

    MainWindow._restyle(fake)

    kinds = [c[0] for c in calls]
    assert kinds == ["dot", "tray", "table"], kinds
    # the dot is repainted from the CURRENT state color (seed-aware)
    expected = resources.status_dot(state_color("connected")[0], 14)
    got = [c[1] for c in calls if c[0] == "dot"][0]
    assert got.toImage() == expected.toImage()
    # the tray is poked with the current state + detail
    assert ("tray", "connected", "via WireGuard") in calls


def test_live_restyle_without_tray(restore_brand):
    """_restyle must not crash when the tray has not been created yet."""
    from proto_clean.qtcompat import qt_available

    if not qt_available():
        pytest.skip("no Qt binding available in this environment")
    from proto_clean.qtcompat import QApplication
    app = QApplication.instance() or QApplication([])  # noqa: F841

    import types
    from proto_clean.ui.main_window import MainWindow

    calls = []
    fake = types.SimpleNamespace(
        controller=types.SimpleNamespace(
            state=types.SimpleNamespace(value="logged_out"),
            state_detail=""),
        status_dot=types.SimpleNamespace(
            setPixmap=lambda pix: calls.append(("dot", pix))),
        _refresh_table=lambda: calls.append(("table",)),
    )  # NOTE: no `tray` attribute — pre-tray window state

    MainWindow._restyle(fake)
    assert [c[0] for c in calls] == ["dot", "table"]


def test_change_theme_routes_through_restyle(restore_brand, monkeypatch,
                                             tmp_path):
    """The Theme-menu path must call _restyle (dot + tray + table), not
    just _refresh_table (G1-iter3 wiring contract)."""
    from proto_clean.qtcompat import qt_available

    if not qt_available():
        pytest.skip("no Qt binding available in this environment")
    from proto_clean.qtcompat import QApplication
    app = QApplication.instance() or QApplication([])  # noqa: F841

    import types
    import proto_clean.ui.main_window as MW
    from proto_clean.ui.main_window import MainWindow

    monkeypatch.setattr(S, "SETTINGS_FILE", tmp_path / "settings.json")
    monkeypatch.setattr(MW, "update", lambda **kw: None)
    monkeypatch.setattr(MW, "apply_saved_theme", lambda app: "dark")

    calls = []
    fake = types.SimpleNamespace(
        _restyle=lambda: calls.append("restyle"),
        statusBar=lambda: types.SimpleNamespace(
            showMessage=lambda *a, **k: calls.append("status")))

    MainWindow._change_theme(fake, "dark")

    assert "restyle" in calls, "_change_theme must repaint painted surfaces"
    assert "status" in calls


# ================================ S2.4 (ledger #3 / S2-R3): accent-probe
# caching, invalidation and the `_restyle` listener wiring (plan D4).
# Cache contract: "system" probes the OS ONCE per invalidation epoch
# and serves the cache; exactly two invalidation points — set_accent
# ("system") [the settings re-apply path, D4 criterion 2] and
# _on_scheme_changed [the flip path, D4 criterion 3]. Legacy legs
# (Qt < 6.5, no colorSchemeChanged) never invalidate at runtime — the
# specified semantics; a settings re-apply picks up a changed accent.
# Registry contract: weak entries, purged when dead, duplicate-safe,
# exception-isolated; MainWindow.__init__ registers self._restyle.


def test_system_seed_probes_once_then_cache(restore_brand, monkeypatch):
    """D4 criterion 1 (resolve level): the initial probe runs once;
    repeated resolves are cache hits."""
    from proto_clean.ui import theme as T

    probes = []
    monkeypatch.setattr(T, "system_accent_color",
                        lambda: probes.append(1) or "#3584e4")
    T._clear_system_accent_cache()
    assert T._resolve_seed("system") == "#3584e4"
    assert T._resolve_seed("system") == "#3584e4"
    assert T._resolve_seed("system") == "#3584e4"
    assert len(probes) == 1                    # ONE probe, then the cache


def test_set_accent_system_applies_once_probe(restore_brand, monkeypatch):
    """D4 criterion 1 verbatim: set_accent("system") + apply_theme x2 in
    sequence -> exactly ONE probe (the applies serve the cache)."""
    from proto_clean.qtcompat import qt_available

    if not qt_available():
        pytest.skip("no Qt binding available in this environment")
    from proto_clean.qtcompat import QApplication
    from proto_clean.ui import theme as T

    app = QApplication.instance() or QApplication([])  # noqa: F841
    probes = []
    monkeypatch.setattr(T, "system_accent_color",
                        lambda: probes.append(1) or "#3584e4")
    T.set_accent("system")
    assert len(probes) == 1                    # probed during set_accent
    T.apply_theme(app, "system")
    T.apply_theme(app, "system")
    assert len(probes) == 1                    # both applies: cache-served
    assert T.effective_seed() == "#3584e4"
    T.apply_theme(app, "dark")


def test_set_accent_system_reprobes_during_call(restore_brand, monkeypatch):
    """D4 criterion 2: a stale cache is re-probed at set_accent("system")
    ITSELF — the counter increments DURING the call; resolves after it
    serve the fresh cache (0 probes). A changed OS accent (the relevant
    input) is picked up at the next set_accent("system")."""
    from proto_clean.ui import theme as T

    probes = []
    monkeypatch.setattr(T, "system_accent_color",
                        lambda: probes.append(1) or "#3584e4")
    assert T.set_accent("system") == "#3584e4"
    assert len(probes) == 1                    # probed during the call
    assert T._resolve_seed() == "#3584e4"
    assert len(probes) == 1                    # cache served
    # the OS accent changed underneath the cached value:
    monkeypatch.setattr(T, "system_accent_color",
                        lambda: probes.append(1) or "#b3261e")
    assert T.set_accent("system") == "#b3261e"  # re-probe DURING the call
    assert len(probes) == 2
    assert T._resolve_seed() == "#b3261e"       # fresh cache served
    assert len(probes) == 2


def test_system_probe_none_cached_brand_fallback(restore_brand,
                                                  monkeypatch):
    """A None probe result is CACHED (probed flag set): the brand
    fallback is served without re-probing until an invalidation point;
    the next set_accent("system") re-probes (invalidation point (i))."""
    from proto_clean.ui import theme as T

    probes = []
    monkeypatch.setattr(T, "system_accent_color",
                        lambda: probes.append(1) or None)
    assert T.set_accent("system") == BRAND
    assert T._resolve_seed() == BRAND
    assert len(probes) == 1                    # None cached, not re-probed
    assert T.set_accent("system") == BRAND     # invalidation -> re-probe
    assert len(probes) == 2


def test_non_system_sources_keep_cache(restore_brand, monkeypatch):
    """brand/custom/invalid set_accent calls never invalidate the system
    cache (no probe, no cache drop); switching back to system re-probes
    (invalidation point (i) fires only for the system source)."""
    from proto_clean.ui import theme as T

    probes = []
    monkeypatch.setattr(T, "system_accent_color",
                        lambda: probes.append(1) or "#3584e4")
    T.set_accent("system")
    assert len(probes) == 1
    T.set_accent("brand")
    T.set_accent("custom", "#0a84ff")
    assert T._resolve_seed() == "#0a84ff"      # custom served, no probe
    assert len(probes) == 1                    # cache untouched
    T.set_accent("neon")                       # invalid -> brand, no probe
    assert T._resolve_seed() == BRAND
    assert len(probes) == 1                    # cache still untouched
    T.set_accent("system")                     # back to system: re-probe
    assert len(probes) == 2
    assert T._resolve_seed() == "#3584e4"


def test_on_scheme_changed_invalidates_cache(restore_brand, monkeypatch):
    """D4 criterion 3 (the NAMED mechanism): _on_scheme_changed IS
    invalidation point (ii) — called directly under a QApplication, it
    clears the cache (the re-probe happens BEFORE the re-apply) and the
    following resolves serve the fresh cache."""
    from proto_clean.qtcompat import qt_available

    if not qt_available():
        pytest.skip("no Qt binding available in this environment")
    from proto_clean.qtcompat import QApplication
    from proto_clean.ui import theme as T

    app = QApplication.instance() or QApplication([])  # noqa: F841
    monkeypatch.setattr(T, "system_prefers_dark", lambda: True)
    probes = []
    monkeypatch.setattr(T, "system_accent_color",
                        lambda: probes.append(1) or "#3584e4")
    T.set_accent("system")
    T.apply_theme(app, "system")
    assert len(probes) == 1
    T._on_scheme_changed()                     # the flip path
    assert len(probes) == 2                    # invalidated + re-probed
    assert T.effective_seed() == "#3584e4"
    assert T._resolve_seed() == "#3584e4"      # fresh cache served
    assert len(probes) == 2
    T.apply_theme(app, "dark")


def test_scheme_flip_notifies_listener(restore_brand, monkeypatch):
    """D4 criterion 4: register a listener, trigger the scheme-flip
    path, assert the listener ran — while apply alone must NOT notify
    (the registry fires only on the flip path)."""
    from proto_clean.qtcompat import qt_available

    if not qt_available():
        pytest.skip("no Qt binding available in this environment")
    from proto_clean.qtcompat import QApplication
    from proto_clean.ui import theme as T

    app = QApplication.instance() or QApplication([])  # noqa: F841
    monkeypatch.setattr(T, "system_prefers_dark", lambda: True)
    monkeypatch.setattr(T, "system_accent_color", lambda: "#3584e4")
    calls = []

    def on_flip():
        calls.append(1)

    assert T.add_theme_listener(on_flip) is True
    T.apply_theme(app, "system")
    assert calls == []                         # apply alone: no notify
    T._on_scheme_changed()
    assert calls == [1]                        # the flip notified
    T._on_scheme_changed()
    assert calls == [1, 1]                     # every flip notifies
    T.apply_theme(app, "dark")


def _fake_controller():
    """A controller namespace satisfying MainWindow.__init__/
    _build_ui/_wire_signals (construction only — no signal is emitted,
    the startup QTimer never fires without an event loop)."""
    import types

    return types.SimpleNamespace(
        state=types.SimpleNamespace(value="logged_out"),
        state_detail="",
        is_guest=lambda: True,
        session=types.SimpleNamespace(user_plan_hint=None),
        refresh_servers_async=lambda: None,
        connect_async=lambda sid=None: None,
        disconnect_async=lambda: None,
        login_async=lambda: None,
        login_guest_async=lambda: None,
        reload_settings=lambda: None,
        blocklist_entries=lambda: [],
        add_blocklist_async=lambda name: None,
        remove_blocklist_async=lambda name: None,
        set_blocklist_enabled_async=lambda name, on: None,
        update_blocklists_async=lambda: None,
    )


def test_mainwindow_registers_restyle_and_flip_reaches_it(
        restore_brand, monkeypatch, tmp_path):
    """The production wiring (G1-iter4 A-m9, the third restyle path):
    MainWindow.__init__ registers self._restyle in the theme registry —
    a system scheme flip must reach the LIVE window's _restyle."""
    from proto_clean.qtcompat import qt_available

    if not qt_available():
        pytest.skip("no Qt binding available in this environment")
    from proto_clean.qtcompat import QApplication
    from proto_clean.ui import theme as T
    from proto_clean.ui.main_window import MainWindow

    app = QApplication.instance() or QApplication([])  # noqa: F841
    monkeypatch.setattr(S, "SETTINGS_FILE", tmp_path / "settings.json")
    S.update(theme="system", accent_source="system")
    monkeypatch.setattr(T, "system_prefers_dark", lambda: True)
    monkeypatch.setattr(T, "system_accent_color", lambda: "#3584e4")

    restyled = []
    monkeypatch.setattr(MainWindow, "_restyle",
                        lambda self: restyled.append(self))

    window = MainWindow(_fake_controller())   # registers the bound _restyle
    live = [r() for r in T._theme_listeners]
    assert any(getattr(l, "__self__", None) is window for l in live), \
        "MainWindow.__init__ must register self._restyle"
    T.apply_theme(app, "system")              # system mode, deterministically
    assert restyled == []                      # apply alone: no flip yet

    T._on_scheme_changed()                     # the system light/dark flip
    assert restyled == [window]                # the live window restyled

    window.close()
    T.apply_theme(app, "dark")


def test_registry_duplicate_registration_noop(restore_brand, monkeypatch):
    """Duplicate prevention: registering the same listener twice is a
    no-op — a single flip invokes it exactly once."""
    from proto_clean.ui import theme as T

    calls = []

    class Recorder:
        def on_flip(self):
            calls.append(1)

    rec = Recorder()
    assert T.add_theme_listener(rec.on_flip) is True
    assert T.add_theme_listener(rec.on_flip) is False   # duplicate: no-op
    T._notify_theme_listeners()
    assert calls == [1]                        # invoked exactly ONCE


def test_registry_dead_listener_purged(restore_brand, monkeypatch):
    """D4 criterion 8 (WeakMethod purge): a listener bound to a window
    that is then destroyed (del + gc.collect) is NOT invoked by a later
    flip and raises nothing."""
    import gc
    from proto_clean.ui import theme as T

    calls = []

    class Recorder:
        def on_flip(self):
            calls.append(1)

    rec = Recorder()
    T.add_theme_listener(rec.on_flip)
    assert len(T._theme_listeners) == 1
    del rec
    gc.collect()
    T._notify_theme_listeners()                # must not raise
    assert calls == []                         # dead listener NOT invoked
    assert len(T._theme_listeners) == 0        # ... and purged


def test_registry_raising_listener_dropped(restore_brand, monkeypatch):
    """D4 criterion 9 (exception isolation): each listener runs under
    try/except — a raising listener (incl. the Qt-C++-deleted-widget
    RuntimeError class) is DROPPED, the other listeners still run, and
    the flip path continues without raising."""
    from proto_clean.ui import theme as T

    calls = []

    class Raising:
        def on_flip(self):
            raise RuntimeError(
                "Internal C++ object (simulated deleted widget) deleted")

    class Fine:
        def on_flip(self):
            calls.append("fine")

    bad, good = Raising(), Fine()
    T.add_theme_listener(bad.on_flip)
    T.add_theme_listener(good.on_flip)
    T._notify_theme_listeners()                # must NOT raise
    assert calls == ["fine"]                   # the flip path continued
    T._notify_theme_listeners()                # bad was DROPPED
    assert calls == ["fine", "fine"]
    live = [r() for r in T._theme_listeners]
    assert not any(getattr(l, "__self__", None) is bad for l in live)


def test_add_theme_listener_rejects_non_callable(restore_brand):
    """Predictable rejection: a non-callable registration raises
    TypeError (no silent dead entry in the registry)."""
    from proto_clean.ui import theme as T

    for bad in ("not-callable", None, 42):
        with pytest.raises(TypeError):
            T.add_theme_listener(bad)


def test_legacy_leg_registry_inert(restore_brand, monkeypatch):
    """D4 criterion 5 (legacy legs, Qt < 6.5): with no
    colorSchemeChanged signal, _update_scheme_listener never wires the
    flip path — the registry is inert at runtime (nothing fires it; a
    settings re-apply is the only invalidation). Headless via fakes."""
    from proto_clean.ui import theme as T

    class LegacyHints:                         # Qt < 6.5: no signal
        pass

    class LegacyApp:
        def styleHints(self):
            return LegacyHints()

    monkeypatch.setattr(T, "_requested", "system")
    monkeypatch.setattr(T, "_scheme_connected", False)
    T._update_scheme_listener(LegacyApp())
    assert T._scheme_connected is False        # never wired

    calls = []

    class Recorder:
        def on_flip(self):
            calls.append(1)

    rec = Recorder()
    T.add_theme_listener(rec.on_flip)
    # No signal -> no flip -> the listener is never invoked at runtime;
    # only an explicit notify (the Qt >= 6.5 flip path) reaches it.
    assert calls == []
    T._notify_theme_listeners()
    assert calls == [1]                        # the registry itself works


def test_scheme_signal_wired_once_and_disconnected(restore_brand,
                                                    monkeypatch):
    """The flip signal wiring is duplicate-safe: consecutive applies in
    system mode connect ONCE (the _scheme_connected guard), and leaving
    system mode disconnects. Headless via fakes (no QApplication)."""
    from proto_clean.ui import theme as T

    class FakeSignal:
        def __init__(self):
            self.connected = []
            self.disconnected = []

        def connect(self, fn):
            self.connected.append(fn)

        def disconnect(self, fn):
            self.disconnected.append(fn)

    class ModernHints:                         # Qt >= 6.5 leg
        def __init__(self):
            self.colorSchemeChanged = FakeSignal()

    class ModernApp:
        def __init__(self):
            self._hints = ModernHints()

        def styleHints(self):
            return self._hints

    app = ModernApp()
    signal = app._hints.colorSchemeChanged
    monkeypatch.setattr(T, "_requested", "system")
    monkeypatch.setattr(T, "_scheme_connected", False)
    T._update_scheme_listener(app)
    T._update_scheme_listener(app)             # second apply: no double
    assert len(signal.connected) == 1
    assert T._scheme_connected is True
    monkeypatch.setattr(T, "_requested", "dark")
    T._update_scheme_listener(app)             # leaving system mode
    assert len(signal.disconnected) == 1
    assert T._scheme_connected is False
