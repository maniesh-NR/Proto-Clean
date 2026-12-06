#!/usr/bin/env python3
"""Exec 20A: PyPI metadata + wheel inventory for zxing-cpp (read-only)."""
import json
import urllib.request

DATA = {}
for pkg in ("zxing-cpp", "zxing-cpp"):
    url = f"https://pypi.org/pypi/{pkg}/json"
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            DATA = json.load(r)
        break
    except Exception as e:  # noqa: BLE001
        print(f"fetch {url}: {e}")

info = DATA["info"]
print("=== PACKAGE ===")
print("name:", info["name"])
print("latest version:", info["version"])
print("requires_python:", info.get("requires_python"))
print("home_page:", info.get("home_page"))
print("project_urls:", json.dumps(info.get("project_urls"), indent=1))
print("summary:", info.get("summary"))

rels = DATA["releases"]
print("\n=== ALL RELEASES (count):", len(rels), "===")
# Focus on versions >= 2.1.0 relevant to the constraint
import re

def vkey(v):
    out = []
    for x in re.split(r"[.\-+]", v):
        out.append(int(x) if x.isdigit() else 0)
    return out

for ver in sorted(rels, key=lambda v: tuple(vkey(v))):
    files = rels[ver]
    if not files:
        continue
    # filter to >= 2.1
    m = re.match(r"^(\d+)\.(\d+)", ver)
    if not m:
        continue
    major, minor = int(m.group(1)), int(m.group(2))
    if (major, minor) < (2, 1):
        continue
    wheels = [f for f in files if f["filename"].endswith(".whl")]
    sdists = [f for f in files if f["filename"].endswith(".tar.gz")]
    upload = files[0]["upload_time"][:10] if files else "?"
    print(f"\n--- {ver} (uploaded {upload}) : {len(wheels)} wheels, {len(sdists)} sdist ---")
    rp = files[0].get("requires_python")
    print("    requires_python:", rp)
    # wheel inventory by python tag
    tags = {}
    for w in wheels:
        fn = w["filename"]
        # zxing_cpp-3.1.1-cp310-cp310-manylinux_2_27_x86_64.whl
        parts = fn.split("-")
        pytag = parts[2] if len(parts) > 2 else "?"
        # platform = last part before .whl
        plat = parts[-1].replace(".whl", "")
        platfam = plat.split("_")[0] if not plat.startswith("macosx") else "macosx"
        if plat.startswith("macosx"):
            platfam = "macosx_" + ("universal2" if "universal2" in plat else ("arm64" if "arm64" in plat else "x86_64"))
        if plat.startswith("win"):
            platfam = "win_" + ("amd64" if "amd64" in plat else ("32" if "win32" in plat else "arm64" if "arm64" in plat else "?"))
        if "manylinux" in plat or "musllinux" in plat:
            platfam = "linux_" + ("x86_64" if "x86_64" in plat else ("aarch64" if "aarch64" in plat else "other"))
        tags.setdefault((pytag, platfam), []).append(fn)
    for (pytag, fam), fns in sorted(tags.items()):
        print(f"    {pytag:12s} {fam:16s} x{len(fns)}  e.g. {fns[0]}")
