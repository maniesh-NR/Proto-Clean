"""The backup_core module battery — S8 STAGE 3a, extended at 3b/3c/4b/5.

Per the s8-execution-plan coverage table, the After-3a integrity
suite is: the 16 existing integrity tests (unchanged —
_prod_checkout() re-points at the module per ledgered 3a item (1))
+ THIS battery: the module unit tests (Windows-runnable where path
semantics allow, per the platform section — pure functions first),
the seam-anomaly lane (fail-closed exit-6 taxonomy), the demo
re-homes' pytest twins (FOUR of the five — E20/E25/E29/E31-class;
E34's twin lands at STAGE 3c with merge_union), and the ledgered
3a item-(6) root-scope-protection integrity lane.

S8 STAGE 3b adds (the ledgered 3b edit list (b)-(e) + exit-criterion
items 4/6/7): the scrub/redaction PATTERN-PARITY lanes (the bash env-
scrub case-list and the push helpers' sed rules extracted from the
LIVE sources at test time and compared against sanitize_env/redact —
a regression in EITHER copy fails the suite), the _git-wrapper
sabotage lane (the transport-allowlist backstop proved load-bearing:
the real entrypoint aborts a rewritten push with "transport ... not
allowed"; the sabotaged copy — the wrapper's flags stripped, the
depth-mirrored probe pattern — attempts the connection instead), the
device/inode bind-mount containment lanes (exit-criterion item 4,
DECIDED at 3b: implemented — an unshare-bind alias of a synthetic
identity refuses; skipped loudly where unshare is unavailable), the
E11b failure-lane pytest twin (the runtime fake-token hook-rejection
witness: the "credentials redacted" label prints and the sentinel is
absent), and the module units CONVERTED to the inverted semantics
(URL operands refuse as url-target; the loopback exemption retired;
_relative unchanged; _norm_url deleted with the host rules).

The neutralization twins drive the module's --test-neutralize hook
END-TO-END through the real bash entrypoint (the module contract's
delivery path: PC_TEST_NEUTRALIZE -> the flag, TEST-mode-only) —
the ported equivalent of the matrix lanes' refusal-block deletion,
with no source string-patching.
"""

import importlib.util
import json
import os
import re
import shutil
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


def test_redact_parity_bash_sed_matches_redact():
    """PATTERN-PARITY (3b edit (d), the evaluation's (iii) extension —
    RT-M1): the push helpers' sed redaction rules extracted from the
    LIVE script text must equal redact()'s rules — a regression in
    EITHER copy (the G1-iter4-i2 executed-leak class) fails the
    suite. Both helpers' sed programs are extracted; the three
    redaction rules (URL-position userinfo, token shapes,
    whitespace-position userinfo) are behavior-compared against
    redact() on a corpus; the trailing indent-only rule is
    structural, not redaction."""
    text = SCRIPT.read_text(encoding="utf-8")
    # the two helpers' sed programs — both must exist and be identical
    sed_lines = [ln.strip() for ln in text.split("\n")
                 if "sed -E " in ln and "ghp_" in ln]
    assert len(sed_lines) == 2, (
        "the push helpers' sed redaction must exist in BOTH copies "
        "(main and branch) — found %d" % len(sed_lines))
    assert sed_lines[0] == sed_lines[1], (
        "the two helpers' sed programs drifted apart — they must stay "
        "in sync (the both-copies rule)")
    prog_match = re.search(r"sed -E '([^']*)'", sed_lines[0])
    assert prog_match, sed_lines[0]
    prog = prog_match.group(1)
    # extract the s/.../.../g rules (ERE, single-quoted program)
    rules = re.findall(r"s(?P<del>[^a-zA-Z0-9\s])((?:(?!(?P=del)).)+)(?P=del)"
                       r"((?:(?!(?P=del)).)+)(?P=del)(?P<flags>[gi]*)",
                       prog)
    # the program's shape: 4 rules (3 redaction + the indent rule)
    assert len(rules) == 4, (prog, rules)
    redaction_rules = [(pat, repl) for _del, pat, repl, _fl in rules
                       if "REDACTED" in repl
                       or (repl == "\\1" and "://" in pat)]
    # behavioral corpus: userinfo URL, token shapes, scp echo, plain
    fake = "gh" + "p_" + "b" * 36

    def sed_apply(sample):
        out = sample
        for pat, repl in redaction_rules:
            py = sed_class_to_python(pat)
            out = re.sub(py, python_repl(repl), out)
        return out

    corpus = [
        "remote: HTTP 401 on https://u:secretpw@127.0.0.1/x.git",
        "error %s denied" % fake,
        "and git@h:pw@evil:x too",
        "fatal: nothing credential-shaped here",
        "https://user:pass@host/x.git",
        "gho_" + "c" * 36 + " and github_pat_" + "d" * 40,
    ]
    for sample in corpus:
        got = sed_apply(sample)
        want = backup_core.redact(sample)
        assert got == want, (sample, got, want)


def sed_class_to_python(ere):
    """Translate the sed -E bracket classes the rules use to Python
    re syntax: [:space:] inside a bracket expression -> \\s."""
    return ere.replace("[:space:]", r"\s")


def python_repl(repl):
    """sed and Python re share the \\1 replacement semantics — the
    extracted replacement passes through UNCHANGED (escaping would
    turn the group reference into a literal)."""
    return repl


