// Blocks with no strictly nested pair = two sorted lists paired in order (i-th smallest lower end with i-th smallest upper end).
// Each vertex sends 0, 1 or 2 (y: up to 3) of its ends to the lower list A, the rest to the upper list B.
//   nonnest all N0 N1     |   nonnest rand N0 N1 SECONDS SEED
#include "solver.h"
int n,y; int A[400],B[400]; long tot=0,bad=0,unk=0; mt19937_64 rng; bool stats=true; long lowc[4]={};
void leaf(){ Block g; for(int i=0;i<=n;i++)g.push_back({A[i],B[i]}); tot++; long a=hastrail(g,n,y,-1),b=hastrail(g,n,y,0); if(a<0||b<0){unk++;return;} if(!a||!b){bad++; if(bad<20)printf("NONNESTING WITH A MISSING SIDE n=%d y=%d: %s (side1 %ld side2 %ld)\n",n,y,show(g).c_str(),a,b);} }
bool chk(int i){ int s=A[i]+B[i]; return A[i]<=B[i]&&s<=n-1+y&&(i==0||s>A[i-1]+B[i-1]); } // pair i is complete once both lists have reached i
void rec(int v,int na,int nb){ // ends of vertices < v placed
  if(v==n){ if(na==n+1&&nb==n+1)leaf(); return; }
  int d=v<0?1:v==y?3:2, rest=2*(n-1-v)+(y>v); 
  for(int k=0;k<=d;k++){ int a=na+k,b=nb+d-k; if(a>n+1||b>n+1||a<b||a-b>rest)continue; for(int i=na;i<a;i++)A[i]=v; for(int i=nb;i<b;i++)B[i]=v; bool ok=true; for(int i=nb;i<b&&ok;i++)ok=chk(i); if(ok)rec(v+1,a,b); } }
int main(int c,char**v){ string m=v[1]; if(m=="all")for(n=atoi(v[2]);n<=atoi(v[3]);n++){tot=bad=unk=0;for(y=0;y<=n-2;y++)rec(-1,0,0);printf("n=%d nonnesting blocks %ld missing a side %ld undecided %ld\n",n,tot,bad,unk);fflush(stdout);}
  else { int N0=atoi(v[2]),N1=atoi(v[3]);rng.seed(atol(v[5]));auto t0=time(0);long tries=0; while(time(0)-t0<atoi(v[4])){ n=N0+rng()%(N1-N0+1);y=n-2-(rng()%3?rng()%3:rng()%(n-1));if(y<0)continue; tries++;
      // randomized dive with limited backtracking
      long bud=20000; double w[4]={0.2+(rng()%100)/25.0,0.1+(rng()%100)/50.0,0.2+(rng()%100)/25.0,1}; function<bool(int,int,int)> go=[&](int u,int na,int nb)->bool{ if(u==n){if(na==n+1&&nb==n+1){leaf();return true;}return false;} if(--bud<0)return false; int d=u<0?1:u==y?3:2,rest=2*(n-1-u)+(y>u); vector<pair<double,int>> o;for(int k=0;k<=d;k++)o.push_back({-log((rng()%1000000+1)/1e6)/w[d==2?k:k%3],k});sort(o.begin(),o.end());
        for(auto[z,k]:o){int a=na+k,b=nb+d-k;if(a>n+1||b>n+1||a<b||a-b>rest)continue;for(int i=na;i<a;i++)A[i]=u;for(int i=nb;i<b;i++)B[i]=u;bool ok=true;for(int i=nb;i<b&&ok;i++)ok=chk(i);if(ok&&go(u+1,a,b))return true;if(bud<0)return false;}return false;}; go(-1,0,0);} printf("random n=%d..%d: dives %ld nonnesting blocks %ld missing a side %ld undecided %ld\n",N0,N1,tries,tot,bad,unk);} }
