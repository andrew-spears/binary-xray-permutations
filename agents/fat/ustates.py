"""Universal cut states U(s) = I1(s) ∩ T(I0(s)) from a DUMP of cutpos (DUMP=1 ./cutpos B 0 > dumpB.txt).
Usage: python3 ustates.py dumpB.txt [conv]  conv: 'cc' (conjugate both), 'sw' ((λ|μ)->(μ'|λ')), 'id', 'swid'"""
import sys, re
def parse(d):
    if d == '-': return ()
    return tuple(int(x.strip('()')) for x in re.findall(r'\(\d+\)|\d', d))
def conj(l): return tuple(sum(1 for x in l if x > j) for j in range(l[0] if l else 0))
def show(l): return ''.join(str(x) if x < 10 else f'({x})' for x in l) or '-'
I = {}
for line in open(sys.argv[1]):
    m = re.match(r'I(\d) (\d+):(.*)', line)
    if m: I[(int(m.group(1)), int(m.group(2)))] = {tuple(parse(x) for x in t.split('|')) for t in m.group(3).split()}
conv = sys.argv[2] if len(sys.argv) > 2 else 'cc'
T = {'cc': lambda u: (conj(u[0]), conj(u[1])), 'sw': lambda u: (conj(u[1]), conj(u[0])),
     'id': lambda u: u, 'swid': lambda u: (u[1], u[0])}[conv]
U = {}
for (l, s) in I:
    if l == 1 and (0, s) in I:
        U[s] = I[(1, s)] & {T(u) for u in I[(0, s)]}
if __name__ == '__main__':
    for s in sorted(U):
        print(s, len(I[(1, s)]), len(I[(0, s)]), len(U[s]), ' '.join(sorted(show(a)+'|'+show(b) for a, b in U[s])) if len(U[s]) <= 40 else '')
