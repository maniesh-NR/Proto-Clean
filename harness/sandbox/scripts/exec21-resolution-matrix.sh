#!/bin/bash
# Execution 21 - dependency resolution matrix (isolated, non-destructive).
# pip download experiments to /tmp only; nothing installed into the project env.
set -uo pipefail
PY=python3
BASE=/tmp/exec21-res
mkdir -p "$BASE"

echo "pip: $($PY -m pip --version 2>&1)"
echo ""

run_exp() {
  local name="$1"; local expect="$2"; shift 2
  local dir="$BASE/$name"
  rm -rf "$dir"; mkdir -p "$dir"
  echo "=== $name | expect: $expect"
  ( cd "$dir" && $PY -m pip download --no-cache-dir "$@" >"$dir/log.txt" 2>&1 )
  local rc=$?
  local saved
  saved=$(find "$dir" -maxdepth 1 -type f ! -name log.txt -printf '%f ' 2>/dev/null)
  echo "    exit=$rc  files: ${saved:-<none>}"
  grep -E "^(Saved|Downloading|ERROR|Could not)" "$dir/log.txt" | tail -3 | sed 's/^/    | /'
  echo ""
}

# --- PyPI metadata check (fresh, post-Exec-20A) ---
META="$BASE/pypi-meta.json"
curl -s --max-time 60 https://pypi.org/pypi/zxing-cpp/json -o "$META"
echo "=== PyPI metadata (fetched $(date -u +%FT%TZ))"
echo "info.version (latest): $(jq -r '.info.version' "$META")"
echo "versions published: $(jq -r '.releases | keys | join(" ")' "$META")"
for v in 2.2.0 3.1.1 3.2.0 3.2.0.post1 3.2.1; do
  echo "[$v] requires_python=$(jq -r ".releases[\"$v\"][0].requires_python" "$META") wheels=$(jq -r "[.releases[\"$v\"][] | select(.packagetype==\"bdist_wheel\") | .filename] | length" "$META")"
  jq -r ".releases[\"$v\"][] | select(.packagetype==\"bdist_wheel\") | .filename | select(test(\"cp310|cp38\"))" "$META" | sed 's/^/    /'
done
echo ""

LINUX_PLATS=(--platform manylinux_2_28_x86_64 --platform manylinux_2_27_x86_64 --platform manylinux2014_x86_64 --platform manylinux_2_17_x86_64)

# X1: capped, cp310 Linux (release container), wheels-only
run_exp X1 "3.1.1 cp310 manylinux wheel" --no-deps "${LINUX_PLATS[@]}" \
  --python-version 3.10 --abi cp310 --only-binary=:all: 'zxing-cpp>=2.1,<3.2'

# X2: capped, cp310 Linux, sdist allowed (proves no source build attempted)
run_exp X2 "3.1.1 wheel (not sdist)" --no-deps --platform manylinux_2_28_x86_64 \
  --python-version 3.10 --abi cp310 'zxing-cpp>=2.1,<3.2'

# X3: UNPINNED (old declaration), cp310 Linux, sdist allowed -> reproduces the release failure
run_exp X3 "3.2.1 sdist (failure reproduction)" --no-deps --platform manylinux_2_28_x86_64 \
  --python-version 3.10 --abi cp310 'zxing-cpp>=2.1'

# X4: FULL modified requirements.txt + pyinstaller, cp310 Linux, wheels-only (the release pip line)
run_exp X4 "all deps resolve to wheels incl zxing-cpp 3.1.1" "${LINUX_PLATS[@]}" \
  --python-version 3.10 --abi cp310 --only-binary=:all: \
  -r /home/z/my-project/download/Proto-Clean/requirements.txt pyinstaller

# X5: capped, cp312 win_amd64 (Windows modern)
run_exp X5 "3.1.1 cp312-abi3 win_amd64 wheel" --no-deps --platform win_amd64 \
  --python-version 3.12 --abi cp312 --only-binary=:all: 'zxing-cpp>=2.1,<3.2'

# X6: capped, cp312 macosx_11_0_arm64 (macOS modern)
run_exp X6 "3.1.1 cp312-abi3 macosx_11_0_arm64 wheel" --no-deps --platform macosx_11_0_arm64 \
  --python-version 3.12 --abi cp312 --only-binary=:all: 'zxing-cpp>=2.1,<3.2'

# X7: capped, cp313 macosx_11_0_arm64 (macOS modern, Python 3.13)
run_exp X7 "3.1.1 wheel via abi3" --no-deps --platform macosx_11_0_arm64 \
  --python-version 3.13 --abi cp313 --only-binary=:all: 'zxing-cpp>=2.1,<3.2'

# X8: capped, cp312 Linux (CI test matrix + wheel smoke legs)
run_exp X8 "3.1.1 cp312-abi3 manylinux wheel" --no-deps "${LINUX_PLATS[@]}" \
  --python-version 3.12 --abi cp312 --only-binary=:all: 'zxing-cpp>=2.1,<3.2'

# X9: capped general declaration on cp38, sdist allowed (py3.8 consumer semantics)
run_exp X9 "2.3.0 sdist (NOT 3.1.1 - 3.8 not forced)" --no-deps --platform win_amd64 \
  --python-version 3.8 --abi cp38 'zxing-cpp>=2.1,<3.2'

# X10: capped, cp38 win_amd64, wheels-only (what a 3.8 user gets from wheels)
run_exp X10 "2.2.0 cp38 wheel" --no-deps --platform win_amd64 \
  --python-version 3.8 --abi cp38 --only-binary=:all: 'zxing-cpp>=2.1,<3.2'

# X11a/X11b: the UNCHANGED legacy pin ==2.2.0 on both Windows legacy arches
run_exp X11a "2.2.0 cp38 win32 wheel (pin intact)" --no-deps --platform win32 \
  --python-version 3.8 --abi cp38 --only-binary=:all: 'zxing-cpp==2.2.0'
run_exp X11b "2.2.0 cp38 win_amd64 wheel (pin intact)" --no-deps --platform win_amd64 \
  --python-version 3.8 --abi cp38 --only-binary=:all: 'zxing-cpp==2.2.0'

echo "=== static checks (dependency-strategy invariants)"
cd /home/z/my-project/download/Proto-Clean
echo "requirements.txt line 8:        $(sed -n '8p' requirements.txt)"
echo "pyproject zxing line:           $(grep zxing pyproject.toml)"
echo "pyproject requires-python:      $(grep requires-python pyproject.toml)"
echo "windows legacy pin:             $(grep zxing packaging/windows/requirements-legacy.txt)"
echo "macos legacy zxing entries:     $(grep -c zxing packaging/macos/requirements-legacy.txt) (expect 0 = intentional omission)"
echo "flatpak vendor list has zxing:  $(grep -c zxing packaging/flatpak/app.protoclean.ProtoClean.json) hits in manifest"
echo "git diff file list:             $(git diff --name-only | tr '\n' ' ')"
