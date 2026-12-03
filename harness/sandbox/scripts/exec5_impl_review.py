"""Execution 5 - Section 2: final implementation review of PR #10 head (e821dff).

AST-based (immune to the [m display artifact) verification that
proto_clean/vpn/bondserver.py at the PR head satisfies the ten review
criteria, plus a targeted diff check that the original two-adapter
regression test is untouched.
"""
import ast
import subprocess
import sys

REPO = "/home/z/my-project/download/Proto-Clean"
PATH = "proto_clean/vpn/bondserver.py"

src = open(f"{REPO}/{PATH}", encoding="utf-8").read()
tree = ast.parse(src)

findings = []


def check(cond, ok_msg, fail_msg):
    findings.append(("PASS" if cond else "FAIL", ok_msg if cond else fail_msg))


# ---- locate BondSession.__init__ and BondServer._join -------------------
join_fn = None
session_init = None
for node in ast.walk(tree):
    if isinstance(node, ast.ClassDef):
        for item in node.body:
            if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                if node.name == "BondServer" and item.name == "_join":
                    join_fn = item
                if node.name == "BondSession" and item.name == "__init__":
                    session_init = item

check(join_fn is not None, "_join located", "_join NOT FOUND")
check(session_init is not None, "BondSession.__init__ located", "BondSession.__init__ NOT FOUND")

# ---- _join: await-free (no awaits anywhere inside) ----------------------
awaits = [n for n in ast.walk(join_fn) if isinstance(n, ast.Await)]
check(not awaits, f"_join is await-free ({len(awaits)} awaits)", f"_join contains {len(awaits)} Await nodes")

# ---- _join: no locks / no synchronization primitives --------------------
lock_names = {"Lock", "RLock", "Semaphore", "Condition", "Event", "acquire", "release"}
has_lock = any(
    (isinstance(n, ast.Attribute) and n.attr in lock_names)
    or (isinstance(n, ast.Name) and n.id in lock_names)
    for n in ast.walk(join_fn)
)
check(not has_lock, "_join contains no lock/synchronization calls", "_join uses a lock/synchronization primitive")

# ---- _join: no member-zero-first requirement ----------------------------
# The old code rejected hs["member_index"] != 0 before creating a session.
has_zero_first = any(
    isinstance(n, ast.Compare)
    and isinstance(n.left, ast.Subscript)
    and isinstance(n.left.value, ast.Name)
    and n.left.value.id == "hs"
    and getattr(n.left.slice, "value", None) is not None
    and getattr(n.left.slice.value, "value", None) == "member_index"
    and any(isinstance(c, ast.Constant) and c.value == 0 for c in n.comparators)
    for n in ast.walk(join_fn)
)
check(not has_zero_first, "no member-zero-first check remains in _join", "member-zero-first check STILL PRESENT")

# ---- _join: the registration statement is exactly members[member.index]=m
reg_stmts = []
for node in ast.walk(join_fn):
    if isinstance(node, ast.Assign):
        t = node.targets[0]
        if (isinstance(t, ast.Subscript)
                and ast.dump(t.value) == "Name(id='session', ctx=Load())"
                and isinstance(t.slice, ast.Attribute)
                and t.slice.attr == "index"
                and isinstance(t.slice.value, ast.Attribute)
                and t.slice.value.attr == "index"):
            reg_stmts.append(ast.dump(node))
check(len(reg_stmts) == 1 and "Name(id='member', ctx=Load())" in reg_stmts[0],
      "registration statement is `session.members[member.index] = member` (AST-verified, exact single occurrence)",
      f"registration statement mismatch: {len(reg_stmts)} occurrences")

