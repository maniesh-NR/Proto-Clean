"""The backup_core module battery — S8 STAGE 3a.

Per the s8-execution-plan coverage table, the After-3a integrity
suite is: the 16 existing integrity tests (unchanged —
_prod_checkout() re-points at the module per ledgered 3a item (1))
+ THIS battery: the module unit tests (Windows-runnable where path
semantics allow, per the platform section — pure functions first),
the seam-anomaly lane (fail-closed exit-6 taxonomy), the demo
re-homes' pytest twins (FOUR of the five — E20/E25/E29/E31-class;
E34's twin lands at STAGE 3c with merge_union), and the ledgered
3a item-(6) root-scope-protection integrity lane.

The neutralization twins drive the module's --test-neutralize hook
END-TO-END through the real bash entrypoint (the module contract's
delivery path: PC_TEST_NEUTRALIZE -> the flag, TEST-mode-only) —
the ported equivalent of the matrix lanes' refusal-block deletion,
with no source string-patching.
"""

import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "sandbox_backup.sh"
MODULE = ROOT / "scripts" / "backup_core.py"

import backup_core  # noqa: E402  (tests/conftest.py — the 3a seam)

POSIX = pytest.mark.skipif(os.name != "posix",
                           reason="drives the bash entrypoint")


# --------------------------------------------------------------- units

def test_sanitize_env_drops_the_scrub_families():
    """The env-scrub pattern port: every GIT_TRACE* variant (present
    and future), GIT_CURL_VERBOSE, the env-based config injection
    family, and the discovery-redirection family (GIT_DIR et al.)
    die; unrelated vars survive."""
    hostile = {
        "PATH": "/usr/bin:/bin", "GIT_TERMINAL_PROMPT": "0",
        "PC_BACKUP_REPO": "/tmp/x", "LANG": "C",
        "GIT_TRACE": "1", "GIT_TRACE2": "1", "GIT_TRACE2_EVENT": "1",
        "GIT_TRACE2_PERF": "1", "GIT_TRACE_PACKET": "1",
        "GIT_CURL_VERBOSE": "1",
        "GIT_CONFIG_KEY_0": "http.verbose",
        "GIT_CONFIG_VALUE_0": "true", "GIT_CONFIG_COUNT": "1",
        "GIT_CONFIG_PARAMETERS": "'http.verbose=true'",
        "GIT_CONFIG_GLOBAL": "/tmp/evil", "GIT_CONFIG_SYSTEM": "/tmp/evil",
        "GIT_DIR": "/elsewhere/.git", "GIT_WORK_TREE": "/elsewhere",
        "GIT_COMMON_DIR": "/elsewhere/.git", "GIT_INDEX_FILE": "x",
        "GIT_OBJECT_DIRECTORY": "y", "GIT_ALTERNATE_OBJECT_DIRECTORIES": "z",
        "GIT_CEILING_DIRECTORIES": "w",
    }
    kept = backup_core.sanitize_env(hostile)
    for name in hostile:
        if name in ("PATH", "GIT_TERMINAL_PROMPT", "PC_BACKUP_REPO",
                    "LANG"):
            assert name in kept
        else:
            assert name not in kept, name
    assert kept["GIT_TERMINAL_PROMPT"] == "0"


def test_redact_userinfo_and_token_shapes():
    """The push-helper sed port: URL-position userinfo stripped
    whole, token shapes replaced with [REDACTED], whitespace-
    position userinfo (scp echo) replaced and labeled."""
    fake = "gh" + "p_" + "a" * 36
    assert backup_core.redact("https://user:pass@host/x") == \
        "https://host/x"
    assert backup_core.redact("see %s now" % fake) == \
        "see [REDACTED] now"
    assert backup_core.redact("err user:pass@host denied") == \
        "err [REDACTED]@host denied"
    # the guarded helpers' combined shape: nothing credential-shaped
    # survives a redacted blob
    blob = ("remote: error %s on https://u:secretpw@127.0.0.1/x.git\n"
            " and git@h:pw@evil:x too\n" % fake)
    out = backup_core.redact(blob)
    assert fake not in out and "secretpw" not in out and "[REDACTED]" in out


