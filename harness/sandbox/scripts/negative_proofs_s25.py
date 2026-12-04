#!/usr/bin/env python3
"""S2.5 negative proofs: three planted manifests, each must FAIL the
new integrity lane, then restore + verify."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/z/my-project/cleanroom")
MANIFEST = ROOT / "packaging/flatpak/app.protoclean.ProtoClean.json"
GOOD = Path("/tmp/manifest.good.json")
LANE = "tests/test_harness_integrity.py::test_flatpak_manifest_finish_args_carry_dconf_talk_name"


def run_lane():
    r = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:asyncio", LANE],
        cwd=ROOT, capture_output=True, text=True)
    return r.returncode, r.stdout.strip().splitlines()[-1]


# baseline: the good manifest passes
shutil.copy(MANIFEST, GOOD)
rc, line = run_lane()
print(f"BASELINE (good manifest): rc={rc} :: {line}")
assert rc == 0

# Plant A: talk-name removed
text = GOOD.read_text(encoding="utf-8")
MANIFEST.write_text(text.replace('    "--talk-name=ca.desrt.dconf",\n', ''),
                    encoding="utf-8")
rc, line = run_lane()
print(f"PLANT A (no talk-name):   rc={rc} :: {line}")
a_failed = rc != 0
shutil.copy(GOOD, MANIFEST)

# Plant B: invalid JSON (unterminated string)
MANIFEST.write_text(text.replace('"app-id": "app.protoclean.ProtoClean"',
                                 '"app-id": "app.protoclean.ProtoClean'),
                    encoding="utf-8")
# make it actually invalid: drop a closing quote+comma on that line
MANIFEST.write_text(text.replace('"app-id": "app.protoclean.ProtoClean",',
                                 '"app-id": "app.protoclean.ProtoClean,'),
                    encoding="utf-8")
rc, line = run_lane()
print(f"PLANT B (invalid JSON):   rc={rc} :: {line}")
b_failed = rc != 0
shutil.copy(GOOD, MANIFEST)

# Plant C: extra permission (broadened surface)
m = json.loads(text)
m["finish-args"].insert(0, "--filesystem=host")
MANIFEST.write_text(json.dumps(m, indent=2, ensure_ascii=False) + "\n",
                    encoding="utf-8")
rc, line = run_lane()
print(f"PLANT C (extra perm):     rc={rc} :: {line}")
c_failed = rc != 0
shutil.copy(GOOD, MANIFEST)

# restore verification: byte-identical to the good copy
restored = MANIFEST.read_bytes() == GOOD.read_bytes()
print(f"RESTORED byte-identical: {restored}")
print(f"RESULTS: A_failed={a_failed} B_failed={b_failed} "
      f"C_failed={c_failed} restored={restored}")
sys.exit(0 if (a_failed and b_failed and c_failed and restored) else 1)