def test_redact_parity_remote_plumbing_sed_covers_redact():
    """STAGE 5 SHIM AUDIT (decision #27 — the no-un-pinned-duplication
    requirement): the THIRD redaction copy in the shim — the
    remote-plumbing pre-check that echoes $PUSH_URL redacted on the
    'not a configured remote' refusal (the v8-E22 no-token-echo
    surface; the push helpers' two copies are pinned by the lane
    above) — extracted from the LIVE script must redact every
    credential the module's redact() redacts ON THE OPERAND SHAPE,
    and one class MORE: its userinfo rule is LINE-ANCHORED (^…), so a
    lone scp-shaped operand ('user:pass@host:x' — no leading
    whitespace, the exact shape printf '%s\\n' "$PUSH_URL" emits) is
    redacted whole, where redact()'s whitespace-anchored rule (built
    for multi-word stderr context lines) would not match at the line
    start. The two copies therefore AGREE on the shared families
    (URL-position userinfo, token shapes) and DIVERGE only on the
    anchor class — each scoped to its own input shape; the lane pins
    the agreement, the operand-shape superset, and the structural
    input-shape coupling (the sed only ever sees the lone-operand
    line). With this lane NO duplicated redaction in the shim remains
    un-pinned."""
    text = SCRIPT.read_text(encoding="utf-8")
    # structural: the pre-check site — the lone-operand printf echo,
    # the sed following on the next line, its program single-quoted
    i = text.find('_safe_tgt="$(printf')
    assert i >= 0, (
        "the remote-plumbing pre-check (the redacted operand echo) "
        "not found in the live script")
    j = text.find("sed -E ", i)
    assert 0 <= j - i < 200, (
        "the pre-check's sed invocation drifted away from the printf "
        "echo — the input-shape coupling (a lone-operand line) is "
        "itself the pin's scope")
    m = re.compile(r"'([^']*)'").search(text, j)
    assert m, "the pre-check's sed program not found"
    prog = m.group(1)
    rules = re.findall(
        r"s(?P<del>[^a-zA-Z0-9\s])((?:(?!(?P=del)).)+)(?P=del)"
        r"((?:(?!(?P=del)).)+)(?P=del)(?P<flags>[gi]*)", prog)
    assert len(rules) == 3, (prog, rules)
    redaction_rules = [(pat, repl) for _del, pat, repl, _fl in rules]

    def sed_apply(sample):
        out = sample
        for pat, repl in redaction_rules:
            out = re.sub(sed_class_to_python(pat), python_repl(repl), out)
        return out

    fake = "gh" + "p_" + "a" * 36
    # (a) AGREEMENT on the shared families: URL-position userinfo and
    # token shapes redact identically to redact() — no credential
    # redact() catches survives the third copy
    for sample in [
        "https://u:secretpw@127.0.0.1/x.git",
        "error %s denied" % fake,
        "gho_" + "c" * 36 + " and github_pat_" + "d" * 40,
        "https://user:pass@host/x.git",
    ]:
        got = sed_apply(sample)
        assert got == backup_core.redact(sample), (sample, got)
        assert "secretpw" not in got and "pass" not in got and fake \
            not in got, (sample, got)
    # (b) the OPERAND-SHAPE SUPERSET: a lone line-start userinfo
    # (no leading whitespace) is redacted by the pre-check where
    # redact() alone would leave it — the third copy's reason to
    # exist as a separate line-anchored program, honestly labeled
    lone = "git:secretpw@host:repo"
    assert backup_core.redact(lone) == lone, (
        "redact()'s whitespace-anchored rule should not match a "
        "line-start userinfo — the divergence premise")
    got = sed_apply(lone)
    assert "secretpw" not in got and "[REDACTED]@" in got, got
    # (c) no over-redaction of the clean operand (the E22 shape: a
    # plain unresolvable remote name must stay readable)
    clean = "definitely-not-a-remote"
    assert sed_apply(clean) == clean, sed_apply(clean)
    # (d) the no-credential-survives sweep across every credentialed
    # operand spelling the refusal can echo
    for sample in [
        lone,
        "https://u:secretpw@dead.example.com/x.git",
        "ssh://git:pw@host/repo.git",
        "scp-shaped %s operand" % fake,
    ]:
        got = sed_apply(sample)
        assert "secretpw" not in got and "pw" not in got.replace(
            "[REDACTED]", "") and fake not in got, (sample, got)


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


def test_judge_target_refuses_urls_synthetic():
    """THE INVERSION (3b): every URL-typed spelling refuses as
    url-target — the operand-shape families are subsumed (no host
    spellings, no suffix matching, no URL forms; the loopback
    exemption retired). The message carries the direction word — the
    E32/L1153-'fetch' and L1189-'push' tokens ride this surface —
    with the views stubbed, no git needed."""
    for spelling in ("https://github.com/o/r.git",
                     "https://gist.github.com/x.git",
                     "https://www.github.com/o/r.git",
                     "ssh://user@evil.com@github.com/r",
                     "ext::git-receive-pack /tmp/nowhere.git",
                     "https://140.82.121.4/r.git",
                     "https://127.0.0.1:9/x.git",
                     "https://%67ithub.com/r.git",
                     "file:///tmp/some-scratch.git"):
        v = _judge_with_views(spelling, {spelling: (spelling, spelling)})
        assert not v.allowed, spelling
        assert v.reason == "url-target", (spelling, v.reason)
        joined = "\n".join(v.messages)
        # the PUSH direction is judged first — its label rides the
        # refusal (the message-token rule)
        assert "the push target (PC_BACKUP_PUSH_REMOTE) is a URL" in joined, (
            spelling, joined)
        # the refusal never echoes the operand (it may embed a
        # credential)
        assert spelling not in joined
    # the FETCH-view direction label (the E32/L1153-'fetch' token):
    # a remote whose FETCH url is a URL and push view is a clean
    # local path refuses on the FETCH view
    v = _judge_with_views(
        "ghdiv",
        {"ghdiv": ("/tmp/clean-scratch-bare.git",
                   "https://github.com/maniesh-NR/Proto-Clean.git")})
    assert not v.allowed and v.reason == "url-target"
    assert "the fetch target (PC_BACKUP_PUSH_REMOTE) is a URL" in (
        "\n".join(v.messages))


@pytest.mark.skipif(os.name != "posix",
                    reason="the file://+prod spelling is POSIX-shaped "
                           "(a Windows drive path has no POSIX file-URL "
                           "form the bash entrypoint would ever see; the "
                           "lane judges the REAL identity)")
def test_judge_target_file_url_prod_token_preserved():
    """The message-token rule for prod-under-file:// spellings (3b
    edit (c), exit-criterion item 6): the v7-E15 and machine-L962
    push-target lanes + the L1364 REPO lane assert 'production
    checkout' UNEDITED — a file:// spelling whose path-part is (or
    resolves into) the production checkout keeps the
    production-checkout message; any other file:// spelling is the
    plain URL refusal."""
    prod = backup_core.resolve_prod_checkout()
    for spelling in ("file://" + prod, "file://" + prod + "/.git"):
        v = _judge_with_views(spelling, {spelling: (spelling, spelling)})
        assert not v.allowed, spelling
        assert v.reason in ("prod-path", "prod-path-canonicalized"), (
            spelling, v.reason)
        assert "production checkout" in "\n".join(v.messages)
    scratch = "file:///tmp/pc-3b-scratch-nope-%d.git" % os.getpid()
    v2 = _judge_with_views(scratch, {scratch: (scratch, scratch)})
    assert not v2.allowed and v2.reason == "url-target"


def test_judge_target_refuses_relative_shapes_synthetic():
    """The relative refusal RETAINS its 3a semantics (the neutralizable
    seam — the E20/E29-class demos ride it; the message token
    RELATIVE preserved by fiat). The scp/direct spellings classify as
    relative (no scheme, no leading slash); the retiring helper-
    transport/percent shapes classify as URL (the type check) — the
    reason ids for those families retired with them."""
    for spelling in ("../bare.git", "./bare.git",
                     "harness/../../nope.git",
                     "git@github.com:22:o/r.git"):
        v = _judge_with_views(spelling, {spelling: (spelling, spelling)})
        assert not v.allowed and v.reason == "relative", (
            spelling, v.reason)
        assert "RELATIVE" in "\n".join(v.messages)


