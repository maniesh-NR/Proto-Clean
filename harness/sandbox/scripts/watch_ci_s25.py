#!/usr/bin/env python3
"""Wait for the CI run on a head SHA, then report conclusion + jobs."""
import json
import subprocess
import sys
import time
from pathlib import Path

HEAD = sys.argv[1] if len(sys.argv) > 1 else "d44ee87c107cbc85bf83aa169bbb5506bf59989a"
TOKEN = subprocess.run(
    ["git", "remote", "get-url", "origin"], cwd="/home/z/my-project/cleanroom",
    capture_output=True, text=True).stdout
import re
m = re.search(r"https://[^:]+:([^@]*)@github\.com", TOKEN)
TOKEN = m.group(1)


def api(url):
    r = subprocess.run(
        ["curl", "-s", "-H", f"Authorization: token {TOKEN}", url],
        capture_output=True, text=True)
    return json.loads(r.stdout)


deadline = time.time() + 1500  # 25 min cap
while True:
    runs = api("https://api.github.com/repos/maniesh-NR/Proto-Clean/"
               "actions/runs?head_sha=" + HEAD)
    ws = [w for w in runs.get("workflow_runs", [])
          if w["name"] in ("CI", "ci")]
    if not ws:
        time.sleep(15)
        if time.time() > deadline:
            print("NO RUN FOUND within cap"); sys.exit(1)
        continue
    run = ws[0]
    status, conclusion = run["status"], run.get("conclusion")
    print(f"run {run['id']} status={status} conclusion={conclusion}", flush=True)
    if status == "completed":
        print("RUN_URL", run["html_url"])
        jobs = api(f"https://api.github.com/repos/maniesh-NR/Proto-Clean/"
                   f"actions/runs/{run['id']}/jobs")
        for j in jobs["jobs"]:
            print(f"  {j['name']}: {j['conclusion']} "
                  f"(started {j['started_at'][11:19]}, "
                  f"ended {j['completed_at'][11:19] if j['completed_at'] else '-'})")
        sys.exit(0 if conclusion == "success" else 2)
    time.sleep(45)
    if time.time() > deadline:
        print("TIMEOUT waiting for completion"); sys.exit(1)
