from collections import Counter

N = 57
X = {1, 5, 16, 18, 31, 43, 48, 57}
Y = {x+1 for x in X if x < N}
U = X | Y
P = [(1, 5), (2, 16), (6, 16), (1, 19), (6, 18), (2, 31), (5, 32),
     (17, 43), (17, 48), (19, 43), (18, 49), (31, 44), (32, 48),
     (44, 57), (49, 57)]
G = P + [(N-y, N-x) for x, y in P] + [
    (3, 22), (3, 23), (4, 24), (4, 27), (7, 20), (7, 22), (10, 28),
    (10, 36), (11, 33), (11, 34), (12, 29), (12, 30), (15, 28),
    (15, 36), (20, 53), (21, 42), (21, 47), (23, 47), (24, 45),
    (27, 45), (29, 42), (30, 46), (33, 53), (34, 54), (35, 50),
    (35, 54), (37, 46), (37, 50)]
T = list(map(sum, G))
D = T.copy()
D[0] += 1
D[15] -= 1


def check(g, t):
    assert Counter(sum(g, ())) == Counter({i: 2 for i in range(N+1)})
    cells = [None]*(N+1)
    for x in range(N+1):
        while True:
            i = next((i for i, e in enumerate(g) if x in e and cells[i] is None), None)
            if i is None:
                break
            y = sum(g[i])-x
            cells[i] = x, y
            x = y
    assert sorted(x for x, y in cells) == sorted(y for x, y in cells) == list(range(N+1))
    assert [x+y for x, y in cells] == t
    s = sorted(t)
    if t not in (T, D):
        return
    assert len(set(s)) == N+1
    bound = [0]
    for j in range(1, N+2):
        slack = sum(s[:j])-j*(j-1)
        assert slack > 0 if j <= N else slack == 0
        bound.append(2*slack + min(v+(j-i)**2//2 for i, v in enumerate(bound)))
    return sum(abs(x-y) for x, y in g), bound[-1]


assert not X & Y and not U & {N-x for x in U}
assert Counter(sum(P, ())) == Counter({x: 2 for x in U})
assert set(P[0]) <= X and all((x in X) != (y in X) for x, y in P[1:])
assert T[0] == min(T) and T[15] == max(T)
assert len(set(D + [x-1 for x in D[:15]] + [x+1 for x in D[15:30]])) == 88
assert check(G, T) == (1088, 1088)
g = G.copy()
g[6], g[26], g[39] = (11, 26), (5, 34), (13, 32)
assert check(g, T) == (1088, 1088)
i = 0
for x, j in [(1, 5), (31, 39), (13, 22), (40, 16), (55, 15)]:
    assert x in g[i] and x+1 in g[j]
    g[i], g[j] = (x+1, sum(g[i])-x), (x, sum(g[j])-x-1)
    i = j
    check(g, [v-(k == i)+(k == 15) for k, v in enumerate(D)])
assert check(g, D) == (1090, 1094)
print("Optimal trap, optimal trade and five labelled swaps OK")
