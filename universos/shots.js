const NOENV=`vec3 envR(vec3 p,vec3 d){return textureLod(uSky,d,1.).rgb*1.3+suncol*pow(sat(dot(d,Ls)),300.)*6.;}`;
const PL=`
vec3 suncol=vec3(1.,.93,.84)*3.;vec3 Ls=vec3(0,0,1);
vec3 bump(vec3 n,float h0,float hx,float hy,vec3 tx,vec3 ty,float e,float k){return normalize(n-k*((hx-h0)*tx+(hy-h0)*ty)/e);}
void tang(vec3 n,out vec3 a,out vec3 b){a=normalize(cross(n,abs(n.y)<.9?vec3(0,1,0):vec3(1,0,0)));b=cross(n,a);}
`;
const S={};
// 1 — HAIKU: amanecer orbital. Tres lunas de 5-7-5.
S.haiku={uni:0,ast:1,src:NOENV+`
float hh(vec3 p){float d=fbm(p*3.,5);float w=sin(p.x*55.+p.y*40.+d*30.+6.*n3(p*9.));return d*.8+.035*w*ss(.45,.6,d)+.10*rfbm(p*13.,5);}
void main(){float k=uT/uDur;float R=30.;Ls=normalize(vec3(.34,mix(-.345,-.185,ease(k)),-1.));
 vec3 ro=vec3(mix(-.5,.4,k),mix(30.95,31.2,k),2.-k*1.6)+shake(.03);vec3 ta=ro+vec3(.10+.08*k,mix(-.27,-.12,k),-1.);vec3 rd;camera(ro,ta,.10-.16*k,1.55,rd);
 vec3 col=sky(rd)*.8+sun(rd,Ls,vec3(1.,.9,.75),.022);float jt=jitter();float tm=1e6;
 for(int i=0;i<3;i++){float f=float(i);vec3 c=ro+normalize(vec3(-.62+.17*f,.14+.055*f,-1.))*(60.);float r=i==1?1.35:.85;float cv=cov(ro,rd,c,r);if(cv>0.){vec3 n=normalize(ro+rd*max(iSph(ro,rd,c,r).x,55.)-c);float b=fbm(n*4.+f*9.,5);n=normalize(n+(b-.5)*.8);col=mix(col,vec3(.8,.72,.65)*suncol*(.4+b)*sat(dot(n,normalize(vec3(.75,-.1,-.35))))*.5+.002,cv);}}
 vec2 h=iSph(ro,rd,vec3(0),R);if(h.x>0.){tm=h.x;vec3 p=ro+rd*h.x,n=p/R;vec3 q=rotX(uT*.006)*n*13.;vec3 a,b;tang(n,a,b);float e=.0025;mat3 X=rotX(uT*.006);
  float h0=hh(q),h1=hh(q+X*a*e*4.),h2=hh(q+X*b*e*4.);vec3 bn=bump(n,h0,h1,h2,a,b,e*4.,.6);
  float nl=sat(dot(bn,Ls)+.02)*ss(-.05,.1,dot(n,Ls));vec3 al=mix(vec3(.46,.29,.20),vec3(.92,.80,.66),ss(.35,.62,h0));
  float cl=ss(.52,.78,fbm(q*vec3(2.,5.,2.)+fbm(q*3.,3)*2.,6));al=mix(al,vec3(1),cl*.7);
  float sp=pow(sat(dot(reflect(rd,normalize(mix(n,bn,.25))),Ls)),40.)*(1.-cl);col=al*suncol*nl*vec3(1.,.62,.38)+sp*vec3(1.,.55,.25)*2.*ss(.50,.40,h0);}
 vec3 at=atmo(ro,rd,tm,vec3(0),R,.13,Ls,vec3(.35,.85,2.1),1.5,jt);col=col*gTr+at*2.3;
 aS=.42;aP=ro+vec3(mix(-.55,-.30,k),mix(-.50,-.34,k),-2.7);aR=rotY(2.5+.5*k)*rotX(.35)*rotZ(.25-.3*k);aPose=vec4(1.0+.1*sin(uT),.75,.55,.45);
 drawA(ro,rd,tm,col,Ls,vec3(1.,.72,.45)*4.*ss(.1,.6,k),vec3(.025,.035,.06));
 O=vec4(max(col,0.),1);}`};
