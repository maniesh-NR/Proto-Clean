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
stay legal). Scope, corrected at the S8 STAGE-6 gate (2026-12-03,
RT-M1/Arch-M1): the device/inode containment is wired for the
PUSH_REMOTE operand only — the judge seam and the 4b push-time
recans judge $PUSH_URL, never $REPO. The REPO operand is guarded by
the shim's path-spelling compares (literal, physical pwd -P,
git-dir identity/containment); a bind-mount alias of the production
checkout presented as PC_BACKUP_REPO in TEST mode passes those
compares, and that face is RESIDUAL-LISTED by this gate's finding
(the backups README frozen list item 7 + deferred-findings #17) —
the earlier claim that this face "rides the push-time
re-canonicalization" was false and is corrected here.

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

S8 STAGE 3c — MERGE/ALARM/STATE.JSON CUTOVER (the execution plan's
combined 3c surface; the three Python heredocs are DELETED from the
bash entrypoint — no dual implementations):

  * ``state_inventory(...)`` — the sandbox inventory (heredoc 1):
    the state.json document with credential-WORD and credential-SHAPE
    filtering; names are never printed, only the COUNTS are recorded.
  * ``append_manifest(...)`` — the manifest append (heredoc 2): the
    git-history recovery of an unparseable working copy (never a
    silent reset), the schema migration KEEPING prior entries, the
    idempotent note normalization, the seq derivation, the
    main-push-failure streak for the exit-7 alarm. The timestamp
    comes from the CLOCK SEAM: ``utc_now()`` by default, pinned by
    ``--test-clock=<iso>`` (translated from the TEST-mode-only
    ``PC_TEST_CLOCK`` by the bash shim, refused in PROD; printed
    LOUDLY — the v10 E34 lane's bash TS patch retired into this
    seam at 3c).
  * ``merge_union(...)`` — the divergence union (heredoc 3): the
    four parseability branches, the scrub of EVERY string value AND
    KEY against the secret patterns, the union that prefers OURS on
    a same-triple collision (iterated REMOTE-first so the LOCAL
    entry survives — the v10 E34 mechanism), the audited
    ``merge_triple_conflicts`` / ``merge_scrubbed_entries`` markers.
  * ``alarms_check(...)`` / ``alarm_raise(...)`` — the alarm
    machinery proper (the 52-line bash ``_alarms``): the
    pc-backup-failcount streak semantics (fetch ok + ahead → +1;
    fetch ok + not ahead → reset; fetch failed + this run's push
    failed → +1; fetch failed + push ok → unchanged) with the
    atomic count write, and the banner emission (branch + main)
    returning the flagged verdict. Bash gathers the FACTS through
    the ``_git`` wrapper and delegates the semantics.

The existing machine tests that exercise merge/alarm/manifest
behavior (the union-scrubs lanes, the alarm lane, the manifest
lanes) pin these module functions from this commit — stated
per-function: guard + identity pinned from 3a; merge/alarm/
state.json pinned from 3c.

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

import datetime
import json
import os
import re
import subprocess
import sys
import tempfile

__all__ = [
    "Verdict", "CoreError", "ConfigCtx", "GitRunner", "AlarmsResult",
    "resolve_prod_checkout", "judge_target", "sanitize_env", "redact",
    "utc_now", "state_inventory", "append_manifest", "merge_union",
    "alarms_check", "alarm_raise", "NEUTRALIZABLE_CHECKS",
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


# ------------------------------------ 3c: state / manifest / alarms

# The clock seam (module contract: the clock is injectable). The
# DEFAULT is UTC ISO-8601, second resolution — the same spelling the
# bash entrypoint's `date -u +%Y-%m-%dT%H:%M:%SZ` produced.
_CLOCK_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")

# The state.json inventory filters (heredoc 1, verbatim): names are
# filtered by credential WORD and credential SHAPE; names are never
# printed and never recorded — the COUNT is the audit trail.
_STATE_BAD_WORDS = ("token", "secret", "credential", "passwd",
                    "password", "key")
_STATE_BAD_SHAPE = re.compile(
    r"(?i)(github_pat_|ghp_|gho_|ghs_|ghv_|akia)[a-z0-9_]{8,}")

# Normalized on EVERY append and union (G1-iter4-i2 Steward minor #2:
# idempotent — the union output must not resurrect a stale note).
_MANIFEST_NOTE = ("Append-only audit trail (branch-owned; SHAs live in git log "
                  "of this branch; entries keyed by the (seq, timestamp, message) "
                  "triple \u2014 seq may repeat after a divergence union.")


def utc_now():
    """The clock seam's default: UTC ISO-8601, second resolution."""
    return datetime.datetime.now(datetime.timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%SZ")


def _atomic_write_json(path, doc, sort_keys=False):
    """tmpfile + os.replace — the heredocs' atomic write, verbatim."""
    d = os.path.dirname(path) or "."
    fd, tmp = tempfile.mkstemp(dir=d, prefix=".manifest.", suffix=".tmp")
    with os.fdopen(fd, "w") as f:
        json.dump(doc, f, indent=2, sort_keys=sort_keys)
        f.write("\n")
    os.replace(tmp, path)


def _inv_names(home, path):
    try:
        names = sorted(os.listdir(os.path.join(home, path)))
    except OSError:
        return []
    out = []
    for n in names:
        if any(b in n.lower() for b in _STATE_BAD_WORDS):
            continue
        if _STATE_BAD_SHAPE.search(n):
            continue
        out.append(n)
    return out


def _shaped_count(home, path):
    try:
        return sum(1 for n in os.listdir(os.path.join(home, path))
                   if _STATE_BAD_SHAPE.search(n))
    except OSError:
        return 0


def state_inventory(sandbox_home, ts, git_head, git_branch, main_push,
                    harness_shaped=0,
                    path=os.path.join("harness", "sandbox", "state.json")):
    """The sandbox inventory (heredoc 1). Credential-shaped FILENAMES
    never enter the pushed tree from ANY surface; the COUNT is the
    audit trail. Written atomically, sorted keys."""
    state = {
        "timestamp": ts,
        "git_head": git_head,
        "git_branch": git_branch,
        "main_push": main_push,
        "sandbox": {
            "download": _inv_names(sandbox_home, "download"),
            "scripts": _inv_names(sandbox_home, "scripts"),
            "skills": _inv_names(sandbox_home, "skills"),
            "scripts_skipped_shaped_count": _shaped_count(sandbox_home,
                                                          "scripts"),
            "harness_skipped_shaped_count": int(harness_shaped),
        },
    }
    _atomic_write_json(path, state, sort_keys=True)
    return state


def _manifest_from_history(path):
    """Walk the branch's git history (newest first, last 15 commits of
    the manifest path) for the last parseable manifest — never a
    silent reset (G1-iter3 minor #3). Returns (doc, recovered_from)."""
    # git's rev:path / pathspec grammar is '/'-separated on EVERY
    # platform — an os.sep-joined spelling (the Windows default) does
    # not match the tree, which bricked both union sides on the
    # windows-latest leg (CI 46425118036)
    path = path.replace(os.sep, "/")
    try:
        shas = subprocess.run(
            ["git", "log", "--format=%H", "-n", "15", "--", path],
            capture_output=True, text=True, check=True).stdout.split()
    except Exception:
        shas = []
    for sha in shas:
        try:
            blob = subprocess.run(
                ["git", "show", "%s:%s" % (sha, path)],
                capture_output=True, text=True, check=True).stdout
            cand = json.loads(blob)
            if isinstance(cand, dict) and isinstance(cand.get("backups"),
                                                     list):
                return cand, sha[:12]
        except Exception:
            continue
    return None, None


def append_manifest(path, ts, message, git_head, git_branch, main_push,
                    prev_branch_push="ok"):
    """The manifest append (heredoc 2). Recovers an unparseable working
    copy from the branch's git history, migrates the schema KEEPING
    prior entries, normalizes the note, appends the entry atomically,
    and computes the consecutive-main-push-failure streak for the
    exit-7 alarm (fires on a STREAK of 2+). Returns a dict with the
    derived ``seq``, ``streak``, the ``alarm`` verdict, and the
    recovery/reset provenance."""
    recovered_from = None
    doc = None
    parse_failed = False
    try:
        with open(path) as f:
            doc = json.load(f)
    except (OSError, ValueError):
        doc = None
        parse_failed = True
    usable = isinstance(doc, dict) and isinstance(doc.get("backups"), list)
    if not usable:
        doc, recovered_from = _manifest_from_history(path)
        if doc is not None:
            sys.stderr.write(
                "!! working manifest.json unparseable — RECOVERED %d "
                "prior entries from git history (%s)\n"
                % (len(doc["backups"]), recovered_from))
        else:
            sys.stderr.write(
                "!! manifest.json unparseable AND no usable copy in the last 15 "
                "commits — starting a fresh audit trail (reset marker recorded)\n")
            doc = {"backups": []}
    if not isinstance(doc, dict) or doc.get("schema") != 2:
        # migrate (e.g. the schema-1 seed from main) KEEPING prior entries
        prev = doc.get("backups", []) if isinstance(doc, dict) else []
        doc = {"schema": 2, "note": "Append-only audit trail.",
               "backups": prev}
    doc["note"] = _MANIFEST_NOTE
    seq = (doc["backups"][-1]["seq"] + 1) if doc["backups"] else 1
    entry = {
        "seq": seq, "timestamp": ts, "trigger": "event", "message": message,
        "git_head": git_head,
        "git_branch": git_branch,
        "main_push": main_push,
        "prev_branch_push": prev_branch_push,
    }
    if recovered_from:
        entry["manifest_recovered_from"] = recovered_from
    elif parse_failed and not doc["backups"]:
        entry["manifest_reset"] = True
    doc["backups"].append(entry)
    _atomic_write_json(path, doc)
    # main-push-failure streak (including this entry) for the exit-7 alarm
    streak = 0
    for e in reversed(doc["backups"]):
        if e.get("main_push") == "failed":
            streak += 1
        else:
            break
    alarm = streak >= 2
    return {"seq": seq, "streak": streak, "alarm": alarm,
            "recovered_from": recovered_from,
            "reset": bool(parse_failed and not doc["backups"])}


def _scrub(x, secret):
    if isinstance(x, str):
        return secret.sub("[REDACTED]", x)
    if isinstance(x, list):
        return [_scrub(v, secret) for v in x]
    if isinstance(x, dict):
        # KEYS are scrubbed too (G1-iter4-i2 RT minor #1: values-only
        # scrubbing let a token in a dict key brick every future run
        # with an exit-4 loop)
        return {_scrub(k, secret): _scrub(v, secret)
                for k, v in x.items()}
    return x


def _manifest_at(ref, path):
    path = path.replace(os.sep, "/")   # the rev:path grammar is '/'-separated
    try:
        out = subprocess.run(
            ["git", "show", "%s:%s" % (ref, path)],
            capture_output=True, text=True, check=True).stdout
        d = json.loads(out)
        if isinstance(d, dict) and d.get("schema") == 2 \
                and isinstance(d.get("backups"), list):
            return d
    except Exception:
        pass
    return None


def merge_union(path, theirs_ref, secret_pattern, ours_ref="HEAD"):
    """The divergence union (heredoc 3): merge the two sides' manifests
    with EVERY string value AND KEY scrubbed against the secret
    patterns, append-only preserved. OURS (this machine's own
    entries) is the ground truth for what ran locally — the REMOTE
    side is iterated FIRST so a same-triple collision keeps the LOCAL
    entry (v10 E34's mechanism), and the collisions the union
    resolved are counted (``merge_triple_conflicts``) as are the
    entries the scrub actually changed (``merge_scrubbed_entries``).
    The result is written atomically; returns (doc, info)."""
    secret = re.compile(secret_pattern)
    ours, theirs = _manifest_at(ours_ref, path), \
        _manifest_at(theirs_ref, path)
    scrubbed = 0
    info = {"triple_conflicts": 0, "scrubbed": 0, "reset": False,
            "ours_unparseable": False, "theirs_unparseable": False}
    if ours is None and theirs is None:
        sys.stderr.write(
            "!! neither side has a parseable manifest — starting a fresh "
            "audit trail with a reset marker\n")
        doc = {"schema": 2, "note": "Append-only audit trail.",
               "backups": [],
               "merged_divergence": True, "merge_reset": True}
        info["reset"] = True
    elif ours is None:
        doc = dict(theirs)
        doc["merged_divergence"] = True
        doc["merge_ours_unparseable"] = True
        info["ours_unparseable"] = True
        sys.stderr.write(
            "!! our manifest unparseable — kept the remote side's entries "
            "(marker recorded)\n")
    elif theirs is None:
        doc = dict(ours)
        doc["merged_divergence"] = True
        doc["merge_theirs_unparseable"] = True
        info["theirs_unparseable"] = True
        sys.stderr.write(
            "!! remote manifest unparseable — kept our entries (marker recorded)\n")
    else:
        merged = {}
        triple_conflicts = 0
        for side in (theirs, ours):
            for e in side.get("backups", []):
                e = _scrub(e, secret)
                _k = (e.get("seq"), e.get("timestamp"), e.get("message", ""))
                if _k in merged and json.dumps(merged[_k], sort_keys=True) \
                        != json.dumps(e, sort_keys=True):
                    triple_conflicts += 1
                merged[_k] = e

        def _flat(s):
            return json.dumps(s.get("backups", []), sort_keys=True)

        doc = {"schema": 2,
               "note": ours.get("note", "Append-only audit trail."),
               "backups": sorted(merged.values(),
                                 key=lambda e: (e.get("seq", 0),
                                                e.get("timestamp", ""))),
               "merged_divergence": True}
        doc["note"] = _MANIFEST_NOTE
        raw_ours = _flat(ours)
        raw_theirs = _flat(theirs)
        for e in doc["backups"]:
            if json.dumps(e, sort_keys=True) not in raw_ours \
                    and json.dumps(e, sort_keys=True) not in raw_theirs:
                scrubbed += 1
        if triple_conflicts:
            doc["merge_triple_conflicts"] = triple_conflicts
            info["triple_conflicts"] = triple_conflicts
            sys.stderr.write(
                "== manifest union: %d same-triple collision(s) "
                "resolved — the LOCAL entry kept (the remote variant differed)\n"
                % triple_conflicts)
        if scrubbed:
            doc["merge_scrubbed_entries"] = scrubbed
            info["scrubbed"] = scrubbed
            sys.stderr.write(
                "== manifest union scrubbed %d entry(ies) carrying "
                "secret-shaped strings (G1-iter4 RT major #4)\n" % scrubbed)
    _atomic_write_json(path, doc)
    info["entries"] = len(doc["backups"])
    return doc, info


class AlarmsResult(object):
    """alarms_check's result: the updated streak ``count`` and the two
    alarm verdicts (the branch-push streak reaching 2+, and the
    main-push alarm the manifest append flagged)."""

    def __init__(self, count, branch_alarm, main_alarm):
        self.count = count
        self.branch_alarm = branch_alarm
        self.main_alarm = main_alarm

    @property
    def flagged(self):
        return 1 if (self.branch_alarm or self.main_alarm) else 0


def alarms_check(prev_count, fetch_ok, ahead, branch_push_failed,
                 mainpush_alarm, failcount_path):
    """The exit-7 streak semantics (the ``_alarms`` counter half):
      * fetch ok + remote NOT ahead of us        -> reset to 0
      * fetch ok + unpushed commits (ahead > 0)  -> +1
      * fetch ok + remote never received it (1)  -> +1
      * fetch failed + THIS run's push failed    -> +1 (the checkpoint
        did not verifiably survive the machine — G1-iter4 RT major #3:
        v4 froze the counter, so rc-0 runs masked a machine-bound
        audit trail forever)
      * fetch failed + push ok                   -> unchanged (a blip
        is still never punished)
    The count is written atomically to ``failcount_path``. The
    banners are ``alarm_raise``'s."""
    try:
        cnt = int(prev_count)
    except (TypeError, ValueError):
        cnt = 0
    if cnt < 0:
        cnt = 0
    try:
        ahead = int(ahead)
    except (TypeError, ValueError):
        ahead = 0
    if ahead < 0:
        ahead = 0
    if fetch_ok:
        if ahead > 0:
            cnt += 1
        else:
            cnt = 0
    elif branch_push_failed:
        cnt += 1
    d = os.path.dirname(failcount_path) or "."
    fd, tmp = tempfile.mkstemp(dir=d, prefix=".pc-backup-failcount.",
                               suffix=".tmp")
    with os.fdopen(fd, "w") as f:
        f.write("%d\n" % cnt)
    os.replace(tmp, failcount_path)
    return AlarmsResult(cnt, cnt >= 2, bool(mainpush_alarm))


def alarm_raise(result, write=None):
    """The ``_alarms`` banner half: emits the BRANCH-PUSH-ALARM and
    MAIN-PUSH-ALARM banners to stderr exactly as the bash function
    did, returns 1 when any alarm is flagged, 0 otherwise."""
    w = write if write is not None else sys.stderr
    flagged = 0
    if result.branch_alarm:
        flagged = 1
        w.write("\n")
        w.write("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!\n")
        w.write("!! BRANCH-PUSH-ALARM: the backup branch could NOT be pushed to\n")
        w.write("!! the remote again this checkpoint (%d consecutive). The\n"
                % result.count)
        w.write("!! audit trail currently exists ONLY on this machine — owner\n")
        w.write("!! attention required (push stderr above names the cause).\n")
        w.write("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!\n")
    if result.main_alarm:
        flagged = 1
        w.write("\n")
        w.write("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!\n")
        w.write("!! MAIN-PUSH-ALARM: product code could NOT be pushed to the remote\n")
        w.write("!! again this checkpoint. The sandbox snapshot is safe, but main\n")
        w.write("!! is not surviving this machine — owner attention required.\n")
        w.write("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!\n")
    return flagged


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


def _cli_state_inventory():
    try:
        state_inventory(
            os.environ["SANDBOX_HOME"], os.environ["TS"],
            os.environ["MAIN_HEAD"], os.environ["MAIN_BRANCH"],
            os.environ["MAIN_PUSH"],
            harness_shaped=int(os.environ.get("HARNESS_SHAPED", "0")))
    except (KeyError, ValueError, OSError) as e:
        sys.stderr.write("!! state-inventory failed: %s\n" % e)
        return 6
    sys.stdout.write("state=written\n")
    return 0


def _cli_manifest_append(clock):
    try:
        ts = utc_now() if clock is None else clock
        info = append_manifest(
            "harness/backups/manifest.json",
            ts, os.environ["MSG"], os.environ["MAIN_HEAD"],
            os.environ["MAIN_BRANCH"], os.environ["MAIN_PUSH"],
            prev_branch_push=os.environ.get("PREV_BRANCH_PUSH", "ok"))
    except (KeyError, OSError, ValueError) as e:
        sys.stderr.write("!! manifest append failed: %s\n" % e)
        return 6
    sys.stdout.write("== manifest entry #%d: %s\n"
                     % (info["seq"], os.environ["MSG"]))
    if info["alarm"]:
        sys.stdout.write("MAIN-PUSH-ALARM: %d consecutive backups could not "
                         "push main\n" % info["streak"])
    sys.stdout.write("entry=%d\n" % info["seq"])
    sys.stdout.write("streak=%d\n" % info["streak"])
    sys.stdout.write("main_alarm=%d\n" % (1 if info["alarm"] else 0))
    return 0


def _cli_manifest_union():
    try:
        doc, info = merge_union(
            "harness/backups/manifest.json",
            os.environ["MERGE_HEAD_REF"], os.environ["SECRET_PATTERNS"])
    except (KeyError, OSError, ValueError, re.error) as e:
        sys.stderr.write("!! manifest union could not be computed: %s\n" % e)
        return 6
    sys.stdout.write("== manifest divergence-merged: %d entries (union)\n"
                     % info["entries"])
    sys.stdout.write("union_entries=%d\n" % info["entries"])
    sys.stdout.write("union_conflicts=%d\n" % info["triple_conflicts"])
    sys.stdout.write("union_scrubbed=%d\n" % info["scrubbed"])
    return 0


def _cli_alarms_check():
    try:
        result = alarms_check(
            os.environ.get("PC_ALARM_PREV_COUNT", "0"),
            os.environ.get("PC_ALARM_FETCH_OK", "0") == "1",
            os.environ.get("PC_ALARM_AHEAD", "0"),
            os.environ.get("PC_ALARM_BRANCH_PUSH_FAILED", "0") == "1",
            os.environ.get("PC_ALARM_MAINPUSH_ALARM", "0") == "1",
            os.environ["PC_ALARM_FAILCOUNT"])
    except (KeyError, OSError, ValueError) as e:
        sys.stderr.write("!! alarm check failed: %s\n" % e)
        return 6
    flagged = alarm_raise(result)
    sys.stdout.write("count=%d\n" % result.count)
    sys.stdout.write("branch_alarm=%d\n" % (1 if result.branch_alarm else 0))
    sys.stdout.write("main_alarm=%d\n" % (1 if result.main_alarm else 0))
    sys.stdout.write("flagged=%d\n" % flagged)
    return 0


def main(argv):
    args = list(argv[1:])
    if not args:
        sys.stderr.write(
            "usage: backup_core.py resolve\n"
            "       backup_core.py judge-target "
            "[--test-neutralize=<check>] -- <operand>\n"
            "       backup_core.py state-inventory\n"
            "       backup_core.py manifest-append [--test-clock=<iso>]\n"
            "       backup_core.py manifest-union\n"
            "       backup_core.py alarms-check\n")
        return 6
    sub = args.pop(0)
    if sub == "--":
        if not args:
            sys.stderr.write("backup_core: missing subcommand\n")
            return 6
        sub = args.pop(0)
    neutralize = None
    clock = None
    # parse the subcommand's leading options (the bash shim passes
    # the subcommand first, then the flags, then `--` and the operand)
    while args:
        opt = args[0]
        if opt == "--":
            args.pop(0)
            break
        if opt.startswith("--test-neutralize="):
            neutralize = opt.split("=", 1)[1]
            args.pop(0)
            continue
        if opt.startswith("--test-clock="):
            clock = opt.split("=", 1)[1]
            args.pop(0)
            continue
        if opt.startswith("--"):
            sys.stderr.write("backup_core: unknown option %r\n" % opt)
            return 6
        break
    if clock is not None and not _CLOCK_RE.match(clock):
        sys.stderr.write(
            "!! refusing: --test-clock must be UTC ISO-8601 "
            "(YYYY-MM-DDTHH:MM:SSZ), got %r — a vacuous probe is worse "
            "than none\n" % clock)
        return 6
    if clock is not None and sub != "manifest-append":
        sys.stderr.write(
            "!! refusing: --test-clock applies to manifest-append only\n")
        return 6
    if clock is not None:
        sys.stderr.write(
            "!! PINNED CLOCK: %s — the manifest timestamp is pinned for "
            "this run (--test-clock; a TEST-mode-only seam translated from "
            "PC_TEST_CLOCK, never honored in production — S8 STAGE 3c).\n"
            % clock)
        sys.stdout.write("clock=%s\n" % clock)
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
    if sub == "state-inventory":
        return _cli_state_inventory()
    if sub == "manifest-append":
        return _cli_manifest_append(clock)
    if sub == "manifest-union":
        return _cli_manifest_union()
    if sub == "alarms-check":
        return _cli_alarms_check()
    sys.stderr.write("backup_core: unknown subcommand %r\n" % sub)
    return 6


if __name__ == "__main__":  # pragma: no cover - CLI delivery path
    sys.exit(main(sys.argv))
