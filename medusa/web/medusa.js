// Medusa viva en WebGL. Una sola función de superficie sirve para el animal y para la lámpara.
import * as THREE from './three.module.min.js';
export const RUIDO=/*glsl*/`
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*n2(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.5;}return s;}
float caus(vec2 u,float t){vec2 p=mod(u*6.28318,6.28318)-250.,i=p;float c=1.;for(int n=0;n<4;n++){float q=t*(1.-3.5/float(n+1));i=p+vec2(cos(q-i.x)+sin(q+i.y),sin(q-i.y)+cos(q+i.x));c+=1./length(vec2(p.x/(sin(i.x+q)/.005),p.y/(cos(i.y+q)/.005)));}c/=4.;c=1.17-pow(c,1.4);return min(pow(abs(c),8.),1.6);}
`;
export const CUERPO=/*glsl*/`
#define PI 3.14159265
uniform float uT,uF,uEsc,uSol; uniform vec3 uHist[32],uArr[32];
float pulso(float f){f=fract(f);return f<.3?smoothstep(0.,.3,f):1.-smoothstep(.3,1.,f);}
vec3 campana(float u,float v,float capa){
  float p=pulso(uF-u*.17)*(1.-uSol), th=u*1.9, m=smoothstep(.15,1.,u), b=smoothstep(.84,1.,u);
  float r=pow(sin(th),.9), y=.74*cos(th)+.02*sin(th*2.);
  r*=1.-.33*p*m; y=y*(1.+.14*p)-.17*p*u*u;
  r*=1.+u*(.022*sin(3.*v+uT*.5)+.016*sin(5.*v-uT*.7))*(1.-.5*uSol);
  float l=.5+.5*cos(32.*v); y-=b*(.055*l+.02*sin(16.*v)); r-=b*b*(.05-.045*l); r+=b*.014*sin(48.*v+uT*.9);
  if(capa>.5){r*=mix(.80,.93,u);y=y*.80-.055*(1.-u);}
  return vec3(r*cos(v),y,r*sin(v));
}
void marco(float d,out vec3 c,out vec3 a){float i=clamp(d,0.,1.)*30.99;int k=int(i);float f=i-float(k);c=mix(uHist[k],uHist[k+1],f);a=normalize(mix(uArr[k],uArr[k+1],f));}
vec3 gira(vec3 p,vec3 a){vec3 h=vec3(a.z,0.,-a.x);float c=a.y;vec3 q=cross(h,p);return p+q+cross(h,q)/(1.+max(c,-.9));}
`;
const vCamp=/*glsl*/`${CUERPO}
attribute vec2 uvw; uniform float uCapa; varying vec3 vN,vW; varying vec2 vU; varying float vP;
void main(){float u=max(uvw.x,.0015),v=uvw.y*2.*PI,e=.004;
  vec3 a=campana(u,v,uCapa),b=campana(min(u+e,1.04),v,uCapa),c=campana(u,v+e*2.5,uCapa);
  vec3 n=normalize(cross(c-a,b-a)); if(uvw.x<.004)n=vec3(0,1,0);
  vec3 o,ar; marco(0.,o,ar); vN=gira(n,ar); vW=o+gira(a,ar)*uEsc; vU=vec2(u,v); vP=pulso(uF-u*.17);
  gl_Position=projectionMatrix*viewMatrix*vec4(vW,1.);}`;
const LUZ=/*glsl*/`
precision highp float; ${RUIDO}
uniform vec3 uC1,uC2,uC3,uC4,uAgua; uniform float uT,uFl,uGlo; 
float destello(float d){float x=uFl*1.9-d;return exp(-x*x*9.)*exp(-uFl*.55)*step(.001,uFl)*1.6;}
vec3 cielo(vec3 w){return vec3(.62,.92,1.)*caus(w.xz*.16+w.y*.03,uT*.5);}
`;
const fRef=/*glsl*/`${LUZ} varying vec3 vN,vW; varying vec2 vU; uniform sampler2D uFondo; uniform vec2 uRes;
void main(){vec3 V=normalize(cameraPosition-vW),N=normalize(vN);float nv=abs(dot(N,V));vec3 nv3=(viewMatrix*vec4(N,0.)).xyz;
  vec2 q=gl_FragCoord.xy/uRes; vec2 d=nv3.xy*pow(1.-nv,1.3)*.11; vec3 c; c.r=texture2D(uFondo,q-d*.94).r;c.g=texture2D(uFondo,q-d).g;c.b=texture2D(uFondo,q-d*1.07).b;
  c*=mix(vec3(.86),uC1*.75+.18,.55+.3*(1.-nv)); gl_FragColor=vec4(c,1.);}`;
