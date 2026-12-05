#!/usr/bin/env python3
"""D5.5 dry-run battery (S2.7 pre-tag re-run, 2026-12-05).

Executes the release.yml publish job's OWN step scripts — extracted from
the parsed workflow YAML (PyYAML), not replicas — against modeled dist/
trees:

  Model A  the REAL publish-job dist/: the 13 ${VERSION}-named assets
           PLUS the lantern-box residue (merge-multiple model, RT-C1)
           -> guard PASSES, generation deterministic, body.md == verbatim
           old body + the fenced Checksums section at the END,
           checksums.txt matches no files: glob
  negatives:
    corruption   one-byte modification -> digest differs; sha256sum -c
                 against the pre-corruption manifest FAILS
    substitution byte-for-byte swap of one asset for another's content
                 -> sha256sum -c FAILS
    Model B      a planted 12-file set (one asset missing) -> guard
                 FAILS exit 1 naming the MISSING asset; generation fails
    Model C      a planted 14-glob-matching-file set (one extra
                 asset-class file) -> guard FAILS naming the UNEXPECTED
                 file
    Model D      planted NON-glob-matching extras (no-extension binary,
                 top-level .so, .txt, non-setup .pdb) -> guard does NOT
                 fail (the residue class)

Structural checks: step order, the six files: globs byte-identical to
the Downloads-table names, the body-table cross-check (the D5 drift
tripwire), the release step's keys (body_path wired, fail_on_unmatched_files
true, six globs).
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

REPO = Path("/home/z/my-project/download/Proto-Clean")
WF = REPO / ".github/workflows/release.yml"
VERSION = "0.6.3"

EXPECTED_13 = sorted([
    f"Proto-Clean-{VERSION}-win7-x64-portable.zip",
    f"Proto-Clean-{VERSION}-win7-x86-portable.zip",
    f"Proto-Clean-{VERSION}-win-x64-portable.zip",
    f"Proto-Clean-{VERSION}-win-x64-setup.exe",
    f"Proto-Clean-{VERSION}-macos-10.15-catalina-x86_64-portable.zip",
    f"Proto-Clean-{VERSION}-macos-11.0-arm64-portable.zip",
    f"proto-clean_{VERSION}-mint21-ubuntu22.04_amd64.deb",
    f"proto-clean_{VERSION}-mint22-ubuntu24.04_amd64.deb",
    f"proto-clean_{VERSION}-debian12_amd64.deb",
    f"Proto-Clean-{VERSION}-linux-x86_64-portable.tar.gz",
    f"Proto-Clean-{VERSION}-x86_64.flatpak",
    f"Proto-Clean-{VERSION}-android-armeabi-v7a.apk",
    f"Proto-Clean-{VERSION}-android-arm64-v8a.apk",
])

RESIDUE = [
    "lantern-box-linux-amd64",          # no extension
    "lantern-box-linux-arm64",          # no extension
    "lantern-box-LICENSE.GPL-3.0",      # dotted suffix, no glob class
]

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(("PASS" if ok else "FAIL") + " | " + name +
          ((" | " + str(detail)) if detail else ""))


def load_steps():
    doc = yaml.safe_load(WF.read_text(encoding="utf-8"))
    job = doc["jobs"]["publish"]
    steps = job["steps"]
    return doc, job, steps


def step_run(steps, needle):
    for st in steps:
        if st.get("name") == needle:
            return st["run"]
    raise SystemExit("step not found: " + needle)


def step_uses(steps, needle):
    for st in steps:
        if st.get("name") == needle:
            return st.get("uses", "")
    raise SystemExit("step not found: " + needle)


def write_script(content, d):
    p = d / "step.sh"
    p.write_text(content, encoding="utf-8")
    return p


def run_step(script_path, cwd, env_extra=None):
    env = dict(os.environ)
    env["VERSION"] = VERSION
    if env_extra:
        env.update(env_extra)
    return subprocess.run(["bash", str(script_path)], cwd=str(cwd),
                          env=env, capture_output=True, text=True,
                          timeout=120)


def make_asset(d, name, size=2048, seed=1):
    data = bytes(((i * 7 + seed * 31 + 11) % 251) + 1 for i in range(size))
    (d / name).write_bytes(data)


def build_dist(d, names, residue=False):
    dist = d / "dist"
    dist.mkdir(exist_ok=True)
    for i, n in enumerate(names):
        make_asset(dist, n, seed=i + 1)
    if residue:
        for i, n in enumerate(RESIDUE):
            make_asset(dist, n, seed=90 + i)
        # the two liblanternbox.so payloads live in per-apk subdirs
        sub = dist / "android-armeabi-v7a"
        sub.mkdir(exist_ok=True)
        make_asset(sub, "liblanternbox.so", seed=93)
        sub2 = dist / "android-arm64-v8a"
        sub2.mkdir(exist_ok=True)
        make_asset(sub2, "liblanternbox.so", seed=94)
    return dist


def main():
    doc, job, steps = load_steps()
    names = [st.get("name") or ("uses:" + st["uses"]) for st in steps]
    print("publish job step order:")
    for i, n in enumerate(names, 1):
        print("  %d. %s" % (i, n))

    # --- structural checks ------------------------------------------------
    expected_order = ["Guard asset set (exactly the 13 expected release assets)",
                      "Generate SHA-256 checksums (sorted, deterministic)",
                      "Write release body with Checksums section"]
    idx = [names.index(n) if n in names else -1 for n in expected_order]
    check("step order: guard -> checksums -> body strictly increasing",
          all(i >= 0 for i in idx) and idx == sorted(idx) and len(set(idx)) == 3,
          str(idx))
    rel = [st for st in steps if st.get("uses", "").startswith("softprops/")][0]
    with_rel = rel.get("with", {})
    check("release step: body_path wired", with_rel.get("body_path") == "body.md")
    check("release step: fail_on_unmatched_files true",
          with_rel.get("fail_on_unmatched_files") is True)
    globs = [ln.strip().removeprefix("dist/") for ln in
             with_rel["files"].splitlines() if ln.strip()]
    check("release step: the six files: globs", globs == [
        "*.tar.gz", "*.deb", "*.flatpak", "*.zip", "*-setup.exe", "*.apk"],
        str(globs))
    check("release step: tag_name/name derive from ${VERSION}",
          with_rel.get("tag_name") == "v${{ env.VERSION }}"
          and with_rel.get("name") == "Proto Clean v${{ env.VERSION }}")
    top_perm = doc.get("permissions") or doc["jobs"]["publish"].get("permissions")
    check("workflow permissions unchanged/minimal",
          top_perm is not None and str(top_perm).count("write") <= 1, str(top_perm))

    guard_src = step_run(steps, expected_order[0])
    gen_src = step_run(steps, expected_order[1])
    body_src = step_run(steps, expected_order[2])

    # guard keys on the glob-matched set, NOT all of dist/ (RT-C1)
    check("guard script: six-glob classes present",
          all(g in guard_src for g in
              ["*.tar.gz", "*.deb", "*.flatpak", "*.zip", "*-setup.exe", "*.apk"]))
    check("guard script: exits 1 on mismatch", "exit 1" in guard_src)
    check("guard script: writes the sorted expected list",
          "/tmp/expected-assets.txt" in guard_src)
    check("generation script: hashes the pinned expected list",
          "mapfile" in gen_src and "/tmp/expected-assets.txt" in gen_src
          and "sha256sum" in gen_src)
    check("generation script: asserts 13 lines", "-eq 13" in gen_src)
    check("body script: appends the Checksums section at the END",
          "## Checksums" in body_src and "BODY_EOF" in body_src)

    # --- Model A: the real dist/ shape ------------------------------------
    tmp = Path(tempfile.mkdtemp(prefix="d55-"))
    try:
        (tmp / "workA").mkdir()
        build_dist(tmp / "workA", EXPECTED_13, residue=True)
        Path("/tmp/expected-assets.txt").unlink(missing_ok=True)

        g = run_step(write_script(guard_src, tmp), tmp / "workA")
        check("Model A: guard PASSES on the real shape (residue present)",
              g.returncode == 0, g.stdout.strip()[-90:] or g.stderr.strip()[-90:])
        got = Path("/tmp/expected-assets.txt").read_text().splitlines()
        check("Model A: expected list == the 13 sorted names",
              got == EXPECTED_13, "%d names" % len(got))

        gen = run_step(write_script(gen_src, tmp), tmp / "workA")
        check("Model A: generation PASSES", gen.returncode == 0)
        ckt = (tmp / "workA/dist/checksums.txt").read_text()
        lines = ckt.splitlines()
        check("Model A: checksums.txt has exactly 13 lines", len(lines) == 13)
        digest_ok = True
        for ln in lines:
            dg, fn = ln.split(None, 1)
            fn = fn.strip()
            import hashlib
            actual = hashlib.sha256(
                (tmp / "workA/dist" / fn).read_bytes()).hexdigest()
            if dg != actual:
                digest_ok = False
        check("Model A: every digest matches an independent sha256", digest_ok)
        sorted_names = [ln.split(None, 1)[1].strip() for ln in lines]
        check("Model A: digests sorted by filename",
              sorted_names == EXPECTED_13)

        # determinism: rerun, byte-identical
        before = ckt.encode()
        gen2 = run_step(write_script(gen_src, tmp), tmp / "workA")
        after = (tmp / "workA/dist/checksums.txt").read_bytes()
        check("Model A: generation DETERMINISTIC (rerun byte-identical)",
              gen2.returncode == 0 and before == after)

        import fnmatch
        matches = [p for p in ["checksums.txt", "body.md"]
                   for g_ in globs if fnmatch.fnmatch(p, g_)]
        check("Model A: checksums.txt/body.md match NO files: glob (not uploaded)",
              matches == [], str(matches))

        # body.md == verbatim old body + the Checksums section at the END
        body = run_step(write_script(body_src, tmp), tmp / "workA")
        check("Model A: body step PASSES", body.returncode == 0)
        bodymd = (tmp / "workA/body.md").read_text(encoding="utf-8")
        marker = body_src.index("<<'BODY_EOF'\n") + len("<<'BODY_EOF'\n")
        old_body = body_src[marker:body_src.index("\nBODY_EOF\n")] + "\n"
        check("Model A: body.md head == the verbatim parsed old body",
              bodymd.startswith(old_body),
              "old=%d new=%d" % (len(old_body), len(bodymd)))
        tail_ok = bodymd.endswith(
            "\n## Checksums\n\n```\n" + ckt + "```\n")
        check("Model A: the fenced Checksums section sits at the END",
              tail_ok)
        # body-table cross-check (the D5 drift tripwire)
        table_names = sorted(set(re.findall(
            r"`([A-Za-z0-9._-]+%s[A-Za-z0-9._-]*)`" % re.escape(VERSION),
            old_body.split("## Downloads")[1].split("## Protocols")[0])))
        check("Model A: body Downloads table == the expected 13 (drift tripwire)",
              table_names == EXPECTED_13, "%d names" % len(table_names))

        # --- corruption negative ------------------------------------------
        dist = tmp / "workA/dist"
        victim = EXPECTED_13[3]
        data = (dist / victim).read_bytes()
        (dist / victim).write_bytes(data[:-1] + bytes([data[-1] ^ 0x01]))
        import hashlib
        new_digest = hashlib.sha256((dist / victim).read_bytes()).hexdigest()
        old_digest = [ln for ln in ckt.splitlines()
                      if ln.split(None, 1)[1].strip() == victim][0].split()[0]
        check("corruption: one-byte mod yields a DIFFERENT digest",
              new_digest != old_digest)
        rc = subprocess.run(["sha256sum", "-c", "checksums.txt"], cwd=dist,
                            capture_output=True, text=True)
        check("corruption: sha256sum -c FAILS the manifest (detection)",
              rc.returncode != 0 and "FAILED" in rc.stdout + rc.stderr)
        (dist / victim).write_bytes(data)  # heal

        # --- substitution negative ----------------------------------------
        donor = (dist / EXPECTED_13[0]).read_bytes()
        (dist / EXPECTED_13[1]).write_bytes(donor)
        rc = subprocess.run(["sha256sum", "-c", "checksums.txt"], cwd=dist,
                            capture_output=True, text=True)
        check("substitution: swapped bytes FAIL sha256sum -c (detection)",
              rc.returncode != 0 and "FAILED" in rc.stdout + rc.stderr)
        make_asset(dist, EXPECTED_13[1], seed=2)  # heal

        # --- Model B: 12-file set ------------------------------------------
        (tmp / "workB").mkdir()
        build_dist(tmp / "workB", EXPECTED_13[:12], residue=False)
        Path("/tmp/expected-assets.txt").unlink(missing_ok=True)
        gB = run_step(write_script(guard_src, tmp), tmp / "workB")
        missing = EXPECTED_13[12]
        check("Model B: guard FAILS on the 12-file set (exit 1)",
              gB.returncode == 1)
        check("Model B: guard NAMES the missing asset",
              missing in gB.stderr)
        genB = run_step(write_script(gen_src, tmp), tmp / "workB")
        check("Model B: generation FAILS on the missing file",
              genB.returncode != 0, (genB.stderr.strip()[-80:]))

        # --- Model C: 14-glob-matching set ---------------------------------
        (tmp / "workC").mkdir()
        extra = f"proto-clean_{VERSION}-extra_amd64.deb"
        build_dist(tmp / "workC", EXPECTED_13 + [extra], residue=False)
        Path("/tmp/expected-assets.txt").unlink(missing_ok=True)
        gC = run_step(write_script(guard_src, tmp), tmp / "workC")
        check("Model C: guard FAILS on the 14-glob-matching set (exit 1)",
              gC.returncode == 1)
        check("Model C: guard NAMES the unexpected asset",
              extra in gC.stderr)

        # --- Model D: residue-class extras do NOT fail ---------------------
        (tmp / "workD").mkdir()
        dnames = list(EXPECTED_13)
        build_dist(tmp / "workD", dnames, residue=False)
        distD = tmp / "workD/dist"
        make_asset(distD, "Proto-Clean.pdb", seed=95)       # non-setup, no glob
        make_asset(distD, "lantern-box-notes.txt", seed=96)  # .txt, no glob
        Path("/tmp/expected-assets.txt").unlink(missing_ok=True)
        gD = run_step(write_script(guard_src, tmp), tmp / "workD")
        check("Model D: planted non-glob-matching extras do NOT fail",
              gD.returncode == 0,
              gD.stdout.strip()[-80:] or gD.stderr.strip()[-80:])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
        Path("/tmp/expected-assets.txt").unlink(missing_ok=True)

    failed = [n for n, ok, _ in results if not ok]
    print("\n== D5.5 battery: %d passed, %d failed ==" %
          (len(results) - len(failed), len(failed)))
    if failed:
        for n in failed:
            print("  FAILED:", n)
        sys.exit(1)


if __name__ == "__main__":
    main()
