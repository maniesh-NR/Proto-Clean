#!/usr/bin/env python3
"""Execution 20 API helper: GET a GitHub API endpoint and save/print it.
Credential-safe: token extracted in-memory from origin remote, never printed.
Run: python3 exec20_api.py <endpoint-path> <outfile-name>
e.g. python3 exec20_api.py actions/runs/47526997265 run_47526997265.json
"""
import json
import os
import re
import subprocess
import sys
import urllib.request
import urllib.error

os.chdir("/home/z/my-project/download/Proto-Clean")

url = subprocess.run(["git", "remote", "get-url", "origin"],
                     capture_output=True, text=True, check=True).stdout
m = re.match(r"https://([^:/@]+):?([^@]*)@github\.com", url)
token = m.group(2)

endpoint = sys.argv[1].lstrip("/")
outname = sys.argv[2]
api = "https://api.github.com/repos/maniesh-NR/Proto-Clean/" + endpoint
req = urllib.request.Request(
    api,
    headers={"Authorization": "Bearer %s" % token,
             "User-Agent": "pc-lead",
             "Accept": "application/vnd.github+json"})
try:
    with urllib.request.urlopen(req, timeout=60) as r:
        status = r.status
        data = r.read()
except urllib.error.HTTPError as e:
    status = e.code
    data = e.read()

outdir = "/home/z/my-project/scripts/exec20_api"
os.makedirs(outdir, exist_ok=True)
outpath = os.path.join(outdir, outname)
with open(outpath, "wb") as f:
    f.write(data)
print("HTTP", status, "->", outpath, "(%d bytes)" % len(data))
