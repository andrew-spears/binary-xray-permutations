// For every uncut T of (n,y): all maximizers.  (1) tie-breaks; (2) how near a bad maximizer is to a good one.   local N
#include "solver.h"
int n,y; vector<int> pre,T; long fib=0,nmax=0,nbad=0,over=0,uniq=0; map<string,long> C; map<string,string> ex; int seenfar=-1;
bool good(const Block&g){Trails r(g,n,y);return r.count(-1,1)&&r.count(0,1);}
void test(){ Fibre f(n,y,T); if(!f.solve(50000000,2000000)){over++;return;} fib++; nmax+=f.sol.size(); uniq+=f.sol.size()==1; vector<char> ok; for(auto&g:f.sol)ok.push_back(good(g));
  auto tie=[&](const char*nm,auto key){ double b=-1e18;int all=1,some=0;for(size_t i=0;i<f.sol.size();i++){double k=key(f.sol[i]);if(k>b+1e-9)b=k,all=1,some=0;if(k>b-1e-9)all&=ok[i],some|=ok[i];} if(!all)C[string(nm)+": some tied optimum bad"]++; if(!some){C[string(nm)+": ALL tied optima bad"]++;} };
  auto sum=[](const Block&g,auto h){double s=0;for(auto&e:g)s+=h(e.first,e.second);return s;};
  bool any=false;for(char c:ok)any|=!c; if(!any)return;
  for(int s:{1,-1}){ tie(s>0?"max cubes":"min cubes",[&](const Block&g){return s*sum(g,[](int a,int b){double d=b-a;return d*d*d;});});
    tie(s>0?"max fourth":"min fourth",[&](const Block&g){return s*sum(g,[](int a,int b){double d=b-a;return d*d*d*d;});});
    tie(s>0?"max sum*len":"min sum*len",[&](const Block&g){return s*sum(g,[](int a,int b){return (double)(a+b)*(b-a);});});
    tie(s>0?"max sum^2*len":"min sum^2*len",[&](const Block&g){return s*sum(g,[](int a,int b){return (double)(a+b)*(a+b)*(b-a);});});
    tie(s>0?"max d_y":"min d_y",[&](const Block&g){return s*sum(g,[](int a,int b){return fabs(a+b-2.0*y)*(b-a);});}); }
  for(size_t i=0;i<ok.size();i++)if(!ok[i]){ nbad++; int md=99,me=99,mr=99; for(size_t j=0;j<ok.size();j++)if(ok[j]){int r=0,e=0;for(int k=0;k<=n;k++){int d=abs(f.sol[i][k].first-f.sol[j][k].first);r=max(r,d);e+=d>0;} if(r<mr||(r==mr&&e<me))mr=r,me=e; (void)md;}
    Trails r(f.sol[i],n,y); C[string("bad maximizer misses side ")+(r.count(-1,1)?"2":"1")]++;
    string k="nearest good maximizer: radius "+to_string(mr)+" edges "+to_string(me); C[k]++; if(!ex.count(k))ex[k]="y="+to_string(y)+": "+show(f.sol[i]); } }
void rec(int j,int last,int s){ int N=n+1, left=N-j, top=n-1+y; if(!left){ if(s==pre[N])test(); return; }
  for(int t=last+1;t<=top-left+1;t++){ int z=s+t; if(j+1<N&&z<=pre[j+1])continue; int r=left-1; if(z+r*t+r*(r+1)/2>pre[N])break; if(z+r*top-r*(r-1)/2<pre[N])continue; T.push_back(t);rec(j+1,t,z);T.pop_back(); } }
int main(int c,char**v){ n=atoi(v[1]); for(y=0;y<=n-2;y++){ vector<int>m{-1,y};for(int i=0;i<n;i++)m.push_back(i),m.push_back(i);sort(m.begin(),m.end());pre.assign(n+2,0);for(int j=0;j<=n;j++)pre[j+1]=pre[j]+m[2*j]+m[2*j+1]; rec(0,-2,0); }
  printf("n=%d uncut fibres %ld (limit hits %ld) unique-max %ld maximizers %ld bad %ld\n",n,fib,over,uniq,nmax,nbad); for(auto&[k,x]:C)printf("   %s: %ld  %s\n",k.c_str(),x,ex.count(k)?ex[k].c_str():""); }
