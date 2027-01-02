// every valid (m,x,y,T), 1<=x<y<=m-2, x+y<=m-1:  sweep m0 m1 [sym]
#include "lk.h"
int m,X,Y,n,sym;vector<long>P;vector<int>T;long cnt,bad,nocommon,onepart;double worst;LP L;
void leaf(){Inst q{m,X,Y,T};cnt++;auto r=ranges(q);if(!r.common)nocommon++;if(r.parts.size()==1)onepart++;solveLP(q,r,L);worst=max(worst,L.val);
  if(L.val>1e-6){if(++bad<=20){printf("BAD m=%d x=%d y=%d val=%.4f T=",m,X,Y,L.val);for(int t:T)printf("%d ",t);puts("");fflush(stdout);}}}
void go(int j,long u){if(j==n){if(u==P[2*n])leaf();return;}int lo=j?T[j-1]+1:X,top=m-1+Y,k=n-j;
  for(int t=lo;t<=top-k+1;t++){long v=u+t;if(v<P[2*j+2])continue;if(v+(long)(k-1)*t+(long)k*(k-1)/2>P[2*n])break;
    long mx=0;for(int i=0;i<k-1;i++)mx+=top-i;if(v+mx<P[2*n])continue;T[j]=t;go(j+1,v);}}
// symmetric T (t<->2m-2-t), y=m-1-x : choose first half
void gos(int j,long u){int h=n/2;if(j==h){if(n%2)T[h]=m-1;for(int i=0;i<h;i++)T[n-1-i]=2*m-2-T[i];Inst q{m,X,Y,T};if(valid(q))leaf();return;}
  for(int t=j?T[j-1]+1:X;t<m-1;t++){if(u+t<P[2*j+2])continue;if(m-2-t<h-j-1)break;T[j]=t;gos(j+1,u+t);}}
int main(int c,char**v){int a=atoi(v[1]),b=atoi(v[2]);sym=c>3;for(m=a;m<=b;m++){n=m+1;cnt=bad=nocommon=onepart=0;worst=0;T.assign(n,0);clock_t s=clock();
  for(X=1;X<=m-2;X++)for(Y=X+1;Y<=m-2&&X+Y<=m-1;Y++){if(sym&&X+Y!=m-1)continue;P=pre(slots(m,X,Y));sym?gos(0,0):go(0,0);}
  printf("m=%d fibres=%ld bad=%ld worst=%.2g noncommon=%ld onepart=%ld  %.1fs\n",m,cnt,bad,worst,nocommon,onepart,double(clock()-s)/CLOCKS_PER_SEC);fflush(stdout);}}
