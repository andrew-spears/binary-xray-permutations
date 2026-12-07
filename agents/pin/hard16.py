"""The 12 words of length 16 where the sparse sigma form with swaps fails (listed in ../l22/least16.py, PR 28): least pinned split.  python3 hard16.py"""
from pin import least
W = """2 1 0 -1 0 0 2 1 0 -1 -2 0 1 0 -1 -2
2 1 0 -1 0 2 1 0 -1 -2 0 0 1 0 -1 -2
2 1 0 -1 0 2 1 0 -1 -2 0 1 0 0 -1 -2
2 1 0 -1 0 2 1 0 -1 -2 2 1 0 -1 -2 -2
2 1 0 -1 0 2 1 0 0 -1 -2 0 1 0 -1 -2
2 1 0 -1 0 2 2 1 0 -1 -2 -2 1 0 -1 -2
2 1 0 -1 2 2 1 0 -1 -2 -2 0 1 0 -1 -2
2 1 0 -1 2 2 1 0 -1 -2 -2 1 0 0 -1 -2
2 1 0 -1 2 2 1 0 0 -1 -2 -2 1 0 -1 -2
2 1 0 0 -1 0 2 1 0 -1 -2 0 1 0 -1 -2
2 1 0 0 -1 2 2 1 0 -1 -2 -2 1 0 -1 -2
2 2 1 0 -1 -2 2 1 0 -1 -2 0 1 0 -1 -2""".splitlines()
for line in W:
    e = tuple(map(int, line.split())); print(line, "|", least(e, 4), flush=True)
