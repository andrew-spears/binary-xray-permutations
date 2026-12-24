// Aggregate c-r of the maximum over each binary G(h) fibre.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <unordered_map>
using namespace std;

#ifdef NDEBUG
#error Assertions required
#endif

int m, h, col[13];
struct Stats {
    long long weight = 0, count = 0;
};
unordered_map<int, Stats> fibres;

void visit(int r, int available, int mask, int mark) {
    if (r == m) {
        int s = mark + col[mark];
        if (mask & (1 << (s-1))) return;
        int cols = 1 << h, sums = 0;
        for (int i = 0; i < m; ++i) {
            cols |= 1 << col[i];
            sums |= 1 << (i + col[i]);
        }
        assert(cols == (2 << m)-1 && sums == mask && mask >> s == 1);
        auto &f = fibres[mask];
        f.weight += col[mark]-mark;
        ++f.count;
        return;
    }
    for (int b = available; b; b &= b-1) {
        int c = __builtin_ctz(b), s = r+c;
        if (mask & (1 << s)) continue;
        col[r] = c;
        visit(r+1, available ^ (1 << c), mask | (1 << s),
              r == 0 || s > mark+col[mark] ? r : mark);
    }
}

int main() {
    for (m = 2; m <= 13; ++m) {
        Stats least{2, 1};
        long long total = 0;
        for (h = 0; h < m; ++h) {
            fibres.clear();
            visit(0, ((2 << m)-1) ^ (1 << h), 0, 0);
            total += fibres.size();
            for (auto [mask, f] : fibres) {
                assert(f.weight > 0);
                if (f.weight * least.count < least.weight * f.count) least = f;
            }
        }
        cout << m << ' ' << total << ' ' << least.weight << '/' << least.count << endl;
    }
}
