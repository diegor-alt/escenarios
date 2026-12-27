const float P=40.;
struct H{float t;vec3 n;int m;vec2 id;vec2 uv;float a;};
bool caja(vec3 r,vec3 ird,vec3 rd,vec3 c,vec3 b,inout float t,inout vec3 n){vec3 k=(c-r)*ird,h=b*abs(ird),a=k-h,z=k+h;float x=max(max(a.x,a.y),a.z),y=min(min(z.x,z.y),z.z);if(x>y||x<.01||x>t)return false;t=x;n=-sign(rd)*step(a.yzx,a)*step(a.zxy,a);return true;}
float alto(vec2 id,vec3 h){float r=length(id-vec2(0,11.));float a=mix(24.,84.,h.x)+pow(h.y,5.)*150.*exp(-r*r*.006)+70.*exp(-r*r*.02)*h.z;return a;}
H traza(vec3 r,vec3 rd,int N){H q;q.t=4000.;q.m=0;q.n=vec3(0,1,0);vec3 ird=1./(abs(rd)+1e-6)*sign(rd+1e-9);
 float tg=rd.y<0.?-r.y/rd.y:1e5;if(tg<q.t){q.t=tg;q.m=1;}
 // coches de la avenida
 if(abs(r.x)<400.&&rd.y<0.02){float tc=(r.y-.7)/max(-rd.y,.012);vec3 pc=r+rd*tc;for(int l=0;l<4;l++){float x=(float(l)-1.5)*3.7,dr=l<2?-1.:1.,v=T*dr*(13.+3.*float(l%2));float z0=abs(rd.x)>.02?r.z+rd.z*clamp((x-r.x)/rd.x,0.,900.):pc.z;for(int k=-1;k<2;k++){float ci=floor((z0-v)/17.)+float(k);float hh=h1(ci*7.13+float(l)*31.7);if(hh<.28)continue;vec3 c=vec3(x,.62,(ci+.5+(hh-.6)*.5)*17.+v);vec3 n;bool c1=caja(r,ird,rd,c,vec3(.95,.42,2.2),q.t,n);bool c2=caja(r,ird,rd,c+vec3(0,.6,-.2*dr),vec3(.78,.36,1.1),q.t,n);if(c1||c2){q.n=n;q.m=4;q.id=vec2(ci,float(l));vec3 p=r+rd*q.t-c;q.uv=p.xy;q.a=dr*p.z;}}}}
 float tt=(230.-r.y)*ird.y;float t0=0.;if(r.y>230.){if(rd.y>=0.)return q;t0=tt;}
 vec2 p=(r.xz+rd.xz*t0)/P,id=floor(p),s=sign(rd.xz),dd=abs(ird.xz)*P,sd=((s*.5+.5)-(p-id)*s*1.)*1.;sd=vec2(s.x>0.?1.-(p.x-id.x):p.x-id.x,s.y>0.?1.-(p.y-id.y):p.y-id.y)*dd+t0;float te=t0;
 for(int i=0;i<N;i++){ if(te>q.t||te>3000.)break;float yr=r.y+rd.y*te;if(rd.y>0.&&yr>235.)break;
  vec3 h=h32(id+17.3);float A=alto(id,h);vec2 c=(id+.5)*P;float w=14.4;float av=0.;if(id.x==0.||id.x==-1.){c.x+=(id.x==0.?1.:-1.)*3.;w=13.;av=1.;}
  float ymin=min(yr,r.y+rd.y*min(sd.x,sd.y));
  if(ymin<A+30.){vec3 n;float tp=fract(h.x*7.7);vec3 c3=vec3(c.x,0,c.y);bool z=false;
   if(tp<.55){z=caja(r,ird,rd,c3+vec3(0,A*.27,0),vec3(w,A*.27,w),q.t,n)||z;z=caja(r,ird,rd,c3+vec3(0,A*.42,0),vec3(w*.76,A*.42,w*.8),q.t,n)||z;z=caja(r,ird,rd,c3+vec3(0,A*.5,0),vec3(w*.5,A*.5,w*.52),q.t,n)||z;}
   else{z=caja(r,ird,rd,c3+vec3(0,A*.5,0),vec3(w*(.72+.28*h.y),A*.5,w*(.7+.3*h.z)),q.t,n)||z;z=caja(r,ird,rd,c3+vec3(w*.2,A*.5+2.,-w*.2),vec3(w*.35,A*.5+2.,w*.3),q.t,n)||z;z=caja(r,ird,rd,c3+vec3(0,3.6,0),vec3(w,3.6,w),q.t,n)||z;}
   if(z){q.n=n;q.m=2;q.id=id;}
   if(A>78.&&caja(r,ird,rd,c3+vec3(1.,A+9.,0),vec3(.35,13.,.35),q.t,n)){q.n=n;q.m=5;q.id=id;q.a=A;}
   if(av>0.)for(int k=0;k<2;k++){vec3 g=h32(id*3.1+float(k)*9.7);if(g.x<.80){float sx=id.x==0.?-1.:1.;float hh=3.+g.y*6.;vec3 sc=vec3(c.x+sx*(w+1.7),13.+g.z*22.+hh,c.y+(float(k)-.5)*15.+g.y*4.);if(caja(r,ird,rd,sc,vec3(1.5,hh,.28),q.t,n)){q.n=n;q.m=3;q.id=id+vec2(float(k)*.37,g.x);vec3 p3=r+rd*q.t-sc;q.uv=vec2(p3.x*sign(-rd.z)*-1.,p3.y);q.a=hh;}}}
  }
  if(sd.x<sd.y){te=sd.x;sd.x+=dd.x;id.x+=s.x;}else{te=sd.y;sd.y+=dd.y;id.y+=s.y;} }
 return q;}
