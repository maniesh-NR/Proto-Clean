"""S8 STAGE 4a — the backup matrices' ported pytest twins.

The six-matrix battery (harness/backups/matrices/verify_backup_v5..v10.sh,
122 checks, E1–E35) stays RE-RUNNABLE and green through the STAGE 6
closing gate (Arch-M5: the outside-in oracle retires BY the gate's
finding, not before). STAGE 4a's contract is that every matrix lane
maps to a ported test that still proves the MECHANISM; the per-lane
map lives in harness/process/s8-execution-plan.md. The lanes whose
mechanism was already machine-proven elsewhere keep those homes (the
map records them); the six lanes with NO prior pytest home are ported
here, driving the REAL entrypoint the same way the bash lanes do:

    E1  poisoned remote manifest VALUE (message) through a full
        divergence reconcile — scrubbed, audited, no brick next run
    E2  a remote-only file OUTSIDE harness/ never enters the tree
    E4  canary self-test sabotage exits 5 (both mutation shapes,
        depth-mirrored probe layout — RT-i4-C1/A-C1)
    E5  input validation: bare repo / unborn HEAD refuse exit 2
    E6  rsync -c: a same-size edit lands in the SAME checkpoint
    E8  hook-rejection alarm (fetch OK + push rejected): rc0 then
        exit 7 + the banner — the UNREACHABLE-remote streak variant
        already has tests/test_harness_integrity.py

The E1/E2/E6/E8 runs drive the entrypoint through its rsync step, so
they are gated on rsync being present (skip, never fail, on machines
without it — the CI POSIX legs ship rsync). E4's self-test and E5's
validation both fire BEFORE the script's rsync step, so those two
lanes run anywhere bash runs. All tokens are built at runtime (no
literals); production is never contacted.
"""

import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "sandbox_backup.sh"

posix_only = pytest.mark.skipif(os.name != "posix",
                                reason="backup script is POSIX")
needs_rsync = pytest.mark.skipif(shutil.which("rsync") is None,
                                 reason="lane drives the entrypoint through "
                                        "its rsync step (CI POSIX legs ship "
                                        "rsync; an rsync-less machine skips, "
                                        "never fails)")


def _new_lane(tmp_path, name):
    """The matrices' new_lane: clone + bare + sandbox home under
    tmp_path/<name>; identity-fallback path (empty HOME at run time)."""
    d = tmp_path / name
    repo = d / "clone"
    bare = d / "bare.git"
    home = d / "home"
    subprocess.run(["git", "clone", "-q", str(ROOT), str(repo)],
                   check=True, timeout=120)
    subprocess.run(["git", "init", "-q", "--bare", str(bare)], check=True)
    subprocess.run(["git", "-C", str(repo), "remote", "set-url",
                    "origin", str(bare)], check=True)
    (home / "scripts").mkdir(parents=True)
    (home / "scripts" / "ok.py").write_text("print('ok')\n", encoding="utf-8")
    return d


def _run_bk(d, target, message):
    """The matrices' run_bk: the real entrypoint with the documented
    env overrides and a neutralized ambient config (empty HOME)."""
    e = {k: v for k, v in os.environ.items() if not k.startswith("PC_")}
    empty_home = d / "home-env"
    empty_home.mkdir(exist_ok=True)
    e.update({"PC_BACKUP_REPO": str(d / "clone"),
              "PC_SANDBOX_HOME": str(d / "home"),
              "PC_BACKUP_PUSH_REMOTE": str(target),
              "HOME": str(empty_home)})
    return subprocess.run(["bash", str(SCRIPT), message],
                          cwd=str(d / "clone"), env=e,
                          capture_output=True, text=True, timeout=240)


