// ---------- Fenómenos para las piezas verticales ----------
const N={};
// Tormenta interestelar iluminada desde dentro por un cometa
N.storm={uni:4,dur:7,src:NOENV+`
float dn(vec3 p,int o){vec3 w=vec3(n3(p*.5),n3(p*.5+9.),n3(p*.5+21.))-.5;return ss(.50,.72,fbm(p*.62+w*1.9,o)+.10*rfbm(p*1.7,3));}
void main(){vec3 ro=vec3(.5*sin(uT*.4),.3*cos(uT*.3),-uT*1.5);vec3 rd;camera(ro,ro+vec3(.15*sin(uT*.5),.1,-1.),.25*sin(uT*.35),1.15,rd);float jt=jitter();
 vec3 col=vec3(0);float T=1.;vec3 lp=ro+vec3(1.7*sin(uT*1.1+.6),1.5*cos(uT*.8),-5.2-1.2*sin(uT*.6));vec3 lp2=ro+vec3(-2.4,2.2*sin(uT*.5),-9.);float fl=pow(n3(vec3(uT*7.,3.,1.)),5.)*5.;
 for(int i=0;i<46;i++){float t=.5+(float(i)+jt)*.27;vec3 p=ro+rd*t;float d=dn(p,5);vec3 l=lp-p;float r=length(l);vec3 l2=lp2-p;float r2=length(l2);
  if(d>.01){float s=sat(1.15-1.3*dn(p+l/r*.45,3));float s2=sat(1.15-1.3*dn(p+l2/r2*.5,3));vec3 e=vec3(1.,.50,.20)*s*s*6./(.16+r*r*1.9)+vec3(.25,.50,1.)*(s2*(.7+fl)*6./(1.+r2*r2*.8))+vec3(.006,.012,.045)*(1.-.5*d);col+=T*d*e*1.0;T*=exp(-d*1.05);}
  col+=T*vec3(1.,.6,.3)*.010/(.06+r*r);if(T<.02)break;}
 col+=T*sky(rd)*1.3;vec3 o=lp-ro;float b=dot(o,rd);float d=length(o-b*rd);col+=vec3(1.,.8,.6)*(.0035/(d*d+.0008))*(.25+.75*T);
 for(int i=1;i<16;i++){float f=float(i)*.075;vec3 q=ro+vec3(1.7*sin((uT-f)*1.1+.6),1.5*cos((uT-f)*.8),-5.2-1.2*sin((uT-f)*.6)+f*1.5);vec3 u=q-ro;float e=length(u-dot(u,rd)*rd);col+=vec3(1.,.45,.15)*.0011/(e*e+.0015*(1.+float(i)))*exp(-f*2.2)*(.2+.8*T);}
 O=vec4(max(col,0.),1);}`};
