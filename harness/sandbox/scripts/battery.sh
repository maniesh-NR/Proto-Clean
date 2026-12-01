#!/usr/bin/env bash
# Serial stage-boundary verification battery for a given commit SHA.
# Usage: nohup bash battery.sh <label> <sha> &
# Holds the global sandbox lock for the whole run (suites/matrices are serial-only).
set -u
LABEL="$1"
SHA="$2"
PC=/home/z/my-project/download/Proto-Clean
LOG=/tmp/battery-$LABEL.log
cd "$PC" || exit 1
{
  echo "=== BATTERY $LABEL @ $SHA start $(date -u +%H:%M:%S)"
  git checkout --detach "$SHA" 2>&1 | tail -1
  git status --short | head -3
  exec 9>/tmp/pc-sandbox-backup.lock
  flock 9
  echo '--- full suite (python -m pytest -q -p no:asyncio):'
  python -m pytest -q -p no:asyncio 2>&1 | tail -8
  echo '--- integrity:'
  python -m pytest -q tests/test_harness_integrity.py 2>&1 | tail -4
  echo '--- matrices v5..v10:'
  for m in v5 v6 v7 v8 v9 v10; do
    echo "[matrix $m]"
    bash harness/backups/matrices/verify_backup_$m.sh 2>&1 | tail -4
  done
  echo "=== BATTERY $LABEL end $(date -u +%H:%M:%S)"
} > "$LOG" 2>&1
