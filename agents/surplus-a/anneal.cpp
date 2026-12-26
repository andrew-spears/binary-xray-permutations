// args: m0 m1 mode(0 none,1 anchored,3 split) K seconds seed x|0 y|0 iterations
// anneal ordinal levels sig[0..m]; allowed pairs = valley pairs; energy = LP deficiency of cover.
#include <bits/stdc++.h>
using namespace std;
typedef double D; mt19937_64 rg; D U01(){return (rg()>>11)*0x1.0p-53;} int R(int n){return rg()%n;}
int m,x,y,mode,cut_; int sig[64]; int K;
vector<pair<int,int>> al; 
bool okp(int a,int b){return sig[a]<=sig[b+1]&&sig[b]<=sig[a+1];}
bool anc; void allowed(){ al.clear(); anc=false; int s=x+y;(void)s;
  for(int S=x;S<=m-1+y;S++){ int a0=max(0,S-m+1),a1=S/2; static signed char bad[64]; static bool lk[64];
    // pairs a in [a0,a1]; link a -> a-1 (out via arcs) when tight, and a->a+1
    for(int a=a0;a<=a1;a++) bad[a]=!okp(a,S-a);
    auto out=[&](int a){int b=S-a; bool t=false; if(a>=1&&b+1<=m-1) t|=(sig[a]==sig[b+1]); return t;}; // {a,b}->{a-1,b+1}
    auto in=[&](int a){int b=S-a; if(a+1>b) return false; if(b-1<a+1) return false; return a+1<=m-1&&b>=1&&sig[b]==sig[a+1];}; // {a+1,b-1}
    for(bool ch=true;ch;){ch=false; for(int a=a0;a<=a1;a++) if(!bad[a]){ if(a>a0&&out(a)&&bad[a-1]) bad[a]=1,ch=true; else if(a<a1&&in(a)&&bad[a+1]) bad[a]=1,ch=true; }}
    for(int a=a0;a<=a1;a++) if(!bad[a]){ int b=S-a;
      if(mode==1&&S==x) {if(a==0) anc=true; continue;}
      if(mode==3&&a<=cut_-2&&b>=cut_) continue;
      al.push_back({a,b}); }
  } }
D T[110][360]; int bs[110]; vector<D> sol;
D lp(bool rnd=false){ int n=al.size(); int R0=m; map<int,int> sr; for(auto&p:al) sr.emplace(p.first+p.second,0); int r=m; for(auto&q:sr) q.second=r++;
  int W=n+r+1; if(W>358) return 0; for(int i=0;i<=r;i++) memset(T[i],0,sizeof(D)*(W));
  for(int j=0;j<n;j++){ T[al[j].first][j]+=1;T[al[j].second][j]+=1;T[sr[al[j].first+al[j].second]][j]=1; T[r][j]=-(rnd?1+1e-3*U01():1);}
  for(int i=0;i<r;i++){T[i][n+i]=1;bs[i]=n+i;T[i][W-1]=(i<R0?2+(i==x)+(i==y)-(mode==1&&(i==0||i==x)):1)+1e-7*(i*7%11+1);}
  for(int it=0;it<2000;it++){ int c=-1;D b=-1e-9; for(int j=0;j<W-1;j++) if(T[r][j]<b)b=T[r][j],c=j; if(c<0)break;
    int pr=-1;D q=1e18; for(int i=0;i<r;i++) if(T[i][c]>1e-9){D z=T[i][W-1]/T[i][c]; if(z<q)q=z,pr=i;} if(pr<0)break;
    D pv=1/T[pr][c]; for(int j=0;j<W;j++)T[pr][j]*=pv; bs[pr]=c;
    for(int i=0;i<=r;i++) if(i!=pr&&fabs(T[i][c])>1e-12){D f=T[i][c]; for(int j=0;j<W;j++)T[i][j]-=f*T[pr][j];}
  }
  sol.assign(n,0); D v=0; for(int i=0;i<r;i++) if(bs[i]<n){sol[bs[i]]=T[i][W-1];v+=T[i][W-1];} return v; }