def test_judge_target_allows_scratch_refuses_loopback_synthetic():
    """THE INVERSION (3b): a synthetic absolute scratch path judges
    allow (it canonicalizes to itself, disjoint from the identity);
    the loopback URL REFUSES — the exemption retired with the raw-IP
    family it was carved from (the machine-r2/v5-E3/v9-E28 quartet
    lanes convert on this). Per the plan's platform section the
    Windows-runnable judge_target lanes use SYNTHETIC POSIX-STYLE
    paths — "/tmp/…", never the platform's native temp dir."""
    v = _judge_with_views("https://127.0.0.1:9/x.git",
                          {"https://127.0.0.1:9/x.git":
                           ("https://127.0.0.1:9/x.git",
                            "https://127.0.0.1:9/x.git")})
    assert not v.allowed and v.reason == "url-target", v.messages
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
    """The E31 twin (expectation UPDATED at S8 STAGE 4b — the CI
    remediation round 1): with the include refusal NEUTRALIZED, the
    branch-conditional (includeIf onbranch:sandbox/backups)
    pushInsteadOf is INVISIBLE at guard time (the repo sits on
    main) and ACTIVE at push time (the temporary worktree sits on
    sandbox/backups). PRE-4b this landed the checkpoint in the
    unjudged rewrite target — the executed proof that the guard's
    include refusal is load-bearing. POST-4b the push-time recan
    (`_pc_recan_push_target`) re-runs the SAME judge seam INSIDE
    the backup worktree, where the include is ACTIVE: the
    materialized url.*.pushInsteadOf key is VISIBLE and the
    RETAINED fail-closed scan (not the neutralized check — the
    hook neutralizes ONE check) refuses AT PUSH TIME, before the
    branch push, feeding the pinned refusal path. The lane now
    proves BOTH halves: the guard's blind spot (the hook was
    consumed and the guard allowed — the run got past it, the 4b
    banner only prints at the post-guard recan call sites) AND the
    recan catching the push-time materialization — the unjudged-
    landing hazard is CLOSED (nothing lands in the rewrite target).
    The control (hook unset) still refuses at the GUARD."""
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
    assert r.returncode == 6, (
        "the push-time recan should refuse the includeIf-materialized "
        "pushInsteadOf (STAGE 4b): " + out)
    assert "STAGE 4B PUSH-TIME RECAN" in out, out
    assert "pushInsteadOf key exists in visible git config" in out, (
        "the RETAINED pushinsteadof scan must fire on the materialized "
        "config (the hook neutralizes the include check only)", out)
    got = subprocess.run(
        ["git", "--git-dir", str(rewrite), "rev-parse", "--verify",
         "sandbox/backups"], capture_output=True, text=True)
    assert got.returncode != 0, (
        "the push-time recan did NOT catch the includeIf-materialized "
        "pushInsteadOf — the checkpoint landed in the unjudged rewrite "
        "target (a 4b regression): " + out)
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


# ------------------------------------------------- 3b: pattern parity

def test_scrub_parity_bash_loop_matches_sanitize_env():
    """PATTERN-PARITY (3b edit (d), the evaluation's (iii) extension —
    RT-M1): the bash env-scrub loop's case-list extracted from the
    LIVE script must agree with sanitize_env's drop predicate on a
    comprehensive name corpus — a regression in EITHER copy (the
    G1-iter4-i2 executed-leak class) fails the suite. The bash side
    is a child process's own env (it stays in bash); the module side
    is the pinned pure function; the parity lane keeps them honest
    for as long as both exist."""
    text = SCRIPT.read_text(encoding="utf-8")
    m = re.search(r"case \"\$_tv\" in\n\s*(GIT_TRACE\*[^)]*?)\)\s*\n",
                  text)
    assert m, "the env-scrub case-pattern block not found in the live script"
    bash_patterns = [p.strip() for p in m.group(1).split("|")]

    def bash_scrubbed(name):
        for p in bash_patterns:
            if p.endswith("*"):
                if name.startswith(p[:-1]):
                    return True
            elif name == p:
                return True
        return False

    corpus = list(bash_patterns)
    corpus += [p[:-1] + "2_EVENT" for p in bash_patterns if p.endswith("*")]
    corpus += ["GIT_TRACE", "GIT_TRACE1", "GIT_TRACE2_EVENT",
               "GIT_TRACE2_PERF", "GIT_CURL_VERBOSE", "GIT_CONFIG_KEY_0",
               "GIT_CONFIG_VALUE_0", "GIT_CONFIG_COUNT",
               "GIT_CONFIG_PARAMETERS", "GIT_CONFIG_GLOBAL",
               "GIT_CONFIG_SYSTEM", "GIT_DIR", "GIT_WORK_TREE",
               "GIT_COMMON_DIR", "GIT_INDEX_FILE",
               "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES",
               "GIT_CEILING_DIRECTORIES",
               # negatives: near-miss names BOTH sides must keep
               "GIT_CONFIG", "GIT_PREFIX", "GIT_TRACEFOO", "GIT_FOO",
               "GITCONFIG", "GIT_WORKTREE", "PC_BACKUP_PUSH_REMOTE",
               "PATH", "HOME"]
    for name in corpus:
        got = bash_scrubbed(name)
        want = name in backup_core._ENV_EXACT or any(
            name.startswith(p) for p in backup_core._ENV_PREFIXES)
        assert got == want, (name, got, want)


# ------------------------------------------- 3b: the _git wrapper backstop

@POSIX
def test_git_wrapper_transport_backstop_load_bearing(tmp_path):
    """Exit-criterion item 7 (the transport-allowlist backstop,
    BASH-SIDE at 3b): with a pushInsteadOf rewrite planted and the
    config-level refusal neutralized (PC_TEST_NEUTRALIZE=pushinsteadof
    — the hook's purpose), the clean local operand's push is REWRITTEN
    at push time to a network URL — and the _git wrapper's transport
    flags abort it with "transport 'http' not allowed" BEFORE any
    connection (no egress, the bare untouched). The SABOTAGE arm
    (the depth-mirrored probe pattern: a copy of the script + module
    at $lane/probe/scripts with the wrapper's flag injection stripped
    — the identity derives to probe/, disjoint from the operands)
    shows the flags LOAD-BEARING: without them the push attempts the
    connection (a connection-level failure, never the
    transport-refusal message). Zero production contact on both arms.
    """
    repo, bare, home = _mk_lane(tmp_path, name="wrap")
    rewrite_url = "http://127.0.0.1:9/x.git"
    subprocess.run(["git", "-C", str(repo), "config",
                    "url." + rewrite_url + ".pushInsteadOf", str(bare)],
                   check=True)
    try:
        env = {"PC_BACKUP_REPO": str(repo), "PC_SANDBOX_HOME": str(home),
               "PC_BACKUP_PUSH_REMOTE": str(bare),
               "PC_TEST_NEUTRALIZE": "pushinsteadof",
               "HOME": str(tmp_path / "home-env"),
               "PATH": os.environ["PATH"]}
        # control FIRST: the neutralization notice, then the rewritten
        # push refused by the transport gate
        r = subprocess.run(["bash", str(SCRIPT), "wrapper backstop"],
                           cwd=str(repo), env=dict(env),
                           capture_output=True, text=True, timeout=240)
        out = r.stdout + r.stderr
        assert "NEUTRALIZED CHECK: pushinsteadof" in out, out
        assert "transport 'http' not allowed" in out, (
            "the wrapper's flags must abort the rewritten push before "
            "any connection: " + out[-800:])
        got = subprocess.run(["git", "--git-dir", str(bare),
                              "rev-parse", "--verify", "sandbox/backups"],
                             capture_output=True)
        assert got.returncode != 0, "the rewritten push delivered a branch"
        # SABOTAGE arm: the probe copy WITHOUT the flag injection
        probe = tmp_path / "probe" / "scripts"
        probe.mkdir(parents=True)
        src = SCRIPT.read_text(encoding="utf-8")
        wrapper_body = (
            "    git -c protocol.allow=never -c protocol.file.allow=always \\\n"
            "        -c protocol.http.allow=never -c protocol.https.allow=never \\\n"
            "        -c protocol.git.allow=never -c protocol.ssh.allow=never \\\n"
            "        -c protocol.ftp.allow=never -c protocol.ftps.allow=never \\\n"
            "        -c protocol.ext.allow=never \"$@\"\n")
        assert wrapper_body in src, (
            "the wrapper's flag injection moved — update the sabotage "
            "patch to the current spelling (the mutated surface must be "
            "exactly the transport allowlist)")
        sabotaged = src.replace(wrapper_body, "    git \"$@\"\n", 1)
        (probe / "sandbox_backup.sh").write_text(sabotaged,
                                                 encoding="utf-8")
        (probe / "backup_core.py").write_text(
            MODULE.read_text(encoding="utf-8"), encoding="utf-8")
        r2 = subprocess.run(["bash", str(probe / "sandbox_backup.sh"),
                             "wrapper sabotaged"],
                            cwd=str(repo), env=dict(env),
                            capture_output=True, text=True, timeout=240)
        out2 = r2.stdout + r2.stderr
        assert "transport 'http' not allowed" not in out2, (
            "without the flags the refusal is gone — the flags were NOT "
            "the blocker (the sabotage must change the observable): "
            + out2[-800:])
        got2 = subprocess.run(["git", "--git-dir", str(bare),
                               "rev-parse", "--verify", "sandbox/backups"],
                              capture_output=True)
        assert got2.returncode != 0, (
            "without the flags the push must STILL fail (dead port — "
            "no silent delivery)")
    finally:
        subprocess.run(["git", "-C", str(repo), "config", "--unset",
                        "url." + rewrite_url + ".pushInsteadOf"],
                       capture_output=True)


