// ---------- Motor: render HDR, transiciones, bloom y acabado de cine ----------
const VS=`#version 300 es
void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(p*2.-1.,0,1);}`;
const FH=`#version 300 es
precision highp float;out vec4 O;uniform vec2 uRes;uniform sampler2D A,B,C,D;`;
const F_MIX=FH+`uniform float x;uniform int mode;uniform float asp;uniform vec3 tA,tB;
float h(vec2 p){uvec2 q=floatBitsToUint(p)*uvec2(1597334673U,3812015801U);uint n=q.x^(q.y+(q.x>>7));n=(n^(n>>15))*2246822519U;n=(n^(n>>13))*3266489917U;n^=n>>16;return float(n)*(1./4294967296.);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float h3(vec3 p){uvec3 q=uvec3(ivec3(floor(p))+32768)*uvec3(1597334673U,3812015801U,2798796415U);uint n=q.x^q.y^q.z;n=(n^(n>>15))*1597334673U;return float((n^(n>>13))*2654435769U)*(1./4294967295.);}
float n3(vec3 p){vec3 i=floor(p),f=p-i;f=f*f*(3.-2.*f);vec2 o=vec2(0,1);return mix(mix(mix(h3(i),h3(i+o.yxx),f.x),mix(h3(i+o.xyx),h3(i+o.yyx),f.x),f.y),mix(mix(h3(i+o.xxy),h3(i+o.yxy),f.x),mix(h3(i+o.xyy),h3(i+1.),f.x),f.y),f.z);}
float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*n(p);p=p*2.03+3.1;a*=.5;}return s;}
vec3 a(vec2 u){return texture(A,u).rgb;}vec3 b(vec2 u){return texture(B,u).rgb;}
void main(){vec2 u=gl_FragCoord.xy/uRes;vec3 c;
 if(mode==1){ // el espacio se pliega como una página
  vec2 p=vec2(u.x*asp,u.y);vec2 d=normalize(vec2(1.,-.38));float len=asp*1.0+.5;float r=.17;float e=x*x*(3.-2.*x);float X=mix(len+.25,-.75,e);float s=dot(p,d)+.38;float q=s-X;
  if(q>r){c=b(u)*(1.-.55*exp(-(q-r)*7.));}
  else{float th=q>0.?asin(q/r):0.;vec3 fr=vec3(0);bool back=false;float s2;
   if(q>0.){s2=X+(PI_-th)*r;}else{s2=X+PI_*r-q;}
   vec2 ub=(p+d*(s2-s));ub.x/=asp;bool inb=ub.x>0.&&ub.x<1.&&ub.y>0.&&ub.y<1.;
   if(inb){float l=q>0.?cos(th):1.;vec3 pg=a(ub);c=pg*.30+vec3(.55,.42,.30)*(.10+.42*pow(1.-l,1.5))+vec3(1.,.7,.4)*.55*exp(-abs(q-r*.92)*60.);}
   else if(q>0.){vec2 uf=(p+d*(X+th*r-s));uf.x/=asp;c=(uf.x<1.&&uf.y>0.&&uf.y<1.&&uf.x>0.)?a(uf)*(.35+.65*cos(th)):b(u)*.6;}
   else c=a(u)*(1.-.5*exp(q*5.));}
 }else if(mode==2){ // el universo se trocea en obleas de silicio
  vec2 g=vec2(24.*asp/2.39,10.);vec2 i=floor(u*g),f=fract(u*g)-.5;float d=length((i+.5)/g-.5);float t=clamp((x*1.9-d*1.1-.25*h(i))/.45,0.,1.);float an=t*3.14159;float cs=cos(an);float w=max(abs(cs),.02);
  if(abs(f.x)>.5*w)c=vec3(.004,.01,.002);else{vec2 v=vec2(f.x/w,f.y);vec2 uv=(i+v+.5)/g;c=cs>0.?a(uv):b(uv);c*=.4+.6*w;float ed=max(abs(v.x),abs(v.y));float on=step(.001,t)*step(t,.999);c+=vec3(.45,1.,.12)*on*(smoothstep(.44,.5,ed)*2.5+.6*(1.-w));}
 }else if(mode==3){ // el espacio se abre en dos mitades gemelas
  float e=x*x*(3.-2.*x);float w=.62*e*asp;vec2 p=vec2((u.x-.5)*asp,u.y-.5);p.x+=.035*(1.-e)*e*4.*(fb(vec2(u.y*7.,3.))-.5)*sign(p.x)*2.;float ap=abs(p.x);
  if(ap>w){vec2 v=vec2(sign(p.x)*(ap-w)/asp+.5,u.y);c=a(v);c+=mix(vec3(.3,.6,1.),vec3(1.,.3,.45),step(0.,p.x))*1.8*exp(-(ap-w)*26.)*step(.002,x);}
  else{float z=1.+.35*(1.-e);vec2 v=(u-.5)/z+.5;c=b(v)*(.3+.7*e);c+=vec3(.9,.9,1.)*2.4*exp(-(w-ap)*42.)*(1.-e);}
 }else if(mode==4){ // se derrite en tinta
  float e=x*x*(3.-2.*x);vec2 p=vec2(u.x*asp,u.y)*2.2;vec2 q=vec2(fb(p+x*1.4),fb(p+7.-x));float f=fb(p+q*3.2);float m=smoothstep(-.06,.06,e*1.3-.15-f);vec2 dv=(q-.5)*vec2(.9,1.2)*e;vec2 dw=(q-.5)*vec2(.9,1.2)*(1.-e);
  c=mix(a(clamp(u+dv,0.,1.)),b(clamp(u-dw,0.,1.)),m);float ed=exp(-abs(e*1.3-.15-f)*38.)*step(.01,x)*step(x,.99);c+=(.5+.5*cos(6.28*(f*3.+vec3(.0,.33,.6))))*ed*1.5;
 }else if(mode==5){ // zoom infinito a través del reflejo
  float e=x*x*x*(x*(x*6.-15.)+10.);vec2 v=u-.5;vec3 s=vec3(0),r=vec3(0);float j=h(gl_FragCoord.xy+x*17.);for(int i=0;i<20;i++){float k=(float(i)+j)/20.;s+=a(v*mix(1.,.10,e)*(1.-k*.16*e)+.5);r+=b(v*mix(.42,1.,e)*(1.-k*.18*(1.-e))+.5);}
  float d=length(v*vec2(asp,1.));float m=smoothstep(.0,.35,e*1.9-d*1.0-.1);c=mix(s,r,m)/20.;
 }else if(mode==7){ // atravesar una nube de nebulosa
  float en=smoothstep(0.,.42,x)*(1.-smoothstep(.58,1.,x));vec2 v=u-.5;vec3 s=vec3(0);vec3 tint=mix(tA,tB,smoothstep(.15,.85,x));
  float j=h(gl_FragCoord.xy+x*17.);float za=1.-.42*smoothstep(0.,.62,x)*smoothstep(0.,.62,x);if(x<.5){for(int i=0;i<12;i++){float k=(float(i)+j)/12.;s+=a(v*za*(1.-k*.10*x)+.5);}c=s/12.;}else c=b(u);if(abs(x-.5)<.09)c=mix(a(v*za+.5),b(u),smoothstep(.41,.59,x));
  vec3 rd=normalize(vec3(v.x*asp,v.y,.62));float zc=x*x*(3.-2.*x)*9.;float T=1.;vec3 f=vec3(0);vec3 L=vec3(.35,.45,zc+5.);
  for(int i=0;i<150;i++){float t=.35+(float(i)+j)*.0346;vec3 p=vec3(0.,0.,zc)+rd*t;float d0=n3(p*1.1)*.55+n3(p*2.3+5.)*.26+n3(p*4.9+2.)*.13+n3(p*10.1)*.06;float d=smoothstep(.76-.33*en,1.0-.33*en,d0);if(d>.003){vec3 l=normalize(L-p);float d1=n3((p+l*.35)*1.1)*.55+n3((p+l*.35)*2.3+5.)*.26+n3((p+l*.35)*4.9+2.)*.13+.03;float lt=clamp(.30+(d0-d1)*6.,.03,1.8);f+=T*d*mix(tint*tint*.22,tint*1.05+.10,lt*.6)*lt*.096;T*=exp(-d*.133);}}
  c=c*T+f;
 }else if(mode==8){ // un mundo oscuro pasa por delante de la cámara
  float e=x*x*(3.-2.*x);e=mix(x,e,.35);vec2 p=vec2((u.x-.5)*asp,u.y-.5);p=mat2(.94,-.34,.34,.94)*p;float R=1.02;float ext=R+.62*max(asp,.9);vec2 C=vec2(mix(-ext,ext,e),-.12);vec2 q=p-C;float r=length(q)/R;
  if(r<1.){float z=sqrt(1.-r*r);vec3 n=vec3(q/R,z);vec3 s=n*3.2+vec3(e*1.2,0.,0.);float t0=n3(s*1.7)*.5+n3(s*3.9)*.25+n3(s*8.3)*.13+n3(s*17.)*.07+n3(s*35.)*.04;float t1=n3((s+vec3(-.03,0,0))*1.7)*.5+n3((s+vec3(-.03,0,0))*3.9)*.25+n3((s+vec3(-.03,0,0))*8.3)*.13+n3((s+vec3(-.03,0,0))*17.)*.07+n3((s+vec3(-.03,0,0))*35.)*.04;
   float nl=dot(n,normalize(vec3(-.86,.28,.22)));float lit=smoothstep(-.02,.9,nl+(t0-t1)*7.);c=vec3(.40,.31,.24)*(t0*t0*2.6)*lit*1.15+vec3(.006,.008,.014);float rim=smoothstep(-.35,.6,nl);c+=vec3(.35,.60,1.)*pow(r,26.)*rim*.55;float cv=smoothstep(1.,1.-.0035,r);c=mix(q.x>0.?a(u):b(u),c,cv);}
  else{c=q.x>0.?a(u):b(u);float nl=dot(q/length(q),normalize(vec2(-.93,.22)));c+=vec3(.35,.60,1.)*exp(-(r-1.)*70.)*smoothstep(-.3,.6,nl)*.55;}
 }else if(mode==9){ // la luz de una estrella lo inunda todo
  float e=smoothstep(0.,1.,x);vec2 v=u-.5;float j=h(gl_FragCoord.xy+x*17.);vec3 s=vec3(0);float p=1.-abs(2.*x-1.);float z=x<.5?1.-.5*pow(x*2.,2.):1.;for(int i=0;i<16;i++){float k=(float(i)+j)/16.;vec2 w=v*z*(1.-k*.30*p*p)+.5;s+=x<.5?a(w):b(w);}c=s/16.;float d=length(v*vec2(asp,1.));float an=atan(v.y,v.x*asp);float ray=.6+.8*n3(vec3(cos(an)*5.,sin(an)*5.,x*2.));float g=pow(p,4.);c*=1.+2.5*g;c+=vec3(1.,.93,.84)*(g*4.*exp(-d*(3.6-3.2*g)*1.6)*ray+pow(p,9.)*5.);
 }else if(mode==6){float e=smoothstep(0.,1.,x);vec2 v=u-.5;vec3 s=vec3(0);float j=h(gl_FragCoord.xy+x*17.);for(int i=0;i<40;i++){float k=((float(i)+j)/40.-.5)*.26*(1.-abs(2.*e-1.));s+=mix(a(vec2(clamp(u.x+k-.0,0.,1.),u.y)),b(vec2(clamp(u.x+k,0.,1.),u.y)),smoothstep(.35,.65,e));}c=s/40.*(1.+.8*(1.-abs(2.*e-1.)));
 }else c=a(u);
 O=vec4(min(c,vec3(60.)),1);}`.replace(/PI_/g,'3.14159265');
