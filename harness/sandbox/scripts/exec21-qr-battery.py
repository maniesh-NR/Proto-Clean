#!/usr/bin/env python3
"""Execution 21 - QR functional & regression battery (zxing-cpp 3.1.1).

Uses the app's ACTUAL importers (proto_clean.vpn.protocols.importers):
make_qr (segno) + decode_qr_image/decode_qr_file (zxingcpp.read_barcodes,
default options) — the exact API surface the 3.2.1 regression #1205 hits.
"""
import random
import subprocess
import sys
import tempfile
import traceback
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

from proto_clean.vpn.protocols import importers
from proto_clean.vpn.protocols.base import ProtocolError

PASS, FAIL = [], []


def check(name, fn):
    try:
        detail = fn()
        PASS.append((name, detail))
        print(f"PASS  {name}  [{detail}]")
    except Exception as e:
        FAIL.append((name, f"{type(e).__name__}: {e}"))
        print(f"FAIL  {name}  [{type(e).__name__}: {e}]")
        traceback.print_exc()


tmp = Path(tempfile.mkdtemp(prefix="exec21-qr-"))

# ---------------------------------------------------------------- T1 valid round-trip
def t1():
    link = "ss://YWVzLTI1Ni1nY206cGFzc3dvcmQ=@s.example:8388#exec21-t1"
    png = str(tmp / "t1.png")
    importers.make_qr(link, png)
    got = importers.decode_qr_file(png)
    assert got == [link], f"payload mismatch: {got!r}"
    return "share-link round-trip exact"


# ------------------------------------------------- T2 long-payload round-trip (chain-URL class)
def t2():
    payload = ("hysteria2://auth@h.example:443/?sni=h.example&insecure=1"
               "&obfs=salamander&obfs-password=salt#my-exit-tag-"
               + "x" * 220)
    png = str(tmp / "t2.png")
    importers.make_qr(payload, png, scale=10)
    got = importers.decode_qr_file(png)
    assert got == [payload], f"long payload mismatch (len {len(got[0]) if got else 0})"
    return f"{len(payload)}-char payload round-trip exact"


# ---------------------------------------- T3 random noise image (the #1205 input class)
def t3():
    rng = random.Random(2100)
    noise = Image.frombytes("L", (640, 480), bytes(rng.getrandbits(8) for _ in range(640 * 480)))
    got = importers.decode_qr_image(noise)
    assert isinstance(got, list), f"not a list: {type(got)}"
    assert got == [], f"noise decoded to {got!r}"
    return "pure-noise image -> 0 barcodes, NO exception (graceful)"


# ---------------------------------------- T4 low-quality damaged QR
def t4():
    png = str(tmp / "t4.png")
    importers.make_qr("ss://YWVzLTI1Ni1nY206cGFzc3dvcmQ=@t4.example:8388#t", png)
    img = Image.open(png).convert("L")
    tiny = img.resize((21, 21), Image.BILINEAR).resize(
        (210, 210), Image.NEAREST).filter(ImageFilter.GaussianBlur(2.5))
    tiny.save(str(tmp / "t4-damaged.png"))
    got = importers.decode_qr_file(str(tmp / "t4-damaged.png"))
    assert isinstance(got, list), f"not a list: {type(got)}"
    # property: returns gracefully; damaged input MAY decode to 0
    return f"low-res blurred QR -> {len(got)} barcodes, NO exception (graceful)"


