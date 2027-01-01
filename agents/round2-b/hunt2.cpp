// Search for fibres with few good maximizers beside a bad one.   hunt2 N0 N1 SECONDS SEED
#include "solver.h"
mt19937_64 rng; int rnd(int k){return rng()%k;} double U(){return rng()/1.8446744073709552e19;}
struct Ev{bool ok=false;double f=0;int L=0,miss=0,cnt=0;long mx=0;Block best;vector<Block> sol;};
long solved=0,limits=0;
Ev eval(int n,int y,const vector<int>&T){ Ev e; Fibre f(n,y,T); if(!f.solve(60000,600)){ if(f.overflow)limits++; return e;} solved++; e.ok=true;e.L=f.L;e.cnt=f.sol.size(); double av=0;
  for(auto&g:f.sol){Trails r(g,n,y); long c1=r.count(-1,200,20000),c2=r.count(0,200,20000); long m=min(c1,c2); if(m<0)m=1; e.miss+=m==0; av+=log(1+m); if(m>=e.mx)e.mx=m,e.best=g;}
  e.f=log(1+e.mx)+0.5*av/e.cnt; e.sol=f.sol; return e; }
bool randstate(int n,int y,Block&g){ for(int tr=0;tr<50;tr++){ vector<int> v{-1,y};for(int i=0;i<n;i++)v.push_back(i),v.push_back(i);shuffle(v.begin(),v.end(),rng);g.clear();for(size_t i=0;i<v.size();i+=2)g.push_back(minmax(v[i],v[i+1]));
    auto cost=[&](const Block&h){map<int,int>c;int z=0;for(auto&e:h){int t=e.first+e.second;if(t<-1||t>n-1+y)z+=3;z+=c[t]++;}return z;}; int c=cost(g);
    for(int it=0;it<20000&&c;it++){int i=rnd(n+1),j=rnd(n+1);if(i==j)continue;Block h=g;auto a=h[i],b=h[j];if(rnd(2))swap(b.first,b.second);h[i]=minmax(a.first,b.second);h[j]=minmax(b.first,a.second);int d=cost(h);if(d<=c||rnd(300)==0)g=h,c=d;} if(!c)return true;} return false; }
// From a fibre containing a bad maximizer, anneal T keeping a bad maximizer and lowering the number of good ones.
int main(int c,char**v){ int N0=atoi(v[1]),N1=atoi(v[2]);double secs=atof(v[3]);rng.seed(atol(v[4]));auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
  map<int,int> best; map<int,string> bx; map<int,long> evs; long starts=0;
  auto count=[&](int n,int y,const vector<int>&T,int&good,int&bad,vector<Block>&bads){ Fibre f(n,y,T); good=bad=0; bads.clear(); if(!f.solve(100000,1500)){limits+=f.overflow;return false;} solved++; for(auto&g:f.sol){ if(hastrail(g,n,y,-1)==1&&hastrail(g,n,y,0)==1)good++;else bad++,bads.push_back(g);} return true; };
  while(el()<secs){ int n=N0+rnd(N1-N0+1); int y=n-2-(rnd(2)?0:rnd(4)); Block g; vector<int>T; int G=0,B=0; vector<Block> bs; bool ok=false;
    for(int tr=0;tr<3000&&!ok&&el()<secs;tr++){ if(!randstate(n,y,g))continue; T.clear();for(auto&e:g)T.push_back(e.first+e.second);sort(T.begin(),T.end()); if(tightcut(n,y,T))continue; evs[n]++; ok=count(n,y,T,G,B,bs)&&B>0; }
    if(!ok)continue; starts++; int stale=0;
    for(int it=0;it<6000&&el()<secs&&stale<2500;it++){ vector<int> S; 
      if(rnd(2)){ S=T;int i=rnd(n+1),j=rnd(n+1);if(i==j)continue;int d=1+(rnd(3)?0:rnd(3));S[i]+=d;S[j]-=d; }
      else { Block h=bs[rnd(bs.size())];for(int k=1+rnd(2);k--;){int i=rnd(n+1),j=rnd(n+1);if(i==j)continue;auto a=h[i],b=h[j];if(rnd(2))swap(b.first,b.second);h[i]=minmax(a.first,b.second);h[j]=minmax(b.first,a.second);}for(auto&e:h)S.push_back(e.first+e.second);}
      sort(S.begin(),S.end()); bool k=S[0]>=-1&&S[n]<=n-1+y; for(int i=0;i<n&&k;i++)k=S[i]<S[i+1]; if(!k||S==T||tightcut(n,y,S))continue;
      int g2,b2; vector<Block> bb; stale++; evs[n]++; if(!count(n,y,S,g2,b2,bb)||!b2)continue;
      if(!g2){printf("*** COUNTEREXAMPLE n=%d y=%d all %d maximizers miss a side: %s\n",n,y,b2,show(bb[0]).c_str());fflush(stdout);return 0;}
      double a=log(g2)-0.5*log(b2),b0=log(G)-0.5*log(B); if(a<=b0||U()<exp((b0-a)/0.15)){ if(a<b0-1e-9)stale=0; T=S;G=g2;B=b2;bs=bb; }
      if(!best.count(n)||g2<best[n]){best[n]=g2;string t;for(int x:S)t+=" "+to_string(x);bx[n]="bad "+to_string(b2)+" y="+to_string(y)+" T"+t;} } }
  printf("starts %ld, fibres solved %ld, limit hits %ld\n",starts,solved,limits);for(auto&[n,f]:best)printf("  n=%d tried %ld fewest good maximizers beside a bad one: %d  (%s)\n",n,evs[n],f,bx[n].c_str()); }
