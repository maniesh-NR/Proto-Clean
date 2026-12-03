# Session Log — 2026-12-03: PR #10 bond arrival-order fix — final review, merge, and record synchronization

Execution 7 (owner directive). Predecessors: Execution 4 (implementation
+ tests + triple macOS validation on the PR head), Executions 5/6
(final review begun, merge not reached). This session completed the
authorized merge and synchronized the project records.

## Phase 1 — live state (fetched fresh before acting)

- `origin/main`: `0dfc43ef` (unchanged from the verified baseline).
- PR #10: OPEN, `merged: false`, `mergeable_state: clean`, head
  `e821dff0833207d3059ea8a82829a4119de1f6f1`, base `0dfc43ef`, 2
  commits ahead / 0 behind, exactly the three expected files
  (`proto_clean/vpn/bondserver.py`, `tests/test_bond_desktop.py`,
  `tests/test_bondserver.py`; +368/−21).
- Branch protection: NONE (API 404, `protected: false`); zero required
  reviews (the repo's established convention — PRs #4–#11 merged the
  same way); no merge queue.
- PR CI on the unchanged head: runs 47065015819 (pull_request),
  47066126281 + 47066889928 (workflow_dispatch) — each 7/7 jobs
  success (21/21 check-runs on the head). Per-leg pytest counts
  (job-log verified): ubuntu 3.12 / macOS 3.12 / 3.8-PySide2 /
  3.8-PySide6 all **785 passed, 1 skipped**; windows **628 passed,
  158 skipped**. Three macOS executions at 785+1 on the same head —
  the required repeated-macOS validation.

## Phase 2 — why Executions 5/6 did not merge

No repository blocker existed. Execution 5's review script had two
authoring bugs (a wrong AST subscript pattern and hunk-counting
instead of changed-line→function mapping; one false-positive keyword
scan on `pack_frame`), and both sessions ended (context exhausted)
before the merge action was reached. This session re-ran the corrected
AST-based review at the PR head: 31/31 properties PASS (P1 arrival-
order-independent creation; P2/P5 join-path member_count + host:port
match; P3 index range on both paths; P3b count<1 refusal; P4 duplicate
index; P6 rejections precede session store — an invalid FIRST
handshake creates/poisons nothing; P7 rejections precede member
registration — a rejected joiner cannot corrupt the session; the
registration statement AST-verified as `session.members[member.index]
= member` (immune to the [m display artifact); `_join` await-free, no
locks; bondserver.py changes confined to `BondSession.__init__` +
`BondServer._join`; exactly 3 files; no bondproto/bond client/CI
workflow changes; no ACK/retransmit (word-boundary scan, zero added
identifiers); no loopback alias; `test_two_adapters_distinct_source_ips`
byte-identical to the merge-base version; the reversed-arrival e2e
pins real server-side arrival == [1,0] with member 0 gated on the
server having actually JOINED member 1 (no sleep-based race)).

## Phase 3 — the merge

Merged via GitHub normal merge commit (the repo's established
strategy — PRs #4–#11 precedent), title
`Merge PR #10: Fix out-of-order bond member handshake acceptance
(the macOS CI race)`, with `expectedHeadSha` guard `e821dff`.

- Merge commit: **`3e1bde27e64b7923e635fe990f986dc80148b4fe`**
  (committer GitHub; parents `0dfc43ef` + `e821dff` — true merge,
  not a synthetic test-merge SHA).
- PR #10 after: `state=closed`, `merged=true`,
  `merged_at=2026-12-03T09:46:06Z`, merged_by maniesh-NR.
- Ancestry: both parents are ancestors of main; main HEAD = the merge
  commit. Files changed vs first parent: exactly the three expected.
- All three file blobs on main are IDENTICAL to the PR head blobs.

## Phase 4 — post-merge CI

Run **47079311252** (event=push, branch=main, head `3e1bde2`),
completed **success** — 7/7 jobs: Test ubuntu 3.12, Test windows 3.12,
Test macOS 3.12 (pytest: 785 passed, 1 skipped), Test legacy 3.8
PySide2-Qt5, Test legacy 3.8 PySide6-6.2, Android compile check,
Build wheel — every job `success`.

## Phase 5 — local verification + record synchronization

Local full suite at the merge commit (local-branch main checkout):
**777 passed, 9 skipped, 0 failed** (130 s) — exactly the 769+9
Stage-6-closure baseline + the eight net PR #10 regression lanes; the
+8 arithmetic matches the CI observation (777→785 per POSIX leg,
620→628 windows).

Records updated (docs-only, one commit):

- `harness/memory/00-project-state.md` — new top "Last updated" block
  (the merge, the fix, the CI evidence, the baseline move, the
  no-blocker finding for Executions 5/6, the no-release boundary);
  the old S8 STAGE-6 header demoted to a dated block with an
  append-only postscript replacing its stale "PR #10 OPEN" note;
  the canonical "Test baseline" bullet refreshed to 777+9.
- `harness/memory/02-lessons.md` — the canonical Baseline line
  refreshed to 777+9 with the PR #10 derivation and CI figures.
- `harness/process/adversarial-consensus.md` — the canonical
  "current test baseline" line refreshed (777+9 local; 785 per POSIX
  leg with the four run IDs; the Stage-5 figures kept as historical).
- `harness/roadmap.md` — under S2 (☐ unchanged, no glyph changes):
  a "landed toward this scope, not a stage flip" note for PR #10;
  the release-watch item retained (the byte-blob runner-variance
  class is separate from the fixed server-side race); S2's pre-gate
  still marked not-run.
- `PROJECT_MEMORY.md` — new playbook [x] bullet for the merge; the
  section-3 Full-suite contract refreshed to 777+9 at `3e1bde2`;
  the CI-green-on-main line's latest confirmed run updated to
  47079311252; the Recent Progress auto section refreshed via
  `update_memory.py` (one-commit lag by design).

Preserved untouched: S8 Stage-5/Stage-6 records and their consensus
log; S25/S26; decisions #1–#29; the deferred-findings ledger; the
backup harness, matrices, and README; all session logs; the CI
workflow; the release history. The full suite was re-run locally
AFTER the doc edits (still 777+9 green) so the committed doc claims
are verified against the committed tree.

## Phase 6 — release boundary

NO release, NO tag, NO version change. Latest release remains v0.6.2.
The bonding fix rides the S2/v0.6.3 scope; S2's adversarial pre-gate
has not run (roadmap: "required before work starts — none has run
yet"). Nothing in the release runbook authorizes a release from a
merge alone.

## Environment notes (for the next session)

- The `[m` display artifact swallowed inside `session.members[…]`
  output renders again this session — the AST review remains the
  reliable method (the artifact appears in tool ECHO, not in files).
- The entrypoint lanes require the source checkout on local-branch
  main: the suite ran 777+9 green on the main checkout at `3e1bde2`
  (no env failures).
- `update_memory.py` refresh works from repo root without the
  post-commit hook (hook absent in this clone — local-only by design).

FINAL DISPOSITION: COMPLETE — merged, post-merge CI verified 7/7,
records synchronized, no release (by policy).
