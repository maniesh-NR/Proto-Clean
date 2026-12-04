#!/usr/bin/env python3
"""S2.4 negative proofs (the S2.2/S2.3 executed-plant discipline).

Plants each pre-S2.4 defect shape into proto_clean/ui/theme.py, runs the
S2.4 lanes, records the failures, and restores the file. The planted
shapes:

  P1 no-cache _resolve_seed  (the pre-S2.4 always-probe behavior)
  P2 flip without invalidation and without listener notify
     (the pre-S2.4 _on_scheme_changed body)
  P3 flip with cache invalidation but WITHOUT the listener notify
     (isolates the third-restyle-path wiring)
"""
import pathlib
import subprocess
import sys

REPO = pathlib.Path("/home/z/my-project/cleanroom")
THEME = REPO / "proto_clean" / "ui" / "theme.py"
ORIGINAL = THEME.read_text()

CACHE_BLOCK = (
    "        if not _system_accent_probed:\n"
    "            _system_accent_cache = system_accent_color()\n"
    "            _system_accent_probed = True\n"
    "        return _system_accent_cache or _BRAND_SEED\n"
)
NO_CACHE = "        return system_accent_color() or _BRAND_SEED\n"

FLIP_BODY = (
    "        _clear_system_accent_cache()\n"
    "        apply_theme(app, \"system\")\n"
    "        _notify_theme_listeners()\n"
)
FLIP_NO_INVALIDATE_NO_NOTIFY = "        apply_theme(app, \"system\")\n"
FLIP_INVALIDATE_NO_NOTIFY = (
    "        _clear_system_accent_cache()\n"
    "        apply_theme(app, \"system\")\n"
)

LANES = [
    "tests/test_material_you.py::test_system_seed_probes_once_then_cache",
    "tests/test_material_you.py::test_set_accent_system_applies_once_probe",
    "tests/test_material_you.py::test_set_accent_system_reprobes_during_call",
    "tests/test_material_you.py::test_system_probe_none_cached_brand_fallback",
    "tests/test_material_you.py::test_non_system_sources_keep_cache",
    "tests/test_material_you.py::test_on_scheme_changed_invalidates_cache",
    "tests/test_material_you.py::test_scheme_flip_notifies_listener",
    "tests/test_material_you.py::test_mainwindow_registers_restyle_and_flip_reaches_it",
]


def run_lanes():
    cmd = [sys.executable, "-m", "pytest", "-q", "-p", "no:asyncio",
           "--no-header", "--tb=no"] + LANES
    out = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True)
    tail = out.stdout.strip().splitlines()[-1] if out.stdout.strip() else ""
    return out.returncode, tail


def plant(name, old, new):
    assert ORIGINAL.count(old) == 1, f"{name}: plant anchor not unique"
    THEME.write_text(ORIGINAL.replace(old, new))
    print(f"[{name}] planted")


def restore():
    THEME.write_text(ORIGINAL)
    print("[restore] theme.py restored to the implementation state")


def main():
    results = {}
    try:
        # P1: no-cache _resolve_seed
        plant("P1 no-cache", CACHE_BLOCK, NO_CACHE)
        results["P1"] = run_lanes()

        # P2: flip without invalidation and without notify
        plant("P2 pre-S2.4 flip", FLIP_BODY, FLIP_NO_INVALIDATE_NO_NOTIFY)
        results["P2"] = run_lanes()

        # P3: flip invalidates but never notifies listeners
        plant("P3 flip without notify", FLIP_BODY, FLIP_INVALIDATE_NO_NOTIFY)
        results["P3"] = run_lanes()
    finally:
        restore()

    ok = True
    for name, (rc, tail) in results.items():
        failed = rc != 0
        print(f"{name}: rc={rc} -> {'LANES FAIL (expected)' if failed else 'ALL PASS (UNEXPECTED)'} | {tail}")
        ok = ok and failed
    print("NEGATIVE PROOFS:", "CONFIRMED" if ok else "NOT CONFIRMED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