# --------------------------------------- 3b: device/inode containment

def _unshare_bind_available():
    """Whether the mount-namespace alias demonstration is runnable
    here (unshare -rm + mount --bind). Skipped lanes are LOUD, never
    silent (the E30 pattern)."""
    if os.name != "posix":
        return False
    import tempfile
    probe = None
    try:
        probe = tempfile.mkdtemp(prefix="pc-unshare-probe-")
        r = subprocess.run(
            ["unshare", "-rm", "sh", "-c",
             "mount --bind %s %s && stat -c %%i %s"
             % (probe, probe, probe)],
            capture_output=True, text=True, timeout=30)
        return r.returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False
    finally:
        if probe:
            shutil.rmtree(probe, ignore_errors=True)


_NEEDS_UNSHARE = pytest.mark.skipif(
    not _unshare_bind_available(),
    reason="unshare -rm mount --bind unavailable here — the "
           "mount-namespace alias demonstration is skipped LOUDLY "
           "(counted), never silently")


@POSIX
@_NEEDS_UNSHARE
def test_inode_containment_catches_bind_alias(tmp_path):
    """Exit criterion item 4 — DECIDED at S8 STAGE 3b: device/inode
    containment is IMPLEMENTED (not residual-listed). The mechanics,
    pinned here: an unprivileged bind-mount alias of the (SYNTHETIC)
    identity is invisible to realpath, but the alias's directories
    carry the aliased inodes — the operand's canonical ancestor chain,
    compared from its divergence from the identity's chain against the
    identity's directory-inode set, REFUSES; a plain scratch sibling
    (sharing only ancestors) stays legal. The judge runs INSIDE the
    private mount namespace (the bind dies with it) — the identity is
    the synthetic tree, zero production contact."""
    import shlex
    import tempfile
    ident = tmp_path / "ident"
    (ident / "sub").mkdir(parents=True)
    alias = tmp_path / "alias"
    alias.mkdir()
    plain = tmp_path / "plain"
    plain.mkdir()
    snippet = (
        "import sys\n"
        "sys.path.insert(0, %r)\n"
        "import backup_core as b\n"
        "ident = %r\n"
        "inodes = b._identity_inode_set(ident)\n"
        "chain = b._chain_components(b._canonicalize(ident))\n"
        "def judge(op):\n"
        "    cpt = b._canonicalize(op)\n"
        "    if cpt is None or b._under_identity(cpt, ident):\n"
        "        return 'REFUSE'\n"
        "    return 'REFUSE' if b._inode_alias(cpt, inodes, chain) "
        "else 'ALLOW'\n"
        "print('alias:', judge(%r + '/sub/deeper'))\n"
        "print('alias-root:', judge(%r))\n"
        "print('plain:', judge(%r + '/nope.git'))\n"
    ) % (str(ROOT / "scripts"), str(ident), str(alias), str(alias),
         str(plain))
    r = subprocess.run(
        ["unshare", "-rm", "sh", "-c",
         "mount --bind %s %s && python3 -c %s"
         % (shlex.quote(str(ident)), shlex.quote(str(alias)),
            shlex.quote(snippet))],
        capture_output=True, text=True, timeout=60)
    out = r.stdout
    assert "alias: REFUSE" in out, (out, r.stderr)
    assert "alias-root: REFUSE" in out, (out, r.stderr)
    assert "plain: ALLOW" in out, (out, r.stderr)


# ---------------------------------- 3b: the E11b failure-lane twin

@POSIX
def test_e11_failure_redaction_label_witness(tmp_path):
    """The v6-E11b hook-rejection lane's pytest twin (the 3b quartet
    conversion): a push to an EXISTING-but-REJECTING local target —
    the v5-E8 hook-rejection shape whose pre-receive hook echoes a
    runtime-assembled fake token matching the push helpers' sed
    redaction pattern (never a stored token-shaped literal — the
    secret scan would rightly refuse). The failing stderr EMBEDS
    redactable material: the 'credentials redacted' label prints AND
    the fake sentinel is ABSENT from the captured output — a
    misrouted or skipped sed fails the lane (RT-i4-M1). The machine
    suite's r2 redaction witness re-homes here at the conversion."""
    repo, bare, home = _mk_lane(tmp_path, name="e11twin")
    fake = "gh" + "p_" + "e" * 36
    hook = bare / "hooks" / "pre-receive"
    hook.parent.mkdir(exist_ok=True)
    hook.write_text(
        "#!/bin/sh\n"
        "echo \"push rejected: witness token %s (the rejection embeds "
        "redactable material)\" >&2\n"
        "exit 1\n" % fake,
        encoding="utf-8")
    hook.chmod(0o755)
    r = subprocess.run(
        ["bash", str(SCRIPT), "e11 twin failure redaction"],
        cwd=str(repo),
        env={"PC_BACKUP_REPO": str(repo), "PC_SANDBOX_HOME": str(home),
             "PC_BACKUP_PUSH_REMOTE": str(bare),
             "HOME": str(tmp_path / "home-env"),
             "PATH": os.environ["PATH"]},
        capture_output=True, text=True, timeout=240)
    out = r.stdout + r.stderr
    assert r.returncode == 0, out
    assert "credentials redacted" in out, (
        "the guarded push failure must label its redacted stderr: "
        + out[-800:])
    assert fake not in out, "the sentinel token leaked unredacted"