const fCamp=/*glsl*/`${LUZ} varying vec3 vN,vW; varying vec2 vU; varying float vP; uniform float uCapa,uCara;
void main(){vec3 V=normalize(cameraPosition-vW),N=normalize(vN)*(gl_FrontFacing?1.:-1.);float nv=abs(dot(N,V)),u=vU.x,v=vU.y;
  float fr=pow(1.-nv,2.6), luz=.5+.5*dot(N,normalize(vec3(.35,1.,.45))); vec3 ca=cielo(vW)*max(N.y,0.);
  vec2 g=vec2(v*22.*sin(min(u*1.75,1.57))/1.,u*30.); vec2 gi=floor(g),gf=fract(g)-.5; vec2 of=vec2(h1(gi+uCapa*7.),h1(gi+3.7))-.5; float ta=h1(gi+9.1); float gr=smoothstep(.17+.12*ta,.03,length(gf-of*.55))*step(.28,ta);
  float vet=fbm(vec2(v*5.1+sin(u*9.)*.2,u*7.)), ray=pow(.5+.5*cos(16.*v+.35*sin(u*11.+v*3.)),14.)*smoothstep(.34,.96,u);
  float mus=.5+.5*sin(u*150.+vet*5.); float bor=smoothstep(.86,1.,u);
  vec3 c; float a;
  if(uCapa<.5){
    a=.07+.62*fr+.16*bor+.07*vet; c=mix(uC1*(.34+.62*luz),uC4,fr*.72)*(.72+.5*vet); c+=uC2*ray*.4; a+=ray*.13;
    c+=uC4*gr*(.30+.5*luz)*(1.-bor*.6); a+=gr*.16; c+=uC4*ca*.85; a+=ca.g*.05;
    vec3 ir=.5+.5*cos(6.283*(nv*1.35+vec3(0.,.33,.67)+vet*.3)); c=mix(c,c*(.55+ir),.28*fr);
    c+=uC4*bor*(.25+.45*pow(.5+.5*cos(32.*v),2.));
  }else{
    a=.20+.34*fr+.16*mus*smoothstep(.45,.9,u)*(.4+.6*vP); c=mix(uC2*.85,uC1,luz*.75)*(.55+.55*vet); c+=uC1*mus*.13*smoothstep(.45,.9,u); c+=uC2*ray*.55; a+=ray*.22;
    float nuc=exp(-u*u*9.); c+=uC3*nuc*.75*uGlo; a+=nuc*.2; }
  c+=uC3*destello(u*1.2)*1.9; a+=destello(u*1.2)*.4;
  a=clamp(a,0.,.97)*mix(1.,.62,uCara); gl_FragColor=vec4(c*a*(.75+.5*uGlo),a);}`;
