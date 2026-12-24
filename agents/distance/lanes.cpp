// g++ -O3 -std=c++17 agents/distance/lanes.cpp -o /tmp/lanes && /tmp/lanes
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <deque>
#include <map>
#include <set>
#include <tuple>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error Assertions required
#endif

constexpr int K = 8;
using Profile = array<signed char,2*K+1>;
using Pair = pair<Profile,Profile>;
using List = vector<Pair>;
const Profile zero{};

bool take(Profile &a, int p, int x) {
    if (abs(x)>K || a[K+x] >= (x<0 ? 0 : x>0 ? 2 : 2-p)) return false;
    if (p && a[0] && !(x==-K && a[0]==-1)) return false;
    ++a[K+x];
    --a[K];
    if (p) {
        move(a.begin()+1,a.end(),a.begin());
        a.back() = 0;
    }
    return true;
}

map<List,int> ids;
vector<const List*> lists;
int intern(List v) {
    sort(v.begin(),v.end());
    v.erase(unique(v.begin(),v.end()),v.end());
    auto [it,added] = ids.emplace(move(v),lists.size());
    if (added) lists.push_back(&it->first);
    return it->second;
}

int step(int setId, int p, int q, int e) {
    static map<tuple<int,int,int,int>,int> cache;
    auto [it,added] = cache.emplace(make_tuple(setId,p,q,e),0);
    if (added) {
        List v;
        for (const auto &[a,b] : *lists[setId]) {
            for (int x = -K; x <= K; ++x) {
                auto u = a, w = b;
                if (take(u,p,x) && take(w,q,e-x)) v.emplace_back(u,w);
            }
        }
        it->second = intern(move(v));
    }
    return it->second;
}

int finish(int setId) {
    static map<int,int> cache;
    auto [it,added] = cache.emplace(setId,0);
    if (added) {
        List v;
        for (const auto &[a,b] : *lists[setId]) if (a==zero) v.emplace_back(b,zero);
        it->second = intern(move(v));
    }
    return it->second;
}

Profile demand(Profile a) {
    Profile d{};
    for (int i = -K; i <= K; ++i) d[0] += i*a[K+i];
    for (int j = 0; j < 2*K; ++j) {
        int x = -K;
        while (x<=K && !take(a,j%2,x)) ++x;
        assert(x<=K);
        d[j+1] = d[j]+x;
    }
    assert(a==zero && !d.back());
    return d;
}

using Head = pair<Profile,int>;
set<Head> seen;
deque<Head> work;
void submit(Profile d, int id) {
    if (!seen.emplace(d,id).second) return;
    bool attained = false;
    for (const auto &[a,b] : *lists[id]) {
        auto g = demand(a);
        for (int j = 0; j <= 2*K; ++j) assert(g[j]>=d[j]);
        if (g==d) attained = true;
    }
    assert(attained);
    work.emplace_back(d,id);
}

// Next slot parities; height; lower bound on the next letter; profiles;
// remaining demand; most recent heights minus incoming demands (newest first).
using State = tuple<int,int,int,int,int,Profile,Profile>;
long long states, endings;
void part(Profile d, int id) {
    set<State> visited;
    vector<State> stack;
    Profile start;
    start.fill(K+1);
    start[0] = 0;
    for (int q : {0,1}) stack.emplace_back(0,q,d[0],-K,id,d,start);
    while (!stack.empty()) {
        auto [p,q,h,lo,r,f,w] = stack.back();
        bool fresh = visited.insert(stack.back()).second;
        stack.pop_back();
        if (!fresh) continue;
        ++states;
        if (!q && !f[0] && w[1]<=K) {
            ++endings;
            Profile g{};
            g[0] = h;
            for (int j = 1; j < 2*K; ++j)
                for (int i = 0; i*j<2*h; ++i)
                    if (h-w[i]-(i*j+1)/2>g[j]) g[j] = h-w[i]-(i*j+1)/2;
            submit(g,finish(r));
        }
        move(f.begin()+1,f.end(),f.begin());
        f.back() = 0;
        move_backward(w.begin(),w.end()-1,w.end());
        for (int u = max<int>(h+lo,f[0]); u<=K; ++u) {
            int e = u-h;
            w[0] = u-f[0];
            stack.emplace_back(1-p,1-q,u,e+1-p-q,step(r,p,q,e),f,w);
        }
    }
}

int main() {
    submit(zero,intern({{zero,zero}}));
    while (!work.empty()) {
        auto [d,id] = work.front();
        work.pop_front();
        part(d,id);
    }
    printf("%zu heads, %lld states, %lld endings, %zu lists\n",
           seen.size(),states,endings,lists.size());
    assert(seen.size()==1043 && states==18636495 && endings==8839857);
}
