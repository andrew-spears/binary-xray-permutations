// max lambda: inner margins mid+lambda(inner-mid), outer mid+lambda(outer-mid); linkage iff lambda*>=1.
#pragma once
#include "lk.h"
struct Win{vector<array<int,2>>R;vector<pair<int,int>>parts;bool ok;};
static Win windows(const Inst&q){Win w;int m=q.m,n=m+1;auto r=ranges(q);w.parts=r.parts;w.ok=r.common;auto si=slots(m,q.x,q.y),so=slots(m,q.x-1,q.y+1);
  w.R.resize(n);for(int k=0;k<n;k++){int t=q.T[k];w.R[k]={max(0,t-m+1),t/2};}
  for(auto[i,j]:r.parts){int lo=max(si[i+j-1],so[i+j-1]),hi=i+j<2*n?min(si[i+j],so[i+j]):1000000;if(lo>hi)w.ok=false;
    for(int k=0;k<n;k++){int t=q.T[k];auto&[A,B]=w.R[k];if(k<i)A=max(A,t-lo);else if(k<j){B=min(B,lo);if(hi<1000000)B=min(B,t-hi);}else if(hi<1000000)A=max(A,hi);}}
  return w;}
struct Sol{double lam;int status;int piv;vector<array<int,3>>var;vector<double>x,y;};
// general dense primal simplex: max c x, Ax=b, x>=0, b>=0 (two phases, big tableau)
static Sol maxlam(const Inst&q,const Win&w,int rad=1){int m=q.m,n=m+1,R=n+2*m;Sol s;s.status=0;s.lam=-1;s.piv=0;
  for(int k=0;k<n;k++)for(int a=w.R[k][0];a<=w.R[k][1];a++)for(int c=max(w.R[k][0],a-rad);c<=min(w.R[k][1],a+rad);c++)s.var.push_back({k,a,c});
  int C0=s.var.size(),C=C0+1,W=C+R+1;static vector<double>M;M.assign((R+2)*(size_t)W,0);auto A=[&](int i,int j)->double&{return M[(size_t)i*W+j];};
  for(int j=0;j<C0;j++){auto[k,a,c]=s.var[j];int t=q.T[k];A(k,j)+=1;A(n+a,j)+=1;A(n+t-a,j)+=1;A(n+m+c,j)+=1;A(n+m+t-c,j)+=1;}
  for(int i=0;i<n;i++)A(i,W-1)=1;
  for(int v=0;v<m;v++){double I=2+(v==q.x)+(v==q.y),O=2+(v==q.x-1)+(v==q.y+1),d=(I-O)/2;A(n+v,W-1)=A(n+m+v,W-1)=(I+O)/2;A(n+v,C0)=-d;A(n+m+v,C0)=d;}
  for(int i=0;i<R;i++)A(i,C+i)=1;
  for(int i=0;i<R;i++)for(int j=0;j<C;j++)A(R,j)-=A(i,j);for(int i=0;i<R;i++)A(R,W-1)-=A(i,W-1);
  A(R+1,C0)=-1;vector<int>bas(R);for(int i=0;i<R;i++)bas[i]=C+i;vector<int>nz;
  for(int ph=0;ph<2;ph++){int ob=R+ph,stall=0;while(true){if(ph==0&&A(R,W-1)>-1e-8)break;int e=-1;double b=-1e-8;bool bl=stall>200;
      for(int j=0;j<C;j++)if(A(ob,j)<b){e=j;if(bl)break;b=A(ob,j);}
      if(e<0)break;int l=-1;double br=1e300;
      for(int i=0;i<R;i++){double ae=A(i,e);if(ph==1&&bas[i]>=C&&fabs(ae)>1e-7){ // artificial at 0: pivot out
            if(br>1e-9||l<0||fabs(ae)>fabs(A(l,e))){br=0;l=i;}continue;}
          if(ae>1e-7){double z=max(0.0,A(i,W-1))/ae;if(z<br-1e-9||(z<br+1e-9&&(bl?bas[i]<bas[l]:ae>A(l,e))))br=min(br,z),l=i;}}
      if(l<0){s.status=2;break;}stall=br<1e-9?stall+1:0;double p=1/A(l,e);nz.clear();double*rl=&A(l,0);
      for(int j=0;j<W;j++)if(rl[j]!=0){rl[j]*=p;if(fabs(rl[j])<1e-12)rl[j]=0;else nz.push_back(j);}
      for(int i=0;i<=R+1;i++)if(i!=l){double f=A(i,e);if(f!=0){double*ri=&A(i,0);for(int j:nz)ri[j]-=f*rl[j];ri[e]=0;}}
      bas[l]=e;if(++s.piv>20000){s.status=3;break;}}
    if(ph==0&&A(R,W-1)<-1e-6){s.status=1;return s;}if(s.status==3)return s;}
  s.lam=s.status==2?1e9:A(R+1,W-1);s.x.assign(C,0);for(int i=0;i<R;i++)if(bas[i]<C)s.x[bas[i]]=A(i,W-1);s.y.resize(R);for(int i=0;i<R;i++)s.y[i]=A(R+1,C+i);
  return s;}
