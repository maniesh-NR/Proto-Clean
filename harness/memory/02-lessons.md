# Lessons / Constraints (read before running anything)

Hard-won gotchas. rediscovering these costs 10+ minutes each.

## Sandbox environment

- **FETCH FIRST (2026-12-05, the 561577 session)**: the session-start
  ritual MUST begin with `git fetch origin` + an explicit
  ahead/behind check BEFORE any baseline verification or stage work.
  A session that skips the fetch sees a stale `origin/main` ref, and
  `git status -sb`'s "in sync" compares two stale refs — it proves
  nothing. Cost of the miss: a redundant S2.2 re-execution landed as
  a pushed branch + PR #13 before the duplication was caught at
  CI-poll time (origin/main had already received Executions 12–15 =
  S2.2–S2.6); unwound cleanly (PR closed unmerged, branch deleted,
  local main reset to origin/main, zero repository effect) but it
  spent the session's opening budget and put a redundant PR on the
  public record. The 2026-12-04 pre-gate session DID fetch (and
  caught `afc2aad..59c12b5` upstream) — the ritual regressed when the
  brief's cached state looked authoritative.
- The sandbox is recycled between prompts: installed pip packages
  vanish (INCLUDING optional extras — reinstall `aioquic dnslib segno
  zxing-cpp` too or 21 test modules fail to collect). Re-run
  `pip install -q -e . pytest` in `/home/z/my-project/cleanroom`
  before running tests.
- **Never store credentials in sandbox scripts** — anything under
  `/home/z/my-project/scripts/` gets rsynced into the repo by the
  backup workflow. Read tokens from `GITHUB_TOKEN` or the git remote;
  the backup script secret-scans and hard-fails, but don't rely on
  the scanner (G1 near-miss: two poll scripts shipped embedded PATs;
  nothing leaked, but rotation was advised).
- `gh` CLI does not work in the sandbox — use `curl` + the GitHub API.
- The PAT is embedded in the git remote URL (`https://user:token@…`).
  Extract with `CRED=$(git remote get-url origin); CRED="${CRED##*://}";`
  `CRED="${CRED%%@*}"; TOKEN="${CRED##*:}"` — a plain `sed` grabs the
  username too and every API call 401s.
