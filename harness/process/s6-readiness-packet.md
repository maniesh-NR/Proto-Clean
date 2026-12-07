# S6 Security Review — Readiness Packet & Proposed Execution Plan (PREPARATION, not a gate record)

Landed: 2026-12-07 (Execution 25, the S6-readiness planning session,
docs-only, on main `bd91c59ae91acaf111738d8709dcc71863596c09`).

**What this is:** the readiness input for S6 (security/threat-model
review) — the complete scope inventory built from the authoritative
records, the per-obligation evidence and risk assessment, the current
dependency-vulnerability inventory (API-verified this session), and a
proposed judgeable execution plan with acceptance criteria and the S3
dependency-release criteria. Ordered by the owner's Execution 25
instruction (planning-only).

**What this is NOT:** a gate record. No S6 adversarial gate has run
(no `Stage: S6` record exists in `memory/consensus-log/` — the 13
records declare S1, S8, or S2). No gate outcome is pre-recorded
here, and none may be (the no-pre-recording rule, hard rule 7). This
packet does not mark S6 ready; it identifies the prerequisites and
the owner decisions the execution will need (§7). No S6 remediation,
dependency bump, or code change is performed or begun here.

**Evidence tags:** [API] verified via the GitHub API this session ·
[LOC] executed in this sandbox at `bd91c59` · [DOC] read from the
named repository document · [CODE] read at the named file:line on
main `bd91c59`.

## 1. Governance chain to S6 — predecessor state

