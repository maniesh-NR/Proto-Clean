#!/bin/bash
# Poll CI on a given head SHA until completed; print run info (token never printed).
set -u
REPO_DIR=/home/z/my-project/download/Proto-Clean
SHA="$1"
MAX_WAIT="${2:-1500}"   # seconds
CRED=$(git -C "$REPO_DIR" remote get-url origin | sed -E 's#https://([^@]+)@.*#\1#')
case "$CRED" in *:*) TOKEN="${CRED##*:}" ;; *) TOKEN="$CRED" ;; esac
API="https://api.github.com/repos/maniesh-NR/Proto-Clean/actions/runs"
START=$(date +%s)
while true; do
  JSON=$(curl -s -H "Authorization: token $TOKEN" "$API?head_sha=$SHA&per_page=10")
  INFO=$(printf '%s' "$JSON" | python3 -c '
import json,sys
d=json.load(sys.stdin)
for r in d.get("workflow_runs", []):
    if r.get("head_sha","").startswith(sys.argv[1]) and r.get("path","").endswith("ci.yml"):
        print(r["id"], r["status"], r["conclusion"])
        break
' "$SHA")
  if [ -n "$INFO" ]; then
    set -- $INFO
    RUN_ID="$1"; STATUS="$2"; CONCLUSION="${3:-}"
    echo "ci.yml run $RUN_ID: status=$STATUS conclusion=${CONCLUSION:-running}"
    if [ "$STATUS" = "completed" ]; then
      exit 0
    fi
  else
    echo "no ci.yml run found yet for $SHA"
  fi
  NOW=$(date +%s)
  if [ $((NOW - START)) -gt "$MAX_WAIT" ]; then
    echo "TIMEOUT after $MAX_WAIT s"
    exit 1
  fi
  sleep 30
done
