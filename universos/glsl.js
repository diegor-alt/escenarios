// ---------- Librería común ----------
const COMMON = `#version 300 es
precision highp float; precision highp int; precision highp samplerCube;
uniform vec2 uRes,uJit,uM; uniform float uT,uDur,uSeed,uBeat; uniform samplerCube uSky; uniform int uUni;
out vec4 O;
#define PI 3.14159265
#define sat(x) clamp(x,0.,1.)
uint hu(uvec3 q){q*=uvec3(1597334673U,3812015801U,2798796415U);uint n=q.x^q.y^q.z;n*=1597334673U;return n^(n>>15);}
float h31(vec3 p){return float(hu(uvec3(ivec3(floor(p))+32768))*2654435769U)*(1./4294967295.);}
vec3 h33(vec3 p){uint n=hu(uvec3(ivec3(floor(p))+32768));return vec3(uvec3(n*2654435769U,n*3266489917U,n*668265263U))*(1./4294967295.);}
float n3(vec3 p){vec3 i=floor(p),f=p-i;f=f*f*f*(f*(f*6.-15.)+10.);
 return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),
  mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}
const mat3 RM=mat3(0.,.8,.6,-.8,.36,-.48,-.6,-.48,.64);
float fbm(vec3 p,int o){float a=.5,s=0.;for(int i=0;i<o;i++){s+=a*n3(p);p=RM*p*2.03+7.1;a*=.5;}return s;}
float rfbm(vec3 p,int o){float a=.5,s=0.,w=1.;for(int i=0;i<o;i++){float n=1.-abs(2.*n3(p)-1.);n*=n;s+=a*n*w;w=sat(n*1.6);p=RM*p*2.07+3.7;a*=.5;}return s;}
mat2 R2(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
mat3 rotX(float a){float c=cos(a),s=sin(a);return mat3(1,0,0,0,c,s,0,-s,c);}
mat3 rotY(float a){float c=cos(a),s=sin(a);return mat3(c,0,-s,0,1,0,s,0,c);}
mat3 rotZ(float a){float c=cos(a),s=sin(a);return mat3(c,s,0,-s,c,0,0,0,1);}
float ss(float a,float b,float x){return smoothstep(a,b,x);}
float ease(float x){x=sat(x);return x*x*x*(x*(x*6.-15.)+10.);}
vec3 stars(vec3 d,float px){vec3 c=vec3(0);
 for(int l=0;l<3;l++){float s=l==0?55.:l==1?120.:230.;vec3 q=d*s,i=floor(q);vec3 r=h33(i+float(l)*71.);
  if(r.x>(l==0?.988:l==1?.978:.968)){vec3 sp=normalize(i+.25+.5*h33(i+9.));float a=length(cross(d,sp));float w=max(px*.62,.0004);
   float b=pow(fract(r.y*13.7),9.)*(l==0?16.:4.)+.10;
   c+=b*exp(-a*a/(w*w))*mix(vec3(1.,.72,.5),vec3(.6,.78,1.),r.z);}}
 return c;}
float gPx;
vec3 sky(vec3 d){vec4 n=textureLod(uSky,d,0.);return n.rgb+stars(d,gPx)*n.a;}
vec2 iSph(vec3 ro,vec3 rd,vec3 c,float r){vec3 o=ro-c;float b=dot(o,rd);vec3 q=o-b*rd;float h=r*r-dot(q,q);if(h<0.)return vec2(-1);h=sqrt(h);return vec2(-b-h,-b+h);}
// cobertura analítica del borde
float cov(vec3 ro,vec3 rd,vec3 c,float r){vec3 o=ro-c;float b=dot(o,rd);if(b>0.)return 0.;float d=length(o-b*rd)-r;return sat(.5-d/(gPx*-b*1.2));}
// dispersión atmosférica integrada
vec3 gTr;
vec3 atmo(vec3 ro,vec3 rd,float tm,vec3 C,float R,float H,vec3 L,vec3 beta,float dn,float jit){
 gTr=vec3(1);vec2 a=iSph(ro,rd,C,R+H*7.);if(a.y<0.)return vec3(0);a.x=max(a.x,0.);a.y=min(a.y,tm);if(a.y<=a.x)return vec3(0);
 float st=(a.y-a.x)/12.;vec3 s=vec3(0);float mu=dot(rd,L);
 float mie=.10/pow(1.5-1.4*mu,1.5);float ray=.75*(1.+mu*mu);
 for(int i=0;i<12;i++){vec3 p=ro+rd*(a.x+st*(float(i)+jit))-C;float r=length(p),h=max(r-R,0.);float d=exp(-h/H)*dn;
  float c=dot(p/r,L);float hz=-sqrt(max(1.-R*R/(r*r),0.));float sh=ss(hz-.10,hz+.12,c);
  vec3 ts=exp(-beta*d*H*1.6/(max(c,0.)+.13+.10*exp(-9.*abs(c))));
  s+=gTr*d*st*sh*ts*(beta*ray+mie*.5);gTr*=exp(-(beta+.05)*d*st);}
 return s;}
vec3 sun(vec3 rd,vec3 L,vec3 col,float sz){float a=acos(clamp(dot(rd,L),-1.,1.));return col*(60.*ss(sz*1.15,sz*.85,a)+.9*exp(-a/(sz*2.2))+.12*exp(-a*5.));}
void camera(vec3 ro,vec3 ta,float roll,float f,out vec3 rd){float wd=pow(max(1.,1.35*uRes.y/uRes.x),.6);vec2 uv=(2.*(gl_FragCoord.xy+uJit)-uRes)/uRes.y*wd;gPx=2.*wd/uRes.y/f;
 vec3 w=normalize(ta-ro);w=rotY(-uM.x*.22)*w;vec3 u=normalize(cross(w,vec3(sin(roll),cos(roll),0)));vec3 v=cross(u,w);w=normalize(w+v*uM.y*.18);v=cross(u,w);
 rd=normalize(uv.x*u+uv.y*v+f*w);}
float jitter(){return fract(52.9829189*fract(dot(gl_FragCoord.xy+uSeed*5.588,vec2(.06711056,.00583715))));}
vec3 shake(float a){return a*(vec3(n3(vec3(uT*1.3,1.,2.)),n3(vec3(uT*1.1,5.,2.)),n3(vec3(uT*.9,9.,2.)))-.5);}
`;
// ---------- Astronauta (diseño propio) ----------
const ASTRO = `
vec3 aP; mat3 aR; float aS; vec4 aPose=vec4(.3,.4,.5,.3); // brazoI, brazoD, piernas, codo
float cap(vec3 p,vec3 a,vec3 b,float r){vec3 q=p-a,d=b-a;return length(q-d*sat(dot(q,d)/dot(d,d)))-r;}
float cap2(vec3 p,vec3 a,vec3 b,float r1,float r2){vec3 q=p-a,d=b-a;float h=sat(dot(q,d)/dot(d,d));return length(q-d*h)-mix(r1,r2,h)-.0016*sin(h*40.)*ss(0.,.15,h)*ss(1.,.85,h);}
float rbox(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float smn(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
vec2 U(vec2 a,vec2 b){return a.x<b.x?a:b;}
vec3 dirA(float a,float f){return vec3(sin(a)*cos(f),-cos(a),sin(a)*sin(f));}
// material: 1 tela 2 visor 3 metal 4 acento 5 luz
vec2 mAst(vec3 p){
 float to=rbox(p-vec3(0,.16,0),vec3(.235,.29,.155),.13);
 to=smn(to,rbox(p-vec3(0,-.17,0),vec3(.19,.13,.14),.1),.1);
 float cl=to;
 for(int k=0;k<2;k++){float s=k==0?-1.:1.;float an=k==0?aPose.x:aPose.y;
  vec3 sh=vec3(s*.27,.34,0);vec3 d=dirA(an,.5);d.x*=s;vec3 el=sh+d*.31;vec3 d2=dirA(an+aPose.w,1.);d2.x*=s;vec3 ha=el+d2*.28;
  float ar=min(cap2(p,sh,el,.108,.092),cap2(p,el,ha,.094,.078));cl=smn(cl,ar,.07);
  vec3 hh=ha+d2*.09;float gl=cap(p,ha+d2*.045,hh,.066);vec3 sd=normalize(cross(d2,vec3(.2,.3,1.)));
  gl=smn(gl,cap(p,hh+sd*.035,hh+d2*.11+sd*.05,.024),.03);gl=smn(gl,cap(p,hh,hh+d2*.125,.024),.03);gl=smn(gl,cap(p,hh-sd*.035,hh+d2*.10-sd*.05,.023),.03);
  cl=min(cl,gl);
  float ph=aPose.z*(k==0?1.:.45);vec3 hp=vec3(s*.115,-.27,0);vec3 kn=hp+vec3(s*.05,-cos(ph)*.36,sin(ph)*.36);float ph2=ph-.75*aPose.z-.15;vec3 an2=kn+vec3(s*.02,-cos(ph2)*.36,sin(ph2)*.36-.02);
  float lg=min(cap2(p,hp,kn,.135,.108),cap2(p,kn,an2,.11,.09));cl=smn(cl,lg,.07);
  vec3 q=p-an2;q.yz=R2(ph2*.6)*q.yz;cl=smn(cl,rbox(q-vec3(0,-.075,.045),vec3(.085,.07,.15),.06),.03);
 }
 vec2 r=vec2(cl,1);
 r=U(r,vec2(rbox(p-vec3(0,.2,-.25),vec3(.225,.34,.115),.06),1.5));
 r=U(r,vec2(rbox(p-vec3(0,.12,.19),vec3(.12,.085,.05),.02),3));
 r=U(r,vec2(rbox(p-vec3(-.03,.13,.243),vec3(.016,.045,.006),.004),5));
 vec3 q=p-vec3(0,.77,0);
 r=U(r,vec2(length(q*vec3(1.,.96,.98))-.268,1.6));
 r=U(r,vec2(length((q-vec3(0,-.005,.075))*vec3(1.,1.12,1.))-.228,2));
 float rim=length(vec2(length(q.xy*vec2(1.,1.1))-.205,q.z-.165))-.02;r=U(r,vec2(rim,3));
 r=U(r,vec2(length(vec2(length(q.xz)-.2,q.y+.245))-.036,3));
 vec3 e=vec3(abs(q.x)-.268,q.y-.05,q.z-.05);r=U(r,vec2(rbox(e,vec3(.028,.05,.06),.015),3));r=U(r,vec2(length(e-vec3(0,0,.06))-.021,5));
 return r;}
vec4 marchA(vec3 o,vec3 d,float px){float bnd=iSph(o,d,vec3(0,.02,0),1.32).y;if(bnd<0.)return vec4(-1,0,1e9,0);
 float t=max(iSph(o,d,vec3(0,.02,0),1.32).x,0.);float mn=1e9;for(int i=0;i<64;i++){vec2 h=mAst(o+d*t);mn=min(mn,h.x/(px*t));if(h.x<px*t*.4)return vec4(t,h.y,mn,0);t+=h.x*.92;if(t>bnd)break;}return vec4(-1,0,mn,0);}
vec3 envR(vec3 p,vec3 d); 
vec3 shadeA(vec3 p,vec3 d,float m,vec3 L,vec3 Lc,vec3 amb){
 vec2 e=vec2(1,-1)*.0016;vec3 n=normalize(e.xyy*mAst(p+e.xyy).x+e.yyx*mAst(p+e.yyx).x+e.yxy*mAst(p+e.yxy).x+e.xxx*mAst(p+e.xxx).x);
 if(m<1.3){float a=n3(p*vec3(13,24,13)),b=n3(p*vec3(13,24,13)+vec3(.35,0,0)),c=n3(p*vec3(13,24,13)+vec3(0,.35,0)),g=n3(p*vec3(13,24,13)+vec3(0,0,.35));n=normalize(n+vec3(a-b,a-c,a-g)*.32);}
 float sh=1.,t=.03;for(int i=0;i<14;i++){float h=mAst(p+L*t).x;sh=min(sh,9.*h/t);t+=clamp(h,.03,.16);if(sh<.01||t>1.4)break;}sh=sat(sh);
 float ao=sat(.35+6.*mAst(p+n*.1).x);float nl=sat(dot(n,L));vec3 hv=normalize(L-d);float fr=pow(1.-sat(dot(n,-d)),4.);
 vec3 env=envR(aP+aR*p*aS,aR*reflect(d,n));vec3 ab=vec3(.72,.70,.67);float ro=.6;
 if(m>4.5)return vec3(1.,.62,.35)*7.;
 if(m>2.5){return env*.7*ao+vec3(.16,.16,.17)*(nl*sh*Lc+amb)+Lc*sh*pow(sat(dot(n,hv)),50.)*2.;}
 if(m>1.9){vec3 g=mix(vec3(1.,.70,.34),vec3(1),fr);return env*g*1.05+g*Lc*sh*pow(sat(dot(n,hv)),380.)*14.+vec3(.012,.008,.004);}
 if(m<1.3){float y=p.y;if(abs(y-.015)<.018||abs(abs(p.x)-.34)<.018&&y>.0)ab=vec3(.78,.27,.12);ab*=.75+.35*n3(p*31.);}
 else if(m<1.55){vec3 g=abs(fract(p*vec3(5.,4.,5.))-.5);ab*=.62+.25*ss(.0,.04,min(g.x,g.y));if(p.y>.4)ab=mix(ab,vec3(.78,.27,.12),.8*step(abs(p.x),.13));}
 return ab*(Lc*nl*sh+amb*ao*(.6+.4*n.y)+textureLod(uSky,aR*n,6.).rgb*1.6*ao)+env*fr*.35*ao+Lc*sh*.12*pow(sat(dot(n,hv)),24.);}
// compone astronauta sobre col; devuelve profundidad
float drawA(vec3 ro,vec3 rd,float tm,inout vec3 col,vec3 L,vec3 Lc,vec3 amb){
 vec3 o=(ro-aP)*aR/aS,d=rd*aR;vec4 h=marchA(o,d,gPx);if(h.x<0.||h.x*aS>tm)return -1.;
 col=shadeA(o+d*h.x,d,h.y,L*aR,Lc,amb);return h.x*aS;}
`;
// ---------- Nebulosas volumétricas (se hornean en un cubemap por universo) ----------
const BAKE = COMMON.replace('uniform samplerCube uSky;','')
 .replace(/vec3 sky\(vec3 d\)\{.*?\}\n/,'\n') + `
uniform int uFace;
vec3 pal(int u,float x,float y){
 vec3 a,b,c;
 if(u==0){a=vec3(.05,.07,.16);b=vec3(.85,.33,.16);c=vec3(1.,.78,.52);}
 else if(u==1){a=vec3(.03,.10,.14);b=vec3(.10,.42,.44);c=vec3(.95,.90,.75);}
 else if(u==2){a=vec3(.01,.05,.03);b=vec3(.18,.45,.05);c=vec3(.75,1.,.35);}
 else if(u==3){a=vec3(.05,.08,.35);b=vec3(.62,.12,.50);c=vec3(.45,.75,1.);}
 else {a=vec3(.10,.02,.18);b=vec3(.05,.35,.75);c=vec3(1.,.42,.62);}
 return mix(mix(a,b,ss(.1,.62,x)),c,ss(.55,1.,y));}
void main(){vec2 p=2.*gl_FragCoord.xy/uRes-1.;vec3 d=uFace==0?vec3(1,-p.y,-p.x):uFace==1?vec3(-1,-p.y,p.x):uFace==2?vec3(p.x,1,p.y):uFace==3?vec3(p.x,-1,-p.y):uFace==4?vec3(p.x,-p.y,1):vec3(-p.x,-p.y,-1);
 d=normalize(d);float u=float(uUni);vec3 ax=normalize(vec3(.25+.1*u,1.,.35-.2*u));float band=exp(-pow(dot(d,ax)/(.30+.05*u),2.));
 vec3 c=vec3(0);float T=1.;
 vec3 w=vec3(fbm(d*2.1+u*13.,4),fbm(d*2.1+u*13.+31.,4),fbm(d*2.1+u*13.+57.,4))-.47;
 for(int i=0;i<18;i++){float r=1.+float(i)*.11;vec3 q=d*r*1.7+w*2.1+u*17.;float den=fbm(q,6);float fil=rfbm(q*1.6+w*1.5,5);
  float k=ss(.40,.80,den*.72+.42*band*(.4+den)+fil*.16-.02);float dust=ss(.50,.72,fbm(q*2.3+5.,5));
  vec3 e=pal(uUni,k,fil*k*1.5)*(k*k*1.5+.05*k)*(.35+1.7*fil*fil);
  c+=T*e*.17*(1.-.8*dust);T*=exp(-(k*.12+dust*k*.55));}
 c+=vec3(1.,.85,.7)*.012*band;float f=.15+1.25*ss(.2,.8,n3(d*1.4+u*5.));float lu=dot(c,vec3(.3,.5,.2));c=mix(vec3(lu),c,1.35)*pow(lu+.02,.75)*1.15;c=max(c,0.);
 O=vec4(c*f*.75+vec3(.0012,.0015,.0025),sat(T*1.1));}`;
if(typeof module!=='undefined')module.exports={COMMON,ASTRO,BAKE};