// 2 — SONNET: catorce anillos, uno por verso.
S.sonnet={uni:0,ast:1,src:NOENV+`
vec4 ring(float r){float x=(r-7.4)/.62;float i=floor(x);if(i<0.||i>13.)return vec4(0);float f=fract(x);float w=.70+.22*h31(vec3(i,3.,1.));float e=gPx*30.;
 float m=ss(0.,.05,f)*ss(w,w-.05,f);float g=.55+.45*n3(vec3(r*26.,i,0.))*(.6+.8*n3(vec3(r*90.,1.,i)));vec3 c=mix(vec3(.95,.70,.50),vec3(.55,.70,.80),h31(vec3(i,8.,2.)));if(i==7.||i==13.)c=vec3(1.,.42,.22);return vec4(c*g,m*(.35+.55*g));}
void main(){float k=uT/uDur;float e=ease(k);float R=6.;Ls=normalize(vec3(-.75,.30,-.52));
 vec3 ro=vec3(mix(-11.5,-7.4,k),mix(.42,2.7,e*e),mix(9.5,7.6,k))+shake(.03);vec3 ta=mix(vec3(-1.,.8,0.),vec3(3.,-.2,-3.),k);vec3 rd;camera(ro,ta,mix(.30,-.18,e),1.35,rd);
 vec3 col=sky(rd)+sun(rd,Ls,vec3(1.,.85,.7),.018);float jt=jitter();float tm=1e6;vec3 C=vec3(0);
 float cv=cov(ro,rd,C,R);if(cv>0.){vec2 h=iSph(ro,rd,C,R);float t=h.x>0.?h.x:-dot(ro,rd);tm=t;vec3 p=ro+rd*t,n=normalize(p);vec3 q=rotY(uT*.03)*n;
  float w=fbm(q*vec3(3.,7.,3.),5);vec3 w2=vec3(fbm(q*vec3(4.,16.,4.)+w*3.,6),fbm(q*vec3(5.,20.,5.)+9.+w*2.,5),0.);
  float b=q.y*9.+w*1.5+w2.x*1.7;float s=.5+.5*sin(b);float s2=.5+.5*sin(b*2.7+w2.y*4.);
  vec3 al=mix(vec3(.86,.50,.32),vec3(.92,.76,.58),s);al=mix(al,vec3(.45,.55,.62),.55*ss(.55,1.,s2));al=mix(al,vec3(.75,.30,.17),.6*ss(.75,1.,.5+.5*sin(b*.9+2.)));al*=al*(.45+1.1*w2.x);
  float nl=sat(dot(n,Ls)*1.1+.04);float sh=1.;float ty=-p.y/Ls.y;if(ty>0.){vec3 z=p+Ls*ty;sh=1.-.85*ring(length(z.xz)).a;}
  vec3 sc=al*suncol*nl*sh;sc+=vec3(.9,.55,.35)*pow(1.-sat(dot(n,-rd)),3.)*sat(dot(n,Ls)+.25)*1.2;col=mix(col,sc+.002,cv);}
 vec3 at=atmo(ro,rd,cv>.5?tm:1e6,C,R,.07,Ls,vec3(1.2,.85,.6),.8,jt);col=col*gTr+at*.9;
 float tr=-ro.y/rd.y;if(tr>0.&&tr<tm){vec3 p=ro+rd*tr;float r=length(p.xz);vec4 g=ring(r);if(g.a>0.){
   vec2 s=iSph(p,Ls,C,R);float sh=s.x>0.?0.:1.;float edge=length(cross(p,Ls))-R;if(dot(p,Ls)<0.)sh=ss(-.05,.25,edge);
   float nr=ss(9.,1.,tr);float gr=1.;if(nr>0.){float an=atan(p.z,p.x)+uT*.02;vec3 cc=vec3(r*42.,an*330.,1.);float v=n3(cc)*.34+n3(cc*2.7)*.30+n3(cc*6.3)*.26+n3(cc*13.)*.2;gr=mix(1.,.55+ss(.30,.85,v)*.85,nr);}
   float fw=pow(sat(dot(rd,Ls)),6.);vec3 rc=g.rgb*suncol*(.20+1.1*fw)*sh*gr;col=mix(col,rc,sat(g.a*mix(1.,.55+.4*gr,nr)));}}
 // polvo de hielo en primer plano
 for(int i=0;i<4;i++){float pl=1.2+float(i)*1.3;float tt=pl;vec3 p=ro+rd*tt;vec3 q=p*3.2;vec3 id=floor(q);vec3 r=h33(id);float d=length(cross(rd,(id+.2+.6*r)/3.2-ro));float a=exp(-abs(p.y)*1.3)*step(.72,r.x);col+=a*suncol*.16*ss(.014*r.y+.002,.0,d);}
 aS=.46;aP=ro+normalize(ta-ro)*4.2+vec3(mix(-.9,.6,k),mix(-.12,-.28,k),mix(.9,.0,k));aR=rotY(2.2-1.2*k)*rotX(1.0-.5*k)*rotZ(-.4+.5*k);aPose=vec4(1.5,1.35,.5,.12);
 drawA(ro,rd,1e6,col,Ls,suncol*1.1,vec3(.10,.07,.05));
 O=vec4(max(col,0.),1);}`};
