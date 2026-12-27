// Medusa: una foto viva que se vuelve piedra desde donde la tocas. WebGL puro, sin librerías.
const VS=`#version 300 es
in vec2 p;out vec2 q;void main(){q=p*.5+.5;gl_Position=vec4(p,0.,1.);}`;
const FS=`#version 300 es
precision highp float;in vec2 q;out vec4 sal;
uniform sampler2D uViva,uPiedra,uMapa,uFlujo,uTexto,uVeta,uVeta2;
uniform vec2 uRes,uO,uF,uP,uMira;uniform float uE,uT,uTodo,uZ,uTx,uCierre,uVida,uFuego,uSube;uniform vec4 uToque[6];uniform vec3 uLet;uniform vec3 uFon1,uFon2,uAc,uTC;
const vec2 TAM=vec2(704.,960.);
vec2 aUV(vec2 o){return o/TAM;}
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
vec2 h2(vec2 p){return vec2(h(p),h(p+17.7));}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*n(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.5;}return s;}
float grieta(vec2 p){vec2 g=floor(p),f=fract(p);float a=9.,b=9.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 o=vec2(x,y);vec2 r=o+h2(g+o)*.9-f;float d=dot(r,r);if(d<a){b=a;a=d;}else if(d<b)b=d;}return sqrt(b)-sqrt(a);}
// ondulación: cada serpiente se mece más cuanto más lejos está de la cabeza
vec2 ondula(vec2 o,float S,float sn){vec2 c=o-vec2(357.,262.);float th=atan(c.y,c.x);vec2 ra=c/max(length(c),1.),ta=vec2(-ra.y,ra.x);float ph=2.3*sin(th*3.)+1.7*cos(th*5.+1.),k=S*6.4,A=sn*(.4+11.5*S*(.45+.55*S));
  vec2 d=ta*A*(.72*sin(k-uT*1.25+ph)+.45*sin(k*.55-uT*.78+ph*1.7+1.3))+ra*A*.34*cos(k*.8-uT*1.05+ph);
  return d+sn*(1.-.6*S)*vec2(1.7*sin(o.y*.050+uT*1.15+o.x*.022),1.3*cos(o.x*.046+uT*1.02+o.y*.017));}
// párpado: la piel del párpado baja hasta la línea de abajo
vec2 parpado(vec2 o,vec2 fu,vec2 de,float hu,float hl,out float dentro){float t=(o.x-fu.x)/(de.x-fu.x);dentro=0.;if(t<-.02||t>1.02)return o;t=clamp(t,0.,1.);float arc=4.*t*(1.-t),ba=mix(fu.y,de.y,t),yu=ba-hu*pow(arc,.72)*(1.06-.24*t),yl=ba+hl*pow(arc,.85),yt=yu-6.;dentro=smoothstep(0.,1.8,o.y-yu)*smoothstep(0.,1.5,yl-o.y);float yc=mix(yu,yl-.4,uCierre*smoothstep(0.,.16,arc));
  if(o.y>yt&&o.y<yc)return vec2(o.x,yt+(o.y-yt)*(yu-yt)/max(yc-yt,.1));return o;}
float seg(vec2 p,vec2 a,vec2 b){p-=a;b-=a;return length(p-b*clamp(dot(p,b)/dot(b,b),0.,1.));}
void main(){
  vec2 px=vec2(q.x,1.-q.y)*uRes;vec2 o=uF+(px-uO)/uE;vec2 uv=aUV(o);
  float D=texture(uMapa,uv).g;o+=uP*(D-.30)*vec2(-11.,-7.);o.y+=.9*sin(uT*1.1)*smoothstep(480.,660.,o.y);o.x+=.7*sin(uT*.47)*(1.-smoothstep(410.,580.,o.y));uv=aUV(o);vec4 m=texture(uMapa,uv),fl=texture(uFlujo,uv);
  // ---- dónde es piedra
  float ru=fb(o*vec2(.0068))*.17+fb(o*.023)*.055;float s=0.,bo=0.;vec2 on=o/768.;
  for(int i=0;i<6;i++){vec4 t=uToque[i];if(t.w<=0.)continue;float d=length(on-t.xy)+ru-.11;float vuelve=smoothstep(-.12,.12,t.w*1.5-.18-fb(o*.02+7.));float k=smoothstep(0.,.045,t.z-d)*vuelve;s=max(s,k);bo=max(bo,smoothstep(.085,0.,abs(t.z-.018-d))*vuelve);bo=max(bo,(1.-abs(vuelve*2.-1.))*smoothstep(0.,.05,t.z-d)*.8);}
  float dt=(1.-uv.y)*1.15+ru*1.3-.13;float kt=smoothstep(0.,.05,uTodo*1.45-dt);s=max(s,kt);bo=max(bo,smoothstep(.085,0.,abs(uTodo*1.45-.02-dt))*step(.001,uTodo)*step(uTodo,.999));
  if(uVida<2.4){float dv=length((o-vec2(357.,305.))/768.*vec2(.8,1.))+ru*1.25-.12;s=max(s,1.-smoothstep(0.,.05,uVida-dv));bo=max(bo,smoothstep(.09,0.,abs(uVida-.02-dv))*step(.001,uVida));}
  float viv=1.-s;
  // ---- viva
  vec2 mv=ondula(o,m.b,fl.b)*viv;vec2 o2=o-mv;vec4 m2=texture(uMapa,aUV(o2));float d1,d2;vec2 e=parpado(o2,vec2(297.5,306.5),vec2(337.5,310.6),9.9,6.2,d1);e=parpado(e,vec2(419.5,304.4),vec2(379.5,309.6),10.6,6.,d2);
  float w1=1.-smoothstep(7.5,16.,length((e-vec2(316.6,305.2))*vec2(1.,1.1))),w2=1.-smoothstep(7.5,16.,length((e-vec2(399.2,303.2))*vec2(1.,1.1)));float ir=w1*d1+w2*d2;e-=uMira*ir;
  vec2 f=(vec2(fl.r,fl.g)*2.-1.)*fl.b*viv;float f1=fract(uT*.15),f2=fract(uT*.15+.5),w=abs(f1*2.-1.);
  vec3 va=mix(texture(uViva,aUV(e-f*(f1-.5)*6.5)).rgb,texture(uViva,aUV(e-f*(f2-.5)*6.5)).rgb,w);va*=va;
  vec2 lz=o-vec2(357.+uP.x*200.,290.+uP.y*160.);float lu=exp(-dot(lz,lz)/(2.*230.*230.));va*=.80+.38*lu;
  va+=uAc*uFuego*(ir*pow(max(dot(va,vec3(.33)),0.),.5)*1.6+.05*exp(-dot(o-vec2(357.,303.),o-vec2(357.,303.))/7000.));
  // ---- piedra: la escultura con la veta elegida
  float rx=1.1/uE+.55;vec2 tx=vec2(rx)/TAM;vec3 pi=texture(uPiedra,uv).rgb;float L=dot(pi,vec3(.3,.59,.11));vec2 gr=vec2(dot(texture(uPiedra,uv+vec2(tx.x,0.)).rgb-texture(uPiedra,uv-vec2(tx.x,0.)).rgb,vec3(.33)),dot(texture(uPiedra,uv+vec2(0.,tx.y)).rgb-texture(uPiedra,uv-vec2(0.,tx.y)).rgb,vec3(.33)));
  float lejos=smoothstep(3.,9.,uZ);vec2 vt=o/430.+gr*.10*(1.-lejos)+vec2(D*.22,0.)*(1.-lejos);vec3 al=mix(texture(uVeta,vt).rgb,texture(uVeta2,vt).rgb,uTx);al*=al;float cl=dot(al,vec3(.33));
  L=mix(pow(clamp((L-.05)/.90,0.,1.),1.75)*.96,.80,lejos);float sh=pow(L,1.35);vec3 st=al*sh*mix(1.75,1.36,smoothstep(.2,.8,cl));vec3 nn=normalize(vec3(-gr*(1.-lejos)*2.6,.55));vec3 hv=normalize(vec3((vec2(357.+uP.x*320.,150.+uP.y*200.)-o)/420.,1.1)+vec3(0.,0.,1.));float bri=pow(max(dot(nn,hv),0.),46.);
  st+=vec3(1.,.98,.95)*(pow(L,mix(5.,3.8,lejos))*mix(mix(.20,.40,lejos),.03,smoothstep(.05,.6,cl))+bri*mix(.20,.12,cl))*(1.-lejos*.8);st*=.86+.34*lu;st-=max(st-.70,0.)*.58*(1.-lejos);
  float cr=0.;if(bo>.002){float g=grieta(o*vec2(.021)+ru*9.);cr=smoothstep(.055,.0,g);}
  vec3 fig=mix(va,st,s);fig+=uAc*cr*bo*1.25*(.45+.55*viv)+vec3(.95,.90,.82)*bo*bo*.10;fig*=1.-cr*bo*.45*s;
  float a=mix(m2.r,m.r,s);a=smoothstep(.06,.94,a)*step(0.,uv.x)*step(uv.x,1.)*step(uv.y,1.)*step(0.,uv.y);
  // ---- lenguas
  if(viv>.5&&fl.b+a>-1.){vec4 H[6];H[0]=vec4(539.,113.,.99,.08);H[1]=vec4(585.,169.,.98,.18);H[2]=vec4(603.,218.,.95,.30);H[3]=vec4(115.,167.,-.99,.10);H[4]=vec4(107.,280.,-1.,.05);H[5]=vec4(132.,387.,-.98,.16);
    for(int i=0;i<6;i++){vec2 b=H[i].xy;vec2 c=o-b;if(dot(c,c)>1600.)continue;float fi=float(i),ci=uT*(.21+.03*fi)+fi*.37,z=fract(ci);float l=smoothstep(0.,.018,z)*smoothstep(.16,.13,z);if(l<=.01)continue;vec4 mb=textureLod(uMapa,aUV(b),0.),fb_=textureLod(uFlujo,aUV(b),0.);c-=ondula(b,mb.b,fb_.b);vec2 dr=H[i].zw,no=vec2(-dr.y,dr.x);float ag=sin(uT*34.+fi)*.35;dr=normalize(dr+no*ag*.6);no=vec2(-dr.y,dr.x);vec2 p1=dr*10.*l;float dd=min(seg(c,-dr*2.,p1),min(seg(c,p1,p1+(dr*5.+no*2.9)*l),seg(c,p1,p1+(dr*5.-no*2.9)*l)));float k=1.-smoothstep(.28,.95,dd);fig=mix(fig,vec3(.10,.008,.012),k);a=max(a,k);}}
  // ---- fondo, letras, sombra de ella sobre las letras
  float rd=length((px/uRes-vec2(.40,.34))*vec2(uRes.x/uRes.y,1.)*1.22);vec3 bg=mix(uFon1,uFon2,smoothstep(0.,1.,rd+(fb(px/uRes.y*3.+uT*.02)-.5)*.14));bg*=bg;
  vec2 lt=vec2(q.x,1.-q.y)+uP*vec2(.0045,.003)+vec2(0.,uSube);lt=(lt-vec2(.5,uLet.z))/uLet.x+vec2(.5,uLet.z);vec4 tl=texture(uTexto,lt);bg=mix(bg,uTC*uTC,tl.a*uLet.y);float so=textureLod(uMapa,aUV(o+vec2(-20.,-24.)),5.).r*step(uv.y,1.05);bg*=1.-.62*so*(1.-lejos);
  {float al=textureLod(uMapa,uv+vec2(.010,-.006),4.).r,ri=a*(1.-smoothstep(.45,1.,al));float lm=dot(fig,vec3(.33));fig+=vec3(.75,.02,.05)*ri*(lm*1.1+.018)*(1.-lejos);float ab=smoothstep(520.,960.,o.y);fig*=mix(vec3(1.),vec3(.62,.22,.24),ab*.75);}
  vec3 col=mix(bg,fig,a);
  // ---- polvo de piedra en el aire
  for(int i=0;i<3;i++){float z=float(i)+1.;vec2 g=px/uRes.y*15.*z+vec2(sin(uT*.2+z)*.3,-uT*(.09+.05*z))+uP*z*.15;vec2 id=floor(g);vec2 oo=h2(id+z*31.)-.5;float r=length(fract(g)-.5-oo*.7);col+=vec3(.95,.62,.48)*smoothstep(.05*h(id+5.),.0,r)*step(.80,h(id+z))*(.05+.5*bo*a+.05*s)*(1.-lejos);}
  col*=1.-(.40-.40*lejos)*pow(length((q-.5)*vec2(.9,1.)),2.2);col*=1.-.55*(1.-lejos)*smoothstep(.36,0.,q.y)*(1.-.0*s);
  col=col*1.07/(1.+col*.11);col=sqrt(max(col,0.));col+=(h(px+fract(uT)*91.)-.5)*.018;sal=vec4(col,1.);}`;