def test_e34_twin_merge_union_prefers_ours(tmp_path):
    """v10 E34's pytest twin (the coverage table's After-3c +1, staged
    since the After-3a cell; S8-PG1-iter3 Arch-m3): the divergence
    union keeps the LOCAL entry on a same-triple collision and audits
    it (merge_triple_conflicts == 1), driven through the real CLI
    delivery path of the module's merge_union (the manifest-union
    subcommand the bash entrypoint delegates to at STAGE 3c). The
    clock seam is exercised on the append path: --test-clock (the
    seam the E34 matrix lane's bash TS patch retired into at 3c)
    pins the manifest entry's timestamp, validated and printed
    loudly; a bad spelling refuses."""
    repo = tmp_path / "wt"
    repo.mkdir()
    man_dir = repo / "harness" / "backups"
    man_dir.mkdir(parents=True)
    man = man_dir / "manifest.json"

    def git(*args):
        return subprocess.run(["git", "-C", str(repo)] + list(args),
                              capture_output=True, text=True, check=True,
                              env=dict(os.environ,
                                       GIT_AUTHOR_NAME="t",
                                       GIT_AUTHOR_EMAIL="t@t",
                                       GIT_COMMITTER_NAME="t",
                                       GIT_COMMITTER_EMAIL="t@t",
                                       GIT_CONFIG_GLOBAL=str(tmp_path / "g"),
                                       GIT_CONFIG_SYSTEM=os.devnull,
                                       HOME=str(tmp_path)))

    def write_manifest(entries):
        doc = {"schema": 2, "note": "Append-only audit trail.",
               "backups": entries}
        man.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")

    def entry(seq, head, message="union demo"):
        return {"seq": seq, "timestamp": "2077-01-01T00:00:00Z",
                "trigger": "event", "message": message,
                "git_head": head, "git_branch": "main", "main_push": "ok",
                "prev_branch_push": "ok"}

    git("init", "-q")
    git("checkout", "-q", "-b", "sandbox/backups")
    ours_head = "c1a1c1a1c1a"
    write_manifest([entry(1, ours_head)])
    git("add", "-A")
    git("commit", "-qm", "ours")
    # theirs: the same (seq, timestamp, message) triple, DIFFERENT
    # git_head content (the E34 shape) + a second, non-colliding entry
    # carrying a token-shaped VALUE and a token-shaped KEY (the
    # keys-and-values scrub must neutralize both in the union output)
    fake = "gh" + "p_" + "f" * 36
    theirs_head = "c2b2c2b2c2b"
    write_manifest([
        entry(1, theirs_head),
        {"seq": 2, "timestamp": "2077-01-02T00:00:00Z",
         "trigger": "event", "message": "theirs extra",
         "git_head": theirs_head, "git_branch": "main",
         "main_push": "ok", "prev_branch_push": "ok",
         ("leaked_" + fake): "value " + fake},
    ])
    git("add", "-A")
    git("commit", "-qm", "theirs")
    git("branch", "theirs-ref")
    git("reset", "--hard", "-q", "HEAD~1")
    assert json.loads(man.read_text())["backups"][0]["git_head"] == ours_head

    env = dict(os.environ,
               MERGE_HEAD_REF="theirs-ref",
               SECRET_PATTERNS=r"ghp_[A-Za-z0-9]{36}",
               GIT_CONFIG_GLOBAL=str(tmp_path / "g"),
               GIT_CONFIG_SYSTEM=os.devnull,
               HOME=str(tmp_path))
    r = subprocess.run([sys.executable, str(MODULE), "manifest-union"],
                       cwd=str(repo), env=env,
                       capture_output=True, text=True, timeout=120)
    out = r.stdout + r.stderr
    assert r.returncode == 0, out
    assert "the LOCAL entry kept" in r.stderr, out
    doc = json.loads(man.read_text(encoding="utf-8"))
    assert doc["merged_divergence"] is True
    assert doc.get("merge_triple_conflicts") == 1, out
    rows = [e for e in doc["backups"]
            if e.get("seq") == 1 and e.get("message") == "union demo"]
    assert len(rows) == 1 and rows[0]["git_head"] == ours_head, doc
    assert theirs_head not in [e.get("git_head") for e in rows]
    scrubbed = [e for e in doc["backups"] if e.get("message") == "theirs extra"]
    assert len(scrubbed) == 1, doc
    assert fake not in json.dumps(doc), "the token survived the union"
    assert any("REDACTED" in k for k in scrubbed[0]), doc
    assert doc.get("merge_scrubbed_entries") == 1, doc

    # the clock seam on the append path: the pinned timestamp lands in
    # the entry; a bad spelling refuses (a vacuous probe is worse than
    # none)
    def append(clock_arg):
        return subprocess.run(
            [sys.executable, str(MODULE), "manifest-append"] + clock_arg,
            cwd=str(repo),
            env=dict(env, MSG="twin append", MAIN_HEAD=ours_head,
                     MAIN_BRANCH="main", MAIN_PUSH="ok"),
            capture_output=True, text=True, timeout=120)

    r = append([])
    assert r.returncode == 0, r.stdout + r.stderr
    assert "2077" not in r.stdout
    r = append(["--test-clock=2077-01-01T00:00:00Z"])
    assert r.returncode == 0, r.stdout + r.stderr
    assert "clock=2077-01-01T00:00:00Z" in r.stdout, r.stdout
    doc = json.loads(man.read_text(encoding="utf-8"))
    last = doc["backups"][-1]
    assert last["timestamp"] == "2077-01-01T00:00:00Z", last
    r = append(["--test-clock=not-a-clock"])
    assert r.returncode == 6, r.stdout + r.stderr


# --------------------------------------- 4b: the push-time re-canonicalization

def _extract_fn(src, name):
    """Extract one bash function from the LIVE script by boundaries:
    from the `name() {` line through the first column-0 `}`."""
    lines = src.splitlines()
    start = next(i for i, l in enumerate(lines)
                 if l.startswith(name + "() {"))
    end = next(i for i in range(start, len(lines)) if lines[i] == "}")
    return "\n".join(lines[start:end + 1])