@posix_only
@needs_rsync
def test_e1_twin_poisoned_manifest_value_scrubbed_and_heals(tmp_path):
    """v5 E1 (5 checks): machine A diverges (checkpoint against a
    second bare), machine B pushes a manifest entry whose MESSAGE is
    credential-shaped, machine A reconciles — the union scrubs the
    VALUE, keeps the entry (append-only), records the scrub marker,
    and the next run appends cleanly (no exit-8 brick). The KEY-shaped
    variant of this cycle is tests/test_harness_integrity.py::
    test_backup_script_union_scrubs_dict_keys; the value variant plus
    the merge_scrubbed_entries audit marker is this lane."""
    d = _new_lane(tmp_path, "e1")
    bare1 = d / "bare.git"
    r1 = _run_bk(d, bare1, "e1 run1")
    assert r1.returncode == 0, r1.stdout + r1.stderr
    bare2 = d / "bare2.git"
    subprocess.run(["git", "init", "-q", "--bare", str(bare2)], check=True)
    r2 = _run_bk(d, bare2, "e1 run2 (to bare2)")
    assert r2.returncode == 0, r2.stdout + r2.stderr

    clone_b = d / "cloneB"
    subprocess.run(["git", "clone", "-q", str(bare1), str(clone_b)],
                   check=True, timeout=120)
    r = subprocess.run(["git", "-C", str(clone_b), "checkout", "-q",
                        "sandbox/backups"], capture_output=True, text=True)
    if r.returncode != 0:
        subprocess.run(["git", "-C", str(clone_b), "checkout", "-q", "-b",
                        "sandbox/backups", "origin/sandbox/backups"],
                       check=True)
    fake = "gh" + "p_" + "e" * 36
    man = clone_b / "harness" / "backups" / "manifest.json"
    doc = json.loads(man.read_text(encoding="utf-8"))
    doc["backups"].append(
        {"seq": 99, "timestamp": "2026-11-15T00:00:00Z",
         "trigger": "event", "message": "poison " + fake,
         "git_head": "deadbee", "git_branch": "main", "main_push": "ok"})
    man.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    subprocess.run(["git", "-C", str(clone_b), "add",
                    "harness/backups/manifest.json"], check=True)
    subprocess.run(["git", "-C", str(clone_b), "-c", "user.name=B",
                    "-c", "user.email=b@x", "commit", "-q",
                    "-m", "poison manifest"], check=True)
    subprocess.run(["git", "-C", str(clone_b), "push", "-q", "origin",
                    "sandbox/backups"], check=True, timeout=120)

    r3 = _run_bk(d, bare1, "e1 run3 (reconcile)")
    assert r3.returncode == 0, (r3.returncode, r3.stdout + r3.stderr)
    pushed = subprocess.run(
        ["git", "-C", str(bare1), "show",
         "sandbox/backups:harness/backups/manifest.json"],
        capture_output=True, text=True, check=True).stdout
    assert fake not in pushed, "E1 token rode the union into the pushed manifest"
    assert "[REDACTED]" in pushed, "E1 no [REDACTED] marker in the message"
    assert "merge_scrubbed_entries" in pushed, (
        "E1 scrub count marker not recorded in the manifest")

    r4 = _run_bk(d, bare1, "e1 run4 (no brick)")
    assert r4.returncode == 0, (r4.returncode, r4.stdout + r4.stderr)