- **S2 CLOSED** (2026-12-06, S2 results gate, CONSENSUS REACHED at
  iteration 1; record
  `memory/consensus-log/2026-12-06-s2-results-gate.md`): v0.6.3
  released and verified end-to-end; residuals tracked forward —
  #5/#15 → S5; **#8/#17/#18 + the dependency-bump fold + row #20 →
  S6**; #19 → the next module-touching gate; the row-#1 post-release
  device-QA follow-up stays open (an S2-line residual, not S6's).
- **S8 CLOSED** (2026-12-03, decision #29): the harness port chain
  complete; the six matrices (122 checks) remain the standing
  outside-in oracle. Ledger #9's *port* obligation is discharged;
  its *review* obligation rides S6 (this packet's S6-R16).
- **Decision #24 D2** (2026-11-29, owner): the dependency bumps fold
  into S6 — triage the advisories, land the bumps, verify as part of
  the security pass; **nothing bumps sooner absent a further owner
  order**.
- **S3 is BLOCKED by S6** (roadmap: "do not promote the attack
  surface before reviewing it") — S6's bond-server review is the
  security prerequisite for S3's packaging work.
- Roadmap state at `bd91c59` [DOC]: S1 ☑, S8 ☑, S2 ☑; S3/S4/S5/
  **S6 ☐**/S7 ☐. The S6 glyph is unchecked; S6 has not run.

**Prerequisites this packet identifies:** (1) owner authorization to
run S6's adversarial pre-gate on this packet's plan (the S2 pattern:
plan → pre-gate → execution → results gate); (2) the owner decisions
of §7 (dependency-bump strategy for the legacy legs, the backup
tamper-evidence mechanism choice, the bond-server auth default).
None is recorded yet; none is assumed.

## 2. Scope inventory — every S6 obligation, traceable

Built from: the roadmap S6 entry [DOC], decision #24 D2 [DOC], the
deferred-findings ledger rows #8/#9/#17/#18/#20 [DOC], G1-iter6
Devil's Architect minor #5 [DOC, consensus-log/2026-11-19-S1-
material-you-gate-iter6.md:113-116], and the S8 STAGE-6 gate record
[DOC] (the #17/#18 residual-listing). Requirement IDs follow the S2
plan's S2-R convention (the §19 master-table pattern).

| ID | Obligation | Authoritative source |
|---|---|---|
| S6-R1 | Helper privileges and privilege boundaries (Linux/macOS sudo helper + Windows UAC verbs) | roadmap S6 entry |
| S6-R2 | DNS server surface (the embedded blocker/forwarder + the port-53 redirect) | roadmap S6 entry |
| S6-R3 | Blocklist download chain — integrity and trust | roadmap S6 entry |
| S6-R4 | Backup-branch tamper evidence (second remote OR manifest entry-count continuity check) | roadmap S6 entry + ledger #8 (gate-before S6) |
| S6-R5 | Backup REPO-operand bind-alias face (device/inode containment wired for PUSH_REMOTE only) | ledger #17 (cleared/reviewed at S6; S8 STAGE-6 RT-M1/Arch-M1) |
| S6-R6 | `PC_SANDBOX_HOME` operand unjudged (secret scan, the rsync of UNTRACKED scripts/, state-inventory file names) | ledger #18 (cleared/reviewed at S6; S8 STAGE-6 RT-M2/Arch-M2) |
| S6-R7 | Bond server exposure — the S3 security prerequisite | roadmap S6 entry ("must gate or accompany S3's packaging work") |
| S6-R8 | Credential storage at rest (keyring + the chmod-0600 JSON fallback) | roadmap S6 entry + G1-iter6 Arch m5 |
| S6-R9 | TOTP secret storage | roadmap S6 entry + G1-iter6 Arch m5 |
| S6-R10 | Session persistence (guest API session incl. the Ed25519 device key; browser storage state) | roadmap S6 entry + G1-iter6 Arch m5 |
| S6-R11 | Browser-scrape login relay (Playwright hybrid login, storage-state caching, CAPTCHA window) | roadmap S6 entry + G1-iter6 Arch m5 |
| S6-R12 | API TLS verification (the Proton API client; the DoH upstream) | roadmap S6 entry + G1-iter6 Arch m5 |
| S6-R13 | Dependency-bump fold — advisory TRIAGE (applicability, direct vs transitive, severity, exploitability) | decision #24 D2 |
| S6-R14 | Dependency-bump fold — bump LANDING + verification (compat, regression, security tests) | decision #24 D2 |
| S6-R15 | zxing-cpp `<3.2` cap re-examination (3.2.x cp310 wheel availability + upstream #1205 status; lift or re-pin with executed evidence; consider a repo-resident 20A-class resolution-matrix procedure) | ledger #20 (S6) |
| S6-R16 | Backup port residual REVIEW (the #9 residual-threat list — the port's frozen residual threats get their named S6 security review) | ledger #9 ("review: S6") + decision #29's STAGE-6 finding |
| S6-R17 | The threat-model deliverable itself (assets, attackers, surfaces, trust boundaries — no such document exists in the repo today [LOC: find -iname *threat* → none]) | the roadmap stage title ("Security/threat-model review") |
| S6-R18 | S3 dependency-release criteria — the explicit conditions under which S6's bond-server review releases S3 | roadmap S6 entry (the S3 block) |
| S6-R19 | The S6 results gate (this stage's own adversarial closure) | roadmap preamble |

Explicit exclusions (NOT S6 scope, per the records): the S5-family
items (ledger #5/#15 — KDE/XFCE accent UX, the Windows
accent-fallback chain); ledger #10 (record-format change); ledger #19
(the backup_core minor bundle — rides the next *module-touching*
gate, and S6 only touches the module if the tamper-evidence or #17
work packages order it — the bundle then rides ALONG, never instead);
the row-#1 post-release device-QA follow-up (an S2 residual); the
54-advisory fold does NOT extend to unrelated opportunistic bumps
(decision #24: "nothing bumps sooner absent a further owner order").

## 3. Evidence and risk assessment per obligation

Current-state evidence gathered this session (read-only survey). Each
entry: source → components → threat → controls → tests and their
limits → evidence still required → proposed verification → risk →
dependencies. "Candidate concern" marks an observation the S6 review
must JUDGE — it is not a confirmed vulnerability (this packet does
not pre-record findings).

### S6-R1 Helper privileges

- **Source:** roadmap S6; [CODE] `helper/proto-clean-helper` (1,045
  lines), `proto_clean/platforms/{base,linux,macos,windows}.py`,
  `proto_clean/helper_win.py` (515), `proto_clean/vpn/helper.py`.
- **Components:** the privileged helper script (installed at
  `/usr/local/bin/proto-clean-helper`, invoked `sudo -n` with a
  per-USER NOPASSWD sudoers entry — `packaging/linux/makedeb.sh:81-82`
  `$USER ALL=(root) NOPASSWD: /usr/local/bin/proto-clean-helper`,
  chmod 0440); 20 whitelisted verbs dispatched in `main()`
  (`:986-1035`) with argument validation (`valid_iface`/`valid_ip`/
  `valid_port`/`valid_uid`/`valid_proto`/PATH_RE token checks); the
  Windows in-process/UAC twin (`helper_win.py`, the same whitelist
  shape `:389`).
- **Threat:** privilege escalation through the whitelisted surface —
  argument injection into iptables/ip/route commands, path traversal
  in `install-config` (guarded "source path not allowed" `:221/:352`),
  and **candidate concern [CODE `:959-981`]: `split-launch` runs an
  arbitrary absolute-path command as an arbitrary uid/gid, and
  `valid_uid` (`:193-200`) ACCEPTS 0 — so any process running as the
  installing user can invoke the passwordless helper to execute a
  command as root** (the per-user sudoers scope bounds WHO, not
  WHAT). Whether that is an acceptable design tradeoff (the per-app
  split-tunnel feature needs exactly this) or requires a hardening
  (e.g. refusing uid 0, or restricting to the invoking uid) is a
  judgment for the S6 gate with the threat model written down.
- **Controls:** the verb whitelist itself; per-verb validators; the
  darwin refusals (`split-*` fail on macOS); PATH_RE on every
  split-launch token.
- **Tests:** `tests/test_helper_verbs.py` (14 lanes) +
  `test_helper_win_verbs.py` (3) — behavior/validator lanes; no
  privilege-boundary lane pins the split-launch/uid-0 shape; no lane
  proves the sudoers install shape.
- **Evidence required:** the written privilege-boundary analysis
  (every verb × attacker model: the installing user, user-land
  malware as that user, another local user); the split-launch uid-0
  disposition (accept-with-reason or harden + regression lanes); the
  Windows UAC batch path review.
- **Proposed verification:** a per-verb threat table in the threat
  model + new negative tests for any hardening (planted uid-0
  request → refused, if hardened); a lane pinning the sudoers line
  shape in the packaging script (the `0440`, the per-USER scope) so a
  packaging drift toward `ALL=(ALL)` fails a check.
- **Risk if unresolved:** a silent privilege-escalation primitive
  shipped in every Linux/macOS install; HIGH if the uid-0 shape is
  confirmed exploitable by the review's attacker model.
- **Dependencies:** none (inputs to S6-R17 the threat model).

### S6-R2 DNS server surface

- **Source:** roadmap S6; [CODE] `proto_clean/netshield/dns_server.py`
  (338 lines).
- **Components:** the embedded DNS blocker/forwarder — binds
  **loopback only** (127.0.0.1:5353 + [::1]:5353, `:174-178`); the
  privileged helper REDIRECTs port-53 → 5353 with the app's uid
  excluded (`verb_dns_on :673`); DoH upstream
  `https://doh.protonvpn.ch/dns-query` via a hostname-verifying
  HTTPS connection (the `_IPHTTPSConnection` class `:130-137`
  deliberately preserves hostname verification against the literal
  IP); plain-UDP fallback to the in-tunnel resolver 10.2.0.1 / the
  user's custom resolvers.
- **Threat:** reflection/amplification or spoofing through the DNS
  path; a binding widening (0.0.0.0) turning the client into an open
  resolver; UDP-fallback downgrade leaking queries; cache poisoning
  of the NXDOMAIN/0.0.0.0 block answers.
- **Controls:** loopback bind; the uid-exclusion redirect rule; DoH
  hostname verification (test-pinned, see below); BLOCK_TTL/CACHE_TTL
  caps.
- **Tests:** `tests/test_dns_server.py` (5 lanes) incl. an explicit
  DoH-hostname-verification lane (`:101` — "the TLS handshake must
  still verify" against a literal IP). Limits: no lane pins the
  bind-address set (a widening to non-loopback would not fail a
  test); no amplification/reflection analysis exists in writing.
- **Evidence required:** the bind-set pin (a lane asserting the
  listen addresses are loopback-only); the spoof/downgrade analysis
  (what an on-path attacker between the client and 10.2.0.1 can do —
  note the tunnel makes 10.2.0.1 in-tunnel by design).
- **Proposed verification:** new integrity/unit lane pinning
  `("127.0.0.1", "::1")` as the only bind targets; the threat-model
  section documenting the redirect-rule trust chain (helper rule →
  uid exclusion → loopback listener).
- **Risk:** MEDIUM — a bind widening would ship silently today.
- **Dependencies:** S6-R1 (the redirect rule is a helper verb).

### S6-R3 Blocklist download chain

- **Source:** roadmap S6; [CODE]
  `proto_clean/netshield/blocklists.py` (401 lines).
- **Components:** per-source HTTP download via `httpx.Client(
  follow_redirects=True, timeout, proxy=self.proxy)` (`:238-245`);
  uBO-parity `parse_filters`; per-source cache files + meta under a
  cache dir; an OPTIONAL upstream proxy (the Lantern-style fallback,
  `:209-212`); 9 default sources.
- **Threat:** a network attacker (or a hijacked/typo'd source URL)
  feeding the filter engine hostile content — the parsed output is a
  domain SET (strings), so direct code execution is unlikely, but
  (a) a hostile list can UNBLOCK or BLOCK arbitrary domains (the
  filter feeds the DNS blocker — a poisoned list silently disables
  filtering of tracking domains or blocks legitimate ones), (b)
  redirect-following across origins, (c) no integrity anchor exists:
  **no digest, no signature, no pinning — the chain is TLS-only**
  [CODE].
- **Controls:** HTTPS by default; the DomainFilter shape; error
  isolation per source (`_errors`).
- **Tests:** `tests/test_blocklists.py` (15 lanes) — parsing/cache/
  filter behavior with local data; no lane exercises a hostile-
  redirect or content-integrity scenario; no test pins the default
  source URLs.
- **Evidence required:** the trust analysis (what a MITM/hostile
  host can achieve through a poisoned list — bounded to
  block/unblock sets, verified by reading DomainFilter's consumers);
  the integrity-mechanism decision (per-source pinned digests vs
  accepted TLS-only residual, an owner-visible tradeoff); a lane
  pinning the default source set so silent source substitution
  fails a check.
- **Proposed verification:** threat-model section + (if ordered) a
  digest-pinning implementation with tamper negative proofs (a
  planted mismatched digest fails the update); a default-sources
  pin lane either way.
- **Risk:** MEDIUM (integrity of a security filter rides an
  unauthenticated-by-anything-but-TLS chain).
- **Dependencies:** S6-R2 (same subsystem, separate trust question).

### S6-R4 Backup-branch tamper evidence (ledger #8)

- **Source:** ledger #8 (G1-iter2 Architect m6, gate-before S6);
  roadmap S6 entry.
- **Components:** `sandbox/backups` branch (single origin, shares
  fate with the repo); `harness/backups/manifest.json` (append-only
  entries #1…#60 today); `scripts/sandbox_backup.sh` + the ported
  `backup_core` module.
- **Threat:** an attacker with write access to the single remote (or
  a compromised remote) rewrites the backup branch/history silently
  — no independent evidence channel exists to detect the rewrite.
- **Controls today:** append-only manifest discipline (verified at
  every gate since G1); the integrity suite's manifest lanes; git
  history on main. All share the same origin — the #8 finding.
- **Tests:** the six matrices + ported lanes verify behavior, NOT
  cross-remote continuity; no lane exists for either #8 remedy.
- **Evidence required:** the MECHANISM DECISION (owner-visible):
  (a) a second remote (a mirror push target — new infrastructure,
  new secrets handling) vs (b) the manifest entry-count continuity
  check (the recorded count lives OUTSIDE the backed-up branch —
  e.g. a digest/entry-count line carried in the main-repo
  project-state docs or the release notes, so a rewritten backup
  branch that drops entries is detectable by compare) vs (c) an
  accepted-residual with reason. Option (b) is implementable
  repo-side with no new infrastructure [LOC: the manifest tail is
  API-readable today].
- **Proposed verification:** for (b): a continuity check executed at
  each event backup (the recorded count vs the branch tail's seq)
  with a mismatch-fails negative proof; for (a): the mirror-push
  procedure + its guard integration; either way the matrix/pytest
  surface extends.
- **Risk:** LOW likelihood / HIGH impact (silent loss of the
  recovery path).
- **Dependencies:** S6-R5/R6 (same script surface; the #17/#18
  dispositions may touch the same code — bundle the module-touch
  decision, remembering ledger #19 rides along if S6 touches the
  module).

### S6-R5 Backup REPO-operand bind-alias face (ledger #17)

- **Source:** ledger #17 (S8 STAGE-6 RT-M1/Arch-M1, residual-listed,
  cleared/reviewed at S6); the S8 STAGE-6 record's README frozen
  items 7/8.
- **Components:** the TEST-mode containment judges —
  device/inode identity derivation is wired for `$PUSH_URL` only;
  the bash REPO compares are path-spelling compares (`scripts/
  sandbox_backup.sh` + `backup_core`), so a bind-mount alias of the
  production checkout presented as `PC_BACKUP_REPO` in TEST mode
  passes them all.
- **Threat:** a misconfigured or hostile TEST invocation reads the
  production checkout and pushes it (the guard's whole purpose is to
  prevent exactly this).
- **Controls:** the STAGE-6 remediation CORRECTED THE CLAIMS (the
  four false "rides the STAGE-4b recan" sites) and residual-listed
  the faces — the exposure is documented honestly; the PROD path
  remains opt-in-gated.
- **Evidence required:** the S6 judgment: route the REPO operand
  through the module judge seam in TEST mode (one delegation + lanes
  — the ledger's own remedy) or keep residual-listed with an
  accepted reason. Note the remedy is a behavior change for relative
  REPO spellings (the ledger names this).
- **Proposed verification:** if remedied: the bind-alias negative
  proof (a same-inode alias of the production path REFUSES in TEST
  mode) + the relative-spelling regression lanes + the matrices
  re-run; if accepted: the recorded reason in the S6 gate record.
- **Risk:** LOW (requires a deliberately misconfigured invocation)
  but the guard's credibility rides on it.
- **Dependencies:** S6-R4/R6 (one decision surface).

### S6-R6 `PC_SANDBOX_HOME` operand (ledger #18)

- **Source:** ledger #18 (S8 STAGE-6 RT-M2/Arch-M2; the Steward
  ACCEPTED and DEFERRED with recorded reason: read-only,
  secret-scanned before push, local-only push remote, an
  all-three-or-none block would reopen the code surface after the
  parity oracle ran).
- **Components:** the backup's read-only source operand — the secret
  scan, the rsync of `$SANDBOX_HOME/scripts` (INCLUDING UNTRACKED
  files) into the pushed tree, and the state-inventory listing of
  download/skills/scripts FILE NAMES into state.json.
- **Threat:** an untracked secret-bearing file under the sandbox
  home rides into the pushed backup branch (the scan is the only
  barrier — its coverage class is the question); file-name metadata
  disclosure through state.json.
- **Controls:** the secret scan pre-push; the local-only push remote
  in TEST; the standing lesson "session tooling must be secret-free".
- **Evidence required:** the S6 re-review under the security lens:
  the scan's coverage class (what patterns, what file types), the
  untracked-file inclusion decision, and whether a TEST-mode
  containment block (the ledger's one-block remedy) is now warranted
  (the Steward's deferral reason — not reopening the surface mid-
  oracle — expired with S8's closure).
- **Proposed verification:** the scan-coverage analysis + either the
  containment block with its negative proof or the accepted-residual
  reason recorded at the gate.
- **Risk:** MEDIUM (a secrets-leak class into a branch that mirrors
  to GitHub in PROD mode).
- **Dependencies:** S6-R4/R5.

### S6-R7 Bond server exposure — the S3 prerequisite

- **Source:** roadmap S6 ("must gate or accompany S3's packaging
  work — do not promote the attack surface before reviewing it");
  [CODE] `proto_clean/vpn/bondserver.py` (430) + `bondproto.py` +
  `bondnet.py` + `bond.py`; the samizdat alternative upstream
  (`vpn/samizdat*.py`) is the adjacent client-side surface.
- **Components:** the self-hostable rejoin point — `--listen`
  defaults **0.0.0.0:10820** (`:412-413`); `--token` defaults
  **EMPTY = OPEN** (`:414-416`, "no auth when empty"; the log line
  `:381-382` prints "auth OPEN"); handshake auth =
  sha256(token+session_id) compared with `hmac.compare_digest`
  (`bondproto.py:243-250` — constant-time, no plaintext token on the
  wire); member/session timeouts (300 s / 60 s); the packaged
  client side (bond.py) and the S3 one-command self-host goal.
- **Threat:** an OPEN server is an arbitrary-TCP-relay-for-anyone
  (open proxy); even tokened, the protocol is cleartext TCP framing
  (no TLS — the token digest protects auth, not confidentiality;
  session_id entropy and member-id handling matter for hijack);
  resource exhaustion (unbounded sessions pre-timeout); the server
  as a reflector.
- **Controls:** the token-digest handshake; the idle/orphan reapers;
  per-session member grouping.
- **Tests:** `tests/test_bondserver.py` (15 lanes) +
  test_bondproto/bondnet/bond_desktop — protocol/reassembly/
  scheduler behavior incl. auth-failure paths; no lane pins the
  default-listen or the OPEN-default question (packaging concerns,
  not protocol bugs); no hostile-input battery on the frame reader.
- **Evidence required:** the exposure analysis (OPEN default vs
  tokened default for the S3 package — an owner-visible default
  change candidate); the cleartext-transport disposition (accept as
  the bonded-traffic model — the members themselves carry VPN tunnel
  traffic — or mandate TLS for the S3 package); the frame-reader
  hostile battery (malformed lengths, truncation, oversized frames);
  the S6-R18 release criteria written down and judged.
- **Proposed verification:** the threat-model section + hostile
  frame battery (new lanes) + the S3 packaging precondition set
  (token REQUIRED by default in the packaged server, exposure
  guidance in the S3 docs, a refuse-open-default guard if ordered)
  + the negative proofs for any guard.
- **Risk:** HIGH if S3 shipped without this review (the roadmap's
  own warning); MEDIUM as shipped today (self-host is opt-in,
  undocumented beyond the module docstring).
- **Dependencies:** S6-R18; the S3 stage itself (blocked).

### S6-R8 Credential storage at rest

- **Source:** roadmap S6 + G1-iter6 Arch m5; [CODE]
  `proto_clean/credentials.py` (277 lines).
- **Components:** keyring preferred (secret-service/kwallet,
  `_keyring() :23-33`); chmod-0600 JSON fallback
  (`CREDENTIALS_FILE`, `:56-68/:123-124/:217-218` — S_IRUSR|S_IWUSR
  after every write); `_wipe_fallback()` on keyring store
  (`:47/:102/:200`); username/password/TOTP/guest-session keys.
- **Threat:** the fallback file holds the Proton password + TOTP
  secret + guest tokens (access/refresh + the Ed25519 device private
  key) in PLAINTEXT JSON on disk — protected only by the 0600 mode
  against other local users; root/malware-as-user/backup-exfiltration
  read it freely. A TOCTOU/perm race between write and chmod
  (write_text then chmod — a short window at default umask) is a
  candidate concern [CODE `:67-68`].
- **Controls:** keyring preference; the 0600 chmod; the wipe-on-
  keyring-store; "Never logs the secrets themselves" (module
  docstring).
- **Tests:** NO dedicated credential-storage test file exists [LOC:
  ls tests/ — no test_credentials.py]; the only lanes are incidental
  round-trips in `tests/test_login_relay.py:100-162` (store/load/
  clear via monkeypatched paths). No lane pins the 0600 mode, the
  wipe-on-keyring behavior, the merge-preservation of the TOTP key
  on credential update, or the keyring→fallback fallback ORDER.
- **Evidence required:** the at-rest analysis (what EXACTLY lands in
  the file, in which modes, in which flows); the perm-race
  disposition (os.open with mode 0o600, or accept with reason); the
  missing regression lanes (the S6 review judges whether "a test
  exists" anywhere near this surface — it currently does not).
- **Proposed verification:** new lanes (fallback-file mode pin;
  TOTP-preserved-on-password-update round-trip; wipe-on-keyring;
  clear_credentials removes all four keys both stores) + the
  threat-model section; hardening only if the gate orders it.
- **Risk:** MEDIUM-HIGH (single-file plaintext concentration of the
  full account chain on keyring-less boxes — headless/WSL, exactly
  the fallback's target).
- **Dependencies:** S6-R9/R10 (same file).

### S6-R9 TOTP secret storage

- **Source:** roadmap S6 + G1-iter6 Arch m5; [CODE]
  `proto_clean/credentials.py:93-145` (store/load — keyring key
  `proton-totp-secret` or `data["totp_secret"]` in the same
  fallback file) + `proto_clean/totp.py` (RFC 6238, pure stdlib).
- **Threat:** the 2FA secret at rest in the same plaintext JSON
  (compromise = the attacker holds the second factor too);
  `store_totp_secret("")` clears correctly (`:117-120`) — verified
  by reading; empty-string edge (`:98` — falsy → delete, not store-
  empty).
- **Tests:** `tests/test_totp.py` (4 lanes — RFC vector generation,
  otpauth parsing) — the GENERATOR only, zero storage lanes.
- **Evidence required / verification / risk:** same file as S6-R8;
  the storage lanes listed there cover the TOTP key explicitly.
- **Dependencies:** S6-R8/R10.

### S6-R10 Session persistence

- **Source:** roadmap S6 + G1-iter6 Arch m5; [CODE]
  `proto_clean/proton/guest.py:310-345` (`to_storage_dict`/
  `from_storage_dict` — access_token, refresh_token, uid, expiry
  timestamps, scope, the base64 Ed25519 device PRIVATE key) +
  `credentials.py:190-277` (guest-session keyring/fallback storage)
  + `proto_clean/account/browser.py:326/:436`
  (`ctx.storage_state(path=BROWSER_STATE_FILE)` — the Proton
  session's cookies/localStorage written BY PLAYWRIGHT to
  `browser-state.json` [paths.py:57]).
- **Threat:** three persistent session artifacts — the guest token
  pair + device key (keyring-or-0600 via credentials.py), and
  **the browser storage state, whose file Playwright writes with
  DEFAULT permissions (no chmod-0600 visible anywhere in
  browser.py [LOC: grep — zero chmod/os.open calls]) — candidate
  concern: the account-session cookies ride a possibly-0644 file
  while the password rides a 0600 one**; stale-session replay
  (refresh-token rotation semantics).
- **Controls:** keyring preference for the token pair; expiry
  timestamps carried; `clear_guest_session` wipes both stores.
- **Tests:** `test_controller_guest.py` (13) +
  `test_login_relay.py` (12) — flow behavior with stubbed storage;
  no lane pins browser-state file permissions (none exist to pin —
  the gap itself); no lane covers refresh-rotation failure modes.
- **Evidence required:** the empirically observed mode of a written
  browser-state.json (execute Playwright or read its writer);
  the disposition (chmod after save / os.open pre-creation / accept
  with reason); the token-lifetime/rotation analysis.
- **Proposed verification:** a lane pinning the storage-state file
  mode (once the behavior is fixed/pinned) + the threat-model
  section enumerating ALL persistent artifacts with their modes in
  one table (the S6-R8/R9/R10 deliverable).
- **Risk:** MEDIUM (session cookies at 0644 would be readable by
  other local users — a class above even the password file's
  protection).
- **Dependencies:** S6-R8/R9/R11.

### S6-R11 Browser-scrape login relay

- **Source:** roadmap S6 + G1-iter6 Arch m5; [CODE]
  `proto_clean/account/browser.py` (524) + `downloads_page.py`
  (779).
- **Components:** Playwright-bundled Chromium, single BrowserWorker
  thread; hybrid login (cached storage-state → automated form login
  → auto-TOTP (via S6-R9's secret) → visible-window CAPTCHA step);
  hardcoded `https://account.protonvpn.com` endpoints (`:34-35`);
  optional upstream proxy (`:184` — the Lantern fallback); logout
  clears cookies/localStorage (`:507-511`).
- **Threat:** the relay is the trust bridge between the app and the
  account site — a compromised storage-state file = session theft
  (ties to S6-R10); the CAPTCHA visible window is a UI-surface the
  page controls (phishing-in-the-window class — bounded, it only
  opens on the challenge step); credential autofill into a WRONG
  origin (the selectors are page-driven — a redirect/iframe could
  capture them; the URL is hardcoded, follow behavior needs the
  analysis); the downloads-page scraper parsing hostile HTML (the
  config-extraction chain — `downloads_page.py` parses account-page
  DOM/JSON for the WG configs: malformed/hostile content handling
  needs the battery).
- **Controls:** hardcoded HTTPS endpoints; the worker-thread
  isolation; logout clearing state.
- **Tests:** `test_login_relay.py` (12 — event relay, remember-me,
  one-shot flows with a FAKE session object — `AccountSession.
  __new__` construction, no browser involved); the downloads-page
  parser has NO hostile-input test coverage visible [LOC: grep
  tests/ — no test_downloads_page.py].
- **Evidence required:** the relay threat-model section (origins,
  what autofill can reach, the CAPTCHA-window boundary); the hostile
  downloads-page battery (malformed HTML/JSON → clean errors, no
  crashes/injections); the storage-state chain from S6-R10.
- **Proposed verification:** hostile-input lanes for the parser +
  the written analysis; hardening only as ordered.
- **Risk:** MEDIUM (bounded by the hardcoded origin + the local
  trust boundary; the parser gap is the concrete missing evidence).
- **Dependencies:** S6-R9/R10.

### S6-R12 API TLS verification

- **Source:** roadmap S6 + G1-iter6 Arch m5; [CODE]
  `proto_clean/proton/guest.py` (972 — httpx.AsyncClient,
  `:462` default-constructed: **httpx defaults to verify=True**;
  API_BASE `https://api.protonmail.ch` `:54`; NO ssl-context
  override, NO verify=False anywhere [LOC: grep]) +
  `dns_server.py`'s DoH (S6-R2: hostname-verified explicitly).
- **Threat:** a disabled/bypassed certificate verification on any
  API path (MITM of the auth/cert chain = account + tunnel
  compromise); a future edit silently flipping it (the regression
  class).
- **Controls:** default-secure construction (verify on by default);
  the DoH hostname-verification class with its lane.
- **Tests:** `test_guest.py` (17 lanes) — request/response shapes
  via a stub transport; **no lane pins verification-ON for the
  client construction** (nothing would fail if a verify=False were
  introduced).
- **Evidence required:** the per-endpoint TLS inventory (every
  httpx/urllib/socket egress in the package with its verification
  state — grep-executable); the pin lane(s) so a verify-disable
  fails CI.
- **Proposed verification:** a lane asserting the client factory
  builds with verification enabled (and the inventory table in the
  threat model covering blocklists' httpx too — S6-R3).
- **Risk:** LOW today (defaults are secure) / silent-regression
  MEDIUM without the pin.
- **Dependencies:** S6-R3 (the httpx inventory).

### S6-R13/S6-R14 Dependency-bump fold (decision #24 D2)

Covered in §4 (the current inventory) — the triage (R13) and the
landing/verification (R14) split per the decision's own language.
Key structural fact discovered this session: **all 54 open alerts
are ONE package (Pillow) on ONE manifest (the Windows legacy
requirements)**, and the offered fix (PR #3 → Pillow 13.0.0,
requires_python >=3.11) **cannot install on the Python-3.8 legacy
legs** — the fold collides with S7 (legacy sunset) unless triage,
a manifest change, or an owner re-scope resolves it (§7 Q1-Q3).

### S6-R15 zxing-cpp cap re-examination (ledger #20)

- **Source:** ledger #20 (S2 results gate, Arch-F2); [CODE]
  `requirements.txt:8` / `pyproject.toml:20` — `zxing-cpp>=2.1,<3.2`
  (the Exec-21 Option-A remediation, commit `9b9b9ad`).
- **Obligation:** re-examine at S6 — verify 3.2.x cp310 manylinux
  wheel availability + the upstream #1205 regression-class status;
  lift or re-pin with EXECUTED evidence (the resolution-matrix
  procedure — the 20A investigation shape); consider making the
  20A-class procedure repo-resident. The lift condition (Exec-21
  §10.3): a stable regression-free 3.2.x (>=3.2.2) ships AND the
  Linux onedir no longer needs cp310 wheels.
- **Evidence required (at S6 execution):** a fresh PyPI query
  (wheel availability per cp tag), the upstream issue status, the
  resolution matrix re-run, the QR interop + functional battery on
  the candidate version.
- **Proposed verification:** the executed matrix (the same shape as
  Exec-21's: version × resolver result × wheel/sdist × test
  battery), recorded in the S6 session log; the repo-resident
  procedure decision.
- **Risk:** LOW (a pin, not an exposure) — the obligation is
  process hygiene.
- **Dependencies:** S6-R13/R14 (the same dependency-review session
  executes both).

### S6-R16 Backup port residual review (ledger #9's S6 component)

- **Source:** ledger #9's "review: S6 (security review)" + the
  frozen residual-threat list (backups README) that decision #18
  mandated and the STAGE-6 gate re-affirmed.
- **Obligation:** the port's KNOWN frozen residual threats (the
  README list) get their named security review — not new code, the
  judgment that each frozen residual is still acceptable under the
  security lens, or gets a remedy ordered.
- **Evidence required:** the README frozen-list walk (each item →
  accept-with-reason or order-a-fix); cross-references S6-R4/R5/R6
  (three of the biggest residuals have their own rows).
- **Dependencies:** S6-R4/R5/R6.

### S6-R17 The threat-model deliverable

- **Source:** the stage title itself; no threat-model document
  exists in the repo [LOC].
- **Shape (proposed):** a `s6-threat-model` document under
  `harness/process/` (created at S6 execution, not before) —
  assets (account credentials/tokens/keys, VPN configs, the
  credential/browser-state files, the backup branch, the helper's
  root), actors (the installing user, user-land malware as that
  user, other local users, a network attacker on-path/off-path, a
  hostile upstream/dependency, a compromised remote), surfaces
  (S6-R1…R16 each mapped), trust boundaries (user↔root via the
  helper; client↔API via TLS; client↔upstream DNS; app↔backup
  branch; relay↔account site), and the per-surface verdict table
  (accepted / hardened / owner-decision-required). The model is the
  judgeable artifact the S6 gate reviews; this packet's §3 is its
  evidence base.
- **Dependencies:** consumes all rows; produced in WP0 and updated
  per work package.

### S6-R18 S3 dependency-release criteria (proposed — the S6 gate judges)

The roadmap: bond server exposure "must gate or accompany S3's
packaging work". Proposed judgeable criteria (each independently
checkable; the gate may amend):

1. The bond server's packaged/documented default REQUIRES a token
   (no OPEN default in anything S3 ships) — or an explicit owner
   acceptance of OPEN is recorded.
2. The hostile frame battery (S6-R7) lands green with the
   malformed/truncation/oversized classes named.
3. The exposure guidance (what the server relays, what a token
   protects, what it does not — cleartext framing) is written into
   the S3 deliverable's docs skeleton BEFORE S3 starts.
4. The member/session resource bounds (timeouts, frame caps as
   ordered) are pinned by tests.
5. The S6 gate record DECLARES the S3 block released (or
   accompanied — the "gate or accompany" option the owner picks).

## 4. Dependency vulnerability inventory (API-verified 2026-12-07)

[API] `GET /repos/…/dependabot/alerts?state=open` at `bd91c59`:

- **54 open alerts — 4 critical / 34 high / 16 medium — ALL Pillow
  (54 distinct GHSA advisories), ALL on the single manifest
  `packaging/windows/requirements-legacy.txt` (scope: runtime).**
  Alert set created 2026-11-26 (the oldest 2026-11-26T10:29:23Z, the
  newest 10:29:40Z) — the counts are IDENTICAL to decision #24's
  2026-11-29 snapshot: no new advisories, none resolved, since.
- First-patched ladder across the 54: Pillow 12.1.1 (1 advisory),
  12.2.0 (4), 12.3.0 (15), 13.0.0 (34) — 13.0.0 covers every
  remaining one.
- **Python compatibility [API PyPI]:** Pillow 12.x requires
  Python >=3.10; 13.0.0 requires >=3.11; the current pin 10.4.0
  requires >=3.8. **Every patched version excludes Python 3.8** —
  and the legacy manifest serves exactly the Python-3.8 legs (CI:
  "Test legacy (Python 3.8, PySide2-Qt5)" / "(Python 3.8,
  PySide6-6.2)"; the Windows 7+ packaging).
- **Dependabot PRs [API]:** exactly ONE open — **PR #3** "Chore
  (deps): Bump pillow from 10.4.0 to 13.0.0 in /packaging/windows"
  (head `24cfc1f`, branch `dependabot/pip/packaging/windows/
  pip-bbf36862e1`, diff = the single manifest line). As offered it
  is **unmergeable for its own target leg** (13.0.0 will not
  resolve on Python 3.8) — a fact the triage must record; no other
  dependabot branches exist [LOC: ls-remote].
- **Pillow's attack surface HERE [CODE]:** `from PIL import Image`
  appears in exactly ONE module — `proto_clean/vpn/protocols/
  importers.py:222/:246` (QR-code import: decode a user-SELECTED
  image file / a screen capture; import-guarded — ImportError →
  ProtocolError "needs Pillow", so the feature degrades gracefully
  without the package). The advisory classes are image-decoder
  memory-safety bugs — reachable here only through a hostile QR
  image the user deliberately imports (a real but BOUNDED,
  user-mediated path), not through any remote/unattended flow.
- **The main line is not alert-carrying:** `requirements.txt:10`
  `pillow>=10.0` (floating floor) — a fresh resolve takes a patched
  13.x on modern Pythons; the 54 alerts fire only on the legacy
  pin. (No lockfile exists for either manifest.)
- **Direct vs transitive:** Pillow is a DIRECT runtime dependency in
  both manifests; no other package carries an open alert.
- **Triage conclusions available to S6 (the gate judges; the owner
  decides the strategy — §7):** (a) every advisory maps to one
  remediation ladder on one package; (b) the legacy leg cannot take
  ANY patched Pillow while staying on Python 3.8; (c) candidate
  paths — (i) drop pillow from the legacy manifest (the feature is
  import-guarded; the legacy leg loses QR-image import only), (ii)
  accept-and-dismiss with the bounded-exposure rationale pending
  S7's sunset decision, (iii) land PR #3-equivalent AND move the
  legacy legs to a newer Python (an S7-scope change), (iv) any
  owner-directed alternative. Each needs its compat/regression
  story written (the CI legs prove install+suite; the QR interop
  battery proves the feature on the main line).

## 5. Proposed S6 execution plan (for the owner to authorize; the pre-gate judges it)

Skeleton per the execution-plan template; the full per-stage detail
lands as a `s6-execution-plan` document under `harness/process/`
(created at S6 execution) AFTER the pre-gate amends this packet
(the S2 pattern: packet → pre-gate → the amended plan → execution
→ results gate).

```
PLAN: S6 security/threat-model review
STAGE 0 (WP0): the threat-model document skeleton + the
      egress/permission inventories (grep-executable tables)
STAGE 1 (WP1): helper privilege audit + the split-launch/uid-0
      disposition (+ hardening lanes if ordered)
STAGE 2 (WP2): DNS bind-set pin + blocklist trust analysis
      (+ integrity mechanism if ordered)
STAGE 3 (WP3): account/auth chain — the at-rest artifact/mode
      table, the storage-state permission disposition, the TLS
      inventory + pin lanes, the hostile downloads-page battery
STAGE 4 (WP4): backup surface — the #8 mechanism decision +
      implementation, the #17/#18 dispositions, the #9 frozen-list
      review, the #20 cap re-examination (with the dependency
      session)
STAGE 5 (WP5): bond server exposure — hostile frame battery +
      the S3 release-criteria judgment
STAGE 6 (WP6): dependency fold — the executed triage record +
      the owner-selected bump strategy + verification
STAGE 7: the S6 results gate (per adversarial-consensus.md)
FINAL STAGE: event backup per the standing trigger rules
```

**Acceptance criteria (judgeable; per work package):**

- WP0: the threat model exists with every §3 surface mapped to a
  verdict-or-owner-question; the inventories are reproducible by
  the documented grep/API commands (a reviewer re-executes them).
- WP1: every helper verb has a written attacker-model disposition;
  split-launch uid-0 is either refused by code + a negative proof
  (planted uid-0 request FAILS) or accepted with the recorded
  reason; the sudoers-line pin lane exists.
- WP2: the bind-set lane exists (loopback-only assertion with a
  planted-widening negative proof); the blocklist trust verdict is
  recorded with either the integrity mechanism + its tamper
  negative proof or the accepted reason; the default-source pin
  lane exists.
- WP3: the artifact/mode table covers every persistent secret
  (credentials.json keys, browser-state.json, keyring entries) with
  each mode EMPIRICALLY observed (not asserted); the storage-state
  mode is either 0600-by-construction + lane, or accepted with
  reason; the TLS inventory covers every egress with a
  verification-ON pin lane; the downloads-page hostile battery
  lands (malformed/truncated/hostile inputs → clean errors).
- WP4: the #8 mechanism is implemented or explicitly declined with
  reason at the gate; if implemented, the continuity negative proof
  (a dropped-entry manifest FAILS the check) exists; #17/#18 each
  get remedy-with-proof or accepted-reason; the #9 frozen list is
  walked item-by-item; the #20 re-examination carries the executed
  resolution matrix (fresh PyPI wheel query + upstream status +
  the battery on the candidate) with lift-or-re-pin decided by
  evidence.
- WP5: the hostile frame battery lands green; the S6-R18 criteria
  are each judged PASS/FAIL/NOT-APPLICABLE with evidence.
- WP6: the triage record maps all 54 advisories (ladder, CVE/GHSA,
  applicability verdict, the bounded-exposure analysis); the chosen
  strategy is executed (manifest change / dismissal / bump) with
  the CI legs + the QR interop battery green on the result; every
  dismissed advisory carries its recorded rationale.
- STAGE 7: the adversarial results gate per
  `process/adversarial-consensus.md` (three roles, 2-iteration
  cap, the record machinery) — the gate judges THIS plan's criteria
  plus everything the work packages surface.
- Cross-cutting: the full suite + integrity + six matrices green
  at every stage boundary (the standing choreography); every
  hardening commit carries its negative proof; no criterion in
  this packet is weakened without an explicit owner decision.

**Escalation/consensus requirements:** the S6 pre-gate (owner-
authorized, on this packet + the resulting plan) before work
starts; the results gate before S6 closes; cap-exhaustions
escalate per the owner-side rule; the §7 questions go to the owner
BEFORE the work packages that need them (WP4/WP6 block on Q1-Q3;
WP5's default-token question blocks the S3 release criteria).

## 6. Evidence artifacts and preservation

- This packet: `harness/process/s6-readiness-packet.md` (repo-
  resident, committed to main — the s2-pregate-packet precedent).
- The dependency inventory snapshot: carried in §4 (the API facts
  re-verified at execution time — decision #24's counts matched
  exactly, but S6 re-queries rather than trusting this packet).
- Planning-only session: NO production backup (no event-backup
  trigger fires for a planning commit — the runbook triggers are
  release publication and gate closures; the standing chain stays
  intact). The commit lands on main and rides the NEXT event
  backup's manifest entry.
- Sandbox-recycle resilience: everything durable is the committed
  packet itself; the volatile-survey facts (file:line references)
  are pinned to `bd91c59` in the evidence tags so a later re-run
  can diff against drift.

## 7. Open questions requiring owner input (blocking, in order)

1. **The Pillow/legacy-leg strategy (blocks WP6, interacts with
   S7):** the 54 advisories are unpatchable-on-Python-3.8 as a
   class. Options (§4): drop pillow from the legacy manifest
   (loses QR-image import on the legacy Windows build only);
   accept-and-dismiss with the bounded-exposure rationale pending
   S7; bump + move the legacy legs to a newer Python (S7-scope);
   or an owner-directed alternative. PR #3 as offered cannot merge
   for its own leg — close it, or leave it open as the eventual
   S7 vehicle?
2. **The #8 tamper-evidence mechanism (blocks WP4):** second
   remote (new infrastructure + secrets) vs the repo-side
   entry-count/digest continuity check vs accepted-residual. The
   packet's analysis favors (b) as implementable repo-side, but
   the choice is the owner's (it sets the recovery-path trust
   model).
3. **The bond-server packaged default (blocks the S3 release
   criteria):** token REQUIRED by default in the S3 package (the
   packet's recommendation, matching the roadmap's do-not-promote
   warning), or an owner-accepted OPEN default with disclosure?
4. **S6 sequencing vs S5:** the roadmap lists S5 before S6 with no
   dependency between them; S3 (blocked by S6) is the only
   ordering constraint. Does the owner want S6 next (this packet
   assumes readiness, not ordering), or S5 first?
5. **The 20A-class resolution-matrix procedure (non-blocking):**
   make it repo-resident as part of WP4/#20, or keep it
   session-log prose?

## 8. Confirmation of scope restrictions honored (this session)

Planning-only: no code, test, workflow, dependency, release, or
backup-manifest change; no S3 work; no Dependabot PR merged or
modified (PR #3 left exactly as found); no S2/S3/S6 glyph touched;
no adversarial gate started (none is authorized for this session);
no pre-recorded outcome. The only repository change is this packet
(+ the PM §4 activity rotation riding the commit, the standing
disclosed class).
