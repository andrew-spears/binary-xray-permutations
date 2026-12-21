// Enumerate every strict Landau instance with two distinct interior holes.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;

#ifdef NDEBUG
#error "Run with assertions enabled"
#endif

struct Board {
    int n, x, y;
    vector<int> base, target, height, row;
    int total = 0, blocked = 0, guarded = 0;

    Board(int n, int x, int y) : n(n), x(x), y(y), target(n-1), height(n), row(n-1) {
        for (int i = 0; i < n-1; ++i)
            base.push_back(2*i + (i >= x) + (i >= y));
    }

    bool obstruction() const {
        if ((x+y)%2) return false;
        for (int i = x; i > 0; i -= 2) {
            if (height[i] != 1) continue;
            for (int j = y; j < n-1; j += 2)
                if (height[j] == 1 && all_of(target.begin()+i, target.begin()+j,
                                             [](int t) { return t%2; }))
                    return true;
        }
        return false;
    }

    bool solve(int i, int a, int b) {
        if (!a) return true;
        int c = a, d = b, slack = 0;
        for (int j = i; c; ++j, c &= c-1, d &= d-1) {
            slack += target[j] - __builtin_ctz(c) - __builtin_ctz(d);
            if (slack < 0) return false;
        }
        for (int r = a; r; r &= r-1) {
            int u = __builtin_ctz(r), v = target[i]-u;
            if (v < 0) break;
            if ((b & (1 << v)) && solve(i+1, a^(1 << u), b^(1 << v))) {
                row[i] = u;
                return true;
            }
        }
        return false;
    }

    void check() {
        ++total;
        guarded += target.front() > x;
        int a = ((1 << n)-1) ^ (1 << x), b = ((1 << n)-1) ^ (1 << y);
        bool ok = solve(0, a, b);
        if (ok == obstruction()) {
            cerr << "Mismatch " << n << ' ' << x << ' ' << y << ' ' << ok << ":";
            for (int t : target) cerr << ' ' << t;
            cerr << '\n';
            assert(false);
        }
        if (!ok) {
            ++blocked;
            assert(target.front() <= x);
            return;
        }
        for (int i = 0; i < n-1; ++i) {
            int u = row[i], v = target[i]-u;
            assert(0 <= u && u < n && 0 <= v && v < n);
            assert((a & (1 << u)) && (b & (1 << v)));
            a ^= 1 << u;
            b ^= 1 << v;
        }
        assert(!a && !b);
    }

    void enumerate(int i, int lo, int remaining) {
        int m = n-1-i;
        if (m == 1) {
            if (remaining < lo) return;
            target[i] = remaining;
            assert(height[i]+remaining == base[i]);
            check();
            return;
        }
        lo = max(lo, base[i]-height[i]+1);
        for (int t = lo; m*t+m*(m-1)/2 <= remaining; ++t) {
            target[i] = t;
            height[i+1] = height[i] + t - base[i];
            enumerate(i+1, t+1, remaining-t);
        }
    }
};

int main() {
    for (int n = 4; n <= 16; ++n) {
        int total = 0, blocked = 0, guarded = 0;
        for (int y = 2; y < n-1; ++y)
            for (int x = 1; x < y; ++x) {
                Board board(n, x, y);
                board.enumerate(0, 0, n*(n-1)-x-y);
                total += board.total;
                blocked += board.blocked;
                guarded += board.guarded;
            }
        cout << n << ' ' << total << ' ' << blocked << ' ' << guarded << endl;
    }
}
