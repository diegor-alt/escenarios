// Medusa: una foto viva que se vuelve piedra desde donde la tocas. WebGL puro, sin librerías.
const VS=`#version 300 es
in vec2 p;out vec2 q;void main(){q=p*.5+.5;gl_Position=vec4(p,0.,1.);}`;
const FS=`#version 300 es
precision highp float;in vec2 q;out vec4 sal;
uniform sampler2D uViva,uPiedra,uMapa,uFlujo,uTexto,uVeta,uVeta2;
uniform vec2 uRes,uImg,uP,uIris[2];uniform float uT,uCam,uTodo,uZoom,uDy,uTx,uOjo;uniform vec4 uToque[6];uniform vec3 uFon1,uFon2,uAc,uTC;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
vec2 h2(vec2 p){return vec2(h(p),h(p+17.7));}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*n(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.5;}return s;}
vec2 grieta(vec2 p){vec2 g=floor(p),f=fract(p);float a=9.,b=9.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 o=vec2(x,y);vec2 r=o+h2(g+o)*.9-f;float d=dot(r,r);if(d<a){b=a;a=d;}else if(d<b)b=d;}return vec2(sqrt(a),sqrt(b)-sqrt(a));}
void main(){
  vec2 px=vec2(q.x,1.-q.y)*uRes; // px desde arriba
  float e=max(uRes.x/uImg.x*uCam,uRes.y/uImg.y*uCam)*uZoom; vec2 c=vec2(.5*uRes.x,uDy*uRes.y);
  vec2 uv=(px-c)/(uImg*e)+vec2(.5,.46); vec2 uv0=uv;
  vec4 m=texture(uMapa,uv); vec2 par=uP*(m.g-.45)*vec2(-.020,-.012); uv+=par; m=texture(uMapa,uv);
  // petrificación
  float ru=fb(uv*vec2(5.,8.8))*.16+fb(uv*vec2(17.,30.))*.05; vec2 asp=vec2(1.,uImg.y/uImg.x); float s=0.,bo=0.;
  for(int i=0;i<6;i++){vec4 t=uToque[i];if(t.w<=0.)continue;float d=length((uv0-t.xy)*asp)+ru-.10;float k=smoothstep(.0,.055,t.z-d);s=max(s,k*t.w);bo=max(bo,smoothstep(.10,.0,abs(t.z-.02-d))*t.w);}
  float dt=(1.-uv.y)+ru*1.2-.1;float kt=smoothstep(0.,.07,uTodo*1.45-dt);s=max(s,kt);bo=max(bo,smoothstep(.10,0.,abs(uTodo*1.45-.03-dt))*step(.001,uTodo)*step(uTodo,.999));
  // serpientes: el cuerpo ondula y las escamas se deslizan por él
  vec2 fl=texture(uFlujo,uv).rg*2.-1.;float viv=1.-s;float on=sin(uv.y*21.+uT*1.15+uv.x*9.)*.5+sin(uv.x*27.-uT*.9)*.5;
  vec2 os=vec2(on,cos(uv.x*19.+uT*1.05+uv.y*7.))*vec2(.0052,.0032)*m.b*viv; vec2 u1=uv+os;
  // mirada
  for(int i=0;i<2;i++){vec2 d=(uv-uIris[i])*uImg;float r=length(d*vec2(1.,1.25));u1-=vec2(uP.x*5.2,-uP.y*2.6*-1.)/uImg*exp(-r*r/(uOjo*uOjo))*viv;}
  float f1=fract(uT*.16),f2=fract(uT*.16+.5),w=abs(f1*2.-1.);float am=.0085*m.b*viv;
  vec3 va=mix(texture(uViva,u1-fl*(f1-.5)*am).rgb,texture(uViva,u1-fl*(f2-.5)*am).rgb,w);
  // piedra: sombreado de la escultura por la veta elegida
  vec3 pi=texture(uPiedra,uv).rgb;float L=dot(pi,vec3(.3,.59,.11));vec2 tx=1.5/uImg;
  vec2 gr=vec2(dot(texture(uPiedra,uv+vec2(tx.x,0.)).rgb-texture(uPiedra,uv-vec2(tx.x,0.)).rgb,vec3(.33)),dot(texture(uPiedra,uv+vec2(0.,tx.y)).rgb-texture(uPiedra,uv-vec2(0.,tx.y)).rgb,vec3(.33)));
  vec2 vt=uv*vec2(1.35,2.36)*uImg.x/768.+gr*.35+vec2(m.g*.25,0.);vec3 al=mix(texture(uVeta,vt).rgb,texture(uVeta2,vt).rgb,uTx);al*=al;
  float os2=dot(al,vec3(.33));float sh=pow(L,1.25);vec3 st=al*sh*1.75+vec3(1.,.98,.94)*(pow(L,3.6)*mix(.50,.10,smoothstep(.05,.7,os2))+pow(max(L-.62,0.)*2.2,2.)*.25);st*=mix(1.18,1.,os2);
  vec3 va2=va*va;float cr=0.;{vec2 g=grieta(uv*vec2(15.,26.)+ru*9.);cr=smoothstep(.05,.0,g.y);}
  vec3 fig=mix(va2,st,s);fig+=uAc*cr*bo*1.5*(.4+.6*viv)+vec3(.9,.86,.78)*bo*.10;fig*=1.-cr*bo*.4*s;
  // fondo, letras y composición
  float rd=length((px/uRes-vec2(.42,.36))*vec2(uRes.x/uRes.y,1.)*1.25);vec3 bg=mix(uFon1,uFon2,smoothstep(0.,1.,rd+(fb(px/uRes.y*3.+uT*.02)-.5)*.16));bg*=bg;
  float tl=texture(uTexto,vec2(q.x,1.-q.y)+uP*vec2(-.004,-.003)).a;bg=mix(bg,uTC*uTC,tl);
  float a=smoothstep(.12,.88,m.r)*step(0.,uv.x)*step(uv.x,1.)*step(uv.y,1.)*step(0.,uv.y);vec3 col=mix(bg,fig,a);
  // polvo de piedra
  for(int i=0;i<3;i++){float z=float(i)+1.;vec2 g=px/uRes.y*vec2(16.)*z+vec2(sin(uT*.2+z)*.3,-uT*(.10+.05*z));vec2 id=floor(g);vec2 o=h2(id+z*31.)-.5;float r=length(fract(g)-.5-o*.7);col+=vec3(.8,.85,.78)*smoothstep(.05*h(id+5.),.0,r)*step(.80,h(id+z))*(.05+.35*bo+.06*s);}
  col*=1.-.42*pow(length((q-.5)*vec2(.9,1.)),2.2);col=col*1.06/(1.+col*.10);col=sqrt(max(col,0.));col+=(h(px+fract(uT)*91.)-.5)*.020;sal=vec4(col,1.);}`;
