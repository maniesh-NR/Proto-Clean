#!/usr/bin/env python3
"""backup_core — the ported guard + identity core of the sandbox backup.

S8 STAGE 3a (harness/process/s8-execution-plan.md, module contract —
a port without a specified API is a rewrite with extra steps). This
module implements, BEHAVIOR-PRESERVING, the guard block that
scripts/sandbox_backup.sh previously inlined:

  * ``judge_target(operand)`` — the operand guard: both-directions
    resolution (push view per operand shape: typed spelling for
    URL/path, ``remote get-url --push`` for names; fetch view:
    ``ls-remote --get-url`` semantics), the config-class refusals
    (ANY url.*.pushInsteadOf key in visible config; any
    [include]/[includeIf] section in any visible config FILE, by
    CONTENT), the helper-transport (``::``) refusal, the
    percent-encoded-authority refusal, the every-relative refusal,
    the host rules (raw-IP/empty, github suffix), and the
    production-path refusal (literal + canonicalized containment
    against the module-derived identity, with
    ancestor-canonicalization for non-existent operands — exit
    criterion item 2, RE-SPECIFIED at the S8-PG1 cap closure: the
    current ``|| true`` weakening is NOT inherited).
  * ``resolve_prod_checkout()`` — the single-source guarded
    identity: canonicalized dirname(dirname(<module file>)) — the
    TWO-UP repo-root pattern, ancestor-canonicalized, fail-closed
    when the derivation cannot resolve a directory. The ONE-UP
    derivation (identity = the containing scripts/ directory) is
    FORBIDDEN: it would silently narrow the guarded area from the
    checkout root to scripts/ and the narrowing is invisible to the
    parity oracle (pinned at S8-PG1-iter4-i1, RT-i4-C1/A-C1; the
    item-(6) root-scope-protection integrity lane detects it).
  * ``sanitize_env(env)`` / ``redact(text)`` — the env-scrub and
    redaction pure functions, unit-pinned at 3a; the bash env-scrub
    loop and the guarded-push sed stay in bash and are
    PARITY-PINNED to these at STAGE 3b (pattern-parity lanes).

The merge/alarm/state.json core (append_manifest, merge_union,
alarms_check/alarm_raise) cuts over at STAGE 3c — NOT here.

Delivery path (the seam protocol, pinned at the S8-PG1 cap closure —
Arch-M1; spelling corrected at the iter3 cap closure — i2-RT-M1):
the script invokes ``python3 "$(dirname "$0")/backup_core.py"
<subcommand>`` — $0-RELATIVE, no absolute paths, no
cwd-dependence — with a FIXED-SCHEMA line protocol on stdout (one
``key=value`` pair per line; bash reads lines directly, no jq).
Fail-closed taxonomy: ANY seam anomaly — module crash (non-zero
python exit), python3 missing (127), malformed/truncated output —
maps to the refusal exit 6 with a loud seam-anomaly label (the
bash wrapper owns the label; a missing module maps to exit 6 the
same way).

Injection seams for the ported mechanism demos (module contract,
Arch-C3/Arch-M3): the target resolver, the config reader and the
clock are injectable, and an explicit refusal-neutralization test
hook — ``--test-neutralize=<check>`` (refused outside TEST mode by
the DELIVERY PATH: the bash shim translates the TEST-mode-only
environment variable PC_TEST_NEUTRALIZE into the flag, honored only
when the script itself is in TEST mode, never PROD) — exists so the
E20/E25/E29/E31-class lanes neutralize ONE retained check and
assert the incident reproduces: the ported equivalent of deleting a
refusal block, with no source string-patching. Its use is printed
LOUDLY (stderr + a ``neutralized=<check>`` stdout line).

Platform constraints (S8-PG1 Steward-M4/Arch-M5): Python 3.8 floor
(no match/case, no dict |, no str.removeprefix — the documented
trap), stdlib-only, repo-only (scripts/ is not in the wheel).
"""

import os
import re
import subprocess
import sys

__all__ = [
    "Verdict", "CoreError", "ConfigCtx", "GitRunner",
    "resolve_prod_checkout", "judge_target", "sanitize_env", "redact",
    "NEUTRALIZABLE_CHECKS",
]