const F_DN=FH+`uniform float first;void main(){vec2 u=gl_FragCoord.xy/uRes,p=.5/uRes;vec3 c=vec3(0);c+=texture(A,u).rgb*4.;c+=texture(A,u+vec2(-p.x,-p.y)*1.6).rgb+texture(A,u+vec2(p.x,-p.y)*1.6).rgb+texture(A,u+vec2(-p.x,p.y)*1.6).rgb+texture(A,u+p*1.6).rgb;c/=8.;
 if(first>.5){float l=max(c.r,max(c.g,c.b));c*=smoothstep(.35,1.6,l);c=min(c,vec3(14.));}O=vec4(c,1);}`;
const F_UP=FH+`uniform float w;void main(){vec2 u=gl_FragCoord.xy/uRes,p=1./uRes;vec3 c=vec3(0);for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++)c+=texture(A,u+vec2(x,y)*p*1.0).rgb*float((2-abs(x))*(2-abs(y)));O=vec4(texture(B,u).rgb+c/16.*w,1);}`;
const F_ST=FH+`void main(){vec2 u=gl_FragCoord.xy/uRes;vec3 c=vec3(0);float s=0.;for(int i=-60;i<=60;i++){float w=exp(-abs(float(i))*.044);vec3 t=texture(A,u+vec2(float(i)*.005,0)).rgb;float l=max(t.r,max(t.g,t.b));c+=t*smoothstep(1.2,5.,l)*w;s+=w;}O=vec4(c/s,1);}`;
const F_FIN=FH+`uniform float gho,tsh,fade,flash,seed,ca,cursor,horizon,cx,big;uniform vec3 fcol;
vec3 aces(vec3 x){const mat3 m=mat3(.59719,.076,.0284,.35458,.90834,.13383,.04823,.01566,.83777),q=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602);x=m*x;x=(x*(x+.0245786)-.000090537)/(x*(.983729*x+.4329510)+.238081);return q*x;}
float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
void main(){vec2 u=gl_FragCoord.xy/uRes;vec2 v=u-.5;float r2=dot(v,v);vec2 o=v*r2*ca;
 vec3 c=vec3(texture(A,u+o).r,texture(A,u).g,texture(A,u-o).b);vec3 bl=texture(B,u).rgb;c+=bl*.034;c+=texture(C,u).rgb*vec3(.55,.75,1.25)*.35;
 // fantasmas de lente
 vec2 g=-v;for(int i=1;i<4;i++){float s=.35*float(i)+.15;vec2 gm=smoothstep(vec2(.5),vec2(.40),abs(g*s));vec3 q=texture(B,g*s+.5).rgb*gm.x*gm.y*gho;c+=max(q-6.,0.)*.006*(i==1?vec3(1.,.5,.3):i==2?vec3(.3,.8,1.):vec3(.7,.4,1.));}
 c*=1.-r2*.85;c=c*fade+fcol*flash;c=aces(c*1.25);c=pow(max(c,0.),vec3(1./2.2));c=mix(c,c*c*(3.-2.*c),.22);
 // apertura: el cursor de texto se convierte en horizonte
 if(cursor>0.){vec2 p=vec2(v.x*uRes.x/uRes.y,v.y);float e=horizon*horizon*(3.-2.*horizon);float wd=mix(.0085,1.6,e*e),ht=mix(.030,.0012,smoothstep(0.,.35,horizon));if(cx>0.){p.x-=cx*uRes.x/uRes.y*(1.-smoothstep(0.,.4,big));float sb=smoothstep(.1,.45,big);wd=mix(.0042,.0012,sb);ht=mix(.017,.0012,sb);e=0.;float bd=length(p),bg=pow(smoothstep(.4,1.,big),3.);c+=vec3(.55,.75,1.)*(sb*.0011/(bd+.004)*(1.+3.*big)+sb*.10*exp(-abs(p.y)*220.)*exp(-abs(p.x)*mix(14.,3.,big)))+vec3(.95,.97,1.)*bg*(3.*exp(-bd*mix(16.,.5,bg))+bg);}vec2 q=abs(p-vec2(0.,mix(0.,-.03,e)))-vec2(wd,ht);float d=length(max(q,0.));c+=cursor*(vec3(1.,.93,.86)*smoothstep(.0015,.0,d)+mix(vec3(1.,.48,.24),vec3(.4,.6,1.),step(.0001,cx))*.30*exp(-d*24.)+vec3(.3,.5,1.)*.14*exp(-d*7.)*e);}
 c*=1.-.62*tsh*exp(-pow(length((u-vec2(.12,uRes.y>uRes.x?.26:.16))*(uRes.y>uRes.x?vec2(1.5,4.6):vec2(2.6))),2.)*2.2);vec4 t=texture(D,vec2(u.x,1.-u.y));c=c*(1.-t.a*.0)+t.rgb*1.0*(1.-c*.35);
 c+=(h(gl_FragCoord.xy+seed*17.3)-.5)*.028*(1.-.5*c);O=vec4(c,1);}`;
