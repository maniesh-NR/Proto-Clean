#!/bin/bash
# Execution 6 - Phase D: macOS job logs -> pytest summary + regression-test presence.
cd /home/z/my-project/download/Proto-Clean
TOKEN=$(git remote get-url origin | sed -E 's#https://([^:/@]+):?([^@]*)@github\.com.*#\2#')
API="https://api.github.com"
REPO="maniesh-NR/Proto-Clean"
OUT=/home/z/my-project/scripts/exec6_api

declare -A RUNS=( [144109669051]=47065015819 [144113472543]=47066126281 [144116104374]=47066889928 )
for job in 144109669051 144113472543 144116104374; do
  run=${RUNS[$job]}
  curl -sL -H "Authorization: token $TOKEN" "$API/repos/$REPO/actions/jobs/$job/logs" -o "$OUT/macos_${run}.log"
  echo "=== run $run (macOS job $job): $(wc -c < "$OUT/macos_${run}.log") bytes ==="
  echo "--- pytest summary lines:"
  grep -E "passed|failed|error" "$OUT/macos_${run}.log" | grep -E "^.*[0-9]+ (passed|failed)" | tail -3
  echo "--- reversed-order / arrival-order test names present:"
  grep -E "test_reversed_handshake_order_registers_both_members|test_member_one_first_creates_session|test_invalid_first_member_index_creates_no_session|test_joiner_destination_host_mismatch_rejected|test_two_adapters_distinct_source_ips" "$OUT/macos_${run}.log" | sed 's/^[[:space:]]*//' | sort -u | head -10
  echo "--- PASSED-count sanity (bond-related PASSED lines):"
  grep -cE "PASSED tests/test_(bondserver|bond_desktop)" "$OUT/macos_${run}.log" || true
done
