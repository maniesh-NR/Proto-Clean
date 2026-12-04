#!/usr/bin/env python3
"""S2.6 work item B — the D5.5 dry-run battery (executed pre-tag).

Extracts the ACTUAL step scripts from the restructured release.yml and
executes them against modeled dist/ directories — the proofs exercise
the workflow's own code, not a replica.

Models (per plan D5 acceptance criterion 5, the RT-C1 model):
  A. the REAL publish-job dist/: the 13 ${V}-named assets + the
     lantern-box residue (lantern-box-windows-amd64.exe,
     lantern-box-windows-386.exe, lantern-box-LICENSE.GPL-3.0,
     android-arm64/liblanternbox.so, android-arm/liblanternbox.so)
  B. a planted 12-file set (one asset missing)         -> guard FAILS
  C. a planted 14-glob-matching-file set (one extra)   -> guard FAILS
  D. extra non-glob-matching residue                    -> guard PASSES
Plus: deterministic generation, independent digest verification,
byte-corruption and substitution detection (sha256sum -c fails),
missing-artifact failure, the verbatim-body + Checksums-section
construction, and the checksums.txt-not-uploaded glob check.
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

REPO = Path("/home/z/my-project/cleanroom")
WF_PATH = REPO / ".github" / "workflows" / "release.yml"
VERSION = "0.6.2"

EXPECTED = [
    "Proto-Clean-0.6.2-win7-x64-portable.zip",
    "Proto-Clean-0.6.2-win7-x86-portable.zip",
    "Proto-Clean-0.6.2-win-x64-portable.zip",
    "Proto-Clean-0.6.2-win-x64-setup.exe",
    "Proto-Clean-0.6.2-macos-10.15-catalina-x86_64-portable.zip",
    "Proto-Clean-0.6.2-macos-11.0-arm64-portable.zip",
    "proto-clean_0.6.2-mint21-ubuntu22.04_amd64.deb",
    "proto-clean_0.6.2-mint22-ubuntu24.04_amd64.deb",
    "proto-clean_0.6.2-debian12_amd64.deb",
    "Proto-Clean-0.6.2-linux-x86_64-portable.tar.gz",
    "Proto-Clean-0.6.2-x86_64.flatpak",
    "Proto-Clean-0.6.2-android-armeabi-v7a.apk",
    "Proto-Clean-0.6.2-android-arm64-v8a.apk",
]
RESIDUE = [
    "lantern-box-windows-amd64.exe",
    "lantern-box-windows-386.exe",
    "lantern-box-LICENSE.GPL-3.0",
    "android-arm64/liblanternbox.so",
    "android-arm/liblanternbox.so",
]

results = []


def check(name, ok, detail=""):
    results.append((name, ok, detail))
    print(("PASS" if ok else "FAIL") + f": {name}" + (f" — {detail}" if detail and not ok else ""))


def get_step_scripts():
    wf = yaml.safe_load(WF_PATH.read_text(encoding="utf-8"))
    steps = wf["jobs"]["publish"]["steps"]
    by_name = {}
    for s in steps:
        if "name" in s and "run" in s:
            by_name[s["name"]] = s["run"]
    guard = by_name["Guard asset set (exactly the 13 expected release assets)"]
    sums = by_name["Generate SHA-256 checksums (sorted, deterministic)"]
    body = by_name["Write release body with Checksums section"]
    return guard, sums, body


def old_body():
    old = subprocess.run(
        ["git", "-C", str(REPO), "show", "HEAD:.github/workflows/release.yml"],
        capture_output=True, text=True, check=True).stdout
    return yaml.safe_load(old)["jobs"]["publish"]["steps"][-1]["with"]["body"]


def make_dist(root, assets, residue=RESIDUE, mutate=None):
    dist = root / "dist"
    dist.mkdir(parents=True, exist_ok=True)
    for i, name in enumerate(assets):
        data = f"payload-{i}-{name}\n".encode() * (7 + i)
        (dist / name).write_bytes(data)
    for name in residue:
        p = dist / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b"lantern-box residue payload\n")
    if mutate:
        mutate(dist)
    return dist


def run_script(script, cwd, version=VERSION):
    env = dict(os.environ)
    env["VERSION"] = version
    # GitHub runs run: blocks as `bash -e {0}` on ubuntu; the scripts
    # carry their own `set -euo pipefail`, so plain bash matches.
    return subprocess.run(["bash", "-e", "-c", script], cwd=cwd, env=env,
                          capture_output=True, text=True)


def main():
    guard, sums, body = get_step_scripts()
    old = old_body()

    # ---------- Model A: the real publish-job shape ----------
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        make_dist(root, EXPECTED)
        r = run_script(guard, root)
        check("A: guard PASSES on the real model (13 assets + residue)",
              r.returncode == 0, r.stderr)
        expected_list = Path("/tmp/expected-assets.txt").read_text()
        check("A: expected-assets.txt == the 13 sorted names",
              expected_list.splitlines() == sorted(EXPECTED))
        r2 = run_script(sums, root)
        check("A: generation PASSES on the real model", r2.returncode == 0, r2.stderr)
        cts = (root / "dist" / "checksums.txt").read_text()
        lines = cts.splitlines()
        check("A: checksums.txt has exactly 13 lines", len(lines) == 13)
        check("A: digests in sorted-filename order",
              [l.split()[1] for l in lines] == sorted(EXPECTED))
        # independent digest verification
        ok = True
        for name in EXPECTED:
            d = subprocess.run(["sha256sum", str(root / "dist" / name)],
                               capture_output=True, text=True, check=True)
            want = d.stdout.split()[0] + "  " + name
            if want not in lines:
                ok = False
        check("A: every digest matches an independent sha256sum", ok)
        # determinism: run generation again -> byte-identical
        run_script(sums, root)
        check("A: generation is deterministic (rerun byte-identical)",
              (root / "dist" / "checksums.txt").read_text() == cts)
        # body construction
        r3 = run_script(body, root)
        check("A: body step PASSES", r3.returncode == 0, r3.stderr)
        body_md = (root / "body.md").read_text()
        want_body = old + "\n## Checksums\n\n```\n" + cts + "```\n"
        check("A: body.md == verbatim old body + fenced Checksums at the END",
              body_md == want_body)
        check("A: the Checksums section carries exactly the 13 digest lines",
              body_md.count("```") == 2
              and body_md.rstrip().endswith("```")
              and "\n## Checksums\n" in body_md)
        # checksums.txt is not an upload candidate (matches no files: glob)
        import fnmatch
        globs = ["*.tar.gz", "*.deb", "*.flatpak", "*.zip", "*-setup.exe", "*.apk"]
        check("A: checksums.txt matches none of the six files: globs",
              not any(fnmatch.fnmatch("checksums.txt", g) for g in globs))
        # ---------- corruption / substitution negatives ----------
        asset = EXPECTED[3]
        data = (root / "dist" / asset).read_bytes()
        (root / "dist" / asset).write_bytes(
            data[:-1] + bytes([data[-1] ^ 0xFF]))  # flip one byte
        r4 = run_script(sums, root)
        cts2 = (root / "dist" / "checksums.txt").read_text()
        check("negative: a modified artifact yields a DIFFERENT digest",
              cts2 != cts and r4.returncode == 0)
        # sha256sum -c with the pre-corruption manifest must FAIL
        (root / "dist" / "manifest-before.txt").write_text(cts)
        rc = subprocess.run(
            ["sha256sum", "-c", "manifest-before.txt"],
            cwd=root / "dist", capture_output=True, text=True)
        check("negative: sha256sum -c detects the corruption (substitution)",
              rc.returncode != 0 and asset in rc.stdout + rc.stderr
              and "No such file" not in rc.stderr,
              rc.stdout + rc.stderr)
        # substitution: another asset's bytes in place of this one
        shutil.copyfile(root / "dist" / EXPECTED[4], root / "dist" / asset)
        rc = subprocess.run(
            ["sha256sum", "-c", "manifest-before.txt"],
            cwd=root / "dist", capture_output=True, text=True)
        check("negative: sha256sum -c detects byte substitution",
              rc.returncode != 0 and "FAILED" in rc.stdout
              and "No such file" not in rc.stderr,
              rc.stdout + rc.stderr)
        (root / "dist" / asset).write_bytes(data)  # restore

    # ---------- Model B: one asset missing ----------
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        make_dist(root, EXPECTED[:12])
        r = run_script(guard, root)
        missing = EXPECTED[12]
        check("B: guard FAILS on the planted 12-file set",
              r.returncode == 1, r.stdout + r.stderr)
        check("B: the error names the MISSING asset",
              missing in r.stderr, r.stderr)
        r2 = run_script(sums, root)
        check("B: generation FAILS on a missing artifact",
              r2.returncode != 0 and missing in (r2.stderr + r2.stdout),
              r2.stderr)

    # ---------- Model C: one extra glob-matching file ----------
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        extra = "Proto-Clean-0.6.2-android-x86.apk"
        make_dist(root, EXPECTED, residue=RESIDUE,
                  mutate=lambda d: (d / extra).write_bytes(b"stray\n"))
        r = run_script(guard, root)
        check("C: guard FAILS on the planted 14-glob-matching-file set",
              r.returncode == 1, r.stdout + r.stderr)
        check("C: the error names the UNEXPECTED asset",
              extra in r.stderr, r.stderr)

    # ---------- Model D: extra residue (non-glob-matching) ----------
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        make_dist(root, EXPECTED, residue=RESIDUE + [
            "lantern-box-linux-x86_64",          # no extension
            "liblanternbox.so",                   # so at top level
            "notes.txt",                          # txt
            "Proto-Clean-0.6.2-symbols.pdb",      # .exe-like but not -setup
        ])
        r = run_script(guard, root)
        check("D: planted non-glob-matching extras do NOT fail the guard",
              r.returncode == 0, r.stdout + r.stderr)

    # ---------- summary ----------
    failed = [n for n, ok, _ in results if not ok]
    print(f"\n=== D5.5 dry-run battery: {len(results) - len(failed)}/{len(results)} checks passed ===")
    if failed:
        for n in failed:
            print("FAILED:", n)
        sys.exit(1)


if __name__ == "__main__":
    main()
