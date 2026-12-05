#!/bin/bash
# Poll the GitHub Actions run for a given commit SHA (branch main).
# Token extracted from the git remote per 02-lessons.md — never printed.
set -u
SHA="$1"
REPO_DIR="/home/z/my-project/download/Proto-Clean"
CRED=$(git -C "$REPO_DIR" remote get-url origin); CRED="${CRED##*://}"; CRED="${CRED%%@*}"
TOKEN="${CRED##*:}"

for i in $(seq 1 60); do
  RUN=$(curl -s -H "Authorization: Bearer $TOKEN" \
    "https://api.github.com/repos/maniesh-NR/Proto-Clean/actions/runs?branch=main&per_page=5" \
    | python3 -c "
import json, sys
data = json.load(sys.stdin)
for r in data.get('workflow_runs', []):
    if r['head_sha'] == '$SHA':
        print(r['id'], r['status'], r['conclusion'], r['name'])
        break
")
  if [ -n "$RUN" ]; then
    echo "poll $i: $RUN"
    STATUS=$(echo "$RUN" | awk '{print $2}')
    if [ "$STATUS" = "completed" ]; then
      echo "DONE: $RUN"
      exit 0
    fi
  else
    echo "poll $i: no run for $SHA yet"
  fi
  sleep 30
done
echo "TIMEOUT waiting for run completion"
exit 1
