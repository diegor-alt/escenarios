// Motor de motion: WebGL2, cámara 3D, cristal, partículas, transiciones y revelado.
// Unidades: 1 = 1 px en z=0; origen en el centro; y hacia abajo.
const W=1080,H=1920,PI=Math.PI,cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,u)=>a+(b-a)*u,R=(a,b,t)=>cl((t-a)/(b-a)),
ss=x=>(x=cl(x),x*x*(3-2*x)),eo=x=>1-Math.pow(1-cl(x),4),ex=x=>x<=0?0:x>=1?1:1-Math.pow(2,-10*x)*(1-x),ei=x=>Math.pow(cl(x),3),io=x=>(x=cl(x),x<.5?8*x**4:1-8*(1-x)**4),
mu=(t,k=6)=>{t=cl(t);return t>=1?1:1-Math.exp(-6*t)*Math.cos(k*t)*(1-t)},rnd=i=>{const x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)},fr=x=>x-Math.floor(x);
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255),C=(h,k=1)=>typeof h==='string'?hex(h).map(v=>v*k):h.map(v=>v*k);
const cv=document.getElementById('gl'),gl=cv.getContext('webgl2',{antialias:false,alpha:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});
gl.getExtension('EXT_color_buffer_float');gl.getExtension('OES_texture_float_linear');
// ── matrices ──
const m4={mul(a,b){const o=new Float32Array(16);for(let c=0;c<4;c++)for(let r=0;r<4;r++){let s=0;for(let k=0;k<4;k++)s+=a[k*4+r]*b[c*4+k];o[c*4+r]=s}return o},
tr:(x,y,z)=>new Float32Array([1,0,0,0,0,1,0,0,0,0,1,0,x,y,z,1]),sc:(x,y,z)=>new Float32Array([x,0,0,0,0,y,0,0,0,0,z,0,0,0,0,1]),
rx(a){const c=Math.cos(a),s=Math.sin(a);return new Float32Array([1,0,0,0,0,c,s,0,0,-s,c,0,0,0,0,1])},ry(a){const c=Math.cos(a),s=Math.sin(a);return new Float32Array([c,0,-s,0,0,1,0,0,s,0,c,0,0,0,0,1])},rz(a){const c=Math.cos(a),s=Math.sin(a);return new Float32Array([c,s,0,0,-s,c,0,0,0,0,1,0,0,0,0,1])},
trs(o){let m=m4.tr(o.x||0,o.y||0,o.z||0);if(o.ry)m=m4.mul(m,m4.ry(o.ry));if(o.rx)m=m4.mul(m,m4.rx(o.rx));if(o.rz)m=m4.mul(m,m4.rz(o.rz));const s=o.s??1;if(s!==1||o.sx||o.sy)m=m4.mul(m,m4.sc(s*(o.sx??1),s*(o.sy??1),s));return m}};
const DIS=2637;let VP,VM,pila=[];
function camara(o={}){const f=DIS,n=20,z=60000;const P=new Float32Array([2*f/W,0,0,0,0,-2*f/H,0,0,0,0,-(z+n)/(z-n),-1,0,0,-2*z*n/(z-n),0]);let V=m4.tr(0,0,-DIS/(o.zoom||1));if(o.rz)V=m4.mul(V,m4.rz(o.rz));if(o.rx)V=m4.mul(V,m4.rx(o.rx));if(o.ry)V=m4.mul(V,m4.ry(o.ry));V=m4.mul(V,m4.tr(-(o.x||0),-(o.y||0),-(o.z||0)));VM=V;VP=m4.mul(P,V)}
const grupo=(o,f)=>{const a=VP,b=VM,m=m4.trs(o);VP=m4.mul(VP,m);VM=m4.mul(VM,m);f();VP=a;VM=b};
// ── programas ──
const VS=`#version 300 es
in vec2 q;out vec2 v;void main(){v=q;gl_Position=vec4(q*2.-1.,0.,1.);}`;
const LIB=`#version 300 es
precision highp float;precision highp sampler2D;in vec2 v;out vec4 o;uniform vec2 R;uniform float t;
float h1(float n){return fract(sin(n*127.1+3.7)*43758.5453);}float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}vec2 h22(vec2 p){float n=h2(p);return vec2(n,h2(p+n+7.1));}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+1.),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n2(p);p=mat2(1.6,1.2,-1.2,1.6)*p+3.1;a*=.5;}return s;}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float rayos(vec2 p){float a=atan(p.y,p.x),r=length(p),k=floor(a/.5235988+.5),d=a-k*.5235988;float l=.86+.14*sin(k*2.6+1.);vec2 q=vec2(cos(d),sin(d))*r;return max(length(vec2(max(q.x-l,0.)+min(q.x,0.),q.y))-.066+.022*q.x,-r-1.);}
`;
const pgs={};function prog(id,fs,vs=VS){if(pgs[id])return pgs[id];const S=(ty,s)=>{const x=gl.createShader(ty);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw Error(id+': '+gl.getShaderInfoLog(x));return x};const p=gl.createProgram();gl.attachShader(p,S(gl.VERTEX_SHADER,vs));gl.attachShader(p,S(gl.FRAGMENT_SHADER,fs));gl.bindAttribLocation(p,0,'q');gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(id+': '+gl.getProgramInfoLog(p));const u={};for(let i=0,n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i<n;i++){const a=gl.getActiveUniform(p,i),k=a.name.replace('[0]','');u[k]={l:gl.getUniformLocation(p,a.name),t:a.type}}return pgs[id]={p,u}}
let act=null,unidad=0;function usa(P){if(act!==P){gl.useProgram(P.p);act=P}unidad=0}
function pon(P,o){for(const k in o){const u=P.u[k];if(!u)continue;const v=o[k];switch(u.t){case gl.FLOAT:gl.uniform1f(u.l,v);break;case gl.INT:case gl.BOOL:gl.uniform1i(u.l,v);break;case gl.FLOAT_VEC2:gl.uniform2f(u.l,v[0],v[1]);break;case gl.FLOAT_VEC3:gl.uniform3f(u.l,v[0],v[1],v[2]);break;case gl.FLOAT_VEC4:gl.uniform4f(u.l,v[0],v[1],v[2],v[3]);break;case gl.FLOAT_MAT4:gl.uniformMatrix4fv(u.l,false,v);break;case gl.SAMPLER_2D:gl.activeTexture(gl.TEXTURE0+unidad);gl.bindTexture(gl.TEXTURE_2D,v||VACIA);gl.uniform1i(u.l,unidad++);break}}}
const cuad=gl.createVertexArray();gl.bindVertexArray(cuad);{const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,1,1]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0)}
const tira=()=>gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
const VACIA=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,VACIA);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(4));
function fbo(w,h,mip){const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);const n=mip?Math.floor(Math.log2(Math.max(w,h)))+1:1;gl.texStorage2D(gl.TEXTURE_2D,n,gl.RGBA16F,w,h);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,mip?gl.LINEAR_MIPMAP_LINEAR:gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);const f=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,t,0);return{t,f,w,h,mip}}
let dst=null;function a(F){dst=F;gl.bindFramebuffer(gl.FRAMEBUFFER,F?F.f:null);gl.viewport(0,0,F?F.w:W,F?F.h:H)}
const mips=F=>{gl.bindTexture(gl.TEXTURE_2D,F.t);gl.generateMipmap(gl.TEXTURE_2D)};
const mezcla=k=>{if(k==='no')gl.disable(gl.BLEND);else{gl.enable(gl.BLEND);if(k==='suma')gl.blendFunc(gl.ONE,gl.ONE);else gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA)}};
// ── texturas de lienzo ──
function lienzo(w,h,f,k=1){const c=document.createElement('canvas');c.width=Math.ceil(w*k);c.height=Math.ceil(h*k);const x=c.getContext('2d');x.scale(k,k);x.textBaseline='alphabetic';f&&f(x,w,h);return{c,x,w,h,k}}
function sube(L,T){const t=T||gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,L.c||L);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);t.w=L.w||L.naturalWidth||L.width;t.h=L.h||L.naturalHeight||L.height;return t}
const _t={};const tex=(id,w,h,f,k=1)=>_t[id]||(_t[id]=sube(lienzo(w,h,f,k)));
// ── panel y letra ──
const VSP=`#version 300 es
in vec2 q;out vec2 v;out vec2 P;uniform mat4 M;uniform vec2 sz;uniform float mg;void main(){P=(q-.5)*(sz+2.*mg);v=P/sz+.5;gl_Position=M*vec4(P,0.,1.);}`;
const FSP=`#version 300 es
precision highp float;precision highp sampler2D;in vec2 v,P;out vec4 o;uniform vec2 sz,R;uniform float r,al,blur,add,vid,bw,hal,som,luz,bri,cort,fa,suave,lum;uniform vec4 uv,c0,c1,bor;uniform vec3 tin,tf;uniform sampler2D T,B,D;uniform int pan;
float sd(vec2 p,vec2 b,float r){vec2 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,q.y),0.)-r;}
vec4 lee(vec2 u){if(any(lessThan(u,vec2(0.)))||any(greaterThan(u,vec2(1.))))return vec4(0.);return texture(T,mix(uv.xy,uv.zw,u));}
vec4 tx(vec2 u){if(blur<.6)return lee(u);vec2 ts=vec2(textureSize(T,0))*(uv.zw-uv.xy);float l=log2(max(blur*.5*ts.x/sz.x,1.));vec4 s=vec4(0.);float w=0.;for(int i=0;i<13;i++){float a=float(i)*2.4,d=sqrt(float(i)/13.);vec2 q=u+vec2(cos(a),sin(a))*d*blur*1.5/sz;float g=exp(-d*d*1.6);if(all(greaterThan(q,vec2(0.)))&&all(lessThan(q,vec2(1.))))s+=g*textureLod(T,mix(uv.xy,uv.zw,q),l);w+=g;}return s/w;}
void main(){vec4 c;if(pan==0){c=tx(v);if(lum>.5){float l=max(c.r,max(c.g,c.b));c.a=mix(c.a,l,1.);}c.rgb*=tin;if(cort<1.)c*=smoothstep(cort+.02,cort-.02,v.x);c.a*=1.-add;o=c*al;return;}
float d=sd(P,sz*.5,r),aa=max(fwidth(d),.7)+suave,in_=smoothstep(aa,-aa,d);vec2 e=vec2(1.5,0.);vec2 n=vec2(sd(P+e.xy,sz*.5,r)-sd(P-e.xy,sz*.5,r),sd(P+e.yx,sz*.5,r)-sd(P-e.yx,sz*.5,r));n/=max(length(n),1e-4);
vec4 f=mix(c0,c1,clamp(dot(v-.5,normalize(vec2(.6,1.)))+.5,0.,1.));f=vec4(f.rgb*f.a,f.a);
if(vid>0.){vec2 s=gl_FragCoord.xy/R;vec3 g=texture(D,s).rgb;if(d>-120.){float k=exp(d/26.);vec2 w=vec2(n.x,-n.y)*k;vec3 e2=vec3(texture(B,s-w*.055).r,texture(B,s-w*.067).g,texture(B,s-w*.079).b);g=mix(g,e2,min(1.,k*1.6));}g=g*1.12+.018;f=vec4(mix(g,f.rgb/max(f.a,1e-3),f.a*.8),1.)*vid+f*(1.-vid);}
f*=fa;c=f;vec4 q=tx(v);q.rgb*=tf;c=q+c*(1.-q.a);
if(bri>-1.){float b=exp(-pow((dot(v-.5,vec2(1.,.45))-bri)/.11,2.));c.rgb+=b*.30*bor.rgb;}
c*=in_;float an=atan(n.y,n.x),lz=.30+1.1*pow(.5+.5*cos(an-luz),3.)+.45*pow(.5+.5*cos(an-luz+3.14159),6.);
float li=smoothstep(aa,-aa,abs(d+bw)-bw);c.rgb+=bor.rgb*bor.a*lz*(li*1.25+.32*in_*exp(d/22.));c.a=max(c.a,li*min(1.,bor.a)*.6);
if(d>-1.){float ex=1.-in_;c.rgb+=bor.rgb*hal*lz*ex*(.55*exp(-d/16.)+.45*exp(-d/70.));c.a+=ex*som*exp(-max(d,0.)/60.)*(1.-c.a);}
c.a*=1.-add;o=c*al;}`;
let fondoTex=null,fondoBor=null;
function quad(o){const P=prog('panel',FSP,VSP);usa(P);const M=o.M||m4.mul(VP,m4.trs(o)),pan=o.pan?1:0,bo=o.borde||[0,0,0,0];pon(P,{M,sz:[o.w,o.h],mg:pan?(o.halo?240:o.sombra?200:4):(o.blur?o.blur*2:0),R:[W,H],r:o.r??40,al:o.a??1,blur:o.blur||0,add:o.add||0,vid:o.vidrio||0,bw:o.bw??1.5,hal:o.halo||0,som:o.sombra||0,luz:o.luz??-2.2,bri:o.brillo??-2,cort:o.corte??2,fa:o.fa??1,suave:o.suave||0,lum:o.lum||0,uv:o.uv||[0,0,1,1],c0:o.c0||[0,0,0,0],c1:o.c1||o.c0||[0,0,0,0],bor:bo,tin:o.tin||[1,1,1],tf:o.tin||[1,1,1],T:o.tex,B:fondoTex,D:fondoBor,pan});mezcla();gl.bindVertexArray(cuad);tira()}
const panel=o=>quad({pan:1,...o}),imagen=o=>quad({...o,w:o.w||o.tex.w,h:o.h||o.tex.h});
// ── letras: atlas por cadena ──
const _at={};function atlas(s,font,ls=0){const id=s+'|'+font+'|'+ls;if(_at[id])return _at[id];const px=+font.match(/(\d+)px/)[1],m=lienzo(8,8).x;m.font=font;m.fontKerning='normal';const pad=px*.22,L=[];let x=0;for(let i=0;i<s.length;i++){const w0=m.measureText(s.slice(0,i)).width,w1=m.measureText(s.slice(0,i+1)).width;L.push({c:s[i],x:w0+ls*i,w:Math.max(1,w1-w0)})}const tot=L.length?L[L.length-1].x+L[L.length-1].w:0,hh=px*1.5;let X=0,Y=0,mx=0;L.forEach(l=>{const cw=l.w+2*pad;if(X+cw>4000){X=0;Y+=hh}l.u=X;l.v=Y;l.cw=cw;X+=cw;mx=Math.max(mx,X)});const T=lienzo(mx||4,Y+hh,x=>{x.font=font;x.fillStyle='#fff';L.forEach(l=>{x.save();x.beginPath();x.rect(l.u,l.v,l.cw,hh);x.clip();x.fillText(l.c,l.u+pad,l.v+px*1.08);x.restore()})});const t=sube(T);L.forEach(l=>{l.uv=[l.u/T.c.width,l.v/T.c.height,(l.u+l.cw)/T.c.width,(l.v+hh)/T.c.height]});return _at[id]={t,L,w:tot,px,hh,pad}}
// texto({s,f,x,y,...}, (i,n,l)=>transformación por letra)
function texto(o,f){const A=atlas(o.s,o.f,o.ls||0),k=o.k||1,al=o.al||'c',x0=al==='c'?-A.w/2:al==='d'?-A.w:0,n=A.L.length;grupo({x:o.x||0,y:o.y||0,z:o.z||0,rx:o.rx,ry:o.ry,rz:o.rz,s:(o.s_||1)*k},()=>{for(let i=0;i<n;i++){const l=A.L[i];if(l.c===' ')continue;const q=f?f(i,n,l,A):{};if(q===null||q.a<=.002)continue;const cx=x0+l.x+l.w/2;const M=m4.mul(VP,m4.trs({x:cx+(q.x||0),y:(q.y||0),z:q.z||0,rx:q.rx,ry:q.ry,rz:q.rz,s:q.s??1,sx:q.sx,sy:q.sy}));quad({M,w:l.cw,h:A.hh,tex:A.t,uv:l.uv,a:(o.a??1)*(q.a??1),blur:(q.blur||0)+(o.blur||0),tin:q.c||o.c||[1,1,1],add:q.add??o.add??0})}});return A}
const ancho=(s,f,ls=0)=>atlas(s,f,ls).w;
// ── fondos ──
const FON={},FCAB=LIB+`uniform vec3 p0,p1,p2;uniform vec4 A,Q;uniform sampler2D T;vec3 ramp(float x){x=max(x,0.);vec3 c=p0*smoothstep(0.,.42,x);c=mix(c,p1,smoothstep(.28,.78,x));c=mix(c,p2,smoothstep(.72,1.25,x));return c*min(1.,x*1.6);}
`;
const fondoDef=(id,s)=>FON[id]=s;
const PAL={ambar:['#7a2100','#f08a05','#ffe27a'],barro:['#5c1606','#e2602f','#ffd9b8'],azul:['#040a5e','#1546ff','#9fd4ff'],cian:['#003246','#06b6e8','#d8fbff'],violeta:['#2a0a5e','#a23bff','#ffd0ff'],acero:['#15181d','#7d8894','#ffffff'],verde:['#003a1e','#0fd176','#d8ffe9'],carmesi:['#3f0010','#d01033','#ffc2b0'],rosa:['#5a0638','#ff3f8e','#ffe0d0'],hielo:['#0a1c38','#5aa9ff','#ffffff'],noche:['#070b2e','#3f4fd0','#cfd8ff'],fuego:['#5a0a00','#ff4a0a','#ffe08a']};
const pal=k=>Array.isArray(k)?k.map(x=>C(x)):PAL[k].map(x=>C(x));const mezPal=(a,b,u)=>{const A=pal(a),B=pal(b);return A.map((c,i)=>c.map((v,j)=>mix(v,B[i][j],u)))};
const bg=[fbo(540,960),fbo(540,960)],bgb=[0,1].map(()=>[fbo(135,240),fbo(135,240)]);let nbg=0,bgKey=['',''];
// pinta el fondo (una vez por fotograma y ranura) y lo vuelca al lienzo activo
function fondo(id,t,o={}){const F=bg[nbg],d=dst,P=prog('f_'+id,FCAB+FON[id]);const key=cuadro+'|'+id;if(bgKey[nbg]!==key||o.vivo){const p=Array.isArray(o.pal)&&Array.isArray(o.pal[0])?o.pal:pal(o.pal||'ambar');a(F);mezcla('no');usa(P);pon(P,{R:[540,960],t,p0:p[0],p1:p[1],p2:p[2],A:o.A||[0,0,0,0],Q:o.Q||[0,0,0,0],T:o.T});gl.bindVertexArray(cuad);tira();bgKey[nbg]=key;const Z=prog('bor',LIB+`uniform sampler2D T;uniform vec2 e;void main(){vec3 s=vec3(0.);for(int y=-2;y<=2;y++)for(int x=-2;x<=2;x++)s+=texture(T,v+vec2(x,y)*e).rgb;o=vec4(s/25.,1.);}`);usa(Z);a(bgb[nbg][1]);pon(Z,{T:F.t,e:[1.6/540,1.6/960]});tira();a(bgb[nbg][0]);usa(Z);pon(Z,{T:bgb[nbg][1].t,e:[1.5/135,1.5/240]});tira();a(d)}fondoTex=F.t;fondoBor=bgb[nbg][0].t;const V=prog('vuelca',LIB+`uniform sampler2D T;uniform float k;void main(){o=vec4(texture(T,v).rgb*k,1.);}`);usa(V);mezcla('no');pon(V,{T:o.lod?fondoBor:F.t,k:o.k??1});gl.bindVertexArray(cuad);tira()}
function liso(c){gl.clearColor(c[0],c[1],c[2],1);gl.clear(gl.COLOR_BUFFER_BIT)}
// capa de sombreado a pantalla completa sobre lo dibujado (premultiplicada)
function capa(id,fs,o){const P=prog('c_'+id,FCAB+fs);usa(P);mezcla(o.mez||'');pon(P,{R:[W,H],...o});gl.bindVertexArray(cuad);tira()}
// ── partículas ──
const VSX=`#version 300 es
precision highp float;in vec2 q;in vec3 pa,pb;in vec4 rn;out vec2 v;out vec4 K;out float hl;uniform mat4 VP,VM;uniform float t,dt,mx,esc,amp,giro,foc,dof,tam,al,rota,rotb,vuelo,lar,caos;uniform vec3 c0,c1,ca,cb;uniform vec4 imp;
vec3 cu(vec3 p,float t){return vec3(sin(p.y*1.7+t)+cos(p.z*1.3-t*.7),sin(p.z*1.5+t*1.1)+cos(p.x*1.9+t*.6),sin(p.x*1.6-t*.9)+cos(p.y*1.2+t))*.5;}
vec3 ry(vec3 p,float a){float c=cos(a),s=sin(a);return vec3(p.x*c+p.z*s,p.y,-p.x*s+p.z*c);}
vec3 pos(float t,float m){float u=clamp((m*(1.+caos)-rn.x*caos),0.,1.);u=u<.5?4.*u*u*u:1.-pow(2.-2.*u,3.)*.5;vec3 A=ry(pa,rota*t)*1.+ca,B=ry(pb,rotb*t)+cb;vec3 p=mix(A,B,u);float w=sin(u*3.14159);p+=cu(p*.0032+rn.xyz*2.,t*.8+rn.y*3.)*(amp+vuelo*w)*(.35+rn.z);float g=giro*w*(rn.w-.3);p.xy=mat2(cos(g),sin(g),-sin(g),cos(g))*p.xy;
if(imp.w>0.){vec3 d=p-imp.xyz;p+=normalize(d+vec3(.001)+(rn.xyz-.5)*300.)*imp.w*(.3+rn.y*1.5);}return p*esc;}
void main(){v=q*2.-1.;vec3 a=pos(t,mx),b=pos(t-dt,mx-dt*lar);vec4 A=VP*vec4(a,1.),B=VP*vec4(b,1.);float z=-(VM*vec4(a,1.)).z;float dz=abs(z-foc)/foc;float co=dof*dz*60.;float s=tam*(.4+1.2*rn.z*rn.z)*2637./max(z,1.);float S=s+co;vec2 pa_=A.xy/A.w*vec2(540.,960.),pb_=B.xy/B.w*vec2(540.,960.);if(A.w<30.||B.w<30.){gl_Position=vec4(9.);return;}vec2 d=pa_-pb_;float L=length(d);if(L>900.){d*=900./L;L=900.;pb_=pa_-d;}vec2 n=L>.01?d/L:vec2(1.,0.);vec2 pe=vec2(-n.y,n.x);vec2 c=mix(pb_,pa_,q.x)+n*v.x*S+pe*v.y*S;v=vec2(v.x*(L*.5+S),v.y*S);K=vec4(mix(c0,c1,step(.72,rn.w)*.9+.1*rn.y),1.);float ar=s*s/(S*S)*(2.*S)/(2.*S+L*.9);K.rgb*=al*(.35+.65*rn.x)*ar*clamp(z/500.-.1,0.,1.);K.a=S;hl=L*.5;gl_Position=vec4(c/vec2(540.,960.),0.,1.);}`;
const FSX=`#version 300 es
precision highp float;in vec2 v;in vec4 K;in float hl;out vec4 o;void main(){o=vec4(0.);float S=K.a;float e=max(abs(v.x)-hl,0.);float d=length(vec2(e,v.y))/S;float f=smoothstep(1.,.55,d);o=vec4(K.rgb*f,0.);}`;
function nube(N,fa,fb,sem=1){const D=new Float32Array(N*10);for(let i=0;i<N;i++){const A=fa(i,N),B=(fb||fa)(i,N);D.set([A[0],A[1],A[2]||0,B[0],B[1],B[2]||0,rnd(i+sem),rnd(i*1.7+sem+3),rnd(i*2.3+sem+9),rnd(i*3.1+sem+5)],i*10)}const va=gl.createVertexArray();gl.bindVertexArray(va);const b0=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b0);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,1,1]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,D,gl.STATIC_DRAW);const P=prog('part',FSX,VSX);[['pa',3,0],['pb',3,12],['rn',4,24]].forEach(([k,n,of])=>{const l=gl.getAttribLocation(P.p,k);if(l<0)return;gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,n,gl.FLOAT,false,40,of);gl.vertexAttribDivisor(l,1)});gl.bindVertexArray(null);return{va,N}}
function particulas(n,o){const P=prog('part',FSX,VSX);usa(P);mezcla('suma');pon(P,{VP,VM,t:o.t,dt:o.dt??.012,mx:o.m||0,esc:o.e??1,amp:o.amp||0,giro:o.giro||0,foc:o.foc||DIS,dof:o.dof||0,tam:o.tam||3,al:o.a??1,rota:o.rota||0,rotb:o.rotb??o.rota??0,vuelo:o.vuelo||0,lar:o.lar??1,caos:o.caos??.5,c0:o.c0||[1,.5,.25],c1:o.c1||[1,.9,.8],ca:o.ca||[0,0,0],cb:o.cb||[0,0,0],imp:o.imp||[0,0,0,0]});gl.bindVertexArray(n.va);gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,Math.floor(n.N*(o.n??1)))}
// formas para partículas
const FO={esfera:(r=400)=>(i,N)=>{const y=1-2*(i+.5)/N,q=Math.sqrt(1-y*y),k=i*2.399963;return[Math.cos(k)*q*r,y*r,Math.sin(k)*q*r]},
bola:(r=400)=>(i,N)=>{const f=FO.esfera(r)(i,N),k=Math.cbrt(rnd(i+77));return f.map(v=>v*k)},
caja:(x,y,z)=>i=>[(rnd(i+1.5)-.5)*x,(rnd(i+2.5)-.5)*y,(rnd(i+4.5)-.5)*z],
galaxia:(r=700,b=3)=>i=>{const q=Math.pow(rnd(i+.2),.62),a=q*5.2+(i%b)*2*PI/b+(rnd(i+3)-.5)*.75*(1.25-q),x=Math.cos(a)*q*r,y=Math.sin(a)*q*r;return[x,(rnd(i+8)-.5)*r*.12*(1.1-q)*(1.2-q),y]},
chispa:(r=430)=>i=>{const k=i%12,an=k*PI/6,l=(.10+.90*Math.pow(rnd(i),.8))*(.86+.14*Math.sin((k>5?k-12:k)*2.6+1)),w=(rnd(i+7)-.5)*.13;return[(Math.cos(an)*l-Math.sin(an)*w)*r,(Math.sin(an)*l+Math.cos(an)*w)*r,(rnd(i+21)-.5)*r*.14]},
toro:(r=380,g=110)=>i=>{const a=rnd(i+.4)*2*PI,b=rnd(i+5.4)*2*PI;return[(r+g*Math.cos(b))*Math.cos(a),(r+g*Math.cos(b))*Math.sin(a),g*Math.sin(b)]},
helice:(r=230,h=1500)=>i=>{const u=rnd(i+.7),a=u*13+(i%2)*PI,e=i%7==0?rnd(i+9)*2-1:1;return[Math.cos(a)*r*e+(rnd(i+3)-.5)*26,(u-.5)*h,Math.sin(a)*r*e+(rnd(i+4)-.5)*26]},
plano:(x,z)=>i=>[(rnd(i+1.5)-.5)*x,0,(rnd(i+4.5)-.5)*z],
// desde un dibujo 2D: f(ctx,w,h) pinta en blanco lo que se llena
dibujo:(w,h,f,e=1,pr=40)=>{const L=lienzo(w,h,f),d=L.x.getImageData(0,0,L.c.width,L.c.height).data,P=[];for(let y=0;y<h;y+=1)for(let x=0;x<w;x+=1)if(d[(y*L.c.width+x)*4+3]>120)P.push([x,y]);return i=>{const p=P[Math.floor(rnd(i*1.13+.37)*P.length)]||[w/2,h/2];return[(p[0]+rnd(i+3)-.5-w/2)*e,(p[1]+rnd(i+4)-.5-h/2)*e,(rnd(i+6)-.5)*pr]}},
texto:(s,font,e=1,pr=30)=>{const x=lienzo(8,8).x;x.font=font;const w=Math.ceil(x.measureText(s).width)+20,px=+font.match(/(\d+)px/)[1];return FO.dibujo(w,Math.ceil(px*1.5),c=>{c.font=font;c.fillStyle='#fff';c.fillText(s,10,px*1.1)},e,pr)}};
// ── líneas de luz: polilínea 3D con grosor y desvanecido ──
const VSL=`#version 300 es
in vec2 q;uniform vec3 A,B;uniform mat4 VP;uniform float g;out vec2 v;out float L;void main(){vec4 a=VP*vec4(A,1.),b=VP*vec4(B,1.);vec2 s=vec2(540.,960.);vec2 x=a.xy/a.w*s,y=b.xy/b.w*s,d=y-x;float l=length(d);d=l>.001?d/l:vec2(1.,0.);vec2 n=vec2(-d.y,d.x);vec2 p=mix(x-d*g,y+d*g,q.x)+n*(q.y*2.-1.)*g;v=vec2(mix(-g,l+g,q.x),(q.y*2.-1.)*g);L=l;if(a.w<20.||b.w<20.)gl_Position=vec4(9.);else gl_Position=vec4(p/s,0.,1.);}`;
const FSL=`#version 300 es
precision highp float;in vec2 v;in float L;out vec4 o;uniform vec3 c;uniform float g,w,a0,a1;void main(){float x=clamp(v.x,0.,L),d=length(vec2(v.x-x,v.y));float k=mix(a0,a1,x/max(L,.01));float n=smoothstep(w+.8,w-.8,d)*1.3+.30*exp(-d*d/(g*g*.09))+.10*(1.-smoothstep(0.,g,d));o=vec4(c*n*k,0.);}`;
function linea(A,B,o){const P=prog('linea',FSL,VSL);usa(P);mezcla('suma');pon(P,{A,B,VP,g:o.g||24,w:o.w||2,c:o.c,a0:o.a0??o.a??1,a1:o.a1??o.a??1});gl.bindVertexArray(cuad);tira()}
function traza(f,o){const n=o.n||24,d=o.d??1,i0=o.i||0;let p=f(i0);for(let i=1;i<=n;i++){const u=mix(i0,d,i/n),q=f(u);const k=o.cola?Math.pow(i/n,o.cola):1,k0=o.cola?Math.pow((i-1)/n,o.cola):1;linea(p,q,{...o,a0:(o.a??1)*k0,a1:(o.a??1)*k});p=q}}
// ── transiciones ──
const TRA=LIB+`uniform sampler2D A,B;uniform float p,s;uniform vec2 d;uniform vec3 c;uniform int m;
#define E(x) (x*x*(3.-2.*x))
vec2 mi(vec2 u){return 1.-abs(1.-mod(u,2.));}
vec3 a_(vec2 u){return textureLod(A,mi(u),0.).rgb;}vec3 b_(vec2 u){return textureLod(B,mi(u),0.).rgb;}
float io(float x){return x<.5?8.*x*x*x*x:1.-8.*pow(1.-x,4.);}
void main(){vec2 u=v,q=(v-.5)*vec2(R.x/R.y,1.);float x=clamp(p,0.,1.),j=h2(gl_FragCoord.xy+fract(t)*91.);vec3 r=vec3(0.);
if(m==0){r=mix(a_(u),b_(u),x);}
else if(m==1){float e=io(x);vec2 k=u-.5;float za=exp(-e*2.6),zb=exp((1.-e)*1.5);float bl=.42*sin(3.14159*x);for(int i=0;i<10;i++){float f=1.-bl*(float(i)+j)/10.;r+=x<.5?a_(.5+k*za*f):b_(.5+k*zb*f);}r/=10.;r+=c*.35*pow(sin(3.14159*x),6.);}
else if(m==2){float e=io(x);float bl=.40*sin(3.14159*x);vec3 z=vec3(0.);for(int i=0;i<12;i++){float f=(float(i)+j)/12.-.5;vec2 w=u+d*(e*2.+f*bl);float n=floor(dot(w,abs(d))/1.);z+=e<.5?a_(w):b_(w-2.*d);}r=z/12.;}
else if(m==3){ // cristal que estalla
vec2 g=q*vec2(5.2,5.2)+s*7.;vec2 i=floor(g),f=fract(g);float md=9.,m2=9.;vec2 mc;for(int y=-1;y<=1;y++)for(int k=-1;k<=1;k++){vec2 o_=vec2(k,y),h=o_+h22(i+o_)*.9-f;float l=dot(h,h);if(l<md){m2=md;md=l;mc=i+o_;}else if(l<m2)m2=l;}float bo=sqrt(m2)-sqrt(md);vec2 cc=(mc+.45-s*7.)/5.2;float hh=h2(mc+3.);float dl=clamp(length(cc-d*.3)*.62+hh*.18,0.,.8);float w=clamp((x*1.55-dl)/.75,0.,1.);float ca=clamp(x*5.-length(cc-d*.3)*1.2,0.,1.);float al=1.-smoothstep(.55,1.,w);vec2 di=normalize(cc-d*.3+.001);float an=(hh-.5)*3.*w*w;vec2 lp=q-cc;lp=rot(an)*lp*(1.-.55*w);vec2 su=cc+lp-di*w*w*.9*vec2(1.,1.)+vec2(0.,.35*w*w);vec2 su2=su/vec2(R.x/R.y,1.)+.5;vec2 rf=(h22(mc+9.)-.5)*.05*ca;vec3 A1=vec3(a_(su2+rf*1.3).r,a_(su2+rf).g,a_(su2+rf*.7).b);float ed=smoothstep(.09,.0,bo)*ca;A1=A1*(1.+.55*(hh-.4)*ca)+ed*(c*.9+.25)*(1.-w);vec2 kb=(u-.5)*(1.+.35*(1.-eo_(x)))+.5;r=mix(b_(kb),A1,al*step(0.001,1.-w));}
else if(m==4){ // metal líquido que devora
float n=fbm(q*3.2+s+vec2(0.,x*.8))*.75+.25*n2(q*9.+s);float e=x*1.5-.25;float h=e-n+dot(q,d)*.55;float ed=exp(-pow(h/.045,2.));vec2 gr=vec2(fbm(q*3.2+s+vec2(.02,x*.8)),fbm(q*3.2+s+vec2(0.,x*.8+.02)))-fbm(q*3.2+s+vec2(0.,x*.8));vec2 rf=gr*(4.*exp(-abs(h)/.10));r=h<0.?a_(u+rf):b_(u-rf*.8);r+=c*ed*2.2+ed*.35;}
else if(m==5){ // portal
float e=io(x);float rr=length(q),ra=e*1.25;float n=(fbm(vec2(atan(q.y,q.x)*2.,rr*4.-x*4.)+s)-.5)*.10*(1.-e);float h=rr-ra-n;float ed=exp(-abs(h)/.012)+.45*exp(-abs(h)/.07);vec2 nn=q/max(rr,.001);if(h>0.)r=a_(u+nn*.16*exp(-h/.10)*sin(3.14159*x));else r=b_(.5+(u-.5)*(1.+.9*(1.-e)*smoothstep(-.6,0.,h))*(mix(.55,1.,e)));r+=c*ed*1.8*smoothstep(0.,.06,x)*(1.-smoothstep(.8,1.,x));}
else if(m==6){ // trama de puntos
float e=x;vec2 g=rot(.42)*q*26.;vec2 i=floor(g)+.5;vec2 cc=(rot(-.42)*(i/26.));float w=clamp(e*2.1-length(cc-d*.45)*.95,0.,1.);float ra=E(w)*.98;float h=length(g-i)-ra;float k=smoothstep(.04,-.04,h);vec2 uc=cc/vec2(R.x/R.y,1.)+.5;vec3 fb=b_(mix(uc,u,E(w)));r=mix(a_(u),fb+c*.8*(1.-E(w)),k);}
else if(m==7){ // hexágonos que giran
vec2 g=q*9.;const vec2 k=vec2(1.,1.7320508);vec2 a1=mod(g,k)-k*.5,b1=mod(g-k*.5,k)-k*.5;vec2 gv=dot(a1,a1)<dot(b1,b1)?a1:b1;vec2 id=g-gv;vec2 cc=id/9.;float dl=(dot(cc,d)+.55)*.55+h2(id)*.12;float w=clamp((x*1.5-dl)/.55,0.,1.);w=E(w);float an=w*3.14159,cs=cos(an);vec2 lp=gv/9.;lp.x/=max(abs(cs),.02);float hx=max(abs(gv.x/max(abs(cs),.02)),dot(abs(vec2(gv.x/max(abs(cs),.02),gv.y)),normalize(k)));float in_=smoothstep(.5,.485,hx);vec2 su=(cc+lp)/vec2(R.x/R.y,1.)+.5;vec3 z=cs>0.?a_(su):b_(su);z*=.35+.65*abs(cs);z+=c*pow(1.-abs(cs),4.)*1.1;float moving=step(.001,w)*step(w,.999);r=mix(z,z*in_+c*.05*(1.-in_)+c*.6*smoothstep(.03,.0,abs(hx-.49))*.7,moving);}
else if(m==8){ // rendija: cada tira va a su tiempo
float n=22.;float k=floor((d.x>.5?u.y:u.x)*n)/n;float dl=abs(k-.5)*.7+h1(k*77.+s)*.18;float w=clamp((x*1.6-dl)/.62,0.,1.);w=io(w);float sg=mod(floor(k*n+.5),2.)*2.-1.;vec2 di=d.x>.5?vec2(sg,0.):vec2(0.,sg);float bl=.22*sin(3.14159*w);for(int i=0;i<6;i++){float f=(float(i)+j)/6.-.5;vec2 z=u+di*(w*2.+f*bl);r+=w<.5?a_(z):b_(z-di*2.);}r/=6.;float fe=fract((d.x>.5?u.y:u.x)*n);r+=c*.5*sin(3.14159*w)*smoothstep(.08,.0,min(fe,1.-fe));}
else if(m==9){ // bloques
float k=floor(x*9.);vec2 g=floor(u*vec2(7.,19.)+h1(k+s)*7.);float h=h2(g+k),th=x*1.25-.12;vec2 of=(h22(g+k*3.)-.5)*.30*sin(3.14159*x)*step(.45,h);float w=step(h2(g*1.7+s),th);vec2 z=u+of;r=w>.5?vec3(b_(z+vec2(.012,0.)).r,b_(z).g,b_(z-vec2(.012,0.)).b):vec3(a_(z+vec2(.02,0.)).r,a_(z).g,a_(z-vec2(.02,0.)).b);r+=c*.7*step(.93,h)*sin(3.14159*x);}
else if(m==10){ // remolino
float e=io(x);float rr=length(q);float an=7.*sin(3.14159*x)*exp(-rr*1.6)*(x<.5?1.:-1.);float bl=.10*sin(3.14159*x);for(int i=0;i<8;i++){float f=(float(i)+j)/8.-.5;vec2 z=rot(an+f*bl*6.)*q*(x<.5?exp(-e*2.4):exp((1.-e)*2.4));z=z/vec2(R.x/R.y,1.)+.5;r+=x<.5?a_(z):b_(z);}r/=8.;r+=c*.5*exp(-rr*6.)*pow(sin(3.14159*x),2.);}
else if(m==11){ // cubo
float e=io(x);float an=e*1.5707963;vec3 ro=vec3(0.,0.,2.35+.9*sin(3.14159*x)),rd=normalize(vec3(q.x/ (R.x/R.y)*1.,q.y*(R.y/R.x)*1.,-1.35*1.));vec2 qq=(v-.5)*2.;rd=normalize(vec3(qq*.5,-1.));ro=vec3(0.,0.,1.5+.62*sin(3.14159*x));mat2 rr=rot(d.x>=0.?an:-an);float best=9.;r=vec3(0.);for(int k=0;k<2;k++){float aa_=k==0?0.:(d.x>=0.?-1.5707963:1.5707963);mat2 m_=rot((d.x>=0.?an:-an)+aa_);vec3 o2=ro,d2=rd;o2.xz=m_*o2.xz;d2.xz=m_*d2.xz;float tt=(.5-o2.z)/d2.z;if(tt>0.&&tt<best){vec2 h=o2.xy+d2.xy*tt;if(abs(h.x)<=.5&&abs(h.y)<=.5&&d2.z<0.){best=tt;float li=.25+.75*pow(max(-d2.z,0.),.7);r=(k==0?textureLod(A,h+.5,0.).rgb:textureLod(B,h+.5,0.).rgb)*li+c*.5*smoothstep(.02,.0,.5-abs(h.x))*sin(3.14159*x);}}}}
else if(m==12){ // brasas: se quema de abajo arriba
float n=fbm(q*5.+s)*.6+.4*n2(q*21.+s);float h=x*1.9-.35-n*.45-(dot(q,d)+.5);float ed=exp(-pow(h/.028,2.)),e2=exp(-abs(h)/.10);r=h<0.?a_(u+vec2(0.,-.02)*e2*(n-.4)*6.)*(1.-.7*e2):b_(u);r+=c*(ed*3.+e2*.55)*smoothstep(0.,.08,x)*(1.-smoothstep(.9,1.,x));}
else if(m==13){ // chispa: el destello de Claude se abre como ventana
float e=x*x*x;float k=mix(.02,9.,e);vec2 z=rot(s+x*1.2)*q/k;float h=min(rayos(z*1.),length(z)-.11)*k;float in_=smoothstep(.003,-.003,h);vec3 bb=b_(.5+(u-.5)*mix(.45,1.,E(x)));vec3 aa_=a_(.5+(u-.5)*(1.-.25*E(x)));r=mix(aa_+c*.9*exp(-max(h,0.)/.05)*smoothstep(0.,.1,x),bb,in_)+c*2.2*exp(-abs(h)/.006)*(1.-smoothstep(.85,1.,x));}
else if(m==14){ // barrido de luz
float e=io(x);float l=dot(q,normalize(d+.0001))*.9+.5;float h=e*1.5-.25-l;float ed=exp(-pow(h/.07,2.));for(int i=0;i<6;i++){float f=(float(i)+j)/6.*.22*ed;r+=h<0.?a_(u+d*f):b_(u-d*f);}r/=6.;r+=(c*1.9+.4)*ed+c*.6*exp(-abs(h)/.22)*sin(3.14159*x);}
o=vec4(r,1.);}`.replace('void main(){vec2 u=v','float eo_(float x){return 1.-pow(1.-x,4.);}\nvoid main(){vec2 u=v');
const TN={corte:0,zoom:1,latigo:2,cristal:3,liquido:4,portal:5,trama:6,hex:7,rendija:8,bloques:9,remolino:10,cubo:11,brasas:12,chispa:13,barrido:14};
// ── revelado ──
const esA=fbo(W,H),esB=fbo(W,H),esT=fbo(W,H),acu=fbo(W,H),fin=fbo(W,H,1),bl=[];for(let i=0;i<6;i++)bl.push([fbo(W>>(i+1),H>>(i+1)),fbo(W>>(i+1),H>>(i+1))]);
const copia=()=>prog('copia',LIB+`uniform sampler2D T;uniform float k;void main(){o=vec4(texture(T,v).rgb*k,1.);}`);
let cuadro=0,POST={};
function revela(o){ // acu → pantalla
const D=prog('baja',LIB+`uniform sampler2D T;uniform vec2 e;uniform float u;void main(){vec3 s=vec3(0.);for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){float w=(x==0?2.:1.)*(y==0?2.:1.);vec3 c=texture(T,v+vec2(x,y)*e).rgb;if(u>0.){float l=max(c.r,max(c.g,c.b));c*=smoothstep(u,u+.75,l);c=min(c,vec3(6.));}s+=c*w;}o=vec4(s/16.,1.);}`);
const S=prog('sube',LIB+`uniform sampler2D T,U;uniform vec2 e;uniform float k;void main(){vec3 s=vec3(0.);for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){float w=(x==0?2.:1.)*(y==0?2.:1.);s+=texture(T,v+vec2(x,y)*e).rgb*w;}o=vec4(texture(U,v).rgb+s/16.*k,1.);}`);
mezcla('no');gl.bindVertexArray(cuad);let src=acu;for(let i=0;i<6;i++){a(bl[i][0]);usa(D);pon(D,{T:src.t,e:[1/src.w,1/src.h],u:i?0:(o.um??.55)});tira();src=bl[i][0]}
for(let i=4;i>=0;i--){a(bl[i][1]);usa(S);const p=i==4?bl[5][0]:bl[i+1][1];pon(S,{T:p.t,U:bl[i][0].t,e:[1/p.w,1/p.h],k:.92});tira()}
// destello anamórfico
const N=prog('ana',LIB+`uniform sampler2D T;void main(){vec3 s=vec3(0.);float w=0.;for(int i=-20;i<=20;i++){float f=float(i);float g=exp(-abs(f)/7.);s+=texture(T,v+vec2(f*.019,0.)).rgb*g;w+=g;}o=vec4(s/w,1.);}`);if(o.ana){a(bl[2][0]);usa(N);pon(N,{T:bl[3][0].t});tira()}
const F=prog('final',LIB+`uniform sampler2D T,B,N;uniform float kn,bk,ca,vi,gr,fl,an,sat,osc;uniform vec3 fc,ac;void main(){vec2 k=v-.5;float r2=dot(k*vec2(.75,1.),k*vec2(.75,1.));vec2 d=k*ca*(.35+r2*3.);vec3 c;if(ca>0.){c=vec3(0.);float wr=0.,wg=0.,wb=0.;for(int i=0;i<5;i++){float f=float(i)/4.-.5;vec3 s=texture(T,v+d*f*2.).rgb;vec3 w=vec3(max(0.,f*2.+.1),1.-abs(f)*1.7,max(0.,-f*2.+.1));c+=s*w;wr+=w.r;wg+=w.g;wb+=w.b;}c/=vec3(wr,wg,wb);}else c=texture(T,v).rgb;vec3 b=texture(B,v).rgb;c+=b*bk;c+=texture(N,v).rgb*ac*an;c*=1.-vi*smoothstep(.08,.62,r2*1.5);c=c*(1.+fl*2.2)+fc*fl*(.10+.45*b);c=mix(c,fc,smoothstep(.75,1.4,fl));float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,sat);c*=osc;vec3 x=max(c-kn,0.);c=min(c,kn)+(1.-kn)*(1.-exp(-x/(1.-kn)*.85));float g=h2(gl_FragCoord.xy+fract(t*7.13)*311.)+h2(gl_FragCoord.xy*1.31+fract(t*3.7)*173.)-1.;l=clamp(l,0.,1.);c+=g*(gr*(.10+.45*(1.-l)+1.8*l*(1.-l))+.004);o=vec4(c,1.);}`);
a(null);usa(F);pon(F,{T:acu.t,B:bl[0][1].t,N:o.ana?bl[2][0].t:null,R:[W,H],t:cuadro/60,kn:o.codo??.72,bk:o.bloom??.20,ca:o.ca??.006,vi:o.vi??.45,gr:o.gr??.030,fl:o.fl||0,fc:o.fc||[1,.96,.9],an:o.ana||0,ac:o.anc||[1,.7,.4],sat:o.sat??1.04,osc:o.osc??1});tira()}
// ── película ──
let PEL=null;const BG0={};
function pelicula(p){let b=0;p.E.forEach(e=>{e.i=b;b+=e.d;e.f=b});p.tot=b;p.B=60/(p.bpm||128);p.dur=b*p.B;PEL=p;return p}
function escena(e,b){camara({});e.v(b-e.i,(b-e.i)/e.d,b)}
function capta(F,e,b,s){nbg=s;a(F);gl.clearColor(0,0,0,1);gl.clear(gl.COLOR_BUFFER_BIT);escena(e,b)}
function instante(b){const E=PEL.E;let k=E.findIndex(e=>b<e.f);if(k<0)k=E.length-1;let e=E[k],A=null,B_=null,p=0,T=null;
if(k>0&&e.tr&&b<e.i+(e.tr.d??1)/2){T=e.tr;const d=T.d??1;p=(b-e.i+d/2)/d;A=E[k-1];B_=e}else if(k<E.length-1){const n=E[k+1];if(n.tr&&b>n.i-(n.tr.d??1)/2){T=n.tr;const d=T.d??1;p=(b-n.i+d/2)/d;A=e;B_=n}}
if(!T||T.t==='corte'){capta(esA,e,b,k&1);return esA}
const ka=E.indexOf(A),m=TN[T.t];const x=p;const solo=(m===1||m===10)?(x<.5?0:1):-1;if(solo!==1)capta(esA,A,b,ka&1);if(solo!==0)capta(esB,B_,b,(ka+1)&1);
const P=prog('tra',TRA);a(esT);mezcla('no');usa(P);pon(P,{A:esA.t,B:solo===0?esA.t:esB.t,p,m,s:T.s??ka*1.37,d:T.dir||[0,0],c:C(T.c||PEL.c||'#ff8a3c'),R:[W,H],t:b});gl.bindVertexArray(cuad);tira();return esT}
const TB={liquido:4,portal:4,brasas:4,trama:4,corte:3,chispa:5};function subs(b){let s=PEL.nsub||4;PEL.E.forEach(e=>{if(e.tr&&Math.abs(b-e.i)<(e.tr.d??1)*.6)s=Math.max(s,TB[e.tr.t]||9)});(PEL.gol||[]).forEach(g=>{if(b>g-.35&&b<g+.45)s=Math.max(s,8)});return s}
function dibuja(n,sub){cuadro=n;const B=PEL.B,t=n/60;const N=sub||subs(t/B);a(acu);liso([0,0,0]);
for(let i=0;i<N;i++){const F=instante((t+(i/N)*.62/60)/B);const P=copia();a(acu);usa(P);mezcla('suma');pon(P,{T:F.t,k:1/N});gl.bindVertexArray(cuad);tira()}
const po={...(PEL.post||{})};if(PEL.rev)Object.assign(po,PEL.rev(t/B,po));revela(po)}
async function carga(u){const i=new Image();i.src=u;await i.decode();return i}
const SEQ={};async function secuencia(id,n){const L=[];for(let i=0;i<n;i++)L.push(carga(`seq/${id}/${String(i).padStart(3,'0')}.webp`));SEQ[id]=(await Promise.all(L)).map(i=>sube(i))}
const IMG={};async function foto(id,u){IMG[id]=sube(await carga(u||`img/${id}`))}
