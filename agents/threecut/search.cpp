// Enumerate partial boards. Pass every survivor of a deterministic escape
// attempt to orbits.py; do not infer trapping from a timeout or a cycle.
#include <algorithm>
#include <array>
#include <iostream>

using Board = std::array<int, 32>;

// Follow one shifted path; discard the board if it has the wrong sink.
bool jump(Board& p, int start, int target, int shift) {
    int v = start, w = p[v] + shift;
    p[v] = -1;
    while (w >= 0 && p[w] >= 0) {
        int next = p[w] + shift;
        p[w] = v - shift;
        v = w;
        w = next;
    }
    if (w != target) return false;
    p[w] = v - shift;
    return true;
}

bool survives(Board p, int m, bool ce) {
    const Board initial = p;
    for (int i = 0; i < 100; ++i) {
        if (ce ? !jump(p, m-1, m-3, -1) : !jump(p, m+2, m, 1)) return false;
        Board q;
        q.fill(-1);
        for (int r = 0; r <= m+2; ++r)
            if (p[r] >= 0) q[p[r]] = r;
        if (ce ? !jump(q, m-3, m-2, -2) : !jump(q, m+1, m+2, 2)) return false;
        p = q;
        if (p == initial) break;
    }
    return true;
}

struct Search {
    int m;
    bool ce;
    Board p;
    long long tested = 0, passed = 0;

    int row(int i) const {
        return ce ? i + (i >= m-3) : i + 3*(i == m-1);
    }

    void visit(int i, unsigned columns, unsigned sums) {
        if (i < 0) {
            ++tested;
            if (!survives(p, m, ce)) return;
            ++passed;
            std::cout << m << ' ' << (ce ? 'C' : 'A');
            for (int h = 0; h < m; ++h) std::cout << ' ' << p[row(h)];
            std::cout << '\n';
            return;
        }
        const int r = row(i);
        unsigned options = columns & ~(sums >> r);
        options &= (1u << (2*m-1-r)) - 1;
        options &= ~((1u << std::max(0, 3-r)) - 1);
        for (; options; options &= options - 1) {
            int c = __builtin_ctz(options);
            p[r] = c;
            visit(i-1, columns ^ (1u << c), sums | (1u << (r+c)));
        }
    }
};

int main() {
    for (int m = 6; m <= 14; ++m) {
        for (bool ce : {false, true}) {
            Search s{m, ce, {}};
            s.p.fill(-1);
            s.visit(m-1, (1u << m)-1, 0);
            std::cerr << m << (ce ? " C " : " A ") << s.tested << ' ' << s.passed << '\n';
        }
    }
    std::cout << "end\n";
}
