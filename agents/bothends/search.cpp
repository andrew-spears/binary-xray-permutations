// Untrusted certificate generator. check.py verifies only the emitted proof,
// without assuming completeness or correctness of the search below.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
using Mask = uint64_t;
using Boundary = pair<Mask, Mask>;
using Index = pair<int, int>;
constexpr int origin = 32, maxPorts = 4;
constexpr Mask base = (Mask(1) << origin) - 1;

Mask shift(Mask a, int k) {
    return k >= 0 ? ~(~a << k) : a >> -k;
}

// One end of the board. The right end is viewed in a mirror.
struct Ports {
    int sources = 0, sinks = 0;
    int next[1 << (2 * maxPorts)] = {};
};

struct Pool {
    vector<Boundary> states;
    vector<int> size;
    map<Boundary, int> index;
    vector<vector<Ports>> ports;

    explicit Pool(int cap) : ports(7) {
        // Generate pairs of partitions, recording occupied sites.
        assert(cap <= 16);
        vector<set<Mask>> part(cap + 1);
        part[0].insert(base);
        for (int i = 1; i <= cap; ++i)
            for (Mask x : part[i-1])
                for (Mask z = x & ~(x >> 1); z; z &= z-1)
                    part[i].insert(x ^ (3ULL << __builtin_ctzll(z)));
        for (int s = 0; s <= cap; ++s)
            for (int j = 0; j <= s; ++j)
                for (Mask a : part[j])
                    for (Mask b : part[s-j]) {
                        index[{a,b}] = states.size();
                        states.emplace_back(a,b);
                        size.push_back(s);
                    }
        for (int k = -3; k <= 3; ++k) {
            auto &list = ports[3+k];
            list.resize(states.size());
            for (size_t i = 0; i < states.size(); ++i) {
                auto [a,b] = states[i];
                b = shift(b,k);
                Ports &p = list[i];
                vector<Mask> ends;
                for (Mask z : {b & ~a, a & ~b})
                    for (; z; z &= z-1) ends.push_back(z & -z);
                p.sources = __builtin_popcountll(b & ~a);
                p.sinks = ends.size() - p.sources;
                if (max(p.sources,p.sinks) > maxPorts) continue;
                for (int f = 0; f < (1 << ends.size()); ++f) {
                    if (__builtin_popcount(f) > 2) continue;
                    Mask toggle = 0;
                    for (int z = f; z; z &= z-1) toggle |= ends[__builtin_ctz(z)];
                    int t = __builtin_popcount(f & ((1 << p.sources)-1))
                          - __builtin_popcount(f >> p.sources);
                    auto it = index.find({shift(a ^ toggle,-t), shift(b ^ toggle,t-k)});
                    p.next[f] = it == index.end() ? -1 : it->second;
                }
            }
        }
    }

    void enumerate(const vector<int>& sums, int i, Mask a, Mask b, set<int>& out) const {
        int n = sums.size();
        if (i == n) {
            out.insert(index.at({shift(a,-n), shift(b,-n)}));
            return;
        }
        for (int j = 0; j <= sums[i]; ++j) {
            Mask x = 1ULL << (origin+j), y = 1ULL << (origin+sums[i]-j);
            if (!(a & x) && !(b & y)) enumerate(sums,i+1,a|x,b|y,out);
        }
    }

    set<int> holes(vector<int> sums, bool start) const {
        if (start) sums[0] -= 3;
        set<int> out;
        enumerate(sums,0,base,base,out);
        return out;
    }
};

constexpr int unknown = -10, goal = -9, sent = -8;
struct Action {
    int8_t k = unknown;
    uint8_t rows = 0, cols = 0;
};

struct Game {
    const Pool& pool;
    vector<vector<Action>> table;
    vector<int> offset;