# ---------------------------------------- T5 finder-pattern-damaged QR + fake 1D barcodes
def t5():
    png = str(tmp / "t5.png")
    importers.make_qr("vmess://eyJ2IjoiMiIsInBzIjoiZXhlYyIsImFkZCI6InQ1LmV4YW1wbGUuY29tIiwicG9ydCI6IjQ0MywiaWQiOiIwMTIzNDU2NzgtOWFiYy1kZWYwLTEyMzQtNTY3ODlhYmNkZWYwIn0=", png)
    img = Image.open(png).convert("L")
    w, h = img.size
    d = ImageDraw.Draw(img)
    # smash all three finder patterns with irregular black/white damage
    for box in [(0, 0, w // 5, h // 5), (4 * w // 5, 0, w, h // 5), (0, 4 * h // 5, w // 5, h)]:
        d.rectangle(box, fill=0)
        for i in range(box[0], box[2], max(3, w // 60)):
            d.rectangle((i, box[1], i + max(1, w // 90), box[3]), fill=255)
    img.save(str(tmp / "t5-damaged.png"))
    got = importers.decode_qr_file(str(tmp / "t5-damaged.png"))
    assert isinstance(got, list), f"not a list: {type(got)}"
    # fake damaged 1D-barcode stripes (PDF417-candidate class that trips 3.2.1 #1205)
    rng = random.Random(2105)
    stripes = Image.new("L", (640, 240), 255)
    d2 = ImageDraw.Draw(stripes)
    x = 0
    while x < 640:
        bw = rng.randint(1, 9)
        d2.rectangle((x, 0, x + bw, 240), fill=0 if rng.random() < 0.45 else 255)
        x += bw
    got2 = importers.decode_qr_image(stripes)
    assert isinstance(got2, list), f"stripes not a list: {type(got2)}"
    return (f"finder-damaged QR -> {len(got)} barcodes; damaged 1D-stripe image -> "
            f"{len(got2)} barcodes; both NO exception (3.2.1 regression #1205 not reproduced)")


# ---------------------------------------- T6 malformed image file
def t6():
    bad = tmp / "t6.png"
    bad.write_bytes(b"\x89PNG\r\n\x1a\nNOT-A-VALID-IMAGE-BODY")
    try:
        importers.decode_qr_file(str(bad))
    except Exception as e:
        # graceful: a PIL decode error at the app boundary, NOT a zxingcpp/C++ crash
        assert "zxing" not in type(e).__name__.lower() and "invalid_argument" not in str(e), \
            f"zxing-level exception leaked: {e}"
        return f"malformed PNG -> clean {type(e).__name__} at the PIL boundary (graceful)"
    return "malformed PNG unexpectedly decoded (no error)"


# ---------------------------------------- T7 blank image
def t7():
    blank = Image.new("L", (300, 300), 255)
    got = importers.decode_qr_image(blank)
    assert got == [], f"blank decoded to {got!r}"
    return "blank white image -> 0 barcodes, NO exception"


# ---------------------------------------- T8/T9 optional-dependency behavior (subprocess)
BLOCK_ZXING = r'''
import sys
class _Block:
    def find_module(self, name, path=None):
        return self if name == "zxingcpp" or name.startswith("zxingcpp.") else None
    def find_spec(self, name, path=None, target=None):
        if name == "zxingcpp" or name.startswith("zxingcpp."):
            raise ImportError("blocked for test: " + name)
        return None
sys.meta_path.insert(0, _Block())
from proto_clean.vpn.protocols import importers
from proto_clean.vpn.protocols.base import ProtocolError
try:
    importers.decode_qr_image(None)
    print("NO-ERROR-RAISED")
except ProtocolError as e:
    print("PROTOCOLERROR:", e)
'''
BLOCK_SEGNO = r'''
import sys
class _Block:
    def find_spec(self, name, path=None, target=None):
        if name == "segno" or name.startswith("segno."):
            raise ImportError("blocked for test: " + name)
        return None
sys.meta_path.insert(0, _Block())
from proto_clean.vpn.protocols import importers
from proto_clean.vpn.protocols.base import ProtocolError
try:
    importers.make_qr("ss://x@y:1#z", "/dev/null")
    print("NO-ERROR-RAISED")
except ProtocolError as e:
    print("PROTOCOLERROR:", e)
'''


def t8():
    out = subprocess.run([sys.executable, "-c", BLOCK_ZXING], capture_output=True, text=True,
                         cwd=str(Path(__file__).resolve().parent))
    assert out.returncode == 0, f"subprocess failed: {out.stderr[-400:]}"
    assert "PROTOCOLERROR: QR decoding needs zxing-cpp" in out.stdout, out.stdout
    return "zxing-cpp absent -> clean ProtocolError('QR decoding needs zxing-cpp ...')"


def t9():
    out = subprocess.run([sys.executable, "-c", BLOCK_SEGNO], capture_output=True, text=True,
                         cwd=str(Path(__file__).resolve().parent))
    assert out.returncode == 0, f"subprocess failed: {out.stderr[-400:]}"
    assert "PROTOCOLERROR: QR generation needs segno" in out.stdout, out.stdout
    return "segno absent -> clean ProtocolError('QR generation needs segno ...')"


for tid, fn in [("T1 share-link QR round-trip", t1),
                ("T2 long-payload QR round-trip", t2),
                ("T3 random-noise image graceful", t3),
                ("T4 low-quality damaged QR graceful", t4),
                ("T5 damaged QR + 1D-stripe candidates (regression #1205 class)", t5),
                ("T6 malformed image file graceful", t6),
                ("T7 blank image graceful", t7),
                ("T8 optional dep: zxing-cpp absent", t8),
                ("T9 optional dep: segno absent", t9)]:
    check(tid, fn)

print()
print(f"RESULT: {len(PASS)} passed, {len(FAIL)} failed")
if FAIL:
    for n, d in FAIL:
        print(f"  FAILED: {n}: {d}")
    sys.exit(1)
import importlib.metadata as md
print(f"zxing-cpp=={md.version('zxing-cpp')} segno=={md.version('segno')} "
      f"pillow=={md.version('pillow')} python=={sys.version.split()[0]}")
