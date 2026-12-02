#!/usr/bin/env python3
"""Deterministic handshake-order experiment — Proto-Clean bonding race
investigation (INVESTIGATION ONLY; executes entirely against the /tmp/bondlab
copy of the source, never the repository).

Mirrors tests/test_bond_desktop.py::TestMultiAdapterBonding::
test_two_adapters_distinct_source_ips end-to-end (real BondManager thread,
real SOCKS client, real BondServer thread, 256 KiB echo roundtrip) with
controlled member-0 delay injection, and records per run:

  - client-side member connect+handshake completion order (per index)
  - server-side connection-accept order (handle_member entry)
  - server-side handshake-arrival order (_join entry) + decision per member
  - session creation (first accepted index-0 join)
  - registered peer set at assertion time (the test's _peers())
  - client-side member status (alive flags, up/down counters)
  - payload roundtrip result (byte-identical echo? short read?)

Scenarios
  A        normal ordering (no injected delay)
  A_mac    normal, macOS-shaped pair (member0=127.0.0.1, member1=<lan-ip>)
  B        reversed: member 0 delayed PRE-CONNECT (member 1 handshakes first)
  B2       reversed: member 0 connects first, handshake delayed (isolation of
           handshake order from TCP-connect order)
  B2_zero  B2 machinery with zero delay (control: must behave like A)
  C0       near-simultaneous, no delay, natural race (macOS-shaped)
  Cj       near-simultaneous, member-0 jitter grid (1..50 ms)
  Csanity  member-1 delayed instead (must always be normal)
"""

import asyncio
import io
import json
import sys
import time
import socket
from types import SimpleNamespace

LAB = "/tmp/bondlab"
sys.path.insert(0, LAB)
sys.path.insert(0, LAB + "/tests")

from bond_harness import _BondServerThread, _EchoServer          # noqa: E402
import proto_clean.vpn.bond as bond_mod                          # noqa: E402
import proto_clean.vpn.bondserver as bs_mod                      # noqa: E402

# ------------------------------------------------------------------ config
LAN_IP = None            # detected at start (the host's primary IPv4)
T0 = time.monotonic()
EVENTS = []
DELAY = {"member": 0, "pre_connect": 0.0, "pre_handshake": 0.0,
         "copy_mode": False}
CUR = {"run": 0}


def _primary_ip() -> str:
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("192.0.2.1", 9))
        return s.getsockname()[0]
    except OSError:
        return ""
    finally:
        s.close()


# ------------------------------------------------------- server-side trace
_orig_join = bs_mod.BondServer._join
_orig_handle = bs_mod.BondServer.handle_member


def _traced_join(self, hs, writer):
    sid = hs["session_id"]
    existed = sid in self.sessions
    peer = writer.get_extra_info("peername")
    t = time.monotonic() - T0
    session, member = _orig_join(self, hs, writer)
    if session is None and not existed and hs["member_index"] != 0:
        decision = "REJECTED-first-member(index!=0,no-session)"
    elif session is None:
        decision = "REJECTED-other(duplicate?)"
    else:
        decision = "accepted" if member is not None else "accepted?"
    EVENTS.append({"kind": "join", "t": round(t, 4),
                   "member_index": hs["member_index"],
                   "peer": peer[0] if peer else "?",
                   "session_existed": existed,
                   "decision": decision,
                   "run": CUR["run"]})
    return session, member


async def _traced_handle(self, reader, writer):
    peer = writer.get_extra_info("peername")
    EVENTS.append({"kind": "accept", "t": round(time.monotonic() - T0, 4),
                   "peer": peer[0] if peer else "?", "run": CUR["run"]})
    return await _orig_handle(self, reader, writer)


bs_mod.BondServer._join = _traced_join
bs_mod.BondServer.handle_member = _traced_handle

# ------------------------------------------------------- client-side trace
_orig_connect = bond_mod.BondEngine._connect_member
_orig_member_down = bond_mod.BondEngine.member_down


def _traced_member_down(self, bind_ip):
    EVENTS.append({"kind": "client_member_down", "bind_ip": bind_ip,
                   "t": round(time.monotonic() - T0, 4), "run": CUR["run"]})
    return _orig_member_down(self, bind_ip)


