// Exact maximizers of sum|a-b| in a fibre (n,y,T): Lagrangian bound, then exact cover search within the bound.
#pragma once
#include <bits/stdc++.h>
using namespace std; typedef vector<pair<int,int>> Block;
struct Fibre {
  int n,y; vector<int> T; int N; // N=n+1 sums
  vector<double> u; double UB; struct Opt{int a,b;double c;}; vector<vector<Opt>> op; vector<double> top;
  long nodes,limit; bool overflow; int L=-1; vector<Block> sol; size_t cap; vector<int> deg,pick; double budget; int nsol;
  Fibre(int n,int y,vector<int> T):n(n),y(y),T(T),N(T.size()){ sort(this->T.begin(),this->T.end()); }
  int D(int v){return v==-1?1:v==y?3:2;}
  void build(){ op.assign(N,{}); for(int i=0;i<N;i++)for(int b=T[i]-(T[i]>=0?T[i]/2:-1);b<n;b++){int a=T[i]-b; if(a>b)continue; if(a<-1)break; op[i].push_back({a,b,0});} }
  void dual(int iters){ u.assign(n+1,0); for(int v=-1;v<n;v++)u[v+1]=fabs(v-(n-1)/2.0)/1.5; vector<double> best; double bu=1e18; vector<double> g(n+1),h(n+1,0); double step=0.6; int stall=0;
    for(int it=0;it<iters;it++){ double ub=0; for(int v=-1;v<n;v++)ub+=D(v)*u[v+1],g[v+1]=D(v);
      for(int i=0;i<N;i++){double m=-1e18;int k=-1;for(size_t j=0;j<op[i].size();j++){auto&o=op[i][j];double c=o.b-o.a-u[o.a+1]-u[o.b+1];if(c>m)m=c,k=j;} if(k<0){UB=-1;return;} ub+=m;g[op[i][k].a+1]--;g[op[i][k].b+1]--;}
      if(ub<bu-1e-9){bu=ub;best=u;stall=0;}else if(++stall>12){step*=0.75;stall=0;u=best;if(step<1e-3)break;}
      double nn=0;for(int v=0;v<=n;v++){h[v]=0.6*h[v]+g[v];nn+=h[v]*h[v];} if(nn<1e-12)break; for(int v=0;v<=n;v++)u[v]-=step*h[v]/sqrt(nn)*1.0; }
    u=best;UB=bu; top.assign(N,-1e18); for(int i=0;i<N;i++){for(auto&o:op[i]){o.c=o.b-o.a-u[o.a+1]-u[o.b+1];top[i]=max(top[i],o.c);} for(auto&o:op[i])o.c=top[i]-o.c; sort(op[i].begin(),op[i].end(),[](const Opt&p,const Opt&q){return p.c<q.c;});} }
  bool ok(const Opt&o){ return o.a==o.b? deg[o.a+1]>=2 : deg[o.a+1]>0&&deg[o.b+1]>0; }
  void dfs(int left,double bud){ if(overflow)return; if(++nodes>limit){overflow=true;return;}
    if(!left){ Block g;for(int i=0;i<N;i++)g.push_back({op[i][pick[i]].a,op[i][pick[i]].b}); nsol++; if(sol.size()<cap)sol.push_back(g); else overflow=true; return; }
    static thread_local int av[80]; int arr[80]={0}; (void)av; int bi=-1,bc=INT_MAX;
    for(int i=0;i<N;i++)if(pick[i]<0){int c=0;for(size_t j=0;j<op[i].size();j++){auto&o=op[i][j];if(o.c>bud)break;if(ok(o)){c++;arr[o.a+1]++;arr[o.b+1]++;}} if(!c)return; if(c<bc)bc=c,bi=i;}
    int bv=-1; for(int v=0;v<=n;v++)if(deg[v]){ if(arr[v]<deg[v])return; int c=arr[v]-deg[v]+1; if(deg[v]==1&&c<bc)bc=c,bv=v,bi=-1; }
    if(bi>=0){ for(size_t j=0;j<op[bi].size();j++){auto o=op[bi][j];if(o.c>bud)break;if(!ok(o))continue; pick[bi]=j;deg[o.a+1]--;deg[o.b+1]--;dfs(left-1,bud-o.c);deg[o.a+1]++;deg[o.b+1]++;pick[bi]=-1;} }
    else for(int i=0;i<N;i++)if(pick[i]<0)for(size_t j=0;j<op[i].size();j++){auto o=op[i][j];if(o.c>bud)break;if((o.a+1!=bv&&o.b+1!=bv)||!ok(o))continue; pick[i]=j;deg[o.a+1]--;deg[o.b+1]--;dfs(left-1,bud-o.c);deg[o.a+1]++;deg[o.b+1]++;pick[i]=-1;} }
  void run(int len,long lim,size_t cap_){ cap=cap_;limit=lim;nodes=0;overflow=false;sol.clear();nsol=0;deg.assign(n+1,2);deg[0]=1;deg[y+1]++;pick.assign(N,-1); dfs(N,UB-len+1e-6); }
  // all maximizers; returns false if empty or limits hit
  bool solve(long lim=200000,size_t cap_=3000,int lower=0){ build(); int s=0,w=-1+y;for(int t:T)s+=t;for(int v=0;v<n;v++)w+=2*v; if(s!=w)return false; dual(400); if(UB<0)return false;
    int l=(int)floor(UB+1e-6); if((l-s)%2)l--; long tot=0; for(;l>=lower;l-=2){ run(l,lim-tot,cap_);tot+=nodes; if(!sol.empty()){L=l;return !overflow;} if(overflow)return false; } return false; }
};
struct Trails{ int n,y; vector<vector<pair<int,int>>> out; long cap,cnt,bud;
  Trails(const Block&g,int n,int y):n(n),y(y),out(n+2){ for(size_t i=0;i<g.size();i++){auto[a,b]=g[i];out[a+1].push_back({b+1,(int)i});if(a!=b)out[b+1].push_back({a+1,(int)i});} }
  void go(int v,unsigned __int128 used){ if(cnt>=cap||bud--<=0)return; if(v==y+1){cnt++;return;} if(v>=n)return; for(auto[h,i]:out[v+1])if(!(used>>i&1))go(h,used|(unsigned __int128)1<<i); }
  long count(int s,long c,long b=LONG_MAX){cap=c;cnt=0;bud=b;go(s,0); if(bud<=0&&!cnt)return -1; return cnt;} };
