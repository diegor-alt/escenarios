import * as THREE from './three.module.min.js';
import {Medusa,COLORES,RUIDO} from './medusa.js';
const lin=h=>new THREE.Color(h);
const QV=`varying vec2 q;void main(){q=uv;gl_Position=vec4(position.xy,0.,1.);}`;
const pant=(f,u,o={})=>new THREE.ShaderMaterial({vertexShader:QV,fragmentShader:'precision highp float;varying vec2 q;'+f,uniforms:u,depthTest:false,depthWrite:false,...o});
export async function crea(lienzo,{texto='MEDUSA',fuente='Italiana',px=Math.min(devicePixelRatio,2)}={}){
  const r=new THREE.WebGLRenderer({canvas:lienzo,antialias:false,alpha:false,powerPreference:'high-performance'});r.outputColorSpace=THREE.LinearSRGBColorSpace;r.autoClear=false;
  const cam=new THREE.PerspectiveCamera(34,1,.1,60),res=new THREE.Vector2();
  const rt=()=>new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType,depthBuffer:false});
  const RF=rt(),RS=new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType,depthBuffer:false,samples:4}),B=[rt(),rt(),rt(),rt()];
  const ct=document.createElement('canvas'),tt=new THREE.CanvasTexture(ct);tt.minFilter=THREE.LinearFilter;tt.generateMipmaps=false;
  const ud={uT:{value:0},uA:{value:1},uC:{value:lin('#0a4a55')},uD:{value:lin('#021016')},uL:{value:lin('#7fd8d6')},uTx:{value:tt},uTA:{value:1},uP:{value:new THREE.Vector2(0,0)},uGl:{value:lin('#ff8f7a')},uMed:{value:new THREE.Vector2(.5,.6)}};
  const fondo=pant(RUIDO+`uniform float uT,uA,uTA;uniform vec3 uC,uD,uL,uGl;uniform sampler2D uTx;uniform vec2 uP,uMed;
  void main(){vec2 p=(q-.5)*vec2(uA,1.);vec2 s=vec2(-.10+uP.x*.03,.88);vec2 d=p-s;float an=atan(d.x,-d.y),le=length(d);
    float g=smoothstep(1.75,.10,le);vec3 c=mix(uD,uC,pow(g,1.7));c+=uL*pow(max(1.-le*.82,0.),3.6)*.34;
    float ra=fbm(vec2(an*7.+uT*.015,uT*.05))*.6+fbm(vec2(an*19.-uT*.02,3.+uT*.07))*.4;ra=smoothstep(.40,.86,ra);c+=uL*ra*.30*exp(-le*1.05)*smoothstep(1.7,.2,le);
    c*=.86+.3*fbm(p*2.3+vec2(uT*.012,-uT*.02));
    vec2 w=q+vec2(sin(q.y*9.+uT*.7)*.0022,cos(q.x*8.-uT*.6)*.0030);vec4 t=texture2D(uTx,w);float ca=caus(p*vec2(.55,.8)+vec2(uT*.01,0.),uT*.45);
    float hz=smoothstep(.0,.9,q.y);vec3 tc=mix(uL,vec3(1.,.955,.92),.74)*(.50+.34*hz+ca*.75);c=mix(c,tc,t.a*uTA*.93);
    float dm=length((q-uMed)*vec2(uA,1.));c+=uGl*.085*exp(-dm*dm*7.);gl_FragColor=vec4(c,1.);}`,ud);
  // plancton y nieve marina
  const N=520,pp=new Float32Array(N*3),pk=new Float32Array(N*3);for(let i=0;i<N;i++){pp.set([(Math.random()-.5)*9,(Math.random()-.5)*11,-4+Math.random()*8.6],i*3);pk.set([Math.random(),Math.random(),Math.random()],i*3);}
  const pg=new THREE.BufferGeometry();pg.setAttribute('position',new THREE.BufferAttribute(pp,3));pg.setAttribute('k',new THREE.BufferAttribute(pk,3));
  const pu={uT:ud.uT,uPx:{value:1},uL:ud.uL,uGl:ud.uGl,uPm:{value:new THREE.Vector3()},uSc:{value:0}};
  const part=new THREE.Points(pg,new THREE.ShaderMaterial({uniforms:pu,transparent:true,depthTest:false,depthWrite:false,blending:THREE.AdditiveBlending,vertexShader:`attribute vec3 k;uniform float uT,uPx,uSc;uniform vec3 uPm;varying float a,b;varying float gm;
    void main(){vec3 p=position;p.y=mod(p.y+uT*(.03+.07*k.x)-uSc*(.6+k.y)+5.5,11.)-5.5;p.x+=.22*sin(uT*(.12+.2*k.y)+k.z*20.);p.z+=.15*cos(uT*.15+k.x*17.);vec3 d=p-uPm;float l=length(d.xy);p.xy+=d.xy/max(l,.05)*.22*exp(-l*l*1.4);vec4 v=viewMatrix*vec4(p,1.);gl_Position=projectionMatrix*v;float z=-v.z,de=abs(z-9.)/9.;float t=(.013+.022*k.z*k.z)*(1.+de*4.2);gl_PointSize=max(t*uPx/z,1.3);b=smoothstep(.0,.35,de);a=(.55+.45*sin(uT*(.6+k.x)+k.y*30.))/(1.+de*de*22.)*(.35+.65*k.y);gm=exp(-dot(d,d)*.55);}`,
    fragmentShader:`precision highp float;varying float a,b,gm;uniform vec3 uL,uGl;void main(){float r=length(gl_PointCoord-.5)*2.;float f=mix(exp(-r*r*5.),smoothstep(1.,.82,r)*(.7+.3*r),b);gl_FragColor=vec4((mix(uL,vec3(1.),.45)*.62+uGl*gm*1.4)*a*f,1.);}`}));part.frustumCulled=false;
  const med=new Medusa(RF.texture,res),esc=new THREE.Scene(),escF=new THREE.Scene(),quad=new THREE.Mesh(new THREE.PlaneGeometry(2,2),fondo),sq=new THREE.Scene(),orto=new THREE.Camera();quad.frustumCulled=false;sq.add(quad);
  const lejos=[[-2.6,1.9,-7,.62,.2],[3.1,-1.4,-9,.75,.6],[1.9,3.6,-12,.7,.85]].map(([x,y,z,e,f])=>{const m=new Medusa(null,res,{det:.42,esc:e,nt:10});m.fase=f;m.ritmo=.22;m.pos.set(x,y,z);m.base=new THREE.Vector3(x,y,z);m.u.uGlo.value=.1;m.niebla=Math.exp(z*.13);escF.add(m.g);return m;});
  esc.add(med.g);esc.add(part);part.renderOrder=9;
  const ub={uI:{value:null},uD:{value:new THREE.Vector2()},uU:{value:0}},blur=pant(`uniform sampler2D uI;uniform vec2 uD;uniform float uU;void main(){vec3 c=vec3(0.);float s=0.;for(int i=-6;i<=6;i++){float w=exp(-float(i*i)/14.);vec3 a=texture2D(uI,q+uD*float(i)).rgb;if(uU>0.){float l=max(a.r,max(a.g,a.b));a*=smoothstep(uU,uU+.55,l);}c+=a*w;s+=w;}gl_FragColor=vec4(c/s,1.);}`,ub);
  const uf={uI:{value:null},uB1:{value:null},uB2:{value:null},uT:ud.uT,uA:ud.uA,uR:{value:res}},fin=pant(`uniform sampler2D uI,uB1,uB2;uniform float uT,uA;uniform vec2 uR;float h(vec2 p){p=fract(p*vec2(443.897,441.423));p+=dot(p,p.yx+19.19);return fract((p.x+p.y)*p.x);}
    vec3 tono(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
    void main(){vec2 e=(q-.5);float d=dot(e,e);vec2 o=e*d*.010;vec3 c=vec3(texture2D(uI,q-o).r,texture2D(uI,q).g,texture2D(uI,q+o).b);c+=texture2D(uB1,q).rgb*.42+texture2D(uB2,q).rgb*.50;c*=1.-d*.62;c=tono(c*1.02);c=pow(c,vec3(1./2.2));c+=(h(gl_FragCoord.xy+fract(uT)*61.)-.5)*.022;gl_FragColor=vec4(c,1.);}`,uf);
  const pasa=(m,d)=>{quad.material=m;r.setRenderTarget(d);r.render(sq,orto);};
  let W=0,H=0;const P={x:0,y:0,on:0},meta=new THREE.Vector3();
  function letras(){const w=ct.width=Math.min(2048,Math.round(W*px)),h=ct.height=Math.round(w*H/W),x=ct.getContext('2d');x.clearRect(0,0,w,h);x.fillStyle='#fff';x.textAlign='center';x.textBaseline='alphabetic';
    if(H>W*1.15){const n=[texto.slice(0,3),texto.slice(3)];let f=w*.60;x.font=`${f}px ${fuente}`;const a=Math.max(...n.map(s=>x.measureText(s).width));f*=w*.90/a;x.font=`${f}px ${fuente}`;x.fillText(n[0],w/2,h*.40);x.fillText(n[1],w/2,h*.40+f*.90);}
    else{let f=w*.25;x.font=`${f}px ${fuente}`;f*=w*.90/x.measureText(texto).width;x.font=`${f}px ${fuente}`;x.fillText(texto,w/2,h*.5+f*.33);}tt.needsUpdate=true;}
  function mide(){W=lienzo.clientWidth;H=lienzo.clientHeight;r.setPixelRatio(px);r.setSize(W,H,false);const w=Math.round(W*px),h=Math.round(H*px);res.set(w,h);RF.setSize(w,h);RS.setSize(w,h);B[0].setSize(w>>2,h>>2);B[1].setSize(w>>2,h>>2);B[2].setSize(w>>4,h>>4);B[3].setSize(w>>4,h>>4);ud.uA.value=W/H;cam.aspect=W/H;cam.fov=H>W?40:32;cam.position.set(0,0,9);cam.lookAt(0,0,0);cam.updateProjectionMatrix();pu.uPx.value=h/(2*Math.tan(cam.fov*Math.PI/360));letras();}
  await document.fonts.load(`100px ${fuente}`).catch(()=>{});mide();
  let t=0,color='coral';const cA=lin('#0a4a55'),cB=lin('#021016'),cL=lin('#7fd8d6'),cG=lin('#ff8f7a');
  const api={med,cam,mide,P,pon(c){color=c;const k=COLORES[c];med.color(c);lejos.forEach(m=>m.color(c));cA.set(k.agua[0]);cB.set(k.agua[1]);cL.set(k.agua[2]);cG.set(k.c[0]);},toca(){med.toca();},
    paso(dt){t+=dt;ud.uT.value=t;const v=H>W;const ex=v?.75:2.1;meta.set((v?0:.0)+P.x*ex*P.on+.16*Math.sin(t*.27),(v?.95:.75)+P.y*(v?1.5:1.0)*P.on+.14*Math.sin(t*.34),0);med.u.uEsc.value=v?1.12:1.18;med.paso(dt,t,meta);
      lejos.forEach((m,i)=>{m.paso(dt,t,m.base);const n=m.niebla;['uC1','uC2','uC3','uC4'].forEach((k,j)=>m.u[k].value.copy(m.meta[j]).multiplyScalar(n*.55).lerp(cA,1-n));});
      const s=1-Math.exp(-dt*2.5);ud.uC.value.lerp(cA,s);ud.uD.value.lerp(cB,s);ud.uL.value.lerp(cL,s);ud.uGl.value.lerp(cG,s);ud.uP.value.set(P.x*P.on,P.y*P.on);const z=med.pos.clone().project(cam);ud.uMed.value.set(z.x*.5+.5,z.y*.5+.5);pu.uPm.value.copy(med.pos);},
    pinta(){r.setRenderTarget(RF);r.clear();pasa(fondo,RF);r.render(escF,cam);
      r.setRenderTarget(RS);r.clear();quad.material=copia;ucp.uI.value=RF.texture;r.render(sq,orto);r.render(esc,cam);
      ub.uU.value=.62;ub.uI.value=RS.texture;ub.uD.value.set(1.3/B[0].width,0);pasa(blur,B[0]);ub.uU.value=0;ub.uI.value=B[0].texture;ub.uD.value.set(0,1.3/B[0].height);pasa(blur,B[1]);
      ub.uI.value=B[1].texture;ub.uD.value.set(1.25/B[2].width,0);pasa(blur,B[2]);ub.uI.value=B[2].texture;ub.uD.value.set(0,1.25/B[2].height);pasa(blur,B[3]);
      uf.uI.value=RS.texture;uf.uB1.value=B[1].texture;uf.uB2.value=B[3].texture;pasa(fin,null);}};
  const ucp={uI:{value:null}},copia=pant(`uniform sampler2D uI;void main(){gl_FragColor=texture2D(uI,q);}`,ucp);
  return api;
}
