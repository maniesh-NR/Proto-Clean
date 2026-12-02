"""Read-only investigation experiment for the macOS bond-desktop CI flake.

Replicates tests/test_bond_desktop.py::TestMultiAdapterBonding::
test_two_adapters_distinct_source_ips flow on Linux with:
  (1) BondServer._join instrumented to record handshake ARRIVAL ORDER,
  (2) proto_clean loggers captured at DEBUG (what CI logging would show),
  (3) a deterministic mid-stream member kill (reproduces the byte-blob
      manifestation of run 45938867875 attempt 1).

Zero writes into the repository; runs entirely in-process.
"""
import asyncio
import logging
import socket
import sys
import threading
import time
from types import SimpleNamespace

sys.path.insert(0, "/home/z/my-project/download/Proto-Clean")
sys.path.insert(0, "/home/z/my-project/download/Proto-Clean/tests")

from bond_harness import _BondServerThread, _EchoServer          # noqa: E402
from proto_clean.vpn.bondserver import BondServer                # noqa: E402
from proto_clean.vpn.bond import BondManager                     # noqa: E402

# ---- instrumentation: handshake arrival order -----------------------
arrival = []
_orig_join = BondServer._join

def _join_logged(self, hs, writer):
    arrival.append(hs["member_index"])
    return _orig_join(self, hs, writer)

BondServer._join = _join_logged

# ---- instrumentation: capture bond logs at DEBUG --------------------
loglines = []

class _Capture(logging.Handler):
    def emit(self, record):
        loglines.append("%s [%s] %s" % (record.levelname, record.name,
                                        record.getMessage()))

_cap = _Capture()
for name in ("proto_clean",):
    lg = logging.getLogger(name)
    lg.setLevel(logging.DEBUG)
    lg.addHandler(_cap)


# ---- minimal SOCKS5 client (same wire shape as the test's helper) ---
class SocksClient:
    def __init__(self, port):
        self.sock = socket.create_connection(("127.0.0.1", port), timeout=10)
        self.sock.settimeout(10)

    def connect(self, host, port):
        self.sock.sendall(b"\x05\x01\x00")
        assert self.sock.recv(2) == b"\x05\x00"
        raw = host.encode()
        self.sock.sendall(bytes([0x05, 0x01, 0x00, 0x03, len(raw)])
                          + raw + port.to_bytes(2, "big"))
        return self.sock.recv(10)[1] == 0

    def send(self, data):
        self.sock.sendall(data)

    def recv_all(self, n, timeout=20.0):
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

    def close(self):
        try:
            self.sock.close()
        except OSError:
            pass


def settings(port, interfaces, server):
    return SimpleNamespace(server=server, port=port, mode="bond",
                           interfaces=list(interfaces), socks_port=0,
                           token="")


def peers_of(srv):
    out = set()
    for s in srv.server.sessions.values():
        for m in s.members.values():
            p = m.writer.get_extra_info("peername")
            if p:
                out.add(p[0])
    return out


echo = _EchoServer()
echo.start()
PAYLOAD = bytes(range(256)) * 1024          # 256 KiB = 16 x 16 KiB chunks

# ================= experiment 1: the exact test flow, N iterations ====
print("=== experiment 1: test flow x10 on Linux (127.0.0.2/127.0.0.3) ===")
results = []
for i in range(10):
    srv = _BondServerThread(host="0.0.0.0")
    srv.start()
    srv.ready.wait(5)
    arrival.clear()
    loglines.clear()
    mgr = BondManager()
    try:
        mgr.start(settings(srv.port, ["127.0.0.2", "127.0.0.3"], "127.0.0.1"))
        c = SocksClient(mgr.socks_port)
        ok_connect = c.connect("127.0.0.1", echo.port)
        c.send(PAYLOAD)
        got = c.recv_all(len(PAYLOAD))
        c.close()
        payload_ok = got == PAYLOAD
        peers = peers_of(srv)
        want = {"127.0.0.2", "127.0.0.3"}
        results.append((i, ok_connect, payload_ok, peers == want,
                        sorted(peers), list(arrival), len(loglines)))
    finally:
        mgr.stop()
        srv.stop()

for r in results:
    print("iter %d connect=%s payload=%s peers_exact=%s peers=%s "
          "handshake_order=%s loglines=%d" % r)
green = sum(1 for r in results if r[1] and r[2] and r[3])
print("experiment 1: %d/%d green" % (green, len(results)))

# ============ experiment 2: deterministic mid-stream member kill ======
print("=== experiment 2: kill member[1] server-side MID-STREAM ===")
srv = _BondServerThread(host="0.0.0.0")
srv.start()
srv.ready.wait(5)
arrival.clear()
loglines.clear()
mgr = BondManager()
try:
    mgr.start(settings(srv.port, ["127.0.0.2", "127.0.0.3"], "127.0.0.1"))
    c = SocksClient(mgr.socks_port)
    assert c.connect("127.0.0.1", echo.port)

    killer_ran = threading.Event()

    def kill_midstream():
        # wait until data is actually flowing (mid-transfer), then kill
        deadline = time.time() + 10
        while time.time() < deadline:
            sessions = list(srv.server.sessions.values())
            if sessions and srv.server.bytes_up >= 65536:
                members = sessions[0].live_members()
                if len(members) == 2:
                    doomed = members[1].writer     # the 127.0.0.3 member
                    srv.loop.call_soon_threadsafe(doomed.close)
                    killer_ran.set()
                    return
            time.sleep(0.001)
        killer_ran.set()

    t = threading.Thread(target=kill_midstream, daemon=True)
    t.start()
    c.send(PAYLOAD)
    got = c.recv_all(len(PAYLOAD), timeout=25)
    t.join(6)
    c.close()
    print("killer ran:", killer_ran.is_set())
    print("payload intact:", got == PAYLOAD, "(got %d/%d bytes)"
          % (len(got), len(PAYLOAD)))
    if got != PAYLOAD:
        # locate the holes (chunk = 16 KiB)
        holes = [k for k in range(0, len(PAYLOAD), 16384)
                 if got[k:k + 16384] != PAYLOAD[k:k + 16384]]
        print("corrupted/missing 16KiB chunk offsets:", holes)
    print("handshake arrival order:", list(arrival))
    print("captured bond logs (the lines CI currently drops):")
    for line in loglines:
        print("   ", line)
finally:
    mgr.stop()
    srv.stop()
echo.stop()
print("done")
