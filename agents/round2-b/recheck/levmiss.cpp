// General level (m,x,y), 0<=x<y<=m-1: vertices 0..m-1 twice, x and y once more; m+1 edges, distinct sums in [x, m-1+y].
// For every T obeying the prefix bounds: does some maximizer have a trail x => y+1 ?      levels M0 M1 [all]
#include <bits/stdc++.h>
using namespace std; typedef vector<pair<int,int>> Block;
int m,x,y; vector<int> T,pre; vector<int> dg; bool full=false;
struct Opt{int a,b;double c;};
struct S{ int N; vector<vector<Opt>> op; vector<double> u; double UB; vector<int> deg,pick; long nodes,lim; bool over; size_t cap; vector<Block> sol;
 bool build(){ N=m+1; op.assign(N,{}); for(int i=0;i<N;i++){for(int b=(T[i]+1)/2;b<m&&b<=T[i];b++)op[i].push_back({T[i]-b,b,0}); if(op[i].empty())return false;} 
  u.assign(m,0); for(int v=0;v<m;v++)u[v]=fabs(v-(m-1)/2.0)/1.5; vector<double> best=u,g(m),h(m,0); double bu=1e18,step=0.6; int stall=0;
  for(int it=0;it<400;it++){ double ub=0;for(int v=0;v<m;v++)ub+=dg[v]*u[v],g[v]=dg[v]; for(int i=0;i<N;i++){double M=-1e18;int k=0;for(size_t j=0;j<op[i].size();j++){auto&o=op[i][j];double c=o.b-o.a-u[o.a]-u[o.b];if(c>M)M=c,k=j;}ub+=M;g[op[i][k].a]--;g[op[i][k].b]--;}
   if(ub<bu-1e-9)bu=ub,best=u,stall=0;else if(++stall>12){step*=.75;stall=0;u=best;if(step<1e-3)break;} double nn=0;for(int v=0;v<m;v++){h[v]=.6*h[v]+g[v];nn+=h[v]*h[v];}if(nn<1e-12)break;for(int v=0;v<m;v++)u[v]-=step*h[v]/sqrt(nn);}
  u=best;UB=bu;for(auto&O:op){double t=-1e18;for(auto&o:O){o.c=o.b-o.a-u[o.a]-u[o.b];t=max(t,o.c);}for(auto&o:O)o.c=t-o.c;sort(O.begin(),O.end(),[](const Opt&p,const Opt&q){return p.c<q.c;});} return true;}
 bool ok(const Opt&o){return o.a==o.b?deg[o.a]>=2:deg[o.a]>0&&deg[o.b]>0;}
 void dfs(int left,double bud){ if(over)return; if(++nodes>lim){over=true;return;} if(!left){Block g;for(int i=0;i<N;i++)g.push_back({op[i][pick[i]].a,op[i][pick[i]].b}); if(sol.size()<cap)sol.push_back(g);else over=true;return;}
  int arr[64]={0},bi=-1,bc=INT_MAX; for(int i=0;i<N;i++)if(pick[i]<0){int c=0;for(auto&o:op[i]){if(o.c>bud)break;if(ok(o))c++,arr[o.a]++,arr[o.b]++;}if(!c)return;if(c<bc)bc=c,bi=i;} for(int v=0;v<m;v++)if(arr[v]<deg[v])return;
  for(size_t j=0;j<op[bi].size();j++){auto o=op[bi][j];if(o.c>bud)break;if(!ok(o))continue;pick[bi]=j;deg[o.a]--;deg[o.b]--;dfs(left-1,bud-o.c);deg[o.a]++;deg[o.b]++;pick[bi]=-1;} }
 void run(int L,size_t c){cap=c;lim=30000000;nodes=0;over=false;sol.clear();deg=dg;pick.assign(N,-1);dfs(N,UB-L+1e-6);} };