async def _traced_connect(self, bind_ip, sid, index, count, host, port):
    """Production _connect_member with optional controlled delay.

    pre_connect   — sleep BEFORE asyncio.open_connection (delays both the
                    TCP connect and the handshake)
    pre_handshake — sleep BETWEEN the completed TCP connect and the
                    handshake write (isolates handshake order from connect
                    order). Uses a faithful copy of the original body with
                    ONE injected sleep; validated against the original by
                    the B2_zero control scenario (delay 0).
    """
    d_pre = DELAY["pre_connect"] if index == DELAY["member"] else 0.0
    use_copy = (index == DELAY["member"]
                and (DELAY["pre_handshake"] or DELAY["copy_mode"]))
    if d_pre:
        await asyncio.sleep(d_pre)
    if use_copy:
        # --- faithful copy of BondEngine._connect_member (bond.py lines
        # --- 440-458) with ONE injected sleep before the handshake write
        kwargs = {"local_addr": (bind_ip, 0)} if bind_ip else {}
        try:
            r, w = await asyncio.wait_for(
                asyncio.open_connection(self.server_host, self.server_port,
                                        **kwargs),
                bond_mod.CONNECT_TIMEOUT)
        except (ConnectionError, OSError, asyncio.TimeoutError) as e:
            EVENTS.append({"kind": "connect_fail", "index": index,
                           "bind_ip": bind_ip, "err": repr(e)[:120],
                           "t": round(time.monotonic() - T0, 4),
                           "run": CUR["run"]})
            return None
        EVENTS.append({"kind": "connect_done", "index": index,
                       "bind_ip": bind_ip,
                       "t": round(time.monotonic() - T0, 4),
                       "run": CUR["run"]})
        await asyncio.sleep(DELAY["pre_handshake"])
        hs = bond_mod.pack_handshake(self.token, sid, index, count,
                                     host, port)
        w.write(bond_mod.pack_frame(bond_mod.FRAME_HANDSHAKE, 0, hs))
        await w.drain()
        if bind_ip:
            self.member_alive(bind_ip)
        EVENTS.append({"kind": "handshake_sent", "index": index,
                       "bind_ip": bind_ip,
                       "t": round(time.monotonic() - T0, 4),
                       "run": CUR["run"]})
        return bond_mod._Member(index, bind_ip, r, w)
        # --- end faithful copy
    m = await _orig_connect(self, bind_ip, sid, index, count, host, port)
    EVENTS.append({"kind": "connect_done" if m is not None else
                   "connect_fail", "index": index, "bind_ip": bind_ip,
                   "t": round(time.monotonic() - T0, 4), "run": CUR["run"]})
    if m is not None:
        EVENTS.append({"kind": "handshake_sent", "index": index,
                       "bind_ip": bind_ip,
                       "t": round(time.monotonic() - T0, 4),
                       "run": CUR["run"]})
    return m


bond_mod.BondEngine._connect_member = _traced_connect
bond_mod.BondEngine.member_down = _traced_member_down

# also trace _Session.member_down for per-index client view
_orig_ses_down = bond_mod._Session.member_down


def _traced_ses_down(self, member):
    EVENTS.append({"kind": "session_member_down", "index": member.index,
                   "bind_ip": member.bind_ip,
                   "t": round(time.monotonic() - T0, 4), "run": CUR["run"]})
    return _orig_ses_down(self, member)


bond_mod._Session.member_down = _traced_ses_down


# ------------------------------------------------------------ test mirrors
class _SocksClient:
    """Verbatim copy of the test's minimal SOCKS5 client."""

    def __init__(self, port: int) -> None:
        self.sock = socket.create_connection(("127.0.0.1", port), timeout=10)
        self.sock.settimeout(10)

    def connect(self, host: str, port: int) -> bool:
        self.sock.sendall(b"\x05\x01\x00")
        assert self.sock.recv(2) == b"\x05\x00"
        raw = host.encode()
        self.sock.sendall(bytes([0x05, 0x01, 0x00, 0x03, len(raw)])
                          + raw + port.to_bytes(2, "big"))
        return self.sock.recv(10)[1] == 0

    def send(self, data: bytes) -> None:
        self.sock.sendall(data)

    def recv_all(self, n: int, timeout: float = 20.0) -> bytes:
        out = bytearray()
        deadline = time.time() + timeout
        while len(out) < n and time.time() < deadline:
            self.sock.settimeout(max(0.1, deadline - time.time()))
            try:
                chunk = self.sock.recv(min(65536, n - len(out)))
            except socket.timeout:
                break
            if not chunk:
                break
            out += chunk
        return bytes(out)

    def close(self) -> None:
        try:
            self.sock.close()
        except OSError:
            pass


def _peers(bond_server) -> set:
    """Verbatim copy of the test's _peers()."""
    out = set()
    for _retry in range(3):
        try:
            sessions = list(bond_server.server.sessions.values())
            for session in sessions:
                for member in list(session.members.values()):
                    try:
                        peer = member.writer.get_extra_info("peername")
                    except Exception:            # pragma: no cover
                        peer = None
                    if peer:
                        out.add(peer[0])
            break
        except RuntimeError:
            time.sleep(0.2)
    return out


