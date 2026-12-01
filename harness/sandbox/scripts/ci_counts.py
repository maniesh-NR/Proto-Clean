#!/usr/bin/env python3
"""Fetch per-leg pytest counts for a set of GitHub Actions job IDs.
The CI token is extracted from the origin remote URL and used only
in-memory (never printed). Run: python3 ci_counts.py <job_id>...
"""
import os
import re
import subprocess
import urllib.request

os.chdir("/home/z/my-project/download/Proto-Clean")

url = subprocess.run(["git", "remote", "get-url", "origin"],
                     capture_output=True, text=True, check=True).stdout
m = re.match(r"https://([^:/@]+):?([^@]*)@github\.com", url)
assert m, "no token in origin url"
token = m.group(2)

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


opener = urllib.request.build_opener(NoRedirect)

for job in os.environ.get("JOBS", "").split():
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
                # the signed log URL must be fetched WITHOUT auth
                with urllib.request.urlopen(urllib.request.Request(
                        e.headers["Location"],
                        headers={"User-Agent": "pc-lead"})) as r:
                    log = r.read().decode("utf-8", "replace")
            else:
                raise
    except Exception as e:
        print("job %s: ERROR %s" % (job, e))
        continue
    hits = [ln for ln in log.splitlines() if " passed" in ln]
    print("job %s: %s" % (job, hits[-1].strip() if hits else "no count line"))