// 3 — OPUS se aparta y detrás aparece FABLE
S.opus={uni:0,ast:1,src:NOENV+`
float ho(vec3 p){vec3 w=vec3(fbm(p*1.3+2.,4),fbm(p*1.3+17.,4),fbm(p*1.3+41.,4))-.47;p=RM*(p+w*1.5);float a=0.,m=.5;vec3 z=p*1.6;for(int i=0;i<6;i++){float n=1.-abs(2.*n3(z)-1.);a+=m*n*n;z=RM*z*2.07+3.7;m*=.52;}return a*.70+.55*fbm(p*.9+4.,4);}
float ink(vec3 q){vec3 w=vec3(fbm(q*1.6+uT*.015,4),fbm(q*1.6+11.,4),fbm(q*1.6+23.,4));return fbm(q*2.+w*4.2,7);}
void main(){float k=uT/uDur;float e=ease(k);float R=6.;Ls=normalize(vec3(.80,.34,-.22));
 vec3 ro=mix(vec3(-4.2,1.6,8.4),vec3(9.4,1.7,2.4),e)+vec3(.45,.05,.89)*2.3*sin(PI*e)+shake(.03);vec3 ta=mix(vec3(-1.6,2.2,0.),vec3(20.,1.9,-18.),ease(k*1.12));vec3 rd;camera(ro,ta,mix(-.32,.12,e),1.45,rd);
 vec3 col=sky(rd)+sun(rd,Ls,vec3(1.,.82,.62),.02);float jt=jitter();float tm=1e6;
 vec3 F=vec3(25.,1.0,-22.);float RF=11.5;float cv=cov(ro,rd,F,RF);vec3 LF=normalize(vec3(-.75,.45,.02));
 if(cv>0.){float t=iSph(ro,rd,F,RF).x;if(t<0.)t=dot(F-ro,rd);vec3 n=normalize(ro+rd*t-F);vec3 q=rotY(uT*.03)*n;float i=ink(q);float li=1.-abs(2.*fract(i*7.)-1.);
  vec3 c=mix(vec3(.015,.02,.09),vec3(.08,.28,.55),ss(.35,.62,i));c=mix(c,vec3(.75,.35,.62),ss(.56,.75,i));float nl=sat(dot(n,LF)+.05);
  vec3 s=c*nl*1.5;s+=vec3(1.,.62,.22)*pow(li,9.)*ss(.42,.62,i)*(1.3-.6*nl)*1.6;s+=vec3(.15,.9,1.)*ss(.63,.78,fbm(q*9.+i*5.,5))*.7*(1.-nl);
  s+=vec3(.25,.45,1.)*pow(1.-sat(dot(n,-rd)),3.)*.7*(.15+nl);col=mix(col,s,cv);tm=mix(tm,t,step(.5,cv));}
 vec3 at=atmo(ro,rd,cv>.5?tm:1e6,F,RF,.20,LF,vec3(.35,.7,1.9),.8,jt);col=col*gTr+at*1.1;
 // aurora de Fable: cintas de tinta de oro
 {vec3 o=ro-F;for(int i=0;i<3;i++){float a=.35+.5*float(i);vec3 nn=normalize(vec3(sin(a)*.6,1.,cos(a*2.)*.5));float t=-dot(o,nn)/dot(rd,nn);if(t>0.&&t<(cv>.5?tm:1e6)){vec3 p=o+rd*t;float r=length(p);float an=atan(p.z,p.x);float w=n3(vec3(an*3.,float(i)*4.,uT*.3))+.4*n3(vec3(an*9.,2.,uT*.5));float d=abs(r-RF*(1.18+.13*float(i))-w*1.1);col+=vec3(1.,.55,.22)*(.018/(d+.03)+.12*exp(-d*3.))*(.3+w)*.8;}}}
 cv=cov(ro,rd,vec3(0),R);if(cv>0.){float t=iSph(ro,rd,vec3(0),R).x;if(t<0.)t=-dot(ro,rd);tm=mix(tm,t,step(.5,cv));vec3 p=ro+rd*t,n=normalize(p),q=n*2.2;vec3 a,b;tang(n,a,b);float ee=.0025;
  float h0=ho(q),h1=ho(q+a*ee),h2=ho(q+b*ee);vec3 bn=bump(n,h0,h1,h2,a,b,ee,.22);float nl=sat(dot(bn,Ls))*ss(-.08,.15,dot(n,Ls));
  vec3 al=mix(vec3(.10,.055,.04),vec3(.62,.38,.24),ss(.35,.95,h0));al=mix(al,vec3(.95,.82,.66),ss(.85,1.15,h0));
  float cr=ss(.038,.0,abs(fbm(q*1.7+fbm(q*2.3,4)*1.2+9.,6)-.47))*ss(.80,.45,h0);float hot=n3(q*3.+uT*.12)*.7+.5*n3(q*11.-uT*.2);
  al*=.35+al*1.1;vec3 s=al*suncol*nl*1.25+al*vec3(.10,.10,.14)*.7;s+=vec3(1.,.24,.045)*cr*(.5+4.5*pow(hot,2.2))*(1.-.6*nl)+vec3(1.,.7,.3)*pow(cr,3.)*hot*2.;
  
  col=mix(col,s,cv);}
 at=atmo(ro,rd,cv>.5?tm:1e6,vec3(0),R,.075,Ls,vec3(1.6,.75,.42),1.1,jt);col=col*gTr+at*.85;
 aS=.52;vec3 fw=normalize(ta-ro);vec3 rt=normalize(cross(fw,vec3(0,1,0)));aP=ro+fw*4.4+rt*mix(-1.6,-.95,e)+vec3(0,mix(-.6,-.35,k),0);aR=rotY(atan(fw.x,fw.z)-.35+.3*k)*rotX(.45-.3*k)*rotZ(.35-.4*k);aPose=vec4(.9,.7+1.1*ease(k*1.6-.6),.45,.35-.25*k);
 drawA(ro,rd,1e6,col,Ls,suncol*1.2,vec3(.08,.05,.045));
 O=vec4(max(col,0.),1);}`};
