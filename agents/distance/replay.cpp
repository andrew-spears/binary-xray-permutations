// g++ -O3 -std=c++17 agents/distance/replay.cpp -o /tmp/distance && /tmp/distance
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error Assertions required
#endif

constexpr int N = 18;
int n, t[N], leftEnd[N], degree[N], countTargets;
bool used[N];
vector<int> candidates[N];

int bound() {
    int F[2*N], B[N]{}, dp[N]{}, cost[N][N];
    for (int i = 0; i < 2*n; ++i)
        F[i] = upper_bound(t, t+n, i) - t;
    for (int r = 1; r < n; ++r) {
        B[r] = B[r-1] + 2*r - F[2*r-2] - F[2*r-1];
        assert(B[r] >= 0);
        dp[r] = N*N;
        int internal = 0;
        for (int l = r-1; l >= 0; --l) {
            internal += F[l+r] - F[2*l+1];
            cost[l][r] = dp[l] + B[l] + internal;
            dp[r] = min(dp[r], cost[l][r]);
        }
    }
    assert(B[n-1] == 0);

    // Intersect the equality conditions over all optimal partitions.
    bool active[N]{};
    active[n-1] = true;
    int lo[N]{}, hi[N];
    fill(hi, hi+n, n-1);
    for (int r = n-1; r > 0; --r) if (active[r]) {
        for (int l = 0; l < r; ++l) if (cost[l][r] == dp[r]) {
            active[l] = true;
            for (int a = 0; a < l; ++a) hi[a] = min(hi[a], r);
            for (int a = l+1; a < n; ++a) lo[a] = max(lo[a], r);
        }
    }
    int result = 2*dp[n-1];
    for (int i = 0; i < n; ++i) {
        result += t[i]%2;
        candidates[i].clear();
        for (int a = max(0,t[i]-n+1); a <= t[i]/2; ++a)
            if (lo[a] <= t[i]-a && t[i]-a <= hi[a])
                candidates[i].push_back(a);
    }
    return result;
}

bool fits(int a, int b) {
    return degree[a] < 2 && degree[b] + (a == b) < 2;
}

bool search(int remaining) {
    if (!remaining) return true;
    int incidences[N]{}, label = -1, vertex = -1, best = N+1;
    for (int i = 0; i < n; ++i) if (!used[i]) {
        int options = 0;
        for (int a : candidates[i]) {
            int b = t[i]-a;
            if (!fits(a,b)) continue;
            ++incidences[a];
            ++incidences[b];
            ++options;
        }
        if (!options) return false;
        if (options < best) best = options, label = i;
    }
    for (int a = 0; a < n; ++a) if (degree[a] < 2) {
        if (degree[a] + incidences[a] < 2) return false;
        if (incidences[a] < best) best = incidences[a], vertex = a;
        if (degree[a] + incidences[a] == 2) {
            vertex = a;
            break;
        }
    }
    for (int i = 0; i < n; ++i) if (!used[i] && (vertex >= 0 || i == label)) {
        for (int a : candidates[i]) {
            int b = t[i]-a;
            if (vertex >= 0 && a != vertex && b != vertex) continue;
            if (!fits(a,b)) continue;
            used[i] = true;
            ++degree[a];
            ++degree[b];
            leftEnd[i] = a;
            if (search(remaining-1)) return true;
            used[i] = false;
            --degree[a];
            --degree[b];
        }
    }
    return false;
}

void check() {
    int expected = bound(), length = 0;
    fill(degree, degree+n, 0);
    fill(used, used+n, false);
    assert(search(n));
    // Orient each component and replay each ID once.
    bool row[N]{}, col[N]{};
    for (int start = 0; start < n; ++start) {
        int a = start;
        while (!row[a]) {
            int i = 0;
            while (i < n && (!used[i] || (leftEnd[i] != a && t[i]-leftEnd[i] != a)))
                ++i;
            assert(i < n);
            int b = t[i]-a;
            assert(0 <= b && b < n && !col[b] && min(a,b) == leftEnd[i]);
            used[i] = false;
            row[a] = col[b] = true;
            length += max(a,b)-min(a,b);
            a = b;
        }
        assert(a == start);
    }
    for (int i = 0; i < n; ++i) assert(row[i] && col[i] && !used[i]);
    assert(length == expected);
    ++countTargets;
}

void walk(int i, int slack) {
    if (i == n) {
        if (!slack) check();
        return;
    }
    int first = max(i ? t[i-1]+1 : 0, 2*i-slack+(i+1<n));
    for (int x = first; x < n+i-slack/(n-i); ++x) {
        t[i] = x;
        walk(i+1, slack+x-2*i);
    }
}

int main() {
    for (n = 1; n <= N; ++n) {
        countTargets = 0;
        walk(0,0);
        printf("%d %d\n", n, countTargets);
        fflush(stdout);
    }
}
