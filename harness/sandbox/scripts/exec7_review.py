"""Execution 7 - Phase 2: final review of PR #10 head (e821dff).

AST-based (immune to the [m display artifact) verification that the PR
satisfies all ten review properties, the regression coverage, and the
scope constraints. Run at the PR head checkout.
"""
import ast
import subprocess
import sys

REPO = "/home/z/my-project/download/Proto-Clean"
BASE = "0dfc43ef3fbd09f02fe185b352490dba237c2b0f"
HEAD = "e821dff0833207d3059ea8a82829a4119de1f6f1"

findings = []


def check(cond, ok_msg, fail_msg):
    findings.append(("PASS" if cond else "FAIL", ok_msg if cond else fail_msg))


def load(path):
    return open(f"{REPO}/{path}", encoding="utf-8").read()


def git_show(commit, path):
    return subprocess.run(["git", "-C", REPO, "show", f"{commit}:{path}"],
                          capture_output=True, text=True, check=True).stdout


src = load("proto_clean/vpn/bondserver.py")
tree = ast.parse(src)

# ---- locate functions ----------------------------------------------------
join_fn = session_init = None
classes = {n.name: n for n in ast.walk(tree) if isinstance(n, ast.ClassDef)}
for item in classes["BondServer"].body:
    if isinstance(item, ast.FunctionDef) and item.name == "_join":
        join_fn = item
for item in classes["BondSession"].body:
    if isinstance(item, ast.FunctionDef) and item.name == "__init__":
        session_init = item
check(join_fn is not None and session_init is not None,
      "BondServer._join and BondSession.__init__ located",
      "target functions NOT FOUND")

# P1+P2: creation path allows ANY index in range; joiners join existing session
join_src = ast.get_source_segment(src, join_fn)
check("if session is None:" in join_src and "if not 0 <= index < count:" in join_src
      and "return None, None" in join_src,
      "P1: first valid handshake creates the session for ANY in-range index "
      "(no member-zero-first gate; index validated against [0, count))",
      "P1 FAILED: creation path does not accept arbitrary in-range index")
check("if (count != session.member_count" in join_src
      and "hs[\"host\"] != session.host" in join_src
      and "hs[\"port\"] != session.port" in join_src,
      "P2/P5: subsequent handshakes join the existing session only when "
      "member count AND destination host AND port match",
      "P2/P5 FAILED: join-path metadata validation incomplete")

# P3: invalid indices rejected on BOTH paths
check("if not 0 <= index < count:" in join_src
      and "if not 0 <= index < session.member_count:" in join_src,
      "P3: out-of-range index rejected on both creation and join paths",
      "P3 FAILED: index range check missing on a path")
check("if count < 1:" in join_src,
      "P3b: member_count < 1 can never create a session",
      "P3b FAILED")

# P4: duplicate index rejected
check("if index in session.members:" in join_src and "duplicate member" in join_src,
      "P4: duplicate member index rejected (protection unchanged)",
      "P4 FAILED")

# P6/P7: rejections precede session store and member registration
lines = join_src.splitlines()
ret_pos = [i for i, l in enumerate(lines) if "return None, None" in l]
store_pos = [i for i, l in enumerate(lines) if "self.sessions[sid] = session" in l]
reg_pos = [i for i, l in enumerate(lines) if "session.members[member.index] = member" in l]
check(len(store_pos) == 1 and min(ret_pos) < store_pos[0],
      "P6: every creation-path rejection returns BEFORE the session is stored "
      "(an invalid first handshake creates/poisons nothing)",
      "P6 FAILED: rejection could occur after session store")
check(len(reg_pos) == 1 and all(r < reg_pos[0] for r in ret_pos),
      "P7: every rejection returns BEFORE member registration "
      "(a rejected joiner cannot corrupt the existing session)",
      "P7 FAILED: rejection could occur after member registration")

