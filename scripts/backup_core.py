#!/usr/bin/env python3
"""backup_core — the ported guard + identity core of the sandbox backup.

S8 STAGE 3a (harness/process/s8-execution-plan.md, module contract —
a port without a specified API is a rewrite with extra steps). This
module implements, BEHAVIOR-PRESERVING, the guard block that
scripts/sandbox_backup.sh previously inlined:

  * ``judge_target(operand)`` — the operand guard: both-directions
    resolution (push view per operand shape: typed spelling for
    URL/path, ``remote get-url --push`` for names; fetch view:
    ``ls-remote --get-url`` semantics) and the per-target refusals.

S8 STAGE 3b — THE INVERSION (decision #20 as amended by
harness/backups/allowlist-inversion-evaluation.md; the ledgered 3b
edit list of the execution plan): the guard's semantics change from
the refusal families to the ALLOWLIST. The RETAINED refusals (they
SURVIVE the inversion — the disposition table):

  * the config-level scans — ANY ``url.*.pushInsteadOf`` key and any
    ``[include]/[includeIf]`` section in any visible config FILE, by
    CONTENT (push-time rewrites are invisible to both judged views;
    include conditions materialize in a context the guard does not
    see);
  * the relative-target refusal (the ``--test-neutralize=relative``
    seam — the E20/E29-class mechanism demos ride it; its message
    token ``RELATIVE`` is preserved by fiat);
  * the production-path containment (literal + canonicalized,
    ancestor-canonicalized for non-existent operands — exit
    criterion item 2, the ``|| true`` weakening not inherited).

The RETIRING operand-shape families (transports ``ext::``/``fd::``,
percent-encoded hosts, raw-IP WITH the loopback exemption,
trailing-dot hosts, multi-@, scp spellings, host suffix matching)
are subsumed by THE TYPE CHECK: a resolved effective target that is
not a local absolute filesystem path refuses — no host spellings, no
suffix matching, no URL forms. The message-token rule keeps the
surviving lane asserts green UNEDITED: the type-inversion refusal
carries the direction word (``push``/``fetch`` — the E32/L1153-fetch
and L1189-push tokens) and the relative refusal carries ``RELATIVE``
(L989/v8-E20/v9-E29); a prod-under-``file://`` spelling keeps the
``production checkout`` message (the v7-E15 and machine-L962
push-target lanes + the L1364 REPO lane assert it unedited).

Exit-criterion item 4 (bind-mount reality — DECIDED at STAGE 3b:
device/inode-identity containment is IMPLEMENTED, not
residual-listed): ``realpath`` cannot see through an unprivileged
``unshare -rm mount --bind`` alias, but bind mounts preserve
``st_dev``/``st_ino`` — the operand's canonical ancestor chain is
compared, from the position where it diverges from the identity's
own chain, against the identity's directory-inode set; a component
whose (st_dev, st_ino) belongs to a production directory refuses
(the common prefix is skipped, so legitimate siblings of production
stay legal). The REPO-operand face of the same class rides the
push-time re-canonicalization surface (STAGE 4b per the plan's
staging of the exit-criterion items — the item-2 precedent).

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
    redaction pure functions; PARITY-PINNED to the live bash
    surfaces since STAGE 3b (pattern-parity lanes extract the bash
    scrub case-list and the push helpers' sed rules from the live
    sources at test time and compare).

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


# ------------------------------------------- device/inode containment
# (exit criterion item 4 — DECIDED at S8 STAGE 3b: IMPLEMENTED, not
#  residual-listed. realpath cannot see through an unprivileged
#  `unshare -rm mount --bind` alias, but bind mounts preserve
#  st_dev/st_ino: the alias's directories carry the aliased
#  production directories' identities, so the containment compare
#  works on device/inode pairs instead of path spellings.)

def _chain_components(cpath):
    """The canonical ancestor chain of an already-canonicalized
    absolute path: ['/','/tmp','/tmp/x', ...] — every component from
    the root down."""
    parts = [p for p in cpath.split("/") if p != ""]
    chain = ["/"]
    cur = ""
    for p in parts:
        cur = cur + "/" + p
        chain.append(cur)
    return chain


def _identity_inode_set(identity):
    """The guarded identity's directory-inode set: the identity root
    and every DIRECTORY under it. The .git SUBTREE is not descended
    (a push target without HEAD/refs fails cleanly before any write —
    the .git root's own identity IS collected). Symlinked directories
    are not followed (followlinks=False): realpath already resolves
    symlink operands."""
    inodes = set()
    gitdir = os.path.join(identity, ".git")
    for root, dirs, _files in os.walk(identity):
        try:
            st = os.stat(root)
        except OSError:
            dirs[:] = []
            continue
        inodes.add((st.st_dev, st.st_ino))
        if root == gitdir:
            dirs[:] = []
    return inodes


def _inode_alias(cpt, identity_inodes, identity_chain):
    """The bind-mount alias compare (exit-criterion item 4, mechanics
    pinned at STAGE 3b): the operand's canonical ancestor chain is
    compared against the identity's own chain FROM the position where
    the two diverge — a component whose (st_dev, st_ino) belongs to
    the identity's directory set refuses. The common prefix (left of
    the divergence) is skipped, so legitimate siblings of the
    production checkout (which share only ANCESTORS) stay legal; the
    divergence's right side is where an alias mounts production
    content into an otherwise-disjoint path. Non-existent components
    (the ancestor-canonicalized suffix) skip — item 2's semantics."""
    op = _chain_components(cpt)
    d = None
    for i in range(min(len(op), len(identity_chain))):
        if op[i] != identity_chain[i]:
            d = i
            break
    if d is None:
        d = min(len(op), len(identity_chain))
    for comp in op[d:]:
        try:
            st = os.stat(comp)
        except OSError:
            continue
        if (st.st_dev, st.st_ino) in identity_inodes:
            return True
    return False