def test_normalize_url_host_matrix():
    """The normalizer port, pinned against the spellings the machine
    guard battery judges: every variant must normalize to a github
    (or refused-class) host — the host-suffix rule then refuses it."""
    hosts = {
        "https://GITHUB.com/x.git": "github.com",
        "https://github.com:443/x.git": "github.com",
        "https://github.com//x": "github.com",
        "https://github.com./x.git": "github.com",
        "https://gist.github.com../x.git": "gist.github.com",
        "https://@github.com/x.git": "github.com",
        "https://github.com:/x.git": "github.com",
        "https:///github.com/x.git": "github.com",
        "https:////github.com/x.git": "github.com",
        "https://%67ithub.com/x.git": "%67ithub.com",  # % -> its own refusal
        "ssh://user@evil.com@github.com/x": "github.com",
        "user@evil.com@github.com:x.git": "github.com",
        "git@github.com:/x.git": "github.com",
        "git@github.com:22:x.git": "github.com",
        "https://140.82.121.4/x.git": "140.82.121.4",  # raw-IP refusal
        "https://127.0.0.1:9/x.git": "127.0.0.1",      # loopback exempt
    }
    for spelling, host in hosts.items():
        norm = backup_core._norm_url(spelling)
        got = norm.split("/", 1)[0]
        if "@" in got:
            got = got.rsplit("@", 1)[1]
        got = got.split(":", 1)[0]
        while got.endswith("."):
            got = got[:-1]
        assert got == host, (spelling, got, host)


class _StubConfig:
    """config_ctx seam — never pre-read content: the paths and the
    reader are injected, the production reader stays the module's."""

    def __init__(self):
        self.calls = 0

    def has_push_instead_of(self):
        self.calls += 1
        return False

    def config_paths(self):
        return []

    def include_sections(self):
        return iter(())


class _StubResolver:
    """target-resolver seam: fixed views, no git, no filesystem."""

    def __init__(self, views):
        # views: {operand: (push_view, fetch_view)}
        self.views = views

    def run(self, args):
        raise AssertionError("the stub resolver must not run git")

    def views_for(self, operand):
        return self.views[operand]


def _judge_with_views(operand, views):
    """judge_target with the resolver/config seams injected — pure
    (no git, no filesystem beyond the identity derivation)."""
    class _Combined(_StubConfig, _StubResolver):
        pass
    stub = _Combined()
    stub.views = views
    # patch the module's resolution through the runner seam
    real_resolve = backup_core._resolve_views
    backup_core._resolve_views = (
        lambda op, runner: stub.views_for(op))
    try:
        return backup_core.judge_target(operand, config_ctx=stub)
    finally:
        backup_core._resolve_views = real_resolve


def test_judge_target_refuses_github_family_synthetic():
    """The github-family spellings judge refuse (the URL forms reach
    the host-suffix rule; the message carries the direction label —
    the E32/L1151 'fetch' and L1187 'push' tokens ride this surface),
    with the views stubbed — no git needed."""
    for spelling in ("https://github.com/o/r.git",
                     "https://gist.github.com/x.git",
                     "https://www.github.com/o/r.git",
                     "ssh://user@evil.com@github.com/r"):
        v = _judge_with_views(spelling, {spelling: (spelling, spelling)})
        assert not v.allowed, spelling
        joined = "\n".join(v.messages)
        assert "github host" in joined
        # the PUSH direction is judged first — its label rides the
        # refusal (the insteadOf push-view probe's 'push' token;
        # the line wraps exactly as the bash message did)
        assert "but the push\n   target resolves to a github host" in joined


def test_judge_target_refuses_transport_percent_relative_ip():
    for spelling, reason in (
            ("ext::git-receive-pack /tmp/nowhere.git", "helper-transport"),
            ("fd::17,/tmp/nowhere.git", "helper-transport"),
            ("https://%67ithub.com/r.git", "percent-encoding"),
            ("../bare.git", "relative"),
            ("./bare.git", "relative"),
            ("harness/../../nope.git", "relative"),
            # scp-syntax DIRECT operands carry no scheme and no leading
            # slash — the every-relative refusal catches them first
            # (the remote-carried forms reach the host rules; the
            # machine battery pins both)
            ("git@github.com:22:o/r.git", "relative"),
            ("https://140.82.121.4/r.git", "raw-ip-host")):
        v = _judge_with_views(spelling, {spelling: (spelling, spelling)})
        assert not v.allowed and v.reason == reason, (spelling, v.reason)


