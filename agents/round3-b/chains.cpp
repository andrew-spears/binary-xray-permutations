// cap 1234 + every sequence of r pieces (length<=L) + reflected cap; full linkage LP.  chains r L [sample seed]
#include "piece.h"
vector<vector<int>> pcs;
void gen(int L){vector<int>s,T(L);for(int i=0;i<=L;i++){s.push_back(i);if(i&&i<L)s.push_back(i);}auto P=pre(s);function<void(int,long)>go=[&](int j,long u){if(j==L){if(u==P[2*L])pcs.push_back(T);return;}
  int k=L-j;for(int t=j?T[j-1]+1:0;;t++){long v=u+t;if(v+(long)(k-1)*t+(long)k*(k-1)/2>P[2*L])break;if(v<P[2*j+2])continue;T[j]=t;go(j+1,v);}};go(0,0);}
int main(int c,char**a){int r=atoi(a[1]),L=atoi(a[2]);for(int l=2;l<=L;l++)gen(l);long N=1;for(int i=0;i<r;i++)N*=pcs.size();long S=c>3?atol(a[3]):0;mt19937_64 g(c>4?atoi(a[4]):1);
  long bad=0,n=0;LP lp;for(long i=0;i<(S?S:N);i++){long k=S?(long)(g()%N):i;vector<vector<int>>p;for(int j=0;j<r;j++)p.push_back(pcs[k%pcs.size()]),k/=pcs.size();auto q=chain(p);auto R=ranges(q);if(!R.common)puts("noncommon");solveLP(q,R,lp);n++;
    if(lp.val>1e-6&&bad++<8){printf("BAD m=%d val=%.5f max %ld %ld pieces",q.m,lp.val,R.maxI,R.maxO);for(auto&x:p){printf(" |");for(int t:x)printf(" %d",t);}puts("");fflush(stdout);}}
  printf("r=%d L<=%d pieces=%zu chains=%ld bad=%ld\n",r,L,pcs.size(),n,bad);}