// Dos estrellas de neutrones en espiral
N.merger={uni:3,dur:8.4,src:NOENV+`
void main(){float x=sat(uT/8.1);float a=mix(2.7,.42,pow(x,2.2));float ph=2.4*uT+34.*pow(x,4.5);float cam=.5+uT*.10;float D=mix(9.5,6.2,ease(x));vec3 ro=vec3(sin(cam)*D*.75,D*mix(.42,.85,x),cos(cam)*D*.75)+shake(.03+.5*pow(x,9.));vec3 rd;camera(ro,vec3(0),.35-.5*x,1.5,rd);
 float tp=-ro.y/rd.y;vec3 pp=ro+rd*tp;float rp=length(pp.xz);vec3 rs=rd;if(tp>0.)rs=normalize(rd+.028*x*normalize(vec3(pp.x,.01,pp.z))*sin(2.*atan(pp.z,pp.x)+2.*ph-rp*3.));
 vec3 col=sky(rs)*mix(.8,.35,x);float jt=jitter();
 // brazos de plasma con grosor
 for(int i=0;i<14;i++){float h=(float(i)+jt)/14.-.5;float t=(h*.55-ro.y)/rd.y;if(t<0.)continue;vec3 p=ro+rd*t;float r=length(p.xz),th=atan(p.z,p.x);float g=0.;
  float an=th+ph-1.25*log(max(r,.05)/a)*2.2;float s=abs(sin(an));float w=.12+.16*max(r-a,0.);float n=fbm(vec3(p.xz*1.6,h*2.)+vec3(cos(an),sin(an),0.)*1.5,5);float fil=rfbm(vec3(log(r+.1)*5.,sin(an*2.)*1.5,h*3.+uT*.2),4);
  g=exp(-s*s/(w*w))*ss(a*.5,a*1.15,r)*exp(-(r-a)*mix(.75,.38,x))*(.25+1.5*n*n+1.2*fil*fil);g+=exp(-r*1.1)*x*x*1.6*(n+fil);g*=exp(-h*h*14.);
  col+=g*mix(vec3(.75,.92,1.),mix(vec3(.10,.35,1.),vec3(.85,.20,.75),ss(1.5,5.,r)),ss(.3,1.8,r-a+.6))*.24*(1.+2.*x);}
 for(int i=0;i<2;i++){float s=i==0?1.:-1.;vec3 c=vec3(cos(-ph),0,sin(-ph))*a*s;float R=.36;vec3 o=c-ro;float b=dot(o,rd);float d=length(o-b*rd);float cv=cov(ro,rd,c,R);
  col+=vec3(.35,.65,1.)*(.055/(d*d+.03))*(1.+x);if(cv>0.){vec3 n=normalize(ro+rd*max(iSph(ro,rd,c,R).x,0.)-c);float q=rfbm(rotY(uT*6.)*n*4.,5);col=mix(col,vec3(.75,.90,1.)*(2.2+4.5*q)+vec3(.3,.5,1.)*pow(1.-sat(dot(n,-rd)),2.)*4.,cv);}}
 col+=vec3(.9,.95,1.)*exp((uT-8.05)*13.)*2.2;O=vec4(max(min(col,60.),0.),1);}`};
// Kilonova: el choque fabrica elementos pesados
N.nova={uni:3,dur:6.6,src:NOENV+`
void main(){float t=uT;float Rv=.55+3.0*(1.-exp(-t*.42));float an=.4+t*.16;float D=mix(6.2,9.8,ease(t/6.6));vec3 ro=vec3(sin(an)*D,D*.22,cos(an)*D)+shake(.35*exp(-t*1.6)+.03);vec3 rd;camera(ro,vec3(0),-.45+.05*t,1.5,rd);float jt=jitter();
 vec3 col=vec3(0);float T=1.;vec2 b=iSph(ro,rd,vec3(0),Rv*1.42);b.x=max(b.x,0.);
 if(b.y>0.){float st=(b.y-b.x)/54.;for(int i=0;i<54;i++){vec3 p=ro+rd*(b.x+st*(float(i)+jt));vec3 q=p/Rv;float r=length(q);vec3 n=q/r;vec3 z=n*1.1+q*2.6;float w=fbm(z*1.3+t*.05,4);float f=rfbm(z*1.5+w*1.8,5);
   float sh=exp(-pow((r-.62-.62*(f-.35))/.20,2.));float pol=ss(.35,.9,abs(n.y));float d=sh*ss(.25,.9,f)*1.5+.35*ss(.75,.0,r)*f;vec3 c=mix(mix(vec3(1.,.20,.04),vec3(1.,.66,.18),ss(.35,.8,f)),mix(vec3(.25,.25,1.),vec3(.5,.85,1.),f),pol);c=mix(c,vec3(1.,.95,.85),exp(-r*r*7.));
   float cool=.35+1.8*exp(-t*.45);col+=T*c*d*(f*f*5.+.6*exp(-r*r*3.)*4.)*st*cool*1.15/Rv*2.;T*=exp(-d*st*1.15*ss(.9,.3,f)*2.);}}
 col+=T*sky(rd)*.7;
 // chorros polares
 for(int i=0;i<26;i++){float y=(float(i)+jt)/26.*2.-1.;y*=11.;vec3 c=vec3(0,y,0);vec3 o=c-ro;float bb=dot(o,rd);if(bb<0.)continue;float d=length(o-bb*rd);float w=.06+.075*abs(y);float n=n3(vec3(y*1.6-sign(y)*t*7.,d/w*1.5,3.))*.7+.5*n3(vec3(y*4.-sign(y)*t*13.,1.,8.));col+=mix(vec3(.75,.85,1.),vec3(.7,.25,1.),ss(0.,6.,abs(y)))*exp(-d*d/(w*w))*n*n*ss(t*9.,t*9.-2.5,abs(y))*exp(-abs(y)*.20)*.65*(.25+1.2*exp(-t*.35))*(.3+.7*T);}
 float d0=length(cross(rd,ro));col+=vec3(1.,.9,.8)*(.05*exp(-t*.5)/(d0*d0+.02))+vec3(1.,.97,.95)*exp(-t*7.5)*5.;
 float wv=t*3.4+.4;{float tp=-ro.y/rd.y;if(tp>0.){float r=length((ro+rd*tp).xz);col+=vec3(.45,.65,1.)*exp(-abs(r-wv)*5.)*.8*exp(-t*.5);}}
 O=vec4(max(min(col,60.),0.),1);}`};