const UT=[[.95,.58,.34],[.42,.72,.72],[.45,.80,.35],[.62,.45,.85],[.60,.42,.80]],TINT={luna:[.45,.68,.70],astra:[.90,.72,.55],gemini:[.62,.50,.85],galaxy:[.42,.50,.85],storm:[.50,.50,.80]};
class Engine{
 constructor(cv,opt={}){this.cv=cv;this.o=Object.assign({sky:512,scale:1},opt);const g=this.g=cv.getContext('webgl2',{preserveDrawingBuffer:!!opt.offline,alpha:false,antialias:false,powerPreference:'high-performance'});if(!g||!g.getExtension('EXT_color_buffer_float'))throw Error('webgl2');g.getExtension('OES_texture_float_linear');g.bindVertexArray(g.createVertexArray());
  this.P={};this.sk={};this.post={mix:this.prog(F_MIX),dn:this.prog(F_DN),up:this.prog(F_UP),st:this.prog(F_ST),fin:this.prog(F_FIN)};this.tc=document.createElement('canvas');this.tt=g.createTexture();}
 prog(fs,wait=true){const g=this.g,p=g.createProgram();const mk=(t,s)=>{const x=g.createShader(t);g.shaderSource(x,s);g.compileShader(x);g.attachShader(p,x);return x;};mk(g.VERTEX_SHADER,VS);const f=mk(g.FRAGMENT_SHADER,fs);g.linkProgram(p);const o={p,f,u:{}};if(wait)this.done(o);return o;}
 done(o){const g=this.g;if(o.ok)return o;if(!g.getProgramParameter(o.p,g.LINK_STATUS))throw Error((g.getShaderInfoLog(o.f)||'')+(g.getProgramInfoLog(o.p)||''));const n=g.getProgramParameter(o.p,g.ACTIVE_UNIFORMS);for(let i=0;i<n;i++){const a=g.getActiveUniform(o.p,i);o.u[a.name]=[g.getUniformLocation(o.p,a.name),a.type];}o.ok=1;return o;}
 shot(n){return this.P[n]||(this.P[n]=this.prog(S[n].src,false));}
 rt(w,h){const g=this.g,t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);g.texImage2D(g.TEXTURE_2D,0,g.RGBA16F,w,h,0,g.RGBA,g.HALF_FLOAT,null);for(const k of[g.TEXTURE_MIN_FILTER,g.TEXTURE_MAG_FILTER])g.texParameteri(g.TEXTURE_2D,k,g.LINEAR);for(const k of[g.TEXTURE_WRAP_S,g.TEXTURE_WRAP_T])g.texParameteri(g.TEXTURE_2D,k,g.CLAMP_TO_EDGE);const f=g.createFramebuffer();g.bindFramebuffer(g.FRAMEBUFFER,f);g.framebufferTexture2D(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0,g.TEXTURE_2D,t,0);return{t,f,w,h};}
 size(w,h){const g=this.g;if(this.w===w&&this.h===h)return;const kill=r=>{if(r){g.deleteTexture(r.t);g.deleteFramebuffer(r.f);}};[this.A,this.B,this.M,this.S,...(this.dn||[]),...(this.up||[])].forEach(kill);this.w=w;this.h=h;this.cv.width=w;this.cv.height=h;const s=this.o.scale,sw=Math.round(w*s),sh=Math.round(h*s);this.A=this.rt(sw,sh);this.B=this.rt(sw,sh);this.M=this.rt(w,h);this.dn=[];this.up=[];let a=w,b=h;for(let i=0;i<7;i++){a=Math.max(2,a>>1);b=Math.max(2,b>>1);this.dn.push(this.rt(a,b));this.up.push(this.rt(a,b));}this.S=this.rt(w>>2,h>>2);this.tc.width=w;this.tc.height=h;this.txtKey=null;}
 draw(o,rt,U,blend){const g=this.g;this.done(o);g.useProgram(o.p);g.bindFramebuffer(g.FRAMEBUFFER,rt?rt.f:null);const w=rt?rt.w:this.w,h=rt?rt.h:this.h;g.viewport(0,0,w,h);let un=0;U=Object.assign({uRes:[w,h]},U);for(const k in U){const l=o.u[k];if(!l)continue;const v=U[k];if(l[1]===g.SAMPLER_2D||l[1]===g.SAMPLER_CUBE){g.activeTexture(g.TEXTURE0+un);g.bindTexture(l[1]===g.SAMPLER_2D?g.TEXTURE_2D:g.TEXTURE_CUBE_MAP,v);g.uniform1i(l[0],un++);}else if(l[1]===g.INT)g.uniform1i(l[0],v);else if(Array.isArray(v))v.length===2?g.uniform2f(l[0],...v):g.uniform3f(l[0],...v);else g.uniform1f(l[0],v);}
  if(blend){g.enable(g.BLEND);g.blendColor(0,0,0,blend);g.blendFunc(g.CONSTANT_ALPHA,g.ONE_MINUS_CONSTANT_ALPHA);}g.drawArrays(g.TRIANGLES,0,3);g.disable(g.BLEND);}
 // hornea la nebulosa de un universo por teselas; yield entre pasos
 *bake(u){if(this.sk[u])return;const g=this.g,n=this.o.sky,b=this.bk||(this.bk=this.prog(BAKE)),t=g.createTexture();g.bindTexture(g.TEXTURE_CUBE_MAP,t);g.texStorage2D(g.TEXTURE_CUBE_MAP,Math.log2(n)+1,g.RGBA16F,n,n);g.texParameteri(g.TEXTURE_CUBE_MAP,g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR);g.texParameteri(g.TEXTURE_CUBE_MAP,g.TEXTURE_MAG_FILTER,g.LINEAR);const f=g.createFramebuffer();
  for(let i=0;i<6;i++)for(let y=0;y<4;y++){g.bindFramebuffer(g.FRAMEBUFFER,f);g.framebufferTexture2D(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0,g.TEXTURE_CUBE_MAP_POSITIVE_X+i,t,0);g.enable(g.SCISSOR_TEST);g.scissor(0,y*n/4,n,n/4);this.draw(b,{f,w:n,h:n},{uFace:i,uUni:u});g.disable(g.SCISSOR_TEST);yield;}
  g.bindTexture(g.TEXTURE_CUBE_MAP,t);g.generateMipmap(g.TEXTURE_CUBE_MAP);g.deleteFramebuffer(f);this.sk[u]=t;}
 bakeAll(u){for(const _ of this.bake(u));}
 scene(n,rt,t,q){const s=S[n],N=q.spp||1;for(let i=0;i<N;i++){const jx=N>1||q.jit?((i*.7548776662+(q.seed||0)*.31)%1)-.5:0,jy=N>1||q.jit?((i*.5698402910+(q.seed||0)*.17)%1)-.5:0;this.draw(this.shot(n),rt,{uT:t+(N>1?(i/N-.5)*(q.shut||0):0),uDur:DUR[n],uSky:this.sk[s.uni],uUni:s.uni,uJit:[jx,jy],uM:q.m||[0,0],uSeed:(q.seed||0)*N+i,uBeat:q.beat||0},i?1/(i+1):0);}}
 text(key,fn){if(this.txtKey===key)return;this.txtKey=key;const c=this.tc.getContext('2d');c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,this.w,this.h);fn(c,this.w,this.h);const g=this.g;g.bindTexture(g.TEXTURE_2D,this.tt);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,this.tc);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR);for(const k of[g.TEXTURE_WRAP_S,g.TEXTURE_WRAP_T])g.texParameteri(g.TEXTURE_2D,k,g.CLAMP_TO_EDGE);}
 // f: {a,ta,b,tb,mode,x,fade,flash,fcol,cursor,horizon,q}
 frame(f){const p=this.post,q=f.q||{};if(f.a)this.scene(f.a,this.A,f.ta,q);if(f.b)this.scene(f.b,this.B,f.tb,q);
  this.draw(p.mix,this.M,{A:this.A.t,B:(f.b?this.B:this.A).t,x:f.x||0,mode:f.b?f.mode:0,tA:TINT[f.a]||UT[(S[f.a]||{}).uni||0],tB:TINT[f.b]||UT[(S[f.b]||{}).uni||0],asp:this.w/this.h});
  let s=this.M;for(let i=0;i<7;i++){this.draw(p.dn,this.dn[i],{A:s.t,first:i?0:1});s=this.dn[i];}
  this.draw(p.up,this.up[5],{A:this.dn[6].t,B:this.dn[5].t,w:1.});for(let i=4;i>=0;i--)this.draw(p.up,this.up[i],{A:this.up[i+1].t,B:this.dn[i].t,w:1.});
  this.draw(p.st,this.S,{A:this.dn[1].t});
  this.draw(p.fin,null,{A:this.M.t,B:this.up[0].t,C:this.S.t,D:this.tt,gho:f.gho??1,fade:f.fade??1,flash:f.flash||0,fcol:f.fcol||[1,1,1],seed:q.seed||0,ca:.006,tsh:this.tsh||0,cursor:f.cursor||0,horizon:f.horizon||0,cx:f.cx||0,big:f.big||0});}
}
