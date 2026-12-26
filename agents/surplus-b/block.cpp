// Two-sidedness of terminal blocks (n,y), 0 <= y <= n-2.
// Block: vertices -1..n-1, degree 2 except -1 (once) and y (three times);
// n+1 edges with distinct sums, each <= n-1+y.  An edge {a,b} gives the arcs
// a -> b+1 and b -> a+1.  Side 1: a trail -1 => y+1, side 2: a trail 0 => y+1,
// each edge used at most once.  A component (steps of radius one that keep the
// same degrees) is two-sided if both sides occur among its states.
//   block all N0 N1            exhaustive
//   block rand N0 N1 COUNT SEED  random states, then random closed-trail moves
//   block hard N0 N1 COUNT SEED  the same, after annealing towards few moves
#include <bits/stdc++.h>
using namespace std;
typedef pair<int,int> E; typedef vector<E> G; typedef unsigned __int128 U;
const int X = 130;
int n, y; struct Arc { int head, id; }; vector<Arc> out[X];   // index vertex+1
void build(const G& g) {
    for (int i = 0; i <= n+1; i++) out[i].clear();
    for (int i = 0; i < (int)g.size(); i++) {
        auto [a,b] = g[i];
        out[a+1].push_back({b+1,i}); if (a != b) out[b+1].push_back({a+1,i});
    }
}
long budget;                       // DFS nodes left; exhaustive mode never runs out
bool trail(int v, U used) {
    if (v == y+1) return true;
    if (v >= n || budget-- <= 0) return false;
    for (auto& e : out[v+1]) if (!(used>>e.id&1) && trail(e.head, used|(U)1<<e.id)) return true;
    return false;
}
int sides(const G& g, long cap) {
    build(g); budget = cap; int s = trail(-1,0); budget = cap; return s | (trail(0,0) ? 2 : 0);
}
string show(const G& g) {
    G h = g; sort(h.begin(),h.end(),[](E p,E q){return p.first+p.second<q.first+q.second;});
    string s = "n="+to_string(n)+" y="+to_string(y)+":";
    for (auto& e : h) s += " "+to_string(e.first)+","+to_string(e.second); return s;
}
// ---- exhaustive ----
int need[X], left_[X]; G cur; map<string,long> cnt; string far_example; int maxdist;
void setneed() { fill(need,need+X,0); need[0]=1; for (int i=0;i<n;i++) need[i+1]=2; need[y+1]++; }
// call f on every state reached by one step; stop when f returns true
template<class F> bool nbr(const G& g, int i, G& o, F& f) {
    if (i == (int)g.size()) return f(o);
    auto [a,b] = g[i]; bool r = false;
    for (int d = 1; d >= -1 && !r; d--) {
        int u = a-d, v = b+d; if (u > v || u < -1 || v > n-1) continue;
        if (!need[u+1]) continue; need[u+1]--;
        if (need[v+1]) { need[v+1]--; o.push_back({u,v}); r = nbr(g,i+1,o,f); o.pop_back(); need[v+1]++; }
        need[u+1]++;
    }
    return r;
}
int distance_(const G& g, int want) {   // steps to a state with the wanted side, -1 if none
    map<G,int> seen; deque<G> q{g}; seen[g] = 0;
    while (!q.empty()) {
        G h = q.front(); q.pop_front(); int d = seen[h], hit = 0; setneed(); G o;
        auto f = [&](const G& w) {
            if (seen.count(w)) return false;
            seen[w] = d+1; if (sides(w,LONG_MAX) & want) { hit = d+1; return true; }
            q.push_back(w); return false; };
        nbr(h,0,o,f); if (hit) return hit;
    }
    return -1;
}
void leaf() {
    int s = sides(cur,LONG_MAX); assert(s);
    if (s == 3) { cnt["both"]++; return; }
    // quick: is some neighbour good?
    setneed(); G o; auto f = [&](const G& w) { return (sides(w,LONG_MAX) & (3-s)) != 0; };
    int d = nbr(cur,0,o,f) ? 1 : distance_(cur,3-s);
    cnt[d < 0 ? "ONE-SIDED" : "dist"+to_string(d)]++;
    if (d < 0) printf("COUNTEREXAMPLE %s\n", show(cur).c_str());
    if (d > maxdist) maxdist = d, far_example = show(cur);
}
void enumerate(int a, int lo, U sums) {
    while (a < n && !left_[a+1]) a++, lo = -5;
    if (a >= n) { leaf(); return; }
    left_[a+1]--;
    for (int b = max(a,lo); b < n && a+b <= n-1+y; b++) {
        if (a+b < -1 || !left_[b+1] || (sums>>(a+b+1)&1)) continue;
        left_[b+1]--; cur.push_back({a,b}); enumerate(a,b+1,sums|(U)1<<(a+b+1)); cur.pop_back(); left_[b+1]++;
    }
    left_[a+1]++;
}
// ---- sampling ----
mt19937_64 rng; int rnd(int k) { return rng()%k; }
bool valid(const G& g) {
    static bool s[2*X]; bool ok = true; int i = 0;
    for (; i < (int)g.size(); i++) { int t = g[i].first+g[i].second+1; if (t < 0 || t > n+y || s[t]) { ok = false; break; } s[t] = true; }
    for (int j = 0; j < i; j++) s[g[j].first+g[j].second+1] = false;
    return ok;
}
bool randomstate(G& g) {           // degree-preserving swaps from a random pairing
    vector<int> v{-1,y}; for (int i=0;i<n;i++) v.push_back(i), v.push_back(i);
    shuffle(v.begin(),v.end(),rng); g.clear();
    for (size_t i=0;i<v.size();i+=2) g.push_back(minmax(v[i],v[i+1]));
    vector<int> c(2*X,0); auto k=[&](E e){return e.first+e.second+1;};
    auto cost=[&](int t){return t<0||t>n+y?3*c[t]:c[t]*(c[t]-1)/2;};
    for (auto& e:g) c[k(e)]++; long tot=0; for (int t=0;t<2*n+2;t++) tot+=cost(t);
    for (long it=0; it<400000 && tot; it++) {
        int i=rnd(n+1), j=rnd(n+1); if (i==j) continue; E p=g[i],q=g[j];
        if (rnd(2)) swap(q.first,q.second);
        E p2=minmax(p.first,q.second), q2=minmax(q.first,p.second);
        set<int> ts{k(p),k(g[j]),k(p2),k(q2)}; long before=0,after=0;
        for (int t:ts) before+=cost(t); c[k(p)]--;c[k(g[j])]--;c[k(p2)]++;c[k(q2)]++;
        for (int t:ts) after+=cost(t);
        if (after<=before || rnd(200)==0) { g[i]=p2; g[j]=q2; tot+=after-before; }
        else { c[k(p)]++;c[k(g[j])]++;c[k(p2)]--;c[k(q2)]--; }
    }
    return !tot;
}
bool closedmove(G& g) {            // random closed trail: strip the walk to its first loop
    build(g); int v = rnd(n), s[X]; vector<pair<int,int>> w; U used=0; fill(s,s+X,-1);
    while (true) {
        if (v >= n) return false;
        if (s[v+1] >= 0) break;
        s[v+1]=w.size(); vector<Arc> c; for (auto& e:out[v+1]) if (!(used>>e.id&1)) c.push_back(e);
        if (c.empty()) return false; Arc e=c[rnd(c.size())]; used|=(U)1<<e.id; w.push_back({v,e.id}); v=e.head;
    }
    for (size_t i=s[v+1]; i<w.size(); i++) { auto [a,id]=w[i]; int b=g[id].first+g[id].second-a; g[id]=minmax(a-1,b+1); }
    return true;
}
int freedom(const G& g) { set<G> z; G h; for (int i=0;i<300;i++) { h=g; if (closedmove(h) && h!=g) z.insert(h); } return z.size(); }
int main(int c, char** v) {
    string mode=v[1]; int N0=atoi(v[2]), N1=atoi(v[3]);
    if (mode=="all") { for (n=N0;n<=N1;n++) { cnt.clear(); maxdist=0; far_example="";
        for (y=0;y<=n-2;y++) { fill(left_,left_+X,0); left_[0]=1; for (int i=0;i<n;i++) left_[i+1]=2; left_[y+1]++; enumerate(-1,-5,0); }
        printf("n=%d",n); for (auto& k:cnt) printf("  %s %ld",k.first.c_str(),k.second);
        if (maxdist>1) printf("  farthest %s",far_example.c_str()); puts(""); fflush(stdout); }
        return 0; }
    long count=atol(v[4]), made=0, one=0, open=0, worst=0; rng.seed(atol(v[5])); string wex; map<int,long> hist;
    for (long i=0;i<count;i++) {
        n=N0+rnd(N1-N0+1); int gap=1+(rnd(2)?rnd(3):rnd(max(1,n/3))); y=max(0,n-1-gap);
        G g; if (!randomstate(g)) continue; made++;
        if (mode=="hard") { int f=INT_MAX; if (sides(g,3000)!=3) f=freedom(g);
            for (int it=0; it<1500; it++) { int p=rnd(n+1),q=rnd(n+1); if (p==q) continue; G h=g; E a=h[p],b=h[q];
                if (rnd(2)) swap(b.first,b.second); h[p]=minmax(a.first,b.second); h[q]=minmax(b.first,a.second);
                if (!valid(h)) continue; int f2 = sides(h,3000)==3 ? INT_MAX : freedom(h);
                if (f2<=f || (f2<INT_MAX && rnd(20)==0)) g=h, f=f2; } }
        int s=sides(g,200000); if (s==3) continue; one++;
        if (!s) { s=3; puts("budget"); continue; }
        G h=g; long st=0; const long lim=200000; bool ok=false;
        for (; st<lim && !ok; ) { if (closedmove(h)) { st++; ok=(sides(h,3000)&(3-s))!=0; } else st++; }
        if (!ok) { open++; printf("UNRESOLVED %s\n",show(g).c_str()); }
        else if (st>worst) worst=st, wex=show(g);
    }
    printf("%s n=%d..%d: states %ld, one-sided at first %ld, unresolved %ld, most random moves %ld\n  %s\n",mode.c_str(),N0,N1,made,one,open,worst,wex.c_str());
}
