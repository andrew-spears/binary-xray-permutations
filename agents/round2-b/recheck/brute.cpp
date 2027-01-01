// own brute force. mode L: levels (m,x,y) 1<=x<y<=m-2,x+y<=m-1 : vertices 0..m-1 twice + x,y. mode B: blocks (n,y).
#include <bits/stdc++.h>
using namespace std;
typedef vector<pair<signed char,signed char>> G;
int lo,hi,cap,mins; int deg_[64];int*deg=deg_+2; bool S[200]; G E;
struct F{int best=-1;long long num=0,lack=0,mem=0,memgood=0;};
map<vector<unsigned char>,F> M; int s1,s2,tg;
bool trail(const G&g,int s,int t,unsigned used){ if(s==t)return true; for(size_t i=0;i<g.size();i++)if(!(used>>i&1)){int a=g[i].first,b=g[i].second;
  if(a==s&&trail(g,b+1,t,used|1u<<i))return true; if(b==s&&a!=b&&trail(g,a+1,t,used|1u<<i))return true;}return false;}
long long states;
void rec(int lv,int lw){int v=lo;while(v<=hi&&!deg[v])v++;
 if(v>hi){states++;vector<unsigned char>T;int L=0;for(auto&e:E){T.push_back(e.first+e.second+2);L+=e.second-e.first;}sort(T.begin(),T.end());
   F&f=M[T];bool good=trail(E,s1,tg,0)&&(s2==-9||trail(E,s2,tg,0));f.mem++;f.memgood+=good;if(L>f.best){f.best=L;f.num=f.lack=0;}if(L==f.best){f.num++;f.lack+=!good;}return;}
 for(int w=(lv==v?lw+1:v);w<=hi;w++){int s=v+w;if(s<mins||s>cap||S[s+2])continue;if(deg[w]<(w==v?2:1))continue;
  deg[v]--;deg[w]--;S[s+2]=1;E.push_back({v,w});rec(v,w);E.pop_back();S[s+2]=0;deg[v]++;deg[w]++;}}
int main(int c,char**a){bool B=a[1][0]=='B';int from=atoi(a[2]),to=atoi(a[3]);
 for(int n=from;n<=to;n++){states=0;long long fib=0,mx=0,lack=0,bad=0,nogood=0;
  for(int x=B?-1:1;x<(B?0:n);x++)for(int y=B?0:x+1;y<=n-2;y++){if(!B&&x+y>n-1)continue;
   M.clear();lo=B?-1:0;hi=n-1;for(int v=lo;v<=hi;v++)deg[v]=2;if(B)deg[-1]=1;else deg[x]++;deg[y]++;
   cap=n-1+y;mins=B?-2:x;tg=y+1;s1=B?-1:x;s2=B?0:-9;rec(-9,-9);
   for(auto&p:M){auto&f=p.second;fib++;mx+=f.num;lack+=f.lack;bad+=f.num==f.lack;nogood+=!f.memgood;}}
  printf("%s %d states %lld fibres %lld maximizers %lld lacking %lld | no good maximizer %lld, no good member %lld\n",a[1],n,states,fib,mx,lack,bad,nogood);fflush(stdout);}
}
