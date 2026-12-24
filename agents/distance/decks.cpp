// g++ -O3 -std=c++17 agents/distance/decks.cpp -o /tmp/decks && /tmp/decks
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <random>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error Assertions required
#endif

constexpr int limit = 24, N = 4*limit+8;
struct Shape {
    vector<int> a, prefix;
    int size;
};
vector<Shape> shapes;

void generate(int left, int cap, int evenSize, vector<int> &p) {
    if (!left) {
        Shape h;
        h.a = p;
        if (evenSize) {
            h.a.resize(evenSize);
            for (int i = 0; i < evenSize; i += 2) ++h.a[i];
        }
        int s = 0;
        for (int x : h.a) h.prefix.push_back(s += x);
        h.size = evenSize ? evenSize : (int(p.size()) | 1) + 2;
        shapes.push_back(h);
        return;
    }
    if (evenSize && int(p.size()) == evenSize) return;
    for (int x = 1; x <= min(cap,left); ++x) {
        p.push_back(x);
        generate(left-x,x,evenSize,p);
        p.pop_back();
    }
}

bool compatible(const Shape &l, const Shape &r, int s) {
    for (int i = 0; i < int(l.a.size()); ++i)
        for (int j = 0; j < int(r.a.size()); ++j)
            if (l.prefix[i]+r.prefix[j] > s+((i+1)*(j+1)+1)/2) return false;
    return true;
}

int n, m, t[N], outer[N], middle[N], x[N];
using Mask = __uint128_t;
Mask bit(int i) { return Mask(1)<<i; }
int first(Mask u) {
    return uint64_t(u) ? __builtin_ctzll(u) : 64+__builtin_ctzll(u>>64);
}
int weight(Mask u) { return __builtin_popcountll(u)+__builtin_popcountll(u>>64); }
minstd_rand rng(1);

// Outer availability indexed backwards, so t - outer is a shift.
bool search(Mask ids, Mask low, Mask high, Mask mid, int &budget) {
    if (!ids) return true;
    if (--budget < 0) return false;
    int k = -1, best = N;
    Mask options = 0;
    for (Mask z = ids; z; z &= z-1) {
        int i = first(z);
        int shift = t[i] - (i<m ? (m-1)/2 : n-1);
        Mask u = i<m ? low : high;
        Mask choices = mid & (shift<0 ? u>>-shift : u<<shift);
        int count = weight(choices);
        if (!count) return false;
        if (count < best) {
            k = i; best = count; options = choices;
            if (best == 1) break;
        }
    }
    while (options) {
        Mask pick = options;
        for (int j = rng()%weight(options); j; --j) pick &= pick-1;
        int y = first(pick), a = t[k]-y;
        options ^= bit(y);
        Mask l = low, h = high, b = mid;
        if (!--outer[a]) {
            if (k<m) l ^= bit((m-1)/2-a);
            else h ^= bit(n-1-a);
        }
        if (!--middle[y]) b ^= bit(y);
        x[k] = a;
        if (search(ids^bit(k),l,h,b,budget)) return true;
        ++outer[a]; ++middle[y];
        if (budget<0) return false;
    }
    return false;
}

int nominal(int i) {
    return i<m ? (m-1-i)/2 : n-1-(n-1-i)/2;
}

bool pairUp(int fixed) {
    Mask low = 0, high = 0, mid = 0, ids = 0;
    fill(outer,outer+n,0);
    fill(middle,middle+n,0);
    for (int i = 0; i < n; ++i) {
        ++middle[(m+i)/2];
        if (fixed == (i<m ? 1 : 2)) continue;
        ids |= bit(i);
        ++outer[nominal(i)];
        if (i<m) low |= bit((m-1)/2-nominal(i));
        else high |= bit(n-1-nominal(i));
    }
    for (int i = 0; i < n; ++i) if (!(ids & bit(i))) {
        x[i] = nominal(i);
        int y = t[i]-x[i];
        if (y<0 || y>=n || --middle[y]<0) return false;
    }
    for (int i = 0; i < n; ++i) if (middle[i]) mid |= bit(i);
    for (int tries = fixed ? 1 : 50; tries; --tries) {
        int budget = fixed ? 1000 : 100000;
        if (search(ids,low,high,mid,budget)) return true;
        if (budget>=0) break;
    }
    return false;
}

void replay(int s) {
    int edge[N][2], deg[N]{}, distance = 0;
    bool used[N]{}, row[N]{}, col[N]{};
    int slots[N]{}, pool[N]{};
    int dp[N+1]{}, slack = 0, prev = -1;
    for (int i = 0; i < n; ++i) {
        ++slots[nominal(i)];
        ++pool[(m+i)/2];
        int d = t[i<m ? m-1-i : i];
        assert(prev<d);
        prev = d;
        slack += d-2*i;
        assert(slack>=0 && (i+1!=m || slack==s));
        int best = N*N;
        for (int j = 0; j <= i; ++j)
            best = min(best,dp[j]+(i+1-j)*(i+1-j)/2);
        dp[i+1] = best+2*slack;
    }
    assert(slack==0 && dp[n]==m*m/2+(n-m)*(n-m)/2+2*s);
    for (int i = 0; i < n; ++i) {
        int a = x[i], b = t[i]-a;
        assert(a>=0 && a<n && b>=0 && b<n && deg[a]<2);
        assert((i<m ? a<m/2+(m%2) : a>=(m+n)/2));
        assert(slots[a]-- > 0 && pool[b]-- > 0);
        edge[a][deg[a]++] = i;
        assert(deg[b]<2);
        edge[b][deg[b]++] = i;
    }
    for (int i = 0; i < n; ++i) {
        int a = i;
        while (!row[a]) {
            assert(deg[a]==2);
            int k = edge[a][used[edge[a][0]]], b = t[k]-a;
            assert(!used[k] && !col[b] && (a==x[k] || b==x[k]));
            used[k] = row[a] = col[b] = true;
            distance += abs(a-b);
            a = b;
        }
    }
    for (int i = 0; i < n; ++i) assert(used[i] && row[i] && col[i]);
    assert(distance == dp[n]);
}

int main() {
    vector<int> p;
    int total = 0;
    for (int s = 0; s <= limit; ++s) {
        shapes.clear();
        for (int k = 0; k <= s; ++k) generate(s-k,s,2*k,p);
        int count = 0, joint = 0;
        for (const auto &l : shapes) for (const auto &r : shapes) {
            if (&r < &l || !compatible(l,r,s)) continue;
            m = l.size; n = m+r.size;
            assert(n < 128 && n <= N);
            for (int i = 0; i < n; ++i) {
                const auto &v = i<m ? l.a : r.a;
                int j = i<m ? i : i-m;
                int a = j<int(v.size()) ? v[j] : 0;
                t[i] = nominal(i)+(i<m ? m-1-i/2+a : m+(i-m)/2-a);
            }
            if (!pairUp(1) && !pairUp(2)) {
                ++joint;
                assert(pairUp(0));
            }
            replay(s);
            ++count;
        }
        printf("%d: %zu shapes, %d pairs, %d joint searches\n",s,shapes.size(),count,joint);
        fflush(stdout);
        total += count;
    }
    assert(total == 3753830);
}
