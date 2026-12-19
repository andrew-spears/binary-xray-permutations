import time
from marked import tau, scores
P = {0:[1,9,10],1:[1,4,6,15],2:[1,5,7,17],3:[1,12,14,16],4:[1,4,7,9,21],5:[1,5,8,10,23],6:[1,15,17,20,22],7:[1,4,7,10,12,27]}
for z, pins in P.items():
    w = (2, 1, 0, -1) + (0,) * z + (2, 1, 0, -1, -2) + (0,) * z + (1, 0, -1, -2); t0=time.time()
    print("z", z, "pins", pins, "tau", tau(scores(w), tuple(p - 1 for p in pins)), f"{time.time()-t0:.0f}s", flush=True)
