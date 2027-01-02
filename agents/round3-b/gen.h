// generic dense two-phase primal simplex (floating point): max c x, Ax=b, x>=0, b>=0
#pragma once
#include "lam.h"
struct GLP{int R=0;vector<double>b;vector<vector<pair<int,double>>>col;vector<double>c;
  vector<double>x,y;double val;int st;vector<double>M;vector<int>bas;int C,W;bool ready=false;
  int add(vector<pair<int,double>>e,double cost=0){col.push_back(e);c.push_back(cost);return col.size()-1;}
  double&A(int i,int j){return M[(size_t)i*W+j];}
  void piv(int l,int e){double p=1/A(l,e);static vector<int>nz;nz.clear();double*rl=&A(l,0);for(int j=0;j<W;j++)if(rl[j]!=0){rl[j]*=p;if(fabs(rl[j])<1e-12)rl[j]=0;else nz.push_back(j);}
    for(int i=0;i<=R+1;i++)if(i!=l){double f=A(i,e);if(f!=0){double*ri=&A(i,0);for(int j:nz)ri[j]-=f*rl[j];ri[e]=0;}}bas[l]=e;}
  int run(int ph){int ob=R+ph,stall=0,k=0;while(true){if(ph==0&&A(R,W-1)>-1e-8)return 0;int e=-1;double bb=-1e-8;bool bl=stall>200;
      for(int j=0;j<C;j++)if(A(ob,j)<bb){e=j;if(bl)break;bb=A(ob,j);}if(e<0)return 0;int l=-1;double br=1e300;
      for(int i=0;i<R;i++){double ae=A(i,e);if(ph==1&&bas[i]>=C&&fabs(ae)>1e-7){if(br>1e-9||l<0||fabs(ae)>fabs(A(l,e))){br=0;l=i;}continue;}
        if(ae>1e-7){double z=max(0.0,A(i,W-1))/ae;if(z<br-1e-9||(z<br+1e-9&&(bl?bas[i]<bas[l]:ae>A(l,e))))br=min(br,z),l=i;}}
      if(l<0)return 2;stall=br<1e-9?stall+1:0;piv(l,e);if(++k>20000)return 3;}}
  // 0 ok,1 infeasible,2 unbounded,3 limit.  val = objective, or -(shortage) if infeasible
  int solve(){C=col.size();W=C+R+1;M.assign((R+2)*(size_t)W,0);bas.resize(R);for(int j=0;j<C;j++)for(auto[i,v]:col[j])A(i,j)+=v;
    for(int i=0;i<R;i++)A(i,W-1)=b[i],A(i,C+i)=1,bas[i]=C+i;for(int i=0;i<R;i++){for(int j=0;j<C;j++)A(R,j)-=A(i,j);A(R,W-1)-=b[i];}
    int s=run(0);if(s)return st=s;if(A(R,W-1)<-1e-6){val=A(R,W-1);return st=1;}ready=true;return opt(c);}
  int opt(const vector<double>&cc){for(int j=0;j<W;j++)A(R+1,j)=j<C?-cc[j]:0;for(int i=0;i<R;i++)if(bas[i]<C&&cc[bas[i]]!=0){double f=cc[bas[i]];for(int j=0;j<W;j++)A(R+1,j)+=f*A(i,j);}
    st=run(1);val=A(R+1,W-1);x.assign(C,0);for(int i=0;i<R;i++)if(bas[i]<C)x[bas[i]]=A(i,W-1);return st;}};
// cap: h labels TA, extra x, tight at h: U(h)=P(2h). Glue with own reflection, m=2h-1, seam vertex v=h-1.
static Inst glue(const vector<int>&TA,int x){int h=TA.size(),m=2*h-1;Inst q{m,x,m-1-x,TA};for(int i=h-1;i>=0;i--)q.T.push_back(2*m-2-TA[i]);return q;}
struct PR{double lo,hi;int st;bool ok;};
static PR prange(const vector<int>&TA,int x){auto q=glue(TA,x);auto w=ranges(q);int h=TA.size(),v=h-1,V=v+2;PR r;r.ok=w.common;
  GLP g;g.R=h+2*V;g.b.assign(g.R,1);for(int i=0;i<V;i++){g.b[h+i]=(i<v?2:i==v?1:0)+(i==x);g.b[h+V+i]=(i<v-1?2:i==v-1?1:i==v?2:0)+(i==x-1);}
  for(int k=0;k<h;k++)for(int a=w.I[k][0];a<=w.I[k][1];a++)for(int c=max(w.O[k][0],a-1);c<=min(w.O[k][1],a+1);c++){int t=TA[k];if(t-a>=V||t-c>=V)continue;
    g.add({{k,1},{h+a,1},{h+t-a,1},{h+V+c,1},{h+V+t-c,1}});}
  int p=g.add({{h+V+v-1,-1},{h+V+v,2},{h+V+v+1,-1}},1);r.st=g.solve();r.lo=2;r.hi=-1;if(r.st)return r;r.hi=g.x[p];g.c[p]=-1;g.opt(g.c);r.lo=g.x[p];return r;}
