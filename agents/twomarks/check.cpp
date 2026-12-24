// Exhaust unit-reversal components relevant to strict extreme transfers.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <unordered_set>
#include <vector>
using namespace std;

using Board = uint64_t; // four bits per row, 15 = unused
int n;
long long components, visited, misses;
unordered_set<Board> seen;

void component(Board start, int hi) {
    if (!seen.insert(start).second) return;
    vector<Board> queue{start};
    int support = 0;
    for (size_t w = 0; w < queue.size(); ++w) {
        Board p = queue[w];
        int col[12], holes = 0, used = 0;
        for (int i = 0; i < n; ++i) {
            col[i] = (p >> (4*i)) & 15;
            if (col[i] == 15) holes += i;
            else used |= 1 << col[i];
        }
        support |= 1 << holes;
        for (int d : {-1, 0, 1}) {
            int marked = 0;
            // Walk paths first, then the remaining cycles, in arcs i -> col[i]+d.
            for (int pass = 0; pass < 2; ++pass) for (int i = 0; i < n; ++i) {
                if (col[i] == 15 || (marked >> i & 1)) continue;
                bool legal = 0 <= i-d && i-d < n;
                if (!pass && legal && (used >> (i-d) & 1)) continue;
                int t = i;
                Board q = p | (15ULL << (4*i));
                do {
                    marked |= 1 << t;
                    int j = col[t]+d;
                    if (j < 0 || j >= n) {
                        legal = false;
                        break;
                    }
                    if (legal)
                        q = (q & ~(15ULL << (4*j))) | (Board(t-d) << (4*j));
                    t = j;
                } while (t != i && col[t] != 15);
                if (legal && q != p && seen.insert(q).second) queue.push_back(q);
            }
        }
    }
    ++components;
    visited += queue.size();
    for (int x = __builtin_ctz(support); x <= hi; ++x) {
        if (support >> x & 1) continue;
        ++misses;
        assert(support >> (x-1) & 1);
    }
}

void place(int i, int cols, int sums, Board p, int free, int holes, int hi) {
    if (i == n) {
        if (!sums) component(p, hi);
        return;
    }
    if (free && holes+i <= hi)
        place(i+1, cols, sums, p | (15ULL << (4*i)), free-1, holes+i, hi);
    for (int bits = cols & (sums >> i); bits; bits &= bits-1) {
        int j = __builtin_ctz(bits);
        place(i+1, cols ^ (1<<j), sums ^ (1<<(i+j)), p | (Board(j) << (4*i)),
              free, holes, hi);
    }
}

void targets(int count, int mask, int next, int total, int low) {
    if (count == n-2) {
        int k = n*(n-1)-total;
        int hi = min(__builtin_ctz(mask)-1, k-next);
        if (hi <= low) return;
        seen.clear();
        place(0, (1<<n)-1, mask, 0, 2, 0, hi);
        return;
    }
    for (int j = next; j <= 2*n-4 && total+j < n*(n-1); ++j)
        targets(count+1, mask | (1<<j), j+1, total+j,
                max(low, (count+1)*(count+2)-total-j));
}

int main() {
    for (n = 3; n <= 12; ++n) {
        components = visited = misses = 0;
        targets(0, 0, 2, 0, 0);
        cout << n << ' ' << components << ' ' << visited << ' ' << misses << endl;
    }
}
