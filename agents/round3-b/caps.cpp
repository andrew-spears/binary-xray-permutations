#include "gen.h"
int h,X;vector<long>P;vector<int>T;map<pair<int,int>,long>H;long cnt;double best=9;
void go(int j,long u){if(j==h){if(u!=P[2*h])return;cnt++;auto r=prange(T,X);if(!r.ok)puts("notok");double room=r.st?-1:min(r.hi-.5,.5-r.lo);H[{lround(r.lo*1000),lround(r.hi*1000)}]++;
    if(room<best-1e-7){best=room;printf("  h=%d x=%d p in [%.5f,%.5f] st=%d T=",h,X,r.lo,r.hi,r.st);for(int t:T)printf("%d ",t);puts("");fflush(stdout);}return;}
  int k=h-j;for(int t=j?T[j-1]+1:X;;t++){long v=u+t;if(v+(long)(k-1)*t+(long)k*(k-1)/2>P[2*h])break;if(v<P[2*j+2])continue;T[j]=t;go(j+1,v);}}
int main(int c,char**a){for(h=atoi(a[1]);h<=atoi(a[2]);h++){cnt=0;H.clear();T.assign(h,0);best=9;for(X=1;X<h-1;X++){int m=2*h-1;P=pre(slots(m,X,m-1-X));go(0,0);}
  printf("h=%d (m=%d) caps=%ld:",h,2*h-1,cnt);int k=0;for(auto[q,n]:H)if(k++<14)printf(" [%.3f,%.3f]:%ld",q.first/1000.,q.second/1000.,n);puts("");fflush(stdout);}}
