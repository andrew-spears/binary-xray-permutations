// anneal strict T (inner slack>=1) minimising lambda*.  annl m seconds seed
#include "gen.h"
int main(int c,char**a){int m=atoi(a[1]),n=m+1;double lim=atof(a[2]);mt19937 g(atoi(a[3]));auto U=[&](int k){return (int)(g()%k);};double best=99;clock_t s=clock();auto el=[&]{return double(clock()-s)/CLOCKS_PER_SEC;};long ev=0;map<int,int>fin;
  while(el()<lim){int x=1+(U(2)?0:U(max(1,m/3))),y=m-2-(U(2)?0:U(max(1,m/3)));if(y<=x)continue;auto P=pre(slots(m,x,y));long tot=P[2*n];vector<int>T(n);int s0=tot/n-(n-1)/2;long u=0;for(int i=0;i<n;i++)u+=T[i]=s0+i;for(int i=n-1;u<tot;i=i?i-1:n-1)T[i]++,u++;for(int i=0;u>tot;i=(i+1)%n)T[i]--,u--;
    auto good=[&](const vector<int>&t){if(t[0]<x||t[n-1]>m-1+y)return false;long u=0;for(int i=0;i<n;i++){if(i&&t[i]<=t[i-1])return false;u+=t[i];if(i<n-1&&u<=P[2*i+2])return false;}return u==tot;};if(!good(T))continue;
    auto mv=[&](vector<int>&t){int k=1+U(3);while(k--){int i=U(n),j=U(4)?min(n-1,max(0,i+U(9)-4)):U(n),d=1+(U(4)==0);t[i]+=d;t[j]-=d;}sort(t.begin(),t.end());};
    for(int i=0;i<300*m;i++){auto t=T;mv(t);if(good(t))T=t;}
    auto f=[&](const vector<int>&t){ev++;Inst q{m,x,y,t};auto w=windows(q);auto r=maxlam(q,w);return r.status?(r.status==1?-5.:50.):r.lam;};
    double cur=f(T);int N=60000/m,st=0;while(st<N&&el()<lim){auto t=T;mv(t);if(!good(t)||t==T)continue;st++;double e=f(t),tp=.15*(1-double(st)/N)+1e-3;if(e<=cur||exp((cur-e)/tp)*4294967296.>g()){T=t;cur=e;}
      if(cur<best-1e-6){best=cur;printf("m=%d x=%d y=%d lam=%.5f T=",m,x,y,cur);for(int q:T)printf("%d ",q);puts("");fflush(stdout);}}
    fin[lround(cur*100)]++;}
  printf("m=%d evals=%ld finals(lam*100):",m,ev);for(auto[k,v]:fin)printf(" %d:%d",k,v);puts("");}
