#include "gen.h"
// middle piece: L labels (local sums), inner pool 0,1,1,..,L-1,L-1,L ; tight both ends. state p in, q out.
static Inst chain(const vector<vector<int>>&ps,const vector<int>&capL={1,2,3,4},const vector<int>&capR={1,2,3,4}){Inst q;q.T=capL;int v=capL.size()-1;for(auto&p:ps){for(int t:p)q.T.push_back(t+2*v);v+=p.size();}
  int m=v+capR.size();q.m=m;q.x=1;q.y=m-2;for(int i=capR.size()-1;i>=0;i--)q.T.push_back(2*m-2-capR[i]);return q;}
typedef vector<pair<double,double>> Poly;
struct PieceR{int st;Poly h;};
struct PLP{GLP g;int P,Q;vector<array<int,3>>var;};
static void pieceLP(const vector<int>&T,PLP&z){int L=T.size();auto q=chain({T});auto w=ranges(q);GLP&g=z.g;int V=L+3;/* outer -1..L+1 , inner 0..L */g.R=L+(L+1)+V;g.b.assign(g.R,1);
  for(int i=0;i<=L;i++)g.b[L+i]=(i==0||i==L)?1:2;for(int i=-1;i<=L+1;i++)g.b[2*L+1+i+1]=i==-1?1:i==0?0:i==1?2:2;
  auto O=[&](int i){return 2*L+2+i;};g.b[O(L-1)]=(L-1==1?2:2)-1;if(L-1==1)g.b[O(1)]=1;g.b[O(L)]=2;g.b[O(L+1)]=0;
  for(int k=0;k<L;k++){auto[A,B]=w.I[4+k];auto[A2,B2]=w.O[4+k];for(int a=A;a<=B;a++)for(int c=max(A2,a-1);c<=min(B2,a+1);c++){int t=T[k],aa=a-3,cc=c-3;if(aa<0||t-aa>L||cc<-1||t-cc>L+1)continue;g.add({{k,1},{L+aa,1},{L+t-aa,1},{O(cc),1},{O(t-cc),1}});z.var.push_back({k,aa,cc});}}
  // counts: v=-1:1-p ; 0: 2p ; 1: 2-p ; L-1: 1+q ; L: 2-2q ; L+1: q
  z.P=g.add({{O(-1),1},{O(0),-2},{O(1),1}});z.Q=g.add({{O(L-1),-1},{O(L),2},{O(L+1),-1}});}
static PieceR region(const vector<int>&T){PieceR r;PLP z;pieceLP(T,z);r.st=z.g.solve();if(r.st)return r;auto sup=[&](double a,double b){vector<double>c(z.g.col.size(),0);c[z.P]=a;c[z.Q]=b;z.g.opt(c);return make_pair(z.g.x[z.P],z.g.x[z.Q]);};
  auto eq=[](pair<double,double>a,pair<double,double>b){return fabs(a.first-b.first)+fabs(a.second-b.second)<1e-6;};
  auto l=sup(-1,0),u=sup(1,0);Poly h;function<void(pair<double,double>,pair<double,double>,int)>rec=[&](auto a,auto b,int d){ // points on left side of a->b (ccw outer side right)
    double nx=b.second-a.second,ny=-(b.first-a.first);if(eq(a,b)||d>12)return;auto c=sup(nx,ny);if((c.first-a.first)*nx+(c.second-a.second)*ny>1e-6){rec(a,c,d+1);h.push_back(c);rec(c,b,d+1);}};
  h.push_back(l);rec(l,u,0);if(!eq(l,u)){h.push_back(u);rec(u,l,0);}else{h.push_back(sup(0,1));h.push_back(sup(0,-1));}r.h=h;return r;}
