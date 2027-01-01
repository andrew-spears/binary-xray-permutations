// For every sum set T of (n,y) passing the prefix (Landau) bounds with no tight cut, find the maximum length and a
// maximizer with both sides.   sweep N [y0 y1]     Any failure is printed.
#include "solver.h"
int n,y; vector<int> pre,T; long tot=0,bad=0,infeas=0,uncl=0,maxtry=0,sumtry=0; map<int,long> gap; 
struct Fast:Fibre{ using Fibre::Fibre; };
void test(){ tot++; Fibre f(n,y,T); f.build(); f.dual(400); int s=0;for(int t:T)s+=t; int l=(int)floor(f.UB+1e-6); if(l<0){infeas++;return;} if((l-s)%2)l--; int g0=0;
  for(;l>=0;l-=2,g0++){ for(size_t cap:{(size_t)1,(size_t)8,(size_t)200,(size_t)100000}){ f.run(l,20000000,cap); if(f.sol.empty())break;
      for(auto&g:f.sol){Trails r(g,n,y); if(r.count(-1,1)&&r.count(0,1)){gap[g0]++;maxtry=max(maxtry,(long)cap);return;}}
      if(!f.overflow){bad++;printf("*** ALL %zu MAXIMIZERS MISS A SIDE n=%d y=%d L=%d: %s\n",f.sol.size(),n,y,l,show(f.sol[0]).c_str());fflush(stdout);return;} }
    if(f.overflow){uncl++;printf("UNDECIDED n=%d y=%d: T",n,y);for(int t:T)printf(" %d",t);puts("");return;} }
  infeas++; printf("NO BLOCK n=%d y=%d: T",n,y);for(int t:T)printf(" %d",t);puts(""); }
void rec(int j,int last,int s){ // choose T[j]>last; prefix sums strictly above the margins, except at the end
  int N=n+1, left=N-j, top=n-1+y; if(!left){ if(s==pre[N])test(); return; }
  for(int t=last+1;t<=top-left+1;t++){ int z=s+t; if(j+1<N&&z<=pre[j+1])continue; // remaining left-1 sums: minimum and maximum totals
    int r=left-1; if(z+r*t+r*(r+1)/2>pre[N])break; if(z+r*top-r*(r-1)/2<pre[N])continue; T.push_back(t);rec(j+1,t,z);T.pop_back(); } }
int main(int c,char**v){ n=atoi(v[1]);int y0=c>2?atoi(v[2]):0,y1=c>3?atoi(v[3]):n-2; auto t0=time(0);
  for(y=y0;y<=y1;y++){ vector<int>m{-1,y};for(int i=0;i<n;i++)m.push_back(i),m.push_back(i);sort(m.begin(),m.end());pre.assign(n+2,0);for(int j=0;j<=n;j++)pre[j+1]=pre[j]+m[2*j]+m[2*j+1]; rec(0,-2,0); }
  printf("n=%d y=%d..%d: uncut T %ld, no block %ld, undecided %ld, no good maximizer %ld; most maximizers looked at <= %ld; rounds below the bound:",n,y0,y1,tot,infeas,uncl,bad,maxtry);for(auto&[a,b]:gap)printf(" %d:%ld",a,b);printf("  (%lds)\n",(long)(time(0)-t0)); }
