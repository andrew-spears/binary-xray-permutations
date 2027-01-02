#!/bin/sh
# replay for agents/round3-b (under a minute, one core). Needs g++, python3, numpy, scipy.
set -e
export OMP_NUM_THREADS=1
cd "$(dirname "$0")"; B=$(mktemp -d)
for f in sweep caps edge chains randbig; do g++ -O3 -std=c++17 $f.cpp -o $B/$f; done
echo "== exact rational linked optima (strict m=17; section 3 family, every k)"; python3 exact.py
echo "== steps of PROOF.md in exact integers"; python3 lemma_test.py 6 10 2
echo "== why more than integrality is needed"; python3 abstract.py
echo "== second implementation, no partition windows"; python3 crosscheck.py 9 12 60
echo "== every fibre, one LP each (floating point)"; $B/sweep 4 14
echo "== symmetric T only"; $B/sweep 15 18 sym
echo "== local pieces at a tight cut"; $B/caps 4 13; $B/edge 3 11
echo "== chains of pieces, random T"; $B/chains 2 7; $B/chains 3 5; $B/randbig 20 1000 1
rm -r $B