// 4 — LUNA y TERRA
S.luna={uni:1,ast:1,src:NOENV+`
float cr(vec2 p,float s){vec2 q=p*s,i=floor(q);float h=0.;for(int y=0;y<2;y++)for(int x=0;x<2;x++){vec2 g=i+vec2(x,y)-step(fract(q),vec2(.5));vec3 r=h33(vec3(g,s));if(r.z<.35)continue;float R=.16+.30*r.x*r.x;float d=length(q-g-.5-.3*(r.xy-.5))/R;float b=ss(1.05,.0,d);h+=R*((d<1.?(d*d-1.)*.55:0.)+.30*exp(-pow((d-1.)*4.,2.)));}return h/s;}
float hm(vec2 p,int o){float h=1.1*fbm(vec3(p*.45,1.),4)+cr(p+3.,.32)*1.2+cr(p,.8);if(o>0)h+=cr(p+7.,2.1)+.05*fbm(vec3(p*5.,3.),4);if(o>1)h+=cr(p,5.7)+cr(p+2.,14.)+.018*fbm(vec3(p*26.,3.),4);return h*.62;}
void main(){float k=uT/uDur;Ls=normalize(vec3(-.80,.62,-.34));vec3 ro=vec3(1.5+.5*k,1.75+.5*ease(k),-uT*2.0);ro+=shake(.05);vec3 ta=ro+vec3(.12-.2*k,mix(-.02,.11,ease(k)),-1.);vec3 rd;camera(ro,ta,mix(.16,-.10,k),1.45,rd);
 vec3 col=sky(rd)+sun(rd,Ls,vec3(1.,.95,.88),.02);float jt=jitter();
 vec3 C=vec3(26.,mix(0.,17.,ease(k*1.1)),-88.)+vec3(ro.x,0,ro.z);float R=27.;float cv=cov(ro,rd,C,R);float tm=1e6;
 if(cv>0.){float t=iSph(ro,rd,C,R).x;if(t<0.)t=dot(C-ro,rd);vec3 n=normalize(ro+rd*t-C);vec3 q=rotY(uT*.02+.6)*rotX(.3)*n;float c=fbm(q*1.7+2.,8);float land=ss(.485,.505,c);
  vec3 al=mix(vec3(.012,.05,.13)+vec3(.0,.09,.12)*ss(.40,.49,c),mix(vec3(.10,.17,.06),vec3(.50,.36,.21),ss(.3,.7,fbm(q*4.,5))),land);al=mix(al,vec3(.85),ss(.78,.9,abs(q.y)+.2*c));
  vec3 w=vec3(fbm(q*2.5,4),fbm(q*2.5+8.,4),0.);float cl=ss(.47,.72,fbm(q*vec3(3.,4.5,3.)+w*3.2+uT*.01,7));al=mix(al,vec3(1.),cl);
  float nl=dot(n,Ls);vec3 s=al*suncol*sat(nl+.02)*1.1;s+=(1.-land)*(1.-cl)*pow(sat(dot(reflect(rd,n),Ls)),30.)*suncol*.8;
  float ci=ss(.55,.8,n3(q*120.)*.6+n3(q*61.)*.5)*ss(.42,.62,fbm(q*9.,5))*land;s+=vec3(1.,.62,.25)*ci*2.6*ss(.08,-.12,nl)*(1.-cl);col=mix(col,s,cv);tm=mix(tm,t,step(.5,cv));}
 vec3 at=atmo(ro,rd,tm,C,R,.32,Ls,vec3(.18,.42,1.),.6,jt);col=col*gTr+at*1.5;
 // suelo lunar
 float t=0.,hit=-1.;if(rd.y<.2){t=.2;for(int i=0;i<70;i++){vec3 p=ro+rd*t;float g=p.y+t*t*.0028-hm(p.xz,0)-.0;if(g<.002*t){hit=t;break;}t+=max(g*.55,.006*t);if(t>60.)break;}}
 if(hit>0.){vec3 p=ro+rd*hit;float e=max(.004,gPx*hit);float h0=hm(p.xz,2),h1=hm(p.xz+vec2(e,0),2),h2=hm(p.xz+vec2(0,e),2);vec3 n=normalize(vec3((h0-h1)/e,1.,(h0-h2)/e));
  float sh=1.,s=.08;for(int i=0;i<16;i++){vec3 z=p+vec3(0,.02,0)+Ls*s;float g=z.y+hit*hit*.0028-hm(z.xz,0);sh=min(sh,.5+7.*g/s);s*=1.36;}sh=ss(0.,.9,sat(sh));
  float al=.20+.12*n3(vec3(p.xz*3.,1.));vec3 g=al*(suncol*1.7*sat(dot(n,Ls))*sh+vec3(.10,.19,.27)*sat(.35+.65*n.y)*.9);col=g;tm=hit;}
 aS=.42;aP=ro+vec3(mix(-1.25,-.45,k),mix(-.42,-.12,k)+.06*sin(uT),-4.);aR=rotY(2.75+.25*k)*rotX(.55-.2*k)*rotZ(.2*sin(uT*.6));aPose=vec4(.8,.95,.7,.5);
 drawA(ro,rd,tm,col,Ls,suncol*1.3,vec3(.03,.06,.09));
 O=vec4(max(col,0.),1);}`};
// 5 — SOL eclipsado → ASTRA
S.astra={uni:1,ast:1,src:`vec3 envR(vec3 p,vec3 d){return textureLod(uSky,d,1.).rgb*2.+vec3(1.,.6,.3)*pow(sat(dot(d,vec3(0,0,-1))),30.);}
void main(){float k=uT/uDur;float tt=uT;Ls=vec3(0,0,-1);vec3 ro=vec3(0,0,mix(6.,0.,k))+shake(.05);vec3 ta=ro+vec3(0,0,-1);vec3 rd;camera(ro,ta,.25*k,mix(1.9,1.35,ease(k)),rd);
 float burst=ss(3.0,3.5,tt),bx=max(tt-3.0,0.);
 vec3 col=sky(rd)*(1.-.4*burst);vec2 u=rd.xy/-rd.z;float r=length(u),a=atan(u.y,u.x);float R=.44;
 // corona: filamentos magnéticos
 float ex=max(r-R,0.);vec2 dir=u/max(r,1e-4);float f=0.;for(int i=0;i<3;i++){float s=float(i);f+=pow(rfbm(vec3(dir*(3.+s*3.5),ex*(1.3+s)-tt*.10+s*9.),5),1.6)*(1.-.22*s);}
 float en=mix(1.,1.7,burst*exp(-bx*.55));vec3 cc=mix(vec3(1.,.50,.18),vec3(.75,.95,1.),ss(.02,.5,ex));
 float cor=exp(-ex*5.6/(1.+burst*.9))*(.05+1.5*f*f)*1.1+exp(-ex*40.)*1.5;col+=cc*cor*en*step(R*.98,r);
 col+=vec3(1.,.25,.12)*exp(-ex*60.)*ss(.45,.9,n3(vec3(dir*7.,tt*.3)))*6.*step(R,r);
 // ASTRA: estallido en estrellas filamento
 if(burst>0.){for(int l=0;l<5;l++){float s=float(l);float n=26.+s*17.;float aa=(a+PI)/(2.*PI)*n+s*.37;float id=floor(aa);vec3 h=h33(vec3(id,s,4.));float sp=(.25+1.5*h.x)*(1.-exp(-bx*.9))*1.25;float rr=R+sp;float ar=(fract(aa)-.5-.5*(h.y-.5))*2.*PI/n*r;
   float hd=exp(-(ar*ar+(r-rr)*(r-rr))*9000./(1.+h.z*5.));float tail=exp(-abs(ar)*(260.-90.*h.z))*ss(R,rr,r)*step(r,rr)*pow(sat((r-R)/sp),1.6);
   vec3 c=mix(vec3(1.,.68,.35),vec3(.45,.9,1.),h.y);col+=c*(hd*9.+tail*.55)*burst;}
   float sh=abs(r-R-bx*.62);col+=vec3(.55,.9,1.)*exp(-sh*26.)*(.2+f)*.7*exp(-bx*.8);col+=vec3(1.,.95,.85)*exp(-bx*5.)*2.2*exp(-ex*3.);}
 // Terra en silueta: borde de atmósfera encendido
 float d=(r-R)/(gPx*1.2);float cv=sat(.5-d);vec3 n=vec3(u/R,sqrt(max(1.-r*r/(R*R),0.)));vec3 tb=vec3(.004,.007,.012)+vec3(1.,.6,.25)*ss(.55,.8,n3(n*110.)*.6+n3(n*57.)*.5)*ss(.42,.6,fbm(n*6.+3.,5))*1.6*ss(.5,.56,fbm(n*1.6+4.,6))*.8;
 tb+=vec3(.25,.55,1.)*pow(sat(r/R),22.)*.9+vec3(1.,.5,.2)*pow(sat(r/R),90.)*2.;col=mix(col,tb,cv);
 // anillo de diamante
 vec2 dp=vec2(cos(.9),sin(.9))*R;float dm=ss(1.6,.2,abs(tt-2.6));float dd=length(u-dp);col+=vec3(1.,.95,.9)*dm*(.004/(dd*dd+.0006)+.02/(dd+.02));
 suncol=vec3(1.,.75,.5)*3.;aS=.40;aP=ro+vec3(.0,mix(-.75,-.12,ease(k*1.2)),-mix(3.4,4.6,k));aR=rotY(PI)*rotX(-.12)*rotZ(.12*sin(tt*.5));aPose=vec4(.7+.8*burst,.65+.8*burst,.35,.25);
 float pre=0.;drawA(ro,rd,1e6,col,normalize(vec3(.35,.7,-.75)),suncol*(.7+2.*burst*exp(-bx*.5)),vec3(.02,.03,.04));
 O=vec4(max(col,0.),1);}`};