# ---- _join: index/count validation on BOTH paths ------------------------
# Creation path: count<1 reject, then 0<=index<count reject.
# Join path: metadata (count/host/port) mismatch reject, then 0<=index<count reject.
src_join = ast.get_source_segment(src, join_fn)
check("count < 1" in src_join, "creation path rejects member_count < 1", "creation path missing count<1 check")
check("index < count" in src_join, "creation path validates 0 <= index < count", "creation path missing index range check")
check("index < session.member_count" in src_join, "join path validates 0 <= index < session.member_count", "join path missing index range check")
check("count != session.member_count" in src_join, "join path rejects member-count mismatch", "join path missing member_count equality check")
check('hs["host"] != session.host' in src_join, "join path rejects destination host mismatch", "join path missing host equality check")
check('hs["port"] != session.port' in src_join, "join path rejects destination port mismatch", "join path missing port equality check")
check("index in session.members" in src_join, "duplicate member index rejected", "duplicate-index check missing")

# ---- _join: rejection precedes any session registration -----------------
# In creation path the return for invalid input must occur before
# `self.sessions[sid] = session`; in join path returns occur before
# the members[...] registration.
join_lines = src_join.splitlines()
ret_positions = [i for i, l in enumerate(join_lines) if "return None, None" in l]
store_pos = [i for i, l in enumerate(join_lines) if "self.sessions[sid] = session" in l]
reg_pos = [i for i, l in enumerate(join_lines) if "session.members[member.index] = member" in l]
check(len(store_pos) == 1 and len(ret_positions) >= 1
      and min(ret_positions) < store_pos[0],
      "creation-path rejections return BEFORE any session is stored (invalid first handshake cannot create/poison a session)",
      "a rejection path could store a session first")
check(len(reg_pos) == 1 and all(r < reg_pos[0] for r in ret_positions),
      "all rejections return BEFORE member registration (rejected joins cannot corrupt an existing session)",
      "a rejection path could register a member")

# ---- BondSession stores member_count ------------------------------------
init_src = ast.get_source_segment(src, session_init)
check("self.member_count = member_count" in init_src,
      "BondSession stores member_count for the metadata check",
      "BondSession.member_count NOT stored")

# ---- no asyncio.Lock / threading anywhere new in the file ---------------
lock_imports = [l for l in src.splitlines() if "threading" in l or "asyncio.Lock" in l]
check(not lock_imports, f"no threading/asyncio.Lock anywhere in bondserver.py (imports: {lock_imports!r})",
      f"lock-like import appeared: {lock_imports!r}")

# ---- scope check: only _join + BondSession.__init__ changed in this file -
diff = subprocess.run(
    ["git", "-C", REPO, "diff", "0dfc43ef3fbd09f02fe185b352490dba237c2b0f..e821dff0833207d3059ea8a82829a4119de1f6f1",
     "--unified=0", PATH],
    capture_output=True, text=True).stdout
hunks = [l for l in diff.splitlines() if l.startswith("@@")]
check(len(hunks) == 2, f"bondserver.py diff = {len(hunks)} hunks (BondSession.__init__ + _join only)",
      f"bondserver.py diff has {len(hunks)} hunks - UNEXPECTED SCOPE")

# ---- original two-adapter test untouched ---------------------------------
def func_source(commit, path, fname):
    blob = subprocess.run(["git", "-C", REPO, "show", f"{commit}:{path}"],
                          capture_output=True, text=True).stdout
    t = ast.parse(blob)
    for node in ast.walk(t):
        if isinstance(node, ast.ClassDef):
            for item in node.body:
                if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)) and item.name == fname:
                    return ast.get_source_segment(blob, item)
    return None

BASE = "0dfc43ef3fbd09f02fe185b352490dba237c2b0f"
HEAD = "e821dff0833207d3059ea8a82829a4119de1f6f1"
orig_base = func_source(BASE, "tests/test_bond_desktop.py", "test_two_adapters_distinct_source_ips")
orig_head = func_source(HEAD, "tests/test_bond_desktop.py", "test_two_adapters_distinct_source_ips")
check(orig_base is not None and orig_base == orig_head,
      "test_two_adapters_distinct_source_ips: source verbatim identical at merge-base and PR head (assertions preserved)",
      "original two-adapter test was modified or missing")

# ---- report ---------------------------------------------------------------
fails = 0
for status, msg in findings:
    print(f"[{status}] {msg}")
    fails += status == "FAIL"
print(f"\n{len(findings) - fails}/{len(findings)} checks passed")
sys.exit(1 if fails else 0)
