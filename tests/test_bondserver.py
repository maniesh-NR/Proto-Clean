"""End-to-end tests for the bond server over real TCP (loopback).

A TCP echo server plays the destination. The "client" is a minimal raw
PCB speaker: plain sockets sending handshakes and sequenced chunks —
deliberately lower-level than the real client so these tests pin the
wire behaviour itself.
"""

from __future__ import annotations

import socket
import struct
import time

import pytest

from bond_harness import _BondServerThread, _EchoServer
from proto_clean.vpn.bondproto import (
    FRAME_DATA, FRAME_FIN, FRAME_HANDSHAKE, NULL_AUTH, FrameReader,
    new_session_id, pack_address, pack_frame, pack_handshake,
)


@pytest.fixture()
def echo():
    srv = _EchoServer()
    srv.start()
    yield srv
    srv.stop()


@pytest.fixture()
def bond():
    srv = _BondServerThread()
    srv.start()
    srv.ready.wait(5)
    yield srv
    srv.stop()


def _connect(port: int) -> socket.socket:
    s = socket.create_connection(("127.0.0.1", port), timeout=10)
    s.settimeout(10)
    return s


def _handshake(sock: socket.socket, server_port: int, token: str,
               sid: bytes, index: int, count: int, host: str, port: int):
    payload = pack_handshake(token, sid, index, count, host, port)
    sock.sendall(pack_frame(FRAME_HANDSHAKE, 0, payload))


def _drain_until(sock: socket.socket, reader: FrameReader,
                 want_bytes: int, timeout: float = 10.0) -> bytes:
    """Read frames until `want_bytes` DATA payload has accumulated."""
    out = bytearray()
    deadline = time.time() + timeout
    while len(out) < want_bytes and time.time() < deadline:
        sock.settimeout(max(0.1, deadline - time.time()))
        try:
            data = sock.recv(65536)
        except socket.timeout:
            break
        if not data:
            break
        for ftype, seq, payload in reader.feed(data):
            if ftype == FRAME_DATA:
                out += payload
    return bytes(out)


def _wait_session(bond: _BondServerThread, sid: bytes, want_members: int,
                  timeout: float = 5.0):
    """Poll the server thread until `sid` exists with `want_members`
    registered members (None on timeout). Condition-based, never a
    fixed sleep."""
    deadline = time.time() + timeout
    while time.time() < deadline:
        sess = bond.server.sessions.get(sid)
        if sess is not None and len(sess.members) >= want_members:
            return sess
        time.sleep(0.02)
    return None


def _expect_closed(sock: socket.socket, timeout: float = 5.0) -> None:
    """Assert the server dropped this connection: recv EOFs (or the
    socket resets). A silent timeout is a FAILURE — the server must
    actively close rejected members."""
    sock.settimeout(timeout)
    try:
        data = sock.recv(1024)
    except socket.timeout:
        raise AssertionError("server did not close the connection")
    except (ConnectionError, OSError):
        return                      # reset/abort == dropped
    assert data == b"", "server did not close the connection"


def _raw_handshake(sock: socket.socket, sid: bytes, index: int,
                   count: int, host: str, port: int) -> None:
    """Send a handshake the wire-level way (no pack_handshake range
    checks) — for pinning the SERVER's own index/count validation."""
    payload = (NULL_AUTH + sid + struct.pack(">HH", index, count)
               + pack_address(host, port))
    sock.sendall(pack_frame(FRAME_HANDSHAKE, 0, payload))


