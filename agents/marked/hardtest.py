import itertools, sys, time
from marked import tau, scores
from band import band
from hillrule import hillstarts
def least(w, cap):
    t = scores(w); n = len(w)
    for b in range(1, cap + 1):
        for B in itertools.combinations(range(n), b):
            if band(t, B) and tau(t, B): return b, tuple(p + 1 for p in B)
    return None, None
def main():
  pass
if __name__ == "__main__":
 src = sys.argv[1]; lim = int(sys.argv[2])
 if src == "fam":
     W = [(2, 1, 0, -1) + (2, 2, 1, 0, -1, -2, -2) * k + (1, 0, -1, -2) for k in range(1, lim + 1)]
 else:
     def parse(l):
         out = []
         for x in l.replace("|", " ").split():
             try: out.append(int(x))
             except ValueError: break
         return tuple(out)
     W = [w for w in (parse(l) for l in open(src)) if len(w) > 3][:lim]
 st = {}
 for w in W:
     if sum(w) != 0: continue
     h = len(hillstarts(w)); t0 = time.time(); b, B = least(w, h)
     st[(h, b)] = st.get((h, b), 0) + 1
     print(len(w), " ".join(map(str, w)), "hills", h, "least|B|", b, "B", B, f"{time.time()-t0:.0f}s", flush=True)
 print("summary (hills, least|B| or None if > hills):", st)
