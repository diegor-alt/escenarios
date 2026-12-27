uniform vec4 cu[64]; uniform vec4 up[64]; uniform vec4 gr[16]; uniform mat3 hf; uniform vec3 hp; uniform float jaw; uniform vec4 wk[20]; uniform vec4 lg[48]; uniform vec4 lb[4]; uniform float LON;
struct D{float d;float m;float s;float a;float r;};
float cap(vec3 p,vec3 a,vec3 b,float ra,float rb){vec3 u=b-a,w=p-a;float h=clamp(dot(w,u)/dot(u,u),0.,1.);return length(w-u*h)-mix(ra,rb,h);}
float eli(vec3 p,vec3 r){float k=length(p/r);return (k-1.)*k/max(length(p/(r*r)),1e-4);}
void mn(inout D q,float d,float m){if(d<q.d){q.d=d;q.m=m;}}
const float HK=1.42;
D cabeza0(vec3 p){D q=D(1e5,1.,0.,0.,1.);float bo=length(p-vec3(0,.6,-.6))-5.;if(bo>2.){q.d=bo;return q;}
 vec3 s=vec3(abs(p.x),p.yz);float d=eli(p-vec3(0,.18,-.1),vec3(1.22,1.12,1.65));
 vec3 e=p-vec3(0,.08,1.9);d=smin(d,eli(e,vec3(.80-.10*e.z,.52,1.75)),.55);d=smin(d,length(p-vec3(0,.36,3.05))-.44,.35);d=smin(d,cap(s,vec3(.52,.80,1.35),vec3(1.05,1.12,-.35),.17,.30),.28);d=smin(d,cap(s,vec3(.20,.50,3.2),vec3(.42,.48,3.32),.20,.17),.18);
 d=smin(d,cap(s,vec3(.70,-.10,2.7),vec3(1.02,-.18,.4),.16,.30),.22);
 float cr=.028*sin(p.z*13.+sin(p.x*7.)*1.2)*sst(.2,.9,p.y)*step(p.z,2.9);d-=cr;
 d=max(d,-(length(s-vec3(.27,.52,3.52))-.13));d=max(d,-(length((s-vec3(.86,.52,1.15))*vec3(1.,1.15,.8))-.30));mn(q,d,1.);
 // mandíbula
 vec3 j=p-vec3(0,-.42,-.1);j.yz=rot(-jaw)*j.yz;float dj=smin(eli(j-vec3(0,-.22,1.45),vec3(.68-.08*j.z,.30,1.62)),eli(j-vec3(0,-.10,.1),vec3(.95,.45,.8)),.3);mn(q,dj,2.);vec3 sj=vec3(abs(j.x),j.yz);
 mn(q,eli(j-vec3(0,.06,1.45),vec3(.34,.12,1.25)),7.);
 // dientes
 float z=clamp(floor((p.z-1.0)/.30)*.30+1.15,1.15,3.1);float an=.74-.11*(z-1.);mn(q,cap(s,vec3(an,-.28,z),vec3(an-.02,-.56-.32*step(2.9,z),z+.03),.075+.045*step(2.9,z),.008),4.);float zj=clamp(floor((j.z-1.0)/.30)*.30+1.15,1.15,2.7);mn(q,cap(sj,vec3(an-.16,-.02,zj),vec3(an-.15,.30+.22*step(2.6,zj),zj),.07,.008),4.);
 // cuernos
 float k=smin(cap(s,vec3(.55,1.0,-.55),vec3(.98,2.0,-1.7),.27,.19),cap(s,vec3(.98,2.0,-1.7),vec3(1.12,2.35,-3.5),.19,.03),.12);k=min(k,cap(s,vec3(.92,1.9,-1.55),vec3(1.55,2.75,-1.9),.13,.02));k-=.012*sin(length(p)*22.);mn(q,k,4.);
 mn(q,length((s-vec3(.80,.52,1.15))*vec3(1.,1.1,.85))-.25,5.);
 // melena: mechones que ondean
 float A=atan(p.x,p.y+.1);for(int c=0;c<3;c++){float n=13.-float(c)*2.,g=2.*PI/n;float i=floor(A/g+.5*float(c))+.5-.5*float(c);float aa=(i+(c==1?.0:.0))*g;aa=(floor(A/g)+.5)*g;float h=h1(floor(A/g)+float(c)*19.+7.);if(abs(aa)>2.75)continue;vec2 dr=vec2(sin(aa),cos(aa));float wv=sin(T*4.2+h*6.+float(c));vec3 b0=vec3(dr*(1.02-.08*float(c)),-.35-.55*float(c)),b1=vec3(dr*(1.75+.35*h),-1.7-.8*float(c)+.2*wv),b2=vec3(dr*(1.70+.75*h+.22*wv),-3.4-1.1*float(c)-1.2*h);float m=smin(cap(p,b0,b1,.33,.25),cap(p,b1,b2,.25,.015),.14);m+=.035*sin(A*46.+p.z*3.);mn(q,m*.8,3.);}
 for(int i=0;i<3;i++){float x=float(i-1)*.22;float wv=sin(T*4.+float(i));mn(q,cap(j,vec3(x,-.40,2.2),vec3(x*1.6+.1*wv,-1.35-.2*float(i%2),1.5),.16,.01),3.);}
 return q;}
