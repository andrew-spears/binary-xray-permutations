"""Least pinned split by number of unimodal blocks (letters in [-2,2], valid, no tight cut).  python3 hills.py N"""
import sys, collections
from pin import words, least
def blocks(e):
    B = [[0]]; neg = e[0] < 0
    for k in range(1, len(e)):
        if e[k] > 0 and neg: B.append([k]); neg = False
        else: B[-1].append(k)
        neg = neg or e[k] < 0
    return B
if __name__ == "__main__":
  N = int(sys.argv[1]); st = collections.Counter(); ex = {}
  for e in words(N, True):
      h = len(blocks(e)); r = least(e, 4); k = (h, r[0] if r else None); st[k] += 1
      if k not in ex: ex[k] = (e, r)
  print(f"n={N}: (blocks, least pins) {dict(sorted(st.items(), key=str))}")
  for k in sorted(ex, key=str): print("  ", k, ex[k])