# The refusal checks the --test-neutralize hook may disable (one at a
# time). Each name maps to a check in _judge_one(); the hook exists to
# prove those refusals load-bearing (the module-seam re-homes of the
# v8 E20 / v9 E25 / v9 E29 / v10 E31 anchor-patching lanes).
NEUTRALIZABLE_CHECKS = ("pushinsteadof", "include", "relative")


class CoreError(Exception):
    """A seam-class failure (identity derivation failure, unknown
    neutralization check): maps to the fail-closed refusal exit 6 at
    the CLI boundary."""


class _Refusal(Exception):
    """An internal guard refusal: carries the short check id (the
    neutralization name) and the exact refusal message lines."""

    def __init__(self, reason, messages):
        Exception.__init__(self, reason)
        self.reason = reason
        self.messages = list(messages)


class Verdict(object):
    """judge_target's result. ``allowed`` is True/False; on refusal,
    ``reason`` is the short check id (e.g. "relative") and
    ``messages`` the refusal text lines (identical, byte-for-byte,
    to the bash guard's messages — the parity oracle)."""

    def __init__(self, allowed, reason=None, messages=()):
        self.allowed = allowed
        self.reason = reason
        self.messages = list(messages)

    def __repr__(self):  # pragma: no cover - debug aid
        return "Verdict(allowed=%r, reason=%r)" % (self.allowed,
                                                   self.reason)


class GitRunner(object):
    """Runs git in the repo cwd (the bash delegates AFTER `cd
    "$REPO"`, so the module inherits the repo as its cwd) — the
    injectable target-resolver/config seam. Every invocation is
    capture_output; no value is ever printed (it may embed a
    credential)."""

    def __init__(self, cwd=None):
        self.cwd = cwd if cwd is not None else os.getcwd()

    def run(self, args):
        try:
            return subprocess.run(["git"] + list(args), cwd=self.cwd,
                                  capture_output=True, text=True,
                                  timeout=60)
        except (OSError, subprocess.SubprocessError):
            return None


class ConfigCtx(object):
    """The config access object. The PRODUCTION path is the
    module-INTERNAL default reader — git-config-derived, all four
    scopes (repo config via ``git rev-parse --git-path config``,
    HOME, XDG, system) — the bash shim passes ONLY the operand,
    never config content. A caller-supplied config_ctx (paths + an
    injectable reader, never pre-read content) exists ONLY as the
    test seam (pinned at the S8-PG1 cap closure — RT-M3/Arch-M3)."""

    def __init__(self, runner=None, home=None, xdg=None, reader=None,
                 repo_dir=None):
        self._runner = runner or GitRunner()
        self._repo_dir = repo_dir if repo_dir is not None else self._runner.cwd
        self._home = home if home is not None else os.environ.get("HOME", "")
        self._xdg = xdg
        self._reader = reader if reader is not None else self._default_reader

    @staticmethod
    def _default_reader(path):
        try:
            with open(path, "r", encoding="utf-8", errors="replace") as f:
                return f.read()
        except OSError:
            return None

    def has_push_instead_of(self):
        """ANY url.*.pushInsteadOf key in visible config refuses the
        run (fail-closed) — push-time rewrites are invisible to
        fetch-side resolution (G1-iter6 RT critical #3)."""
        p = self._runner.run(["config", "--get-regexp",
                              r"^url\..+\.pushinsteadof$"])
        return bool(p is not None and p.returncode == 0
                    and (p.stdout or "").strip())

    def config_paths(self):
        """The four config scopes in the bash guard's order: the
        repo's own config, the user's global, XDG, the system
        config."""
        paths = []
        p = self._runner.run(["rev-parse", "--git-path", "config"])
        if p is not None and p.returncode == 0:
            c = (p.stdout or "").strip()
            if c:
                if not os.path.isabs(c) and self._repo_dir:
                    c = os.path.join(self._repo_dir, c)
                paths.append(c)
        if self._home:
            paths.append(os.path.join(self._home, ".gitconfig"))
        xdg = self._xdg
        if xdg is None:
            xdg = os.environ.get("XDG_CONFIG_HOME", "")
            if not xdg and self._home:
                xdg = os.path.join(self._home, ".config")
        if xdg:
            paths.append(os.path.join(xdg, "git", "config"))
        paths.append(os.path.join(os.sep, "etc", "gitconfig"))
        return paths

    def include_sections(self):
        """Yields (path, matched) for every config file that carries
        an [include]/[includeIf] section — CONTENT inspection, not
        resolution: the section exists in the file whether or not
        its condition matches in this context (G1-iter6-i2 RT
        critical #1)."""
        for path in self.config_paths():
            content = self._reader(path)
            if content is None:
                continue
            if re.search(r"(?mi)^[ \t]*\[include", content):
                yield path


