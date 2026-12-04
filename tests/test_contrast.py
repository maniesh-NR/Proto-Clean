"""WCAG contrast property test over the MD3 scheme corpus (S2-R12).

The S2 execution plan's D6/§11 shape (the pre-gate's iteration-2
remediations: the Arch-M2-i2 two-pair extension to 12 content pairs,
the RT-M1-i2 raised-floor negative-proof wording) and runbook §2
("seed-corpus WCAG contrast property test ... gating the tag").
The G1-iter3 ad-hoc anchor (4,000 checks, worst 6.42:1; decision #13
— a regression gate, not a redesign) is re-derived and extended: 12
fixed CONTENT pairs x 200 deterministic seeds x 2 modes = 4,800
checks per run, floor >= 4.5:1 (WCAG 2.x AA for body text).

Pure Python (no Qt import — decision #3's headless architecture):
imports only ``proto_clean.ui.md3``; fully deterministic (no RNG, no
platform variance), so every pytest-bearing CI leg runs it (5 of 7).
"""

from __future__ import annotations

import pytest

from proto_clean.ui.md3 import (
    _rgb_to_hex,
    hct_to_rgb,
    rgb_to_hct,
    scheme_from_seed,
)

# The WCAG 2.x AA contrast floor for body text (runbook §2, plan D6).
WCAG_AA_FLOOR = 4.5

# The 12 fixed CONTENT pairs (plan D6: the 10 enumerated on_X/X,
# container and surface pairs, PLUS the two painted on_surface_variant
# pairs ordered by the pre-gate's iteration-2 Arch-M2-i2 major — the
# shipped UI's dominant secondary-text role was ungated). Decorative
# pairs (outline/outline_variant, scrim, shadow, inverse_*, surface_dim/
# bright, the remaining surface_container_* tiers) are excluded BY
# DESIGN, and the literal on_surface_variant/surface_variant pair is
# excluded on the twice-verified painted-UI fact (surface_variant is
# used as a background NOWHERE in the shipped QSS/palette/resources).
CONTENT_PAIRS = (
    ("on_primary", "primary"),
    ("on_primary_container", "primary_container"),
    ("on_secondary", "secondary"),
    ("on_secondary_container", "secondary_container"),
    ("on_tertiary", "tertiary"),
    ("on_tertiary_container", "tertiary_container"),
    ("on_error", "error"),
    ("on_error_container", "error_container"),
    ("on_background", "background"),
    ("on_surface", "surface"),
    # the two painted on_surface_variant pairs (Arch-M2-i2):
    ("on_surface_variant", "background"),
    ("on_surface_variant", "surface_container_high"),
)

# The one known ungated painted combo (documented per D6, available to
# a later gate without re-scoping): on_surface_variant/
# surface_container_highest — the PlaceholderText runtime override
# (theme.py), passing by wide tone margins (in-role arithmetic >= 7:1).


# --------------------------------------- WCAG 2.x relative luminance ------
def _srgb_channel_to_linear(channel: float) -> float:
    """WCAG 2.x sRGB channel linearization (channel in 0.0..1.0)."""
    if channel <= 0.04045:
        return channel / 12.92
    return ((channel + 0.055) / 1.055) ** 2.4


def _relative_luminance(hex_color: str) -> float:
    """WCAG 2.x relative luminance of a ``#rrggbb`` hex string."""
    r = int(hex_color[1:3], 16) / 255.0
    g = int(hex_color[3:5], 16) / 255.0
    b = int(hex_color[5:7], 16) / 255.0
    return (0.2126 * _srgb_channel_to_linear(r)
            + 0.7152 * _srgb_channel_to_linear(g)
            + 0.0722 * _srgb_channel_to_linear(b))