@POSIX
def test_4b_planted_alias_push_time_recan_refuses(tmp_path):
    """STAGE 4b (residual-list item 3's filesystem face): the guard
    judges $PUSH_URL once, BEFORE step 1; the recan re-runs the SAME
    judge seam on the SAME operand AT PUSH TIME — which IS the
    re-canonicalization, because judge_target's canonicalization is
    the ancestor-canonicalized realpath (the deepest EXISTING chain).
    The pinned scenario follows the guard->push ordering observably:
    (1) the judge seam ALLOWS the operand (a non-existent path under a
    scratch ancestor — the ordering marker: the guard's judgment is
    consumed first), (2) a suffix symlink into the production
    checkout's .git is planted AT the operand — verified LOUDLY
    (lstat S_ISLNK + readlink asserted; a missing anchor is an
    INCONCLUSIVE probe and FAILS the lane, never skips silently),
    (3) the push helper's recan — driven by the instrumented
    extraction driver (the house pattern: the functions extracted
    from the LIVE script by boundaries, _alarms stubbed to record the
    feed) — refuses with exit 6, the module's refusal surface (the
    ``production checkout`` criterion, the operand never echoed), the
    4b banner, and the stub trace ``alarms-fed branch_push=failed``
    proving the pinned refusal ordering (plan 4b (c)/A-m3).
    PRODUCTION CONTAINMENT: the lane executes NO push — the driver
    runs the recan function only, zero mutation anywhere; the
    production checkout's only contact is the read-only realpath
    resolution of the planted alias. Where the production checkout is
    ABSENT the probe is inconclusive and the lane skips LOUDLY
    (E30-style: counted and labeled, never a silent pass)."""
    import shlex
    import stat as stat_mod
    repo, bare, home = _mk_lane(tmp_path, name="recan4b")
    operand = tmp_path / "recan4b-operand"
    anchor = ROOT / ".git"
    if not anchor.is_dir():
        pytest.skip(
            "E30-style LOUD skip: the production checkout's .git is "
            "ABSENT — the planted-alias recan probe is INCONCLUSIVE "
            "without the anchor (counted as a skip, labeled, never a "
            "silent pass)")
    # (1) the guard's judgment verdict, consumed FIRST (ordering
    # marker): the seam allows the not-yet-planted operand
    r0 = subprocess.run(
        [sys.executable, str(MODULE), "judge-target", "--", str(operand)],
        cwd=str(repo), capture_output=True, text=True, timeout=120)
    assert r0.returncode == 0 and "verdict=allow" in r0.stdout, (
        r0.returncode, r0.stdout, r0.stderr)
    # (2) plant the alias AFTER the judgment — the race shape itself
    os.symlink(str(anchor), str(operand))
    st = os.lstat(str(operand))
    assert stat_mod.S_ISLNK(st.st_mode), (
        "the alias did not plant — the probe is INCONCLUSIVE, failing "
        "the lane rather than passing vacuously")
    assert os.readlink(str(operand)) == str(anchor)
    # (3) the push helper's recan, via the instrumented extraction
    # driver (functions from the LIVE script; _alarms stubbed)
    src = SCRIPT.read_text(encoding="utf-8")
    seam_fn = _extract_fn(src, "_pc_seam_anomaly")
    recan_fn = _extract_fn(src, "_pc_recan_push_target")
    trace = tmp_path / "alarms-trace"
    driver = (
        "set -euo pipefail\n"
        "TEST_MODE=1\n"
        "_PC_NEUT=\"\"\n"
        "PC_MODULE=%s\n"
        "PUSH_URL=%s\n"
        "BRANCH_PUSH=ok\n"
        "MAINPUSH_ALARM=0\n"
        "_alarms() { printf 'alarms-fed branch_push=%%s\\n' "
        "\"$BRANCH_PUSH\" >> %s; }\n"
        "%s\n"
        "%s\n"
        "_pc_recan_push_target\n"
    ) % (shlex.quote(str(MODULE)), shlex.quote(str(operand)),
         shlex.quote(str(trace)), seam_fn, recan_fn)
    r = subprocess.run(["bash", "-c", driver], cwd=str(repo),
                       capture_output=True, text=True, timeout=120)
    out = r.stdout + r.stderr
    assert r.returncode == 6, (r.returncode, out)
    assert "verdict=refuse" in out, out
    assert "production checkout" in out, (
        "the module's refusal surface (the canonicalized production "
        "criterion) must print — the operand itself must not", out)
    assert str(ROOT) not in out.split("verdict=refuse")[0], (
        "the operand's resolution must never be echoed raw", out)
    assert "STAGE 4B PUSH-TIME RECAN" in out, out
    assert "SEAM ANOMALY" not in out, (
        "the refusal path fired, not the seam-anomaly taxonomy", out)
    trace_lines = trace.read_text(encoding="utf-8").splitlines()
    assert trace_lines == ["alarms-fed branch_push=failed"], trace_lines


def test_4b_recan_call_site_positions():
    """STAGE 4b: the recan's THREE call sites and its refusal-path
    ordering, pinned structurally (grep-based, Windows-runnable —
    the honest label of the index-rescan position lane applies: a
    position pin, not a behavioral one; the behavioral surface is
    the planted-alias driver lane above). Pins: the function is
    defined BEFORE the push helpers (with _alarms, whose first use
    is inside the recan — the move is load-bearing); it is the FIRST
    statement of _push_main and _push_branch (the helper backstops,
    covering the healed-merge retry); it sits between the 5b
    state-inventory seam check and the 5c manifest-append delegation
    (the pre-append gate: nothing is recorded for a refused push);
    and inside the function the refusal path is ordered print ->
    banner -> BRANCH_PUSH=failed -> _alarms -> exit 6."""
    src = (ROOT / "scripts" / "sandbox_backup.sh").read_text(encoding="utf-8")
    lines = src.splitlines()

    def find(pred, start=0):
        return next(i for i, l in enumerate(lines)
                    if i >= start and pred(l))

    recan_def = find(lambda l: l.startswith("_pc_recan_push_target() {"))
    recan_end = find(lambda l: l == "}", recan_def)
    alarms_def = find(lambda l: l.startswith("_alarms() {"))
    push_main = find(lambda l: l.strip() == "_push_main() {")
    push_branch = find(lambda l: l.strip() == "_push_branch() {")
    assert alarms_def < recan_def, (
        "_alarms must be defined before the recan (the recan's "
        "refusal path feeds it)")
    assert recan_end < push_main < push_branch, (
        "the recan must be defined before BOTH push helpers")
    for name, idx in (("_push_main", push_main), ("_push_branch",
                                                   push_branch)):
        head = lines[idx + 1:idx + 6]
        assert any(l.strip() == "_pc_recan_push_target" for l in head), (
            "the recan must be the push helper's first statement "
            "(%s): %r" % (name, head[:2]))
    inv5b = find(lambda l: "state-inventory" in l)
    seam5b = find(lambda l: "could not write the sandbox state" in l,
                  inv5b)
    inv5c = find(lambda l: '"$PC_MODULE" manifest-append' in l, seam5b)
    gate = find(lambda l: l.strip() == "_pc_recan_push_target", seam5b)
    assert seam5b < gate < inv5c, (
        "the pre-append gate must sit between the 5b seam check and "
        "the 5c manifest-append delegation (nothing is recorded for "
        "a refused push)")
    body = "\n".join(lines[recan_def:recan_end + 1])
    assert '[ "$TEST_MODE" = 1 ] || return 0' in body, (
        "the recan is TEST-mode-gated — a PROD-mode recan would "
        "refuse the legitimate origin target")
    order = [body.index(t) for t in (
        "verdict=refuse", "PUSH-TIME RECAN", 'BRANCH_PUSH="failed"',
        "_alarms || true", "exit 6")]
    assert order == sorted(order), (
        "the pinned refusal ordering (print -> banner -> failed -> "
        "_alarms -> exit 6) is load-bearing", body)