// Oro líquido que se convierte en anillo
N.ring={uni:0,dur:7,src:NOENV+`
float gk;mat3 gR;float mp(vec3 p){p=p*gR;float th=atan(p.z,p.x);vec2 q=vec2(length(p.xz)-1.,p.y);float n=n3(vec3(cos(th),sin(th),0.)*2.6+uT*.35)-.5+.6*(n3(vec3(p*3.2+uT*.3))-.5);float k=1.-gk;vec2 dq=abs(q)-vec2(.045,.13)*mix(1.,.8,k);float band=length(max(dq,0.))+min(max(dq.x,dq.y),0.)-.055;float liq=length(q)-.17-.28*n;float d=mix(band,liq,k);
 for(int i=0;i<5;i++){float f=float(i);float a=f*1.257+uT*.35;float R=1.+1.3*k*(.5+.5*sin(f*2.1+1.));vec3 c=vec3(cos(a)*R,sin(f*3.+uT)*.55*k,sin(a)*R);d=smn(d,length(p-c)-.17*sat(k*1.5)+.02*(1.-k)*0.+.12*gk,.28*k+.002);}return d;}
void main(){float k=uT/uDur;gk=ease((uT-.6)/3.);gR=rotX(1.05+.35*sin(uT*.35))*rotZ(.35*cos(uT*.3))*rotY(uT*.5);float D=mix(4.6,3.1,ease(k));vec3 ro=vec3(.25*sin(uT*.4),.15,D);vec3 rd;camera(ro,vec3(0),.12*sin(uT*.4),1.55,rd);Ls=normalize(vec3(-.5,.7,.5));
 vec3 col=sky(rd)*.55;float t=max(iSph(ro,rd,vec3(0),2.7).x,0.);bool hit=false;float mn=9.;for(int i=0;i<80;i++){float h=mp(ro+rd*t);mn=min(mn,h);if(h<.0012){hit=true;break;}t+=h*.72;if(t>9.)break;}
 if(hit){vec3 p=ro+rd*t;vec2 e=vec2(1,-1)*.0015;vec3 n=normalize(e.xyy*mp(p+e.xyy)+e.yyx*mp(p+e.yyx)+e.yxy*mp(p+e.yxy)+e.xxx*mp(p+e.xxx));vec3 g=vec3(1.,.66,.25);vec3 acc=vec3(0),f=vec3(1),rr=rd,q=p;
  for(int b=0;b<2;b++){float fr=pow(1.-sat(dot(n,-rr)),5.);f*=mix(g,vec3(1),fr);rr=reflect(rr,n);float s=.03;bool h2=false;for(int i=0;i<26;i++){float h=mp(q+rr*s);if(h<.002){h2=true;break;}s+=h*.8;if(s>4.)break;}
   if(h2&&b==0){q+=rr*s;n=normalize(e.xyy*mp(q+e.xyy)+e.yyx*mp(q+e.yyx)+e.yxy*mp(q+e.yxy)+e.xxx*mp(q+e.xxx));continue;}
   vec3 en=textureLod(uSky,rr,1.5).rgb*2.2+vec3(1.,.96,.9)*3.4*ss(.62,.78,dot(rr,normalize(vec3(-.5,.8,.35))))+vec3(1.,.55,.25)*1.6*ss(.55,.85,dot(rr,normalize(vec3(.9,-.1,.2))))+vec3(.25,.4,.8)*.8*ss(.5,.9,dot(rr,normalize(vec3(-.3,-.8,-.4))))+vec3(1.)*9.*pow(sat(dot(rr,Ls)),420.);acc+=f*en*(h2?.15:1.);break;}
  col=acc;}
 vec3 dv=rd;for(int i=0;i<3;i++){float s=14.+float(i)*13.;vec3 q=dv*s+vec3(0,uT*.25,uT*.1);vec3 id=floor(q),r=h33(id);if(r.x>.86){float d=length(q-id-.3-.4*h33(id+4.));col+=vec3(1.,.65,.25)*ss(.10*r.y+.02,0.,d)*.9*pow(.5+.5*sin(uT*3.*r.z+r.y*40.),4.);}}
 O=vec4(max(col,0.),1);}`};