# ---------------------------------------------------------- the guard

# The URL normalizer (_norm_url) RETIRED at STAGE 3b with the host
# rules it served: the allowlist type check refuses every URL-typed
# operand by construction — no host spellings, no suffix matching, no
# normalization to judge.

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


def _refuse_url_target(direction):
    """THE INVERSION's own refusal (STAGE 3b): a URL/helper-transport
    spelling is never a TEST push target — the allowlist type check
    refuses it by construction, whatever the host, scheme or
    transport. The message carries the direction word (the
    message-token rule: the v10-E32/L1153 'fetch' and L1189 'push'
    asserts stay green UNEDITED) and never echoes the operand (it may
    embed a credential)."""
    return _Refusal("url-target", [
        "!! refusing: the %s target (PC_BACKUP_PUSH_REMOTE) is a URL — a TEST run" % direction,
        "   addresses ONLY local absolute filesystem paths, physically disjoint",
        "   from the production checkout (the allowlist inversion, decision #20:",
        "   no host spellings, no suffix matching, no URL forms — the",
        "   loopback exemption retired with the raw-IP family it was carved",
        "   from). Point PC_BACKUP_PUSH_REMOTE at a scratch bare repo (see",
        "   harness/backups/README.md).",
    ])


def _refuse_prod_path(direction):
    return _Refusal("prod-path", [
        "!! refusing: env overrides mark this as a TEST run, but the %s" % direction,
        "   target is the production checkout (or inside it / its .git) —",
        "   test traffic never touches it. Point PC_BACKUP_PUSH_REMOTE at a",
        "   scratch bare repo (see harness/backups/README.md).",
    ])


def _refuse_prod_path_canonicalized(direction):
    return _Refusal("prod-path-canonicalized", [
        "!! refusing: env overrides mark this as a TEST run, but the %s" % direction,
        "   target resolves to the production checkout (or inside it / its",
        "   .git) — test traffic never touches it. Point PC_BACKUP_PUSH_REMOTE",
        "   at a scratch bare repo (see harness/backups/README.md).",
    ])


def _refuse_prod_path_inode(direction):
    """The bind-mount alias refusal (exit-criterion item 4 — DECIDED
    at STAGE 3b: implemented)."""
    return _Refusal("prod-path-inode", [
        "!! refusing: the %s target resolves to the production checkout through a" % direction,
        "   bind-mount alias — realpath cannot see through a mount, but the",
        "   alias's directories carry the production inodes (st_dev/st_ino),",
        "   and the containment is device/inode identity (exit criterion item 4,",
        "   decided at S8 STAGE 3b). Point PC_BACKUP_PUSH_REMOTE at a scratch",
        "   bare repo (see harness/backups/README.md).",
    ])


