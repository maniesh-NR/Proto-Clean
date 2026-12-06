#!/bin/bash
# GitHub API helper for Proto-Clean execution sessions.
# Extracts the credential from the git remote URL and calls the API.
# NEVER prints the token itself; output is the API response only.
set -euo pipefail
REPO_URL=$(git -C /home/z/my-project/download/Proto-Clean remote get-url origin)
CRED=$(echo "$REPO_URL" | sed -E 's#https://([^@]+)@.*#\1#')
TOKEN=${CRED#*:}
curl -s --max-time 60 -H "Authorization: token $TOKEN" -H "Accept: application/vnd.github+json" "$@"