// 6 — NVIDIA: dentro del silicio
S.nvidia={uni:2,ast:1,src:NOENV+`
float bh(vec2 c){vec3 r=h33(vec3(c,5.));float w=ss(1.2,5.,abs(c.x+.5));vec3 b=h33(vec3(floor(c/4.),8.));return .15+w*(1.2+3.6*b.x*b.x+1.5*r.x*r.x)+.35*r.y*(1.-w);}
void main(){float k=uT/uDur;Ls=vec3(0,0,-1);suncol=vec3(.6,1.,.3)*2.;
 float z=-uT*9.-3.*uT*k;vec3 ro=vec3(.9*sin(uT*.55),mix(-1.5,.2,ease(k*1.4)),z)+shake(.10);vec3 ta=ro+vec3(.35*cos(uT*.55),.10*sin(uT*.7),-1.6);float roll=mix(-.15,PI*1.0+.1,ease((uT-2.8)/3.4));vec3 rd;camera(ro,ta,roll,1.15,rd);
 float H=6.;vec3 core=ro+vec3(0,0,-120.);vec3 col=sky(rd)*.4;
 // núcleo
 {vec3 cc=ro+vec3(0,0.,-90.);float a=length(cross(rd,normalize(cc-ro)));float w=fbm(vec3(rd.xy*34.,uT*.7),4);float cv=ss(.093,.089,a);vec3 s=mix(vec3(.12,.3,.03),vec3(.8,1.,.45),pow(w,2.)*2.4)*1.3;vec2 g=abs(fract(rd.xy*70.)-.5);s*=.35+ss(.03,.12,min(g.x,g.y));col=mix(col,s,cv);col+=vec3(.45,.9,.14)*(.008/(a+.02)+.12*exp(-a*7.));}
 // DDA suelo+techo simétricos
 float tH=1e6;vec3 nn=vec3(0);vec2 cid=vec2(0);float side=0.;
 {vec2 rp=ro.xz,rdx=rd.xz;vec2 c=floor(rp);vec2 inv=1./(abs(rdx)+1e-6);vec2 stp=sign(rdx);vec2 sd=(stp*(c-rp)+stp*.5+.5)*inv;float t=0.;vec2 lm=vec2(0);
  for(int i=0;i<90;i++){float h=bh(c);float tn=min(sd.x,sd.y);float y0=ro.y+rd.y*t;float lim=H-h;
   vec2 mc=c+.5;vec2 hb=vec2(.44);vec2 t1=(mc-hb*sign(rdx)-rp)/(rdx+1e-6*stp),t2=(mc+hb*sign(rdx)-rp)/(rdx+1e-6*stp);float ta1=max(t1.x,t1.y),tb1=min(t2.x,t2.y);
   if(ta1<tb1&&tb1>0.){float te=max(ta1,0.);float y=ro.y+rd.y*te;if(abs(y)>lim){tH=te;nn=t1.x>t1.y?vec3(-stp.x,0,0):vec3(0,0,-stp.y);cid=c;side=1.;break;}
    float ty=(sign(rd.y)*lim-ro.y)/rd.y;if(ty>te&&ty<tb1){tH=ty;nn=vec3(0,-sign(rd.y),0);cid=c;side=0.;break;}}
   float tf=(sign(rd.y)*H-ro.y)/rd.y;if(tf>0.&&tf<tn){tH=tf;nn=vec3(0,-sign(rd.y),0);cid=c;side=2.;break;}
   if(sd.x<sd.y){sd.x+=inv.x;c.x+=stp.x;}else{sd.y+=inv.y;c.y+=stp.y;}t=tn;if(t>110.)break;}}
 if(tH<1e5){vec3 p=ro+rd*tH;vec3 r=h33(vec3(cid,sign(p.y)+3.));vec2 q=side==1.?vec2(nn.x!=0.?p.z:p.x,p.y):p.xz;float lod=ss(45.,8.,tH);
  // relieve de circuito
  vec2 g=q*vec2(9.,side==1.?5.:9.);vec2 gi=floor(g),gf=fract(g);float b=h31(vec3(gi,r.x*9.));float ln=b>.5?abs(gf.x-.5):abs(gf.y-.5);float e=.04+gPx*tH*9.;float tr=ss(.09+e,.09,ln)*step(.35,h31(vec3(gi+3.,2.)));
  vec3 base=mix(vec3(.035,.042,.04),vec3(.13,.12,.10),r.z)*(.7+.5*n3(p*7.));vec3 rf=reflect(rd,nn);float to=pow(sat(-rf.z),6.);float fr=.08+.6*pow(1.-sat(dot(-rd,nn)),4.);
  float dc=length(vec2(p.x,p.y));vec3 s=base*(vec3(.35,.8,.12)*sat(dot(nn,vec3(0,0,1))*.6+.35)*.55+vec3(1.,.9,.75)*.20*sat(-nn.y*sign(p.y)+.2));s+=vec3(.55,1.,.22)*to*fr*3.;
  float ps=pow(.5+.5*sin(p.z*.55+uT*9.+r.x*6.),16.);float pw=(.05+2.2*ps)*lod;s+=mix(vec3(.42,1.,.10),vec3(1.,.72,.30),step(.72,r.y))*tr*pw*.8;
  float ed=side==1.?abs(abs(p.y)-(H-bh(cid))):1.;s+=vec3(.6,1.,.3)*ss(.03+gPx*tH,.0,ed)*(.25+3.*ps);
  if(side!=1.&&r.y>.8){vec2 w=abs(p.xz-cid-.5);float bx=max(w.x,w.y);s+=vec3(1.,.70,.28)*ss(.28,.26,bx)*.35*(1.+2.*ps);}
  if(side==1.&&r.y>.55){vec2 w=vec2(q.x*8.,p.y*7.);vec2 wi=floor(w),wf=abs(fract(w)-.5);s+=mix(vec3(.6,1.,.3),vec3(1.,.8,.45),r.x)*step(.80,h31(vec3(wi,r.x*7.)))*ss(.42,.3,max(wf.x,wf.y))*lod*ss(1.5,7.,tH)*.8;}
  float fg=1.-exp(-tH*.034);col=mix(s,vec3(.018,.040,.014)+vec3(.45,.8,.15)*.35*pow(sat(-rd.z),20.),fg);}
 // buses de luz que adelantan a cámara
 for(int i=0;i<9;i++){float f=float(i);vec3 r=h33(vec3(f,1.,7.));vec2 xy=vec2((r.x-.5)*4.5,(r.y-.5)*6.);vec2 o=xy-ro.xy;float t=dot(o,rd.xy)/max(dot(rd.xy,rd.xy),1e-5);if(t>0.&&t<tH){vec3 p=ro+rd*t;float d=length(p.xy-xy);float ph=fract(p.z*.018+uT*(.7+r.z)+r.x);float g=pow(ph,14.);col+=mix(vec3(.4,1.,.12),vec3(1.,.85,.5),step(.7,r.z))*g*(.012/(d+.012+gPx*t))*2.2;}}
 aS=.46;vec3 fw=normalize(ta-ro);aP=ro+fw*2.7+rotZ(-roll)*vec3(.42*sin(uT*.8),-.38+.08*sin(uT*1.1),0.);aR=rotZ(-roll*.85)*rotY(PI+.25*sin(uT*.8))*rotX(-1.15);aR=rotZ(-roll)*rotY(PI+.3*sin(uT*.8))*rotX(1.12);aPose=vec4(.42,.42,.18,.05);
 drawA(ro,rd,tH,col,normalize(vec3(.3,.5,-.8)),vec3(.75,1.,.5)*3.4,vec3(.16,.19,.14));
 O=vec4(max(col,0.),1);}`};
