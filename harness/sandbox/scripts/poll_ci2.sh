#!/bin/bash
# Poll the ci.yml run for a given commit SHA (branch main).
set -u
SHA="$1"
REPO_DIR="/home/z/my-project/download/Proto-Clean"
CRED=$(git -C "$REPO_DIR" remote get-url origin); CRED="${CRED##*://}"; CRED="${CRED%%@*}"
TOKEN="${CRED##*:}"

for i in $(seq 1 80); do
  RESULT=$(curl -s -H "Authorization: Bearer $TOKEN" \
    "https://api.github.com/repos/maniesh-NR/Proto-Clean/actions/runs?head_sha=$SHA&per_page=10" \
    | python3 -c "
import json, sys
data = json.load(sys.stdin)
for r in data.get('workflow_runs', []):
    if r['path'] == '.github/workflows/ci.yml':
        print(r['id'], r['status'], r['conclusion'])
        break
")
  if [ -n "$RESULT" ]; then
    echo "poll $i: $RESULT"
    if echo "$RESULT" | grep -q "completed"; then
      echo "DONE: $RESULT"
      exit 0
    fi
  else
    echo "poll $i: no ci.yml run for $SHA yet"
  fi
  sleep 30
done
echo "TIMEOUT"
exit 1