// 1 trail found, 0 proved absent (search exhausted), -1 undecided. Randomized restarts first, then exhaustive search.
inline int hastrail(const Block&g,int n,int y,int s,long full=3000000,int restarts=400){ static mt19937_64 rg(12345); Trails r(g,n,y); vector<char> can(n+2,0); can[y+2]=1; for(bool ch=true;ch;){ch=false;for(int v=-1;v<n;v++)if(!can[v+1])for(auto[h,i]:r.out[v+1])if(can[h+1]){can[v+1]=1;ch=true;break;}}
  if(!can[s+1])return 0; vector<char> used(g.size()); long bud; function<int(int)> go=[&](int v)->int{ if(v==y+1)return 1; if(--bud<=0)return -1; auto o=r.out[v+1]; shuffle(o.begin(),o.end(),rg); for(auto[h,i]:o)if(!used[i]&&can[h+1]){used[i]=1;int z=go(h);used[i]=0;if(z)return z;} return 0; };
  for(int k=0;k<restarts;k++){bud=300+20*k;int z=go(s);if(z>=0)return z;} bud=full; return go(s); }
inline bool tightcut(int n,int y,const vector<int>&T){ vector<int> m{-1,y};for(int v=0;v<n;v++)m.push_back(v),m.push_back(v);sort(m.begin(),m.end());int s=0;for(int j=0;j<n;j++){s+=T[j]-m[2*j]-m[2*j+1];if(!s)return true;}return false; }
inline string show(const Block&g){string s;for(auto&e:g)s+=(s.empty()?"":" ")+to_string(e.first)+","+to_string(e.second);return s;}