D cabeza(vec3 w){D q=cabeza0((w-hp)*hf/HK);q.d*=HK;return q;}
D cuerpo(vec3 p){D q=D(1e5,1.,0.,0.,1.);int I=0;float H=0.,best=1e5;for(int g=0;g<16;g++){float b=length(p-gr[g].xyz)-gr[g].w;if(b>best)continue;int e=min(g*4+4,63);for(int i=g*4;i<e;i++){vec3 a=cu[i].xyz,u=cu[i+1].xyz-a,w=p-a;float h=clamp(dot(w,u)/dot(u,u),0.,1.);float d=length(w-u*h)-mix(cu[i].w,cu[i+1].w,h);if(d<best){best=d;I=i;H=h;}}}
 vec3 a=cu[I].xyz,b=cu[I+1].xyz;vec3 t=normalize(b-a);vec3 U=normalize(mix(up[I].xyz,up[I+1].xyz,H));U=normalize(U-t*dot(U,t));vec3 S=cross(t,U);vec3 w=p-mix(a,b,H);vec2 l=vec2(dot(w,S),dot(w,U));q.r=mix(cu[I].w,cu[I+1].w,H);q.s=(float(I)+H)/63.*LON;q.a=atan(l.x,l.y);q.d=best;
 if(best<1.6){float ve=sst(2.15,2.45,abs(q.a));float bel=.10*fract(q.s*1.25)*q.r;float sc=.62;vec2 v=vec2(q.s/sc,q.a*max(q.r,.35)/sc*1.15);float n=max(floor(2.*PI*max(q.r,.35)/sc*1.15*.5),3.);v.y=q.a/PI*n;v.x+=.5*mod(floor(v.y),2.);vec2 f=fract(v)-.5;float es=.13*q.r*(1.-sst(.05,.75,length(f*vec2(.85,1.)+vec2(.18,0))))+.05*(f.x+.5);q.d-=mix(es*min(q.r,1.),bel,ve)*sst(1.6,.2,best);q.m=ve>.5?2.:1.;
  float kk=q.s*.92,fk=fract(kk);float hh=(.62+.75*min(q.r,1.3))*(.55+.45*h1(floor(kk)))*sst(LON,LON-6.,q.s)*sst(1.,4.,q.s);float y=l.y-q.r*.86;float ls=fk-.30*y/max(hh,.1);float pr=hh*(1.-abs(ls*2.-1.));float sp=max(abs(l.x)-.17*(1.-y/max(hh,.1))-.015,y-pr)*.55;if(y>-.3)mn(q,sp,3.);}
 // penacho de la cola
 if(length(p-cu[63].xyz)<6.){for(int i=0;i<5;i++){float x=float(i-2);vec3 t2=normalize(cu[63].xyz-cu[60].xyz),S2=normalize(cross(t2,up[62].xyz));vec3 e=cu[62].xyz+t2*(3.4-.5*abs(x))+up[62].xyz*x*.85+S2*.4*sin(T*3.+x);mn(q,(cap(p,cu[61].xyz,e,.30,.01)+.02*sin(dot(p,t2)*9.))*.8,3.);}}
 return q;}
