#!/usr/bin/env python3
"""Replay for A3.  python3 agents/round3-a/replay.py        (plain Python, no packages)

An edge list is a list of pairs (a,b), a<=b, on vertices 0..m-1. {a,b} offers arcs a->b+1 and b->a+1.
tree(E,m,s) is the construction in the proof, step by step, with every claim of the proof as an assert.
check_trail() knows nothing about the construction. brute() is an independent depth-first search."""
import random, sys, time
sys.setrecursionlimit(100000)

def nonnested(E):
    E = sorted(E)
    return len(set(E)) == len(E) and all(p[0] <= q[0] and p[1] <= q[1] for p, q in zip(E, E[1:]))

def degrees(E, m):
    d = [0]*m
    for a, b in E: d[a] += 1; d[b] += 1
    return d

def sources(E, m):
    """vertices with two ends in the same list, as (s, j, kind): edges j, j+1 (sorted order) share s there"""
    r = {}
    for j in range(len(E)-1):
        if E[j][0] == E[j+1][0]: r.setdefault(E[j][0], []).append((j, 'L'))
        if E[j][1] == E[j+1][1]: r.setdefault(E[j][1], []).append((j, 'U'))
    return r

def tree(E, m, s, pair):
    """parent[v] = (previous vertex, edge index, +1 up arc a->b+1 / -1 down arc b->a+1)"""
    K = len(E); low = [a for a, b in E]; up = [b for a, b in E]; inlow = set(low); inup = set(up)
    first = {}
    for j in range(K-1):
        if low[j] == low[j+1] and low[j] not in inup: first.setdefault(low[j], (j, 'L'))
        if up[j] == up[j+1] and up[j] not in inlow: first.setdefault(up[j], (j, 'U'))
    first[s] = pair                                    # the chosen pair at s
    parent = {s: None}; sigma = {}
    def add(u, e, d, step):
        a, b = E[e]; tail, head = (a, b+1) if d > 0 else (b, a+1)
        assert tail == u and u in parent
        if step: assert sigma.setdefault(e, d) == d    # steps use an edge in one direction only
        if head not in parent: parent[head] = (u, e, d)
    def step(v):                                       # v => v+1
        assert v in parent
        j, kind = first[v]
        near, far, d = (up[j], up[j+1], 1) if kind == 'L' else (low[j], low[j+1], -1)
        assert near < far
        add(v, j, d, True)
        for u in range(near+1, far): assert u not in (inup if kind == 'L' else inlow); step(u)
        add(far, j+1, -d, True)
        assert v+1 in parent
    step(s)
    for i in range(pair[0]+1, K):
        if i > pair[0]+1:
            for u in range(low[i-1]+1, low[i]): step(u)
            for u in range(up[i-1]+1, up[i]): step(u)
        assert low[i] in parent and up[i] in parent
        add(low[i], i, 1, False); add(up[i], i, -1, False)
    for u in range(low[-1]+1, m-1): step(u)
    return parent

def path(parent, t):
    r = []
    while parent[t] is not None: u, e, d = parent[t]; r.append((u, e, d, t)); t = u
    return r[::-1]

def check_trail(E, tr, s, t):
    v = s; used = set()
    for u, e, d, w in tr:
        a, b = E[e]; assert u == v and (u, w) == ((a, b+1) if d > 0 else (b, a+1)) and e not in used
        used.add(e); v = w
    assert v == t

def theorem(E, m):
    """every source s with two ends in one list reaches every t > s, by the construction"""
    E = sorted(E); c = 0
    for s, pairs in sources(E, m).items():
        for pr in pairs:
            p = tree(E, m, s, pr)
            for t in range(s+1, m+1): check_trail(E, path(p, t), s, t); c += 1
    return c

def into(E, m, t, starts):
    """reflected form: t-1 has two ends in one list; trails from the given starts s < t to t"""
    E = sorted(E); F = sorted((m-1-b, m-1-a) for a, b in E); K = len(E); s1 = m-t; res = []
    p = tree(F, m, s1, sources(F, m)[s1][0])
    for s in starts:
        tr = [(m-w, K-1-e, d, m-u) for u, e, d, w in reversed(path(p, m-s))]
        check_trail(E, tr, s, t); res.append(tr)
    return res

def brute(E, m, s, t):
    out = [[] for _ in range(m+1)]
    for i, (a, b) in enumerate(E): out[a].append((b+1, i)); out[b].append((a+1, i))
    def go(v, used):
        return v == t or any(not used >> i & 1 and go(w, used | 1 << i) for w, i in out[v])
    return go(s, 0)

def lists(deg, rng=None, budget=10**9):
    """all nonnested lists without a repeated edge, with these degrees (rng: random order, limited backtracking)"""
    m = len(deg); N = sum(deg)
    if N % 2: return
    K = N//2; A = []; B = []; bud = [budget]
    def rec(v, rest):
        if v == m: yield list(zip(A, B)); return
        d = deg[v]; ks = list(range(d+1))
        if rng: rng.shuffle(ks)
        for k in ks:
            bud[0] -= 1
            if bud[0] < 0: return
            a = len(A)+k; b = len(B)+d-k
            if a > K or b > K or a < b: continue
            nb = len(B); A.extend([v]*k); B.extend([v]*(d-k))
            if all(i == 0 or (A[i-1], B[i-1]) != (A[i], B[i]) for i in range(nb, b)): yield from rec(v+1, rest-d)
            del A[a-k:]; del B[nb:]
    yield from rec(0, N)