# ------------------------------------------------------------- identity

def _collapse_leading_double_slash(path):
    """POSIX lets implementations keep a leading // — bash's guard
    collapsed it before every physical compare (G1-iter5 RT critical
    #2); the port inherits the collapse."""
    while path.startswith("//"):
        path = path[1:]
    return path


def resolve_prod_checkout():
    """The single-source guarded identity (decision #19c — from the
    3a commit, not a later shim): canonicalized
    dirname(dirname(<module file>)) — the TWO-UP repo-root pattern,
    ancestor-canonicalized, fail-closed (seam exit 6) when the
    derivation cannot resolve a directory. ONE-UP is FORBIDDEN (the
    scripts/-narrowing; see the module docstring)."""
    module_file = os.path.abspath(__file__)
    here = _collapse_leading_double_slash(
        os.path.dirname(os.path.realpath(module_file)))
    root = os.path.dirname(here)
    if not here or not root or not os.path.isdir(root):
        raise CoreError(
            "resolve_prod_checkout: cannot derive the guarded identity "
            "(two-up from the module at %s does not resolve a directory)"
            % module_file)
    return root


def _canonicalize(path):
    """Ancestor-canonicalized canonicalization (exit criterion item
    2): realpath resolves the deepest EXISTING chain — a
    non-existent operand under a scratch ancestor stays LEGAL, an
    operand whose existing ancestor resolves into/under production
    REFUSES; ``None`` (cannot canonicalize at all) refuses."""
    try:
        c = os.path.realpath(path)
    except OSError:
        return None
    if not c:
        return None
    return _collapse_leading_double_slash(c)


def _under_identity(path, identity):
    """Equality-or-descendant-with-separator containment, plus the
    .git variants — the bash guard's four case patterns."""
    if path == identity or path.startswith(identity + os.sep):
        return True
    gitdir = os.path.join(identity, ".git")
    return path == gitdir or path.startswith(gitdir + os.sep)


# ---------------------------------------------------------- the guard

def _norm_url(target):
    """The normalizer, ported line-for-line from the bash _norm_url
    (tr A-Z a-z + the sed program): scheme strip, leading-slash
    strip, repeated userinfo strip, :443/:22 strip, the two
    colon-to-slash forms, // collapse, trailing-dot-host and .git/
    trailing-slash/./-prefix normalizations."""
    s = target.lower()
    s = re.sub(r"^[a-z0-9+.-]+://", "", s, count=1)
    s = re.sub(r"^/+", "", s, count=1)
    while True:
        s2 = re.sub(r"^[^/@]*@", "", s, count=1)
        if s2 == s:
            break
        s = s2
    s = re.sub(r":443(/|$)", r"\1", s)
    s = re.sub(r":22(/|$)", r"\1", s)
    s = re.sub(r"^([^/]+):(/|$)", r"\1\2", s, count=1)
    s = re.sub(r"^([^/]+):([^/].*)$", r"\1/\2", s, count=1)
    s = re.sub(r"//+", "/", s)
    s = re.sub(r"^([^/]+)\./", r"\1/", s, count=1)
    if s.endswith(".git"):
        s = s[:-4]
    if s.endswith("/"):
        s = s[:-1]
    if s.startswith("./"):
        s = s[2:]
    return s


def _strip_one_trailing_slash(path):
    if path.endswith("/"):
        return path[:-1]
    return path


def _refuse_push_instead_of():
    return _Refusal("pushinsteadof", [
        "!! refusing: a url.*.pushInsteadOf key exists in visible git config —",
        "   push-time rewrites are invisible to fetch-side resolution, so a",
        "   TEST run refuses outright. Remove the key or use a clean scratch",
        "   repo (see harness/backups/README.md).",
    ])


