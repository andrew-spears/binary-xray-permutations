"""Uniform sampler of valid words, letters in [-2,2], no tight cut, length n."""
import random, functools
def sampler(n, rng=random):
    def opts(i, s, last):
        o = []
        for x in range(max(-2, last - 1) if i else 1, 3):
            t = s + x
            if (i + 1 < n and t <= 0) or (i + 1 == n and t != 0) or t > 2 * (n - i - 1): continue
            o.append(x)
        return o
    @functools.lru_cache(maxsize=None)
    def cnt(i, s, last):
        if i == n: return 1 if s == 0 else 0
        return sum(cnt(i + 1, s + x, x) for x in opts(i, s, last))
    def sample():
        w = []; s = 0; last = 0
        for i in range(n):
            o = [(x, cnt(i + 1, s + x, x)) for x in opts(i, s, last)]
            r = rng.randrange(sum(c for _, c in o))
            for x, c in o:
                if r < c: break
                r -= c
            w.append(x); s += x; last = x
        return tuple(w)
    return sample, cnt
