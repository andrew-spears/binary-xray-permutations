// Anchored starts {0,x} at one m: emit those not cleared to (x-1,y+1) by a trail or one cycle then a trail.
#include <algorithm>
#include <iostream>
#include <utility>
using namespace std;

constexpr int limit = MM;  // compile with -DMM=m
using Edge = pair<int, int>;
int m, x, y, left_at[limit+1];
Edge edge[limit+1];

struct Graph {
    int count[limit+1]{};
    Edge arc[limit+1][3];
    void add(int a, int b, int i) {
        arc[a][count[a]++] = {b+1, 1<<i};
        if (a != b) arc[b][count[b]++] = {a+1, 1<<i};
    }
    void pop(int a, int b) {
        --count[a];
        if (a != b) --count[b];
    }
    bool path(int a, int used, int& open) const {
        if (a == y+1) return true;
        if (left_at[a]) open = a;
        for (int j = 0; j < count[a]; ++j) {
            auto [b, bit] = arc[a][j];
            if (!(used & bit) && path(b, used|bit, open)) return true;
        }
        return false;
    }
} partial;

bool cycle(int a, int start, int used) {
    if (a == start && used) {
        Graph g;
        for (int i = 0; i <= m; ++i) g.add(edge[i].first, edge[i].second, i);
        int unused;
        return g.path(x, 0, unused);
    }
    if (a < start || a >= m) return false;
    for (int i = 0; i <= m; ++i) {
        auto [u, v] = edge[i];
        if ((used & (1<<i)) || (a != u && a != v)) continue;
        int b = u+v-a+1;
        edge[i] = {a-1, b};
        bool win = cycle(b, start, used|(1<<i));
        edge[i] = {u, v};
        if (win) return true;
    }
    return false;
}

long long missed;
void enumerate(int i, int a, int lo, int sums) {
    if (!left_at[a]) {
        a = -1;
        if (partial.path(x, 0, a)) return; // persists under completion
        if (i == m+1) {
            ++missed;
            for (int j = 1; j < m; ++j) if (cycle(j, j, 0)) return;
            cout << m << ' ' << x << ' ' << y;
            for (int j = 0; j <= m; ++j)
                cout << ' ' << edge[j].first << ' ' << edge[j].second;
            cout << '\n';
            return;
        }
        // Prefer an unfinished vertex on a reachable trail.
        if (a == -1) for (a = 0; !left_at[a]; ++a) {}
        lo = 0;
    }
    --left_at[a];
    for (int b = max(lo, x-a+1); b < m && a+b <= m-1+y; ++b) {
        int bit = 1<<(a+b);
        if (!left_at[b] || (sums & bit)) continue;
        --left_at[b];
        edge[i] = {a, b};
        partial.add(a, b, i);
        enumerate(i+1, a, b+1, sums|bit);
        partial.pop(a, b);
        ++left_at[b];
    }
    ++left_at[a];
}

int main(int c,char**v) {
    m = MM; int xl=atoi(v[1]), xh=atoi(v[2]);
    for (x = xh; x >= xl; --x) for (y = m-2; y > x+1; --y) {
        missed = 0;
        fill(left_at, left_at+m, 2); ++left_at[x]; ++left_at[y];
        --left_at[0]; --left_at[x]; edge[0]={0,x}; partial.add(0,x,0);
        enumerate(1, x, 0, 1<<x);
        partial.pop(0,x);
        cerr << m << ' ' << x << ' ' << y << " done, no immediate trail: " << missed << endl;
    }
}
