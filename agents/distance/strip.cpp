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

constexpr int width = 10, longest = (2*width+3)/3;
using Profile = array<signed char,longest>;
using List = vector<Profile>;
struct Targets {
    List free, nested;
};
using Letter = pair<int,int>;  // next block size, marked times
using Table = map<Letter,Targets>;
using Key = tuple<int,int,Profile>;
map<Key,Table> cache;

void uniqueList(List& v) {
    sort(v.begin(),v.end());
    v.erase(unique(v.begin(),v.end()),v.end());
}

bool possible(int k, int h, const Profile& b) {
    for (int j = 0; j < k; ++j) {
        if (b[j] < max(0,2*h-2*(k-1-j)) || b[j] > min(2*j+2,2*h+2))
            return false;
        for (int i = 0; i < j; ++i)
            if (b[j] < b[i]-1 || b[j] > b[i]+2*(j-i)+1) return false;
    }
    return true;
}

struct Rectangle {
    int m, k, h;
    Profile b{};
    vector<int> rows[longest];
    Targets out;

    void visit(int i, int previous, bool nested) {
        if (i == m) {
            if (possible(k,h,b)) {
                out.free.push_back(b);
                if (nested) out.nested.push_back(b);
            }
            return;
        }
        for (int mask : rows[i]) {
            for (int j = 0; j < k; ++j) b[j] += (mask>>j)&1;
            // A selected bit j>0 of the previous row requires bit j-1 here.
            visit(i+1,mask,nested && !(previous & ~(2*mask+1)));
            for (int j = 0; j < k; ++j) b[j] -= (mask>>j)&1;
        }
    }

    void run(int g, int word, const Profile& a) {
        auto F = [word](int x) { return __builtin_popcount(word & ((2<<x)-1)); };
        for (int i = 0; i < m; ++i) {
            int available = (word>>(i+1)) & ((1<<k)-1);
            int need = a[i]-F(i);
            if (need < 0 || need > __builtin_popcount(available)) return;
            for (int mask = available; ; mask = (mask-1)&available) {
                if (__builtin_popcount(mask) == need) rows[i].push_back(mask);
                if (!mask) break;
            }
        }
        for (int j = 0; j < k; ++j)
            b[j] = 2*(g+j+1) - __builtin_popcount(word) - F(m+j);
        visit(0,0,true);
        uniqueList(out.free);
        uniqueList(out.nested);
    }
};

const Table& step(int m, int g, const Profile& a) {
    auto [it, fresh] = cache.try_emplace(Key{m,g,a});
    Table& table = it->second;
    if (fresh) {
        for (int k = !m; k <= min(longest,width-m); ++k) {
            for (int word = 0; word < (1<<(m+k)); ++word) {
                int h = g+k-__builtin_popcount(word);
                if (h < -1 || h > k) continue;
                Rectangle rect{};
                rect.m = m; rect.k = k; rect.h = h;
                rect.run(g,word,a);
                if (!rect.out.free.empty()) table[{k,word}] = move(rect.out);
            }
        }
    }
    return table;
}

using State = tuple<int,int,Profile,List>;  // m, g, one free profile, all nested profiles
int main() {
    deque<State> todo;
    set<State> seen;
    auto push = [&](const State& s) {
        if (seen.insert(s).second) todo.push_back(s);
    };
    push({0,0,{},List(1)});
    long long transitions = 0, endings = 0;
    while (!todo.empty()) {
        auto [m,g,a,R] = move(todo.front());
        todo.pop_front();
        for (auto& [letter,targets] : step(m,g,a)) {
            auto [k,word] = letter;
            int h = g+k-__builtin_popcount(word);
            List S;
            for (auto& r : R) {
                auto& table = step(m,g,r);
                auto it = table.find(letter);
                if (it != table.end()) {
                    auto& v = it->second.nested;
                    S.insert(S.end(),v.begin(),v.end());
                }
            }
            uniqueList(S);
            if (!k) {
                assert(!S.empty());
                ++endings;
            } else {
                for (auto& b : targets.free) push({k,h,b,S});
            }
            transitions += targets.free.size();
        }
    }
    printf("%zu states, %lld transitions, %lld endings\n",seen.size(),transitions,endings);
    assert(seen.size() == 287578 && transitions == 39731116 && endings == 194);
}
