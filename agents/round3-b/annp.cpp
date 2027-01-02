// anneal a flat middle piece (outer maximum equal at the four integral seam states) to minimise
// qmax(p=1)+4*max(0,0.5-qmax(p=1/2)).  Below 1/2 would threaten linkage.   annp L seconds seed
#include "piece.h"
long M(const vector<int>&T,int e,int f){int L=T.size();vector<int>s;for(int i=0;i<=L;i++){s.push_back(i);if(i&&i<L)s.push_back(i);}s[e]--;s[2*L-2+f]++;sort(s.begin(),s.end());auto P=pre(s);vector<long>U(1,0);for(int t:T)U.push_back(U.back()+t);return U[L]-2*wbest(T,P,U);}
int main(int c,char**a){int L=atoi(a[1]);double lim=atof(a[2]);mt19937 g(atoi(a[3]));auto U=[&](int k){return (int)(g()%k);};
  vector<int>s;for(int i=0;i<=L;i++){s.push_back(i);if(i&&i<L)s.push_back(i);}auto P=pre(s);clock_t t0=clock();auto el=[&]{return double(clock()-t0)/CLOCKS_PER_SEC;};double best=9;long ev=0;double minhalf=9;map<int,int>fin;
  auto good=[&](const vector<int>&t){long u=0;if(t[0]<0)return false;for(int i=0;i<L;i++){if(i&&t[i]<=t[i-1])return false;u+=t[i];if(u<P[2*i+2])return false;}return u==P[2*L];};
  auto f=[&](const vector<int>&T){long k=M(T,0,0);if(M(T,0,1)!=k||M(T,1,0)!=k||M(T,1,1)!=k)return 9.;ev++;PLP z;pieceLP(T,z);int R0=z.g.R++;z.g.b.push_back(1);z.g.col[z.P].push_back({R0,1});z.g.c[z.Q]=1;double q1=z.g.solve()?-1:z.g.val;z.g.b[R0]=.5;double qh=z.g.solve()?-1:z.g.val;minhalf=min(minhalf,qh);return q1+.5*qh+4*max(0.,.5-qh);};
  while(el()<lim){vector<int>T(L);for(int i=0;i<L;i++)T[i]=2*i+1;auto mv=[&](vector<int>&t){int k=1+U(3);while(k--){int i=U(L),j=U(L),d=1+(U(3)==0);t[i]+=d;t[j]-=d;}sort(t.begin(),t.end());};
    for(int i=0;i<3000;i++){auto t=T;mv(t);if(good(t))T=t;}double cur=f(T);int N=3000;for(int st=0;st<N&&el()<lim;){auto t=T;mv(t);if(!good(t)||t==T)continue;st++;double e=f(t),tp=.08*(1-double(st)/N)+1e-4;if(e<=cur||exp((cur-e)/tp)*4294967296.>g()){T=t;cur=e;}
      if(cur<best-1e-6){best=cur;printf("L=%d obj=%.4f T=",L,best);for(int q:T)printf("%d ",q);puts("");fflush(stdout);}}fin[lround(cur*1000)]++;}
  printf("L=%d evals=%ld min q linked with p=1/2: %.5f finals:",L,ev,minhalf);for(auto[k,v]:fin)printf(" %d:%d",k,v);puts("");}
