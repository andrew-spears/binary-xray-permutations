// Nonnesting states at the levels (m,x,y), 1<=x<y<=m-2, sums in [x,m-1+y]: is there a trail x => y+1 ?    nonnest_levels M0 M1
#include "solver.h"
int m,x,y,A[64],B[64]; long tot=0,bad=0,cutbad=0,cuts=0;
bool trail(const vector<vector<pair<int,int>>>&out,int v,unsigned long long u,long&bud){ if(v==y+1)return true; if(v>=m||--bud<0)return false; for(auto[h,i]:out[v])if(!(u>>i&1)&&trail(out,h,u|1ull<<i,bud))return true; return false; }
void leaf(){ tot++; vector<vector<pair<int,int>>> out(m); vector<int> w; for(int i=0;i<=m;i++){out[A[i]].push_back({B[i]+1,i});if(A[i]!=B[i])out[B[i]].push_back({A[i]+1,i});w.push_back(A[i]);w.push_back(B[i]);}
  long bud=100000000; if(trail(out,x,0,bud))return; if(bud<0){puts("undecided");return;} sort(w.begin(),w.end()); int s=0; bool cut=false; for(int j=0;j<m;j++){s+=A[j]+B[j]-w[2*j]-w[2*j+1];if(!s)cut=true;} bad++;cutbad+=cut; if(bad<4){printf("NO TRAIL m=%d x=%d y=%d%s:",m,x,y,cut?" cut":"");for(int i=0;i<=m;i++)printf(" %d,%d",A[i],B[i]);puts("");} }
bool chk(int i){int s=A[i]+B[i];return A[i]<=B[i]&&s<=m-1+y&&s>=x&&(i==0||s>A[i-1]+B[i-1]);}
void rec(int v,int na,int nb){ if(v==m){if(na==m+1&&nb==m+1)leaf();return;} int d=2+(v==x)+(v==y),rest=2*(m-1-v)+(x>v)+(y>v);
  for(int k=0;k<=d;k++){int a=na+k,b=nb+d-k;if(a>m+1||b>m+1||a<b||a-b>rest)continue;for(int i=na;i<a;i++)A[i]=v;for(int i=nb;i<b;i++)B[i]=v;bool ok=true;for(int i=nb;i<b&&ok;i++)ok=chk(i);if(ok)rec(v+1,a,b);} }
int main(int c,char**v){for(m=atoi(v[1]);m<=atoi(v[2]);m++){tot=bad=cutbad=0;for(x=1;x<m;x++)for(y=x+1;y<=m-2;y++)if(x+y<=m-1)rec(0,0,0);printf("m=%d nonnesting states %ld, without the trail %ld (with tight cut %ld)\n",m,tot,bad,cutbad);fflush(stdout);}}