- Blocked commands (tunnels, metadata endpoints, reading other
  processes' env) — don't try to work around; pick another approach.
- `python -c "import yaml; yaml.safe_load(ci.yml)"` reads `on:` as
  boolean `True` — it's a YAML 1.1 quirk, the file is fine.
- **A script whose default action is a production push will eventually
  run by accident** — make the dangerous path opt-in. Two gates, two
  accidental production pushes (manifest seq 3 "t5", seq 5 "E9c"),
  both from agents losing env overrides through broken command chains.
  v5 refuses production mode without `PC_BACKUP_ALLOW_PRODUCTION=1`.
- A substring integrity check is satisfied by its own documentation —
  anchor machine checks to full lines, require exactly one, and
  self-falsify them with synthetic forgeries (the FINAL-OUTCOME
  rule's own prose backed a forged ☑ at `6324a4d` until G1-iter4's
  Architect caught it).

## Test suite

- **CI has no pytest-asyncio**: async tests must use the `_aitest`
  decorator (asyncio.run wrapper) — see `tests/test_perf_stability.py`
  / `tests/test_bond_desktop.py`. Verify locally with
  `pytest -p no:asyncio`.
- Async shutdown paths: `asyncio.CancelledError` is a `BaseException`
  since 3.8 — a broad `except Exception` does NOT catch it. Every
  thread that runs `serve_forever()` must catch it explicitly or the
  thread dies with an "Exception in thread" traceback (this shipped
  user-visible stderr spam before `39a1436`).
- CPython's `Server.close()` does not cancel `serve_forever()` while
  handler connections are active; and `BondSession.last_member_left`
  sleeps 60s — teardown drains must cancel() explicitly, and never
  close a loop that `is_running()` (macOS CI caught this, `bdefec5`).
- Full suite runtime ≈ 80-90 s locally; `python -m pytest tests/ -q
  -p no:asyncio`.
- Baseline (after the S2.6 test commit — the S2-R12 WCAG contrast
  property test + the S-M3-i2 release-side version-lane extension,
  2026-12-05): local **853 passed + 13 skipped** on an rsync-bearing
  machine in the standard no-Qt sandbox shape (the 849+13 S2.5
  baseline + the 3-lane `tests/test_contrast.py` battery — the WCAG
  reference-value pins (21.0 black/white, the #767676/#777777 AA
  boundary crossing, the colored coefficient pins), the
  corpus-shape determinism lane, and the 4,800-check corpus lane (12
  content pairs × 200 seeds × 2 modes, ≥ 4.5:1, the count asserted)
  — + the 1-lane release-side version-agreement extension
  `test_release_side_version_strings_agree` in
  `tests/test_harness_integrity.py` (the S-M3-i2 all-seven-files
  extension: build.gradle.kts versionName + versionCode
  well-formedness, the metainfo `<release>` entry, release.yml
  env.VERSION); integrity 19 → 20; all four lanes
  platform-independent, pure Python, Qt-free); CI CONFIRMED
  at the S2.6 heads: runs 47402757871 at `cd71f56` (the test commit)
  and 47403526282 at `b8ad514` (the workflow commit), both 7/7 legs,
  API + job-list + per-leg verified, 865+1 × 4 POSIX / 708+158
  windows (the 861+1/704+158
  figures + 4); prior — the S2.5 commit (the #4 flatpak dconf finish-args
  + settings-UI disclosure + the Arch-m7 manifest lint lane,
  2026-12-05): local 849 passed + 13 skipped in the standard no-Qt
  shape (the 848+13 S2.4
  baseline + the 1-lane flatpak-manifest finish-args lint
  `test_flatpak_manifest_finish_args_carry_dconf_talk_name` in
  `tests/test_harness_integrity.py` — JSON validity + the dconf
  talk-name + the exact-set security-surface pin, platform-
  independent; the same tree with Qt enabled runs 862+0); CI CONFIRMED
  at the S2.5 head: run 47392147316 at `d44ee87`, 7/7 legs, API +
  job-list + per-leg verified, 861+1 × 4 POSIX / 704+158 windows
  (the 860+1/703+158 figures + 1); prior — the S2.4 commit (the #3
  accent-probe cache + invalidation + `_restyle` listener wiring,
  2026-12-04): local 848+13 (the 838+9 S2.3 baseline + the 14-lane
  `tests/test_material_you.py` S2.4 battery — probe-once/cache-hit,
  re-probe at set_accent("system"), flip invalidation, the listener
  registry (WeakMethod purge, duplicate no-op, exception isolation),
  the MainWindow `_restyle` registration + flip-reaches-live-window
  lane; 10 headless lanes pass, the 4 Qt-gated flip lanes skip; the
  same tree with Qt enabled runs 861+0 — all 14 green); CI CONFIRMED
  at the S2.4 head: run 47382122281 at `0e16b88`, 7/7 legs, API +
  job-list + per-leg verified, 860+1 × 4 POSIX / 703+158 windows
  (the 846+1/689+158 figures + 14); prior — the
  S2.3 bundle (CI CONFIRMED
  846+1 × 4 POSIX legs, 689+158 windows (run 47335056198 at
  `ccf601c`, 7/7 legs, API + per-leg verified)); prior: after the
  first S2.2 fix commit — the
  ledger-#13 settings-loader dict-type guard, 2026-12-04 — local
  **782 passed + 9 skipped** on an rsync-bearing machine (the 777+9
  PR #10 baseline + the five parametrized wrong-top-level-type
  fallback lanes in tests/test_settings.py — `[]`/`null`/`"str"`/
  `42`/`true` all return `Settings()` defaults; CI CONFIRMED 790+1 ×
  4 POSIX legs, 633+158 windows (runs 47287391987 at `4521cb6` and
  47288403315 at `293ff49`, both 7/7 legs); the prior PR #10 figures — after the bond
  arrival-order fix, merged at `3e1bde2` 2026-12-03 — were
  785+1 × 4 POSIX legs, 628+158 windows — runs 47065015819 /
  47066126281 / 47066889928 on the PR head + 47079311252 on merged
  main; earlier: after S8 STAGE 5 — the SHIM decision #27 + the
  uptake — the 768+9 landed Stage-5 baseline + the uptake's
  remote-plumbing
  redaction-parity lane — the landed five Stage-5 shim-contract
  lanes took the backup_core module battery 27 → 32: two
  Windows-runnable structural pins + two pre-rsync POSIX
  hook/fail-closed lanes + one rsync-gated POSIX forwarding E2E
  lane, the uptake lane 32 → 33; historically 728 + the 25-test battery at 3c — 19 at 3a,
  +5 net at 3b, +1 at 3c with v10 E34's pytest twin — + the six
  4a matrix ports in tests/test_backup_matrices_ported.py + the
  two 4b recan lanes + 2 3c defect-fix lanes in the integrity
  suite via the uptake); CI on the uptake line CONFIRMED
  777+1 × 4 POSIX legs, 620+158 windows (run 46735848910 at the
  uptake merge bfbd427, 7/7 legs, API + job-log verified
  2026-12-02 — the derivation confirmed exactly, the parity lane ran
  on windows; CI on the landed Stage-5 line stood
  776+1 × 4 POSIX legs, 619+158 windows (run 46701633223, 7/7 legs,
  API + job-log verified 2026-12-02 — the derivation confirmed
  exactly; the 4b-uptake line stood CONFIRMED 771+1 × 4 POSIX legs, 617+155
  windows (run 46593142995, 7/7 legs,
  API-verified 2026-12-01 — exact; the macOS leg's first attempt hit
  the documented bond-desktop byte-blob runner-variance flake
  (eb459b1/44536786320 class), recovered by the failed-job API
  re-run per the documented pattern, disclosed; the pre-uptake 4b
  line stood at 769+1 ×4 POSIX, 617+153 — run 46459636835; the
  4a-uptake line at 769+1, 616+154 — run 46588494107;
  recorded in the state file). A
  changed skip count on a leg means a test silently changed
  behavior — check before/after when adding tests.
  (One documented environmental variance: `517ad3f`'s ubuntu leg
  showed 736+1 — the bond-desktop loopback-alias skip, runner
  instance variance, not drift.)

## Harness / adversarial process (gates G1 → G1-iter6-i2)

- Enumeration is how defenses die. v5's unset list enumerated trace
  variables and missed the legacy alias `GIT_CURL_VERBOSE` (raw
  credential leaked through the main push in an executed probe); its
  guard enumerated github hosts and missed every SUBDOMAIN
  (`www.github.com` was verified a live anonymous git endpoint for
  the production repo). Pattern-match the defense (unset
  `GIT_TRACE*`, deny host-suffix `*.github.com`) instead of
  enumerating it (G1-iter4-i2 RT M1/C1).
- A remediation claim is itself a finding surface: "the main push
  gained the same token-shape scrub" was documented at v5 but never
  implemented — caught only by the Steward mapping every claim to its
  diff hunk. Verify each claim against the code that allegedly
  changed, not against the record that says it did (G1-iter4-i2
  Steward major #1).
- "Any single override marks a TEST run" was itself the hole: the
  seq-3/seq-5 accident class is a PARTIAL env loss, so the override
  contract must be all-three-or-none (G1-iter4-i2 RT M2) — an
  interface whose failure mode is "silently narrower than intended"
  must fail closed on partial configuration.
- An integrity check that matches by incidence (substring presence)
  will be satisfied by documentation, cross-stage prose, and forged
  examples; bind machine authority to explicit declarations
  (`Stage:` lines, last-line closure, fence-stripping) — the check's
  own forgery suite must enumerate the attack classes the check's
  history actually produced (G1-iter4-i2 RT C2 / Architect M1).
- A test that runs `git commit` without an inline identity works on
  the dev sandbox and breaks every POSIX CI leg (exit 128) — the
  G1-iter3 hermetic-cycle lesson, re-learned at G1-iter4-i2 by the
  new main-push test. EVERY git commit inside a test carries
  `-c user.name=… -c user.email=…`.
- Never run the test suite against a script that has UNCOMMITTED
  edits: the G1-iter4-i2 opt-in probe ran while the backup script sat
  between editor batches — the only (never-committed) state in which
  the gate did not fire — and completed a production checkpoint
  (manifest seq 7, annotated invalid). Test from HEAD: stash first,
  or point the test at a clean clone. Three incidents, two variant
  classes: env loss (t5, E9c), half-edited script (seq 7) — the
  common factor is a production-capable path reachable by accident.
- Empty-credential URL spellings parse differently from their
  populated forms: `https://@github.com/…`, `github.com:/…` and scp
  `git@github.com:/…` all survived a normalizer whose @-strip needed
  ≥1 char before the `@` and whose port strips needed content after
  the `:` (G1-iter5 RT C1). Test normalizers with EMPTY segments, not
  just populated variants.
- Bash's plain `pwd` is LOGICAL — it preserves symlinks and a leading
  `//` (G1-iter5 RT C2). Path-identity compares use `pwd -P` plus a
  leading-`//` collapse loop, and must cover EVERY operand naming the
  protected path (the repo AND the push target — the un-compared
  operand was the hole, G1-iter5 Architect M1).
- A raw-string guard never sees config-file rewrites: judge a push
  target the way git resolves it (`remote get-url --push` for remote
  names, `ls-remote --get-url` for URL/path operands), or an
  `url.*.insteadOf` rule makes the guard inspect an operand git will
  never use (G1-iter5 RT M1 — a local-looking target reached a real
  `git-receive-pack` against git@github.com in scratch).
- "Machine-covered" must mean MUTATION-covering, not incidence-true:
  the G1-iter5 Architect reverted the ENTIRE env scrub and CI stayed
  green — the guarded helpers absorbed the scrub's removal and the
  marker asserts were vacuous on that git version. Every guarantee
  claim needs a lane whose REMOVAL (not whose trigger) fails a test
  (G1-iter5 Architect M2 — the zero-trace-lines lane is the pattern).
- Re-run ALL verification matrices after any behavior change, not
  just the newest one: the v5 matrix's E4 lanes probed the production
  checkout as a TEST repo and had been silently stale since v6 added
  the production-checkout refusal — an entire gate passed without
  anyone re-running the old matrix (found at G1-iter5; now a fix-cycle
  checklist item in the process doc).
- A mutation probe of a PATH-GUARD lane is production-touching by
  design — and patching the guarded constant ALONE MAKES IT WORSE
  (two incidents, two variants, one corrected rule): the guard-mutated
  copy lets the lane's production-path reference through (the seq-10
  incident — a logical-pwd revert ran the symlink REPO lanes straight
  into production), and a one-sided constant patch NEUTRALIZES the
  refusal for every OTHER lane that still references the real path
  (the seq-1'/2'/13 cluster — the mutC relative-refusal probe patched
  PROD_CHECKOUT but not the test lanes, so the push-target lanes
  pushed a scratch lineage into the production checkout and the
  self-heal merged it). The rule: a guard-mutation probe patches BOTH
  SIDES — the guarded constant AND every test lane that references
  the real protected path — or runs only where the production path
  does not exist (G1-iter5 + G1-iter5-i2, disclosed in the records +
  README anomaly log).
- Judge an operand WHERE IT WILL BE USED, or refuse the ambiguous
  form: the G1-iter5-i2 relative push-target bypass (found
  independently by two agents, executed E2E) existed because the
  guard resolved the target at the repo's cwd while the push executed
  from a temporary worktree — the same operand, two bases, two
  meanings. When a guard cannot evaluate an operand at every base it
  will be used from, the ambiguous form must be refused, not judged
  at a convenient base (v8 refuses relative push targets outright).
- Degenerate spellings come in FAMILIES, and each normalization fix
  must probe the whole family: empty-credential apex forms
  (G1-iter5), then the empty-AUTHORITY forms `https:///github.com/…`
  and multi-@ ssh userinfo `ssh://user@evil.com@github.com/…`
  (G1-iter5-i2 — the @-strip removed only the first segment while
  OpenSSH parses the LAST @). After fixing one empty/degenerate
  segment, enumerate the OTHERS before the next gate does.
- Verify the tool's actual behavior before freezing a residual
  characterization: the frozen residual list claimed pushInsteadOf
  applies to direct URL operands at push time — git does NOT
  (executed at G1-iter5-i2; the phantom was corrected per the list's
  own gate-finding rule; SUPERSEDED at G1-iter6: the probe rode the
  `file://` spelling, the one non-rewritten form — plain-path direct
  push operands DO rewrite at push time and v9 refuses the class).
  A residual list is only as good as its
  executed facts.

- **Judge the git dir, not the path spelling** (G1-iter6 RT C1,
  executed E2E): every REPO compare judged the operand's spelling
  while git's DISCOVERY can land elsewhere — GIT_DIR env, a
  subdirectory (discovery walks UP into the parent .git), a linked
  worktree (git-common-dir points at the main checkout). A full test
  run landed a checkpoint + self-heal merge inside a stand-in
  production with all guards green. Fix: scrub the discovery-redirection
  env family AND verify `git rev-parse --git-common-dir` physically
  equals the operand's own `.git`; make the protected-path compares
  CONTAINMENT checks (the checkout AND everything under it).
- **Fetch-side resolution is not push-time resolution** (G1-iter6 RT
  C3): `git ls-remote --get-url` applies `insteadOf` but never
  `pushInsteadOf` — and git 2.47.3 DOES rewrite direct path push
  operands at push time (executed: the typed operand landed the
  checkpoint in the reconfigured bare). Fix: refuse the CLASS (any
  pushInsteadOf key in visible config), don't chase the rewrites.
- **META: one spelling's non-exploitability never certifies a
  family** (G1-iter6, the pushInsteadOf case): the G1-iter5-i2
  "verified non-residual, executed" finding was probed via `file://`
  — the ONE form git does not rewrite. When verifying a
  transport-mechanism claim, enumerate the spellings the mechanism
  has (plain path, file://, ssh, scp, remote-name) or verify the
  mechanism at the git source level; a single-lane probe that passes
  proves only that lane.
- **The transport decodes what the guard compares raw**
  (G1-iter6 RT C4): curl percent-decodes the HOST before connecting
  (`%67ithub.com` → CONNECT github.com:443, observed at a local
  sink) — any spelling-based denylist must refuse encodings it
  cannot canonicalize (v9 refuses any `%` in the authority).
- **Helper transports hide the destination inside the operand**
  (G1-iter6 RT C5): `ext::git-receive-pack <path>` EXECUTES as the
  push — URL normalization cannot see the target at all. Refuse the
  transport prefix class (`::`), not the parsed destination.
- **Greedy parsing artifacts are bypasses** (G1-iter6 RT M1/m2): the
  host cut took everything up to the LAST colon-before-slash, so
  `git@github.com:22:repo` read host `github.com:22` (no suffix
  match) while ssh handed off to github.com. Cut at the FIRST colon
  after the last `@`; collapse trailing dots; refuse raw-IP hosts
  (the suffix denylist is a NAME check).
- **Glyph-check rules need adoption dates on their TEETH too**
  (G1-iter6 RT C6): a backdated record carrying a Stage line + a
  terminal closure machine-backed a ☑; multiple Date: headers
  parsed first-match; multi-id glyph lines verified only the first
  id; lookalike glyphs (✅/✔/✓) were invisible; an id-less ◐ skipped;
  a fenced addendum after the closure line hid a retraction. Every
  rule the checker enforces needs: the date semantics, the
  multi-instance case, the lookalike class, and the RAW-text
  terminal position (fence-stripping is for CONTENT rules, never for
  position rules).
- **Derive guarded constants in the lanes, never hand-copy them**
  (G1-iter6 Architect M1, the seq-10 / seq-1'/2'/13 root cause):
  test lanes that hardcode the production path independently of the
  script's constant are exactly the one-sided-patch accident. The
  integrity lanes now parse PROD_CHECKOUT out of the script under
  test — a mutation probe that patches the constant repoints the
  lanes automatically.
- **An exit criterion measured by an artifact nobody must run is not
  a criterion** (G1-iter6 Architect M2): the verification matrices
  lived only in the sandbox home, referenced by repo docs through
  paths that did not resolve in-repo, and went stale twice (v5 E4;
  v8 E20's patch anchor drifted silently). They are repo-resident
  (`harness/backups/matrices/`) and the checklist re-runs all of
  them; the port's exit criterion is now PROPERTY-based, not
  behavior-preserving (decision #19).
- **Probe from the tree that contains the fix — cloning a probe repo
  from HEAD while the fix is uncommitted re-creates the one-sided
  patch structurally** (G1-iter6, sixth incident, fourth variant,
  executed TWICE): the mutation-probe battery cloned from HEAD, got
  the v8 test file with hand-copied production paths, patched the
  script constant — and the stale lanes pushed two junk clusters
  onto production's local branch. The v9 fix (lanes DERIVE the
  constant) was exactly the part the stale clone lacked. Probe
  batteries snapshot the WORKING TREE over a history clone
  (`git clone` + `rsync --delete` overlay), never bare HEAD; anchors
  verify LOUDLY (a missing anchor is an inconclusive probe, never a
  silent skip); and a debug re-run of a failing production-touching
  probe is itself production-touching — re-check containment before
  re-running (the second cluster came from exactly such a debug
  re-run).
- **A local branch polluted by test runs that never reached the
  remote resets to origin — no annotation theater** (G1-iter6): the
  append-only discipline protects the PUSHED audit trail; junk that
  exists only in a local ref (reflog-verified) is removed by reset
  with the incident disclosed in the anomaly log. Annotating would
  PUSH the junk to the remote — the opposite of containment.

- **A control with no terminal state is an escalation ladder**
  (G1-iter6 Architect M3): five consecutive cap-exhaustions, each
  followed by an owner-ordered fresh gate of the same scope, with
  the findings concentrated in one subsystem while the deliverable
  stayed green. The owner-side rule now DEFAULTS to splitting the
  subsystem out (S8) after two consecutive subsystem-concentrated
  caps (process doc, decision #19).

- **Config VISIBILITY is context-conditional — judge what the push
  sees, or refuse the indirection class** (G1-iter6-i2 RT C1,
  executed E2E): an `includeIf "onbranch:sandbox/backups"` include
  is INACTIVE in the guard's context (the repo sits on main) and
  ACTIVE in the push context (the temp worktree on the branch) — a
  pushInsteadOf key carried by the included file materialized
  exactly at push time, after the guard judged, rc 0. No visibility
  check enumerates every conditional (onbranch:, gitdir:,
  hasconfig:); refuse any [include]/[includeIf] section by FILE
  CONTENT, and remember the guard's git context and the push's git
  context are DIFFERENT resolutions of the same config.
- **A named remote has TWO addresses — judge the one each operation
  uses** (G1-iter6-i2 RT C2, executed at a local CONNECT sink): the
  guard resolved remote operands via `get-url --push` while the
  FETCHES address `remote.<n>.url` — a github-spelled fetch URL was
  never judged (3× CONNECT github.com:443 in TEST mode). The mirror
  image exists for URL operands (found by orchestrator analysis, not
  the RT — generalizing a finding's MECHANISM is part of fixing it):
  a typed github-spelled operand under insteadOf resolves fetch-side
  to the clean rewrite while the PUSH travels the typed spelling
  (insteadOf never rewrites push operands). Judge BOTH directions'
  EFFECTIVE targets, for every operand shape.
- **An equality compare through a resolvable indirection is not an
  identity check** (G1-iter6-i2 RT M1, executed E2E): a symlinked
  `$REPO/.git` resolves BOTH compare sides (git-common-dir and
  `$REPO/.git`) through it to the same foreign path — the equality
  held while the operand shared another checkout's git state and
  the full checkpoint landed inside it. Identity checks need either
  a non-resolvable form (refuse the symlink) or a containment
  anchor independent of the thing being verified.
- **The local machine's own manifest entries are ground truth**
  (G1-iter6-i2 RT m1): the divergence union iterated (ours, theirs)
  so a same-triple collision let the REMOTE variant overwrite what
  ran locally. Merge order encodes trust — iterate remote first,
  keep ours, and AUDIT the collision count in the merged doc so the
  preference is visible in the artifact.
- **Derivations must assert exactly-one, or they desynchronize
  silently** (G1-iter6-i2 RT m2 / Architect M2a): the lanes derived
  PROD_CHECKOUT by FIRST match while bash executes the LAST
  assignment — an insert-style mutation (a second assignment later
  in the script) split the guard from its lanes with no failure
  signal. Same rule as the loud-anchor lesson: a derived identity
  with a non-unique anchor is an inconclusive derivation, never a
  best-effort one.

## CI / GitHub

- `ci.yml` runs on push to `main` only → the `sandbox/backups` branch
  is CI-silent by design (backups don't burn runner minutes).
- `release.yml` triggers on tag push `v*`; `env.VERSION`, the release
  body, download-table filenames and the test count inside it must ALL
  be bumped (see `03-release-runbook.md`).
- Windows CI runners: cross-address loopback connects are blocked
  (strong host model) — bonding tests use the primary-address fallback
  (`_plan_bind_ips` strategy 2).
- CI logs print pytest `-q` output only: to know whether a test ran
  or skipped on a runner, compare per-leg skip counts before/after,
  or download job logs and grep.

## Android

- Release APKs must be signed with the release keystore (Play
  Protect flags debug-signed sideloads); handled in `release.yml`.
- Android tests can't run in the sandbox — the `Android compile check`
  CI job is the verification (gradle assembleDebug).

## Theming

- `ui/md3.py` must stay importable without Qt (headless tests import
  it). QColor/QSS wiring stays in `ui/theme.py`.
- md3.py's module constants (DARK_SCHEME/STATE_COLORS/…) are ALWAYS
  brand-seeded (tests + dev preview only); theme.py rebinds its own
  on seed change. Runtime painters must use the accessors
  (`effective_scheme`, `state_color`, `stylesheet_for`) — never import
  the constants by value (they go stale on reseed).
- Legacy legs run Python 3.8: no `match`/`case`, no 3.9+ stdlib
  (`dict |`, `str.removeprefix`); walrus IS fine on 3.8.
  `from __future__ import annotations` is already everywhere.
- Desktop OS-accent detection covers GNOME 47+ / Windows / macOS;
  inside the Flatpak sandbox gsettings reads the sandbox's dconf, not
  the host's (deferred finding #4 — finish-args or portal needed).
  KDE/XFCE fall back to the brand seed.
