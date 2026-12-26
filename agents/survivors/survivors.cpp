// independent checks. sums zero-based
#include <bits/stdc++.h>
using namespace std;
int n;
// enumerate valid strict lists
long long SH,DP,EX,O2,Y,O,Z,tot,distbad,dense_ok,ex1,ex2,exany,unsplit,cov,densel;
vector<int> t;
map<vector<int>,int> best; // list -> max distance
int main(int c,char**v){
 int N=atoi(v[1]);
 for(n=2;n<=N;n++){
  // part A: all permutations: achieved multisets, max distance
  set<vector<int>> ach; best.clear();
  if(n<=5){vector<int>p(n);iota(p.begin(),p.end(),0);
   do{vector<int>s(n);int d=0;for(int i=0;i<n;i++){s[i]=i+p[i];d+=abs(i-p[i]);}sort(s.begin(),s.end());
    bool bin=true,dense=true;for(int i=1;i<n;i++){if(s[i]==s[i-1])bin=false;if(s[i]-s[i-1]>2)dense=false;}
    if(dense)ach.insert(s); if(bin){auto it=best.find(s);if(it==best.end())best[s]=d;else it->second=max(it->second,d);}
   }while(next_permutation(p.begin(),p.end()));
   // dense lists
   long long D=0,bad=0;vector<int>s;
   function<void(int,int)> g=[&](int k,int sum){if(sum>n*(n-1))return;if(k==n){if(sum==n*(n-1)){D++;if(!ach.count(s))bad++;}return;}
     int lo=k?s.back():0,hi=k?s.back()+2:2*n-2;for(int x=lo;x<=hi;x++){s.push_back(x);g(k+1,sum+x);s.pop_back();}};
   g(0,0);printf("n=%d dense lists %lld unsolved %lld | ",n,D,bad);
  }
  SH=DP=EX=O2=Y=O=Z=tot=distbad=ex1=ex2=exany=unsplit=cov=0;long long unsolved=0;
  function<void(int,int)> f=[&](int k,int sum){
   if(sum<k*(k-1))return; int r=n-k; 
   if(k==n){ if(sum!=n*(n-1))return; tot++;
     vector<int>S(n+1,0);bool sp=false;int q=0;for(int i=0;i<n;i++){q+=t[i];S[i+1]=q-(i+1)*i;if(i+1<n&&S[i+1]==0)sp=true;}
     if(n<=5){auto it=best.find(t);if(it==best.end())unsolved++;else{vector<int>dp(n+1,1e9);dp[0]=0;for(int j=1;j<=n;j++)for(int i=0;i<j;i++)dp[j]=min(dp[j],dp[i]+(j-i)*(j-i)/2+(j<n?2*S[j]:0));if(dp[n]!=it->second)distbad++;}}
     if(!sp){unsplit++;
      vector<int>cut={0};for(int i=1;i<n;i++)if(t[i]-t[i-1]>2)cut.push_back(i);cut.push_back(n);
      bool ok=true;for(size_t i=1;i+1<cut.size();i++)if(2*S[cut[i]]>(cut[i]-cut[i-1])*(cut[i+1]-cut[i]))ok=false; cov+=ok;
      // absorb (1): max dense subset gaps<=2 with r>=2q-1 : longest chain
      bool e1=false,e2=false; vector<int>L(n);int m=0;for(int i=0;i<n;i++){L[i]=1;for(int j=0;j<i;j++)if(t[i]-t[j]<=2)L[i]=max(L[i],L[j]+1);m=max(m,L[i]);} if(m<n? m>=2*(n-m)-1 : true)e1=true;
      // (2): subset of size r, gaps<=2, sum<=r^2, either orientation: min sum chain dp
      for(int o=0;o<2;o++){vector<int>u=t;if(o){for(int&x:u)x=2*n-2-x;reverse(u.begin(),u.end());}
       vector<vector<int>>d(n,vector<int>(n+1,1e9));for(int i=0;i<n;i++){d[i][1]=u[i];for(int j=0;j<i;j++)if(u[i]-u[j]<=2)for(int r=1;r<n;r++)if(d[j][r]<1e9)d[i][r+1]=min(d[i][r+1],d[j][r]+u[i]);for(int r=1;r<=n;r++)if(d[i][r]<=r*r)e2=true;}}
      ex1+=e1;ex2+=e2;exany+=(e1||e2||ok);
      bool b44=true;int ms=1e9;for(int i=0;i<n;i++){if(abs(t[i]-2*i)>4)b44=false;if(i)ms=min(ms,S[i]);}
      bool hi=false,cr=false;for(int i=0;i<n;i++){int e=t[i]-2*i;if(e>=3)hi=true;if(e<=-3&&hi)cr=true;}
      bool old=b44||ms<3||!cr;
      bool f5=false,l5=false;for(int i=0;i<6&&i<n;i++){if(t[i]-2*i>=5)f5=true;if(t[n-1-i]-2*(n-1-i)<=-5)l5=true;} bool dep=!(f5&&l5);
      // excess: earliest end of steep-up interval, then a steep-down interval after
      int cur=0,endu=-1;for(int i=0;i<n;i++){cur=max(cur,0)+t[i]-2*i-2;if(cur>=5){endu=i;break;}}
      bool exc=true;if(endu>=0){cur=0;for(int i=endu+1;i<n;i++){cur=max(cur,0)-(t[i]-2*i)-2;if(cur>=5){exc=false;break;}}}
      DP+=dep;EX+=exc; bool o2=old||dep||exc; O2+=o2; bool sh=(cut.size()<=4); // at most two large gaps
      for(int o=0;o<2&&!sh;o++){ // shortening lemma, both orientations
        vector<int>u=t;if(o){for(int&x:u)x=2*n-2-x;reverse(u.begin(),u.end());}
        vector<int>H(n+1,0);for(int i=0;i<n;i++)H[i+1]=H[i]+u[i]-2*i;
        vector<int>c={0};for(int i=1;i<n;i++)if(u[i]-u[i-1]>2)c.push_back(i);c.push_back(n);
        for(size_t b=0;b+1<c.size()&&!sh;b++)for(int d=1;d<=2;d++){int l=c[b],w=c[b+1],P=d==2?w-l-1:n-1;
          if(u[l]>P||u[w-1]<P)continue;bool g=true;for(int j:c){if(j<=l&&H[j]<d*j)g=false;if(j>=w&&H[j]<(2-d)*(n-j))g=false;}
          if(g){sh=true;break;}}}
      SH+=sh; if(!o2&&!e1&&!e2&&!ok&&!sh){Y++; if(Y<=2){printf("SURV ");for(int i=0;i<n;i++)printf("%d ",t[i]-2*i);printf("| slack");for(int i=1;i<n;i++)printf(" %d",S[i]);puts("");}} O+=old; if(!old&&!e1&&!e2&&!ok){Z++; if(0){for(int x:t)printf("%d ",x);printf("slack");for(int i=1;i<n;i++)printf(" %d",S[i]);puts("");}}}
     return;}
   int lo=k?t.back()+1:0; for(int x=lo;x<=2*n-2-(r-1);x++){ if(sum+ (long)r*x+r*(r-1)/2>n*(n-1))break; t.push_back(x);f(k+1,sum+x);t.pop_back();}
  };
  f(0,0);
  printf("n=%d valid %lld unsolved %lld distance-formula mismatches %lld | unsplit %lld: gap-thm %lld absorb1 %lld absorb2 %lld any %lld | old results %lld; left w/o depth %lld | depth %lld excess %lld allold %lld shorten %lld LEFT %lld\n",n,tot,unsolved,distbad,unsplit,cov,ex1,ex2,exany,O,Z,DP,EX,O2,SH,Y);fflush(stdout);
 }
}
