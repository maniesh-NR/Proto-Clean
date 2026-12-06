#!/bin/bash
# Preflight workflow-run verification for Execution 22.
# Extracts PAT from git remote (never prints it) and queries run conclusions.
set -u
REPO_DIR=/home/z/my-project/download/Proto-Clean
CRED=$(git -C "$REPO_DIR" remote get-url origin | sed -E 's#https://([^@]+)@.*#\1#')
# Handle both "token" and "user:token" credential shapes; never print it.
case "$CRED" in
  *:*) TOKEN="${CRED##*:}" ;;
  *)   TOKEN="$CRED" ;;
esac
API="https://api.github.com/repos/maniesh-NR/Proto-Clean/actions/runs"

for RUN in 47624290517 47623837172 47526997265; do
  echo "=== Run $RUN ==="
  curl -s -H "Authorization: token $TOKEN" "$API/$RUN" \
    | python3 -c '
import json,sys
d=json.load(sys.stdin)
print("name:", d.get("name"))
print("event:", d.get("event"))
print("status:", d.get("status"))
print("conclusion:", d.get("conclusion"))
print("head_sha:", d.get("head_sha"))
print("head_branch:", d.get("head_branch"))
print("path:", d.get("path"))
print("run_attempt:", d.get("run_attempt"))
print("created_at:", d.get("created_at"))
print("updated_at:", d.get("updated_at"))
print("html_url:", d.get("html_url"))
'
  echo ""
done
