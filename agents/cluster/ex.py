"""Every valid [-2,2] word of length N: least chain length L (run.py) for the words where isolated crossings (cob.py) fail.
python3 ex.py N"""
import sys, collections
sys.path.insert(0, "../pin"); from pin import words
from cob import solver as cob
from run import least
N = int(sys.argv[1]); st = collections.Counter()
for e in words(N, True):
    if cob(e)(): st["L<=1"] += 1; continue
    L = least(e); st[L] += 1; print(L, " ".join(map(str, e)), flush=True)
print(f"n={N}: {dict(st)}")