    Game(const Pool& pool, int lowWeight, int highWeight) : pool(pool) {
        const auto &s = pool.size;
        for (int h : s) {
            if (h > lowWeight) break;
            auto [lo,hi] = equal_range(s.begin(),s.end(),h+highWeight-lowWeight);
            offset.push_back(lo-s.begin());
            table.emplace_back(hi-lo);
        }
    }

    Action& at(Index x) {
        auto [i,j] = x;
        return table.at(i).at(j-offset.at(i));
    }

    Index turn(const Ports& a, const Ports& b, int src, int dst) const {
        int u = (src & ((1 << a.sources)-1)) | ((dst & ((1 << a.sinks)-1)) << a.sources);
        int v = (src >> a.sources) | ((dst >> a.sinks) << b.sources);
        return {a.next[u], b.next[v]};
    }

    // A rectangle of winning turns wider + taller than the number of paths
    // meets every pairing. Save such a rectangle for the proof traversal.
    bool tryShift(int i, int j, int k) {
        const auto &a = pool.ports[3+k][i], &b = pool.ports[3-k][j];
        int n = a.sources + b.sources;
        assert(n == a.sinks + b.sinks);
        if (n < 2 || n > maxPorts) return false;
        int common[1 << maxPorts];
        common[0] = (1 << n)-1;
        for (int x = 1; x < (1 << n); ++x) {
            int r = x & -x;
            if (x == r) {
                common[x] = 0;
                for (int c = 1; c < (1 << n); c *= 2) {
                    auto t = turn(a,b,r,c);
                    if (min(t.first,t.second) >= 0 && t.first < int(table.size())
                        && at(t).k != unknown) common[x] |= c;
                }
            } else {
                common[x] = common[r] & common[x-r];
            }
            if (__builtin_popcount(x) + __builtin_popcount(common[x]) > n) {
                at({i,j}) = {int8_t(k), uint8_t(x), uint8_t(common[x])};
                return true;
            }
        }
        return false;
    }

    void emit(int i, int j) {
        Action &action = at({i,j});
        int k = action.k;
        if (k == goal || k == sent) return;
        assert(k != unknown);
        for (int x = action.rows; x; x &= x-1)
            for (int y = action.cols; y; y &= y-1) {
                auto [u,v] = turn(pool.ports[3+k][i],pool.ports[3-k][j],x & -x,y & -y);
                emit(u,v);
            }
        for (auto [a,b] : {pool.states[i],pool.states[j]})
            cout << (a ^ base) << ' ' << (b ^ base) << ' ';
        cout << k << '\n';
        action.k = sent;
    }

    void solve(const vector<int>& a, const vector<int>& b) {
        auto left = pool.holes(a,true), right = pool.holes(b,true);
        auto low = pool.holes(a,false), high = pool.holes(b,false);
        for (int i : low) for (int j : high) at({i,j}).k = goal;
        for (;;) {
            bool done = true;
            for (int i : left) for (int j : right)
                if (at({i,j}).k == unknown) done = false;
            if (done) break;
            bool changed = false;
            for (int i = 0; i < int(table.size()); ++i)
                for (int t = 0; t < int(table[i].size()); ++t)
                    if (table[i][t].k == unknown)
                        for (int k : {0,1,-1,2,-2,3,-3})
                            if (tryShift(i,offset[i]+t,k)) {
                                changed = true;
                                break;
                            }
            if (!changed) throw runtime_error("not certified");
        }
        for (int i : left) for (int j : right) emit(i,j);
    }
};

int weight(const vector<int>& v) {
    int n = v.size();
    return accumulate(v.begin(),v.end(),0) - n*(n-1);
}

vector<int> parse(const string& s) {
    vector<int> v;
    for (char c : s) v.push_back(stoi(string(1,c),nullptr,16));
    return v;
}

int main() {
    ios::sync_with_stdio(false);
    Pool pool(16);
    string left, right;
    while (cin >> left >> right) {
        auto a = parse(left), b = parse(right);
        cout << "# " << left << ' ' << right << '\n';
        Game game(pool,weight(a),weight(b));
        game.solve(a,b);
    }
}