class TestBondServer:
    def test_two_members_split_and_rejoin(self, echo, bond):
        """The full story: chunks interleaved across two member
        connections rejoin server-side; the echo reply comes back split
        across both members (reassembly by sequence number, exactly
        like the real client does)."""
        sid = new_session_id()
        m0 = _connect(bond.port)
        m1 = _connect(bond.port)
        _handshake(m0, bond.port, "", sid, 0, 2,
                   "127.0.0.1", echo.port)
        _handshake(m1, bond.port, "", sid, 1, 2,
                   "127.0.0.1", echo.port)

        # interleave deliberately: 0 on m0, 1 on m1, 2 on m0, 3 on m1...
        payload = [bytes([65 + i]) * 8 for i in range(4)]
        m0.sendall(pack_frame(FRAME_DATA, 0, payload[0]))
        m1.sendall(pack_frame(FRAME_DATA, 1, payload[1]))
        m1.sendall(pack_frame(FRAME_DATA, 3, payload[3]))
        m0.sendall(pack_frame(FRAME_DATA, 2, payload[2]))

        # first reply: the server may segment it into several down
        # chunks (one per read from the echo destination), spread
        # across both members — only the chunk *multiset* is fixed
        r0, r1 = FrameReader(), FrameReader()
        got0 = _drain_until(m0, r0, 32, timeout=2)
        got1 = _drain_until(m1, r1, 32, timeout=2)
        pieces = [got0[i:i + 8] for i in range(0, len(got0), 8)] + \
                 [got1[i:i + 8] for i in range(0, len(got1), 8)]
        assert sorted(pieces) == sorted(payload)
        assert len(got0) + len(got1) == 32

        # now a payload big enough that the *reply* spans several chunks
        # (16 KiB each), so both members must carry part of the download
        blob = [bytes([i % 251]) * 16384 for i in range(6)]   # 96 KiB
        for i, part in enumerate(blob):
            seq = 4 + i          # the first exchange consumed seqs 0..3
            (m0 if i % 2 == 0 else m1).sendall(
                pack_frame(FRAME_DATA, seq, part))

        # reassemble the whole down-direction stream by sequence number
        # (the first reply may itself be several chunks — segmentation
        # is the server's business, not ours to pin down)
        r0, r1 = FrameReader(), FrameReader()
        got: dict = {}
        carriers: dict = {}
        expected = b"".join(blob)   # the first reply was drained above
        deadline = time.time() + 15
        while sum(len(v) for v in got.values()) < len(expected) \
                and time.time() < deadline:
            for label, sock, fr in (("m0", m0, r0), ("m1", m1, r1)):
                sock.settimeout(0.3)
                try:
                    data = sock.recv(65536)
                except socket.timeout:
                    continue
                if not data:
                    continue
                for ftype, seq, pay in fr.feed(data):
                    if ftype == FRAME_DATA:
                        got[seq] = pay
                        carriers[seq] = label
        stream = b"".join(got[i] for i in sorted(got))
        assert stream == expected, \
            f"got {len(stream)} bytes, expected {len(expected)}"
        # both members carried part of the reply
        assert set(carriers.values()) == {"m0", "m1"}
        m0.close(); m1.close()

    def test_single_member(self, echo, bond):
        sid = new_session_id()
        m = _connect(bond.port)
        _handshake(m, bond.port, "", sid, 0, 1, "127.0.0.1", echo.port)
        m.sendall(pack_frame(FRAME_DATA, 0, b"ping-"))
        m.sendall(pack_frame(FRAME_DATA, 1, b"pong"))
        r = FrameReader()
        assert _drain_until(m, r, 9) == b"ping-pong"
        m.close()

    def test_auth_rejects_wrong_token(self, echo):
        srv = _BondServerThread(token="real-secret")
        srv.start()
        srv.ready.wait(5)
        try:
            sid = new_session_id()
            m = _connect(srv.port)
            _handshake(m, srv.port, "wrong", sid, 0, 1,
                       "127.0.0.1", echo.port)
            m.sendall(pack_frame(FRAME_DATA, 0, b"x"))
            m.settimeout(3)
            # server drops us: recv returns EOF (b"") or ECONNRESET
            try:
                assert m.recv(1024) in (b"",)
            except (ConnectionError, OSError):
                pass
            m.close()
            assert not srv.server.sessions
        finally:
            srv.stop()

    def test_member_loss_survives_on_remaining(self, echo, bond):
        """Kill one adapter mid-stream: the session keeps flowing on the
        survivor — the net-merge 'links without internet receive no
        traffic' behaviour."""
        sid = new_session_id()
        m0 = _connect(bond.port)
        m1 = _connect(bond.port)
        _handshake(m0, bond.port, "", sid, 0, 2,
                   "127.0.0.1", echo.port)
        _handshake(m1, bond.port, "", sid, 1, 2,
                   "127.0.0.1", echo.port)

        m0.sendall(pack_frame(FRAME_DATA, 0, b"first"))
        # let the server see it
        time.sleep(0.2)

        # adapter 1 dies
        m1.close()

        m0.sendall(pack_frame(FRAME_DATA, 1, b"-second"))
        r = FrameReader()
        assert _drain_until(m0, r, 12) == b"first-second"
        m0.close()

    def test_fin_closes_session(self, echo, bond):
        sid = new_session_id()
        m = _connect(bond.port)
        _handshake(m, bond.port, "", sid, 0, 1, "127.0.0.1", echo.port)
        m.sendall(pack_frame(FRAME_DATA, 0, b"bye"))
        r = FrameReader()
        assert _drain_until(m, r, 3) == b"bye"
        m.sendall(pack_frame(FRAME_FIN, 0))
        # server should close the member once the dest EOFs back
        m.settimeout(5)
        deadline = time.time() + 5
        closed = False
        while time.time() < deadline:
            try:
                if m.recv(1024) == b"":
                    closed = True
                    break
            except (ConnectionError, OSError):
                closed = True
                break
        assert closed
        m.close()

    def test_dest_unreachable_sends_fin(self, bond):
        # nothing listens on this port
        dead = socket.socket(); dead.bind(("127.0.0.1", 0))
        dead_port = dead.getsockname()[1]; dead.close()
        sid = new_session_id()
        m = _connect(bond.port)
        _handshake(m, bond.port, "", sid, 0, 1, "127.0.0.1", dead_port)
        r = FrameReader()
        deadline = time.time() + 5
        got_fin = False
        while time.time() < deadline and not got_fin:
            try:
                m.settimeout(1)
                data = m.recv(4096)
            except socket.timeout:
                continue
            if not data:
                break
            for ftype, seq, payload in r.feed(data):
                if ftype == FRAME_FIN:
                    got_fin = True
        assert got_fin
        m.close()

    def test_data_before_handshake_rejected(self, bond):
        m = _connect(bond.port)
        m.sendall(pack_frame(FRAME_DATA, 0, b"rogue"))
        m.settimeout(3)
        try:
            data = m.recv(1024)
            assert data == b""
        except (ConnectionError, OSError):
            pass
        m.close()

    # ------------------------------------------------ session creation
    # Session creation is ARRIVAL-ORDER independent: the client's
    # member connections race each other over the network, so any
    # member may reach the server first (the observed macOS CI
    # failure was exactly this race under the old member-0-first
    # rule). The tests below pin the replacement contract.

    def test_member_zero_first_creates_session(self, echo, bond):
        """Case A — member 0 first: session created, then member 1
        joins; both end up registered."""
        sid = new_session_id()
        m0 = _connect(bond.port)
        m1 = _connect(bond.port)
        _handshake(m0, bond.port, "", sid, 0, 2,
                   "127.0.0.1", echo.port)
        sess = _wait_session(bond, sid, 1)
        assert sess is not None and set(sess.members) == {0}
        _handshake(m1, bond.port, "", sid, 1, 2,
                   "127.0.0.1", echo.port)
        sess = _wait_session(bond, sid, 2)
        assert sess is not None and set(sess.members) == {0, 1}
        m0.close()
        m1.close()

    def test_member_one_first_creates_session(self, echo, bond):
        """Case B — member 1 first: the arrival-order contract. Member
        1's handshake creates the session (under index 1, with its
        declared metadata), member 0 joins afterwards, and neither
        connection is dropped for its index — the session is live
        right after the reversed join."""
        sid = new_session_id()
        m1 = _connect(bond.port)
        m0 = _connect(bond.port)
        _handshake(m1, bond.port, "", sid, 1, 2,
                   "127.0.0.1", echo.port)
        sess = _wait_session(bond, sid, 1)
        assert sess is not None and set(sess.members) == {1}
        assert sess.member_count == 2
        assert (sess.host, sess.port) == ("127.0.0.1", echo.port)
        _handshake(m0, bond.port, "", sid, 0, 2,
                   "127.0.0.1", echo.port)
        sess = _wait_session(bond, sid, 2)
        assert sess is not None and set(sess.members) == {0, 1}
        # the reversed-order session actually moves data: upload a
        # chunk from the member that arrived FIRST, read the echo
        # reply from whichever member(s) the scheduler picks
        m1.sendall(pack_frame(FRAME_DATA, 0, b"ping"))
        r0, r1 = FrameReader(), FrameReader()
        got = _drain_until(m0, r0, 4, timeout=2) \
            + _drain_until(m1, r1, 4, timeout=2)
        assert got == b"ping"
        m0.close()
        m1.close()

    def test_duplicate_member_index_rejected(self, echo, bond):
        """Case C — a second connection claiming an already-registered
        (session, index) pair is dropped; the original member stays
        registered and usable."""
        sid = new_session_id()
        m0 = _connect(bond.port)
        _handshake(m0, bond.port, "", sid, 0, 2,
                   "127.0.0.1", echo.port)
        assert _wait_session(bond, sid, 1) is not None
        dup = _connect(bond.port)
        _handshake(dup, bond.port, "", sid, 0, 2,
                   "127.0.0.1", echo.port)
        _expect_closed(dup)
        dup.close()
        sess = bond.server.sessions.get(sid)
        assert sess is not None and set(sess.members) == {0}
        # the ORIGINAL member still carries traffic
        m0.sendall(pack_frame(FRAME_DATA, 0, b"ok"))
        r = FrameReader()
        assert _drain_until(m0, r, 2) == b"ok"
        m0.close()

    def test_invalid_member_index_rejected(self, echo, bond):
        """Case D — an index outside [0, member_count) is refused on
        the wire (the client-side packer can never send one; the
        server must not trust it) without corrupting the session."""
        sid = new_session_id()
        m0 = _connect(bond.port)
        _handshake(m0, bond.port, "", sid, 0, 2,
                   "127.0.0.1", echo.port)
        assert _wait_session(bond, sid, 1) is not None
        bad = _connect(bond.port)
        _raw_handshake(bad, sid, 2, 2, "127.0.0.1", echo.port)
        _expect_closed(bad)
        bad.close()
        sess = bond.server.sessions.get(sid)
        assert sess is not None and set(sess.members) == {0}
        assert sess.member_count == 2
        m0.close()

    def test_invalid_first_member_index_creates_no_session(self, echo,
                                                            bond):
        """Case D-first — the FIRST handshake for a session id carries
        an out-of-range index: refused, NOTHING created (no session,
        no member registered), and the same session id stays fully
        usable — an invalid first handshake can neither poison nor
        partially create the session.

        Synchronization is deterministic: the server's rejection
        decision precedes its connection close, so by the time the
        client observes EOF the sessions dict is final."""
        sid = new_session_id()
        assert not bond.server.sessions
        bad = _connect(bond.port)
        _raw_handshake(bad, sid, 2, 2, "127.0.0.1", echo.port)
        _expect_closed(bad)
        bad.close()
        # no session exists and nothing was registered under any index
        assert not bond.server.sessions
        assert sid not in bond.server.sessions
        # the server state remains usable: the SAME session id, joined
        # now by a valid member-0 handshake, creates the session exactly
        # as if the invalid attempt had never happened
        m0 = _connect(bond.port)
        _handshake(m0, bond.port, "", sid, 0, 2,
                   "127.0.0.1", echo.port)
        sess = _wait_session(bond, sid, 1)
        assert sess is not None
        assert set(sess.members) == {0}
        assert sess.member_count == 2
        assert (sess.host, sess.port) == ("127.0.0.1", echo.port)
        # exactly one session exists — nothing left over from the
        # invalid attempt, no duplicate created by the valid one
        assert list(bond.server.sessions) == [sid]
        # and it is live: data flows through it
        m0.sendall(pack_frame(FRAME_DATA, 0, b"ping"))
        r = FrameReader()
        assert _drain_until(m0, r, 4) == b"ping"
        m0.close()

    def test_joiner_metadata_mismatch_rejected(self, echo, bond):
        """Case E — every member of a session describes the SAME
        tunnel: a joiner whose member count or destination disagrees
        with the session is refused, and the existing session stays
        exactly as its creator declared it."""
        sid = new_session_id()
        m0 = _connect(bond.port)
        _handshake(m0, bond.port, "", sid, 0, 2,
                   "127.0.0.1", echo.port)
        assert _wait_session(bond, sid, 1) is not None
        # joiner with a different member count
        bad_count = _connect(bond.port)
        _handshake(bad_count, bond.port, "", sid, 1, 3,
                   "127.0.0.1", echo.port)
        _expect_closed(bad_count)
        bad_count.close()
        # joiner with a different destination port
        bad_dest = _connect(bond.port)
        _handshake(bad_dest, bond.port, "", sid, 1, 2,
                   "127.0.0.1", echo.port + 1)
        _expect_closed(bad_dest)
        bad_dest.close()
        # the session is untouched: creator's metadata, creator only
        sess = bond.server.sessions.get(sid)
        assert sess is not None
        assert set(sess.members) == {0}
        assert sess.member_count == 2
        assert (sess.host, sess.port) == ("127.0.0.1", echo.port)
        m0.close()

    def test_joiner_destination_host_mismatch_rejected(self, echo, bond):
        """Case E-host — a joiner whose destination HOST disagrees with
        the session the first member created is refused (the same
        string comparison the metadata validation uses — no hostname
        normalization, no DNS resolution); the session keeps its
        creator's metadata, its creator stays registered, and no
        unintended session or member state appears."""
        sid = new_session_id()
        m0 = _connect(bond.port)
        _handshake(m0, bond.port, "", sid, 0, 2,
                   "127.0.0.1", echo.port)
        assert _wait_session(bond, sid, 1) is not None
        bad_host = _connect(bond.port)
        _handshake(bad_host, bond.port, "", sid, 1, 2,
                   "127.0.0.2", echo.port)
        _expect_closed(bad_host)
        bad_host.close()
        # the session is untouched: creator's metadata (host included),
        # creator only, and nothing else was created
        sess = bond.server.sessions.get(sid)
        assert sess is not None
        assert (sess.host, sess.port) == ("127.0.0.1", echo.port)
        assert sess.member_count == 2
        assert set(sess.members) == {0}
        assert list(bond.server.sessions) == [sid]
        # the original member remains registered AND usable
        m0.sendall(pack_frame(FRAME_DATA, 0, b"ok"))
        r = FrameReader()
        assert _drain_until(m0, r, 2) == b"ok"
        m0.close()

    def test_invalid_member_count_rejected(self, bond):
        """A session can never be created with an unusable member
        count (0): the handshake is dropped and no session exists."""
        sid = new_session_id()
        m = _connect(bond.port)
        _raw_handshake(m, sid, 0, 0, "127.0.0.1", 80)
        _expect_closed(m)
        m.close()
        time.sleep(0.2)             # let any (wrong) session land
        assert not bond.server.sessions