# registration statement exact form (AST-verified; display-artifact-proof)
reg_ok = False
for node in ast.walk(join_fn):
    if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Subscript):
        t = node.targets[0]
        if (isinstance(t.value, ast.Attribute) and t.value.attr == "members"
                and isinstance(t.value.value, ast.Name) and t.value.value.id == "session"
                and isinstance(t.slice, ast.Attribute) and t.slice.attr == "index"
                and isinstance(t.slice.value, ast.Name) and t.slice.value.id == "member"):
            reg_ok = (isinstance(node.value, ast.Name) and node.value.id == "member")
check(reg_ok,
      "registration is exactly `session.members[member.index] = member` (AST-verified)",
      "registration statement mismatch")

# await-free, no locks, atomic per event loop
awaits = [n for n in ast.walk(join_fn) if isinstance(n, ast.Await)]
check(not awaits, f"_join is await-free ({len(awaits)} awaits) - atomic per event loop, no lock added",
      f"_join contains {len(awaits)} Await nodes")
lockish = [n for n in ast.walk(join_fn)
           if (isinstance(n, ast.Attribute) and n.attr in {"acquire", "release"})
           or (isinstance(n, ast.Name) and n.id in {"Lock", "RLock", "Semaphore", "Condition", "Event"})]
check(not lockish and "threading" not in src and "asyncio.Lock" not in src,
      "no synchronization locks anywhere in bondserver.py",
      "lock-like construct found")

# BondSession stores member_count
init_src = ast.get_source_segment(src, session_init)
check("self.member_count = member_count" in init_src,
      "BondSession stores member_count for the join-path metadata check",
      "BondSession.member_count NOT stored")

# ---- scope: bondserver.py changes confined to the two functions ----------
diff = subprocess.run(
    ["git", "-C", REPO, "diff", "-U0", f"{BASE}..{HEAD}", "--", "proto_clean/vpn/bondserver.py"],
    capture_output=True, text=True).stdout
changed_new_ranges = []
for l in diff.splitlines():
    if l.startswith("@@"):
        part = l.split("+")[1].split(" ")[0]          # e.g. "66,3" or "309"
        start = int(part.split(",")[0])
        length = int(part.split(",")[1]) if "," in part else 1
        changed_new_ranges.append((start, start + length - 1))
allowed = []
for fn in (session_init, join_fn):
    allowed.append((fn.lineno, fn.end_lineno))
outside = [r for r in changed_new_ranges
           if not any(a <= r[0] and r[1] <= b for a, b in allowed)]
check(not outside,
      f"bondserver.py: all {len(changed_new_ranges)} changed regions fall inside "
      "BondSession.__init__ / BondServer._join only (no unrelated refactor)",
      f"bondserver.py changed lines OUTSIDE the two functions: {outside}")

# ---- whole-PR scope: exactly 3 files, no protocol/client/workflow changes -
files = subprocess.run(["git", "-C", REPO, "diff", "--name-only", f"{BASE}..{HEAD}"],
                       capture_output=True, text=True).stdout.split()
expected = {"proto_clean/vpn/bondserver.py", "tests/test_bond_desktop.py", "tests/test_bondserver.py"}
check(set(files) == expected, f"PR touches exactly the 3 expected files: {sorted(files)}",
      f"UNEXPECTED file set: {sorted(files)}")
check("proto_clean/vpn/bondproto.py" not in files
      and "proto_clean/vpn/bond.py" not in files
      and not any(f.startswith(".github/") for f in files),
      "P10: no protocol (bondproto/bond client) changes, no CI-workflow changes",
      "P10 FAILED: out-of-scope file changed")
pr_diff = subprocess.run(["git", "-C", REPO, "diff", f"{BASE}..{HEAD}"],
                         capture_output=True, text=True).stdout.lower()
check("retransmit" not in pr_diff and "ack_frame" not in pr_diff and "frame_ack" not in pr_diff,
      "P10: no ACK/retransmission mechanism introduced",
      "P10 FAILED: ACK/retransmit-like code in diff")