// 7 — GEMINI: mundos gemelos, astronautas gemelos
S.gemini={uni:3,ast:1,src:NOENV+`
vec3 gas(vec3 q,int w){float a=fbm(q*vec3(2.5,6.,2.5)+uT*.02,5);float c=fbm(q*vec3(4.,13.,4.)+a*4.,7);float b=q.y*(w==0?7.:11.)+a*2.+c*2.2;float s=.5+.5*sin(b),s2=.5+.5*sin(b*2.3+c*5.);
 return w==0?mix(mix(vec3(.10,.22,.55),vec3(.62,.82,1.),s),vec3(.95,.97,1.),.6*s2*c*1.6):mix(mix(vec3(.45,.04,.22),vec3(1.,.38,.16),s),vec3(1.,.75,.55),.7*s2*c*1.7);}
void main(){float k=uT/uDur;float e=ease(k);Ls=normalize(vec3(0.,.25,.95));vec3 ro=vec3(mix(3.2,0.,e),mix(3.4,.15,e),mix(17.,3.3,e))+shake(.03);vec3 rd;camera(ro,vec3(0,mix(.5,.02,e),0),mix(.45,0.,e),mix(1.5,1.85,e),rd);
 vec3 col=sky(rd);float jt=jitter();float tm=1e6;
 for(int w=0;w<2;w++){vec3 C=vec3(w==0?-6.2:6.2,0,-3.);float R=4.6;vec3 L=normalize(vec3(w==0?.85:-.85,.25,.35));float cv=cov(ro,rd,C,R);float t=1e6;if(cv>0.){t=iSph(ro,rd,C,R).x;if(t<0.)t=dot(C-ro,rd);vec3 n=normalize(ro+rd*t-C);vec3 q=n;if(w==1)q.x=-q.x;q=rotY(uT*.06)*q;vec3 al=gas(q,w);
   float nl=sat(dot(n,L)+.03);vec3 s=al*al*al*nl*(w==0?1.7:2.3);s+=al*(w==0?vec3(.2,.4,1.):vec3(1.,.25,.4))*pow(1.-sat(dot(n,-rd)),3.)*(.1+.8*nl);col=mix(col,s,cv);if(cv>.5)tm=min(tm,t);}
  vec3 at=atmo(ro,rd,cv>.5?t:1e6,C,R,.09,L,w==0?vec3(.35,.7,1.6):vec3(1.6,.5,.6),.9,jt);col=col*gTr+at*1.0;}
 // puente de plasma en forma de infinito
 {vec2 b=iSph(ro,rd,vec3(0,0,-3.),5.);b.x=max(b.x,0.);b.y=min(b.y,tm);if(b.y>b.x){float st=(b.y-b.x)/26.;for(int i=0;i<26;i++){vec3 p=ro+rd*(b.x+st*(float(i)+jt))-vec3(0,0,-3.);float x=p.x;float wd=.16+.085*x*x;float tw=x*1.5+uT*1.3;vec2 q=p.yz;q=R2(tw)*q;float d1=length(q-vec2(wd*.9,0)),d2=length(q+vec2(wd*.9,0));float n=fbm(vec3(x*1.3-uT*1.4*sign(x),q*2.6),4);
    float f=ss(4.8,2.,abs(x));float g=(exp(-d1*d1/(wd*wd*.10))+exp(-d2*d2/(wd*wd*.10)))*n*n*3.;g+=exp(-dot(q,q)/(wd*wd*2.))*n*.25;vec3 c=mix(vec3(.25,.55,1.),vec3(1.,.28,.38),ss(-1.6,1.6,x));c=mix(c,vec3(1),exp(-abs(x)*2.)*.6);col+=c*g*f*st*6.5;}}}
 // dos astronautas, un solo gesto: simetría en x
 vec3 C2=vec3(0,0,mix(.4,.8,e));float g=mix(1.75,.565,ease(k*1.15));float sg=rd.x;float best=1e6;
 for(int i=0;i<2;i++){float s=i==0?1.:-1.;vec3 r2=rd*vec3(s,1,1),o2=ro*vec3(s,1,1);aS=.5;aP=C2+vec3(-g,-.10+.03*sin(uT*1.2),0.);aR=rotY(.55)*rotZ(-.30)*rotX(.12);aPose=vec4(.35,1.72,.55,.0);
  vec3 cc;vec3 Lk=normalize(vec3(.9,.15,.25)*vec3(1,1,1));Ls=Lk;float t=drawA(o2,r2,best,cc,Lk,(s>0.?vec3(1.,.55,.5):vec3(.5,.72,1.))*1.15+.35,vec3(.07,.06,.12));if(t>0.){best=t;col=cc;}}
 {vec3 sp=C2+vec3(0,.12,.16);float d=length(cross(rd,sp-ro));float pw=ss(.75,1.,k);float fl=.7+.3*sin(uT*31.);col+=vec3(.95,.92,1.)*pw*fl*(.0016/(d*d+.0004)+.03/(d+.05));}
 O=vec4(max(col,0.),1);}`};