export const PIEDRAS={
  marquina:{n:'Negro Marquina',l:'Bizkaia',f:['#cfc8ba','#8d8577'],t:'#15140f',a:'#f4efe4',o:0},
  macael:{n:'Blanco Macael',l:'Almería',f:['#23382d','#070d0a'],t:'#e9e4d8',a:'#7fe3a6',o:1},
  alicante:{n:'Rojo Alicante',l:'Alicante',f:['#e2d3c2','#a98f7a'],t:'#5d1a12',a:'#ffd2b0',o:0},
  serpentina:{n:'Verde Serpentina',l:'Granada',f:['#dcd9c9','#9a9c88'],t:'#12382a',a:'#8affc0',o:0},
  marfil:{n:'Crema Marfil',l:'Alicante',f:['#3a2c20','#0f0b08'],t:'#eadbc2',a:'#ffe1a8',o:1}};
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255);
export async function heroe(cv,{base='img/',px=Math.min(devicePixelRatio||1,2),fuente='Cinzel',iris=[[.41,.45],[.59,.45]],ojo=17,img=[1152,2016],texto='MEDUSA'}={}){
  const g=cv.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'high-performance'});const sh=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))console.error(g.getShaderInfoLog(o));return o;};
  const P=g.createProgram();g.attachShader(P,sh(g.VERTEX_SHADER,VS));g.attachShader(P,sh(g.FRAGMENT_SHADER,FS));g.linkProgram(P);g.useProgram(P);const b=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);const l=g.getAttribLocation(P,'p');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);
  const U=n=>g.getUniformLocation(P,n),lee=s=>new Promise((k,x)=>{const i=new Image();i.onload=()=>k(i);i.onerror=x;i.src=s;});
  const tex=(u,i,rep)=>{const t=g.createTexture();g.activeTexture(g.TEXTURE0+u);g.bindTexture(g.TEXTURE_2D,t);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,i);const w=rep?g.REPEAT:g.CLAMP_TO_EDGE;g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,w);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,w);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MAG_FILTER,g.LINEAR);if(rep){g.generateMipmap(g.TEXTURE_2D);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR);}else g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR);return t;};
  const [v,p,m,f]=await Promise.all(['viva.jpg','piedra.jpg','mapa.png','flujo.png'].map(x=>lee(base+x)));tex(0,v);tex(1,p);tex(2,m);tex(3,f);
  const ct=document.createElement('canvas'),tt=(()=>{ct.width=ct.height=4;return tex(4,ct);})(),V={};for(const k in PIEDRAS)V[k]=lee(base+`m_${k}.jpg`);
  ['uViva','uPiedra','uMapa','uFlujo','uTexto','uVeta','uVeta2'].forEach((n,i)=>g.uniform1i(U(n),i));g.uniform2fv(U('uIris'),iris.flat());g.uniform1f(U('uOjo'),ojo);g.uniform2f(U('uImg'),...img);
  const cach={};const veta=async k=>cach[k]||(cach[k]=tex(5,await V[k],1));
  const S={p:[0,0],pm:[0,0],toques:[],t:0,todo:0,zoom:1,cam:1,dy:.46,k:'macael',ka:'macael',mz:1,f1:hex(PIEDRAS.macael.f[0]),f2:hex(PIEDRAS.macael.f[1]),tc:hex(PIEDRAS.macael.t),ac:hex(PIEDRAS.macael.a)};await veta('macael');
  let W=0,H=0,E=1;const mide=()=>{W=cv.clientWidth;H=cv.clientHeight;cv.width=Math.round(W*px);cv.height=Math.round(H*px);g.viewport(0,0,cv.width,cv.height);const x=ct.getContext('2d');ct.width=Math.min(2048,cv.width);ct.height=Math.round(ct.width*H/W);x.fillStyle='#fff';x.textAlign='center';let fs=100;x.font=`${fs}px ${fuente}`;fs*=ct.width*(W<H?.955:.90)/x.measureText(texto).width;fs=Math.min(fs,ct.height*.62);x.font=`${fs}px ${fuente}`;x.fillText(texto,ct.width/2,W<H?ct.height*S.ty:ct.height*.5+fs*.30);g.activeTexture(g.TEXTURE4);g.bindTexture(g.TEXTURE_2D,tt);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,ct);};
  S.ty=.235;await document.fonts.load(`100px ${fuente}`).catch(()=>{});mide();
  const api={S,mide,uv(x,y){const e=Math.max(cv.width/img[0],cv.height/img[1])*S.cam*S.zoom;return[(x*px-.5*cv.width)/(img[0]*e)+.5,(y*px-S.dy*cv.height)/(img[1]*e)+.46];},
    toca(x,y){S.toques.unshift({u:api.uv(x,y),t:S.t});S.toques.length=Math.min(S.toques.length,6);},
    async piedra(k){if(k===S.k)return;const n=await veta(k);S.ka=S.k;S.k=k;S.mz=0;},
    paso(dt){S.t+=dt;const a=1-Math.exp(-dt*3);S.p=S.p.map((z,i)=>z+(S.pm[i]-z)*a);S.mz=Math.min(1,S.mz+dt*1.4);const d=PIEDRAS[S.k],s=1-Math.exp(-dt*2.6);[['f1',d.f[0]],['f2',d.f[1]],['tc',d.t],['ac',d.a]].forEach(([q,c])=>{const h=hex(c);S[q]=S[q].map((z,i)=>z+(h[i]-z)*s);});},
    pinta(){g.uniform2f(U('uRes'),cv.width,cv.height);g.uniform2f(U('uP'),...S.p);g.uniform1f(U('uT'),S.t);g.uniform1f(U('uCam'),S.cam);g.uniform1f(U('uTodo'),S.todo);g.uniform1f(U('uZoom'),S.zoom);g.uniform1f(U('uDy'),S.dy);g.uniform1f(U('uTx'),S.mz);g.uniform3fv(U('uFon1'),S.f1);g.uniform3fv(U('uFon2'),S.f2);g.uniform3fv(U('uAc'),S.ac);g.uniform3fv(U('uTC'),S.tc);
      const T=new Float32Array(24);S.toques.forEach((o,i)=>{const d=S.t-o.t,v=S.vida||6.5;T.set([o.u[0],o.u[1],1.9*(1-Math.exp(-d*.62)),d<v?1:Math.max(0,1-(d-v)/1.6)],i*4);});g.uniform4fv(U('uToque'),T);g.activeTexture(g.TEXTURE5);g.bindTexture(g.TEXTURE_2D,cach[S.ka]);g.activeTexture(g.TEXTURE6);g.bindTexture(g.TEXTURE_2D,cach[S.k]);g.drawArrays(g.TRIANGLES,0,3);}};
  return api;
}
