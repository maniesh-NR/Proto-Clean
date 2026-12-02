# Sandbox Backup Policy

**Backups are event-driven.** A backup runs as the LAST step of every
execution plan and at the end of every prompt output — never on a
fixed time interval. (Project owner directive, 2026-11-13.)

## What gets backed up

| Layer | Where it lives | Mechanism |
|---|---|---|
| Product code + docs + `harness/` memory | `main` branch | normal commits (already part of every plan) |
| Sandbox-only state (`/home/z/my-project/scripts/`, sandbox inventory) | `sandbox/backups` branch, under `harness/sandbox/` | `scripts/sandbox_backup.sh` (v10) |
| Backup audit trail | `harness/backups/manifest.json` — **branch-owned, append-only, keyed by the (seq, timestamp, message) triple** | same script |

The `sandbox/backups` branch intentionally does not trigger CI
(`ci.yml` runs on `main` only) so frequent backups don't burn runner
minutes. **What the branch carries:** a product-tree snapshot frozen
at branch birth (superseded once by the G1-iter5 post-closure mutC
merge — see the anomaly log below; history preserves the original),
`harness/` memory/process docs **refreshed from the live checkout on
every run** (so the branch is self-contained as of each checkpoint),
and the sandbox state. If a run records
`main_push: failed`, product code is NOT on the remote that checkpoint
— two consecutive failures raise a loud exit-7 alarm.

## v5–v10 design (hardened by gates G1-iter2 → G1-iter4-i2 → G1-iter5 → G1-iter5-i2 → G1-iter6 → G1-iter6-i2, 2026-11-13/16/19)

The v1 design leaked credentials into a would-be push and could brick
itself; v2 could never complete (`git add` collided with the ignore
rule its own fix cycle added) and its secret scan was inert (BRE
patterns invoked with `grep -E`); v4's production-as-default caused
two accidental production pushes across two gates, its refusal guard
was a spelling blocklist, its alarm froze under persistent
unreachability, and its content-merging self-heal pushed unscanned
remote content; v5 made production opt-in, canonicalized the
refusal, took `-s ours` sanitized unions with a pre-commit re-scan,
and hardened the FINAL-OUTCOME check — and G1-iter4-i2 still found
four holes (github SUBDOMAINS passed the enumerated host list —
`www.github.com` was verified a live anonymous git endpoint for the
production repo; the main push stayed inline with no token-shape
scrub while its docs claimed parity, and the legacy alias
`GIT_CURL_VERBOSE` leaked the raw credential through it; a PARTIAL
override set entered TEST mode against the production checkout and
seeded the next production push; the ☑ backing was still
incidence-based — undated/cross-stage/fenced forgeries passed).
G1-iter5 then found four more (empty-credential apex spellings —
`https://@github.com/…`, `github.com:/…`, scp `git@github.com:/…` —
parsed past the v6 normalization because the @-strip needed ≥1 char
before the `@` and the port strips needed content after the `:`;
the production-checkout compare used bash's LOGICAL pwd, so symlink
and `//` spellings sailed through; the guard inspected push targets
RAW, so `url.*.insteadOf` rewrites in config files — or injected via
the unscrubbed `GIT_CONFIG_GLOBAL` — rewrites an innocent local
path to github at push time; and the push TARGET was never compared
against the production path at all). All caught by adversarial
agents executing scratch-clone attacks. The current script, in
execution order:

