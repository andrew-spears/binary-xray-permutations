// A-type blocks: vertices 0..M-1 twice, x extra, M once; M+1 edges, distinct sums >= x.
// Exits from x: node M (bit1) or node M+1 (bit2). Report components whose union of exits != 3.
#include <bits/stdc++.h>
using namespace std;
int M,x,need[40]; int A[40],B[40]; int ne; 
struct G{int c[40]={},to[40][4],id[40][4]; void add(int a,int b,int i){to[a][c[a]]=b+1;id[a][c[a]++]=i; if(a!=b){to[b][c[b]]=a+1;id[b][c[b]++]=i;}}};
int ex(const G&g,int a,unsigned used,int got){ // trail search
  if(a==M) got|=1; if(a==M+1) return got|2;
  if(got==3) return 3;
  for(int j=0;j<g.c[a];j++) if(!(used>>g.id[a][j]&1)){ got=ex(g,g.to[a][j],used|1u<<g.id[a][j],got); if(got==3) return 3;}
  return got;
}
typedef vector<signed char> V; // lower endpoint indexed by sum (‑1 none)
G build(const V&s){G g; for(int t=0;t<(int)s.size();t++) if(s[t]>=0) g.add(s[t],t-s[t],t); return g;}
void cyc(const G&g,int st,int a,unsigned used,V&cur,vector<V>&out){
  if(a==st&&used){out.push_back(cur);return;}
  if(a<st) return;
  for(int j=0;j<g.c[a];j++){int i=g.id[a][j]; if(used>>i&1) continue; int b=g.to[a][j]; if(b<st) continue;
    // edge {a,b-1} -> {a-1,b}
    signed char o=cur[i]; cur[i]=min(a-1,b); if(cur[i]>=0&&max(a-1,b)<=M) cyc(g,st,b,used|1u<<i,cur,out); cur[i]=o;}
}
set<V> done; long long tot=0,one=0; size_t capn;
void leaf(){
  tot++; G g; for(int i=0;i<ne;i++) g.add(A[i],B[i],A[i]+B[i]);
  int e=ex(g,x,0,0); if(e==3) return; one++;
  V s(2*M+1,-1); for(int i=0;i<ne;i++) s[A[i]+B[i]]=min(A[i],B[i]);
  if(done.count(s)) return;
  set<V> seen{s}; vector<V> q{s};
  for(size_t h=0;h<q.size()&&e!=3&&q.size()<capn;h++){
    G k=build(q[h]); e|=ex(k,x,0,0); if(e==3) break;
    vector<V> out; V c=q[h]; for(int st=1;st<=M;st++) cyc(k,st,st,0,c,out);
    for(auto&w:out) if(seen.insert(w).second) q.push_back(w);
  }
  if(e==3) return; if(q.size()>=capn){puts("CAPPED");fflush(stdout);return;}
  for(auto&w:q) done.insert(w);
  printf("%d %d exits %d size %zu :",M,x,e,q.size()); for(int t=0;t<(int)s.size();t++) if(s[t]>=0) printf(" %d %d",s[t],t-s[t]); puts(""); fflush(stdout);
}
void rec(int v,int lo,unsigned long long sums){
  while(v<=M&&!need[v]) v++,lo=0;
  if(v>M){leaf();return;}
  need[v]--;
  for(int b=max({lo,v,x-v});b<=M;b++) if(need[b]&&!(sums>>(v+b)&1)){need[b]--;A[ne]=v;B[ne++]=b; int nl=b+1; if(need[v]==0) rec(v+1,0,sums|1ull<<(v+b)); else rec(v,nl,sums|1ull<<(v+b)); ne--;need[b]++;}
  need[v]++;
}
int main(int c,char**v){ M=atoi(v[1]); capn=atoi(v[2]);
  for(x=1;x<=(M-1)/2;x++){ tot=one=0; done.clear(); for(int i=0;i<M;i++)need[i]=2; need[x]++; need[M]=1; ne=0; rec(0,0,0); fprintf(stderr,"M %d x %d total %lld notboth %lld\n",M,x,tot,one);} }