# ------------------------------------------- S8 STAGE 5 — the shim
# contract (open decision 4 DECIDED: SHIM — decision #27). The bash
# entrypoint STAYS as the thin compatibility layer over the module:
# the pinned stays-in-bash surfaces (orchestration, lock, CLI/env
# parsing, secret scan + self-test, env scrub, guarded push helpers,
# the _git wrapper) and NOTHING that duplicates the ported core.
# These lanes pin that architecture MECHANICALLY (the structural
# pins are Windows-runnable text analysis, the 4b position-pin
# pattern; the behavioral lanes drive the REAL entrypoint).

# the module's CLI dispatch — the shim must invoke EXACTLY this set
_STAGE5_SUBCOMMANDS = frozenset([
    "resolve", "judge-target", "state-inventory", "manifest-append",
    "manifest-union", "alarms-check",
])


def _stage5_code_lines():
    """The shim's CODE (full-line comments stripped — the design
    commentary names retired surfaces like PROD_CHECKOUT historically;
    the pin is about what EXECUTES)."""
    src = (ROOT / "scripts" / "sandbox_backup.sh").read_text(
        encoding="utf-8")
    return "\n".join(l for l in src.splitlines()
                     if not l.lstrip().startswith("#"))


def test_stage5_shim_thin_no_duplicated_core():
    """STAGE 5 (decision #27, the SHIM option): no duplicated business
    logic remains in the bash entrypoint. Pins, all mechanical:
    (1) zero Python heredocs / inline python (the 3c cutover deleted
    the three heredocs; a regression re-introducing inline python is
    the dual-implementation class the plan forbids); (2) EVERY
    python3 invocation targets "$PC_MODULE" — no alternate execution
    path; (3) the invoked subcommand set EQUALS the module's CLI
    dispatch set (single source: no orphan seam on either side);
    (4) the retired bash surfaces stay deleted (PROD_CHECKOUT,
    _norm_url, the bash _judge_target function); (5) the module owns
    every state write — no bash-side manifest.json / state.json /
    failcount writes, no jq/json.tool side channel; (6) _alarms
    gathers FACTS and delegates the semantics (alarms-check), with
    no streak arithmetic and no exit inside the function (the
    cc8de16 return-1 contract)."""
    code = _stage5_code_lines()
    # (1) no inline python of any shape
    assert re.search(r"<<-?\s*['\"]?PY", code) is None, (
        "a Python heredoc is back in the shim — the 3c cutover "
        "forbids dual implementations")
    assert "python3 -c" not in code and "python -c" not in code
    assert re.search(r"python3?\s+-(\s|$)", code) is None
    assert re.search(r"python3?\s*<<", code) is None
    # (2) every python3 invocation goes through the module seam
    calls = re.findall(r"python3\s+([^\n]+)", code)
    assert calls, "the shim must delegate to the module"
    for c in calls:
        assert c.startswith('"$PC_MODULE"'), (
            "a python3 invocation bypasses the $PC_MODULE seam: %r" % c)
    # (3) the invoked set == the module's dispatch set
    invoked = set(re.findall(r'python3 "\$PC_MODULE" ([a-z][a-z-]*)',
                             code))
    assert invoked == set(_STAGE5_SUBCOMMANDS), invoked
    mod = (ROOT / "scripts" / "backup_core.py").read_text(
        encoding="utf-8")
    dispatched = set(re.findall(r'if sub == "([a-z][a-z-]*)"', mod))
    assert dispatched == set(_STAGE5_SUBCOMMANDS), dispatched
    # (4) retired surfaces stay deleted
    assert "PROD_CHECKOUT" not in code, (
        "the bash PROD_CHECKOUT constant is back — decision #19c "
        "single-sources the identity in the module")
    assert "_norm_url" not in code
    assert re.search(r"^_judge_target\(\)", code, re.M) is None
    # (5) the module owns the state writes
    assert re.search(
        r">+\s*[\"']?[^\n]*(manifest\.json|state\.json"
        r"|pc-backup-failcount)", code) is None, (
        "a bash-side state write is back — the module owns the "
        "manifest/inventory/failcount writes (3c cutover)")
    assert "jq " not in code and "json.tool" not in code
    # (6) _alarms delegates; no semantics, no exit inside
    lines = code.splitlines()
    a0 = next(i for i, l in enumerate(lines)
              if l.startswith("_alarms() {"))
    a1 = next(i for i, l in enumerate(lines) if i > a0 and l == "}")
    body = "\n".join(lines[a0:a1 + 1])
    assert "alarms-check" in body, (
        "_alarms must delegate the streak semantics to the module")
    assert "$((" not in body, (
        "streak arithmetic in bash duplicates the module's "
        "alarms_check semantics")
    assert re.search(r"\bexit\b", body) is None, (
        "_alarms must RETURN 1 on a seam anomaly, never exit "
        "(cc8de16: an exit inside the function exits the shell)")
    assert "return 1" in body


def test_stage5_seam_resolution_hooks_and_exit_contract():
    """STAGE 5 structural pin (Windows-runnable): the compatibility
    contract the shim option preserves. (1) the $0-relative module
    lookup resolves to an ABSOLUTE PHYSICAL path BEFORE any cd (the
    db6b308 defect class); (2) the seam-anomaly taxonomy exits 6;
    (3) PC_TEST_NEUTRALIZE / PC_TEST_CLOCK translate to module flags
    ONLY in TEST mode, each with a PROD refusal (exit 6), and the
    forwarding tokens ride the delegation calls; (4) the shim's
    explicit exit-code inventory is EXACTLY the documented set
    2/3/4/5/6/7/8 (0 is the implicit success; 1/128 pass through
    set -e) and the backups README's Exit codes paragraph names
    every one of them."""
    code = _stage5_code_lines()
    # (1) module resolution — $0-relative, absolute-physical, pre-cd
    assert 'PC_MODULE="$_pc_dir/backup_core.py"' in code
    dirline = next(l for l in code.splitlines()
                   if l.startswith("_pc_dir="))
    assert 'dirname "$0"' in dirline and "pwd -P" in dirline, dirline
    assert code.index("PC_MODULE=") < code.index('\ncd "$REPO"'), (
        "PC_MODULE must resolve BEFORE any cd — the temp worktree "
        "carries no scripts/ (the db6b308 production-run defect)")
    # (2) the fail-closed seam taxonomy
    lines = code.splitlines()
    s0 = next(i for i, l in enumerate(lines)
              if l.startswith("_pc_seam_anomaly() {"))
    s1 = next(i for i, l in enumerate(lines) if i > s0 and l == "}")
    assert "exit 6" in "\n".join(lines[s0:s1 + 1])
    # (3) TEST-mode-only hook translation + forwarding
    for var, flag, held in (
            ("PC_TEST_NEUTRALIZE", "--test-neutralize=$_PC_NEUT",
             '_PC_NEUT="$PC_TEST_NEUTRALIZE"'),
            ("PC_TEST_CLOCK", '--test-clock="$_PC_CLOCK"',
             '_PC_CLOCK="$PC_TEST_CLOCK"')):
        b0 = next(i for i, l in enumerate(lines)
                  if ('if [ -n "${%s:-}" ]; then' % var) in l)
        b1 = next(i for i, l in enumerate(lines)
                  if i > b0 and l == "fi")
        block = "\n".join(lines[b0:b1 + 1])
        assert '[ "$TEST_MODE" = 1 ]' in block, (
            "%s must be TEST-mode-gated" % var)
        assert held in block and "exit 6" in block, (
            "%s needs the TEST-mode hold and the PROD refusal" % var)
        assert flag in code, (
            "the %s forwarding token is missing from the "
            "delegation calls" % var)
    assert code.count("--test-neutralize=$_PC_NEUT") >= 2, (
        "the neutralize hook must pass through BOTH the guard and "
        "the push-time recan (same seam, same flags)")
    # (4) the exit-code contract — code <-> README agreement
    exits = set(int(n) for n in re.findall(r"\bexit (\d+)\b", code))
    assert exits == {2, 3, 4, 5, 6, 7, 8}, exits
    readme = (ROOT / "harness" / "backups" / "README.md").read_text(
        encoding="utf-8")
    i = readme.index("Exit codes:")
    para = readme[i:i + 1600]
    for n, word in ((0, "ok"), (2, "usage"), (3, "lock"),
                    (4, "secret"), (5, "scan"), (6, "refused"),
                    (7, "main-push"), (8, "unresolvable")):
        assert re.search(r"\b%d %s" % (n, word), para), (
            "the README Exit codes paragraph must name %d %s" % (n, word))


