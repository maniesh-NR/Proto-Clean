#!/usr/bin/env python3
"""Fetch a CI job log and print the failure region (FAILED lines and
surrounding context). Run: python3 ci_fail.py <job_id>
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


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


opener = urllib.request.build_opener(NoRedirect)
req = urllib.request.Request(
    "https://api.github.com/repos/maniesh-NR/Proto-Clean/"
    "actions/jobs/%s/logs" % job,
    headers={"Authorization": "Bearer %s" % token,
             "User-Agent": "pc-lead"})
try:
    try:
        with opener.open(req) as r:
            log = r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        if e.code in (301, 302, 303, 307) and e.headers.get("Location"):
            with urllib.request.urlopen(urllib.request.Request(
                    e.headers["Location"],
                    headers={"User-Agent": "pc-lead"})) as r:
                log = r.read().decode("utf-8", "replace")
        else:
            raise
except Exception as e:
    print("ERROR", e)
    raise SystemExit(1)

lines = log.splitlines()
failed_idx = [i for i, ln in enumerate(lines) if "FAILED" in ln
              or ln.startswith("ERROR") or "short test summary" in ln]
print("--- FAILED/error lines:")
for i in failed_idx[:20]:
    print(lines[i][:240])
if failed_idx:
    lo = max(0, failed_idx[0] - 25)
    print("--- context around first failure:")
    for ln in lines[lo:failed_idx[0] + 8]:
        print(ln[:240])
else:
    hits = [ln for ln in lines if " passed" in ln or "failed" in ln.lower()]
    print("--- tail lines:")
    for ln in hits[-10:]:
        print(ln[:240])