long bud; bool trail(const Block&g){ vector<vector<pair<int,int>>> out(m+1); for(size_t i=0;i<g.size();i++){auto[a,b]=g[i];out[a].push_back({b+1,(int)i});if(a!=b)out[b].push_back({a+1,(int)i});} function<bool(int,unsigned)> go=[&](int v,unsigned us)->bool{if(v==y+1)return true;if(v>=m)return false;for(auto[h,i]:out[v])if(!(us>>i&1)&&go(h,us|1u<<i))return true;return false;};return go(x,0);}
string show(const Block&g){string s;for(auto&e:g)s+=" "+to_string(e.first)+","+to_string(e.second);return s;}
long tot,bad,none,und,mx,mb,below,anybad,cutT;
void test(bool cut){ tot++;cutT+=cut; S f; if(!f.build()){none++;return;} int s=0;for(int t:T)s+=t; int l=(int)floor(f.UB+1e-6);if((l-s)&1)l--; bool first=true;
 for(;l>=0;l-=2){ for(size_t cap:{(size_t)(full?1000000:1),(size_t)20,(size_t)1000000}){ f.run(l,cap); if(f.sol.empty())break; int good=0;for(auto&g:f.sol){if(trail(g)){good++;if(!full)return;}} if(full&&!f.over){ if(getenv("SHOW"))for(auto&g:f.sol)if(!trail(g))printf("   lacks it (%d of %zu maximizers good): m=%d x=%d y=%d%s:%s\n",good,f.sol.size(),m,x,y,cut?" (tight cut)":"",show(g).c_str()); mx+=f.sol.size();mb+=f.sol.size()-good;if(good)return;}
   if(!f.over){ bad++; if(bad<=5)printf("*** NO MAXIMIZER (of %zu) HAS x=>y+1: m=%d x=%d y=%d L=%d%s:%s\n",f.sol.size(),m,x,y,l,cut?" (tight cut)":"",show(f.sol[0]).c_str());
     bool any=false; for(int q=l-2;q>=0&&!any;q-=2){f.run(q,1000000);for(auto&g:f.sol)if(trail(g)){any=true;if(bad<=5)printf("      but length %d has:%s\n",q,show(g).c_str());break;}} if(!any){anybad++;printf("   !!!!! NO MEMBER OF THIS FIBRE HAS THE TRAIL\n");} fflush(stdout); return; } }
   if(f.over){und++;return;} if(first)below++,first=false;printf("MISS %d %d %d %d %.6f T",m,x,y,l,f.UB);for(int t:T)printf(" %d",t);puts(""); } none++; if(none<5){printf("no solution m=%d x=%d y=%d T",m,x,y);for(int t:T)printf(" %d",t);puts("");} }
void rec(int j,int last,int s,bool cut){ int N=m+1,left=N-j,top=m-1+y; if(!left){if(s==pre[N])test(cut);return;}
 for(int t=max(last+1,x);t<=top-left+1;t++){int z=s+t;if(z<pre[j+1])continue;int r=left-1;if(z+r*t+r*(r+1)/2>pre[N])break;if(z+r*top-r*(r-1)/2<pre[N])continue;T.push_back(t);rec(j+1,t,z,cut||(j+1<N&&z==pre[j+1]));T.pop_back();} }
int main(int c,char**v){ full=c>3; for(m=atoi(v[1]);m<=atoi(v[2]);m++){ tot=bad=none=und=mx=mb=below=anybad=cutT=0; auto t0=time(0); for(x=1;x<m;x++)for(y=x+1;y<m;y++){ if(x+y>m-1)continue; // reflection v -> m-1-v
   dg.assign(m,2);dg[x]++;dg[y]++; vector<int>w{x,y};for(int i=0;i<m;i++)w.push_back(i),w.push_back(i);sort(w.begin(),w.end());pre.assign(m+2,0);for(int j=0;j<=m;j++)pre[j+1]=pre[j]+w[2*j]+w[2*j+1]; rec(0,-1,0,false);} 
  printf("m=%d fibres %ld (with tight cut %ld) no solution %ld undecided %ld | no maximizer with the trail %ld, no member at all %ld | LP bound missed %ld",m,tot,cutT,none,und,bad,anybad,below); if(full)printf(" | maximizers %ld without the trail %ld",mx,mb); printf(" (%lds)\n",(long)(time(0)-t0));fflush(stdout);} return 0; }