def run_once(ips, dest, member=0, pre_connect=0.0, pre_handshake=0.0,
             payload_kib=256, copy_mode=False):
    """One full test-equivalent iteration. Returns a result dict."""
    global T0
    EVENTS.clear()
    T0 = time.monotonic()
    CUR["run"] += 1
    DELAY["member"] = member
    DELAY["pre_connect"] = pre_connect
    DELAY["pre_handshake"] = pre_handshake
    DELAY["copy_mode"] = copy_mode

    echo = _EchoServer()
    echo.start()
    srv = _BondServerThread(host="0.0.0.0")
    srv.start()
    assert srv.ready.wait(5), "bond server thread failed to start"
    rec = {"ips": list(ips), "dest": dest, "member": member,
           "pre_connect": pre_connect, "pre_handshake": pre_handshake,
           "error": None}
    mgr = None
    try:
        from proto_clean.vpn.bond import BondManager
        mgr = BondManager()
        mgr.start(SimpleNamespace(server=dest, port=srv.port, mode="bond",
                                  interfaces=list(ips), socks_port=0,
                                  token=""))
        payload = bytes(range(256)) * (payload_kib * 4)   # 256 B * 4 * KiB
        c = _SocksClient(mgr.socks_port)
        socks_ok = c.connect("127.0.0.1", echo.port)
        c.send(payload)
        got = c.recv_all(len(payload))
        c.close()
        rec["roundtrip_ok"] = bool(socks_ok and got == payload)
        rec["got_len"] = len(got)
        rec["want_len"] = len(payload)
        rec["peers"] = sorted(_peers(srv))
        rec["expected_peers"] = sorted(set(ips))
        st = mgr.status()
        rec["client_members"] = {ip: dict(v)
                                 for ip, v in st["members"].items()}
        rec["exact_ci_failure"] = (bool(rec["roundtrip_ok"])
                                   and len(set(ips)) == 2
                                   and set(rec["peers"]) == {ips[0]}
                                   and set(rec["peers"]) != set(ips))
        rec["byteblob_failure"] = (not rec["roundtrip_ok"]
                                   and 0 < rec["got_len"] < rec["want_len"])
    except Exception as e:                              # noqa: BLE001
        rec["error"] = f"{type(e).__name__}: {e}"
        rec["roundtrip_ok"] = False
        rec["peers"] = None
    finally:
        if mgr is not None:
            try:
                mgr.stop()
            except Exception:                           # noqa: BLE001
                pass
        srv.stop()
        echo.stop()
    rec["events"] = [dict(e) for e in EVENTS]
    # compact per-run ordering summary
    joins = [e for e in EVENTS if e["kind"] == "join"]
    rec["join_order"] = [(j["member_index"], j["decision"]) for j in joins]
    rec["accept_order"] = [e["peer"] for e in EVENTS
                           if e["kind"] == "accept"]
    rec["client_connect_order"] = [e["index"] for e in EVENTS
                                   if e["kind"] == "connect_done"]
    return rec


def summarize(name, results):
    n = len(results)
    errs = [r for r in results if r.get("error")]
    ok_rt = [r for r in results if r.get("roundtrip_ok")]
    peers_fail = [r for r in results
                  if r.get("peers") is not None
                  and set(r["peers"]) != set(r["ips"])]
    exact = [r for r in results if r.get("exact_ci_failure")]
    blob = [r for r in results if r.get("byteblob_failure")]
    rejected_first = [r for r in results
                      if any(d.startswith("REJECTED-first-member")
                             for _, d in r.get("join_order", []))]
    print(f"\n=== {name}: {n} runs ===")
    print(f"  errors:                    {len(errs)}")
    print(f"  roundtrip OK:              {len(ok_rt)}/{n}")
    print(f"  runs w/ first-member rejection: {len(rejected_first)}/{n}")
    print(f"  runs w/ peers-set mismatch:     {len(peers_fail)}/{n}")
    print(f"  EXACT CI failure signature "
          f"(roundtrip OK + peers={{member0}} only): {len(exact)}/{n}")
    print(f"  byte-blob signature (short read): {len(blob)}/{n}")
    if rejected_first:
        join_orders = {}
        for r in rejected_first:
            key = tuple(r["join_order"])
            join_orders[key] = join_orders.get(key, 0) + 1
        for k, v in sorted(join_orders.items(), key=lambda kv: -kv[1]):
            print(f"  join-order {k}: {v} runs")
    if exact:
        r = exact[0]
        print(f"  example exact-failure run: expected={r['expected_peers']} "
              f"actual={r['peers']} roundtrip_ok={r['roundtrip_ok']}")
        print(f"    join order: {r['join_order']}")
        print(f"    client members: {r['client_members']}")
    if blob:
        r = blob[0]
        print(f"  example byte-blob run: got {r['got_len']}/{r['want_len']} "
              f"bytes; peers={r['peers']}; join={r['join_order']}")
    if peers_fail and not exact:
        r = peers_fail[0]
        print(f"  example peers-mismatch: expected={r['expected_peers']} "
              f"actual={r['peers']} roundtrip_ok={r.get('roundtrip_ok')} "
              f"join={r.get('join_order')}")
    return {"name": name, "n": n, "errors": len(errs),
            "roundtrip_ok": len(ok_rt), "rejected_first": len(rejected_first),
            "peers_fail": len(peers_fail), "exact": len(exact),
            "blob": len(blob)}


