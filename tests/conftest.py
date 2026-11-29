"""S8 STAGE 3a import seam (harness/process/s8-execution-plan.md,
platform + packaging constraints): no conftest.py existed before the
port and no test imported from scripts/. This conftest inserts the
repo root AND scripts/ on sys.path so ``import backup_core`` works
in every leg — decided at STAGE 3a, recorded in the 3a commit.
scripts/ stays repo-only (the wheel packages proto_clean* only);
this seam never ships.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

for _p in (str(ROOT), str(ROOT / "scripts")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
