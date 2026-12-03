#!/usr/bin/env python3
"""Execution 10 — CI verification for the pushed commit (REST API, no gh).

Token is read from the git remote config and used WITHOUT printing it.
Polls the workflow run for the current HEAD until completed, then prints
the run summary and per-job conclusions. Exit 0 only on 7/7 success.
"""
import json
import re
import subprocess
import sys
import time
import urllib.request

REPO = "maniesh-NR/Proto-Clean"


def sh(*args):
    return subprocess.run(args, capture_output=True, text=True,
                          check=True).stdout.strip()


def api(url, token):
    req = urllib.request.Request(url, headers={
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github+json",
    })
    with urllib.request.urlopen(req) as r:
        return json.load(r)


head = sh("git", "-C", "/home/z/my-project/cleanroom", "rev-parse", "HEAD")
remote = sh("git", "-C", "/home/z/my-project/cleanroom", "config",
            "--get", "remote.origin.url")
m = re.match(r"https://[^:]+:([^@]+)@", remote)
if not m:
    sys.exit("could not parse token from remote URL (not printed)")
token = m.group(1)

print(f"head: {head}")

for i in range(1, 61):
    d = api(f"https://api.github.com/repos/{REPO}/actions/runs?head_sha={head}",
            token)
    runs = d.get("workflow_runs", [])
    if not runs:
        print(f"poll {i}: no run yet — sleeping 30s")
        time.sleep(30)
        continue
    r = runs[0]
    if r["status"] != "completed":
        print(f"poll {i}: run {r['id']} status={r['status']} — sleeping 30s")
        time.sleep(30)
        continue
    print(f"run_id={r['id']} name={r['name']} event={r['event']}")
    print(f"head_sha={r['head_sha']}")
    print(f"conclusion={r['conclusion']}")
    print(f"url={r['html_url']}")
    print("--- jobs ---")
    jd = api(f"https://api.github.com/repos/{REPO}/actions/runs/{r['id']}/jobs",
             token)
    jobs = jd["jobs"]
    print(f"total_jobs={jd['total_count']}")
    for j in jobs:
        print(f"  {j['conclusion'] or j['status']:>10}  {j['name']}")
    ok = (jd["total_count"] == 7
          and all(j["conclusion"] == "success" for j in jobs))
    print("CI_VERDICT:", "7/7 SUCCESS" if ok else "NOT 7/7 — INVESTIGATE")
    sys.exit(0 if ok else 1)

print("TIMEOUT waiting for CI completion")
sys.exit(1)
