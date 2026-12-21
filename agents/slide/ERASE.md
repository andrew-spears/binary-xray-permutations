# HIT — a one-hole induction that must set aside at least a fifth

The [rectangle split](https://github.com/andrew-spears/binary-xray-permutations/pull/60)
reduces a square with one doubled sum to ordinary and one-hole boards
with distinct sums. Can we repeat this on the one-hole blocks by setting
aside a few more cells? **No**, even allowing noncanonical cuts and
arbitrary reorientation. The obstruction below has explicit solutions.

## Precise rule

G1 has m rows `0…m−1` and m+1 columns `0…m` except h. Set aside p≥1
labels. Partition the other labels into blocks in any way. Place each
block of j>0 labels on a j-square or a j by j+1 rectangle (either way
round), in consecutive intervals inside the original m by m+1 board.
The intervals must be disjoint and in the same order on both axes.
They need not abut. Each block uses distinct rows and columns.

Forget orientations. Of the 2p+1 unused row/column incidences one
must be h. Pair the others **arbitrarily** to get the p requested sums.
This relaxation is sound: the final degrees are two everywhere on
`0…m` except one each at h and m (for interior h); orient the path
from h to m and orient the cycles. The rule does not cover moves
that change unordered block edges after insertion.

**Theorem.** For odd b≥15 put m=16b, h=8b, a=(13b−1)/2. Request
`a,…,a+h−1` and their reflections `s ↦ 2m−1−s`. Every successful
application of the rule has **5p ≥ m**.

**Witness.** Inflate these eight cells:

    (0,6) (2,5) (1,7) (5,4) (8,2) (11,0) (9,3) (12,1).

For each (r,c) use `(br+i, bc+((i+t) mod b))` for 0≤i<b,
t=(b−1)/2. Local sums are exactly t through 3t (alternating parities
from the two sides of the wrap), so the eight consecutive seed sums
6…13 give the low run. Add their reflected cells `(m−1−x,m−y)`.
The seed rows take one from each pair {r,15−r}; the seed columns are
0…7. Hence both margins are exact. The G1 slack at i≤h is
`i(13b−i)/2`, positive for i>0; the other half follows by reflection.

## Proof of the limit

Suppose 0<p<m/5, so `2p+1<a`. The first block starts at offsets u,v
with u≤p, v≤p+1, by the total lengths on each axis. The u+v skipped
incidences lie below h. No two can be paired: their sum is at most
2p. So u+v≤p. The same holds for the skips after the last block:
two such incidences sum to at least `2(m−p−1)>2m−1−a`.

**At least two blocks.** Take the shorter of the first and last;
reflect both axes if needed so it comes first. Its size j≤(m−p)/2
is at most h. Its sums total at least `ja+j(j−1)/2` by the low run,
and at most `j(j−1)+j(p+1)` by the offsets and at most one spare
line. Thus

    p+1 ≥ (13b−j)/2 ≥ 5b/2+p/4,

so `3p≥10b−4`, impossible for p<16b/5 and b≥15.

**One block.** Both intervals contain h. One must omit h, using the
sole spare line. The p remaining pairs all go from the low skips to
the high skips. Thus exactly p skips are low, in two initial intervals
of lengths u,v with u+v=p. The high skips have lengths U,V with
U+V=p on rows and columns respectively.

Sum the absolute distances of the p erased sums from `m−1/2`. For
each pair x low, y high its distance is at most

    |x−(p−1)/2| + |(m−y)−p/2|.

The low terms sum to at most p²/4: reflect the second interval about
(p−1)/2 to obtain 0…p−1 once each. High distances m−y are 1…U and
0…V−1; reflecting the latter about p/2 gives 1…p once each, for a
bound (p²+1)/4. But all targets are at distance at least (3b+2)/2,
with at most two per distance at unit spacing. Consequently

    p(3b+2)/2 + p(p−2)/4 ≤ (2p²+1)/4,

forcing `p+1/p ≥ 6b+2`, again impossible.

Recheck: `python3 agents/slide/erase_limit.py` constructs labelled
witnesses for every odd b through 101 and checks the estimates for
every excluded p in the stated range. The proof uses no finite base.