float patas(vec3 p,out float m){float d=1e5;m=1.;for(int k=0;k<4;k++){float b=length(p-lb[k].xyz)-lb[k].w;if(b>d||b>1.5){d=min(d,max(b,.3));continue;}float e=1e5;for(int i=0;i<2;i++)e=smin(e,cap(p,lg[k*12+i*2].xyz,lg[k*12+i*2+1].xyz,lg[k*12+i*2].w,lg[k*12+i*2+1].w),.22);for(int i=2;i<6;i++){vec4 a=lg[k*12+i*2],c=lg[k*12+i*2+1];float g=cap(p,a.xyz,c.xyz,a.w,c.w);float u=dot(p-a.xyz,normalize(c.xyz-a.xyz))/length(c.xyz-a.xyz);if(g<e&&u>.55){m=4.;}else if(g<e)m=1.;e=smin(e,g,.06);}e-=.02*sin(p.x*9.)*sin(p.y*9.)*sin(p.z*9.);d=min(d,e);}return d;}
D dm(vec3 p){D q=cuerpo(p);D c=cabeza(p);if(c.m==1.&&q.m<2.5){float d=smin(q.d,c.d,.55);if(c.d<q.d){q.m=1.;q.s=0.;q.r=1.;}q.d=d;}else if(c.d<q.d){c.s=0.;q=c;}float m;float l=patas(p,m);if(m==1.)q.d=smin(q.d,l,.35),q.m=l<q.d+.02?1.:q.m;else if(l<q.d){q.d=l;q.m=m;}
 for(int k=0;k<2;k++)for(int i=0;i<9;i++){vec4 a=wk[k*10+i],b=wk[k*10+i+1];mn(q,cap(p,a.xyz,b.xyz,a.w,b.w),6.);}return q;}
vec3 dnor(vec3 p,float e){vec2 k=vec2(1,-1);return normalize(k.xyy*dm(p+k.xyy*e).d+k.yyx*dm(p+k.yyx*e).d+k.yxy*dm(p+k.yxy*e).d+k.xxx*dm(p+k.xxx*e).d);}
// detalle fino de la piel: escamas de la cabeza, poros y mechones
float fino(vec3 p,D q){vec3 l=(p-hp)*hf/HK;float lj=length(l);if(q.m==1.){float k=q.s<.01||lj<3.6?1.:0.;if(k>0.){float an=atan(l.x,l.y+.2);vec2 u=vec2(an*2.6,l.z*2.3);u.y+=.5*mod(floor(u.x),2.);vec3 g=celda(u*1.25);return .075*sst(.0,.30,g.x)*(1.-.45*sst(1.6,3.3,l.z))+.018*n3(p*13.);}return .022*n3(p*9.);}if(q.m==3.||q.m==6.){float an=atan(l.x,l.y+.1);return lj<9.&&q.m==3.?.07*n2s(vec2(an*17.,l.z*.55))+.035*n2s(vec2(an*41.,l.z*.9)):.03*n3(p*vec3(9.,9.,9.));}if(q.m==4.)return .03*n3(p*vec3(12.));if(q.m==2.)return .02*n3(p*11.);return 0.;}
vec3 pieln(vec3 p,vec3 n,D q,float t){float e=max(.012,.0012*t);float a=fino(p,q);vec3 g=vec3(fino(p+vec3(e,0,0),q),fino(p+vec3(0,e,0),q),fino(p+vec3(0,0,e),q))-a;g/=e;g-=n*dot(n,g);return normalize(n-g*1.15*exp(-t*.012));}
float dmar(vec3 r,vec3 rd,float mx,out D q){float t0=1e5,t1=0.;for(int g=0;g<16;g++){vec3 w=gr[g].xyz-r;float b=dot(w,rd),R0=gr[g].w+(g<2?8.2:g>14?4.5:3.2);float h=R0*R0-dot(w,w)+b*b;if(h>0.){h=sqrt(h);if(b+h>0.){t0=min(t0,max(b-h,0.));t1=max(t1,b+h);}}}q=D(1e5,0.,0.,0.,1.);if(t0>t1||t0>mx)return -1.;float t=t0;t1=min(t1,mx);for(int i=0;i<130;i++){q=dm(r+rd*t);if(q.d<.0011*t)return t;t+=q.d*.72;if(t>t1)return -1.;}return q.d<.02*t?t:-1.;}
float dsom(vec3 p,vec3 l){float r=1.,t=.25;for(int i=0;i<18;i++){float d=dm(p+l*t).d;r=min(r,9.*d/t);if(r<.01)break;t+=clamp(d,.12,1.6);if(t>16.)break;}return clamp(r,0.,1.);}
float dao(vec3 p,vec3 n){float a=0.,k=1.;for(int i=1;i<5;i++){float h=.13*float(i*i)*.55;a+=(h-dm(p+n*h).d)*k;k*=.62;}return clamp(1.-1.25*a,0.,1.);}