def _refuse_include(path):
    return _Refusal("include", [
        "!! refusing: an [include]/[includeIf] section exists in git config",
        "   (%s) — include conditions (onbranch:, gitdir:, hasconfig:) are" % path,
        "   invisible to the guard's context and materialize at push time,",
        "   so a TEST run refuses the class outright (see",
        "   harness/backups/README.md).",
    ])


def _judge_one(target, direction, identity, config_ctx, neutralize):
    """One direction's judgment — the _judge_target port, check for
    check, in the bash's order (the first refusal wins; the message
    token each surviving lane asserts is preserved verbatim)."""
    # 1. url.*.pushInsteadOf refusal (idempotent per direction; the
    #    bash ran it inside _judge_target on each direction too).
    if neutralize != "pushinsteadof" and config_ctx.has_push_instead_of():
        raise _refuse_push_instead_of()
    # 2. include/includeIf content refusal, per visible config FILE.
    if neutralize != "include":
        for path in config_ctx.include_sections():
            raise _refuse_include(path)
    # 3. helper-transport (::) refusal.
    if "::" in target:
        raise _Refusal("helper-transport", [
            "!! refusing: the %s target carries a helper-transport (::) spelling" % direction,
            "   — ext::/fd::/vendor::/… execute an arbitrary command as the push",
            "   itself. Point PC_BACKUP_PUSH_REMOTE at a scratch bare repo (see",
            "   harness/backups/README.md).",
        ])
    # 4. percent-encoded authority refusal.
    authority = target
    if "://" in target:
        authority = target.split("://", 1)[1]
    authority = authority.split("/", 1)[0]
    if "%" in authority:
        raise _Refusal("percent-encoding", [
            "!! refusing: the %s target carries percent-encoding — the transport" % direction,
            "   decodes it before connecting, so the guard cannot judge what it",
            "   reaches. Point PC_BACKUP_PUSH_REMOTE at a scratch bare repo (see",
            "   harness/backups/README.md).",
        ])
    # 5. EVERY relative target refusal.
    if neutralize != "relative":
        if "://" not in target and not target.startswith("/"):
            raise _Refusal("relative", [
                "!! refusing: the %s target (PC_BACKUP_PUSH_REMOTE) resolves to a RELATIVE target" % direction,
                "   (however carried — direct operand or a remote's URL) — the push",
                "   executes from a temporary worktree, so a relative target resolves",
                "   somewhere the guard never judged. Use an absolute scratch path",
                "   (see harness/backups/README.md).",
            ])
    # 6. host rules on the normalized form.
    norm = _norm_url(target)
    host = norm.split("/", 1)[0]
    if "@" in host:
        host = host.rsplit("@", 1)[1]
    host = host.split(":", 1)[0]
    while host.endswith("."):
        host = host[:-1]
    if not host.startswith("127.") and not re.search(r"[^0-9.]", host):
        raise _Refusal("raw-ip-host", [
            "!! refusing: the %s target is a raw-IP (or empty) host — test" % direction,
            "   traffic never targets IP literals; name a scratch path instead",
            "   (see harness/backups/README.md).",
        ])
    if host == "github.com" or host.endswith(".github.com"):
        raise _Refusal("github-host", [
            "!! refusing: env overrides mark this as a TEST run, but the %s" % direction,
            "   target resolves to a github host — test traffic never reaches",
            "   github (github.com, ssh.github.com or ANY subdomain: gist.,",
            "   www., api., …), whatever the spelling. Point PC_BACKUP_PUSH_REMOTE at a",
            "   scratch bare repo (see harness/backups/README.md).",
        ])
    # 7. production-PATH refusal (file:// absolute only; network URLs
    #    carry no path to compare).
    if target.startswith("file:///"):
        ptgt = _strip_one_trailing_slash(target[len("file://"):])
    elif target.startswith("file://"):
        raise _Refusal("file-relative", [
            "!! refusing: a file:// %s target that is not an absolute path —" % direction,
            "   the transport resolves it relative to a base the guard never",
            "   judged. Use a plain absolute scratch path (see",
            "   harness/backups/README.md).",
        ])
    elif "://" in target:
        ptgt = None
    else:
        ptgt = _strip_one_trailing_slash(target)
    if ptgt:
        if _under_identity(ptgt, identity):
            raise _Refusal("prod-path", [
                "!! refusing: env overrides mark this as a TEST run, but the %s" % direction,
                "   target is the production checkout (or inside it / its .git) —",
                "   test traffic never touches it. Point PC_BACKUP_PUSH_REMOTE at a",
                "   scratch bare repo (see harness/backups/README.md).",
            ])
        cpt = _canonicalize(ptgt)
        if cpt is None or _under_identity(cpt, identity):
            raise _Refusal("prod-path-canonicalized", [
                "!! refusing: env overrides mark this as a TEST run, but the %s" % direction,
                "   target resolves to the production checkout (or inside it / its",
                "   .git) — test traffic never touches it. Point PC_BACKUP_PUSH_REMOTE",
                "   at a scratch bare repo (see harness/backups/README.md).",
            ])