vec3 cielo(vec3 rd){float y=rd.y;vec3 c=mix(vec3(1.05,.27,.08),vec3(.26,.055,.17),sst(-.02,.17,y));c=mix(c,vec3(.022,.012,.060),sst(.10,.55,y));vec2 u=rd.xz/(max(y,.0)+.16);float n=fb2(u*vec2(1.1,3.4)+vec2(T*.03,3.),5);n=mix(.42,n,sst(.0,.06,y));c+=vec3(.85,.24,.16)*sst(.48,.78,n)*exp(-y*4.)*.75;c*=1.-.35*sst(.5,.2,n)*exp(-y*3.);float st=h2(floor(rd.xy/max(rd.z,.2)*260.));c+=step(.9975,st)*sst(.28,.6,y)*.6;return c;}
const vec3 LC=vec3(1.,.45,.14);
vec3 fach(vec3 p,H q,float t){vec3 h=h32(q.id+3.7);vec2 u=abs(q.n.x)>.5?p.zy:p.xy;if(q.n.y>.5){return vec3(.012,.011,.016)*(1.+n2s(p.xz*.7))+vec3(.9,.5,.2)*.05*step(.93,h2(floor(p.xz/5.)));}
 vec2 g=vec2(mix(2.1,3.6,h.y),3.5);vec2 c=u/g,i=floor(c),f=fract(c);float px=t*2.2/R.y;vec2 a=px/g+.02;vec2 m0=vec2(.14,.20);if(h.z>.7)m0=vec2(.03,.30);vec2 w=smoothstep(m0-a,m0+a,f)*smoothstep(m0-a,m0+a,1.-f);float win=w.x*w.y;
 vec3 z=h32(i+q.id*13.1+dot(abs(q.n),vec3(3,0,7)));float pr=mix(.16,.52,h.x);float on=step(1.-pr,z.x);float av=sst(.5,2.6,px/g.x);on=mix(on*(.35+1.5*z.y*z.y),pr*.72,av);win=mix(win,.5,av);
 vec3 cw=mix(vec3(1.,.52,.18),vec3(1.,.80,.50),z.z);if(z.z>.93)cw=vec3(.55,.80,1.);float cort=1.-.55*sst(.3,.0,f.y)*(1.-av)-.35*step(.5,fract(z.y*9.))*step(f.y,.62)*(1.-av);
 vec3 rr=normalize(p-ro);vec2 ua=abs(q.n.x)>.5?rr.zy:rr.xy;float dz=abs(dot(rr,q.n))+.05;vec2 f2=f*g;vec2 k2=vec2(ua.x>0.?g.x-f2.x:f2.x,ua.y>0.?g.y-f2.y:f2.y)/(abs(ua)+1e-3);float tb=3.4/dz;float ti=min(tb,min(k2.x,k2.y));float sue=ti==k2.y?(ua.y>0.?1.7:.45):ti==k2.x?.62:.85;vec2 pb=f2+ua*ti;float mue=ti==tb?(.55+.6*step(.5,h2(floor(pb*vec2(1.6,1.1))+i)))*(pb.y<1.3?.45:1.):1.;float inte=mix(sue*mue*exp(-ti*.10),.8,av);vec3 em=cw*on*win*cort*1.35*inte;vec3 alb=mix(vec3(.05,.036,.032),vec3(.03,.034,.045),h.y);
 float pil=sst(.10,.02,min(f.x,1.-f.x))*(1.-av);alb*=1.+.8*pil;
 if(p.y<7.2){vec2 k=vec2(u.x/6.,0);float id=floor(k.x),x=fract(k.x);vec3 e=h32(vec2(id,q.id.y*3.+q.id.x));vec3 cs=mix(vec3(1.,.62,.28),e.z>.6?vec3(1.,.18,.45):vec3(.25,.85,1.),step(.55,e.y));em=cs*(sst(.04,.10,x)*sst(.04,.10,1.-x)*sst(.4,.9,p.y)*sst(4.8,4.2,p.y)*(.7+.6*n2s(u*vec2(2.,1.4)+id*7.))*1.15*step(.2,e.x)+sst(5.1,5.3,p.y)*sst(6.6,6.4,p.y)*step(.25,h2(floor(u*vec2(1.5,1.2))))*1.5*step(.45,e.x));}
 vec3 L=cur.xyz-p;float d2=dot(L,L);float nl=max(dot(q.n,normalize(L)),0.);vec3 V=normalize(ro-p),Hh=normalize(V+normalize(L));em+=cur.w*LC*(alb*nl*3600./(d2+90.)+(win*.55+.1)*pow(max(dot(q.n,Hh),0.),70.)*900./(d2+80.));
 em+=alb*(vec3(1.,.40,.16)*1.5*exp(-p.y*.045)+vec3(.5,.18,.3)*.7);return em;}