@posix_only
@needs_rsync
def test_e2_twin_remote_file_outside_harness_excluded(tmp_path):
    """v5 E2 (3 checks): a remote-only file OUTSIDE harness/ (planted
    at the branch root of the remote's sandbox/backups) never enters
    the merged tree — the reconcile keeps the LOCAL tree shape — and
    the token is reachable nowhere on the pushed branch."""
    d = _new_lane(tmp_path, "e2")
    bare1 = d / "bare.git"
    r1 = _run_bk(d, bare1, "e2 run1")
    assert r1.returncode == 0, r1.stdout + r1.stderr
    bare2 = d / "bare2.git"
    subprocess.run(["git", "init", "-q", "--bare", str(bare2)], check=True)
    r2 = _run_bk(d, bare2, "e2 run2 (to bare2)")
    assert r2.returncode == 0, r2.stdout + r2.stderr

    clone_b = d / "cloneB"
    subprocess.run(["git", "clone", "-q", str(bare1), str(clone_b)],
                   check=True, timeout=120)
    r = subprocess.run(["git", "-C", str(clone_b), "checkout", "-q", "-b",
                        "sandbox/backups", "origin/sandbox/backups"],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    fake = "gh" + "p_" + "b" * 36
    (clone_b / "POISON.txt").write_text("token " + fake + "\n",
                                        encoding="utf-8")
    subprocess.run(["git", "-C", str(clone_b), "add", "POISON.txt"],
                   check=True)
    subprocess.run(["git", "-C", str(clone_b), "-c", "user.name=B",
                    "-c", "user.email=b@x", "commit", "-q",
                    "-m", "add poison root file"], check=True)
    subprocess.run(["git", "-C", str(clone_b), "push", "-q", "origin",
                    "sandbox/backups"], check=True, timeout=120)

    r3 = _run_bk(d, bare1, "e2 run3 (reconcile)")
    assert r3.returncode == 0, (r3.returncode, r3.stdout + r3.stderr)
    gone = subprocess.run(
        ["git", "-C", str(bare1), "show", "sandbox/backups:POISON.txt"],
        capture_output=True, text=True)
    assert gone.returncode != 0, (
        "E2 remote-only file outside harness/ entered the merged tree")
    manifest = subprocess.run(
        ["git", "-C", str(bare1), "show",
         "sandbox/backups:harness/backups/manifest.json"],
        capture_output=True, text=True, check=True).stdout
    assert fake not in manifest, "E2 token reachable on the pushed branch"


@posix_only
def test_e4_twin_canary_sabotage_exits_five(tmp_path):
    """v5 E4 (2 checks): a sabotaged script copy must die at the
    self-test canary with exit 5 — a silently-blind scanner is worse
    than none. Both mutation shapes from the matrix: the gho_ pattern
    branch re-spelled (gho_ -> ghx_) and the scan's -rEn flags
    drifted to -rn. The copies live in a probe directory that
    DEPTH-MIRRORS the repo layout (probe/scripts/, module + script
    together — RT-i4-C1/A-C1: a flat probe layout derives the
    operand parent as the location identity and the guard refuses
    the lane's own operands rc 6 != 5). The self-test fires BEFORE
    the script's rsync step, so this lane runs without rsync."""
    d = tmp_path / "e4"
    d.mkdir()
    repo = d / "clone"
    subprocess.run(["git", "clone", "-q", str(ROOT), str(repo)],
                   check=True, timeout=120)
    probe = d / "probe" / "scripts"
    probe.mkdir(parents=True)
    shutil.copy(ROOT / "scripts" / "backup_core.py",
                probe / "backup_core.py")
    src = SCRIPT.read_text(encoding="utf-8")
    anchor_pattern = "gho_[A-Za-z0-9]{30,}"
    anchor_flags = "grep -rEn"
    assert anchor_pattern in src, "pattern anchor absent — lane would be vacuous"
    assert anchor_flags in src, "flag anchor absent — lane would be vacuous"

    def run_sabotaged(name, mutated):
        p = probe / name
        p.write_text(mutated, encoding="utf-8")
        e = {k: v for k, v in os.environ.items() if not k.startswith("PC_")}
        empty_home = d / "home-env"
        empty_home.mkdir(exist_ok=True)
        e.update({"PC_BACKUP_REPO": str(repo), "PC_SANDBOX_HOME": str(d),
                  "PC_BACKUP_PUSH_REMOTE": str(d / "nope.git"),
                  "HOME": str(empty_home)})
        return subprocess.run(["bash", str(p), "sabotage probe"],
                              cwd=str(repo), env=e,
                              capture_output=True, text=True, timeout=120)

    r1 = run_sabotaged("sabotaged1.sh",
                       src.replace(anchor_pattern, "ghx_[A-Za-z0-9]{30,}"))
    out1 = r1.stdout + r1.stderr
    assert r1.returncode == 5, (r1.returncode, out1)
    assert "SELF-TEST failed" in out1, out1
    assert "gho" in out1, "the failed canary is not named on the abort surface"
    r2 = run_sabotaged("sabotaged2.sh",
                       src.replace(anchor_flags, "grep -rn"))
    out2 = r2.stdout + r2.stderr
    assert r2.returncode == 5, (r2.returncode, out2)
    assert "SELF-TEST failed" in out2, out2


@posix_only
def test_e5_twin_input_validation_refuses(tmp_path):
    """v5 E5 (2 checks): a bare repo and an unborn-HEAD repo refuse
    exit 2 with a named message — the historical shape died deep
    inside rsync/git with an undocumented raw error. Both refusals
    fire before the rsync step, so this lane runs without rsync."""
    d = tmp_path / "e5"
    d.mkdir()
    bare = d / "bare.git"
    subprocess.run(["git", "init", "-q", "--bare", str(bare)], check=True)

    def run(repo, message):
        e = {k: v for k, v in os.environ.items() if not k.startswith("PC_")}
        empty_home = d / "home-env"
        empty_home.mkdir(exist_ok=True)
        e.update({"PC_BACKUP_REPO": str(repo), "PC_SANDBOX_HOME": str(d),
                  "PC_BACKUP_PUSH_REMOTE": str(bare),
                  "HOME": str(empty_home)})
        return subprocess.run(["bash", str(SCRIPT), message], cwd="/",
                              env=e, capture_output=True, text=True,
                              timeout=120)

    r1 = run(bare, "bare repo probe")
    out1 = r1.stdout + r1.stderr
    assert r1.returncode == 2, (r1.returncode, out1)
    assert "working-tree" in out1, out1
    unborn = d / "unborn"
    subprocess.run(["git", "init", "-q", str(unborn)], check=True)
    r2 = run(unborn, "unborn probe")
    out2 = r2.stdout + r2.stderr
    assert r2.returncode == 2, (r2.returncode, out2)
    assert "no HEAD commit" in out2, out2


@posix_only
@needs_rsync
def test_e6_twin_rsync_checksum_catches_same_size_edit(tmp_path):
    """v5 E6 (1 check): a SAME-SIZE edit (a queued glyph flipped in
    place) must land in the SAME run's checkpoint — the refresh is
    checksum-based (-c), not mtime/size-based; a size-keyed refresh
    skips the file and the checkpoint carries the stale content."""
    d = _new_lane(tmp_path, "e6")
    roadmap = d / "clone" / "harness" / "roadmap.md"
    text = roadmap.read_text(encoding="utf-8")
    assert "\u2610" in text, "roadmap has no queued glyph to flip"
    roadmap.write_text(text.replace("\u2610", "\u25cb", 1),
                       encoding="utf-8")
    r = _run_bk(d, d / "bare.git", "e6 same-size edit")
    assert r.returncode == 0, (r.returncode, r.stdout + r.stderr)
    pushed = subprocess.run(
        ["git", "-C", str(d / "bare.git"), "show",
         "sandbox/backups:harness/roadmap.md"],
        capture_output=True, text=True, check=True).stdout
    assert "\u25cb" in pushed, (
        "E6 same-size edit skipped — the refresh is not checksum-based")


@posix_only
@needs_rsync
def test_e8_twin_hook_rejection_alarm(tmp_path):
    """v5 E8 (2 checks): a receive hook rejecting every push — fetch
    OK, push rejected — must record on the first run (rc 0) and alarm
    on the SECOND consecutive one (exit 7 + the banner). The
    fetch-FAILED streak variant (unreachable remote) already has
    tests/test_harness_integrity.py::
    test_backup_script_alarm_survives_unreachable_remote; this lane
    pins the OTHER half of the streak semantics (fetch ok + push
    failed -> +1)."""
    d = _new_lane(tmp_path, "e8")
    bare1 = d / "bare.git"
    hook = bare1 / "hooks" / "pre-receive"
    hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)
    try:
        r1 = _run_bk(d, bare1, "e8 hook 1")
        assert r1.returncode == 0, (r1.returncode, r1.stdout + r1.stderr)
        r2 = _run_bk(d, bare1, "e8 hook 2")
        out2 = r2.stdout + r2.stderr
        assert r2.returncode == 7, (r2.returncode, out2)
        assert "BRANCH-PUSH-ALARM" in out2, out2
    finally:
        hook.unlink()