// 8 — MUSE: un mundo líquido que dibuja el sonido (figuras de Chladni)
S.muse={uni:4,ast:1,src:NOENV+`
float ch(vec3 n){float t=uT;float a=sin(n.x*9.+t*.4)*sin(n.y*7.)*sin(n.z*8.);float b=cos(n.x*15.)*cos(n.y*13.-t*.5)*cos(n.z*14.);float c=sin(n.x*25.+n.y*9.)*sin(n.z*23.-n.y*7.);float w=ss(1.,5.5,t);return a*(1.-.5*w)+b*.75*w+c*.32*ss(3.,6.,t);}
float mp(vec3 p){float r=length(p);if(r>4.2)return r-3.7;vec3 n=p/r;float am=.055+.06*uBeat+.055*ss(0.,5.,uT);return (r-3.-am*ch(n)-.12*(n3(p*.9+uT*.3)-.5))*.55;}
void main(){float k=uT/uDur;float e=ease(k);Ls=normalize(vec3(-.5,.6,.6));float an=mix(-.5,.55,k);vec3 ro=vec3(sin(an)*mix(9.,5.5,e),mix(-.6,1.4,k),cos(an)*mix(9.,5.5,e))+shake(.04);vec3 rd;camera(ro,vec3(.0,.35,0),mix(-.2,.14,k),1.45,rd);
 vec3 col=sky(rd);float jt=jitter();float tm=1e6;vec2 b=iSph(ro,rd,vec3(0),3.75);float mn=1e6;
 if(b.x>0.){float t=b.x;for(int i=0;i<70;i++){float h=mp(ro+rd*t);if(h<gPx*t*.4){tm=t;break;}mn=min(mn,h);t+=h;if(t>b.y)break;}}
 if(tm<1e5){vec3 p=ro+rd*tm;vec2 ee=vec2(1,-1)*.004;vec3 n=normalize(ee.xyy*mp(p+ee.xyy)+ee.yyx*mp(p+ee.yyx)+ee.yxy*mp(p+ee.yxy)+ee.xxx*mp(p+ee.xxx));vec3 un=normalize(p);
  float c=ch(un);float nv=sat(dot(n,-rd));float th=nv*2.2+c*.55+fbm(un*2.+uT*.08,4)*2.2;float tz=.5+.5*sin(th*2.6);float ty=.5+.5*sin(th*1.7+2.);vec3 ir=mix(mix(vec3(.10,.28,.95),vec3(1.,.30,.62),tz),vec3(1.,.78,.55),ty*ty*.75);vec3 rf=reflect(rd,n);
  vec3 env=textureLod(uSky,rf,2.).rgb*5.+vec3(1.,.45,.65)*pow(sat(dot(rf,normalize(vec3(.8,.3,-.3)))),8.)*1.5+vec3(.2,.6,1.)*pow(sat(dot(rf,normalize(vec3(-.8,-.2,.1)))),6.)*1.3+vec3(1.)*pow(sat(dot(rf,Ls)),160.)*14.+vec3(1.,.9,.85)*ss(.80,.86,dot(rf,normalize(vec3(-.2,.95,.2))))*1.2;
  float fr=.22+.78*pow(1.-nv,4.);vec3 s=env*mix(ir*1.15,vec3(1),fr*.4)*(fr+.28)+ir*ir*(.05+.30*sat(dot(n,Ls)))*.7;
  // polvo de oro sobre las líneas nodales
  float nd=exp(-abs(c)*mix(13.,30.,k));float gr=n3(un*150.)*n3(un*83.+3.);s+=vec3(1.,.60,.20)*nd*ss(.12,.5,gr)*2.2*(.35+uBeat);col=s;}
 {float dd=length(cross(rd,ro))-3.1;if(tm>1e5)col+=vec3(.9,.35,.75)*exp(-max(dd,0.)*3.2)*.16;}
 // ondas de sonido visibles
 {float t=-(ro.y-0.)/rd.y;if(t>0.&&t<tm){vec3 p=ro+rd*t;float r=length(p);float w=0.;for(int i=0;i<4;i++){float rr=3.6+mod(uT*1.5+float(i)*2.4,9.6);w+=exp(-abs(r-rr)*28.)*ss(13.,5.,rr);}float an2=atan(p.z,p.x);w*=.4+n3(vec3(an2*20.,r*3.,uT));col+=vec3(1.,.62,.72)*w*.9*ss(3.3,3.8,r);}}
 vec3 fw=normalize(-ro);vec3 rt=normalize(cross(fw,vec3(0,1,0)));aS=.38;aP=ro+fw*mix(4.2,2.7,k)+rt*mix(1.0,.62,k)+vec3(0,-.36,0);aR=rotY(atan(fw.x,fw.z)-.25)*rotX(-.05);float bt=sin(uT*PI);aPose=vec4(1.75+.35*bt,2.0-.35*bt,.25,.45);
 drawA(ro,rd,1e6,col,normalize(-fw*.1+vec3(-.3,.8,0)+fw*.7),vec3(1.,.72,.85)*2.6,vec3(.07,.05,.11));
 O=vec4(max(col,0.),1);}`};
