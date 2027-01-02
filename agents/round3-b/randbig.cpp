// random valid T at size m (random walks inside the valid region, several temperatures of tightness); full LP.  randbig m count seed
#include "lk.h"
int main(int c,char**a){int m=atoi(a[1]),N=atoi(a[2]),n=m+1;mt19937 g(atoi(a[3]));auto U=[&](int k){return (int)(g()%k);};long done=0,bad=0,tight=0,multi=0;LP L;double worst=0;
  while(done<N){int mode=U(3),x=mode==0?1:1+U(m-3),y=mode==0?m-2:min(m-2,x+1+U(mode==1?3:m));if(y<=x)continue;auto P=pre(slots(m,x,y));long tot=P[2*n];vector<int>T(n);long u=0;int s0=tot/n-(n-1)/2;for(int i=0;i<n;i++)u+=T[i]=s0+i;for(int i=n-1;u<tot;i=i?i-1:n-1)T[i]++,u++;for(int i=0;u>tot;i=(i+1)%n)T[i]--,u--;
    Inst q{m,x,y,T};if(!valid(q))continue;long target=(1+U(60))*n/10; // total inner slack is driven to about target (0.1 to 6 per rank)
    auto slack=[&](const vector<int>&t){long s=0,u=0;for(int i=0;i<n;i++){u+=t[i];s+=u-P[2*i+2];}return s;};
    long s=slack(q.T);int steps=(300+U(300))*m*m/20;for(int k=0;k<steps;k++){auto t=q.T;int i=U(n),j=U(4)?min(n-1,max(0,i+U(13)-6)):U(n);t[i]++;t[j]--;sort(t.begin(),t.end());Inst r{m,x,y,t};if(!valid(r))continue;long s2=slack(t);if(s2>s&&s2>target&&U(50))continue;q=r;s=s2;}
    auto R=ranges(q);if(!R.common)puts("noncommon");solveLP(q,R,L);done++;worst=max(worst,L.val);long v=0;bool t0=false;for(int i=0;i<n-1;i++){v+=q.T[i];t0|=v==P[2*i+2];}tight+=t0;multi+=R.parts.size()>3;
    if(L.val>1e-6){bad++;printf("BAD m=%d x=%d y=%d val=%.5f T=",m,x,y,L.val);for(int t:q.T)printf("%d ",t);puts("");fflush(stdout);}}
  printf("m=%d random=%ld with tight cut=%ld, >3 parts=%ld, bad=%ld worst=%.1e\n",m,done,tight,multi,bad,worst);}
