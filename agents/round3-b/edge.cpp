// flat middle pieces: largest q linked with p=1, 1/2 ; (by reflection this covers p for q=0,1/2)
#include "piece.h"
long M(const vector<int>&T,int e,int f){int L=T.size();vector<int>s;for(int i=0;i<=L;i++){s.push_back(i);if(i&&i<L)s.push_back(i);}s[e]--;s[2*L-2+f]++;sort(s.begin(),s.end());auto P=pre(s);vector<long>U(1,0);for(int t:T)U.push_back(U.back()+t);return U[L]-2*wbest(T,P,U);}
int main(int c,char**a){for(int L=atoi(a[1]);L<=atoi(a[2]);L++){vector<int>s,T(L);for(int i=0;i<=L;i++){s.push_back(i);if(i&&i<L)s.push_back(i);}auto P=pre(s);map<int,pair<long,vector<int>>>h[4];long n=0;
  function<void(int,long)>go=[&](int j,long u){if(j==L){if(u!=P[2*L])return;long k=M(T,0,0);if(M(T,0,1)!=k||M(T,1,0)!=k||M(T,1,1)!=k)return;n++;
      PLP z;pieceLP(T,z);int R0=z.g.R++;z.g.b.push_back(1);z.g.col[z.P].push_back({R0,1});
      for(int w=0;w<4;w++){z.g.b[R0]=w==0?1:w==1?.5:w==2?0:.25;z.g.c.assign(z.g.col.size(),0);z.g.c[z.Q]=1;int st=z.g.solve();int key=st?-1:lround(z.g.val*1000);auto&e=h[w][key];if(!e.first++)e.second=T;}return;}
    int k=L-j;for(int t=j?T[j-1]+1:0;;t++){long v=u+t;if(v+(long)(k-1)*t+(long)k*(k-1)/2>P[2*L])break;if(v<P[2*j+2])continue;T[j]=t;go(j+1,v);}};go(0,0);
  printf("L=%d flat=%ld\n",L,n);const char*nm[]={"1","1/2","0","1/4"};for(int w=0;w<4;w++){printf("  p=%s  qmax:",nm[w]);int q=0;for(auto&[t,e]:h[w])if(q++<7){printf(" %.3f:%ld",t/1000.,e.first);}auto&e=h[w].begin()->second;printf("  worst");for(int t:e.second)printf(" %d",t);puts("");}fflush(stdout);}}