- **Production is OPT-IN (v5, G1-iter4 RT major #1)**: without
  `PC_BACKUP_ALLOW_PRODUCTION=1` the script refuses (exit 6) BEFORE
  any action — two consecutive gates produced two accidental
  production pushes by agents that lost their env overrides (manifest
  seq 3 "t5", seq 5 "E9c"). The flag combined with test overrides is
  a conflicting mode (exit 2). The gate sits above the `cd`, so it
  fires even where the default repo path does not exist.
- **Test isolation** (`PC_BACKUP_REPO` / `PC_SANDBOX_HOME` /
  `PC_BACKUP_PUSH_REMOTE`): overrides are **ALL-THREE or NONE** (v6,
  G1-iter4-i2 RT major #2 — a PARTIAL set, the exact accident shape
  of the seq-3/seq-5 incidents, used to enter TEST mode against the
  PRODUCTION checkout and seed the next production push; any 1-of-3
  or 2-of-3 combination now refuses exit 2 before any action). A
  TEST run never reaches github — ANY github host (github.com,
  ssh.github.com and EVERY subdomain — gist. / www. / api. / … —
  matched by host SUFFIX, not enumeration, and since G1-iter5 also
  after empty-credential spellings — `https://@github.com/…`,
  `github.com:/…`, scp `git@github.com:/…` — are normalized away),
  however the target is spelled and whatever the repo; the target is
  **RESOLVED THE WAY GIT RESOLVES IT** before judging (remote names
  via `git remote get-url --push` — pushurl-aware; URL/path operands
  via `git ls-remote --get-url` — `url.*.insteadOf`-aware, so a
  config-FILE rewrite to github is refused even though the raw
  operand looks local, G1-iter5 RT major #1), RELATIVE targets are
  REFUSED outright (the guard judges at the repo's cwd while the
  push executes from the temporary worktree — a relative operand
  resolves somewhere the guard never judged, G1-iter5-i2 RT critical
  #1 / Architect major #1, executed E2E by both), an unresolvable
  target refuses fail-closed, and a TEST run also never operates on
  the PRODUCTION CHECKOUT — as the push TARGET as well
  as the repo, the path compared PHYSICALLY (`pwd -P` + leading-`//`
  collapse, so symlinked and `//` spellings cannot alias it, and its
  `.git` is compared too) — so test traffic can touch neither
  github nor the production repo, not even via a clone's origin.
  Empty-credential spellings (`https://@github.com/…`,
  `github.com:/…`, scp `git@github.com:/…`), the empty-AUTHORITY
  family (`https:///github.com/…`) and multi-@ ssh userinfo
  (`ssh://user@evil.com@github.com/…`) all normalize away too
  (G1-iter5 RT critical #1, G1-iter5-i2 RT critical #2 + major #1).
  G1-iter6 added four more refusal classes (all executed E2E by the
  Red Team against v8, all machine/matrix-covered): PERCENT-ENCODED
  hosts (`https://%67ithub.com/…` — curl decodes before connecting;
  observed CONNECT github.com:443 at a local sink), helper TRANSPORTS
  (`ext::`/`fd::`/anything`::` — the destination lives inside the
  operand; `ext::git-receive-pack <prod>/.git` is an arbitrary-command
  channel; IPv6 literals refuse with them), `url.*.pushInsteadOf`
  keys in ANY visible config (git rewrites DIRECT push operands at
  push time — fetch-side resolution never sees it), and raw-IP hosts
  (github's IP spelled directly; loopback exempt for the redaction
  lane's local sink). The host is cut from the authority at the FIRST
  colon and AFTER the last `@` (the greedy cut read
  `git@github.com:22:repo` as host `github.com:22` — no suffix
  match — while the ssh handoff reached github.com), trailing dots
  collapse, EVERY relative target refuses (not just `./`/`../`
  prefixes — a remote-carrying `harness/../../…` resolved at the push
  worktree base and landed on an unjudged sink), and the git-dir
  IDENTITY is verified (the compares judge the path SPELLING; git's
  discovery follows a subdirectory or a linked worktree into another
  checkout's .git — the env-redirection family GIT_DIR/GIT_WORK_TREE/
  … is scrubbed, and `git rev-parse --git-common-dir` must physically
  equal the operand's own `.git`; the REPO and target compares are
  CONTAINMENT checks — the production checkout and anything under
  it).
  G1-iter6-i2 added four more refusal surfaces (all executed E2E by
  the Red Team against v9 — or, for the sibling, by orchestrator
  analysis during the fix — all machine/matrix-covered): the
  BOTH-DIRECTIONS judgment (every operand's PUSH view AND FETCH view
  are resolved and judged separately — the fetch side of a named
  remote, `remote.<n>.url`, was never judged: a clone with
  url=<github-spelled> + pushurl=<local bare> fetched from github in
  TEST mode, 3× CONNECT github.com:443 at a local sink; and the
  URL-operand sibling: a typed github-spelled operand under an
  insteadOf rewrite pushes to the TYPED github spelling while the
  guard had judged only the clean rewritten fetch view);
  INCLUDE/INCLUDEIF config sections refused by FILE CONTENT (an
  includeIf onbranch:sandbox/backups is inactive in the guard's
  context on main and active at push time in the worktree — a
  pushInsteadOf key carried by the included file materialized
  exactly at push time, rc 0, zero refusals); a SYMLINKED .git
  refused (both identity-compare sides resolve through the symlink —
  the full checkpoint landed in the stand-in's git state); and the
  divergence union keeps the LOCAL entry on same-triple collisions
  (the remote variant overwrote the local ground truth) with the
  collision count audited in the merged manifest. scp-syntax
  `user:pass@host:path` passwords are redacted on the refusal
  surfaces.
  Off-domain redirector URLs are a documented residual (see the
  frozen residual list below) — no client-side spelling check can
  catch them.
  **S8 STAGE 3b — THE ALLOWLIST INVERSION LANDED (decision #20 as
  amended by `allowlist-inversion-evaluation.md`)**: the guard's
  semantics are now the ALLOWLIST, not the refusal families — every
  RESOLVED EFFECTIVE target (both directions) of a TEST-mode operand
  must be a local absolute filesystem path, physically disjoint from
  the production checkout; a URL-typed or helper-transport-typed
  spelling refuses by CONSTRUCTION (`url-target`), whatever the
  host, scheme or spelling — the host rules, the raw-IP refusal WITH
  THE LOOPBACK EXEMPTION, the percent-encoding refusal, trailing
  dots, multi-@, scp spellings and host-suffix matching are all
  subsumed (the retiring families' refusal lanes convert to
  allowlist lanes; the loopback-observability QUARTET — v5 E3, v6
  E11, v9 E28, machine-r2 — converted with the stage). The RETAINED
  refusals (they survive the inversion): the config-level scans
  (ANY `url.*.pushInsteadOf` key and any `[include]/[includeIf]`
  section by FILE CONTENT), the
  RELATIVE-target refusal (the `PC_TEST_NEUTRALIZE=relative` seam —
  the E20/E29 mechanism demos ride it), and the production-path
  containment, now with DEVICE/INODE IDENTITY (exit-criterion item
  4, DECIDED at 3b: implemented, not residual-listed —
  `realpath` cannot see through an unprivileged
  `unshare -rm mount --bind` alias, but bind mounts preserve
  `st_dev`/`st_ino`, so the operand's canonical ancestor chain is
  compared, from its divergence from the identity's own chain,
  against the production directory-inode set; a component carrying a
  production inode refuses — legitimate siblings of production stay
  legal; scope corrected at the S8 STAGE-6 gate (2026-12-03): the
  device/inode containment covers the PUSH_REMOTE operand (the judge
  seam + the 4b recans judge $PUSH_URL only) — the REPO operand is
  guarded by the path-spelling compares and its bind-alias face is
  RESIDUAL-LISTED below as item 7, by that gate's finding). A
  prod-under-`file://` spelling
  keeps the `production checkout` refusal message (the
  message-token rule); any other `file://` PUSH or REPO spelling now
  REFUSES (exit-criterion item 6 — a behavior change: `file://` REPO
  spellings were accepted via the strip until 3b). The
  message-token rule keeps every surviving lane assert green
  UNEDITED: the type-inversion refusal carries the direction word
  (`push`/`fetch` — the v10-E32 / machine-L1153-fetch and
  machine-L1189-push tokens), the relative refusal carries
  `RELATIVE`, the prod refusals carry `production checkout`.
  **The `_git` transport backstop** (exit-criterion item 7, the
  3b cap-closure re-scope): EVERY git invocation the script spawns
  in TEST mode re-routes through the `_git` wrapper, which prefixes
  `protocol.allow=never` (git's default for every protocol not
  explicitly configured — http, https, git, ssh, ftp, ftps and
  every `ext::`/`fd::` helper spelling, present and future) plus
  the explicit per-protocol lines, with `protocol.file.allow=always`
  keeping the legitimate local pushes working. Scope, stated
  honestly: a NETWORK-transport-rewrite backstop only — a
  pushInsteadOf rewrite to a LOCAL path is NOT subsumed (file must
  stay allowed) and rests solely on the retained config-level
  refusals; that residual is recorded beside the SURVIVES rows
  below (recorded at 3b, S8-PG1-iter3 RT-C3/Arch-C2 re-scope). The
  wrapper is pinned load-bearing by a sabotage lane (the real
  entrypoint aborts a rewritten push with
  `transport 'http' not allowed`; the flag-stripped probe copy
  attempts the connection instead).
- **Secret scan, self-tested per run**: one `secret_scan` invocation
  used by every surface (sandbox scripts dir, checkpoint message,
  **the ENTIRE pushed delta — all of `harness/`, because the commit
  only ever adds paths under it and the refresh rsync carries
  UNCOMMITTED and UNTRACKED files from the live checkout**; the v4
  claim of covering "the exact backup tree" was falsified by the
  G1-iter3-i2 Red Team planting a token in an untracked
  `harness/memory/` file that reached the branch with every check
  green); a runtime-built canary per pattern alternation
  (github_pat_/ghp_/gho_/ghs_/ghv_/AKIA/PEM×3) is pushed **through
  that same production invocation** plus a clean-file negative check
  — pattern drift AND flag drift abort (exit 5) before anything moves.
- **Checkpoint messages are scanned before they are ever echoed** (a
  secret in a message never lands in local run logs).
- **Credential-SHAPED names** (e.g. `ghp_<36 chars>.txt`) are filtered
  from every inventory, in addition to the word-based filter.
- **Append-only**: one plain commit per backup, NO amend, NO
  force-push; SHAs live in `git log sandbox/backups`; a local branch
  ahead of origin keeps its unpushed commits.
- **Divergence self-heals — without ever taking remote content (v5,
  G1-iter4 RT major #4; v6 key-scrub, G1-iter4-i2 RT minor #1)**: if
  the remote branch has commits we lack, the script merges with
  `-s ours` inside the worktree — remote commits become ancestors
  (append-only preserved, no force-push) but the TREE stays exactly
  ours, so remote-only files can never ride the merge — then takes
  the programmatic manifest union (dedup by the (seq, timestamp,
  message) triple; unparseable remote manifest keeps our entries with
  a marker) with EVERY string scrubbed against the secret patterns —
  KEYS as well as VALUES (`[REDACTED]`, scrub count recorded; v5
  scrubbed values only, so a poisoned KEY rode the union into a
  correct exit-8 abort but then bricked every future run — the
  self-heal now actually heals), re-scans the merged surface, and
  only then commits and pushes.
- **Manifest resilience**: atomic write (tmpfile + os.replace); a
  corrupt working copy is recovered by walking the branch's git
  history for the last usable copy (loudly, with a recovery marker) —
  never a silent seq reset; the note field is normalized to the
  current triple-key wording on every append and in every union
  output (v6, G1-iter4-i2 Steward minor #2 — the live branch's note
  still said "keyed by seq").
- **Main-push resilience**: a failed main push warns, is recorded in
  the manifest, and the sandbox backup proceeds; **2+ consecutive
  failures exit 7 with a banner** after the backup is safely pushed.
- **Branch-push alarm** (G1-iter3-i2; v5, G1-iter4 RT major #3): a
  run whose branch push fails still exits 0 the first time (commit
  kept locally, `prev_branch_push:
  failed` lands in the NEXT entry — an entry cannot contain its own
  push result), but the streak counter at `<repo>/.git/pc-backup-failcount`
  makes the SECOND consecutive failure exit 7 with a
  BRANCH-PUSH-ALARM banner. v4 updated the counter only when the
  fetch succeeded — a revoked credential or persistent partition
  meant rc-0 runs forever with the trail machine-bound (three runs
  executed, counter frozen); v5 counts a failed push even when the
  remote is unreachable, while a fetch blip on a run that pushed fine
  or backed nothing up is still never punished. "Safe on this
  machine" is not the bar — the audit trail must survive the machine.
- **Credential-hygiene under tracing (v5; v6 pattern-matched,
  G1-iter4-i2 RT major #1; v7 widened, G1-iter5 Architect minor #1)**:
  trace/config env is neutralized by PATTERN over the live
  environment — every `GIT_TRACE*` variant (present and future), the
  legacy alias `GIT_CURL_VERBOSE` (which leaked the raw credential
  twice through v5's then-inline main push, in an executed probe),
  git's env-based config injection (`GIT_CONFIG_KEY*` /
  `GIT_CONFIG_VALUE*` / `GIT_CONFIG_COUNT` / `GIT_CONFIG_PARAMETERS`,
  which could re-enable http.verbose the same way), AND since G1-iter5
  `GIT_CONFIG_GLOBAL` / `GIT_CONFIG_SYSTEM` (config-by-FILE injection
  via env — the same class; the tests' ambient-config neutralization
  convention moved to an empty `HOME` accordingly) — enumeration was
  exactly how `GIT_CURL_VERBOSE` escaped. EVERY push in the script —
  main AND branch — goes through one of the two guarded helpers
  (`_push_main` / `_push_branch`): stderr captured and printed
  redacted on failure (`://user:pass@` AND token-shaped strings),
  status vars kept accurate, no bare `set -e` death, alarms never
  masked. The scrub is mutation-covered by the zero-trace-lines
  observability lane (a hostile `GIT_TRACE=1` clean-lane run must emit
  NO git trace lines — with the scrub removed, 26 leak).
- **Lock**: mkdir lock; live locks are never touched; a dead-PID or
  >5-minute-old lock is stolen atomically (exactly one racer wins);
  every contention path exits cleanly with code 3.
- The main checkout is never written (`harness/sandbox/` is
  additionally gitignored on main; the worktree adds it with `-f`).
- rsync runs without `-l`, so symlinks are skipped — a link's target
  path can never enter the tree unscanned (documented: not
  executable-verified in the dev sandbox, which forbids symlinks).
- **Identity self-sufficiency, per-field**: if git has no user.name
  or no user.email configured (fresh sandbox, CI runner), only the
  MISSING fields fall back to a built-in `Proto Clean Sandbox Backup
  <backup@sandbox.protoclean.invalid>` identity — a configured field
  is never overridden, and a half-configured identity no longer dies
  at the first commit (exit 128, G1-iter3-i2). Backups are the
  mandatory last step of every execution plan, so the script must
  never be blocked on ambient config.
- **Input validation (v5)**: a bare repo or an unborn-HEAD
  `PC_BACKUP_REPO` is refused fast (exit 2) with a message instead of
  a raw rsync/git error (exit 23/128 were undocumented); `../path`
  push targets are classified as paths.
- **Checksummed refresh (v5)**: both rsyncs run with `-c` — a
  same-size edit made in the same second as the worktree checkout
  can never be silently skipped.
- **INDEX re-scan (v7, G1-iter5 RT minor #3)**: after every `git add`
  that precedes a push, the STAGED content is re-scanned with the
  same secret patterns (`git grep --cached`) — the index is exactly
  what the commit will contain, so a file written into the worktree
  between the worktree scan and the add (the sub-100 ms TOCTOU the
  G1-iter5 Red Team proved with an instrumented copy) can never ride
  the commit: anything committed was staged, and anything staged was
  scanned. Machine-covered structurally (position test, honestly
  labeled — no deterministic behavioral lane exists for a sub-ms
  race) plus the widened-window probe in `verify_backup_v7.sh` E18.
- **Credential-SHAPED filenames never enter the pushed tree** (even
  with clean content) — from ANY surface (v5, G1-iter4 RT minor #2:
  v4 excluded only the scripts snapshot while the harness/ refresh
  rsyncs untracked files too): excluded and COUNTED in `state.json`
  (`scripts_skipped_shaped_count`, `harness_skipped_shaped_count` —
  names are never recorded or printed).

Exit codes: 0 ok · 2 usage / invalid input (bare or HEAD-less repo;
conflicting mode flags; **partial overrides — 1-of-3 or 2-of-3**, v6) ·
3 lock contention · 4 secret detected (worktree, staged content, or
merged content) ·
5 scan self-test failed · 6 refused (production not opted in; TEST
run → github, however spelled incl. subdomains and empty-credential
forms; TEST run → the production checkout itself, as the repo OR the
push target, however spelled; **S8 STAGE 3a: SEAM ANOMALY — the
backup core module missing / crashed / malformed, or
PC_TEST_NEUTRALIZE set outside TEST mode, also refuse exit 6
fail-closed**) · 7 main-push and/or branch-push
alarm · 8 unresolvable divergence (incl. dirty merged content) ·
1/128 unexpected git or environment failure (stderr names the cause —
the push-stderr capture was added precisely because a silent failure
burned a CI debugging cycle; refusal and failure messages never print
the raw target). Note: after a divergence-union merge,
manifest `seq` values are no longer unique (two sides may both carry a
seq N); the (seq, timestamp, message) triple is the dedup key.
An exit-8 abort runs the alarm checks first, so a pending alarm banner
is never masked by the abort.

## Frozen residual-threat list (adopted G1-iter5, decision #18;
corrected G1-iter5-i2 per gate findings; corrected again G1-iter6
and at S8-PG1-iter3 per gate findings — the two-directional freeze
working as designed)

These are the KNOWN residuals future gates judge against — a fixed
list, so each gate no longer re-derives the attack surface from
scratch (the Architect's bounded-exit recommendation). **Adding to
or removing from this list requires a gate finding, not prose**
(two-directional since G1-iter5-i2):

1. **Off-domain redirectors and transport-layer indirection** — a
   push target on a non-github domain that 301-redirects to github
   (URL-level), or a proxy/transport redirect — `http.proxy` /
   `http.<url>.proxy` config, `core.sshCommand` / `GIT_SSH_COMMAND`,
   ssh `ProxyCommand` — routing a benign-host push to github
   (transport-level; G1-iter6 RT minor #4, modeled). No client-side
   spelling check can catch either; the credential never enters a
   TEST push and production pushes are opt-in, so the residual is
   reachability, not leakage. **Direct TEST egress to THIRD-PARTY
   hosts (G1-iter6-i2 Architect minor #5, added by gate finding):**
   the v9/v10 guard is a GITHUB denylist — a non-github network
   target (gitlab.com, a private forge) passes the spelling rules
   (raw-IP and helper transports refuse; named hosts do not). CLOSED
   at S8 STAGE 3b: the allowlist inversion (decision #20: TEST mode
   addresses ONLY local absolute filesystem paths) LANDED — every
   URL-typed operand refuses up-front, named or otherwise; the
   clause stands recorded for the gates that judged it (no gate
   finding was needed — the closure is the 3b ledgered edit list's
   own semantic surface). **The LOCAL-path-rewrite residual under
   the `_git` transport backstop is recorded here (3b): the wrapper
   denies the non-file transports on every TEST-mode git invocation,
   but `protocol.file.allow` must stay permitted — a pushInsteadOf
   rewrite to a LOCAL path is NOT subsumed by the backstop and rests
   solely on the retained config-level refusals (the pushInsteadOf
   key scan + the include/includeIf content scan; S8-PG1-iter3
   RT-C3/Arch-C2 re-scope, honestly re-stated at 3b).**
2. **pushInsteadOf on direct operands — FIXED at v9** (corrected at
   G1-iter6, RT critical #3, executed E2E): the G1-iter5-i2
   "verified non-residual" claim was probed via the `file://`
   spelling — the ONE form git 2.47.3 does not rewrite — while the
   plain-path form DOES rewrite direct push operands at push time
   (the typed operand landed the checkpoint in the reconfigured
   bare while the guard had judged only the typed one). v9 refuses
   ANY `url.*.pushInsteadOf` key in visible config (fail-closed,
   machine-covered). Kept on the list (marked fixed at v9) so no
   future gate re-derives it — and so the meta-lesson stands: one
   spelling's non-exploitability never certifies a family.
3. **Resolution/use TOCTOU** (G1-iter5-i2 Architect minor #2) — the
   guard resolves the target once, pre-action; the pushes re-resolve
   at push time, so a config rewrite (insteadOf/pushurl/remote url)
   in the multi-second window re-opens the lane. Requires a
   concurrent writer on the machine (same boundary as item 4);
   relative operands — the form that made the two bases DIFFER — are
   refused outright since v8. **FILESYSTEM face added by gate
   finding (S8-PG1-iter3, RT-C2/Arch-M2 — executed E2E: a symlink
   planted at a non-existent push-target suffix AFTER judgment
   lands the checkpoint in the aliased production .git with every
   guard green; the guard-time symlinked-.git/containment checks
   inspect the REPO side, not the push target at push time). CLOSED
   at S8 STAGE 4b (own commit): the guarded push helpers
   re-canonicalize the target AT PUSH TIME through
   `_pc_recan_push_target` — the SAME judge seam re-run on the same
   operand (judge_target's canonicalization is the
   ancestor-canonicalized realpath, the deepest EXISTING chain, so
   the re-run IS the re-canonicalization: a suffix symlink planted
   after the guard's judgment resolves at push time and refuses,
   exit 6). The PRE-APPEND gate (between 5b and 5c) fires first —
   nothing is recorded for a refused push (plan 4b (c)/A-m3's
   pinned placement) — and both push helpers re-check as the
   fail-closed backstop (covering the healed-merge retry). The
   recan is TEST-mode-gated: in PROD the recan is inert — the
   guard's allow of the legitimate `origin` stands. The neutralize
   hook passes through unchanged (same seam, same flags, only the
   timing differs) — and because the recan re-runs ALL retained
   checks, a push-time CONFIG materialization (an includeIf-carried
   pushInsteadOf active only in the backup worktree, invisible to
   the guard) refuses at the recan too: the E31 twin's pre-4b
   unjudged-landing expectation was updated to this post-4b
   reality (CI remediation round 1, run 46456871451) — the hazard
   is CLOSED. Machine-covered by the planted-alias
   judge-seam driver lane + the structural call-site pin
   (`tests/test_backup_core.py`).**
4. **Scan→add TOCTOU below ~100 ms** — closed STRUCTURALLY by the
   index re-scan (anything committed was staged and scanned); the
   residual window is between the index scan and the commit itself,
   and exploitation requires a concurrent hostile process on the
   machine.
5. **Orchestrator file-write authority** — an orchestrator that can
   edit any file can author a fully-consistent forged gate record;
   the declaration-bound model raises the cost to a multi-artifact
   forgery visible in a pushed diff, anchored by git history,
   independent agents, and CI on main. That is the design's ceiling.
6. **Config-level indirection beyond env — CORRECTED at v9** (the
   G1-iter5-i2 claim that config FILES are "visible to the guard's
   own resolution" was falsified twice, both executed E2E:
   pushInsteadOf rewrite — item 2 — and `ext::`/`fd::` helper
   transports, whose destination lives INSIDE the operand and is
   invisible to any URL resolution; both are now REFUSED outright).
   The residual that remains: a hostile non-git wrapper around the
   script is outside the threat model entirely.
7. **REPO-operand bind-mount alias face** (S8 STAGE-6 gate,
   2026-12-03, RT-M1/Arch-M1 — added by gate finding): the
   device/inode containment (exit-criterion item 4) is wired for the
   PUSH_REMOTE operand only (the judge seam + the 4b recans judge
   `$PUSH_URL`, never `$REPO`); the REPO operand's bash compares are
   path-spelling compares (literal, physical `pwd -P`, git-dir
   identity/containment), and realpath/pwd cannot see through an
   unprivileged bind mount — a `mount --bind` alias of the production
   checkout presented as `PC_BACKUP_REPO` in TEST mode passes every
   compare and would run the checkpoint's git operations THROUGH the
   alias into the production checkout's git state. Exposure shape:
   TEST mode only (deliberate all-three override), mount privileges on
   the machine, REPO pointed at the alias; no executed E2E exists
   (inspection-derived finding). Candidate fix if a later gate orders
   it: route the REPO operand through the module judge seam in TEST
   mode (one delegation + lanes; a deliberate behavior change for
   relative REPO spellings, which currently resolve-and-allow). The
   FOUR artifacts that claimed this face "rides the STAGE-4b
   push-time re-canonicalization" were corrected at the gate's
   remediation commit (the module docstring, this README, the
   allowlist-inversion evaluation, and the 00-project-state 3b entry;
   the count corrected at the gate's iteration-2 findings — the
   residual set is unchanged).
8. **`PC_SANDBOX_HOME` operand unjudged** (S8 STAGE-6 gate,
   2026-12-03, RT-M2/Arch-M2 — added by gate finding; the Stage-5
   disclosure's disposition, ACCEPTED and DEFERRED by the Ship
   Steward with recorded reason): the operand is a read-only SOURCE
   (secret-scan surface, the `rsync` of `$SANDBOX_HOME/scripts` into
   the pushed tree, the state-inventory listing) with NO containment
   judgment — the exposure is broader than the Stage-5 disclosure
   stated: the scripts/ subtree copied into the branch includes
   UNTRACKED files, and the state inventory records the production
   download/skills/scripts FILE NAMES into state.json (this README
   itself declares user-content names sensitive — that is why
   `upload/` is excluded). Mitigations that stand: the copied content
   is secret-scanned before anything is pushed; the push remote is
   confined to local paths by the inversion; the all-three-or-none
   rule blocks the env-loss accident shape; local-only. Candidate fix
   if a later gate orders it: one TEST-mode containment block
   mirroring the REPO block + one lane (the disclosure's own shape).

## Running

```bash
# production (OPT-IN — v5; without the flag the script refuses exit 6):
PC_BACKUP_ALLOW_PRODUCTION=1 scripts/sandbox_backup.sh "what this checkpoint captures"
# test/CI (never reaches github, however the target is spelled):
PC_BACKUP_REPO=/path/to/clone PC_SANDBOX_HOME=/path/to/fake-home \
PC_BACKUP_PUSH_REMOTE=/path/to/bare.git scripts/sandbox_backup.sh "msg"
```

The hermetic cycle (fresh-create → append → planted-secret abort) is
also machine-checked in `tests/test_harness_integrity.py` on every
push to main (POSIX legs), and the sandbox matrices
(`harness/backups/matrices/verify_backup_v10.sh` + the still-valid
v5/v6/v7/v8/v9 matrices — REPO-RESIDENT since G1-iter6 (Architect major
#2: an exit criterion measured by an artifact nobody is forced to run
is not a criterion — the sandbox-home copies are retired) — **re-run
ALL of them after any script change**, see lessons) cover the
v8+v9+v10
surfaces end-to-end: E19 empty-authority +
multi-@ spellings, E20 relative-target refusal (+ the stand-in
mechanism demo), E21 pushurl divergence, E22 fail-closed
unresolvable targets; the v9 matrix adds E23 percent-encoded hosts,
E24 helper transports, E25 pushInsteadOf (refusal + rewrite
mechanism demo), E26 scp `:22:` port spellings, E27 git-dir identity
+ GIT_DIR scrub, E28 raw-IP/trailing-dot hosts (loopback exempt),
E29 remote-carried relative URLs (+ mechanism demo), E30 push-target
containment (PROD DERIVED from the script under test since
G1-iter6-i2 — Architect major #2b — with the E30 skip counted LOUDLY
in the summary, major #2c/m3); the v10 matrix adds E31
includeIf-conditional pushInsteadOf (refusal + mechanism demo), E32
fetch-side divergence (+ clean remote-name control), E33 symlinked
.git, E34 union-prefers-ours (patched-TS mechanism demo), E35
scp-syntax redaction.

**S8 STAGE 3a — the guard/identity core is PORTED (2026-11-29,
decision #24):** the per-target guard and the guarded identity live
in `scripts/backup_core.py` (the bash script DELEGATES through the
$0-relative seam; the `PROD_CHECKOUT` constant is deleted — the
identity is module-derived, canonicalized two-up from the module
file). The module battery `tests/test_backup_core.py` machine-covers
the seam fail-closed taxonomy (missing module / module crash /
malformed output → exit 6 with a SEAM ANOMALY label) and the
`PC_TEST_NEUTRALIZE` hook (TEST-mode-only; refused in production
mode) that the E20/E25/E29/E31 mechanism demos now drive instead
of source patching. The merge/alarm/state.json core stayed in bash
until STAGE 3c; the env scrub and the guarded push helpers stay in
bash and are parity-pinned to `sanitize_env`/`redact` at STAGE 3b.

**S8 STAGE 3c — MERGE/ALARM/STATE.JSON CUTOVER LANDED (2026-11-30,
decision #24 execution):** the three Python heredocs and the
52-line `_alarms` body are DELETED from the bash entrypoint (no
dual implementations); `scripts/backup_core.py` owns the combined
3c surface through the same $0-relative seam protocol:
`state_inventory` (the state.json inventory — credential-WORD and
credential-SHAPE filename filtering, the COUNT as the audit
trail), `append_manifest` (the git-history recovery of an
unparseable working copy, the schema migration KEEPING prior
entries, the idempotent note normalization, the seq derivation,
the main-push-failure streak), `merge_union` (the divergence
union — the four parseability branches, the KEYS-and-VALUES scrub,
the union that prefers OURS on a same-triple collision with the
audited `merge_triple_conflicts`/`merge_scrubbed_entries`
markers), and `alarms_check`/`alarm_raise` (the
pc-backup-failcount streak semantics + the exact banners; bash
still gathers the FACTS through the `_git` wrapper and delegates
the semantics — a seam anomaly in the alarm path fails LOUD and
FLAGGED, the fail-safe direction). The CLOCK SEAM landed (the
module contract's third injectable): `utc_now()` is the default
and `--test-clock=<iso>` — translated from the TEST-mode-only
`PC_TEST_CLOCK` environment variable, refused in production mode,
validated against the UTC ISO-8601 spelling, printed loudly —
pins the manifest entry timestamp; the v10 E34 lane's bash TS
patch RETIRED into this seam (the lane runs the REAL entrypoint
with the env pin — no source patching). The MAIN-PUSH-ALARM
message token is preserved. The union's abort semantics are
unchanged (a module failure → merge --abort, the loud label,
`_alarms`, exit 8). v10 E34's pytest twin landed in
`tests/test_backup_core.py` (the battery 24 → 25).

**S8 STAGE 3b — THE INVERSION + LANE CONVERSION LANDED (2026-11-30,
decision #24 execution):** the allowlist inversion is LIVE (see the
Test-isolation bullet above) — `judge_target` refuses every
non-path-typed effective target (`url-target`), the loopback
exemption retired with the raw-IP family, the relative refusal and
the config-level scans retained, and the production containment
gained DEVICE/INODE IDENTITY (exit-criterion item 4 DECIDED:
implemented — an unprivileged `unshare -rm mount --bind` alias of
the guarded identity or its `.git` refuses; the mechanics and the
synthetic-identity lane are pinned in `tests/test_backup_core.py`;
skipped loudly where the namespace demonstration is unavailable).
`_norm_url` and the host rules are DELETED (subsumed). The REPO
operand's `file://` acceptance is gone (exit-criterion item 6): a
`file://` REPO spelling refuses, keeping the `production checkout`
message for prod-under-file:// spellings. The `_git` wrapper wraps
every TEST-mode git invocation with the non-file transport deny
(exit-criterion item 7). The pattern-parity lanes extract the LIVE
bash scrub case-list and the push helpers' sed rules at test time
and compare against `sanitize_env`/`redact` — a regression in either
copy fails the suite. The loopback-observability QUARTET converted:
v5 E3 + v9 E28 + machine-r2 re-target the refusal surface in place;
v6 E11 re-homed as TWO local lanes (E11a the hostile-trace success
lane, E11b the hook-rejection failure lane with the runtime
fake-token witness) — the matrix arithmetic 121 → **122** (v6
22 → 23). The 3b battery additions: the two pattern-parity lanes,
the `_git`-wrapper sabotage lane, the device/inode containment
lane, the E11b pytest twin, and the converted module units.

**S8 STAGE 4a — MATRIX CONVERSION + PER-LANE MECHANISM AUDIT LANDED
(2026-11-30, deferred #12):** every matrix lane (E1–E35, 122 checks
across v5–v10) now maps to a ported pytest home — the per-lane
mechanism map lives in `harness/process/s8-execution-plan.md`. The
six lanes that had no prior pytest home are ported as
`tests/test_backup_matrices_ported.py`, driving the REAL entrypoint
the same way the bash lanes do: E1 (a poisoned remote manifest
VALUE through a full divergence reconcile — scrubbed, audited via
the `merge_scrubbed_entries` marker, and the next run appends
without a brick), E2 (a remote-only file OUTSIDE `harness/` never
enters the merged tree), E4 (both canary-sabotage shapes exit 5
from a depth-mirrored probe), E5 (bare / unborn-HEAD input
validation refuses exit 2), E6 (`rsync -c` — a same-size edit lands
in the SAME checkpoint), E8 (hook-rejection alarm: rc 0 then exit 7
+ the banner). The lanes whose runs go through the script's rsync
step are rsync-gated (they skip, never fail, on an rsync-less
machine; the CI POSIX legs ship rsync); E4/E5 fire pre-rsync and
run anywhere bash runs. The bash matrices remain RE-RUNNABLE and
green through the STAGE-6 closing gate (Arch-M5: retirement BY the
gate's finding, not before).

**S8 STAGE 4b — GUARDED-PUSHER HARDENING + THE CI-FORCING DECISION
LANDED (2026-11-30, deferred #12 closes):** the guarded push
helpers now re-canonicalize the push target AT PUSH TIME
(`_pc_recan_push_target`) — the SAME judge seam re-run on the same
operand, which IS the re-canonicalization (judge_target's
canonicalization is the ancestor-canonicalized realpath, the
deepest EXISTING chain): a suffix symlink into the production
checkout planted AFTER the guard's judgment resolves at push time
and refuses, exit 6. THREE pinned call sites: inside `_push_main`
(first statement — naturally pre-append), the PRE-APPEND gate
between 5b and 5c (nothing is recorded for a refused push —
plan 4b (c)/A-m3), and inside `_push_branch` (first statement —
the fail-closed backstop, covering the healed-merge retry). The
refusal path's pinned ordering: the module's refusal surface (it
never echoes the operand) + the loud 4b banner → `BRANCH_PUSH=
"failed"` → `_alarms` → exit 6 (`_alarms` moved up before the
push helpers — its first use is now step 1; `MAINPUSH_ALARM=0`
initialized beside `MAIN_PUSH="ok"` for the `set -u` early
path). The recan is TEST-mode-gated — in PROD it is inert and
the guard's allow of the legitimate `origin` stands; the
neutralize hook passes through unchanged. Machine-covered by
two lanes in `tests/test_backup_core.py`: the planted-alias
driver (the ordering observable: the guard's verdict consumed
first, the alias planted after judgment with the lstat+readlink
loud verification, the LIVE-extracted recan driven with `_alarms`
stubbed to record the feed; the E30-style LOUD skip where the
production .git anchor is absent; zero push, zero mutation) and
the structural call-site pin (Windows-runnable). The CI-forcing
decision: PORTED-PYTEST-ONLY (decision #25 in
`harness/memory/01-decisions.md` — the ported suite runs the
full mechanism set on every CI leg; the bash matrices stay the
outside-in oracle, retiring BY the STAGE-6 gate's finding).
Deferred finding #12 is fully RESOLVED.

**S8 STAGE-6 gate remediation (2026-12-03) — the matrices' post-gate
disposition CLOSED by the gate's finding (Arch-M3):** the six
matrices are RETAINED as the standing outside-in oracle — NOT
retired — with the arrangement's ownership NAMED: re-run trigger =
every fix cycle touching the backup surfaces (process-doc checklist
item (e), all six re-run), every stage boundary, and the release
runbook's event-backup step; owner = the LEAD session chain (the
session brief carries the discipline); accepted risk = the
E31-class silent rot between triggers, bounded by the mandatory
full re-run. Retirement stays available to a later gate's finding.
(The gate's FINAL OUTCOME lives only in its consensus-log record.)

**S8 STAGE 5 — SHIM-OR-RETIRE DECIDED: SHIM (2026-12-02, decision
#27 in `harness/memory/01-decisions.md` — the execution plan's open
decision 4 CLOSED):** `scripts/sandbox_backup.sh` STAYS as the thin
compatibility layer over `scripts/backup_core.py`. The 3a–3c
cutovers already single-sourced every ported mechanism (guard +
identity, state inventory, manifest append, divergence union,
alarms) in the module; the Stage-5 audit found NO duplicated
business logic left to remove — what remains in bash is exactly the
module contract's pinned stays-in-bash surface (worktree/rsync/
commit orchestration, the lock, CLI/env parsing, the secret scan +
self-test, the env-scrub loop, the guarded push helpers with their
parity-pinned sed redaction, the `_git` transport wrapper, the 4b
recan call sites). Retirement was rejected on the merits: every
matrix lane (122 checks) and every entrypoint-driving pytest lane
invokes this entrypoint, and the matrices stay the outside-in
oracle, re-runnable and green THROUGH the STAGE-6 closing gate
(Arch-M5) — retiring their entrypoint before that gate destroys the
gate's independence. The documented contracts are unchanged and now
PINNED mechanically by five Stage-5 lanes in
`tests/test_backup_core.py` (battery 27 → 32): the
thin-shim/no-duplicated-core structural pin (no python heredocs /
inline python; every python3 call through "$PC_MODULE"; the invoked
subcommand set equals the module's CLI dispatch set; the retired
bash surfaces stay deleted; the module owns every state write;
`_alarms` delegates with no bash streak arithmetic and never exits
inside the function) + the seam-resolution/hook-guard/exit-code
contract pin (the $0-relative absolute-physical module lookup
before any cd; TEST-mode-only PC_TEST_NEUTRALIZE / PC_TEST_CLOCK
translation with PROD refusals; the exit inventory exactly
2/3/4/5/6/7/8 with 0 implicit and 1/128 pass-through, cross-checked
against the Exit codes paragraph above) — both Windows-runnable —
plus the clock-hook PROD-refusal lane, the unknown-neutralize
fail-closed E2E lane (the shim never bypasses Python-side
validation: an unknown check refuses in the module and the shim
maps the malformed verdict to the SEAM ANOMALY exit 6), and the
clock+message forwarding E2E lane (the argument and the pinned
clock land in the pushed manifest entry; the module's loud +
protocol output survives the shim). The STAGE-5 UPTAKE (2026-12-02,
the earlier Stage-5 line PR #7 taken post-PR-#8) adds a sixth lane —
the remote-plumbing operand-redaction sed (the THIRD redaction copy,
`scripts/sandbox_backup.sh`'s pre-check `printf '%s\n' "$PUSH_URL"`
line) parity-pinned by
`test_redact_parity_remote_plumbing_sed_covers_redact`
(agreement with the module's `redact()` on the shared families; its
line-anchored userinfo rule is the honest operand-shape SUPERSET) —
battery 32 → 33; with it NO redaction copy in the shim remains
un-parity-pinned. NO script change, NO matrix
change, NO invocation-site change — this README, the process-doc
checklist item (e), the execution-plan-template FINAL STAGE, the
closure choreography step 6, the release runbook's event-backup
step and harness/README all KEEP pointing at
`scripts/sandbox_backup.sh` (the Arch-m6 same-commit amendment set
attaches only to a future retirement commit, should the STAGE-6
gate order one). The bash capability freeze (decision #18) ends
with the port's landing at Stage 5 — post-port changes ride the
ordinary consensus gates.

## Restore

- Sandbox scripts: `git show sandbox/backups:harness/sandbox/scripts/<name>`
- Memory/project state: on `main` (and refreshed onto the branch at
  every checkpoint) — just pull.
- Point-in-time: match the manifest timestamp to the branch's
  `git log` (commit SHAs are recorded by git itself, not the manifest).

## Known audit-trail anomalies

- BACKUP-REPO MISMATCH, no data loss (2026-11-26): the script's
  production REPO/PROD_CHECKOUT are HARDCODED to
  `/home/z/my-project/cleanroom` (sandbox_backup.sh:129/134) — the
  owner-input-free session worked in a parallel clone
  (`/home/z/my-project/download/Proto-Clean`, re-cloned after a
  recycle) and pushed main correctly (`423230e`/`562b392`/`0dcf9d2`,
  origin verified via ls-remote), but manifest entries #24–#26
  honestly recorded what they snapshotted: the STALE cleanroom tree
  at `253e01c` (the git_head field was CORRECT for its content;
  today's session files were absent from those branch snapshots).
  The checkout was reconciled (ff to origin/main) and entry #27
  re-snapshotted the true tree. No force-push, no history rewrite;
  the stale-snapshot entries stand as recorded. The hardcoded-path
  coupling is identity-single-sourcing surface — port-stage material
  (decision #18 keeps the script capability-frozen; no patch).
  UPDATE (S8 STAGE 3a, 2026-11-29): the PROD half of the coupling is
  RESOLVED — the `PROD_CHECKOUT` constant is deleted and the guarded
  identity is module-derived (`scripts/backup_core.py`,
  `resolve_prod_checkout`); the guard now protects the checkout the
  script+module live in. The REPO **default** (production mode) still
  names the cleanroom path — that default is the production entry
  point, not guard surface, and stays frozen per decision #18.

- VERIFICATION FALSE-FAILS, no trail pollution (S8-PG1-iter3,
  2026-11-25): during the fresh pre-gate's concurrent role batteries
  the integrity suite false-failed twice on contention for the
  machine-global `/tmp/pc-sandbox-backup.lock` (exit 3 by design);
  clean re-runs 16/16 — no manifest or branch entries were created.
  Disclosed in the S8-PG1-iter3 record; documented here next to the
  exit-3 lock semantics.

- LOCAL-ONLY, cleaned by reset (`310555e`/`b43e3fa`/`0c41aff` and
  `580fbb3`/`f87a8b3`/`dd4bf0e`, reflog 2026-11-19T03:34-03:35Z —
  the SIXTH accidental-checkpoint incident, FOURTH variant): during
  the G1-iter6 fix cycle the orchestrator's mutation-probe battery
  cloned its probe repos from HEAD while the v9 fix (which makes the
  integrity lanes DERIVE `PROD_CHECKOUT` from the script under test)
  was still UNCOMMITTED — the probe clone therefore carried the v8
  test file with its HAND-COPIED production paths, and probe L
  (which patches the script constant to a stand-in) became a
  one-sided patch: the guard test's push-target lanes ran full
  backups against the production checkout and pushed two junk
  clusters onto its LOCAL `sandbox/backups` branch (a "guard clean
  lane" checkpoint rode each time: the prod-lane run based on the
  clone's local branch, which carried the clean-lane commit, then
  self-heal-merged the fetched production branch and pushed). The
  second cluster came from the orchestrator's DEBUG re-run of the
  failing probe — a debug re-run of a production-touching probe is
  itself production-touching. Origin was NEVER touched (the reflog
  shows only local ref updates; no push to the remote left the
  machine) — the local branch was reset to `origin/sandbox/backups`
  (`0a48be5`) and verified identical. Content clean (test-shaped
  scratch homes; all scans ran). **Corrected rule (extends the
  both-sides rule and the seq-7 test-from-HEAD rule): probe from the
  tree that CONTAINS the guard fix being exercised — a probe clone
  taken from HEAD while the fix sits uncommitted in the working tree
  re-creates the one-sided patch structurally, and the fix that
  saves you (derived lanes) is exactly the part the stale clone
  lacks. Mutation-probe batteries snapshot the WORKING TREE (clone
  for history + rsync the tree over it), never bare HEAD; and never
  re-run a failing production-touching probe to 'see what happens'
  without re-checking its containment first.**

- `5516e36`/`00c2ba9`/`2277469` (manifest seq 1' "guard clean lane",
  seq 2' "push-target probe", seq 13 "override probe" — the
  2026-11-18T18:23Z cluster): during the G1-iter5-i2 CLOSING fix
  cycle the orchestrator's mutC mutation probe patched `PROD_CHECKOUT`
  to a scratch stand-in in the mutated copy (per the seq-10 rule) but
  did NOT patch the TEST LANES referencing the real production path
  — with the constant patched, the real-path lanes matched nothing
  and were not refused: the guard test's push-target lanes pushed a
  scratch lineage INTO the production checkout (the divergence
  self-heal merged it, as designed, on the wrong base), and the
  override test's symlink REPO lane ran a full backup directly
  against the production checkout. The v8 script refused every lane
  involved when unpatched; only the probe's one-sided patch opened
  them. Content clean (all scans ran; union semantics documented);
  audit-trail pollution: three test entries + a merge + the branch's
  frozen product snapshot replaced by the newer tree (preserved in
  history). All three entries annotated invalid (`bbbbd2f`).
  **Corrected rule (supersedes the seq-10 one-sided rule): patch BOTH
  SIDES — the guarded constant AND every test lane that references
  the real protected path — or run guard-mutation probes only where
  the production path does not exist.**

- `3eeb00e` (manifest seq 10, "override probe"): during the G1-iter5
  fix cycle the orchestrator's mut2 mutation probe (a logical-pwd
  revert of the v7 physical-compare fix, run in a scratch clone
  against the mutated copy) executed the override test's symlink
  REPO lanes, which point at the real production checkout — with the
  path guard deliberately broken by the mutation, the REPO compare
  passed and the probe completed a full test backup against the
  production checkout; its push to the scratch tmp_path failed, so
  the checkpoint stayed local until the next production run
  propagated it. Content verified clean (manifest + state.json only,
  harness byte-identical to seq 9); audit-trail pollution only —
  the fourth incident of the class, a new variant: env-loss
  ("t5"/"E9c"), half-edited script (seq 7), now guard-mutation
  probes. Annotated in the manifest; disclosed in the G1-iter5
  record. Process rule: a mutation probe of a path-guard lane is
  production-touching by design — patch the guarded constant to a
  scratch path in the mutated copy (the Architect's
  identity-constant pattern).

- `3bea49d` (manifest seq 7, "must refuse by default"): during the
  G1-iter4-i2 fix cycle the opt-in test's refusal probe executed
  while the script sat in an uncommitted mid-edit state between
  editor batches — the only state (never committed) in which the
  gate did not fire — and completed a full production checkpoint.
  Content verified clean (all scan layers ran; manifest + state.json
  only); audit-trail pollution only. Annotated in the manifest;
  disclosed in 2026-11-15-S1-material-you-gate-iter4.md. The
  committed script is verified clean of this (four integrity-suite
  runs + the 22/22 v6 matrix assert the same probe refuses exit 6).
  Process rule: never run the suite against a script with uncommitted
  edits — test from HEAD.

- `726b437` (manifest seq 5, "E9c case variant prod remote"): during
  the G1-iter4 Red Team's guard experiments a broken `&&` chain lost
  the env overrides and the script ran in v4's production-DEFAULT
  mode, pushing one clean test checkpoint to the production
  `sandbox/backups` branch. Disclosed in the G1-iter4 consensus
  record; the entry is annotated in the manifest. This is the exact
  accident class v5's opt-in gate removes (verified: the same
  env-less invocation now refuses exit 6 before any action).
- `94dc2fa`→`5db0853` (manifest seq 3, message "t5"): a test run of
  the **v3** script during the G1-iter3 fix-cycle verification matrix
  pushed to the production origin — the v1 test harness invoked the
  CLONE's committed (old) script instead of the v4 working copy, and
  v3 had no test-isolation guard. Disclosed in the G1-iter3 consensus
  record; the entry is annotated in the manifest. This is the exact
  accident class the v4 exit-6 guard now prevents (verified: the
  re-run matrix refuses the same scenario).
