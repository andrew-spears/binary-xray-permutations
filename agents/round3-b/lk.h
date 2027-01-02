// Optimal-linkage LP: partition, tight ranges, dense phase-1 simplex (floating point).
#pragma once
#include <bits/stdc++.h>
using namespace std;
struct Inst{int m,x,y;vector<int>T;};
struct Ranges{vector<array<int,2>>I,O;vector<pair<int,int>>parts;long maxI,maxO;bool common;};
static vector<int> slots(int m,int x,int y){vector<int>s;s.reserve(2*m+2);for(int v=0;v<m;v++)for(int k=0;k<2+(v==x)+(v==y);k++)s.push_back(v);return s;}
static long wbest(const vector<int>&T,const vector<long>&P,const vector<long>&U){int n=T.size();vector<long>w(n+1,LONG_MIN);w[0]=0;for(int j=1;j<=n;j++)for(int i=0;i<j;i++)w[j]=max(w[j],w[i]+P[i+j]-U[i]);return w[n];}
static vector<long> pre(const vector<int>&s){vector<long>P(s.size()+1,0);for(size_t i=0;i<s.size();i++)P[i+1]=P[i]+s[i];return P;}
static bool valid(const Inst&q){auto P=pre(slots(q.m,q.x,q.y));long u=0;int n=q.T.size();if(n!=q.m+1||q.T[0]<q.x||q.T[n-1]>q.m-1+q.y)return false;for(int j=1;j<=n;j++){if(j>1&&q.T[j-1]<=q.T[j-2])return false;u+=q.T[j-1];if(u<P[2*j])return false;}return u==P[2*n];}
static Ranges ranges(const Inst&q){
  int m=q.m,n=m+1;auto si=slots(m,q.x,q.y),so=slots(m,q.x-1,q.y+1);auto Pi=pre(si),Po=pre(so);
  vector<long>U(n+1,0);for(int i=0;i<n;i++)U[i+1]=U[i]+q.T[i];
  vector<long>w(n+1,LONG_MIN);vector<int>from(n+1);w[0]=0;
  for(int j=1;j<=n;j++)for(int i=0;i<j;i++){long c=w[i]+Pi[i+j]+Po[i+j]-2*U[i];if(c>w[j])w[j]=c,from[j]=i;}
  Ranges r;long wi=0,wo=0;for(int j=n;j;j=from[j])r.parts.push_back({from[j],j});reverse(r.parts.begin(),r.parts.end());
  for(auto[i,j]:r.parts)wi+=Pi[i+j]-U[i],wo+=Po[i+j]-U[i];
  r.common=wi==wbest(q.T,Pi,U)&&wo==wbest(q.T,Po,U);r.maxI=U[n]-2*wi;r.maxO=U[n]-2*wo;
  for(int s=0;s<2;s++){auto&sl=s?so:si;auto&R=s?r.O:r.I;R.resize(n);
    for(int k=0;k<n;k++){int t=q.T[k];R[k]={max(0,t-m+1),t/2};}
    for(auto[i,j]:r.parts){int lo=sl[i+j-1],hi=i+j<2*n?sl[i+j]:1000000;
      for(int k=0;k<n;k++){int t=q.T[k];auto&[A,B]=R[k];
        if(k<i){A=max(A,t-lo);}          // b<=lo
        else if(k<j){B=min(B,lo);if(hi<1000000)B=min(B,t-hi);} // a<=lo,b>=hi
        else A=max(A,hi);}}}             // a>=hi
  return r;}
// phase-1 value (L1 shortage); radius rad. dual returned in y (rows: n labels, m inner, m outer)
struct LP{int rows,cols;vector<double>a;vector<array<int,3>>var;vector<double>rhs,dual;double val;int piv;};
static void solveLP(const Inst&q,const Ranges&r,LP&L,int rad=1,bool bonus=false){
  int m=q.m,n=m+1;int R=n+2*m;L.var.clear();
  for(int k=0;k<n;k++)for(int a=r.I[k][0];a<=r.I[k][1];a++)for(int c=max(r.O[k][0],a-rad);c<=min(r.O[k][1],a+rad);c++)L.var.push_back({k,a,c});
  int C=L.var.size();L.rows=R;L.cols=C;int W=C+R+1;L.a.assign((R+1)*(size_t)W,0);auto A=[&](int i,int j)->double&{return L.a[(size_t)i*W+j];};
  L.rhs.assign(R,1);for(int v=0;v<m;v++){L.rhs[n+v]=2+(v==q.x)+(v==q.y);L.rhs[n+m+v]=2+(v==q.x-1)+(v==q.y+1);}
  for(int j=0;j<C;j++){auto[k,a,c]=L.var[j];int t=q.T[k];A(k,j)+=1;A(n+a,j)+=1;A(n+t-a,j)+=1;A(n+m+c,j)+=1;A(n+m+t-c,j)+=1;}
  for(int i=0;i<R;i++){A(i,C+i)=1;A(i,W-1)=L.rhs[i];}
  for(int i=0;i<R;i++)for(int j=0;j<C;j++)A(R,j)-=A(i,j);for(int i=0;i<R;i++)A(R,W-1)-=L.rhs[i];
  vector<int>bas(R);for(int i=0;i<R;i++)bas[i]=C+i;L.piv=0;int stall=0;const double E=1e-9;
  vector<int>nz;
  while(true){if(A(R,W-1)>-1e-8)break;int e=-1;double b=-1e-8;bool bland=stall>200;
    for(int j=0;j<C;j++)if(A(R,j)<b){e=j;if(bland)break;b=A(R,j);}
    if(e<0)break;int l=-1;double br=1e300;
    for(int i=0;i<R;i++)if(A(i,e)>1e-7){double z=max(0.0,A(i,W-1))/A(i,e);if(z<br-E||(z<br+E&&(bland?bas[i]<bas[l]:A(i,e)>A(l,e))))br=min(br,z),l=i;}
    if(l<0)break;stall=br<1e-9?stall+1:0;double p=1/A(l,e);nz.clear();double*rl=&A(l,0);for(int j=0;j<W;j++)if(rl[j]!=0){rl[j]*=p;if(fabs(rl[j])<1e-12)rl[j]=0;else nz.push_back(j);}
    for(int i=0;i<=R;i++)if(i!=l){double f=A(i,e);if(f!=0){double*ri=&A(i,0);for(int j:nz)ri[j]-=f*rl[j];ri[e]=0;}}
    bas[l]=e;if(++L.piv>20000)break;}
  L.val=-A(R,W-1);L.dual.resize(R);for(int i=0;i<R;i++)L.dual[i]=1-A(R,C+i)-0; // y_i = c_art - reduced cost
  for(int i=0;i<R;i++)L.dual[i]=1-A(R,C+i);}
