// Enumerate permutations directly, not graphs or chain certificates.
// g++ -O3 -std=c++17 fibres.cpp -o /tmp/fibres && /tmp/fibres | python3 check.py
#include <iostream>
#include <unordered_map>

struct Fibre {
    int count = 0;
    int marked = 0; // sums seen off-loop on a one-cycle solution
    bool spanning = false;
    bool extremes = false;
};

int n, p[13];
std::unordered_map<int, Fibre> fibres;

void visit(int r, int cols, int sums, bool split) {
    if (r == n) {
        Fibre &f = fibres[sums];
        ++f.count;
        if (split || f.spanning) return;
        int x = 0, marked = 0, length = 0;
        do {
            ++length;
            marked |= 1 << (x+p[x]);
            x = p[x];
        } while (x != 0);
        if (length == n) f.spanning = true;
        else {
            for (int i = 0; i < n; ++i)
                if (p[i] != i && !(marked & (1 << (i+p[i])))) return;
        }
        f.marked |= marked;
        if (__builtin_ctz(marked) == __builtin_ctz(sums) &&
            __builtin_clz(marked) == __builtin_clz(sums)) f.extremes = true;
        return;
    }
    for (int choices = cols & ~(sums >> r); choices; choices &= choices-1) {
        int c = __builtin_ctz(choices);
        p[r] = c;
        int rest = cols ^ (1 << c);
        visit(r+1, rest, sums | (1 << (r+c)), split || (rest && !(rest & ((2 << r)-1))));
    }
}

int main() {
    for (n = 3; n <= 13; ++n) {
        fibres.clear();
        visit(0, (1 << n)-1, 0, false);
        for (const auto &[s, f] : fibres)
            std::cout << n << ' ' << s << ' ' << f.count << ' ' << f.marked
                      << ' ' << f.spanning << ' ' << f.extremes << '\n';
        std::cout.flush();
    }
}