def _judge_file_url_prod_token(target, direction, identity):
    """A prod-under-file:// spelling keeps the production-checkout
    message (the message-token rule): the path-part is judged exactly
    like a path operand (literal + canonicalized) BEFORE the URL
    refusal fires, so the surviving push-target lanes (v7 E15, the
    machine battery's file:// spelling) stay green UNEDITED."""
    ptgt = _strip_one_trailing_slash(target[len("file://"):])
    if not ptgt.startswith("/"):
        return
    if _under_identity(ptgt, identity):
        raise _refuse_prod_path(direction)
    cpt = _canonicalize(ptgt)
    if cpt is None or _under_identity(cpt, identity):
        raise _refuse_prod_path_canonicalized(direction)


def _judge_one(target, direction, identity, config_ctx, neutralize,
               identity_inodes, identity_chain):
    """One direction's judgment — the STAGE-3b INVERTED guard.

    Order: the RETAINED config-level refusals verbatim (they survive
    the inversion), then THE ALLOWLIST TYPE CHECK (the retiring
    operand-shape families are subsumed: URL/helper-transport
    spellings refuse; relative spellings refuse through the RETAINED
    relative refusal — the neutralizable seam; absolute paths proceed
    to containment: literal + canonicalized + the device/inode
    bind-mount containment)."""
    # 1. url.*.pushInsteadOf refusal (RETAINED — SURVIVES the
    #    inversion: git applies pushInsteadOf to direct push operands
    #    AT PUSH TIME, invisible to both judged views).
    if neutralize != "pushinsteadof" and config_ctx.has_push_instead_of():
        raise _refuse_push_instead_of()
    # 2. include/includeIf content refusal (RETAINED — SURVIVES the
    #    inversion: the delivery vector for a context-divergent
    #    rewrite).
    if neutralize != "include":
        for path in config_ctx.include_sections():
            raise _refuse_include(path)
    # 3. THE ALLOWLIST TYPE CHECK (STAGE 3b — the inversion): a
    #    URL-typed or helper-transport-typed target refuses (the
    #    retiring families' operand shapes, subsumed by construction;
    #    the loopback exemption retires with the raw-IP family).
    if "://" in target or "::" in target:
        if target.startswith("file://"):
            _judge_file_url_prod_token(target, direction, identity)
        raise _refuse_url_target(direction)
    # 4. the relative refusal (RETAINED — the --test-neutralize
    #    seam's check; the message token RELATIVE is preserved by
    #    fiat). Neutralized, the push executes from the temporary
    #    worktree base — the unjudged-base mechanism demo.
    if not target.startswith("/"):
        if neutralize != "relative":
            raise _Refusal("relative", [
                "!! refusing: the %s target (PC_BACKUP_PUSH_REMOTE) resolves to a RELATIVE target" % direction,
                "   (however carried — direct operand or a remote's URL) — the push",
                "   executes from a temporary worktree, so a relative target resolves",
                "   somewhere the guard never judged. Use an absolute scratch path",
                "   (see harness/backups/README.md).",
            ])
        return
    # 5. containment: literal + canonicalized (ancestor-canonicalized
    #    for non-existent operands — exit criterion item 2) + the
    #    device/inode bind-mount containment (exit criterion item 4,
    #    decided at STAGE 3b: implemented).
    ptgt = _strip_one_trailing_slash(target)
    if _under_identity(ptgt, identity):
        raise _refuse_prod_path(direction)
    cpt = _canonicalize(ptgt)
    if cpt is None or _under_identity(cpt, identity):
        raise _refuse_prod_path_canonicalized(direction)
    if _inode_alias(cpt, identity_inodes, identity_chain):
        raise _refuse_prod_path_inode(direction)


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
    """The operand guard (the module contract's public surface), the
    STAGE-3b INVERTED semantics: both directions' EFFECTIVE targets
    must be local absolute filesystem paths, physically disjoint
    from the production checkout (the allowlist inversion, decision
    #20). Returns a Verdict. The RETAINED refusals' messages are
    byte-identical to the bash guard's; the inversion's own refusal
    carries the direction word and the RELATIVE/production-checkout
    tokens per the message-token rule (the surviving lane asserts
    stay green UNEDITED — the parity oracle)."""
    if config_ctx is None:
        config_ctx = ConfigCtx(runner=runner)
    if runner is None:
        runner = GitRunner()
    identity = resolve_prod_checkout()
    identity_inodes = _identity_inode_set(identity)
    identity_chain = _chain_components(_canonicalize(identity))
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
            _judge_one(view, direction, identity, config_ctx, neutralize,
                       identity_inodes, identity_chain)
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