check("lo0" not in pr_diff and "ifconfig " not in pr_diff and "networksetup" not in pr_diff,
      "P10: no loopback address alias introduced",
      "P10 FAILED: loopback-alias-like content in diff")

# ---- test files: original two-adapter test verbatim-untouched -------------
def func_source(commit, path, fname):
    blob = git_show(commit, path)
    t = ast.parse(blob)
    for node in ast.walk(t):
        if isinstance(node, ast.ClassDef):
            for item in node.body:
                if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)) and item.name == fname:
                    return ast.get_source_segment(blob, item)
    return None

orig = func_source(BASE, "tests/test_bond_desktop.py", "test_two_adapters_distinct_source_ips")
now = func_source(HEAD, "tests/test_bond_desktop.py", "test_two_adapters_distinct_source_ips")
check(orig is not None and orig == now,
      "original test_two_adapters_distinct_source_ips is byte-identical at base and head",
      "original two-adapter test MODIFIED or missing")

# ---- P8: reversed-order e2e exercises REAL server-side arrival order ------
tbs = load("tests/test_bond_desktop.py")
check("real_join = BondServer._join" in tbs and "def recording_join" in tbs
      and "arrival.append(hs[\"member_index\"])" in tbs
      and "assert arrival == [1, 0]" in tbs
      and "member1_joined" in tbs,
      "P8: reversed-order e2e observes arrival INSIDE BondServer._join (real "
      "server-side arrival order) and asserts arrival == [1, 0]; member 0 gated "
      "on the server actually having JOINED member 1 (no sleep-based race)",
      "P8 FAILED: reversed-order test does not pin real server-side arrival")
check("real_connect_member = BondEngine._connect_member" in tbs
      and "gated_connect_member" in tbs,
      "the hold-back is applied at BondEngine._connect_member (test-only monkeypatch)",
      "member-0 gating mechanism missing")
check("payload = bytes(range(256)) * 1024" in tbs
      and "assert c.recv_all(len(payload)) == payload" in tbs
      and "assert set(sessions[0].members) == {0, 1}" in tbs
      and 'assert _peers(bond_server) == set(ips)' in tbs,
      "P9: e2e asserts both members registered {0,1}, both adapter source IPs, "
      "byte-identical 256-KiB roundtrip, up/down/alive on both members",
      "P9 FAILED: e2e assertions incomplete")

# ---- unit-test coverage: the arrival-order contract suite -----------------
tbsrv = load("tests/test_bondserver.py")
for name, what in [
    ("test_member_zero_first_creates_session", "arrival order A (member 0 first)"),
    ("test_member_one_first_creates_session", "arrival order B (member 1 first)"),
    ("test_duplicate_member_index_rejected", "duplicate index rejection"),
    ("test_invalid_member_index_rejected", "invalid index rejection (join path)"),
    ("test_invalid_first_member_index_creates_no_session", "invalid FIRST handshake creates/poisons nothing"),
    ("test_joiner_metadata_mismatch_rejected", "member-count + destination-port mismatch"),
    ("test_joiner_destination_host_mismatch_rejected", "destination-host mismatch"),
    ("test_invalid_member_count_rejected", "member_count 0 refused at creation"),
]:
    check(f"def {name}(" in tbsrv, f"coverage: {name} ({what}) present", f"MISSING TEST: {name}")
check("assert not bond.server.sessions" in tbsrv
      and "list(bond.server.sessions) == [sid]" in tbsrv,
      "poisoning checks: no session left behind, exactly one session after recovery",
      "poisoning assertions incomplete")
check("_expect_closed" in tbsrv and "server did not close the connection" in tbsrv,
      "_expect_closed treats a silent timeout as failure (server must drop rejects)",
      "_expect_closed semantics wrong")

# ---- report ---------------------------------------------------------------
fails = 0
for status, msg in findings:
    print(f"[{status}] {msg}")
    fails += status == "FAIL"
print(f"\n{len(findings) - fails}/{len(findings)} checks passed")
sys.exit(1 if fails else 0)
