// stdin lines: m x y a0 b0 ... ; cap in argv[1]. BFS under all guarded jumps.
// prints: status(escape/closed/capped) depth/size, counts by x.
#include <bits/stdc++.h>
using namespace std;
typedef vector<signed char> St; // [x, lower endpoints by sum order]
int m,s; vector<int> T; 
struct H{size_t operator()(const St&a)const{return hash<string_view>()(string_view((const char*)a.data(),a.size()));}};
int L[80],Hh[80],need_[80]; int *need=need_+2; int cap_[80]; 
vector<vector<int>> inc; // inc[v+1] edges that may touch v
int choice[80]; bool done_[80]; St out;
template<class Fn> bool rec2(int k,const vector<int>&ord,const vector<vector<int>>&fin,Fn&fn){
  if(k==(int)ord.size()) return fn();
  int i=ord[k],a=L[i],b=Hh[i];
  for(int d=-1;d<=min(1,(b-a)/2);d++){
    int u=a+d,w=b-d; if(u<-1||w>m) continue;
    if(!need[u]||need[w]<=(u==w)) continue;
    need[u]--;need[w]--;choice[i]=u;
    bool ok=true; for(int v:fin[k]) if(need[v]){ok=false;break;}
    // capacity prune: vertices touching this edge
    if(ok){ for(int z:{a-1,a,a+1,b-1,b,b+1}) if(z>=-1&&z<=m&&need[z]>cap_[z+1]-0) {} }
    bool r= ok && rec2(k+1,ord,fin,fn);
    need[u]++;need[w]++;
    if(r) return true;
  }
  return false;
}
int main(int c,char**v){
  size_t cap=c>1?atoll(v[1]):1000000; bool dump=c>2; string line;
  while(getline(cin,line)){
    istringstream is(line); int x,y; if(!(is>>m>>x>>y)) continue; s=x+y;
    vector<pair<int,int>> E(m+1); for(auto&e:E){is>>e.first>>e.second; if(e.first>e.second)swap(e.first,e.second);}
    sort(E.begin(),E.end(),[](auto a,auto b){return a.first+a.second<b.first+b.second;});
    T.clear(); for(auto e:E)T.push_back(e.first+e.second);
    int lo=max(-1,s-m),hi=min({(s-1)/2,T[0],s+m-1-T[m]});
    St st; st.push_back(x); for(auto e:E) st.push_back(e.first);
    unordered_map<St,int,H> seen; vector<St> q{st}; seen[st]=-1; vector<int> par{-1};
    bool esc=false,capped=false; map<int,size_t> cnt;
    for(size_t h=0;h<q.size()&&!esc;h++){
      if(q.size()>cap){capped=true;break;}
      St cur=q[h]; cnt[cur[0]]++;
      for(int i=0;i<=m;i++){L[i]=cur[i+1];Hh[i]=T[i]-L[i];}
      // greedy elimination order: always finish vertex with fewest undecided touching edges
      vector<set<int>> tch(m+2);
      for(int i=0;i<=m;i++) for(int d=-1;d<=min(1,(Hh[i]-L[i])/2);d++) for(int z:{L[i]+d,Hh[i]-d}) if(z>=-1&&z<=m) tch[z+1].insert(i);
      vector<int> ord; vector<vector<int>> fin; vector<char> vd(m+2,0),ed(m+1,0);
      vector<int> start; for(int z=0;z<m+2;z++) if(tch[z].empty()){start.push_back(z-1);vd[z]=1;}
      while((int)ord.size()<=m){
        int b=-1,bs=99; for(int z=0;z<m+2;z++) if(!vd[z]){int k=0;for(int i:tch[z])k+=!ed[i]; if(k<bs)bs=k,b=z;}
        for(int i:tch[b]) if(!ed[i]){ed[i]=1;ord.push_back(i);fin.push_back({});}
        for(int z=0;z<m+2;z++) if(!vd[z]){int k=0;for(int i:tch[z])k+=!ed[i]; if(!k){vd[z]=1;fin.back().push_back(z-1);}}
      }
      for(int j=lo;j<=hi&&!esc;j++){
        for(int z=-1;z<=m;z++) need[z]=(z>=0&&z<m)?2:0; need[j]++;need[s-j]++;
        bool bad=false; for(int z:start) if(need[z]) bad=true; if(bad) continue;
        auto fn=[&]{ St n(m+2); n[0]=j; for(int i=0;i<=m;i++) n[i+1]=choice[i];
          if(j==lo){ esc=true; seen[n]=h; q.push_back(n); par.push_back(h); return true;}
          if(!seen.count(n)){seen[n]=h;q.push_back(n);par.push_back(h);} return q.size()>cap+10; };
        rec2(0,ord,fin,fn);
      }
    }
    if(esc){ int d=0; for(int k=par.back();k>=0;k=par[k])d++; cout<<"escape depth "<<d<<" seen "<<q.size();}
    else cout<<(capped?"capped ":"CLOSED ")<<q.size();
    for(auto [a,b]:cnt) cout<<" "<<a<<":"<<b; cout<<endl;
    if(dump){ if(esc){vector<int> P; for(int k=q.size()-1;k>=0;k=par[k])P.push_back(k); reverse(P.begin(),P.end()); for(int k:P){for(int z=0;z<m+2;z++)cout<<(int)q[k][z]<<" ";cout<<"\n";}}
      else for(auto&n:q){for(int z:n)cout<<z<<" ";cout<<"\n";} }
  }
}
