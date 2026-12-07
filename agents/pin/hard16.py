"""The 12 words of length 16 where the sparse sigma form with swaps fails (../l22/least16.py): least pinned split.  python3 hard16.py"""
from pin import least
W = open("../l22/least16.py").read().split('W = """')[1].split('"""')[0].splitlines()
for line in W:
    e = tuple(map(int, line.split())); print(line, "|", least(e, 4), flush=True)
