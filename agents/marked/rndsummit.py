import random, sys
from rnd3 import rand_word
from hillrule import hillstarts
from summit2 import run
rng = random.Random(int(sys.argv[3])); n = int(sys.argv[1]); H = int(sys.argv[2]); cnt = int(sys.argv[4]); W = []
while len(W) < cnt:
    w = rand_word(n, rng)
    if len(hillstarts(w)) == H: W.append(w)
run(W, f"random n {n} hills {H}")
