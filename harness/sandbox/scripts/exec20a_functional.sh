#!/usr/bin/env bash
# Exec 20A: isolated functional test of zxing-cpp 3.1.1 on Python 3.12 (sandbox),
# replicating Proto-Clean's exact usage pattern: segno QR -> PNG -> PIL ->
# zxingcpp.read_barcodes(image) with default options. Nothing here touches the
# repository or the project venv.
set -e
VENV=/tmp/exec20a-venv
rm -rf "$VENV"
python3 -m venv "$VENV"
"$VENV/bin/pip" install -q --upgrade pip
"$VENV/bin/pip" install -q 'zxing-cpp==3.1.1' segno pillow
"$VENV/bin/pip" show zxing-cpp | head -2
"$VENV/bin/python" - <<'EOF'
import io
import segno
import zxingcpp
from PIL import Image

print("zxingcpp file:", zxingcpp.__file__)
ver = getattr(zxingcpp, "__version__", None)
print("zxingcpp __version__:", ver)

# Proto-Clean's exact pattern: make_qr writes a PNG; decode_qr_file opens with
# PIL and calls zxingcpp.read_barcodes(image) with DEFAULT options.
def roundtrip(payload: str) -> str:
    qr = segno.make(payload, error='m')
    buf = io.BytesIO()
    qr.save(buf, kind='png', scale=10, border=4)
    buf.seek(0)
    img = Image.open(buf)
    results = zxingcpp.read_barcodes(img)   # default options — app's exact call
    texts = [r.text for r in results if r.text]
    assert len(texts) == 1, f"expected 1 barcode, got {texts}"
    return texts[0]

# 1. plain share link (like TestQrInterop QR_PROFILES)
link = "hysteria2://auth@h.io:443/?sni=h.io&insecure=1&obfs=salamander&obfs-password=salt#my-exit"
assert roundtrip(link) == link, "plain link roundtrip FAILED"
print("PASS: plain share-link QR roundtrip")

# 2. long chain URL (like test_chain_url_survives_qr_roundtrip)
proto_url = "hysteria2://auth@h.io:443/?sni=h.io&insecure=1&obfs=salamander&obfs-password=salt#my-exit"
chain = "warp://" + proto_url.replace("://", "%3A%2F%2F", 1) if False else \
    "chain://" + proto_url  # representative long payload
long_payload = proto_url + "&x=" + "a" * 120  # stress the payload length
assert roundtrip(long_payload) == long_payload, "long payload roundtrip FAILED"
print("PASS: long-payload QR roundtrip")

# 3. damaged / noisy image — the #1205 regression input class (blurred PDF417
#    candidates). We cannot fabricate a PDF417 trigger without the reporter's
#    frames, but we CAN verify a *garbage* image raises no exception with
#    default options on 3.1.1 (graceful 'no barcodes' path).
import random
random.seed(1234)
noise = Image.new("L", (320, 160))
noise.putdata([random.randrange(256) for _ in range(320 * 160)])
res = zxingcpp.read_barcodes(noise)
print("PASS: random-noise image ->", len(res), "barcodes (no exception)")

# 4. damaged QR (crop + scale artifacts) — still no exception
qr = segno.make("https://example.com/ok", error='m')
buf = io.BytesIO(); qr.save(buf, kind='png', scale=4, border=2); buf.seek(0)
img = Image.open(buf)
lowres = img.resize((max(1, img.width // 6), max(1, img.height // 6)))
res = zxingcpp.read_barcodes(lowres)
print("PASS: low-res damaged QR ->", len(res), "barcodes (no exception)")

print("ALL ISOLATED FUNCTIONAL TESTS PASSED on zxing-cpp 3.1.1 / Python 3.12")
EOF