def _resolve_views(operand, runner):
    """Both-directions resolution (G1-iter6-i2 RT critical #2): remote
    NAMES — fetch = remote.<n>.url, push = remote.<n>.pushurl when
    set; URL/path operands — fetch = the insteadOf-resolved form
    (ls-remote --get-url, local, no network), push = the TYPED
    operand. Resolved values are NEVER printed (they may embed
    credentials)."""
    fetch_view = operand
    push_view = operand
    p = runner.run(["remote", "get-url", operand])
    if p is not None and p.returncode == 0:
        fetch_view = (p.stdout or "").strip()
        p2 = runner.run(["remote", "get-url", "--push", operand])
        if p2 is not None and p2.returncode == 0:
            push_view = (p2.stdout or "").strip()
        else:
            push_view = ""
    else:
        p3 = runner.run(["ls-remote", "--get-url", operand])
        if p3 is not None and p3.returncode == 0:
            fetch_view = (p3.stdout or "").strip()
        else:
            fetch_view = operand
        push_view = operand
    return push_view, fetch_view


def judge_target(operand, *, config_ctx=None, runner=None,
                 neutralize=None):
    """The operand guard (the module contract's public surface).
    Judges BOTH directions' EFFECTIVE targets against the
    module-derived identity; returns a Verdict. Refusal messages are
    byte-identical to the bash guard's (the parity oracle: the
    surviving lanes' asserts stay green UNEDITED)."""
    if config_ctx is None:
        config_ctx = ConfigCtx(runner=runner)
    if runner is None:
        runner = GitRunner()
    identity = resolve_prod_checkout()
    try:
        push_view, fetch_view = _resolve_views(operand, runner)
        if not fetch_view or not push_view:
            return Verdict(
                False, "unresolvable-target",
                ["!! refusing: the push target could not be resolved (fetch or push view) — a TEST run",
                 "   never pushes to an unverifiable target. Point",
                 "   PC_BACKUP_PUSH_REMOTE at a scratch bare repo (see",
                 "   harness/backups/README.md)."])
        for view, direction in ((push_view, "push"), (fetch_view, "fetch")):
            _judge_one(view, direction, identity, config_ctx, neutralize)
    except _Refusal as r:
        return Verdict(False, r.reason, r.messages)
    return Verdict(True)


# --------------------------------------------- pure scrub/redact ports

_ENV_EXACT = frozenset([
    "GIT_CURL_VERBOSE", "GIT_CONFIG_COUNT", "GIT_CONFIG_PARAMETERS",
    "GIT_CONFIG_GLOBAL", "GIT_CONFIG_SYSTEM", "GIT_DIR",
    "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES",
    "GIT_CEILING_DIRECTORIES",
])

_ENV_PREFIXES = ("GIT_TRACE", "GIT_CONFIG_KEY", "GIT_CONFIG_VALUE")


def _scrubbed_var(name):
    """The bash env-scrub is PATTERN-matched over the live
    environment, not an enumeration: every GIT_TRACE* variant
    (present and future), GIT_CURL_VERBOSE, and git's env-based
    config injection (GIT_CONFIG_KEY*/VALUE*/COUNT/PARAMETERS —
    which could re-enable http.verbose or inject any config) die
    here, plus the discovery-redirection family (G1-iter6 RT
    critical #1: with GIT_DIR exported, every git operation ran on
    a DIFFERENT git dir than the one the guard had compared)."""
    if name in _ENV_EXACT:
        return True
    for prefix in _ENV_PREFIXES:
        if name.startswith(prefix):
            return True
    return False


