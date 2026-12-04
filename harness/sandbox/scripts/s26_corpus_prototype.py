#!/usr/bin/env python3
"""Prototype the D6 contrast corpus (S2-R12) — measure before writing the test.

Corpus per plan D6: 200 seeds = hct_to_rgb(hue_deg=i*3.6, chroma=c, tone=50)
-> _rgb_to_hex, i in 0..99, c in {4.0 (muted), 48.0 (vivid)}.
12 content pairs x 200 seeds x 2 modes = 4,800 checks, floor 4.5:1.
"""
import sys
import time

sys.path.insert(0, "/home/z/my-project/cleanroom")

from proto_clean.ui.md3 import _rgb_to_hex, hct_to_rgb, rgb_to_hct, scheme_from_seed


def srgb_channel_to_linear(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def relative_luminance(hex_color):
    r = int(hex_color[1:3], 16) / 255.0
    g = int(hex_color[3:5], 16) / 255.0
    b = int(hex_color[5:7], 16) / 255.0
    return (0.2126 * srgb_channel_to_linear(r)
            + 0.7152 * srgb_channel_to_linear(g)
            + 0.0722 * srgb_channel_to_linear(b))


def contrast_ratio(fg, bg):
    l1, l2 = sorted((relative_luminance(fg), relative_luminance(bg)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


PAIRS = (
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
    ("on_surface_variant", "background"),
    ("on_surface_variant", "surface_container_high"),
)


def corpus():
    seeds = []
    for i in range(100):
        hue = i * 3.6
        for chroma in (4.0, 48.0):
            seeds.append(_rgb_to_hex(hct_to_rgb(hue, chroma, 50.0)))
    return seeds


def main():
    t0 = time.time()
    seeds = corpus()
    print(f"corpus size: {len(seeds)}  (build {time.time()-t0:.2f}s)")
    print(f"distinct seeds: {len(set(seeds))}")
    muted = seeds[0::2]
    vivid = seeds[1::2]
    print(f"muted family distinct: {len(set(muted))}/100; vivid distinct: {len(set(vivid))}/100")

    # chroma of the derived seeds (both sides of the min(seed_chroma, 48) branch)
    m_chromas = [rgb_to_hct(*[int(s[j:j+2], 16) for j in (1, 3, 5)])[1] for s in muted]
    v_chromas = [rgb_to_hct(*[int(s[j:j+2], 16) for j in (1, 3, 5)])[1] for s in vivid]
    print(f"muted seed chroma range: {min(m_chromas):.2f}..{max(m_chromas):.2f}")
    print(f"vivid seed chroma range: {min(v_chromas):.2f}..{max(v_chromas):.2f}")

    t1 = time.time()
    checks = 0
    worst = (1e9, None, None, None, None, None)
    distinct_light_primary = set()
    distinct_dark_primary = set()
    for seed_index, seed_hex in enumerate(seeds):
        for is_dark in (False, True):
            scheme = scheme_from_seed(seed_hex, is_dark)
            if is_dark:
                distinct_dark_primary.add(scheme.primary)
            else:
                distinct_light_primary.add(scheme.primary)
            for fg_name, bg_name in PAIRS:
                ratio = contrast_ratio(getattr(scheme, fg_name), getattr(scheme, bg_name))
                checks += 1
                if ratio < worst[0]:
                    worst = (ratio, seed_index, seed_hex, "dark" if is_dark else "light",
                             f"{fg_name}/{bg_name}",
                             (getattr(scheme, fg_name), getattr(scheme, bg_name)))
    dt = time.time() - t1
    print(f"checks: {checks}  (run {dt:.2f}s)")
    print(f"worst ratio: {worst[0]:.4f}:1  at seed #{worst[1]} {worst[2]} {worst[3]} {worst[4]} {worst[5]}")
    print(f"distinct light primaries: {len(distinct_light_primary)}; dark: {len(distinct_dark_primary)}")

    # reference values for the formula lane
    print(f"black/white: {contrast_ratio('#000000', '#ffffff'):.4f}")
    print(f"#767676/#ffffff: {contrast_ratio('#767676', '#ffffff'):.4f}")
    print(f"#777777/#ffffff: {contrast_ratio('#777777', '#ffffff'):.4f}")


if __name__ == "__main__":
    main()