export const PIEDRAS={
  marquina:{n:'Negro Marquina',l:'Bizkaia',f:['#cfc8ba','#8d8577'],t:'#15140f',a:'#f4efe4',ojo:'#d99a2b',o:0},
  macael:{n:'Blanco Macael',l:'Almería',f:['#23382d','#070d0a'],t:'#e9e4d8',a:'#7fe3a6',ojo:'#2fae5c',o:1},
  alicante:{n:'Rojo Alicante',l:'Alicante',f:['#e2d3c2','#a98f7a'],t:'#5d1a12',a:'#ffd2b0',ojo:'#d8431f',o:0},
  serpentina:{n:'Verde Serpentina',l:'Granada',f:['#dcd9c9','#9a9c88'],t:'#12382a',a:'#8affc0',ojo:'#35b266',o:0},
  marfil:{n:'Crema Marfil',l:'Alicante',f:['#3a2c20','#0f0b08'],t:'#eadbc2',a:'#ffe1a8',ojo:'#e0a233',o:1}};
// carga una imagen propia como blob para poder usarla en WebGL desde cualquier marco
const vista={};
export const lee=u=>vista[u]||(vista[u]=(async()=>{const abre=(s,c)=>new Promise((k,x)=>{const i=new Image();i.onload=()=>k(i);i.onerror=()=>x(Error('no carga '+u));if(c)i.crossOrigin='anonymous';i.src=s;});try{const r=await fetch(u);if(!r.ok)throw 0;return await abre(URL.createObjectURL(await r.blob()));}catch(e){return abre(u,1);}})());
// el mundo de la marca: carmesí y crema, elijas la piedra que elijas
export const CARMESI=['#a30d24','#24030b'],CREMA='#fbefe1',BRASA='#ff8a5c';
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255),sua=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x);};
const FOCO=[399.2,303.2]; // su ojo: por ahí entra la cámara
export async function heroe(cv,{base='img/',px=Math.min(devicePixelRatio||1,2),fuente='Cinzel',texto='MEDUSA',alto=1.0,gl=null,tras=()=>{}}={}){
  const g=gl||cv.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'high-performance'});if(!g)throw Error('sin webgl2');const sh=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))console.error(g.getShaderInfoLog(o));return o;};
  const P=g.createProgram();g.attachShader(P,sh(g.VERTEX_SHADER,VS));g.attachShader(P,sh(g.FRAGMENT_SHADER,FS));g.linkProgram(P);g.useProgram(P);const VA=g.createVertexArray();g.bindVertexArray(VA);const b=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);const l=g.getAttribLocation(P,'p');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);
  const cU={},U=n=>cU[n]||(cU[n]=g.getUniformLocation(P,n));

  const crudo=()=>{g.pixelStorei(g.UNPACK_FLIP_Y_WEBGL,0);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,0);g.pixelStorei(g.UNPACK_ALIGNMENT,4);},TX=[];
  const tex=(u,i,rep,mip)=>{const t=g.createTexture();if(u<5)TX[u]=t;crudo();g.activeTexture(g.TEXTURE0+u);g.bindTexture(g.TEXTURE_2D,t);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,i);const w=rep?g.REPEAT:g.CLAMP_TO_EDGE;g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,w);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,w);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MAG_FILTER,g.LINEAR);if(rep||mip){g.generateMipmap(g.TEXTURE_2D);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR);}else g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR);return t;};
  const [v,p,m,f]=await Promise.all(['viva.webp','piedra.webp','mapa.webp','flujo.webp'].map(x=>lee(base+x)));tex(0,v,0,1);tex(1,p,0,1);tex(2,m,0,1);tex(3,f);
  const ct=document.createElement('canvas');ct.width=ct.height=4;const tt=tex(4,ct),V={};for(const k in PIEDRAS)V[k]=lee(base+`m_${k}.jpg`);
  g.useProgram(P);['uViva','uPiedra','uMapa','uFlujo','uTexto','uVeta','uVeta2'].forEach((n,i)=>g.uniform1i(U(n),i));
  const cach={};const veta=async k=>{if(cach[k])return cach[k];const i=await V[k];if(!cach[k]){cach[k]=tex(5,i,1);tras();}return cach[k];};
  const S={p:[0,0],pm:[0,0],mira:[0,0],toques:[],t:0,todo:0,zoom:1,vida:0,k:'macael',ka:'macael',mz:1,sube:0,let:[1,1],cierre:0,fuego:0,pest:2.2,dura:7,f1:hex(CARMESI[0]),f2:hex(CARMESI[1]),tc:hex(CREMA),ac:hex(BRASA)};await veta('macael');
  let W=0,H=0,E=1,C0=[0,0];
  const mide=()=>{W=cv.clientWidth;H=cv.clientHeight;if(!gl){cv.width=Math.round(W*px);cv.height=Math.round(H*px);}const ver=W<H*.95;E=ver?Math.min(W/500,H*.86/960):Math.max(H/720,W/1800);const arr=ver?H-958*E:H*.185-70*E;C0=[W/2+(FOCO[0]-357)*E,arr+FOCO[1]*E];S.ver=ver;S.arr=arr;
    const x=ct.getContext('2d');ct.width=Math.min(2048,cv.width);ct.height=Math.round(ct.width*H/W);const r=ct.width/W;x.fillStyle='#fff';x.textAlign='center';let fs=100;x.font=`${fs}px ${fuente}`;const hueco=0,m=texto.length>>1,partes=hueco?[texto.slice(0,m),texto.slice(m)]:[texto],anc=partes.reduce((t,p)=>t+x.measureText(p).width,0);fs*=(ct.width*(ver?.94:.955)-hueco)/anc;const ey=ver?alto:1;x.font=`${fs}px ${fuente}`;const cap=x.measureText('M').actualBoundingBoxAscent*ey;const yb=ver?(S.arr+66*E)*r+cap*.16:H*r*.098+cap;S.letras=[(yb-cap)/r,yb/r];
    x.textAlign='left';let xx=(ct.width-hueco*(partes.length-1)-partes.reduce((t,p)=>t+x.measureText(p).width,0))/2;for(const p of partes){x.save();x.translate(xx,yb);x.scale(1,ey);x.fillText(p,0,0);x.restore();xx+=x.measureText(p).width+hueco;}crudo();g.activeTexture(g.TEXTURE4);g.bindTexture(g.TEXTURE_2D,tt);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,ct);tras();};
  await document.fonts.load(`100px ${fuente}`).catch(()=>{});mide();
  const orig=()=>{const k=sua(1,6,S.zoom);return{e:E*S.zoom,o:[C0[0]+(W/2-C0[0])*k,C0[1]+(H/2-C0[1])*k]};};
  const api={S,mide,veta,punto(o){const v=orig();return[v.o[0]+(o[0]-FOCO[0])*v.e+S.p[0]*2.2*v.e,v.o[1]+(o[1]-FOCO[1])*v.e+S.p[1]*1.4*v.e];},
    uv(x,y){const v=orig();return[(FOCO[0]+(x-v.o[0])/v.e)/768,(FOCO[1]+(y-v.o[1])/v.e)/768];},
    toca(x,y){S.toques.unshift({u:api.uv(x,y),t:S.t});S.toques.length=Math.min(S.toques.length,6);S.fuego=1;},
    calidad(n){px=n;mide();},
    async piedra(k){S.pide=k;if(k===S.k)return;await veta(k);if(S.pide!==k)return;S.ka=S.k;S.k=k;S.mz=0;},
    paso(dt){if(!dt){S.mz=1;}S.t+=dt;const a=1-Math.exp(-dt*3.2);S.p=S.p.map((z,i)=>z+(S.pm[i]-z)*a);S.mz=Math.min(1,S.mz+dt*1.3);S.fuego*=Math.exp(-dt*1.7);S.vida+=dt*(S.vida<.05?.045:.55);
      const am=1-Math.exp(-dt*9),mi=[S.pm[0]*2.9,S.pm[1]*1.3];S.mira=S.mira.map((z,i)=>z+(mi[i]-z)*am);S.pest-=dt;if(S.pest<-.30)S.pest=2.4+Math.random()*3.6;const c=S.pest<0?-S.pest/.30:0;S.cierre=c?Math.min(1,Math.sin(Math.min(1,c)*Math.PI)*1.25):0;},
    pinta(w=cv.width,h=cv.height){const v=orig(),r=w/W;g.useProgram(P);g.bindVertexArray(VA);g.viewport(0,0,w,h);for(const x of[g.BLEND,g.DEPTH_TEST,g.CULL_FACE,g.SCISSOR_TEST,g.STENCIL_TEST])g.disable(x);g.colorMask(true,true,true,true);TX.forEach((t,i)=>{g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,t);g.bindSampler?.(i,null);});g.bindSampler(5,null);g.bindSampler(6,null);g.uniform2f(U('uRes'),w,h);g.uniform3f(U('uLet'),S.let[0],S.let[1],(S.letras[0]+S.letras[1])/2/H);g.uniform2f(U('uO'),v.o[0]*r,v.o[1]*r);g.uniform2f(U('uF'),...FOCO);g.uniform1f(U('uE'),v.e*r);g.uniform2f(U('uP'),...S.p);g.uniform2f(U('uMira'),...S.mira);g.uniform1f(U('uT'),S.t);g.uniform1f(U('uTodo'),S.todo);g.uniform1f(U('uZ'),S.zoom);g.uniform1f(U('uTx'),S.mz);g.uniform1f(U('uCierre'),S.cierre);g.uniform1f(U('uVida'),S.vida);g.uniform1f(U('uFuego'),S.fuego);g.uniform1f(U('uSube'),S.sube);g.uniform3fv(U('uFon1'),S.f1);g.uniform3fv(U('uFon2'),S.f2);g.uniform3fv(U('uAc'),S.ac);g.uniform3fv(U('uTC'),S.tc);
      const T=new Float32Array(24);S.toques.forEach((o,i)=>{const d=S.t-o.t;T.set([o.u[0],o.u[1],2.*(1-Math.exp(-d*.60)),d<S.dura?1:Math.max(0,1-(d-S.dura)/1.8)],i*4);});g.uniform4fv(U('uToque'),T);g.activeTexture(g.TEXTURE5);g.bindTexture(g.TEXTURE_2D,cach[S.ka]);g.activeTexture(g.TEXTURE6);g.bindTexture(g.TEXTURE_2D,cach[S.k]);g.drawArrays(g.TRIANGLES,0,3);g.bindVertexArray(null);tras();}};
  return api;
}
