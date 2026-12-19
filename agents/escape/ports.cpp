// Primitive middle words. A single permutation that mixes the halves
// at shift 4 suffices. The exceptions have a zero bridge instead.
#include <algorithm>
#include <cassert>
#include <iostream>

struct Search {
    int n, sums[21], p[21];
    long long tested = 0, passed = 0;

    int port(int i) const {
        int v = n - 4 + i;
        while (v >= 0) v = p[v] - 4;
        return v + 4;
    }

    bool mixes(int l, int r, unsigned rows, unsigned revcols, int& fuel) {
        if (l > r) return port(0) / 2 != port(1) / 2;
        if (--fuel <= 0) return false;
        int s = sums[l] <= 2*n-2 - sums[r] ? sums[l++] : sums[r--];
        int d = s - (n-1);
        unsigned options = rows & (d < 0 ? revcols >> (-d) : revcols << d);
        for (; options && fuel > 0; options &= options - 1) {
            int i = __builtin_ctz(options);
            p[i] = s-i;
            if (mixes(l, r, rows ^ (1u << i), revcols ^ (1u << (i-d)), fuel))
                return true;
        }
        return false;
    }

    void visit(int i, int first, int left) {
        if (i == n) {
            assert(left == 0);
            ++tested;
            unsigned all = (1u << n)-1;
            int fuel = 2000000;
            if (!mixes(0, n-1, all, all, fuel)) {
                ++passed;
                for (int j = 0; j < n; ++j)
                    std::cout << sums[j] - 2*j << (j+1 == n ? '\n' : ' ');
            }
            return;
        }
        int k = n-i;
        int lo = std::max(first, i*(i+1) + (k>1) - (n*(n-1)-left));
        if (k == 1) lo = std::max(lo, left);
        for (int s = lo; k*s + k*(k-1)/2 <= left; ++s) {
            sums[i] = s;
            visit(i+1, s+1, left-s);
        }
    }
};

int main() {
    for (int n = 1; n <= 20; ++n) {
        Search search{n, {}, {}};
        search.visit(0, 0, n*(n-1));
        std::cerr << n << ' ' << search.tested << ' ' << search.passed << '\n';
    }
    std::cout << "end\n";
}
