// Exhaustive fibre census for blocks (n,y): see REPORT.md.   fibres N0 N1
// Streams all blocks; keeps one small record per fibre (n,y,T).
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;
int n,y,deg_[40],L; int A[20],B[20],m; // edges of the current block
struct Arc{int h,id;}; Arc out_[40][4]; int od[40];
void build(){ for(int i=0;i<=n+1;i++)od[i]=0; for(int i=0;i<m;i++){int a=A[i],b=B[i];out_[a+1][od[a+1]++]={b+1,i};if(a!=b)out_[b+1][od[b+1]++]={a+1,i};}}
bool trail(int v,unsigned used){ if(v==y+1)return true; if(v>=n)return false;
  for(int i=0;i<od[v+1];i++){Arc e=out_[v+1][i]; if(!(used>>e.id&1)&&trail(e.h,used|1u<<e.id))return true;} return false;}
int sides(){build();return (trail(-1,0)?1:0)|(trail(0,0)?2:0);}
struct Stat{ long best=LONG_MIN; unsigned cnt=0,miss=0; };   // optimum of one objective, optimal states, those missing a side
const int K=4; const char*name[K]={"max length","min length","max cubes","min cubes"};
const int R=4; const char*rn[R]={"lexmax by sum up","lexmin by sum up","lexmax by sum down","lexmin by sum down"};
struct Rec{ Stat s[K]; U tie[R]; bool any=false; int cntall=0; };
unordered_map<U,Rec> F;
void leaf(U T){ int d[40]; long len=0,cub=0; U up=0,dn=0; static int at[64];
  for(int i=0;i<m;i++){int t=A[i]+B[i]+1,l=B[i]-A[i];at[t]=l;len+=l;cub+=(long)l*l*l;}
  int k=0; for(U z=T;z;z&=z-1){int l=at[__builtin_ctzll(z)];up=up<<4|l;dn|=(U)l<<(4*k++);}
  Rec&r=F[T]; r.cntall++; int sd=-1; long v[K]={len,-len,cub,-cub};
  if(!r.any){sd=sides();assert(sd);r.any=sd==3;}
  for(int j=0;j<K;j++){ Stat&s=r.s[j]; if(v[j]<s.best)continue; if(sd<0)sd=sides(),assert(sd);
    bool fresh=v[j]>s.best; if(fresh){s.best=v[j];s.cnt=s.miss=0;} s.cnt++; s.miss+=sd!=3;
    if(j==0){ if(fresh||up>r.tie[0])r.tie[0]=up; if(fresh||up<r.tie[1])r.tie[1]=up; if(fresh||dn>r.tie[2])r.tie[2]=dn; if(fresh||dn<r.tie[3])r.tie[3]=dn; } } }
void rec(int a,int lo,U T){ while(a<n&&!deg_[a+1])a++,lo=-9; if(a>=n){leaf(T);return;}
  deg_[a+1]--; for(int b=max(a,lo);b<n&&a+b<=n-1+y;b++){ if(a+b<-1||!deg_[b+1]||(T>>(a+b+1)&1))continue;
    deg_[b+1]--;A[m]=a;B[m]=b;m++; rec(a,b+1,T|1ull<<(a+b+1)); m--;deg_[b+1]++; } deg_[a+1]++; }
void load(U T,U p,bool desc){ m=0; int k=n; vector<int> t; for(U z=T;z;z&=z-1)t.push_back(__builtin_ctzll(z)-1); // restore from packed lengths
  for(int i=0;i<=n;i++){int l=desc? (p>>(4*i)&15):(p>>(4*(n-i))&15); A[m]=(t[i]-l)/2;B[m]=(t[i]+l)/2; if((t[i]-l)%2)abort(); m++;} (void)k; }
string show(){string s="n="+to_string(n)+" y="+to_string(y)+":";for(int i=0;i<m;i++)s+=" "+to_string(A[i])+","+to_string(B[i]);return s;}
int main(int c,char**v){ for(n=atoi(v[1]);n<=atoi(v[2]);n++){ long fib=0,blocks=0,noboth=0,maxi=0,one=0; long bad[K]={},missed[K]={},rb[R]={}; double worst=0; string wex,rex[R],bex[K];
  for(y=0;y<=n-2;y++){ F.clear(); for(int i=0;i<=n;i++)deg_[i]=2; deg_[0]=1;deg_[y+1]++; m=0; rec(-1,-9,0);
    for(auto&[T,r]:F){ fib++;blocks+=r.cntall; if(!r.any){noboth++; load(T,r.tie[0],0); printf("FIBRE WITH NO TWO-SIDED BLOCK %s\n",show().c_str());}
      maxi+=r.s[0].cnt; one+=r.s[0].cnt==1;
      for(int j=0;j<K;j++){missed[j]+=r.s[j].miss; if(r.s[j].miss==r.s[j].cnt){bad[j]++; if(j==0){load(T,r.tie[0],0);printf("BAD MAX %s\n",show().c_str());}}}
      if(getenv("DUMP")&&r.s[0].miss){load(T,r.tie[0],0);printf("DUMP %u %u %d %s\n",r.s[0].miss,r.s[0].cnt,r.cntall,show().c_str());} double w=r.s[0].miss/(double)r.s[0].cnt; if(w>worst){worst=w;load(T,r.tie[0],0);wex=show()+"  ("+to_string(r.s[0].miss)+" of "+to_string(r.s[0].cnt)+" maximizers miss, fibre "+to_string(r.cntall)+")";}
      for(int j=0;j<R;j++){load(T,r.tie[j],j>=2); if(sides()!=3){rb[j]++; if(rex[j].empty())rex[j]=show();}} } }
  printf("n=%d blocks %ld fibres %ld no-two-sided %ld | maximizers %ld missing %ld unique-max fibres %ld\n",n,blocks,fib,noboth,maxi,missed[0],one);
  for(int j=0;j<K;j++)printf("   %s: fibres with no good optimum %ld (optimal states missing a side %ld)\n",name[j],bad[j],missed[j]);
  for(int j=0;j<R;j++)printf("   tie-break %s: bad %ld %s\n",rn[j],rb[j],rex[j].c_str());
  printf("   worst %s\n",wex.c_str()); fflush(stdout);} }
