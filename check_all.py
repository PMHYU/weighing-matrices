import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

root = os.path.dirname(os.path.abspath(__file__))
os.chdir(root)

sys.path.insert(0, "src")
from family import build

os.makedirs("matrices", exist_ok=True)
for q in (3, 5, 7, 9, 11, 13):
    for v in ("diag", "anti"):
        with open(f"matrices/W{q*q + 2*q}_{q*q}_{v}.txt", "w", encoding="ascii", newline="\n") as fh:
            fh.write("\n".join(" ".join(map(str, r)) for r in build(q, v)) + "\n")
print("ok    matrices built")

jobs = [["src/verify.py", f"matrices/W{q*q + 2*q}_{q*q}_{v}.txt", str(q*q + 2*q), str(q*q)]
        for q in (3, 5, 7, 9, 11, 13) for v in ("diag", "anti")]
jobs += [["src/second_check.py", f"matrices/W63_49_{v}.txt", "63", "49"] for v in ("diag", "anti")]
jobs += [["tests/test_verify.py"], ["tests/test_family.py", "3", "5", "7", "9", "11", "13"], ["tests/test_family.py", "17", "19"],
         ["tests/test_family.py", "23"], ["tests/test_family.py", "25"], ["tests/test_family.py", "27"]]
jobs += [["tests/test_uniqueness.py", q] for q in ("5", "7", "11")]
jobs += [["src/recursion.py", q] for q in ("3", "5")]


def run(job):
    p = subprocess.run([sys.executable, *job], capture_output=True, text=True)
    print("ok   " if p.returncode == 0 else "FAILED", " ".join(job), flush=True)
    if p.returncode:
        print(p.stdout + p.stderr, flush=True)
    return p.returncode == 0


with ThreadPoolExecutor(min(4, os.cpu_count() or 1)) as pool:
    good = list(pool.map(run, jobs))
print(f"{sum(good)} of {len(good)} programs passed")
sys.exit(not all(good))