// Agujero negro: geodésicas de luz integradas paso a paso; disco roto en brazos espirales
const HOLE=(cam)=>NOENV+`float jk=.55,sk=1.;
vec4 disk(vec3 p,vec3 v){float r=length(p.xz);if(r<2.5||r>10.5)return vec4(0);float th=atan(p.z,p.x);float om=2.6/pow(r,1.5);float a=th+uT*om*1.7;vec2 c=vec2(cos(a),sin(a));float lr=log(r);float sp=.5+.5*cos(3.*(th+uT*.42)+lr*7.5);float f=fbm(vec3(c*2.4,lr*9.),5);float g=rfbm(vec3(c*3.2,lr*17.),5);
 float d=ss(2.5,3.3,r)*ss(10.5,6.0,r)*(.10+1.25*pow(sp,1.6))*(.15+1.7*f*g+.7*g*g);vec3 tv=normalize(vec3(p.z,0,-p.x))*sqrt(.5/r)*1.25;float dop=pow(1./(1.+dot(tv,v)),3.4);
 vec3 c1=mix(vec3(.85,.95,1.),vec3(.12,.65,.95),ss(2.6,5.,r));c1=mix(c1,vec3(.60,.16,.95),ss(4.4,8.5,r));c1=mix(c1,vec3(1.,.25,.55),.45*ss(.5,.9,f));return vec4(c1*d*dop*mix(5.2,1.5,ss(2.5,7.,r)),sat(d*.9));}
void main(){vec3 ro,ta;float roll,f;`+cam+`
 vec3 rd;camera(ro,ta,roll,f,rd);mat3 tl=rotZ(.30);vec3 p=ro*tl,v=rd*tl;vec3 col=vec3(0);float T=1.;float jt=jitter();vec3 h=cross(p,v);float h2=dot(h,h);bool dead=false;p+=v*jt*.05*step(.9,sk);float jet=0.;
 for(int i=0;i<420;i++){if(float(i)>150./sk)break;float r2=dot(p,p),r=sqrt(r2);if(r<1.){dead=true;break;}if(r>34.&&dot(p,v)>0.)break;float dt=clamp(.13*sk*(r-.75),.025*sk,1.6);vec3 ac=-1.5*h2*p/(r2*r2*r);v+=ac*dt;vec3 q=p+v*dt;if(p.y*q.y<0.){float s=p.y/(p.y-q.y);vec4 d=disk(mix(p,q,s),normalize(v));col+=T*d.rgb;T*=1.-d.a*.82;}
  float ax=length(q.xz),ay=abs(q.y);float jw=.10+.075*ay;jet+=T*exp(-ax*ax/(jw*jw))*ss(1.1,2.6,ay)*exp(-ay*.16)*dt*(.4+.9*n3(vec3(ax*3.,ay*1.6-uT*8.,1.)));p=q;if(T<.02)break;}
 col+=vec3(.55,.65,1.)*jet*jk;if(!dead)col+=T*sky(normalize(tl*v))*1.1;`;
N.hole={uni:4,dur:8,src:HOLE(`float k=uT/uDur;float an=-.7+.75*k;float D=mix(27.,15.,ease(k));ro=vec3(sin(an)*D,mix(2.2,5.8,k),cos(an)*D);ta=vec3(0);roll=mix(.55,.15,k);f=1.75;`)+`
 vec3 fw=normalize(ta-ro);vec3 rt=normalize(cross(fw,vec3(0,1,0)));aS=.42;aP=ro+fw*4.+rt*mix(-.42,-.12,k)+vec3(0,mix(-1.0,-.72,k),0);aR=rotY(atan(fw.x,fw.z)+.2*sin(uT*.4))*rotX(.25)*rotZ(.2*sin(uT*.5));aPose=vec4(.9,1.15,.5,.3);drawA(ro,rd,1e6,col,normalize(-ro*vec3(1,0,1)+vec3(3.,9.,0.)),vec3(.55,.75,1.)*2.6,vec3(.05,.05,.10));O=vec4(max(min(col,60.),0.),1);}`};
