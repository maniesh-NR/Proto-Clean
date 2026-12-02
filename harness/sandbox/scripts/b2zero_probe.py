#!/usr/bin/env python3
"""Focused probe: single event-loop yield between member-0's TCP connect
and its handshake write (copy_mode, zero artificial delay) — characterizes
the two outcome classes (exact CI peers failure vs byte-blob short read)
with per-chunk send tracing. INVESTIGATION ONLY, /tmp only."""

import json
import sys
import time

sys.path.insert(0, "/home/z/my-project/scripts")
import bond_order_experiment as exp          # noqa: E402

# per-chunk send tracer on the client session
_orig_send = exp.bond_mod._Session.send


async def _traced_send(self, member, ftype, seq, payload=b""):
    ok = await _orig_send(self, member, ftype, seq, payload)
    exp.EVENTS.append({"kind": "send", "member": member.index,
                       "bind_ip": member.bind_ip, "ftype": ftype,
                       "seq": seq, "n": len(payload), "ok": ok,
                       "t": round(time.monotonic() - exp.T0, 4)})
    return ok


exp.bond_mod._Session.send = _traced_send

lan = exp._primary_ip()
mac = ["127.0.0.1", lan]
print(f"mac-shape: {mac} (member0=loopback, member1=LAN)")

runs = []
for i in range(30):
    r = exp.run_once(mac, "127.0.0.1", member=0, pre_handshake=0.0,
                     copy_mode=True)
    runs.append(r)
    tag = ("EXACT-FAIL" if r.get("exact_ci_failure")
           else "BYTEBLOB" if r.get("byteblob_failure")
           else "clean" if r.get("roundtrip_ok") else f"err:{r.get('error')}")
    print(f"run {i+1:2d}: {tag:10s} peers={r.get('peers')} "
          f"got={r.get('got_len')}/{r.get('want_len')} "
          f"join={r.get('join_order')}")

exact = [r for r in runs if r.get("exact_ci_failure")]
blob = [r for r in runs if r.get("byteblob_failure")]
clean = [r for r in runs if r.get("roundtrip_ok")
         and not r.get("exact_ci_failure")]
rej = [r for r in runs if any(d.startswith("REJECTED-first-member")
                              for _, d in r.get("join_order", []))]
print(f"\nsummary over 30 single-yield runs:")
print(f"  first-member rejections: {len(rej)}/30")
print(f"  exact CI failure:        {len(exact)}/30")
print(f"  byte-blob short read:    {len(blob)}/30")
print(f"  clean (both peers, ok):  {len(clean)}/30")

dump = {}
if exact:
    dump["exact_failure_trace"] = exact[0]
if blob:
    dump["byteblob_trace"] = blob[0]
if clean:
    dump["clean_trace"] = clean[0]
with open("/tmp/bondlab/b2zero_probe.json", "w") as f:
    json.dump(dump, f, indent=1, default=str)
print("traces -> /tmp/bondlab/b2zero_probe.json")