@POSIX
def test_stage5_clock_hook_refused_in_prod(tmp_path):
    """STAGE 5: PC_TEST_CLOCK is TEST-mode-only — in production mode
    (with the opt-in flag) it refuses exit 6 BEFORE any repo
    operation, and the module's clock seam is never reached (no
    PINNED CLOCK banner). The neutralize hook's PROD refusal is
    pinned above; this is the clock twin (the 3c seam's delivery
    path through the shim)."""
    r = _run_script({"PC_BACKUP_ALLOW_PRODUCTION": "1",
                     "PC_TEST_CLOCK": "2077-01-02T03:04:05Z",
                     "PATH": os.environ["PATH"],
                     "HOME": str(tmp_path)},
                    cwd=ROOT, message="clock-in-prod")
    out = r.stdout + r.stderr
    assert r.returncode == 6, out
    assert "TEST-mode-only test hook" in out
    assert "PINNED CLOCK" not in out, (
        "the refusal must fire BEFORE the module seam is reached")


@POSIX
def test_stage5_unknown_neutralize_fails_closed_e2e(tmp_path):
    """STAGE 5: the shim never bypasses Python-side validation. An
    UNKNOWN neutralization check passes the shim's TEST-mode gate
    (the shim does not enumerate checks — the module owns the
    allowlist) and the module REFUSES it; the shim's seam parse sees
    exit 6 without a refusal verdict and maps it to the fail-closed
    SEAM ANOMALY exit 6. Nothing is pushed. Fires at the guard,
    pre-rsync — runs anywhere bash runs."""
    repo, bare, home = _mk_lane(tmp_path, "s5unk")
    e = {"PC_BACKUP_REPO": str(repo), "PC_SANDBOX_HOME": str(home),
         "PC_BACKUP_PUSH_REMOTE": str(bare),
         "PC_TEST_NEUTRALIZE": "bogus-check",
         "HOME": str(tmp_path / "home-env"),
         "PATH": os.environ["PATH"]}
    r = subprocess.run(["bash", str(SCRIPT), "unknown neutralize"],
                       cwd=str(repo), env=e,
                       capture_output=True, text=True, timeout=120)
    out = r.stdout + r.stderr
    assert r.returncode == 6, out
    assert "unknown neutralization check" in out, (
        "the module's validation refusal must surface through the "
        "shim (no silent bypass): " + out)
    assert "SEAM ANOMALY" in out, (
        "exit 6 without a well-formed verdict is a seam anomaly — "
        "fail-closed: " + out)
    assert subprocess.run(
        ["git", "--git-dir", str(bare), "rev-parse", "--verify",
         "sandbox/backups"], capture_output=True).returncode != 0, (
        "nothing may be pushed for a refused run")


@POSIX
def test_stage5_clock_and_message_forwarding_e2e(tmp_path):
    """STAGE 5: the full forwarding chain through the REAL entrypoint
    — the message ARGUMENT reaches the module's manifest entry, the
    PC_TEST_CLOCK ENV reaches the module's --test-clock seam and
    lands as the entry timestamp, and the output contract survives
    the delegation (the module's loud PINNED CLOCK banner, its
    clock=/entry=/streak= protocol lines, the shim's manifest-entry
    echo and completion line). rsync-gated (the entrypoint's
    harness/ refresh step); CI POSIX legs ship rsync."""
    if shutil.which("rsync") is None:
        pytest.skip("rsync not installed — the entrypoint lanes need "
                    "it (the script's harness/ refresh step)")
    repo, bare, home = _mk_lane(tmp_path, "s5fwd")
    if subprocess.run(["git", "-C", str(repo), "rev-parse", "--verify",
                       "-q", "main"],
                      capture_output=True).returncode != 0:
        subprocess.run(["git", "-C", str(repo), "branch", "main"],
                       check=True)
    pinned = "2077-01-02T03:04:05Z"
    msg = "stage5 forwarding witness"
    e = {"PC_BACKUP_REPO": str(repo), "PC_SANDBOX_HOME": str(home),
         "PC_BACKUP_PUSH_REMOTE": str(bare), "PC_TEST_CLOCK": pinned,
         "HOME": str(tmp_path / "home-env"),
         "PATH": os.environ["PATH"]}
    r = subprocess.run(["bash", str(SCRIPT), msg], cwd=str(repo),
                       env=e, capture_output=True, text=True,
                       timeout=240)
    out = r.stdout + r.stderr
    assert r.returncode == 0, out
    # the module's seam output survives the shim (loud + protocol)
    assert "!! PINNED CLOCK: " + pinned in out, out
    assert "clock=" + pinned in out, out
    assert "== manifest entry #1: " + msg in out, out
    assert "entry=1" in out and "streak=0" in out, out
    assert "== backup complete:" in out, out
    assert "SEAM ANOMALY" not in out and "MAIN-PUSH-ALARM" not in out
    # the argument + env landed in the PUSHED manifest entry
    show = subprocess.run(
        ["git", "--git-dir", str(bare), "show",
         "sandbox/backups:harness/backups/manifest.json"],
        capture_output=True, text=True, timeout=60)
    assert show.returncode == 0, show.stderr
    doc = json.loads(show.stdout)
    entry = doc["backups"][-1]
    assert entry["message"] == msg, entry
    assert entry["timestamp"] == pinned, entry
    assert entry["seq"] == 1, entry
