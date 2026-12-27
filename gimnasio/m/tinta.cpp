// tinta.cpp: formas suaves trazadas por paquetes de 16 rayos (AVX-512) y sombreado de cómic
#include <immintrin.h>
#include <cmath>
#include <cstdint>
#include <cstring>
#include <vector>
#include <algorithm>
typedef __m512 V; typedef __mmask16 M; typedef __m512i I;
static inline V S(float a){return _mm512_set1_ps(a);} static inline V mn(V a,V b){return _mm512_min_ps(a,b);} static inline V mx(V a,V b){return _mm512_max_ps(a,b);} static inline V rq(V a){return _mm512_sqrt_ps(mx(a,S(0)));} static inline V ab(V a){return _mm512_abs_ps(a);}
static inline V sel(M m,V a,V b){return _mm512_mask_blend_ps(m,b,a);} static inline M lt(V a,V b){return _mm512_cmp_ps_mask(a,b,_CMP_LT_OQ);} static inline V cl(V a,float x,float y){return mn(mx(a,S(x)),S(y));} static inline V fl(V a){return _mm512_floor_ps(a);} static inline V inv(V a){return S(1)/a;}
struct V3{V x,y,z;}; static inline V dot(const V3&a,const V3&b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline V len(V x,V y){return rq(x*x+y*y);} static inline V len(V x,V y,V z){return rq(x*x+y*y+z*z);}
static inline V smst(float a,float b,V x){V t=cl((x-S(a))/S(b-a),0,1);return t*t*(S(3)-S(2)*t);}
// tipo: 0 elipsoide, 1 cono redondo (eje y, 0..h), 2 caja redondeada con cuña, 3 cilindro, 4 toro con arco, 5 semiespacio (lleno bajo y=0), 6 cono con tapas
// op: 0 une, 1 resta, 2 corta, 3 pinta, 4 despinta
struct Prim{int32_t tipo,grupo,mat,op,mus,hueso,capa,pad;float k,def;float R[9];float T[3];float p[8];float bc[3];float br;};
struct Hueso{float R[9];float T[3];};
struct Mat{float c[5][3];float t1,t2,t3,plumas,plumaf,tex,texf,brillo,brillot,rim,borde,blando,aniso,emite;int32_t clase,tipo;};
struct Calco{float R[9];float T[3];float sx,sy,sz,cara;int32_t grupo,tex,modo;float op;};
struct Plano{float R[9];float T[3];float sx,sz;int32_t mat,clave,capa,soloSombra;};
struct Cam{float o[3];float R[9];float f,cx,cy;int32_t w,h;float tmax;};
static inline V dist(const Prim&q,V px,V py,V pz){
  px=px-S(q.T[0]);py=py-S(q.T[1]);pz=pz-S(q.T[2]); const float*R=q.R,*p=q.p; V x=S(R[0])*px+S(R[1])*py+S(R[2])*pz,y=S(R[3])*px+S(R[4])*py+S(R[5])*pz,z=S(R[6])*px+S(R[7])*py+S(R[8])*pz;
  switch(q.tipo){
  case 0:{V a=x*S(1/p[0]),b=y*S(1/p[1]),c=z*S(1/p[2]);V k0=len(a,b,c),k1=len(a*S(1/p[0]),b*S(1/p[1]),c*S(1/p[2]));return k0*(k0-S(1))/mx(k1,S(1e-6f));}
  case 1:{float h=p[0],r1=p[1],r2=p[2],ez=p[3]>0?p[3]:1;V zz=z*S(1/ez);float b=(r1-r2)/h;b=std::max(-.98f,std::min(.98f,b));float a=std::sqrt(1-b*b);V qx=len(x,zz);V k=S(-b)*qx+S(a)*y;V d=S(a)*qx+S(b)*y-S(r1);d=sel(lt(k,S(0)),len(qx,y)-S(r1),d);d=sel(lt(S(a*h),k),len(qx,y-S(h))-S(r2),d);return d*S(std::min(1.f,ez));}
  case 2:{float r=p[3];V u=cl(y*S(1/p[1]),-1,1);V sx=S(1)+S(p[4])*u,sz=S(1)+S(p[5])*u;V a=ab(x)/sx-S(p[0]-r),b=ab(y)-S(p[1]-r),c=ab(z)/sz-S(p[2]-r);V d=len(mx(a,S(0)),mx(b,S(0)),mx(c,S(0)))+mn(mx(a,mx(b,c)),S(0))-S(r);float g=std::max(std::fabs(p[4]),std::fabs(p[5]));return d*S(g>0?std::min(1.f,1-g)*.92f:1.f);}
  case 3:{float r=p[2],ez=p[3]>0?p[3]:1;V a=len(x,z*S(1/ez))-S(p[0]-r),b=ab(y)-S(p[1]-r);return (len(mx(a,S(0)),mx(b,S(0)))+mn(mx(a,b),S(0))-S(r))*S(std::min(1.f,ez));}
  case 4:{float sn=p[2],cs=p[3];x=ab(x);V k=sel(lt(S(sn)*y,S(cs)*x),x*S(sn)+y*S(cs),len(x,y));V ez=S(1/(p[4]>0?p[4]:1));return rq(x*x+y*y+z*z*ez*ez+S(p[0]*p[0])-S(2*p[0])*k)-S(p[1]);}
  case 5:return y;
  case 6:{float h=p[0],r1=p[1],r2=p[2],ez=p[3]>0?p[3]:1,rr=p[4];r1-=rr;r2-=rr;h-=rr;V qx=len(x,z*S(1/ez)),qy=y;V cax=qx-mn(qx,sel(lt(qy,S(0)),S(r1),S(r2))),cay=ab(qy)-S(h);float k2x=r2-r1,k2y=2*h,d2=k2x*k2x+k2y*k2y;V t=cl(((S(r2)-qx)*S(k2x)+(S(h)-qy)*S(k2y))*S(1/d2),0,1);V cbx=qx-S(r2)+S(k2x)*t,cby=qy-S(h)+S(k2y)*t;V s=sel(lt(cbx,S(0))&lt(cay,S(0)),S(-1),S(1));return (s*rq(mn(cax*cax+cay*cay,cbx*cbx+cby*cby))-S(rr))*S(std::min(1.f,ez));}
  } return S(1e9f);
}
struct Lista{int n=0;struct G{int g,a,b;}gr[96];int ng=0;const Prim*q[640];};
static inline V une(V a,V b,float k){if(k<=0)return mn(a,b);V h=mx(S(k)-ab(a-b),S(0))*S(1/k);return mn(a,b)-h*h*S(k*.25f);}
static inline V escena(const Lista&L,V x,V y,V z){V D=S(1e9f);
  for(int g=0;g<L.ng;g++){V d=S(1e9f);for(int i=L.gr[g].a;i<L.gr[g].b;i++){const Prim&p=*L.q[i];if(p.op>2)continue;V e=dist(p,x,y,z);if(p.op==0)d=une(d,e,p.k);else if(p.op==1)d=S(0)-une(S(0)-d,e,p.k);else d=S(0)-une(S(0)-d,S(0)-e,p.k);}D=mn(D,d);}
  return D;}
static void lista(const Prim*P,int n,const float*o,const float*d,float ta,float mg,Lista&L,float&t0,float&t1,int mascara){ // primitivas que toca este haz
  L.n=L.ng=0;t0=1e9f;t1=0;int i=0;
  while(i<n){int g=P[i].grupo,j=i,a=L.n;bool hay=false;while(j<n&&P[j].grupo==g)j++;
    if(P[i].capa&mascara){
      for(int k=i;k<j;k++){const Prim&p=P[k];if(p.op==0){float v[3]={p.bc[0]-o[0],p.bc[1]-o[1],p.bc[2]-o[2]};float t=v[0]*d[0]+v[1]*d[1]+v[2]*d[2];float q=v[0]*v[0]+v[1]*v[1]+v[2]*v[2]-t*t;float r=p.br+p.k*.5f+mg+std::max(t,0.f)*ta;if(t+r<0||q>r*r)continue;hay=true;t0=std::min(t0,t-r);t1=std::max(t1,t+r);}
        if(L.n<640)L.q[L.n++]=&p;}
      if(hay&&L.ng<96){L.gr[L.ng++]={g,a,L.n};}else L.n=a;}
    i=j;}
  t0=std::max(t0,.02f);}
// ruido de valor 3D
static inline V hs(I x,I y,I z){I h=_mm512_add_epi32(_mm512_mullo_epi32(x,_mm512_set1_epi32(374761393)),_mm512_add_epi32(_mm512_mullo_epi32(y,_mm512_set1_epi32(668265263)),_mm512_mullo_epi32(z,_mm512_set1_epi32(1274126177))));h=_mm512_mullo_epi32(_mm512_xor_si512(h,_mm512_srli_epi32(h,13)),_mm512_set1_epi32(1103515245));h=_mm512_xor_si512(h,_mm512_srli_epi32(h,16));return _mm512_cvtepi32_ps(_mm512_and_si512(h,_mm512_set1_epi32(65535)))*S(1/65535.f);}
static inline V ruido(V x,V y,V z){V a=fl(x),b=fl(y),c=fl(z);V u=x-a,v=y-b,w=z-c;u=u*u*(S(3)-S(2)*u);v=v*v*(S(3)-S(2)*v);w=w*w*(S(3)-S(2)*w);I i=_mm512_cvtps_epi32(a),j=_mm512_cvtps_epi32(b),k=_mm512_cvtps_epi32(c),o=_mm512_set1_epi32(1);I i1=_mm512_add_epi32(i,o),j1=_mm512_add_epi32(j,o),k1=_mm512_add_epi32(k,o);
  auto L=[](V p,V q,V t){return p+(q-p)*t;};return L(L(L(hs(i,j,k),hs(i1,j,k),u),L(hs(i,j1,k),hs(i1,j1,k),u),v),L(L(hs(i,j,k1),hs(i1,j,k1),u),L(hs(i,j1,k1),hs(i1,j1,k1),u),v),w)*S(2)-S(1);}
static inline V fbm(V x,V y,V z){return ruido(x,y,z)*S(.6f)+ruido(x*S(2.07f)+S(7),y*S(2.07f)+S(3),z*S(2.07f)+S(5))*S(.3f)+ruido(x*S(4.3f),y*S(4.3f)+S(9),z*S(4.3f))*S(.15f);}
extern "C" {
void infop(int*a){a[0]=sizeof(Plano);}
void info(int*a){a[0]=sizeof(Prim);a[1]=sizeof(Hueso);a[2]=sizeof(Mat);a[3]=sizeof(Calco);a[4]=sizeof(Cam);}
// mapa de sombras: luz paralela, vista ortográfica centrada en c con medio lado r
void sombra(const Prim*P,int n,const float*B,const float*c,float r,int N,float*Z,int mascara){ // B: filas = derecha, arriba, hacia la luz
  const int T=16;float px=2*r/N;const float far=8;
  for(int ty=0;ty<N;ty+=T)for(int tx=0;tx<N;tx+=T){float u=(tx+T*.5f)*px-r,v=r-(ty+T*.5f)*px;float o[3],d[3];for(int k=0;k<3;k++){o[k]=c[k]+B[k]*u+B[3+k]*v+B[6+k]*far;d[k]=-B[6+k];}
    Lista L;float t0,t1;lista(P,n,o,d,0,T*px*.75f,L,t0,t1,mascara);
    for(int y=ty;y<std::min(ty+T,N);y+=4)for(int x=tx;x<std::min(tx+T,N);x+=4){float zb[16];
      if(!L.ng){for(int i=0;i<16;i++)zb[i]=1e9f;}else{
        alignas(64)float ox[16],oy[16],oz[16];for(int i=0;i<16;i++){float uu=(x+(i&3)+.5f)*px-r,vv=r-(y+(i>>2)+.5f)*px;ox[i]=c[0]+B[0]*uu+B[3]*vv+B[6]*far;oy[i]=c[1]+B[1]*uu+B[4]*vv+B[7]*far;oz[i]=c[2]+B[2]*uu+B[5]*vv+B[8]*far;}
        V X=_mm512_load_ps(ox),Y=_mm512_load_ps(oy),Zz=_mm512_load_ps(oz),t=S(t0);M vivo=0xffff,ok=0;
        for(int s=0;s<72&&vivo;s++){V e=escena(L,X+t*S(d[0]),Y+t*S(d[1]),Zz+t*S(d[2]));M h=lt(e,S(px*.4f))&vivo;ok|=h;vivo&=~h;t=_mm512_mask_add_ps(t,vivo,t,e*S(.9f));vivo&=~lt(S(t1),t);}
        ok|=vivo;_mm512_storeu_ps(zb,sel(ok,t,S(1e9f)));}
      for(int i=0;i<16;i++){int yy=y+(i>>2),xx=x+(i&3);if(yy<N&&xx<N)Z[yy*N+xx]=zb[i];}}}}
// G-buffer: prof, normal(3), local(3), clave, mat, pliegue(px), def, luzvis, ao, calco rgba
void traza(const Prim*P,int n,const Hueso*H,const Mat*Ma,const Cam*C,const Calco*K,int nk,const uint8_t*const*tx,const int*tw,const int*th,const float*B,const float*sc,float sr,int SN,const float*SZ,int mascara,int fila0,int fila1,const Plano*PL,int npl,float*somb,float*zb,float*nb,float*lb,int32_t*key,int32_t*mb,float*pl,float*df,float*vis,float*ao,float*cal){
  const int T=16;const int W=C->w,HH=C->h;const float*o=C->o,*R=C->R;float px=1/C->f;
  for(int ty=fila0;ty<fila1;ty+=T)for(int tx0=0;tx0<W;tx0+=T){
    float d[3],a=(tx0+T*.5f-C->cx)*px,b=-(ty+T*.5f-C->cy)*px;float nn=1/std::sqrt(a*a+b*b+1);for(int k=0;k<3;k++)d[k]=(R[k]*a+R[3+k]*b+R[6+k])*nn;
    Lista L;float t0,t1;lista(P,n,o,d,T*.72f*px,.012f,L,t0,t1,mascara);t1=std::min(t1,C->tmax);
    auto sombreada=[&](const float*q,const float*nn3)->float{if(!SZ)return 1.f;float p3[3]={q[0]+nn3[0]*.006f-sc[0],q[1]+nn3[1]*.006f-sc[1],q[2]+nn3[2]*.006f-sc[2]};float u=B[0]*p3[0]+B[1]*p3[1]+B[2]*p3[2],vv=B[3]*p3[0]+B[4]*p3[1]+B[5]*p3[2],dd=8-(B[6]*p3[0]+B[7]*p3[1]+B[8]*p3[2]);float su=(u+sr)/(2*sr)*SN-.5f,sw=(sr-vv)/(2*sr)*SN-.5f;int iu=(int)std::floor(su),iv=(int)std::floor(sw);if(!(iu>0&&iv>0&&iu<SN-2&&iv<SN-2))return 1.f;float au=su-iu,av=sw-iv;auto q1=[&](int a,int b){return SZ[(iv+b)*SN+iu+a]>dd-.012f?1.f:0.f;};return (q1(0,0)*(1-au)+q1(1,0)*au)*(1-av)+(q1(0,1)*(1-au)+q1(1,1)*au)*av;};
    auto calcos=[&](int gg,const float*q,const float*nn3,size_t j){for(int k=0;k<nk;k++){const Calco&c=K[k];if(c.grupo>=0&&c.grupo!=gg)continue;float w3[3]={q[0]-c.T[0],q[1]-c.T[1],q[2]-c.T[2]};float qx=c.R[0]*w3[0]+c.R[1]*w3[1]+c.R[2]*w3[2],qy=c.R[3]*w3[0]+c.R[4]*w3[1]+c.R[5]*w3[2],qz=c.R[6]*w3[0]+c.R[7]*w3[1]+c.R[8]*w3[2];if(std::fabs(qx)>c.sx||std::fabs(qy)>c.sy||std::fabs(qz)>c.sz)continue;float nf=c.R[6]*nn3[0]+c.R[7]*nn3[1]+c.R[8]*nn3[2];if(nf<c.cara)continue;int tw_=tw[c.tex],th_=th[c.tex];float u=(qx/c.sx*.5f+.5f)*(tw_-1),v4=(.5f-qy/c.sy*.5f)*(th_-1);int iu=std::min((int)u,tw_-2),iv=std::min((int)v4,th_-2);float au=u-iu,av=v4-iv;const uint8_t*t8=tx[c.tex];float col[4];for(int ch=0;ch<4;ch++){auto g=[&](int a,int b){return (float)t8[((iv+b)*tw_+iu+a)*4+ch];};col[ch]=(g(0,0)*(1-au)+g(1,0)*au)*(1-av)+(g(0,1)*(1-au)+g(1,1)*au)*av;}float al=col[3]/255*c.op*std::min(1.f,(nf-c.cara)*9);for(int ch=0;ch<3;ch++)cal[4*j+ch]=cal[4*j+ch]*(1-al)+col[ch]*al;cal[4*j+3]=cal[4*j+3]*(1-al)+al;}};
    auto planos=[&](int x,int y,unsigned ok_){if(!npl)return;for(int i=0;i<16;i++){int yy=y+(i>>2),xx=x+(i&3);if(yy>=HH||xx>=W)continue;size_t j=(size_t)yy*W+xx;float u=(xx+.5f-C->cx)*px,v=-(yy+.5f-C->cy)*px;float q=1/std::sqrt(u*u+v*v+1);float d3[3];for(int k=0;k<3;k++)d3[k]=(R[k]*u+R[3+k]*v+R[6+k])*q;float mejor=(ok_>>i&1)?zb[j]:1e9f;
      for(int k=0;k<npl;k++){const Plano&p=PL[k];if(!(p.capa&mascara))continue;const float*N=p.R+3;float dn=N[0]*d3[0]+N[1]*d3[1]+N[2]*d3[2];if(dn>-1e-5f)continue;float tt=((p.T[0]-o[0])*N[0]+(p.T[1]-o[1])*N[1]+(p.T[2]-o[2])*N[2])/dn;if(tt<.02f||tt>=mejor||tt>C->tmax)continue;float w[3]={o[0]+d3[0]*tt,o[1]+d3[1]*tt,o[2]+d3[2]*tt},r3[3]={w[0]-p.T[0],w[1]-p.T[1],w[2]-p.T[2]};float lu=p.R[0]*r3[0]+p.R[1]*r3[1]+p.R[2]*r3[2],lv=p.R[6]*r3[0]+p.R[7]*r3[1]+p.R[8]*r3[2];if(std::fabs(lu)>p.sx||std::fabs(lv)>p.sz)continue;
        if(p.soloSombra){if(somb)somb[j]=1-sombreada(w,N);continue;}
        mejor=tt;zb[j]=tt;for(int c=0;c<3;c++)nb[3*j+c]=N[c];lb[3*j]=lu;lb[3*j+1]=0;lb[3*j+2]=lv;key[j]=p.clave*64+Ma[p.mat].clase;mb[j]=p.mat;pl[j]=1e6f;df[j]=0;ao[j]=1;vis[j]=sombreada(w,N);for(int c=0;c<4;c++)cal[4*j+c]=0;calcos(p.clave,w,N,j);}
      if(mejor<1e8f&&somb&&(ok_>>i&1)&&zb[j]<=mejor)somb[j]=0;}};
    for(int y=ty;y<std::min(ty+T,fila1);y+=4)for(int x=tx0;x<std::min(tx0+T,W);x+=4){
      if(!L.ng){planos(x,y,0);continue;}
      alignas(64)float ax[16],ay[16],az[16];for(int i=0;i<16;i++){float u=(x+(i&3)+.5f-C->cx)*px,v=-(y+(i>>2)+.5f-C->cy)*px;float q=1/std::sqrt(u*u+v*v+1);ax[i]=(R[0]*u+R[3]*v+R[6])*q;ay[i]=(R[1]*u+R[4]*v+R[7])*q;az[i]=(R[2]*u+R[5]*v+R[8])*q;}
      V dx=_mm512_load_ps(ax),dy=_mm512_load_ps(ay),dz=_mm512_load_ps(az),ox=S(o[0]),oy=S(o[1]),oz=S(o[2]),t=S(t0);M vivo=0xffff,ok=0;
      for(int s=0;s<110&&vivo;s++){V e=escena(L,ox+t*dx,oy+t*dy,oz+t*dz);M h=lt(e,t*S(px*.3f))&vivo;ok|=h;vivo&=~h;t=_mm512_mask_add_ps(t,vivo,t,mx(e,t*S(px*.25f))*S(.88f));vivo&=~lt(S(t1),t);}
      if(!ok){planos(x,y,0);continue;}
      V X=ox+t*dx,Y=oy+t*dy,Z=oz+t*dz;V e=mx(t*S(px*.6f),S(.0007f));
      V a1=escena(L,X+e,Y-e,Z-e),a2=escena(L,X-e,Y-e,Z+e),a3=escena(L,X-e,Y+e,Z-e),a4=escena(L,X+e,Y+e,Z+e);V nx=a1-a2-a3+a4,ny=a3+a4-a1-a2,nz=a2+a4-a1-a3;V q=S(1)/mx(len(nx,ny,nz),S(1e-9f));nx=nx*q;ny=ny*q;nz=nz*q;
      // oclusión corta
      V oc=S(0);float w=1;for(int k=1;k<=4;k++){float hh=.016f*k*k*.55f+.006f;V dd=escena(L,X+nx*S(hh),Y+ny*S(hh),Z+nz*S(hh));oc=oc+mx(S(hh)-dd,S(0))*S(w/hh*.42f);w*=.72f;}V aov=cl(S(1)-oc,0,1);
      // quién manda en cada punto
      V D=S(1e9f);I gm=_mm512_set1_epi32(-1),mm=gm,hm=gm;V c1=S(1e9f),c2=S(1e9f),f1=S(0),f2=S(0);
      for(int g=0;g<L.ng;g++){V dg=S(1e9f),mj=S(1e9f);I mat=_mm512_set1_epi32(0),hu=mat;V e1=S(1e9f),e2=S(1e9f),g1=S(0),g2=S(0);I m1=_mm512_set1_epi32(-9);
        for(int i=L.gr[g].a;i<L.gr[g].b;i++){const Prim&p=*L.q[i];V ee=dist(p,X,Y,Z);
          if(p.op==0){M mm2=lt(ee,mj);mj=mn(ee,mj);mat=_mm512_mask_set1_epi32(mat,mm2,p.mat);hu=_mm512_mask_set1_epi32(hu,mm2,p.hueso);dg=une(dg,ee,p.k);
            if(p.mus>0){M mismo=_mm512_cmpeq_epi32_mask(m1,_mm512_set1_epi32(p.mus));M men=lt(ee,e1);M dsp=men&~mismo;e2=sel(dsp,e1,e2);g2=sel(dsp,g1,g2);M seg=~men&~mismo&lt(ee,e2);e2=sel(seg,ee,e2);g2=sel(seg,S(p.def),g2);e1=sel(men,ee,e1);g1=sel(men,S(p.def),g1);m1=_mm512_mask_set1_epi32(m1,men,p.mus);}}
          else if(p.op==1){V x1=S(0)-ee;M cor=lt(dg,x1);dg=S(0)-une(S(0)-dg,ee,p.k);if(p.mat>=0)mat=_mm512_mask_set1_epi32(mat,cor,p.mat);}
          else if(p.op==2){M cor=lt(dg,ee);dg=S(0)-une(S(0)-dg,S(0)-ee,p.k);if(p.mat>=0)mat=_mm512_mask_set1_epi32(mat,cor,p.mat);}
          else if(p.op==3){M de=lt(ee,S(0));mat=_mm512_mask_set1_epi32(mat,de,p.mat);}}
        M ga=lt(dg,D);D=mn(D,dg);gm=_mm512_mask_set1_epi32(gm,ga,L.gr[g].g);mm=_mm512_mask_mov_epi32(mm,ga,mat);hm=_mm512_mask_mov_epi32(hm,ga,hu);c1=sel(ga,e1,c1);c2=sel(ga,e2,c2);f1=sel(ga,g1,f1);f2=sel(ga,g2,f2);}
      V cre=(c2-c1)*S(.7f)/(t*S(px));V def=mn(f1,f2)*cl((S(.013f)-c1)*S(1/.008f),0,1)*cl((S(.020f)-c2)*S(1/.008f),0,1);
      alignas(64)float ft[16],fx[16],fy[16],fz[16],gx[16],gy[16],gz[16],fc[16],fd[16],fa[16];alignas(64)int32_t ig[16],im[16],ih[16];
      _mm512_store_ps(ft,t);_mm512_store_ps(fx,X);_mm512_store_ps(fy,Y);_mm512_store_ps(fz,Z);_mm512_store_ps(gx,nx);_mm512_store_ps(gy,ny);_mm512_store_ps(gz,nz);_mm512_store_ps(fc,cre);_mm512_store_ps(fd,def);_mm512_store_ps(fa,aov);_mm512_store_si512(ig,gm);_mm512_store_si512(im,mm);_mm512_store_si512(ih,hm);
      for(int i=0;i<16;i++)if(ok>>i&1){int yy=y+(i>>2),xx=x+(i&3);if(yy>=HH||xx>=W)continue;size_t j=(size_t)yy*W+xx;zb[j]=ft[i];nb[3*j]=gx[i];nb[3*j+1]=gy[i];nb[3*j+2]=gz[i];
        const Hueso&hh=H[std::max(0,ih[i])];float v[3]={fx[i]-hh.T[0],fy[i]-hh.T[1],fz[i]-hh.T[2]};for(int k=0;k<3;k++)lb[3*j+k]=hh.R[3*k]*v[0]+hh.R[3*k+1]*v[1]+hh.R[3*k+2]*v[2];
        const Mat&ma=Ma[im[i]];key[j]=ig[i]*64+ma.clase;mb[j]=im[i];pl[j]=fc[i];df[j]=fd[i];ao[j]=fa[i];
        // sombra arrojada
        float sv=1;if(SZ){float p3[3]={fx[i]+gx[i]*.006f-sc[0],fy[i]+gy[i]*.006f-sc[1],fz[i]+gz[i]*.006f-sc[2]};float u=B[0]*p3[0]+B[1]*p3[1]+B[2]*p3[2],vv=B[3]*p3[0]+B[4]*p3[1]+B[5]*p3[2],dd=8-(B[6]*p3[0]+B[7]*p3[1]+B[8]*p3[2]);float su=(u+sr)/(2*sr)*SN-.5f,sw=(sr-vv)/(2*sr)*SN-.5f;int iu=(int)std::floor(su),iv=(int)std::floor(sw);if(iu>0&&iv>0&&iu<SN-2&&iv<SN-2){float au=su-iu,av=sw-iv;auto q1=[&](int a,int b){return SZ[(iv+b)*SN+iu+a]>dd-.012f?1.f:0.f;};sv=(q1(0,0)*(1-au)+q1(1,0)*au)*(1-av)+(q1(0,1)*(1-au)+q1(1,1)*au)*av;}}
        vis[j]=sv;
        for(int k=0;k<nk;k++){const Calco&c=K[k];if(c.grupo>=0&&c.grupo!=ig[i])continue;float w3[3]={fx[i]-c.T[0],fy[i]-c.T[1],fz[i]-c.T[2]};float qx=c.R[0]*w3[0]+c.R[1]*w3[1]+c.R[2]*w3[2],qy=c.R[3]*w3[0]+c.R[4]*w3[1]+c.R[5]*w3[2],qz=c.R[6]*w3[0]+c.R[7]*w3[1]+c.R[8]*w3[2];if(std::fabs(qx)>c.sx||std::fabs(qy)>c.sy||std::fabs(qz)>c.sz)continue;float nf=c.R[6]*gx[i]+c.R[7]*gy[i]+c.R[8]*gz[i];if(nf<c.cara)continue;
          int tw_=tw[c.tex],th_=th[c.tex];float u=(qx/c.sx*.5f+.5f)*(tw_-1),v4=(.5f-qy/c.sy*.5f)*(th_-1);int iu=std::min((int)u,tw_-2),iv=std::min((int)v4,th_-2);float au=u-iu,av=v4-iv;const uint8_t*t8=tx[c.tex];float col[4];for(int ch=0;ch<4;ch++){auto g=[&](int a,int b){return (float)t8[((iv+b)*tw_+iu+a)*4+ch];};col[ch]=(g(0,0)*(1-au)+g(1,0)*au)*(1-av)+(g(0,1)*(1-au)+g(1,1)*au)*av;}
          float al=col[3]/255*c.op*std::min(1.f,(nf-c.cara)*9);for(int ch=0;ch<3;ch++)cal[4*j+ch]=cal[4*j+ch]*(1-al)+col[ch]*al;cal[4*j+3]=cal[4*j+3]*(1-al)+al;}
      }
      planos(x,y,ok);}}}
// sombreado de cómic: devuelve color, tono y tinta interior (plumas, pliegues)
void pinta(const Mat*Ma,const Cam*C,const float*luz,const float*luz2,const float*rimc,float esc,float sem,int n0,int n1,const float*zb,const float*nb,const float*lb,const int32_t*mb,const float*pl,const float*df,const float*vis,const float*ao,const float*cal,float*out,float*tin,float*ton){
  int W=C->w;float px=1/C->f;
  for(int j0=n0*W;j0<n1*W;j0+=16){alignas(64)float a[24][16];alignas(64)float t1[16],t2[16],t3[16],plu[16],pf[16],tex[16],tf[16],bri[16],brt[16],rim[16],bl[16],an[16],emi[16];float cc[5][3][16];M ok=0;float lz[3][16],vx[3][16];
    for(int i=0;i<16;i++){int j=j0+i;if(j>=n1*W||mb[j]<0){t1[i]=t2[i]=t3[i]=0;plu[i]=0;pf[i]=1;tex[i]=0;tf[i]=1;bri[i]=0;brt[i]=1;rim[i]=0;bl[i]=.02f;an[i]=1;emi[i]=0;for(int k=0;k<24;k++)a[k][i]=0;for(int k=0;k<5;k++)for(int c=0;c<3;c++)cc[k][c][i]=0;for(int c=0;c<3;c++)lz[c][i]=0,vx[c][i]=0;continue;}
      ok|=1<<i;const Mat&m=Ma[mb[j]];t1[i]=m.t1;t2[i]=m.t2;t3[i]=m.t3;plu[i]=m.plumas;pf[i]=m.plumaf;tex[i]=m.tex;tf[i]=m.texf;bri[i]=m.brillo;brt[i]=m.brillot;rim[i]=m.rim;bl[i]=m.blando;an[i]=m.aniso;emi[i]=m.emite;for(int k=0;k<5;k++)for(int c=0;c<3;c++)cc[k][c][i]=m.c[k][c];
      for(int c=0;c<3;c++){a[c][i]=nb[3*j+c];a[3+c][i]=lb[3*j+c];}a[6][i]=pl[j];a[7][i]=df[j];a[8][i]=vis[j];a[9][i]=ao[j];a[10][i]=zb[j];int xx=j%W,yy=j/W;float u=(xx+.5f-C->cx)*px,v=-(yy+.5f-C->cy)*px;float q=1/std::sqrt(u*u+v*v+1);for(int c=0;c<3;c++)vx[c][i]=-(C->R[c]*u+C->R[3+c]*v+C->R[6+c])*q;}
    if(!ok)continue;auto ld=[](const float*p){return _mm512_loadu_ps(p);};
    V nx=ld(a[0]),ny=ld(a[1]),nz=ld(a[2]),qx=ld(a[3]),qy=ld(a[4]),qz=ld(a[5]),t=ld(a[10]);V NL=nx*S(luz[0])+ny*S(luz[1])+nz*S(luz[2]);V vX=ld(vx[0]),vY=ld(vx[1]),vZ=ld(vx[2]);V NV=nx*vX+ny*vY+nz*vZ;
    V TF=ld(tf),AN=ld(an);V br=fbm(qx*TF,qy*TF*AN+S(sem*.37f),qz*TF);V fino=ruido(qx*TF*S(3.4f),qy*TF*AN*S(3.4f),qz*TF*S(3.4f)+S(sem));V TX=ld(tex);
    V bd=ld(bl);V l=NL+br*TX*S(1.25f)+fino*TX*S(.35f);V vs=ld(a[8]);l=sel(lt(vs+br*S(.55f),S(.5f)),mn(l,S(-.35f)+NL*S(.12f)),l);
    V T1=ld(t1),T2=ld(t2),T3=ld(t3);V u1=cl((l-T1)/bd+S(.5f),0,1),u2=cl((l-T2)/bd+S(.5f),0,1);V AO=ld(a[9]);V hondo=cl((T3-(AO+br*TX*S(.5f)))/bd*S(.5f)+S(.5f),0,1);
    // plumas: rayas de tinta que salen de la sombra hacia la luz y se afilan
    V PF=ld(pf)*S(esc);V tilt=qx*S(.35f)+qz*S(.22f);V c=(qy+tilt)*PF+br*S(1.4f);V ci=fl(c);I cI=_mm512_cvtps_epi32(ci);V h1=hs(cI,_mm512_set1_epi32(7),_mm512_set1_epi32(3)),h2=hs(cI,_mm512_set1_epi32(2),_mm512_set1_epi32(11));V lar=h1*h1*S(.50f)+S(.04f);V ex=(l-T1)/lar;V an_=mx(S(1)-ex,S(0))*S(.25f)*sel(lt(h2,ld(plu)),S(1),S(0));V uu=ab(c-ci-S(.5f));V apx=PF*t*S(px)*S(1.1f);V pluma=cl((an_-uu)/mx(apx,S(.02f))+S(.35f),0,1)*sel(lt(S(-.02f),l-T1),S(1),S(0))*sel(lt(S(.004f),an_),S(1),S(0));
    // pliegues entre músculos
    V de=ld(a[7]);V wl=(S(.55f)+de*S(2.7f))*(S(.72f)+br*S(.75f)+fino*S(.2f))*mx(S(.35f),S(1.25f)-u1*S(.75f));V plg=cl(wl-ld(a[6])+S(.5f),0,1)*cl(de*S(5),0,1);
    V tin_=mx(pluma*S(.92f),plg);
    // brillo pintado y contraluz
    V hx=S(luz[0])+vX,hy=S(luz[1])+vY,hz=S(luz[2])+vZ;V hn=inv(mx(len(hx,hy,hz),S(1e-5f)));V sp=(nx*hx+ny*hy+nz*hz)*hn;V bri_=cl((sp+br*S(.02f)+fino*S(.012f)-ld(brt))/S(.008f),0,1)*ld(bri)*u1;
    V rl=nx*S(luz2[0])+ny*S(luz2[1])+nz*S(luz2[2]);V fr=S(1)-mx(NV,S(0));V ri=cl((fr*mx(rl,S(0))*S(1.35f)+br*S(.05f)-S(.46f))/S(.05f),0,1)*ld(rim);
    V raya=ruido(qx*TF*S(5.2f),qy*TF*AN*S(.9f)+S(sem*3.1f),qz*TF*S(5.2f));V grad=S(1)+(br*S(.55f)+fino*S(.25f)+mn(raya,S(.15f))*S(.55f))*TX*S(.80f)+ny*S(.030f)+cl(l-T1,-.2f,.7f)*S(.13f);V EM=ld(emi);
    V o[3];for(int k=0;k<3;k++){V c0=ld(cc[0][k]),c1_=ld(cc[1][k]),c2_=ld(cc[2][k]),c3_=ld(cc[3][k]),c4_=ld(cc[4][k]);V q=c2_+(c1_-c2_)*u2;q=q+(c0-q)*u1;q=q+(c3_-q)*hondo;q=q+(c4_-q)*bri_;q=q*grad;q=q+(S(rimc[k])-q)*ri;q=q+(c0-q)*EM;o[k]=q;}
    alignas(64)float fo[3][16],ti[16],to[16];for(int k=0;k<3;k++)_mm512_store_ps(fo[k],o[k]);_mm512_store_ps(ti,tin_*(S(1)-EM));_mm512_store_ps(to,u1*S(.6f)+u2*S(.4f));
    for(int i=0;i<16;i++)if(ok>>i&1){int j=j0+i;float al=cal[4*j+3];float luzc=.50f+.50f*to[i];if(emi[i]>.5f)luzc=1;for(int k=0;k<3;k++)out[3*j+k]=fo[k][i]*(1-al)+cal[4*j+k]*luzc;tin[j]=ti[i]*(1-al*.85f);ton[j]=to[i];}}
}
// bordes: 1 = silueta o salto de profundidad, 2 = cambio de color o pieza
void bordes(int W,int H,const float*z,const int32_t*k,const float*nb,uint8_t*b,float salto){
  for(int y=0;y<H-1;y++)for(int x=0;x<W-1;x++){size_t j=(size_t)y*W+x;uint8_t r=0;for(int q=0;q<2;q++){size_t i=q?j+W:j+1;bool fa=k[j]<0,fb=k[i]<0;if(fa!=fb){r=1;break;}if(fa)continue;float dz=std::fabs(z[j]-z[i]),zm=std::min(z[j],z[i]);if(dz>salto*zm){if(k[j]==k[i]&&nb[3*j]*nb[3*i]+nb[3*j+1]*nb[3*i+1]+nb[3*j+2]*nb[3*i+2]>.9999f)continue;r=1;break;}if(k[j]!=k[i])r=(k[j]>>6)!=(k[i]>>6)?1:2;else{float d=nb[3*j]*nb[3*i]+nb[3*j+1]*nb[3*i+1]+nb[3*j+2]*nb[3*i+2];if(d<.55f&&!r)r=2;}}b[j]=r;}}
}
