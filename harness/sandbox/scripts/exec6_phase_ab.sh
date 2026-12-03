#!/bin/bash
# Execution 6 - Phase A/B: remote GitHub state via API (token never printed).
cd /home/z/my-project/download/Proto-Clean
TOKEN=$(git remote get-url origin | sed -E 's#https://([^:/@]+):?([^@]*)@github\.com.*#\2#')
API="https://api.github.com"
REPO="maniesh-NR/Proto-Clean"
OUT=/home/z/my-project/scripts/exec6_api
mkdir -p "$OUT"

api() {  # api <endpoint> <outfile>
  curl -s -H "Authorization: token $TOKEN" -H "Accept: application/vnd.github+json" \
       "$API/$1" -o "$OUT/$2"
}

# 1. Branch protection on main
api "repos/$REPO/branches/main/protection" branch_protection.json
echo "branch_protection http code check:"
curl -s -o /dev/null -w "%{http_code}\n" -H "Authorization: token $TOKEN" \
     "$API/repos/$REPO/branches/main/protection"

# 2. Branch info (required_status_checks view via branch endpoint)
api "repos/$REPO/branches/main" branch_main.json

# 3. PR reviews
api "repos/$REPO/pulls/10/reviews" pr10_reviews.json

# 4. The three historical PR runs - head SHA, status, conclusion
for run in 47065015819 47066126281 47066889928; do
  api "repos/$REPO/actions/runs/$run" "run_${run}.json"
done

# 5. Check runs for the PR head commit
api "repos/$REPO/commits/e821dff0833207d3059ea8a82829a4119de1f6f1/check-runs" head_check_runs.json

# 6. Recent workflow runs on the PR branch (to see everything that ran on e821dff)
api "repos/$REPO/actions/runs?head_sha=e821dff0833207d3059ea8a82829a4119de1f6f1&per_page=20" head_runs.json

echo "--- summaries ---"
python3 - <<'EOF'
import json, glob, os
out = "/home/z/my-project/scripts/exec6_api"
def load(name):
    p = os.path.join(out, name)
    return json.load(open(p)) if os.path.exists(p) else None

bp = load("branch_protection.json")
print("branch protection:", json.dumps(bp)[:300] if bp else None)

bm = load("branch_main.json")
if bm and "commit" in bm:
    print("branch main:", bm["name"], bm["commit"]["sha"][:12],
          "protected:", bm.get("protected"))

reviews = load("pr10_reviews.json") or []
print("PR10 reviews:", len(reviews))
for r in reviews:
    print("  -", r.get("user", {}).get("login"), r.get("state"), r.get("submitted_at"))

for run in (47065015819, 47066126281, 47066889928):
    r = load(f"run_{run}.json")
    if r and "id" in r:
        print(f"run {run}: head_sha={r['head_sha'][:12]} event={r.get('event')} "
              f"branch={r.get('head_branch')} status={r.get('status')} "
              f"conclusion={r.get('conclusion')} url={r.get('html_url')}")
    else:
        print(f"run {run}: NOT FOUND / error:", json.dumps(r)[:200] if r else None)

cr = load("head_check_runs.json")
if cr and "check_runs" in cr:
    print(f"head check-runs: {cr['total_count']}")
    for c in cr["check_runs"]:
        print(f"  - {c['name']}: {c['status']}/{c['conclusion']} run_id={c.get('check_suite',{}).get('id')}")

hr = load("head_runs.json")
if hr and "workflow_runs" in hr:
    print(f"workflow runs on head e821dff: {hr['total_count']}")
    for w in hr["workflow_runs"]:
        print(f"  - {w['id']} {w['name'][:40]} event={w['event']} status={w['status']} "
              f"conclusion={w['conclusion']} created={w['created_at']}")
EOF