N.skim={uni:4,dur:6,src:HOLE(`float k=uT/uDur;float an=1.2+1.5*ease(k);float D=mix(10.8,6.6,k);ro=vec3(sin(an)*D,mix(.9,2.3,k),cos(an)*D)+shake(.05);ta=vec3(sin(an+2.)*1.5,.2,cos(an+2.)*1.5);roll=mix(-.9,-.35,k);f=1.25;`)+`O=vec4(max(min(col,60.),0.),1);}`};
N.fall={uni:4,dur:7,src:HOLE(`jk=.0;sk=.36;float k=uT/uDur;float D=mix(6.5,1.22,1.-pow(1.-k,1.7));float an=2.9+.9*k;ro=vec3(sin(an)*D*.55,D*.83,cos(an)*D*.55)+shake(.05+.12*k);float lk=ease((k-.45)*2.);ta=mix(vec3(0),ro*2.,0.)+0.*lk;roll=.4+1.4*k;f=mix(1.5,.72,ease(k));`)+`col*=ss(1.,.88,k);O=vec4(max(min(col,60.),0.),1);}`};
// Galaxia
N.galaxy={uni:3,dur:7,src:NOENV+`
void main(){float k=uT/uDur;float e=ease(k);float D=mix(6.6,1.9,e);float an=.3+k*.9;vec3 ro=vec3(sin(an)*D*.62,D*mix(.80,.34,e),cos(an)*D*.62);vec3 rd;camera(ro,vec3(.5*e,0,0),mix(.7,.05,e),1.45,rd);float jt=jitter();vec3 col=sky(rd)*.35;float T=1.;
 float t0=(.45*-sign(rd.y)*-1.-ro.y)/rd.y,t1=(-.45*-sign(rd.y)*-1.-ro.y)/rd.y;float ta=max(min(t0,t1),0.),tb=min(max(t0,t1),14.);
 if(tb>ta){float st=(tb-ta)/40.;for(int i=0;i<40;i++){vec3 p=ro+rd*(ta+st*(float(i)+jt));float r=length(p.xz);if(r>5.)continue;float th=atan(p.z,p.x)+uT*.10;vec3 q=vec3(cos(th)*r,p.y*2.,sin(th)*r);float w=fbm(q*1.3,4);float a=th*2.-5.2*log(r+.12)+(w-.5)*2.6;float arm=pow(.5+.5*cos(a),2.6);float du=pow(.5+.5*cos(a+.85),5.)*ss(.3,.75,fbm(q*3.+4.,4));float z=exp(-abs(p.y)*mix(9.,16.,ss(0.,2.,r)));float n=fbm(q*3.4+w,5);float fx=rfbm(q*4.2+w*2.,5);float d=exp(-r*.55)*(.07+1.9*arm*n*(.25+1.7*fx*fx))*z*1.25;float bu=exp(-(r*r+p.y*p.y*5.)*5.);float pk=ss(.60,.78,fbm(q*5.+9.,4))*arm;
  vec3 c=mix(vec3(.28,.48,1.),vec3(1.,.72,.45),exp(-r*1.25));c=mix(c,vec3(1.,.22,.48),pk*.85);c=mix(vec3(dot(c,vec3(.33))),c,1.15);col+=T*(max(c,0.)*d*8.5+vec3(1.,.80,.55)*bu*5.)*st;vec3 cc=q*mix(38.,60.,.5);vec3 id=floor(cc);vec3 h=h33(id);if(h.x>.985)col+=T*mix(vec3(.6,.8,1.),vec3(1.,.8,.6),h.y)*ss(.45,.0,length(cc-id-.5))*z*(arm+.2)*exp(-r*.4)*3.2*st*6.;T*=exp(-(du*z*exp(-r*.35)*3.4)*st);}}
 O=vec4(max(col,0.),1);}`};