// brazos orales: cintas rizadas como encaje
const vBra=/*glsl*/`${CUERPO}
attribute vec2 uvw; attribute vec4 aK; varying vec3 vN,vW; varying vec2 vU; varying float vR;
vec3 punto(float s,float w){float k=aK.x,L=aK.y,ph=aK.z,lado=aK.w; vec3 o,ar; marco(s*.92,o,ar);
  float an=k+ph*.13+.5*s*sin(uT*.21+ph), sep=.085+.20*sin(min(s*2.2,1.)*1.57)*(1.-.35*s);
  vec3 c=vec3(cos(an)*sep,.20-s*L,sin(an)*sep); float am=pow(s,1.25)*(1.-.8*uSol);
  c.x+=am*(.30*sin(s*4.2-uT*.62+ph)+.12*sin(s*9.-uT*1.1+ph*2.)); c.z+=am*(.26*cos(s*3.7-uT*.55+ph*1.7)+.10*sin(s*8.+uT*.9+ph)); c.y+=.10*pulso(uF-.2-s*.5)*(1.-s)*(1.-uSol);
  float W=(.16+.05*sin(s*17.+ph))*smoothstep(-.02,.10,s)*pow(max(1.-s,0.),.6)*(.75+.25*lado);
  float tw=an+1.57+lado*.9+2.6*s+.5*sin(uT*.33+s*5.+ph); vec3 b=vec3(cos(tw),0.,sin(tw)),n=vec3(-sin(tw),0.,cos(tw));
  float e=abs(w), f=s*L*26.+2.2*sin(s*11.+ph)+w*1.7+ph*3., f2=s*L*57.+3.*sin(s*23.+ph)-w*2.;
  float R=pow(e,1.35)*W; c+=b*w*W*(1.+.12*sin(f2)); c+=n*R*(.95*sin(f-uT*.7)+.42*sin(f2+uT*.9)); c.y+=R*(.55*cos(f-uT*.7)+.25*cos(f2+uT*.9)); vR=sin(f-uT*.7);
  return o+gira(c,ar)*uEsc;}
void main(){float s=uvw.x,w=uvw.y; vec3 a=punto(s,w),b=punto(s+.0035,w),c=punto(s,w+.09); vN=normalize(cross(b-a,c-a)+1e-7); punto(s,w); vW=a; vU=uvw; gl_Position=projectionMatrix*viewMatrix*vec4(a,1.);}`;
const fBra=/*glsl*/`${LUZ} varying vec3 vN,vW; varying vec2 vU; varying float vR;
void main(){vec3 V=normalize(cameraPosition-vW),N=normalize(vN);float nv=abs(dot(N,V)),s=vU.x,e=abs(vU.y),fr=pow(1.-nv,1.8);
  float t=fbm(vec2(s*60.,vU.y*3.)), luz=.5+.5*abs(dot(N,normalize(vec3(.35,1.,.45)))); vec3 c=mix(uC2,uC4,.30+.55*e*e+.2*vR)*(.42+.62*luz)*(.7+.55*t); c+=uC4*pow(e,7.)*.55+uC1*fr*.42;
  float a=(.26+.40*fr+.34*pow(e,5.)+.16*t)*smoothstep(1.,.80,s)*smoothstep(0.,.03,s); float pr=exp(-s*3.2); c+=uC3*pr*.35*uGlo; float d=destello(1.1+s*2.6); c+=uC3*d*2.; a+=d*.3; c+=uC4*cielo(vW)*.16;
  a=clamp(a,0.,.95)*mix(.62,1.,exp(-s*1.1)); gl_FragColor=vec4(c*a*(.75+.5*uGlo),a);}`;
