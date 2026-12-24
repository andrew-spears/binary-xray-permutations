// for every witness (cells unordered) of a binary valid list, transfer extremes inward by 1 (min+1,max-1, still binary valid):
// smallest radius of a repair
#include <bits/stdc++.h>
using namespace std;
int n; int pc[20]; bool uc[20],us[40]; long long cnt[8],exN; 
int main(int c,char**v){int N=atoi(v[1]);
 for(n=N;n<=N;n++){memset(cnt,0,sizeof cnt);unordered_set<unsigned long long> seen;vector<pair<int,int>> worst;
  function<void(int)> rec=[&](int r){
   if(r==n){vector<pair<int,int>>e;for(int i=0;i<n;i++)e.push_back({min(i,pc[i]),max(i,pc[i])});
     sort(e.begin(),e.end(),[](auto a,auto b){return a.first+a.second<b.first+b.second;});
     vector<int>t;for(auto&x:e)t.push_back(x.first+x.second); t[0]++;t[n-1]--; for(int i=1;i<n;i++)if(t[i]<=t[i-1])return;
     int q=0;for(int i=0;i<n;i++){q+=t[i];if(q<(i+1)*i)return;}
     {unsigned long long h=1469598103934665603ULL;for(auto&x:e)h=(h^(x.first*32+x.second+1))*1099511628211ULL,h^=h>>29;if(!seen.insert(h).second)return;}
     int R=1;for(;R<7;R++){vector<int>deg(n,2);function<bool(int)>go=[&](int i){if(i==n)return true;for(int x=max(0,e[i].first-R);x<=min(n-1,e[i].first+R);x++){int y=t[i]-x;if(y<0||y>=n||abs(y-e[i].second)>R)continue; if(deg[x]<1)continue;deg[x]--;if(deg[y]<1){deg[x]++;continue;}deg[y]--;if(go(i+1))return true;deg[x]++;deg[y]++;}return false;};
       if(go(0))break;}
     cnt[R]++;if(R>2&&worst.empty())worst=e;return;}
   for(int x=0;x<n;x++)if(!uc[x]&&!us[r+x]){uc[x]=us[r+x]=1;pc[r]=x;rec(r+1);uc[x]=us[r+x]=0;}};
  rec(0);printf("n=%d witnesses tested: radius1 %lld radius2 %lld radius3 %lld r4+ %lld",n,cnt[1],cnt[2],cnt[3],cnt[4]+cnt[5]+cnt[6]+cnt[7]);
  for(auto&x:worst)printf(" (%d,%d)",x.first,x.second);puts("");fflush(stdout);}
}
