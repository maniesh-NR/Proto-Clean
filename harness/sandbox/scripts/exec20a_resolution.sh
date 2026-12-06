#!/usr/bin/env bash
# Exec 20A: isolated dependency-resolution experiments (read-only, downloads only,
# nothing installed into any project environment). Results land in /tmp/exec20a-res/.
set -u
OUT=/tmp/exec20a-res
rm -rf "$OUT"; mkdir -p "$OUT"
cd "$OUT"

run() { # label, then pip args
  local label="$1"; shift
  echo "########## $label ##########"
  pip download -q --no-deps -d "$OUT/$label" "$@" 2>&1 | tail -4
  local files
  files=$(ls "$OUT/$label" 2>/dev/null | tr '\n' ' ')
  echo "RESULT: ${files:-<NONE>}"
  echo ""
}

# --- Python 3.10 / cp310 / linux x86_64 (the failed Linux onedir container) ---
run "cp310-linux-range"  --python-version 3.10 --abi cp310 --platform manylinux2014_x86_64 --platform manylinux_2_27_x86_64 --platform manylinux_2_28_x86_64 --only-binary=:all: 'zxing-cpp>=2.1,<3.2'
run "cp310-linux-range-nobinary" --python-version 3.10 --abi cp310 --platform manylinux2014_x86_64 'zxing-cpp>=2.1,<3.2'
run "cp310-linux-pin311" --python-version 3.10 --abi cp310 --platform manylinux2014_x86_64 --platform manylinux_2_27_x86_64 --platform manylinux_2_28_x86_64 --only-binary=:all: 'zxing-cpp==3.1.1'
run "cp310-linux-unpinned" --python-version 3.10 --abi cp310 --platform manylinux2014_x86_64 'zxing-cpp>=2.1'

# --- Python 3.12 / cp312 / linux x86_64 (CI matrix, wheel smoke, flatpak runtime) ---
run "cp312-linux-range"  --python-version 3.12 --abi cp312 --platform manylinux2014_x86_64 --platform manylinux_2_27_x86_64 --platform manylinux_2_28_x86_64 --only-binary=:all: 'zxing-cpp>=2.1,<3.2'
run "cp312-linux-pin311" --python-version 3.12 --abi cp312 --platform manylinux2014_x86_64 --only-binary=:all: 'zxing-cpp==3.1.1'

# --- Python 3.12 win64 (windows-modern release leg) ---
run "cp312-win-range"    --python-version 3.12 --abi cp312 --platform win_amd64 --only-binary=:all: 'zxing-cpp>=2.1,<3.2'
run "cp312-win-pin311"   --python-version 3.12 --abi cp312 --platform win_amd64 --only-binary=:all: 'zxing-cpp==3.1.1'

# --- Python 3.12 macOS arm64 (macOS 11.0-arm64 release leg) ---
run "cp312-mac-arm-range" --python-version 3.12 --abi cp312 --platform macosx_11_0_arm64 --only-binary=:all: 'zxing-cpp>=2.1,<3.2'
run "cp312-mac-arm-pin311" --python-version 3.12 --abi cp312 --platform macosx_11_0_arm64 --only-binary=:all: 'zxing-cpp==3.1.1'

# --- Python 3.10 macOS x86_64 (hypothetical Catalina WITH zxing; actually omitted) ---
run "cp310-mac-x86-range" --python-version 3.10 --abi cp310 --platform macosx_10_15_x86_64 --only-binary=:all: 'zxing-cpp>=2.1,<3.2'

# --- Python 3.8 / cp38 (legacy stack semantics) ---
run "cp38-range-binary"  --python-version 3.8 --abi cp38 --platform manylinux2014_x86_64 --only-binary=:all: 'zxing-cpp>=2.1,<3.2'
run "cp38-range-nobinary" --python-version 3.8 --abi cp38 --platform manylinux2014_x86_64 'zxing-cpp>=2.1,<3.2'
run "cp38-range-nobinary-lower" --python-version 3.8 --abi cp38 --platform manylinux2014_x86_64 'zxing-cpp>=2.1,<3.2' --no-binary=:all:
run "cp38-pin311"        --python-version 3.8 --abi cp38 --platform manylinux2014_x86_64 'zxing-cpp==3.1.1'
run "cp38-pin220"        --python-version 3.8 --abi cp38 --platform manylinux2014_x86_64 --only-binary=:all: 'zxing-cpp==2.2.0'
run "cp38-unpinned-today" --python-version 3.8 --abi cp38 --platform manylinux2014_x86_64 'zxing-cpp>=2.1'

# --- Python 3.13 (runner default; CI does not use, but wheel smoke test env adjacent) ---
run "cp313-linux-range"  --python-version 3.13 --abi cp313 --platform manylinux2014_x86_64 --only-binary=:all: 'zxing-cpp>=2.1,<3.2'
run "cp313-linux-unpinned" --python-version 3.13 --abi cp313 --platform manylinux2014_x86_64 --only-binary=:all: 'zxing-cpp>=2.1'

echo "ALL EXPERIMENTS DONE"
