"""Run offline checks with assertions enabled. See threshold/README.md for full reruns."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit("Enable assertions before running the checks.")
if (root / "paper/prefix.py").read_bytes() != (root / "verification/prefix.py").read_bytes():
    raise SystemExit("The paper listing differs from the verified program.")
for task in ("threshold/verify.py", "threshold/examples.py",
             "verification/verify.py", "animation/mathdata.py"):
    path = root / task
    print(f"\n> {task}", flush=True)
    subprocess.run([sys.executable, "-B", path.name], cwd=path.parent, check=True)
print("\nOffline checks passed. The archived SMT results were not re-solved.")