def _contrast_ratio(fg_hex: str, bg_hex: str) -> float:
    """WCAG 2.x contrast ratio ``(L1 + 0.05) / (L2 + 0.05)``.

    ``L1`` is the lighter, ``L2`` the darker relative luminance — the
    ratio is symmetric in its operands.
    """
    l1, l2 = sorted(
        (_relative_luminance(fg_hex), _relative_luminance(bg_hex)),
        reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


# ---------------------------------------------------- the 200-seed corpus --
def _corpus():
    """200 deterministic seeds (plan D6): 100 hue steps x 2 chroma
    families at tone 50, via ``hct_to_rgb`` -> ``_rgb_to_hex``.

    chroma 4.0 approximates a muted GNOME-slate seed; chroma 48.0 is
    the ``min(seed_chroma, 48)`` primary-palette ceiling. Documented
    corpus properties (the pre-gate's Arch-m6 remediation): at tone 50
    the vivid family clips at the sRGB gamut boundary over part of the
    hue wheel (the corpus still exercises both chroma regimes) and the
    muted family collapses to fewer distinct colors (53 of 100 at the
    time of writing) — both harmless: every derived scheme remains
    distinct and every check stays deterministic.
    """
    seeds = []
    for i in range(100):
        hue_deg = i * 3.6
        for chroma in (4.0, 48.0):
            seeds.append(_rgb_to_hex(hct_to_rgb(hue_deg, chroma, 50.0)))
    return seeds


def test_wcag_ratio_reference_values():
    """The ratio helpers must reproduce the published WCAG values.

    Pins the luminance formula (linearization exponent/offsets and the
    0.2126/0.7152/0.0722 coefficients — the colored pins are the ones
    that can catch a coefficient error; gray pins cancel it), the
    ``(L1+0.05)/(L2+0.05)`` ratio arithmetic, and the floor threshold
    crossing (the classic #767676/#777777 AA boundary pair).
    """
    # black on white / white on black: exactly 21:1, and symmetric
    assert _contrast_ratio("#000000", "#ffffff") == pytest.approx(21.0, abs=0.01)
    assert _contrast_ratio(
        "#ffffff", "#000000") == pytest.approx(21.0, abs=0.01)
    # the classic WCAG AA boundary grays (gray pins — exponent/offsets)
    r76 = _contrast_ratio("#767676", "#ffffff")
    r77 = _contrast_ratio("#777777", "#ffffff")
    assert r76 == pytest.approx(4.542, abs=0.01)
    assert r77 == pytest.approx(4.478, abs=0.01)
    assert r76 >= WCAG_AA_FLOOR, "the AA-passing boundary gray must pass"
    assert r77 < WCAG_AA_FLOOR, "the AA-failing boundary gray must fail"
    # colored pins (coefficient errors cancel on grays, not on these)
    assert _contrast_ratio("#ff0000", "#ffffff") == pytest.approx(3.998, abs=0.01)
    assert _contrast_ratio("#00ff00", "#ffffff") == pytest.approx(1.372, abs=0.01)
    assert _contrast_ratio("#0000ff", "#ffffff") == pytest.approx(8.593, abs=0.01)


def test_corpus_shape_deterministic():
    """The corpus is exactly 200 deterministic seeds in the two
    documented chroma families, and the derived schemes stay distinct
    (guards against silent corpus erosion — a dropped family, a
    shortened hue sweep, or nondeterministic construction)."""
    first = _corpus()
    second = _corpus()
    assert len(first) == 200
    assert first == second, "the corpus must rebuild identically"

    def _chroma_of(seed_hex):
        r = int(seed_hex[1:3], 16)
        g = int(seed_hex[3:5], 16)
        b = int(seed_hex[5:7], 16)
        return rgb_to_hct(r, g, b)[1]

    muted = first[0::2]      # c = 4.0 family
    vivid = first[1::2]      # c = 48.0 family
    assert len(muted) == 100 and len(vivid) == 100
    # the families stay separated: every muted seed is less chromatic
    # than every vivid seed (measured 3.5..4.5 vs 29.5..48.4)
    assert max(_chroma_of(s) for s in muted) < min(
        _chroma_of(s) for s in vivid)
    # every derived scheme remains distinct (D6's documented property;
    # measured 149 distinct light / 153 dark primaries at the time of
    # writing — the floor catches a collapse-to-constant regression)
    light_primary = {scheme_from_seed(s, False).primary for s in first}
    dark_primary = {scheme_from_seed(s, True).primary for s in first}
    assert len(light_primary) >= 100
    assert len(dark_primary) >= 100


def test_scheme_corpus_contrast_meets_aa():
    """12 content pairs x 200 seeds x 2 modes = 4,800 checks, every
    one >= 4.5:1 (the S2-R12 corpus lane; the count itself is asserted
    so silent pair/seed/mode loss fails the test)."""
    corpus = _corpus()
    assert len(corpus) == 200
    assert len(CONTENT_PAIRS) == 12
    checks = 0
    for seed_index, seed_hex in enumerate(corpus):
        for is_dark in (False, True):
            scheme = scheme_from_seed(seed_hex, is_dark)
            for fg_name, bg_name in CONTENT_PAIRS:
                fg_hex = getattr(scheme, fg_name)
                bg_hex = getattr(scheme, bg_name)
                ratio = _contrast_ratio(fg_hex, bg_hex)
                checks += 1
                assert ratio >= WCAG_AA_FLOOR, (
                    "contrast {ratio:.4f}:1 is below the {floor}:1 WCAG "
                    "AA floor: seed #{index} ({seed}, mode={mode}), pair "
                    "{fg}={fgv} on {bg}={bgv}".format(
                        ratio=ratio, floor=WCAG_AA_FLOOR, index=seed_index,
                        seed=seed_hex,
                        mode="dark" if is_dark else "light",
                        fg=fg_name, fgv=fg_hex, bg=bg_name, bgv=bg_hex))
    # the scale assert: 200 seeds x 2 modes x 12 pairs (plan D6
    # acceptance criterion 2 — silent pair-loss fails here)
    assert checks == 200 * 2 * 12