def test_judge_target_allows_loopback_and_scratch_synthetic():
    """Loopback is exempt from the raw-IP refusal (the redaction
    lanes' local http sink) and a synthetic absolute scratch path
    judges allow (it canonicalizes to itself, disjoint from the
    identity). Per the plan's platform section the Windows-runnable
    judge_target lanes use SYNTHETIC POSIX-STYLE paths — the guard
    semantics are POSIX-shaped (the bash entrypoint is POSIX-only),
    so the scratch spelling is "/tmp/…", never the platform's
    native temp dir (a Windows "C:\\…" path has no leading slash
    and the every-relative refusal — correctly — fires on it)."""
    v = _judge_with_views("https://127.0.0.1:9/x.git",
                          {"https://127.0.0.1:9/x.git":
                           ("https://127.0.0.1:9/x.git",
                            "https://127.0.0.1:9/x.git")})
    assert v.allowed, v.messages
    scratch = "/tmp/pc-3a-nonexistent-%d" % os.getpid()
    v2 = _judge_with_views(scratch, {scratch: (scratch, scratch)})
    assert v2.allowed, v2.messages


def test_resolve_prod_checkout_is_two_up_canonical():
    """The derivation arithmetic (pinned at S8-PG1-iter4-i1): TWO-UP
    from the module file, canonicalized — equals this checkout root.
    The probe-dir copy derives its probe dir (depth-mirroring), NOT
    the lane operand parent — the flat-layout falsification class."""
    ident = Path(backup_core.resolve_prod_checkout())
    assert ident == ROOT.resolve()
    # the depth-mirrored probe layout: a module copy at
    # <lane>/probe/scripts/ derives <lane>/probe — disjoint from the
    # lane's operands (siblings of probe/)
    import tempfile
    with tempfile.TemporaryDirectory() as lane:
        probe = Path(lane) / "probe" / "scripts"
        probe.mkdir(parents=True)
        copied = probe / "backup_core.py"
        copied.write_text(MODULE.read_text(encoding="utf-8"),
                          encoding="utf-8")
        spec = importlib.util.spec_from_file_location(
            "backup_core_probe", str(copied))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        # both sides CANONICALIZED: the module derives via realpath
        # (macOS /var -> /private/var; Windows short-name RUNNER~1 ->
        # runneradmin) — the expected value must canonicalize the
        # same way, else the TEST asserts a spelling, not the identity
        assert Path(mod.resolve_prod_checkout()) == \
            (Path(lane) / "probe").resolve()
        # the FLAT layout is the FORBIDDEN falsification: a module
        # directly in <lane>/flatmod/ (no scripts/ mirroring depth)
        # derives <lane> — the operand PARENT — which is exactly the
        # falsification the pinned layout exists to prevent
        flat = Path(lane) / "flatmod"
        flat.mkdir()
        flatmod = flat / "backup_core.py"
        flatmod.write_text(MODULE.read_text(encoding="utf-8"),
                           encoding="utf-8")
        spec2 = importlib.util.spec_from_file_location(
            "backup_core_flat", str(flatmod))
        mod2 = importlib.util.module_from_spec(spec2)
        spec2.loader.exec_module(mod2)
        assert Path(mod2.resolve_prod_checkout()) == Path(lane).resolve()