vec3 rotulo(H q){vec3 h=h32(q.id*7.3);vec3 c=h.x<.3?vec3(1.,.10,.55):h.x<.55?vec3(.1,.85,1.):h.x<.8?vec3(1.,.42,.08):vec3(.35,1.,.55);vec2 b=vec2(1.5,q.a);vec2 d=b-abs(q.uv);float e=min(d.x,d.y);float mar=sst(.05,.12,e)*sst(.30,.22,e);float n=max(floor(q.a*2./2.3),1.);float y=(q.uv.y+q.a)/(2.*q.a)*n;vec2 g=vec2(q.uv.x/1.05,fract(y)*2.-1.);float s=floor(y)+q.id.y*40.+q.id.x;float k=0.;for(int i=0;i<5;i++){vec3 r=h32(vec2(s,float(i)*3.7));vec2 a=(floor(r.xy*3.)-1.)*.62,v=r.z<.5?vec2(.62,.075):vec2(.075,.62);vec2 z=abs(g-a*(r.z<.5?vec2(.0,1.):vec2(1.,.0)))-v;k=max(k,1.-sst(.0,.10,max(z.x,z.y)));}
 k*=sst(.95,.85,max(abs(g.x)*.95,abs(g.y)));float fl=h.y>.85?.3+.7*step(.35,h1(floor(T*14.)+h.x*90.)):1.;return c*(mar*2.2+k*2.8)*fl+c*.035;}
vec3 suelo(vec3 p,float t,out float mj){float av=sst(11.,10.6,abs(p.x));float zc=mod(p.z+P*.5,P)-P*.5,xc=mod(p.x+P*.5,P)-P*.5;float n=fb2(p.xz*.35,4);mj=sst(.36,.60,fb2(p.xz*.07+5.,3))*.75+.25;vec3 a=vec3(.020,.018,.020)*(.6+n);float px=t*2.2/R.y;float w=.09+px*.5;
 if(av>0.){float l=0.;float x=abs(p.x);l+=sst(w,w*.3,abs(x-.22))*.9;l+=sst(w,w*.3,abs(x-3.7))*step(.5,fract(p.z/9.));l+=sst(w,w*.3,abs(x-7.45));float cz=abs(abs(zc)-6.2);l+=sst(1.5,1.4,cz)*step(.5,fract(p.x/1.25))*step(x,7.3);l*=.55+.45*sst(.35,.6,n);a=mix(a,vec3(.30,.25,.20),min(l,1.)*.8);}
 else a*=1.6;vec3 L=cur.xyz-p;float d2=dot(L,L);vec3 c=a*(LC*cur.w*max(L.y,0.)/sqrt(d2)*5200./(d2+40.)+vec3(1.1,.45,.18)*1.4);
 float r=exp(-abs(abs(p.x)-9.5)*.35);c+=a*vec3(1.,.6,.3)*5.*r*(.5+.5*sin(p.z*.24));return c;}