def seqs(m, lo, hi):
    if m == 0: yield []; return
    for q in seqs(m-1, lo, hi):
        for d in range(lo, hi+1): yield q+[d]

def block_deg(n, y): d = [1]+[2]*n; d[y+1] += 1; return d     # block vertex v is v+1 here
def show(E, sh=0): return ' '.join(f'{a-sh},{b-sh}' for a, b in E)

def main():
    t0 = time.time(); rng = random.Random(5)
    # 1. the theorem, every degree sequence
    for lo, hi, M in ((2, 3, 8), (2, 4, 6), (2, 5, 5)):
        L = c = 0
        for m in range(1, M+1):
            for d in seqs(m, lo, hi):
                for E in lists(d): assert nonnested(E); L += 1; c += theorem(E, m)
        print(f'1. degrees {lo}..{hi}, m<={M}: {L} lists, {c} trails built and checked   [{time.time()-t0:.0f}s]', flush=True)
    L = c = 0                                        # first and last vertex may have degree 1
    for m in range(2, 8):
        for q in seqs(m-2, 2, 3):
            for x in (1, 2):
                for z in (1, 2):
                    for E in lists([x]+q+[z]): L += 1; c += theorem(E, m)
    print(f'1. end vertices of degree 1 allowed, m<=7: {L} lists, {c} trails   [{time.time()-t0:.0f}s]', flush=True)
    # 2. blocks: both sides (no cap, and the number obeying the cap)
    for n in range(2, 13):
        L = cap = 0
        for y in range(n-1):
            for E in lists(block_deg(n, y)):
                L += 1; cap += sum(E[-1])-2 <= n-1+y; into(E, n+1, y+2, (0, 1))
                if n <= 7: assert brute(E, n+1, 0, y+2) and brute(E, n+1, 1, y+2)
        print(f'2. blocks n={n}: {L} nonnested lists ({cap} obey the cap), both trails built   [{time.time()-t0:.0f}s]', flush=True)
    # 3. levels x => y+1
    L = 0
    for m in range(4, 11):
        for x in range(1, m-2):
            for y in range(x+1, m-1):
                d = [2]*m; d[x] += 1; d[y] += 1
                for E in lists(d): L += 1; p = tree(E, m, x, sources(E, m)[x][0]); check_trail(E, path(p, y+1), x, y+1)
    print(f'3. levels m<=10, 1<=x<y<=m-2, guards not assumed: {L} lists, trail x=>y+1 built   [{time.time()-t0:.0f}s]', flush=True)
    # 4. large random
    B = S = 0; big = 0
    while B < 400:
        n = rng.randint(20, 300); y = rng.randint(0, n-2)
        for E in lists(block_deg(n, y), rng, 20000): into(E, n+1, y+2, (0, 1)); B += 1; big = max(big, n); break
    while S < 400:
        m = rng.randint(10, 60); h = rng.choice((2, 3, 3, 4)); d = [2 if rng.random() < .6 else rng.randint(2, h) for _ in range(m)]
        for E in lists(d, rng, 20000): theorem(E, m); S += 1; break
    print(f'4. random: {B} blocks (largest n={big}), {S} lists with m<=60   [{time.time()-t0:.0f}s]', flush=True)
    # 5. the example of PROOFS.md section 3, and why the hypotheses are there
    ex = [(-1,1),(0,2),(0,4),(1,5),(2,6),(3,8),(3,9),(4,9),(5,9),(6,10),(7,10),(7,11),(8,11)]
    E = [(a+1, b+1) for a, b in ex]
    for s, tr in zip((-1, 0), into(E, 13, 11, (0, 1))):
        print(f'5. n=12, y=9 from {s}:', ' '.join(f'{u-1} --{E[e][0]-1},{E[e][1]-1}--> {w-1};' for u, e, d, w in tr))
    no = lambda E, m, s, t: not brute(E, m, s, t)
    E = [(a+1, b+1) for a, b in [(0,1),(-1,3),(1,2),(0,4),(2,4),(3,5),(4,5)]]
    assert not nonnested(E) and no(E, 7, 0, 6); print('5. nested pair:    n=6, y=4 ', show(E, 1), ' has no trail -1 => 5')
    E = [(0,2),(1,3),(1,3),(2,5),(4,6),(4,6),(5,7),(6,7)]
    assert not nonnested(E) and no(E, 8, 0, 7); print('5. repeated edge:  n=7, y=5 ', show(E, 1), ' has no trail -1 => 6')
    E = [(0,1),(0,2),(1,2)]
    assert nonnested(E) and no(E, 3, 1, 2); print('5. source with one lower and one upper end: ', show(E), ' has no trail 1 => 2')
    E = [(0,1),(0,3),(2,3)]
    assert nonnested(E) and no(E, 4, 0, 1); print('5. inner vertex of degree 1: ', show(E), ' has no trail 0 => 1')
    print(f'all checks passed [{time.time()-t0:.0f}s]')

if __name__ == '__main__': main()
