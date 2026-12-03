#!/bin/bash
# Execution 6 - Phase D: per-job verification of the three PR-head CI runs.
cd /home/z/my-project/download/Proto-Clean
TOKEN=$(git remote get-url origin | sed -E 's#https://([^:/@]+):?([^@]*)@github\.com.*#\2#')
API="https://api.github.com"
REPO="maniesh-NR/Proto-Clean"
OUT=/home/z/my-project/scripts/exec6_api
mkdir -p "$OUT"

for run in 47065015819 47066126281 47066889928; do
  curl -s -H "Authorization: token $TOKEN" \
       "$API/repos/$REPO/actions/runs/$run/jobs?per_page=50" -o "$OUT/jobs_${run}.json"
done

python3 - <<'EOF'
import json, os
out = "/home/z/my-project/scripts/exec6_api"
for run in (47065015819, 47066126281, 47066889928):
    data = json.load(open(os.path.join(out, f"jobs_{run}.json")))
    print(f"=== run {run}: {data['total_count']} jobs ===")
    mac_jobs = []
    for j in data["jobs"]:
        print(f"  {j['conclusion']:>8} | {j['name']}  (id={j['id']}, {j['started_at']} -> {j['completed_at']})")
        if "macos" in j["name"]:
            mac_jobs.append(j["id"])
    print(f"  macOS job ids: {mac_jobs}")
    with open(os.path.join(out, f"mac_ids_{run}.txt"), "w") as f:
        f.write("\n".join(str(i) for i in mac_jobs))
EOF
