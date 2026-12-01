#!/usr/bin/env python3
"""Re-run a failed GitHub Actions job via the API.
Run: python3 ci_rerun.py <job_id>
"""
import os
import re
import subprocess
import urllib.request
import urllib.error

os.chdir("/home/z/my-project/download/Proto-Clean")

url = subprocess.run(["git", "remote", "get-url", "origin"],
                     capture_output=True, text=True, check=True).stdout
m = re.match(r"https://([^:/@]+):?([^@]*)@github\.com", url)
token = m.group(2)

job = os.environ["JOB"]
req = urllib.request.Request(
    "https://api.github.com/repos/maniesh-NR/Proto-Clean/"
    "actions/jobs/%s/rerun" % job,
    data=b"",
    headers={"Authorization": "Bearer %s" % token,
             "User-Agent": "pc-lead",
             "Accept": "application/vnd.github+json"},
    method="POST")
try:
    with urllib.request.urlopen(req) as r:
        print("rerun requested:", r.status)
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read().decode()[:300])