// Iris: macro de un ojo; en la pupila cabe una galaxia
N.iris={uni:3,dur:6,src:NOENV+`
void main(){float k=uT/uDur;float z=mix(.80,.17,ease(k));vec2 uv=(2.*(gl_FragCoord.xy+uJit)-uRes)/min(uRes.x*1.25,uRes.y);uv=uv*z+vec2(.012*sin(uT*1.1),.01*cos(uT*.9))*z;gPx=2.*z/min(uRes.x*1.25,uRes.y);float r=length(uv),a=atan(uv.y,uv.x);vec2 d=uv/max(r,1e-4);
 float P=.29+.018*sin(uT*1.7)+.012*sin(uT*3.1)+.06*ease(k)+.006*(n3(vec3(d*9.,1.))-.5);float x=(r-P)/(1.-P);vec3 dd=vec3(d*7.,0.);float w=fbm(vec3(d*3.,x*2.),4)-.5;float fb=rfbm(vec3(d*11.+w*1.4,x*1.7+w),6);float f2=rfbm(vec3(d*30.,x*3.+4.),4);float cry=ss(.55,.30,fbm(vec3(d*5.,x*4.5+3.),4))*ss(.1,.35,x)*ss(.9,.6,x);
 vec3 c=mix(vec3(.95,.48,.12),vec3(.10,.42,.50),ss(.06,.36,x+w*.35));c=mix(c,vec3(.03,.14,.30),ss(.45,.95,x));float f3=rfbm(vec3(d*62.+w*3.,x*4.+9.),4);c*=.05+2.3*pow(fb,1.6)+.8*f2*f2+.75*pow(f3,3.);c+=vec3(1.,.75,.4)*exp(-abs(x-.17-.12*w)*16.)*.30*(fb*fb*1.5+.05);c*=1.-.75*cry;c*=ss(1.03,.84,r+.03*w);c*=.55+.9*ss(-.9,.9,uv.y*.4-uv.x*.7+.3)+.4*exp(-pow(length(uv-vec2(-.35,-.42)),2.)*4.);
 float sc=ss(.97,1.07,r);float ve=pow(1.-abs(2.*fbm(vec3(uv*3.5,2.)+w,5)-1.),14.);c=mix(c,mix(vec3(.50,.47,.50),vec3(.55,.16,.12),ve*.05)*.10,sc);
 c*=ss(P-.004,P+.05,r);
 // galaxia dentro de la pupila
 {vec2 q=uv/P;q=R2(.5)*q;q.y*=1.8;float R=length(q),A=atan(q.y,q.x)+uT*.25;float an=A*2.-5.*log(R+.1);float n=fbm(vec3(q*3.,uT*.1),5);float g=pow(.5+.5*cos(an+n*2.),2.)*exp(-R*2.4)*(.3+1.7*n)*(.25+2.1*rfbm(vec3(q*8.+n*1.5,uT*.05),6))+exp(-R*R*30.)*1.5;vec3 gc=mix(vec3(1.,.75,.5),vec3(.35,.5,1.),ss(0.,.6,R));float in_=ss(P+.004,P-.02,r);c+=in_*(gc*g*1.7*ss(.0,.5,k+.12)+stars(normalize(vec3(uv,.8)),gPx*1.2)*.35);}
 vec3 n=normalize(vec3(uv*.72,sqrt(max(1.-dot(uv,uv)*.52,.05))));vec3 rf=reflect(vec3(0,0,-1),n);c+=textureLod(uSky,rf.zyx,1.).rgb*.10*ss(1.25,.7,r);vec2 h=(uv-vec2(-.36,.40))*R2(.3);float hl=ss(.03,-.03,length(h*vec2(1.,.8))-.026);c+=vec3(.85,.93,1.)*hl*2.4*ss(.30,.12,k);float h2=ss(.02,-.02,length(uv-vec2(.30,-.36))-.010);c+=vec3(.7,.85,1.)*h2*.6*ss(.30,.12,k);c*=mix(.06,1.,ss(1.02,.42,abs(uv.y+.05*uv.x*uv.x+.04)));
 O=vec4(max(c,0.)*1.25,1);}`};
for(const k in N){S[k]={uni:N[k].uni,src:COMMON+PL+ASTRO+N[k].src};DUR[k]=N[k].dur;}