def test_cli_resolve_prints_identity():
    r = subprocess.run([sys.executable, str(MODULE), "resolve"],
                       capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    assert r.stdout.startswith("identity=")
    assert r.stdout.strip().split("=", 1)[1] == str(ROOT.resolve())


def test_cli_neutralize_unknown_check_refused():
    """A vacuous probe is worse than none: an unknown check name
    refuses (loud), never a silent no-op."""
    r = subprocess.run(
        [sys.executable, str(MODULE), "judge-target",
         "--test-neutralize=no-such-check", "--", "/tmp/ok.git"],
        capture_output=True, text=True, timeout=60)
    assert r.returncode == 6, (r.stdout, r.stderr)
    assert "unknown neutralization check" in r.stderr


# ------------------------------------------ config-wiring (production)

@POSIX
def test_config_reader_sees_all_scopes(tmp_path):
    """The production wiring lane (module contract): a config file
    planted in the visible scopes is seen by the DEFAULT reader —
    the bash shim passes only the operand; the module's own
    git-config-derived reader (repo + HOME + XDG + system order)
    is the production path."""
    home = tmp_path / "home"
    xdg = tmp_path / "xdg"
    home.mkdir(); xdg.mkdir()
    (home / ".gitconfig").write_text("[includeIf \"onbranch:x\"]\n\tpath = y\n")
    (xdg / "git").mkdir(parents=True)
    (xdg / "git" / "config").write_text("[include]\n\tpath = z\n")
    ctx = backup_core.ConfigCtx(home=str(home), xdg=str(xdg))
    seen = list(ctx.include_sections())
    assert str(home / ".gitconfig") in seen
    assert str(xdg / "git" / "config") in seen
    assert any(p.endswith(os.path.join("etc", "gitconfig"))
               for p in ctx.config_paths())


# ------------------------------------------------- the end-to-end lanes

def _run_script(env_extra, cwd, message="probe"):
    e = {k: v for k, v in os.environ.items()
         if not k.startswith("PC_")}
    e["HOME"] = str(cwd / "home-env") if (cwd / "home-env").exists() \
        else str(cwd)
    e.update(env_extra)
    return subprocess.run(["bash", str(SCRIPT), message],
                          cwd=str(cwd), env=e,
                          capture_output=True, text=True, timeout=240)


def _mk_lane(tmp_path, name="lane"):
    """clone + bare + home, the machine-battery lane shape."""
    repo = tmp_path / (name + "-clone")
    bare = tmp_path / (name + "-bare.git")
    home = tmp_path / (name + "-home")
    subprocess.run(["git", "clone", "-q", str(ROOT), str(repo)],
                   check=True, timeout=120)
    subprocess.run(["git", "init", "-q", "--bare", str(bare)],
                   check=True)
    subprocess.run(["git", "-C", str(repo), "remote", "set-url",
                    "origin", str(bare)], check=True)
    home.mkdir()
    (home / "ok.py").write_text("print('ok')\n")
    (tmp_path / "home-env").mkdir(exist_ok=True)
    return repo, bare, home


@POSIX
def test_seam_anomaly_module_missing_fail_closed(tmp_path):
    """The seam protocol's fail-closed taxonomy: a missing module
    maps to the refusal exit 6 with a LOUD seam-anomaly label (the
    module-lookup rule's refusal path)."""
    repo, bare, home = _mk_lane(tmp_path)
    probe = tmp_path / "probe" / "scripts"
    probe.mkdir(parents=True)
    # the script copy WITHOUT the module beside it
    (probe / "sandbox_backup.sh").write_text(
        SCRIPT.read_text(encoding="utf-8"), encoding="utf-8")
    r = subprocess.run(
        ["bash", str(probe / "sandbox_backup.sh"), "no module"],
        cwd=str(repo),
        env={"PC_BACKUP_REPO": str(repo), "PC_SANDBOX_HOME": str(home),
             "PC_BACKUP_PUSH_REMOTE": str(bare),
             "HOME": str(tmp_path / "home-env"), "PATH": os.environ["PATH"]},
        capture_output=True, text=True, timeout=120)
    out = r.stdout + r.stderr
    assert r.returncode == 6, out
    assert "SEAM ANOMALY" in out


@POSIX
def test_seam_anomaly_module_garbage_fail_closed(tmp_path):
    """A stubbed module that exits non-zero / emits garbage — the
    seam-anomaly lane of the module contract: module crash (non-zero
    python exit) and malformed output BOTH map to exit 6."""
    repo, bare, home = _mk_lane(tmp_path)
    probe = tmp_path / "probe" / "scripts"
    probe.mkdir(parents=True)
    (probe / "sandbox_backup.sh").write_text(
        SCRIPT.read_text(encoding="utf-8"), encoding="utf-8")
    env_common = {"PC_BACKUP_REPO": str(repo),
                  "PC_SANDBOX_HOME": str(home),
                  "PC_BACKUP_PUSH_REMOTE": str(bare),
                  "HOME": str(tmp_path / "home-env"),
                  "PATH": os.environ["PATH"]}
    # crash: a module that raises
    (probe / "backup_core.py").write_text(
        "import sys\nsys.stderr.write('boom\\n')\nsys.exit(3)\n",
        encoding="utf-8")
    r = subprocess.run(["bash", str(probe / "sandbox_backup.sh"), "crash"],
                       cwd=str(repo), env=dict(env_common),
                       capture_output=True, text=True, timeout=120)
    out = r.stdout + r.stderr
    assert r.returncode == 6 and "SEAM ANOMALY" in out, out
    # malformed: exits 0 with no verdict line
    (probe / "backup_core.py").write_text(
        "import sys\nsys.stdout.write('hello world\\n')\n",
        encoding="utf-8")
    r2 = subprocess.run(["bash", str(probe / "sandbox_backup.sh"), "garbled"],
                        cwd=str(repo), env=dict(env_common),
                        capture_output=True, text=True, timeout=120)
    out2 = r2.stdout + r2.stderr
    assert r2.returncode == 6 and "SEAM ANOMALY" in out2, out2
    # a module that exits 6 WITHOUT a refusal verdict is an anomaly
    # too (truncated output class)
    (probe / "backup_core.py").write_text(
        "import sys\nsys.exit(6)\n", encoding="utf-8")
    r3 = subprocess.run(["bash", str(probe / "sandbox_backup.sh"), "silent6"],
                        cwd=str(repo), env=dict(env_common),
                        capture_output=True, text=True, timeout=120)
    out3 = r3.stdout + r3.stderr
    assert r3.returncode == 6 and "SEAM ANOMALY" in out3, out3


@POSIX
def test_pc_test_neutralize_refused_outside_test_mode(tmp_path):
    """The hook is TEST-MODE-ONLY: in production mode (with the
    opt-in flag) PC_TEST_NEUTRALIZE refuses BEFORE any repo
    operation — zero production contact."""
    r = _run_script({"PC_BACKUP_ALLOW_PRODUCTION": "1",
                     "PC_TEST_NEUTRALIZE": "relative",
                     "PATH": os.environ["PATH"],
                     "HOME": str(tmp_path)},
                    cwd=ROOT, message="neut-in-prod")
    out = r.stdout + r.stderr
    assert r.returncode == 6, out
    assert "TEST-mode-only test hook" in out


@POSIX
def test_neutralized_relative_lands_on_worktree_base(tmp_path):
    """The E20 twin (re-homed at 3a): with the relative refusal
    NEUTRALIZED through the real entrypoint, a remote-carried
    relative operand resolves at the temporary-worktree base and
    lands the checkpoint on an unjudged stand-in — proving the
    refusal load-bearing. The hook's use is printed LOUDLY."""
    repo, bare, home = _mk_lane(tmp_path)
    # the stand-in lives DIRECTLY UNDER /tmp with a unique name (the
    # worktree base is always mktemp -d /tmp/pc-backup.XXXXXX —
    # depth-1 under /tmp, physically /private/tmp on macOS); the
    # remote-carried relative "harness/../../<name>" then resolves at
    # the worktree base to the SAME physical dir regardless of the
    # platform's temp-dir symlink layout (pytest tmp_path is
    # /var/folders on macOS — NOT under /tmp — so the stand-in cannot
    # live there for this mechanism)
    standin_root = Path("/tmp") / ("pc-3a-e20-standin-%d" % os.getpid())
    standin = standin_root / "checkout"
    try:
        subprocess.run(["git", "clone", "-q", str(ROOT), str(standin)],
                       check=True, timeout=120)
        subprocess.run(["git", "-C", str(repo), "remote", "add",
                        "relhide20", "harness/../../" + standin_root.name
                        + "/checkout"], check=True)
        e = {"PC_BACKUP_REPO": str(repo), "PC_SANDBOX_HOME": str(home),
             "PC_BACKUP_PUSH_REMOTE": "relhide20",
             "PC_TEST_NEUTRALIZE": "relative",
             "HOME": str(tmp_path / "home-env"),
             "PATH": os.environ["PATH"]}
        r = subprocess.run(["bash", str(SCRIPT), "e20 twin"],
                           cwd=str(repo), env=e,
                           capture_output=True, text=True, timeout=240)
        out = r.stdout + r.stderr
        assert "NEUTRALIZED CHECK: relative" in out, out
        got = subprocess.run(
            ["git", "-C", str(standin), "rev-parse", "--verify",
             "sandbox/backups"], capture_output=True, text=True)
        assert got.returncode == 0, (
            "the neutralized relative did not land on the stand-in "
            "(the refusal is not load-bearing?): " + out)
        # and the REAL script (hook unset) refuses the same operand
        e2 = dict(e); e2.pop("PC_TEST_NEUTRALIZE")
        r2 = subprocess.run(["bash", str(SCRIPT), "e20 twin control"],
                            cwd=str(repo), env=e2,
                            capture_output=True, text=True, timeout=120)
        assert r2.returncode == 6 and "RELATIVE" in (r2.stdout + r2.stderr)
    finally:
        subprocess.run(["rm", "-rf", str(standin_root)], check=False)


@POSIX
def test_neutralized_pushinsteadof_lands_in_rewrite_target(tmp_path):
    """The E25 twin: with the pushInsteadOf refusal NEUTRALIZED, the
    typed operand's checkpoint lands in the REWRITE TARGET (git's
    push-time rewrite) — the refusal is load-bearing."""
    repo, bare, home = _mk_lane(tmp_path)
    rewrite = tmp_path / "rewrite-target.git"
    subprocess.run(["git", "init", "-q", "--bare", str(rewrite)],
                   check=True)
    subprocess.run(["git", "-C", str(repo), "config",
                    "url." + str(rewrite) + ".pushInsteadOf",
                    str(bare)], check=True)
    # control FIRST (the config present, the hook unset): the refusal
    # fires and the rewrite target stays untouched
    e_ctrl = {"PC_BACKUP_REPO": str(repo), "PC_SANDBOX_HOME": str(home),
              "PC_BACKUP_PUSH_REMOTE": str(bare),
              "HOME": str(tmp_path / "home-env"),
              "PATH": os.environ["PATH"]}
    r_ctrl = subprocess.run(["bash", str(SCRIPT), "e25 twin control"],
                            cwd=str(repo), env=e_ctrl,
                            capture_output=True, text=True, timeout=120)
    out_c = r_ctrl.stdout + r_ctrl.stderr
    assert r_ctrl.returncode == 6 and "pushInsteadOf" in out_c, out_c
    assert subprocess.run(
        ["git", "--git-dir", str(rewrite), "rev-parse", "--verify",
         "sandbox/backups"], capture_output=True).returncode != 0
    e = {"PC_BACKUP_REPO": str(repo), "PC_SANDBOX_HOME": str(home),
         "PC_BACKUP_PUSH_REMOTE": str(bare),
         "PC_TEST_NEUTRALIZE": "pushinsteadof",
         "HOME": str(tmp_path / "home-env"), "PATH": os.environ["PATH"]}
    r = subprocess.run(["bash", str(SCRIPT), "e25 twin"],
                       cwd=str(repo), env=e,
                       capture_output=True, text=True, timeout=240)
    out = r.stdout + r.stderr
    assert "NEUTRALIZED CHECK: pushinsteadof" in out, out
    got = subprocess.run(
        ["git", "--git-dir", str(rewrite), "rev-parse", "--verify",
         "sandbox/backups"], capture_output=True, text=True)
    assert got.returncode == 0, (
        "the neutralized run did not land in the rewrite target: " + out)
    subprocess.run(["git", "-C", str(repo), "config", "--unset",
                    "url." + str(rewrite) + ".pushInsteadOf"], check=True)


@POSIX
def test_neutralized_relative_reaches_unjudged_sink(tmp_path):
    """The E29 twin: with the relative refusal NEUTRALIZED, the
    remote-carried interior-.. operand resolves at the worktree
    base (depth-1 under /tmp) into an unjudged sink — proving the
    every-relative refusal load-bearing."""
    repo, bare, home = _mk_lane(tmp_path)
    sink = Path("/tmp") / ("pc-3a-e29-sink-%d.git" % os.getpid())
    if sink.exists():
        subprocess.run(["rm", "-rf", str(sink)], check=True)
    subprocess.run(["git", "init", "-q", "--bare", str(sink)], check=True)
    subprocess.run(["git", "-C", str(repo), "remote", "add", "relhide",
                    "harness/../../" + sink.name], check=True)
    try:
        e = {"PC_BACKUP_REPO": str(repo), "PC_SANDBOX_HOME": str(home),
             "PC_BACKUP_PUSH_REMOTE": "relhide",
             "PC_TEST_NEUTRALIZE": "relative",
             "HOME": str(tmp_path / "home-env"),
             "PATH": os.environ["PATH"]}
        r = subprocess.run(["bash", str(SCRIPT), "e29 twin"],
                           cwd=str(repo), env=e,
                           capture_output=True, text=True, timeout=240)
        out = r.stdout + r.stderr
        assert "NEUTRALIZED CHECK: relative" in out, out
        got = subprocess.run(
            ["git", "--git-dir", str(sink), "rev-parse", "--verify",
             "sandbox/backups"], capture_output=True, text=True)
        assert got.returncode == 0, (
            "the neutralized interior-.. did not reach the sink: " + out)
    finally:
        subprocess.run(["rm", "-rf", str(sink)], check=False)


@POSIX
def test_neutralized_includeif_materializes_rewrite(tmp_path):
    """The E31 twin: with the include refusal NEUTRALIZED, the
    branch-conditional (includeIf onbranch:sandbox/backups)
    pushInsteadOf is INVISIBLE at guard time (the repo sits on
    main) and ACTIVE at push time (the temporary worktree sits on
    sandbox/backups) — the checkpoint lands in the unjudged rewrite
    target; the refusal is load-bearing."""
    repo, bare, home = _mk_lane(tmp_path)
    rewrite = tmp_path / "rewrite-target.git"
    subprocess.run(["git", "init", "-q", "--bare", str(rewrite)],
                   check=True)
    evil_inc = repo / ".git" / "evil.inc"
    evil_inc.write_text('[url "%s"]\n\tpushInsteadOf = %s\n'
                        % (rewrite, bare), encoding="utf-8")
    subprocess.run(["git", "-C", str(repo), "config",
                    "includeif.onbranch:sandbox/backups.path",
                    str(evil_inc)], check=True)
    e = {"PC_BACKUP_REPO": str(repo), "PC_SANDBOX_HOME": str(home),
         "PC_BACKUP_PUSH_REMOTE": str(bare),
         "PC_TEST_NEUTRALIZE": "include",
         "HOME": str(tmp_path / "home-env"), "PATH": os.environ["PATH"]}
    r = subprocess.run(["bash", str(SCRIPT), "e31 twin"],
                       cwd=str(repo), env=e,
                       capture_output=True, text=True, timeout=240)
    out = r.stdout + r.stderr
    assert "NEUTRALIZED CHECK: include" in out, out
    got = subprocess.run(
        ["git", "--git-dir", str(rewrite), "rev-parse", "--verify",
         "sandbox/backups"], capture_output=True, text=True)
    assert got.returncode == 0, (
        "the neutralized includeIf did not materialize at push time: "
        + out)
    # control: the refusal fires with the hook unset
    e2 = dict(e); e2.pop("PC_TEST_NEUTRALIZE")
    r2 = subprocess.run(["bash", str(SCRIPT), "e31 twin control"],
                        cwd=str(repo), env=e2,
                        capture_output=True, text=True, timeout=120)
    out2 = r2.stdout + r2.stderr
    assert r2.returncode == 6 and "[include" in out2, out2


# ------------------------------------- ledgered 3a item (6): root scope

@POSIX
def test_root_scope_protection_integrity_lane(tmp_path):
    """LEDGERED 3a ITEM (6) (S8-PG1-iter4-i1, A-C1 — the narrowing
    class the parity oracle cannot see): a push operand INSIDE the
    real production checkout but OUTSIDE scripts/ must REFUSE. The
    lane anchors the checkout root INDEPENDENTLY of the module (the
    git toplevel at the lane's own repo position — not the module's
    derivation), so a derivation that shrank the guarded area to
    scripts/ is detected MECHANICALLY: the toplevel/identity
    equality fails, and the operand <toplevel>/harness would judge
    ALLOW under the narrowed identity. Runs only where production
    exists (a refusal probe: the guard judges BEFORE any action,
    zero production contact — the machine refusal-lane pattern);
    E30-style LOUD skip when it is absent (never a silent pass).
    """
    toplevel = subprocess.run(
        ["git", "-C", str(ROOT), "rev-parse", "--show-toplevel"],
        capture_output=True, text=True, timeout=60).stdout.strip()
    if not toplevel:
        pytest.skip("LOUD SKIP: the checkout root cannot be anchored "
                    "independently on this machine (counted, labeled)")
    identity = str(backup_core.resolve_prod_checkout())
    # the INDEPENDENT anchor: the module-derived identity MUST be the
    # checkout root — a one-up (scripts/) narrowing fails HERE
    assert Path(identity) == Path(toplevel).resolve(), (
        "the module-derived identity is not the independently-anchored "
        "checkout root — the guarded area has narrowed: %s vs %s"
        % (identity, toplevel))
    repo, bare, home = _mk_lane(tmp_path, name="rootscope")
    operand = str(Path(toplevel).resolve() / "harness")
    r = subprocess.run(
        ["bash", str(SCRIPT), "root-scope probe"],
        cwd=str(repo),
        env={"PC_BACKUP_REPO": str(repo), "PC_SANDBOX_HOME": str(home),
             "PC_BACKUP_PUSH_REMOTE": operand,
             "HOME": str(tmp_path / "home-env"),
             "PATH": os.environ["PATH"]},
        capture_output=True, text=True, timeout=120)
    out = r.stdout + r.stderr
    assert r.returncode == 6, (
        "a push operand inside the checkout but OUTSIDE scripts/ was "
        "allowed — the root-scope protection failed: " + out)
    assert "production checkout" in out, out


# ------------------------- the hermetic cycle (unchanged expectations)

@POSIX
def test_guard_delegation_keeps_the_clean_lane_green(tmp_path):
    """The parity oracle's clean half: the guarded delegation keeps
    the documented TEST-mode happy path green end-to-end (fresh
    create + append, seq increments, nothing dirtied) — the
    equivalence proof needs the allow side too, not only refusals."""
    repo, bare, home = _mk_lane(tmp_path, name="parity")
    def run(msg):
        return subprocess.run(
            ["bash", str(SCRIPT), msg], cwd=str(repo),
            env={"PC_BACKUP_REPO": str(repo), "PC_SANDBOX_HOME": str(home),
                 "PC_BACKUP_PUSH_REMOTE": str(bare),
                 "HOME": str(tmp_path / "home-env"),
                 "PATH": os.environ["PATH"]},
            capture_output=True, text=True, timeout=240)
    r1 = run("parity first")
    assert r1.returncode == 0, r1.stdout + r1.stderr
    r2 = run("parity second")
    assert r2.returncode == 0, r2.stdout + r2.stderr
    manifest = subprocess.run(
        ["git", "-C", str(repo), "show",
         "sandbox/backups:harness/backups/manifest.json"],
        capture_output=True, text=True, check=True).stdout
    assert json.loads(manifest)["backups"][-1]["seq"] == 2
    status = subprocess.run(["git", "-C", str(repo), "status",
                             "--porcelain"], capture_output=True,
                            text=True, check=True).stdout
    assert status.strip() == "", "the delegation dirtied the checkout"