def sanitize_env(env):
    """The env scrub as a pure function (unit-pinned at 3a; the bash
    loop stays and is PARITY-PINNED to this at STAGE 3b — a child
    cannot scrub the parent's env)."""
    return {k: v for k, v in env.items() if not _scrubbed_var(k)}


_REDACT_RULES = [
    # userinfo in URL position (://user:pass@) — stripped whole
    (re.compile(r"(://)[^/@\s]+:[^/@\s]+@"), r"\1"),
    # token shapes (the push helpers' sed family order)
    (re.compile(r"(ghp_|gho_|ghs_|ghv_|github_pat_)[A-Za-z0-9_]+"),
     r"[REDACTED]"),
    # userinfo in whitespace position (scp-syntax echo)
    (re.compile(r"(\s)[^/@\s]+:[^/@\s]+@"), r"\1[REDACTED]@"),
]


def redact(text):
    """The redaction filter as a pure function (unit-pinned at 3a;
    the guarded-push sed stays in bash and is PARITY-PINNED to this
    at STAGE 3b — the structural witness for the curl-verbose class
    after the loopback lanes convert)."""
    for pattern, repl in _REDACT_RULES:
        text = pattern.sub(repl, text)
    return text


# ---------------------------------------------------------------- CLI

def _cli_judge_target(operand, neutralize):
    verdict = judge_target(operand, neutralize=neutralize)
    if verdict.allowed:
        sys.stdout.write("verdict=allow\n")
        return 0
    for line in verdict.messages:
        sys.stderr.write(line + "\n")
    sys.stdout.write("verdict=refuse\n")
    sys.stdout.write("reason=%s\n" % (verdict.reason or "unknown"))
    return 6


def main(argv):
    args = list(argv[1:])
    if not args:
        sys.stderr.write(
            "usage: backup_core.py resolve\n"
            "       backup_core.py judge-target "
            "[--test-neutralize=<check>] -- <operand>\n")
        return 6
    sub = args.pop(0)
    if sub == "--":
        if not args:
            sys.stderr.write("backup_core: missing subcommand\n")
            return 6
        sub = args.pop(0)
    neutralize = None
    # parse the subcommand's leading options (the bash shim passes
    # the subcommand first, then the flag, then `--` and the operand)
    while args:
        opt = args[0]
        if opt == "--":
            args.pop(0)
            break
        if opt.startswith("--test-neutralize="):
            neutralize = opt.split("=", 1)[1]
            args.pop(0)
            continue
        if opt.startswith("--"):
            sys.stderr.write("backup_core: unknown option %r\n" % opt)
            return 6
        break
    if neutralize is not None and neutralize not in NEUTRALIZABLE_CHECKS:
        sys.stderr.write(
            "!! refusing: unknown neutralization check %r (known: %s) — "
            "a vacuous probe is worse than none\n"
            % (neutralize, ", ".join(NEUTRALIZABLE_CHECKS)))
        return 6
    if neutralize is not None:
        sys.stderr.write(
            "!! NEUTRALIZED CHECK: %s — the refusal is DISABLED for this "
            "run (PC_TEST_NEUTRALIZE; a TEST-mode-only hook that exists "
            "to prove the refusal load-bearing — S8 module contract).\n"
            % neutralize)
        sys.stdout.write("neutralized=%s\n" % neutralize)
    if sub == "resolve":
        try:
            identity = resolve_prod_checkout()
        except CoreError as e:
            sys.stderr.write("!! %s\n" % e)
            sys.stdout.write("verdict=refuse\n")
            return 6
        sys.stdout.write("identity=%s\n" % identity)
        return 0
    if sub == "judge-target":
        if len(args) != 1:
            sys.stderr.write(
                "backup_core: judge-target takes exactly one operand\n")
            return 6
        return _cli_judge_target(args[0], neutralize)
    sys.stderr.write("backup_core: unknown subcommand %r\n" % sub)
    return 6


if __name__ == "__main__":  # pragma: no cover - CLI delivery path
    sys.exit(main(sys.argv))