D energy(){ D pen=0; int lo=max(-1,x+y-m);
  for(int j=lo;j<x;j++){ int best=-99; for(int t=0;t<K;t++){int c=0; for(int v=j+1;v<=x;v++)c-=sig[v]<=t; for(int v=y+1;v<=x+y-j;v++)c+=sig[v]<=t; best=max(best,c);} if(best<1) pen+=1.0*(1-best); }
  allowed(); if(mode==1&&!anc)pen+=2;
  return pen+(m+1-(mode==1)-lp()); }
int main(int c,char**v){ int m0=atoi(v[1]),m1=atoi(v[2]); mode=atoi(v[3]); K=atoi(v[4]); D secs=atof(v[5]); rg.seed(atoi(v[6])); int fx=c>7?atoi(v[7]):-1,fy=c>8?atoi(v[8]):-1; int iters=c>9?atoi(v[9]):20000;
  auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<D>(chrono::steady_clock::now()-t0).count();}; map<int,int> hist; long runs=0,ev=0; set<string> seen;
  while(el()<secs){ m=m0+R(m1-m0+1); if(fx>0){x=fx;y=fy;} else {x=1+R(m/3); y=m/2+R(m-2-m/2+1); if(mode==3&&x+y>m-1) continue;} if(y<=x+2) continue; if(mode==3) cut_=x+2+R(y-x-1);
    for(int i=0;i<=m;i++) sig[i]=R(K); if(getenv("SIG")&&R(2)){istringstream q(getenv("SIG"));for(int i=0;i<=m;i++)q>>sig[i];} runs++; D E=energy(),B=E; D Th=1.0,Tl=0.08;
    for(int it=0;it<iters;it++){ if((it&255)==0&&el()>secs)break; D Tm=B<1e-4?0.25:Th*pow(Tl/Th,(D)it/iters); int sv[64]; memcpy(sv,sig,sizeof sv);
      int k=R(10); if(k<6) sig[R(m+1)]=R(K); else if(k<8){int a=R(m),b=min(m,a+1+R(3)); swap(sig[a],sig[b]);} else if(k<9){int a=R(m+1),b=R(m+1); if(a<b) rotate(sig+a,sig+a+1,sig+b+1); else rotate(sig+b,sig+a,sig+a+1);} else {int a=R(m-1),L=2+R(4),d=R(K); for(int i=a;i<=m&&i<a+L;i+=2) sig[i]=d;}
      if(!memcmp(sv,sig,sizeof(int)*(m+1))) continue;
      D F=energy(); ev++; if(F<=E||U01()<exp((E-F)/Tm)) E=F; else memcpy(sig,sv,sizeof sv); B=min(B,E);
      if(E<1e-4){ string key((char*)sig,sizeof(int)*(m+1)); key+=char(x);key+=char(y);key+=char(m);key+=char(cut_); if(seen.insert(key).second){ energy(); lp(true); bool integral=true; for(D q:sol) if(fabs(q-round(q))>1e-3) integral=false;
        printf("HIT %d %d %d %d %d |",m,x,y,mode==3?cut_:-1,integral); for(int i=0;i<=m;i++)printf(" %d",sig[i]); if(integral){printf(" |"); if(mode==1)printf(" 0 %d",x); for(size_t j=0;j<sol.size();j++) if(sol[j]>.5)printf(" %d %d",al[j].first,al[j].second);} puts(""); fflush(stdout); } it=max(it,iters-iters/3); if(it<iters-iters/5&&0)break; }
    } hist[(int)round(B*2)]++; }
  fprintf(stderr,"runs %ld evals %ld best2x:",runs,ev); for(auto[a,b]:hist)fprintf(stderr," %d:%d",a,b); fprintf(stderr,"\n"); }