const vTen=/*glsl*/`${CUERPO}
attribute vec2 uvw; attribute vec3 aK; varying float vS,vE; varying vec3 vW;
vec3 punto(float s){float v=aK.x,L=aK.y,ph=aK.z; vec3 o,ar,r=campana(.985,v,0.); marco(min(s*1.05,1.),o,ar); float am=pow(s,1.1)*(1.-.85*uSol);
  vec3 c=vec3(r.x*(1.-.42*s),r.y-s*L,r.z*(1.-.42*s)); c.x+=am*(.34*sin(s*5.-uT*.7+ph)+.10*sin(s*14.-uT*1.6+ph*2.3)); c.z+=am*(.30*cos(s*4.3-uT*.6+ph*1.9)+.09*cos(s*12.-uT*1.3+ph)); c.y+=s*.12*sin(uT*.4+ph);
  return o+gira(c,ar)*uEsc;}
void main(){float s=uvw.x;vec3 a=punto(s),b=punto(s+.006);vec3 t=normalize(b-a),V=normalize(cameraPosition-a),l=normalize(cross(t,V));float w=mix(.0135,.0035,pow(s,.6))*uEsc*(1.+.35*sin(s*aK.y*95.)*smoothstep(.02,.1,s));a+=l*w*uvw.y;vS=s;vE=uvw.y;vW=a;gl_Position=projectionMatrix*viewMatrix*vec4(a,1.);}`;
const fTen=/*glsl*/`${LUZ} varying float vS,vE; varying vec3 vW;
void main(){float b=1.-vE*vE;vec3 c=mix(uC2*1.05,uC4,.22+.6*pow(b,5.))*(.62+.35*b);float a=(.30+.55*pow(b,.6))*smoothstep(1.,.45,vS)*smoothstep(0.,.02,vS+.012);float d=destello(1.15+vS*3.4);c+=uC3*d*2.6;a+=d*.35;c+=uC4*cielo(vW)*.12;a=clamp(a,0.,1.);gl_FragColor=vec4(c*a*(.75+.5*uGlo),a);}`;
const vGon=/*glsl*/`${CUERPO}
attribute vec2 uvw; attribute float aK; varying vec3 vN,vW; varying vec2 vU;
vec3 punto(float f,float g){float a=(f-.5)*4.9,ru=.030*(1.+.45*sin(f*90.+aK)+.3*sin(f*37.));vec3 d=vec3(cos(a),0.,sin(a));float R=.150+.012*sin(f*41.+uT*.6);vec3 c=vec3(.37,.40,0.)+vec3(-d.x*R,.03*sin(f*60.),d.z*R*1.12);c+=(d*vec3(-1,0,1)*cos(g)+vec3(0,1,0)*sin(g))*ru;float p=pulso(uF-.05)*(1.-uSol);c.xz*=1.-.10*p;c.y*=1.+.12*p;float q=aK+.4;return vec3(c.x*cos(q)-c.z*sin(q),c.y,c.x*sin(q)+c.z*cos(q));}
void main(){vec3 a=punto(uvw.x,uvw.y),b=punto(uvw.x+.004,uvw.y),c=punto(uvw.x,uvw.y+.12);vec3 o,ar;marco(0.,o,ar);vN=gira(normalize(cross(b-a,c-a)),ar);vW=o+gira(a,ar)*uEsc;vU=uvw;gl_Position=projectionMatrix*viewMatrix*vec4(vW,1.);}`;
const fGon=/*glsl*/`${LUZ} varying vec3 vN,vW; varying vec2 vU;
void main(){vec3 V=normalize(cameraPosition-vW),N=normalize(vN);float nv=abs(dot(N,V));float t=n2(vec2(vU.x*70.,vU.y*2.));vec3 c=mix(uC2,uC3,.35+.5*t)*(.75+.5*nv)*(1.+uGlo*.6);c+=uC3*destello(.45)*2.;float a=.72*smoothstep(0.,.05,vU.x)*smoothstep(1.,.95,vU.x);gl_FragColor=vec4(c*a,a);}`;
const malla=(nu,nv,fn)=>{const p=[],i=[];for(let a=0;a<=nu;a++)for(let b=0;b<=nv;b++)p.push(...fn(a/nu,b/nv));for(let a=0;a<nu;a++)for(let b=0;b<nv;b++){const k=a*(nv+1)+b;i.push(k,k+1,k+nv+1,k+1,k+nv+2,k+nv+1);}return[p,i];};
function geo(p,i,n){const g=new THREE.BufferGeometry();g.setAttribute('uvw',new THREE.Float32BufferAttribute(p,2));g.setAttribute('position',new THREE.Float32BufferAttribute(new Float32Array(p.length/2*3),3));g.setIndex(i);g.boundingSphere=new THREE.Sphere(new THREE.Vector3(),1e6);return g;}
function repite(p,i,n,attrs){const P=[],I=[],A={};for(const k in attrs)A[k]=[];const m=p.length/2;for(let q=0;q<n;q++){for(const x of p)P.push(x);for(const x of i)I.push(x+q*m);for(const k in attrs){const v=[].concat(attrs[k](q));for(let j=0;j<m;j++)A[k].push(...v);}}const g=geo(P,I);for(const k in attrs)g.setAttribute(k,new THREE.Float32BufferAttribute(A[k],[].concat(attrs[k](0)).length));return g;}
const azar=(s=>()=>(s=(s*16807)%2147483647)/2147483647)(4711);
export const COLORES={
  coral:{n:'Coral',c:['#ff8f7a','#b8264f','#ffb28a','#ffe6da'],agua:['#0a4a55','#021016','#7fd8d6'],luz:'#ffb08a'},
  luna:{n:'Luna',c:['#a9d4f5','#5b6fc4','#f3b9e2','#f2fbff'],agua:['#0a3f63','#020c18','#8fd0f0'],luz:'#fff0df'},
  ambar:{n:'Ámbar',c:['#f7ad55','#a5401a','#ffd08a','#fff1d6'],agua:['#0c4560','#020d17','#8ccfe6'],luz:'#ffb65e'},
  abismo:{n:'Abismo',c:['#9a86ff','#3c1fa8','#ff8fd8','#ece6ff'],agua:['#0c2f66','#030a1c','#7fb4ff'],luz:'#d9b8ff'}};