vec3 coche(H q,vec3 rd,vec3 p){float l=q.a,x=q.uv.x,y=q.uv.y;float hh=h1(q.id.x*3.+q.id.y);vec3 b=hh>.72?vec3(.42,.19,.012):hh>.5?vec3(.30,.02,.02):hh>.3?vec3(.32,.34,.37):vec3(.03,.035,.05);bool cab=y>.43;vec3 n=q.n;float bis=0.;
 if(cab){bool te=n.y>.5;n=normalize(n+vec3(x*.35,0.,0.)+(te?vec3(x*.5,0,0):vec3(0,.55,0)));if(!te)b=vec3(.006);else b*=sst(.78,.70,abs(x))*.9+.1;}else{n=normalize(n+vec3(x*.45*n.y,0,0)+(n.y>.5?vec3(0,0,.12*sign(l)*sst(1.2,2.2,abs(l))):vec3(0,.25*sst(-.1,.4,y),0)));if(n.y>.6)b*=1.-.7*sst(.03,.0,abs(abs(x)-.72));if(q.n.y<.5&&y<-.12)b*=.12;}
 vec3 r=reflect(rd,n);r.y=abs(r.y);float F=.05+.95*pow(1.-max(dot(n,-rd),0.),4.);float ed=sst(.35,.1,abs(r.x))*.0+sst(.75,.95,abs(r.x));vec3 e=cielo(r)*.9+vec3(1.,.62,.28)*(.18+.5*step(.55,n2s(vec2(r.z*7.+p.z*.12,r.y*9.))))*sst(.25,.6,abs(r.x))*sst(.95,.3,r.y);
 float far=max(sst(26.,.0,length((cur.xyz-p)*vec3(1.,1.,.35)))*cur.w,0.);vec3 L=normalize(cur.xyz-p);vec3 c=b*(vec3(.20,.15,.17)+vec3(1.,.55,.22)*(.55*max(n.y,0.)+.25)+vec3(1.,.5,.15)*far*2.*max(dot(n,L),0.))+e*F*1.3+vec3(1.,.75,.45)*pow(max(dot(r,L),0.),40.)*cur.w*1.6;
 if(!cab){float s=sst(.30,.2,abs(abs(x)-.62))*sst(.13,.07,abs(y-.07));c+=s*(l>1.9?vec3(1.,.9,.7)*7.:l<-1.9?vec3(1.,.04,.02)*5.:vec3(0));if(l<-1.9)c+=vec3(1.,.04,.02)*.7*sst(.05,.0,abs(y-.10));if(abs(l)>1.9)c=mix(c,vec3(.6),.6*step(abs(x),.22)*step(abs(y+.13),.06));}
 else if(hh>.72&&q.n.y>.5)c+=vec3(1.,.8,.45)*1.6*step(abs(x),.32)*step(abs(l+.1),.10);
 return c;}
vec3 color(vec3 r,vec3 rd,H q,out float mj){vec3 p=r+rd*q.t;mj=0.;if(q.m==0)return cielo(rd);if(q.m==1)return suelo(p,q.t,mj);if(q.m==2)return fach(p,q,q.t);if(q.m==3)return rotulo(q);if(q.m==4)return coche(q,rd,p);return vec3(.02)+vec3(1.,.04,.02)*6.*sst(3.,.0,abs(p.y-q.a-20.))*(.5+.5*sin(T*3.+q.id.x));}
vec3 niebla(vec3 c,vec3 r,vec3 rd,float t){float b=.016;float k=.0030*exp(-r.y*b)*(abs(rd.y)<1e-4?t:(1.-exp(-t*rd.y*b))/(rd.y*b))+t*.00016;vec3 f=mix(vec3(.34,.105,.05),vec3(.10,.034,.085),sst(0.,120.,r.y+rd.y*t*.5));float q=max(dot(normalize(cur.xyz-r),rd),0.);f+=LC*.5*cur.w*pow(q,24.);return mix(f,c,exp(-max(k,0.)));}
void main(){vec3 rd=rayo(gl_FragCoord.xy);H q=traza(ro,rd,86);float mj;vec3 c=color(ro,rd,q,mj);float tm=q.t;vec3 p=ro+rd*q.t;
 if(q.m==1&&q.t<900.){vec2 e=vec2(n2s(p.xz*vec2(3.1,1.3))-.5,n2s(p.zx*2.3+9.)-.5)*.055+vec2(n2s(p.xz*13.)-.5,n2s(p.xz*13.+40.)-.5)*.03;vec3 n=normalize(vec3(e.x,1,e.y));vec3 rr=reflect(rd,n);rr.y=abs(rr.y);H z=traza(p+vec3(0,.02,0),rr,26);float d;vec3 k=color(p,rr,z,d);k+=estela(p,rr,z.t,1.2)*.8+luzcur(p,rr,z.t,2.4)*.5;float F=.06+.94*pow(1.-max(dot(-rd,n),0.),5.);c+=min(k,vec3(6.))*F*mj*1.5+min(k,vec3(3.))*.05*mj;}
 c=niebla(c,ro,rd,q.t);c+=estela(ro,rd,tm,1.2)+luzcur(ro,rd,tm,2.4);o=vec4(max(c,0.),q.t);}
