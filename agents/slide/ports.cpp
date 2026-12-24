// One prescribed row hole, two free column holes.
#include <algorithm>
#include <cassert>
#include <iostream>
using namespace std;

#ifdef NDEBUG
#error "Assertions required"
#endif

int m, h, rows, cols, d[16], witness[16], lower[16], upper[16];
int keep[28][1 << 15], s, limit;
long long clean, blocked;

bool solve(int i, int a, int b) {
    if (!a) return __builtin_ctz(b & (b-1))-__builtin_ctz(b) <= limit;
    int slack = 0, r = a, c = keep[s][b];
    if (!c) return false;
    if (s-2*__builtin_ctz(b^c) > limit) return false;
    for (int j = i; r; ++j, r &= r-1, c &= c-1) {
        slack += d[j]-__builtin_ctz(r)-__builtin_ctz(c);
        if (slack < 0) return false;
    }
    for (r = a; r; r &= r-1) {
        int x = __builtin_ctz(r), y = d[i]-x;
        if (y < 0) break;
        if ((b >> y & 1) && solve(i+1, a^(1 << x), b^(1 << y))) {
            witness[i] = x;
            return true;
        }
    }
    return false;
}

void enumerate(int i, int lo, int sum, int mask) {
    int left = m-1-i;
    if (!left) {
        s = m*m-h-sum;
        assert(s >= 1 && s <= 2*m-1);
        bool binary = !(mask & (3 << (s-1)));
        clean += binary;
        limit = !binary ? m : (d[m-2] < s || d[0] > s) ? 2 : 4;
        if (!solve(0, rows, cols)) {
            if (binary) {
                cerr << m << " h=" << h << " s=" << s << ":";
                for (int j = 0; j < m-1; ++j) cerr << ' ' << d[j];
                cerr << endl;
                assert(false);
            }
            ++blocked;
            return;
        }
        int a = rows, b = cols;
        for (int j = 0; j < m-1; ++j) {
            int x = witness[j], y = d[j]-x;
            assert(x >= 0 && x < m && y >= 0 && y <= m);
            assert((a >> x & 1) && (b >> y & 1));
            a ^= 1 << x;
            b ^= 1 << y;
        }
        assert(!a && __builtin_popcount(b) == 2);
        assert(__builtin_ctz(b)+__builtin_ctz(b & (b-1)) == s);
        assert(__builtin_ctz(b & (b-1))-__builtin_ctz(b) <= limit);
        return;
    }
    for (int t = max(lo, lower[i+1]-sum); left*t+left*(left-1)/2 <= upper[left]; ++t) {
        d[i] = t;
        int tail = 0;
        bool ok = true;
        for (int j = i; j >= 0; --j) {
            tail += d[j];
            if (tail > upper[i-j+1]) ok = false;
        }
        if (ok) enumerate(i+1, t+1, sum+t, mask | (1 << t));
    }
}

int main() {
    for (m = 2; m <= 14; ++m) {
        clean = blocked = 0;
        for (int b = 0; b < (1 << (m+1)); ++b) {
            // Last pair written is closest together, hence the weakest prefix test.
            for (int x = 0; x < m; ++x)
                for (int y = x+1; y <= m; ++y)
                    if ((b >> x & 1) && (b >> y & 1))
                        keep[x+y][b] = b^(1 << x)^(1 << y);
        }
        for (h = 0; h < m; ++h) {
            rows = ((1 << m)-1) ^ (1 << h);
            cols = (1 << (m+1))-1;
            for (int j = 1; j < m; ++j) {
                lower[j] = j*(j-1)+max(0, j-h);
                upper[j] = j*(2*m-j)-max(0, j-(m-1-h));
            }
            enumerate(0, 0, 0, 0);
        }
        cout << m << ' ' << clean << ' ' << blocked << endl;
    }
}