const lin=h=>new THREE.Color(h);
export class Medusa{
  constructor(fondo,res,{det=1,esc=1,nt=22}={}){
    this.pos=new THREE.Vector3();this.vel=new THREE.Vector3();this.arr=new THREE.Vector3(0,1,0);this.fase=0;this.ritmo=.30;this.h=[];
    const H=[...Array(32)].map(()=>new THREE.Vector3()),A=[...Array(32)].map(()=>new THREE.Vector3(0,1,0));
    this.u={uT:{value:0},uF:{value:0},uEsc:{value:esc},uSol:{value:0},uHist:{value:H},uArr:{value:A},uC1:{value:lin('#fff')},uC2:{value:lin('#fff')},uC3:{value:lin('#fff')},uC4:{value:lin('#fff')},uAgua:{value:lin('#fff')},uFl:{value:0},uGlo:{value:.7},uFondo:{value:fondo},uRes:{value:res}};
    this.g=new THREE.Group();const m=(v,f,o={},x={})=>new THREE.ShaderMaterial({vertexShader:v,fragmentShader:f,uniforms:{...this.u,...x},transparent:true,depthWrite:false,depthTest:false,side:THREE.DoubleSide,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,blendSrcAlpha:THREE.OneFactor,blendDstAlpha:THREE.OneMinusSrcAlphaFactor,...o});
    const pon=(g,mt,r)=>{const o=new THREE.Mesh(g,mt);o.frustumCulled=false;o.renderOrder=r;this.g.add(o);return o;};
    const nu=Math.round(84*det),nv=Math.round(224*det);const [p,i]=malla(nu,nv,(a,b)=>[Math.pow(a,.92),b]);const camp=geo(p,i);
    if(fondo)pon(camp,m(vCamp,fRef,{side:THREE.FrontSide},{uCapa:{value:0}}),1);
    const nT=nt,[tp,ti]=malla(Math.round(96*det),1,(a,b)=>[a,b*2-1]);const T=[...Array(nT)].map((_,k)=>[(k+.5+.3*(azar()-.5))/nT*6.2832,2.6+azar()*1.7,azar()*6.28]);
    pon(repite(tp,ti,nT,{aK:q=>T[q]}),m(vTen,fTen),2);
    pon(camp,m(vCamp,fCamp,{side:THREE.BackSide},{uCapa:{value:0},uCara:{value:1}}),3);
    const [bp,bi]=malla(Math.round(230*det),12,(a,b)=>[a,b*2-1]);const B=[...Array(8)].map((_,k)=>[Math.floor(k/2)*1.5708+.2,2.35+.5*azar(),azar()*6.28,k%2]);
    const br=repite(bp,bi,8,{aK:q=>B[q]});pon(br,m(vBra,fBra),4);
    const [gp,gi]=malla(Math.round(110*det),8,(a,b)=>[a,b*6.2832]);pon(repite(gp,gi,4,{aK:q=>q*1.5708}),m(vGon,fGon),5);
    pon(camp,m(vCamp,fCamp,{},{uCapa:{value:1},uCara:{value:0}}),6);
    pon(camp,m(vCamp,fCamp,{side:THREE.FrontSide},{uCapa:{value:0},uCara:{value:0}}),7);
    this.color('coral',1);
  }
  color(k,ya){const c=COLORES[k];this.meta=c.c.map(lin);if(ya)[1,2,3,4].forEach(j=>this.u['uC'+j].value.copy(this.meta[j-1]));}
  toca(){this.u.uFl.value=.002;}
  paso(dt,t,meta){
    const u=this.u,ant=this.fase;this.fase+=dt*this.ritmo;u.uT.value=t;u.uF.value=this.fase;if(u.uFl.value>0)u.uFl.value=u.uFl.value>4?0:u.uFl.value+dt;
    const f=this.fase%1,emp=f<.3?Math.sin(f/.3*Math.PI):0,d=meta.clone().sub(this.pos),k=.55+1.5*emp;
    this.vel.addScaledVector(d,dt*k*1.1);this.vel.multiplyScalar(Math.exp(-dt*1.25));this.vel.y+=dt*(.42*emp-.10);this.pos.addScaledVector(this.vel,dt);
    const inc=new THREE.Vector3(this.vel.x*.9+d.x*.16+.10*Math.sin(t*.31),1.5,.25*Math.sin(t*.23)+.12+this.vel.z*.6).normalize();this.arr.lerp(inc,1-Math.exp(-dt*1.6)).normalize();
    this.h.unshift({t,p:this.pos.clone(),a:this.arr.clone()});while(this.h.length>2&&this.h[this.h.length-2].t<t-2.2)this.h.pop();
    let j=0;for(let i=0;i<32;i++){const q=t-i/31*2.0;while(j<this.h.length-2&&this.h[j+1].t>q)j++;const a=this.h[j],b=this.h[Math.min(j+1,this.h.length-1)],w=a.t>b.t?Math.min(Math.max((a.t-q)/(a.t-b.t),0),1):0;u.uHist.value[i].lerpVectors(a.p,b.p,w);u.uArr.value[i].lerpVectors(a.a,b.a,w).normalize();}
    [1,2,3,4].forEach(j=>u['uC'+j].value.lerp(this.meta[j-1],1-Math.exp(-dt*3)));
  }
}
