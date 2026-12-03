#!/usr/bin/env bash
# Execution 10 — CI verification for the pushed commit (REST API, no gh).
# Token is read from the git remote config and used WITHOUT printing it.
set -euo pipefail
cd /home/z/my-project/cleanroom

HEAD_SHA="$(git rev-parse HEAD)"
REMOTE_URL="$(git config --get remote.origin.url)"
TOKEN="$(printf '%s' "$REMOTE_URL" | sed -E 's#https://[^:]+:([^@]+)@.*#\1#')"
REPO="maniesh-NR/Proto-Clean"

echo "head: $HEAD_SHA"

# Poll the workflow runs for this head SHA until completed (max ~15 min).
for i in $(seq 1 60); do
  RUN_JSON="$(curl -s -H "Authorization: token $TOKEN" \
    "https://api.github.com/repos/$REPO/actions/runs?head_sha=$HEAD_SHA")"
  STATUS="$(printf '%s' "$RUN_JSON" | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["workflow_runs"][0]["status"] if d.get("workflow_runs") else "none")')"
  if [ "$STATUS" = "completed" ]; then
    printf '%s' "$RUN_JSON" | python3 -c '
import json, sys
d = json.load(sys.stdin)
r = d["workflow_runs"][0]
print(f"run_id={r[\"id\"]} name={r[\"name\"]} event={r[\"event\"]}")
print(f"head_sha={r[\"head_sha\"]}")
print(f"conclusion={r[\"conclusion\"]}")
print(f"url={r[\"html_url\"]}")
'
    RUN_ID="$(printf '%s' "$RUN_JSON" | python3 -c 'import json,sys; print(json.load(sys.stdin)["workflow_runs"][0]["id"])')"
    echo "--- jobs ---"
    curl -s -H "Authorization: token $TOKEN" \
      "https://api.github.com/repos/$REPO/actions/runs/$RUN_ID/jobs" | python3 -c '
import json, sys
d = json.load(sys.stdin)
jobs = d["jobs"]
print(f"total_jobs={d[\"total_count\"]}")
for j in jobs:
    print(f"  {j[\"conclusion\"]:>8}  {j[\"name\"]}")
ok = all(j["conclusion"] == "success" for j in jobs) and d["total_count"] == 7
print("CI_VERDICT:", "7/7 SUCCESS" if ok else "NOT 7/7 — INVESTIGATE")
'
    exit 0
  fi
  echo "poll $i: status=$STATUS — sleeping 30s"
  sleep 30
done
echo "TIMEOUT waiting for CI completion"
exit 1
