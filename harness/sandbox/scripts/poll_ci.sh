#!/usr/bin/env bash
# Poll CI runs for a given head SHA on Proto-Clean (ci.yml path filter only).
# Usage: poll_ci.sh <sha> [max_wait_seconds]
set -u
REPO=/home/z/my-project/download/Proto-Clean
SHA="${1:?usage: poll_ci.sh <sha> [max_wait]}"
MAX_WAIT="${2:-1500}"
TOKEN=$(git -C "$REPO" remote get-url origin | sed -E 's#https://([^:/@]+):?([^@]*)@github\.com.*#\2#')
API="https://api.github.com/repos/maniesh-NR/Proto-Clean"
ELAPSED=0
while [ $ELAPSED -lt $MAX_WAIT ]; do
  RUNS=$(curl -s -H "Authorization: token $TOKEN" "$API/actions/runs?head_sha=$SHA&per_page=20")
  STATUS=$(echo "$RUNS" | python3 -c "
import json,sys
d=json.load(sys.stdin)
for r in d.get('workflow_runs',[]):
    if r['path']=='.github/workflows/ci.yml':
        print(r['id'], r['status'], r['conclusion'])
        break
")
  if [ -n "$STATUS" ]; then
    RUNID=$(echo "$STATUS" | awk '{print $1}')
    ST=$(echo "$STATUS" | awk '{print $2}')
    CON=$(echo "$STATUS" | awk '{print $3}')
    echo "[t=${ELAPSED}s] run $RUNID status=$ST conclusion=$CON"
    if [ "$ST" = "completed" ]; then
      # list individual jobs
      curl -s -H "Authorization: token $TOKEN" "$API/actions/runs/$RUNID/jobs?per_page=20" | python3 -c "
import json,sys
d=json.load(sys.stdin)
ok=0; tot=0
for j in d.get('jobs',[]):
    tot+=1
    if j['conclusion']=='success': ok+=1
    print(j['id'], j['name'], j['conclusion'])
print(f'TOTAL {ok}/{tot} success')
"
      exit 0
    fi
  else
    echo "[t=${ELAPSED}s] no ci.yml run for $SHA yet"
  fi
  sleep 60
  ELAPSED=$((ELAPSED+60))
done
echo "TIMEOUT after ${MAX_WAIT}s"
exit 1