def main():
    global LAN_IP
    LAN_IP = _primary_ip()
    print(f"host primary IP: {LAN_IP!r}")
    linux_shape = ["127.0.0.2", "127.0.0.3"]          # CI ubuntu shape
    mac_shape = ["127.0.0.1", LAN_IP]                 # CI macOS shape
    print(f"linux-shape ips: {linux_shape}")
    print(f"macos-shape ips: {mac_shape} (member0=loopback, member1=LAN)")

    all_results = {}
    summaries = []

    # ---- A: normal ordering, linux shape
    res = [run_once(linux_shape, "127.0.0.1") for _ in range(30)]
    all_results["A_linux"] = res
    summaries.append(summarize("A normal / linux-shape (127.0.0.2+3)", res))

    # ---- A_mac: normal ordering, macos shape
    res = [run_once(mac_shape, "127.0.0.1") for _ in range(30)]
    all_results["A_mac"] = res
    summaries.append(summarize("A normal / macos-shape (127.0.0.1+LAN)", res))

    # ---- B: reversed, member 0 delayed pre-connect (0.25 s)
    res = [run_once(mac_shape, "127.0.0.1", member=0, pre_connect=0.25)
           for _ in range(20)]
    all_results["B_reverse_preconnect"] = res
    summaries.append(summarize("B reversed (member0 pre-connect delay 250ms)",
                               res))

    # ---- B2: member 0 connects first, handshake delayed 0.25 s
    res = [run_once(mac_shape, "127.0.0.1", member=0, pre_handshake=0.25)
           for _ in range(20)]
    all_results["B2_reverse_prehandshake"] = res
    summaries.append(summarize("B2 reversed (member0 handshake delay 250ms, "
                               "connect undelayed)", res))

    # ---- B2_zero: control — B2 copy machinery with zero delay
    res = [run_once(mac_shape, "127.0.0.1", member=0, pre_handshake=0.0,
                    copy_mode=True)
           for _ in range(5)]
    all_results["B2_zero_control"] = res
    summaries.append(summarize("B2-zero control (machinery, no delay)", res))

    # ---- C0: near-simultaneous, natural race, macos shape
    res = [run_once(mac_shape, "127.0.0.1") for _ in range(40)]
    all_results["C0_natural"] = res
    summaries.append(summarize("C0 near-simultaneous, no delay (natural)",
                               res))

    # ---- Cj: member-0 jitter grid
    for d in (0.001, 0.002, 0.005, 0.01, 0.02, 0.05):
        res = [run_once(mac_shape, "127.0.0.1", member=0, pre_connect=d)
               for _ in range(10)]
        key = f"Cj_member0_{int(d*1000)}ms"
        all_results[key] = res
        summaries.append(summarize(f"C near-simultaneous member0 +{int(d*1000)}ms", res))

    # ---- Csanity: member 1 delayed instead (member 0 always first)
    for d in (0.005, 0.02, 0.05):
        res = [run_once(mac_shape, "127.0.0.1", member=1, pre_connect=d)
               for _ in range(5)]
        key = f"Csanity_member1_{int(d*1000)}ms"
        all_results[key] = res
        summaries.append(summarize(f"C sanity member1 +{int(d*1000)}ms "
                                   "(member 0 undelayed)", res))

    with open("/tmp/bondlab/results.json", "w") as f:
        json.dump({"summaries": summaries,
                   "results": {k: [{kk: vv for kk, vv in r.items()
                                    if kk != "events"} for r in v]
                               for k, v in all_results.items()}}, f,
                  indent=1, default=str)
    # full event traces of representative runs, for the report
    for k in ("A_mac", "B_reverse_preconnect", "B2_reverse_prehandshake"):
        if k in all_results and all_results[k]:
            with open(f"/tmp/bondlab/trace_{k}.json", "w") as f:
                json.dump(all_results[k][0], f, indent=1, default=str)
    # one full event trace of an exact-failure run, for the report
    for k, v in all_results.items():
        for r in v:
            if r.get("exact_ci_failure"):
                with open("/tmp/bondlab/exact_failure_trace.json", "w") as f:
                    json.dump(r, f, indent=1, default=str)
                print(f"\nfull event trace of an exact-failure run "
                      f"({k}) -> /tmp/bondlab/exact_failure_trace.json")
                break
        else:
            continue
        break
    print("\ndone. results -> /tmp/bondlab/results.json")


if __name__ == "__main__":
    main()
