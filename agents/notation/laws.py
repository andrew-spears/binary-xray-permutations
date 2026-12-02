"""Check the mirror law g ->e h  <=>  h^T ->(-e) g^T  and the swap law g ->e h  <=>  g* ->e h*
on every arrow from a pattern of slack <= S with letters -L..L (default S = 7, L = 4).
Machine: the bead rule of map/labs/machine.html (dimfrac.step). One letter suffices: both laws compose along words.
Usage: python3 laws.py [S] [L]"""
import sys
from dimfrac import step, patterns
S = int(sys.argv[1]) if len(sys.argv) > 1 else 7
L = int(sys.argv[2]) if len(sys.argv) > 2 else 4
T1 = lambda l: tuple(sum(1 for x in l if x > j) for j in range(l[0] if l else 0))
T = lambda u: (T1(u[0]), T1(u[1]))
W = lambda u: (u[1], u[0])
arrows = mirror = swap = 0
for s in range(S + 1):
    for g in patterns(s):
        for e in range(-L, L + 1):
            if s + e < 0: continue
            for h in step(g, e):
                arrows += 1
                mirror += T(g) in step(T(h), -e)
                swap += W(h) in step(W(g), e)
print(f'{arrows} arrows from slack <= {S}, letters {-L}..{L}: mirror law holds for {mirror}, swap law for {swap}')
# converse direction of the mirror law is the same statement applied to (h^T, g^T); count reverse arrows too
rev = sum(1 for s in range(S + 1) for h in patterns(s) for e in range(-L, L + 1) if s + e >= 0
          for g in step(T(h), -e) if (lambda gg: h in step(gg, e))(T(g)))
tot = sum(len(step(T(h), -e)) for s in range(S + 1) for h in patterns(s) for e in range(-L, L + 1) if s + e >= 0)
print(f'reverse direction: {rev} of {tot}')