// 9 — FINAL: el visor contiene todos los universos
S.visor={uni:0,ast:1,src:`
vec3 BC(int i){float a=(float(i)-2.)*.52;float r=4.6+.35*abs(float(i)-2.);return vec3(sin(a)*r,.75+.35*cos(float(i)*2.4+uT*.3),cos(a)*r);}
vec3 bub(vec3 ro,vec3 rd,vec3 col,int q){for(int i=0;i<5;i++){vec3 c=BC(i);float R=i==2?1.25:1.02;vec2 h=iSph(ro,rd,c,R);if(h.y<0.){vec3 o=c-ro;float d=length(cross(rd,o))-R;if(dot(o,rd)>0.)col+=(i==0?vec3(1.,.42,.2):i==1?vec3(.35,.9,.85):i==2?vec3(.5,1.,.2):i==3?vec3(.5,.45,1.):vec3(1.,.4,.7))*.10*exp(-d*3.5);continue;}if(h.x<0.)continue;
  vec3 p=ro+rd*h.x-c,n=p/R;float nv=sat(dot(n,-rd));vec3 a=i==0?vec3(1.,.42,.18):i==1?vec3(.25,.85,.8):i==2?vec3(.42,1.,.12):i==3?vec3(.35,.45,1.):vec3(1.,.35,.65);vec3 b=i==0?vec3(.25,.2,.6):i==1?vec3(1.,.75,.35):i==2?vec3(.05,.35,.2):i==3?vec3(1.,.25,.35):vec3(.2,.6,1.);
  vec3 rr=refract(rd,n,.85);vec3 s=vec3(0);int N=q==0?4:14;float st=(1.7*R*nv+.1)/float(N);for(int j=0;j<N;j++){vec3 z=(p+rr*st*(float(j)+.5))/R;z.xz=R2(uT*.25+length(z)*2.6+float(i))*z.xz;float d=fbm(z*2.4+float(i)*7.,q==0?3:5);float f=ss(.44,.70,d+.18*exp(-dot(z,z)*4.));float cr=exp(-dot(z,z)*42.);float ds=exp(-abs(z.y+.22*sin(float(i)*2.3)*z.x)*4.5);f*=.45+1.0*ds;s+=(mix(b,a,f)*f*1.5*(.3+d)*(d*1.6)+mix(a,vec3(1),.5)*cr*2.2)*st;
   vec3 sc=h33(z*26.);s+=step(.992,sc.x)*st*0.*sc.y*float(q);}
  float fr=pow(1.-nv,3.);col=s+textureLod(uSky,reflect(rd,n),2.).rgb*(.1+fr)+mix(a,vec3(1),.25)*fr*.55;}return col;}
vec3 envR(vec3 p,vec3 d){vec3 c=textureLod(uSky,d,0.).rgb*1.2;return bub(p,d,c,1);}
void main(){float k=uT/uDur;float e=ease(k*1.18);aP=vec3(0);aR=rotY(.12*sin(uT*.35))*rotX(-.04);aS=1.;aPose=vec4(.42,.42+.9*ss(.55,.95,k),.22,.22);
 float an=mix(.10,PI+.30,ease((k-.30)*1.55));float ds=mix(.56,5.0,ease(k*1.25));vec3 fc=vec3(0,mix(.77,.42,e),0);vec3 ro=fc+vec3(sin(an)*ds,mix(.0,.18,e),cos(an)*ds)+shake(.012);vec3 ta=mix(vec3(0,.77,.0),vec3(0,.95,3.),ease((k-.42)*1.9));vec3 rd;camera(ro,ta,mix(.10,0.,k),mix(1.5,1.9,e),rd);
 vec3 col=sky(rd);col=bub(ro,rd,col,1);Ls=normalize(vec3(-.55,.55,.45));
 drawA(ro,rd,1e6,col,Ls,vec3(1.,.86,.74)*2.0+vec3(0.),vec3(.12,.12,.15));
 O=vec4(max(col,0.),1);}`};
for(const k in S)S[k].src=COMMON+PL.replace('vec3 bump','vec3 bump')+ASTRO+S[k].src;
if(typeof module!=='undefined')module.exports=S;
