// La serpiente: una malla ligera con la escultura horneada en texturas. La tarjeta gráfica la dobla siguiendo un camino.
import * as THREE from './three.module.min.js';
import {lee} from './heroe.js';
const ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x);},mix=(a,b,t)=>a+(b-a)*t;
export const LH=.128,R0=.172,RN=R0*LH,RB=.036,LZ=.744;          // cabeza, cuello, cuerpo y baldosa de escamas
export const DF=1.0,NF=200,NR=312,NP=NF+NR+1;                    // muestras del camino: más finas cerca de la cabeza
export const radio=(d,L)=>{const a=mix(RN,RB,ss(LH*1.2,.95,d)),c=L-d;return a*Math.pow(Math.min(1,Math.max(0,c/.85)),.55);};
export const muestra=(i,L)=>i<=NF?i/NF*DF:DF+(i-NF)/NR*(L-DF);   // distancia al hocico de cada muestra
// la malla viene como texto: una cabecera y un anillo por línea, cada punto como diferencia con el anterior (sitio, normal y tangente)
const anillos=async u=>{const r=await fetch(u);if(!r.ok)throw new Error(u+' '+r.status);const b=await r.json(),{anillos:lu,puntos:lv,ojos:oj}=b[0],n=lu*lv*3,P=new Int16Array(n),N=new Int8Array(n),T=new Int8Array(n);
  for(let i=0;i<lu;i++){const f=b[i+1],a=[0,0,0,0,0,0,0,0,0];for(let j=0;j<lv;j++){const k=(i*lv+j)*3;for(let c=0;c<9;c++)a[c]+=f[j*9+c];for(let c=0;c<3;c++){P[k+c]=a[c];N[k+c]=a[3+c];T[k+c]=a[6+c];}}}return{lu,lv,oj,P,N,T};};
export async function piel(base='img/'){ // descarga única para todas las serpientes
  const t=async(n,srgb,rep)=>{const i=await lee(base+n),x=new THREE.Texture(i);x.flipY=false;x.wrapS=THREE.RepeatWrapping;x.wrapT=rep?THREE.RepeatWrapping:THREE.ClampToEdgeWrapping;x.anisotropy=8;x.needsUpdate=true;return x;};
  const [m,cn,cd,bn,bd]=await Promise.all([anillos(base+'serp.json'),t('serp-cn.jpg'),t('serp-cd.jpg'),t('serp-bn.jpg',0,1),t('serp-bd.jpg',0,1)]);
  return{...m,cn,cd,bn,bd};}
// malla: filas de la cabeza y, detrás, tubo del cuerpo. aU = (distancia del marco, vuelta, fila de la textura, largo en unidades de escama)
export function malla(K,L,q=1){const{lu,lv,P,N,T}=K,pos=[],nor=[],tan=[],au=[],ix=[];const col=lv/q,filas=[];for(let i=0;i<lu-1;i+=q)filas.push(i);filas.push(lu-1);
  const zf=[];for(let i=0;i<lu;i++){let z=0;for(let j=0;j<lv;j++)z+=P[(i*lv+j)*3+2];zf.push(z/lv/32767*2);}
  for(const i of filas){const z=zf[i],d=z<0?LH*(1-z):LH,s=i/(lu-1);for(let j=0;j<=lv;j+=q){const k=(i*lv+j%lv)*3,x=P[k]/16383.5,y=P[k+1]/16383.5,w=P[k+2]/16383.5;pos.push(x*LH,y*LH,(z<0?w-z:w)*LH);nor.push(N[k]/127,N[k+1]/127,N[k+2]/127);tan.push(T[k]/127,T[k+1]/127,T[k+2]/127);au.push(d,j/lv,(s*2047+.5)/2048,z);}}
  for(let i=0;i<filas.length-1;i++)for(let j=0;j<col;j++){const a=i*(col+1)+j,b=a+col+1;ix.push(a,b,a+1,a+1,b,b+1);}
  const m=col/2,D=[];let d=LH*(1-zf[0]);const p1=q>1?.018:.0042,p2=q>1?.022:.0095;while(d<DF){D.push(d);d+=p1;}while(d<L-.004){D.push(d);d+=p2;}D.push(L);let ze=zf[0],b0=pos.length/3;
  D.forEach((d,i)=>{if(i)ze-=(d-D[i-1])/(LH*Math.max(.12,radio((d+D[i-1])/2,L)/RN));const r=Math.max(.0004,radio(d,L)),dr=(radio(Math.min(L,d+.004),L)-radio(Math.max(0,d-.004),L))/.008;
    for(let j=0;j<=m;j++){const a=(j/m*2-1)*Math.PI,x=Math.sin(a),y=Math.cos(a),q=1/Math.hypot(1,dr);pos.push(x*r,y*r,0);nor.push(x*q,y*q,-(-dr)*q);tan.push(0,0,1);au.push(d,j/m,-1,ze);}
    if(i)for(let j=0;j<m;j++){const a=b0+i*(m+1)+j,b=a-(m+1);ix.push(a,b,a+1,a+1,b,b+1);}});
  // costura entre la última fila del cuello (el doble de puntos) y el cuerpo
  for(let j=0;j<m;j++){const a=b0+j,c=2*j;ix.push(a,c+1,a+1,a,c,c+1,a+1,c+1,c+2);}
  const g=new THREE.BufferGeometry(),A=(k,a,n)=>g.setAttribute(k,new THREE.BufferAttribute(new Float32Array(a),n));A('position',pos,3);A('normal',nor,3);A('aT',tan,3);A('aU',au,4);g.setIndex(ix);g.boundingSphere=new THREE.Sphere(new THREE.Vector3(),50);return g;}
export const VCOM=`
attribute vec3 aT;attribute vec4 aU;uniform highp sampler2D uCam;uniform float uL,uCorte;float fino(){return mix(.40,1.,smoothstep(0.,.62,uCorte-aU.x));}
vec4 lee(highp sampler2D t,int f,float q){int i=int(floor(q));return mix(texelFetch(t,ivec2(i,f),0),texelFetch(t,ivec2(min(i+1,${NP-1}),f),0),q-float(i));}
float qd(float d){return d<${DF.toFixed(3)}?d*${(NF/DF).toFixed(3)}:${NF}.+(d-${DF.toFixed(3)})/(uL-${DF.toFixed(3)})*${NR}.;}
vec4 gP,gU;mat3 gM;void marco(highp sampler2D t){float q=clamp(qd(aU.x),0.,${NP-1}.);gP=lee(t,0,q);vec3 T=normalize(lee(t,1,q).xyz);gU=lee(t,2,q);vec3 U=normalize(gU.xyz-T*dot(gU.xyz,T));gM=mat3(cross(U,T),U,T);}
`;
export const ruidoGL=`float hx(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}float nx(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hx(i),hx(i+vec2(1,0)),f.x),mix(hx(i+vec2(0,1)),hx(i+vec2(1,1)),f.x),f.y);}
vec3 tri(sampler2D t,vec3 p,vec3 n,float e){vec3 w=pow(abs(n),vec3(5.));w/=w.x+w.y+w.z;return texture2D(t,p.zy*e+.13).rgb*w.x+texture2D(t,p.xz*e).rgb*w.y+texture2D(t,p.xy*e+.37).rgb*w.z;}`;
export function serpiente(K,{L,veta,foco}){
  const dat=()=>{const t=new THREE.DataTexture(new Float32Array(NP*3*4),NP,3,THREE.RGBAFormat,THREE.FloatType);t.minFilter=t.magFilter=THREE.NearestFilter;t.generateMipmaps=false;t.needsUpdate=true;return t;};
  const cam=dat(),des=dat(),u={uCam:{value:cam},uDes:{value:des},uL:{value:L},uCn:{value:K.cn},uCd:{value:K.cd},uBn:{value:K.bn},uBd:{value:K.bd},uM:{value:veta},uM2:{value:veta},uMz:{value:1},uFr:{value:9},uLat:{value:.62},uGr:{value:new THREE.Color('#f0bd76')},uAcc:{value:new THREE.Color('#7fe3a6')},uDedo:{value:new THREE.Vector3(-9,.1,0)},uCorte:{value:99},uPie:{value:0},uT:{value:0},uAO:{value:0},uSue:{value:0},...foco.u};
  const m=new THREE.MeshPhysicalMaterial({color:'#fff',roughness:.4,metalness:0,clearcoat:1,clearcoatRoughness:.2});
  m.onBeforeCompile=s=>{Object.assign(s.uniforms,u);
    s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\n'+VCOM+'uniform highp sampler2D uDes;varying vec3 vB,vNb,vTv,vW;varying vec4 vU;varying vec2 vEn;')
      .replace('#include <beginnormal_vertex>','marco(uDes);vB=gP.xyz+gM*position;vNb=gM*normal;marco(uCam);vec3 objectNormal=gM*normal;vTv=normalize(normalMatrix*(gM*aT));vU=aU;vEn=vec2(gP.w,gU.w);')
      .replace('#include <begin_vertex>','vec3 transformed=gP.xyz+gM*position*fino();vW=transformed;');
    s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
uniform sampler2D uCn,uCd,uBn,uBd,uM,uM2;uniform float uMz,uFr,uLat,uT,uAO,uSue;uniform vec3 uGr,uAcc,uDedo;uniform float uCorte,uPie;varying vec3 vB,vNb,vTv,vW;varying vec4 vU;varying vec2 vEn;${foco.g}${ruidoGL}
float gAO=1.,gBor=0.,gLat=0.,gPet=0.,gMar=0.,gD=1.,gR=.5,gLod=0.;vec3 gN;`)
    .replace('#include <map_fragment>',`
  float mh=smoothstep(-.21,-.12,vU.w);vec2 uh=vec2(vU.y,max(vU.z,0.)),ub=vec2(vU.y,vU.w/${LZ});
  vec4 tn=mix(texture2D(uBn,ub),texture2D(uCn,uh),mh),td=mix(texture2D(uBd,ub),texture2D(uCd,uh),mh);
  vec2 fw=fwidth(ub*vec2(1536.,1024.));gLod=max(0.,log2(max(fw.x,fw.y)));
  gN.xy=tn.xy*2.-1.;gN.z=sqrt(max(.02,1.-dot(gN.xy,gN.xy)));gAO=tn.z;gD=td.x;gR=td.y;
  float ds=vU.x-(vU.x<${(LH+.0001).toFixed(4)}?max(0.,vU.w)*${LH}:0.);
  if(ds>uCorte)discard;float gTre=uPie*(1.-smoothstep(.0,.03,uCorte-ds+(gR-.5)*.09+(nx(vec2(vU.y*9.,ds*16.))-.5)*.12-.24*uPie));float gSal=mix(mix(.02,.5,uPie),1.,smoothstep(0.,mix(.15,.06,uPie),uCorte-ds));
  float ru=(gR-.5)*.050+(nx(vec2(vU.y*70.,vU.w*22.))-.5)*.030+(1.-gD)*.012;float fr=ds+ru-uFr;gPet=smoothstep(0.,.006,fr);gBor=exp(-fr*fr/.00011)*step(uFr,8.9);
  float dd=ds-uDedo.x+(gR-.5)*.03;float dedo=uDedo.z*exp(-dd*dd/(uDedo.y*uDedo.y))*(.55+.45*sin(gR*40.+uT*5.))*smoothstep(.10,.5,gD);
  gLat=1.-smoothstep(-.004,.004,ds-uLat);float met=max(gPet*gLat,dedo);gMar=max(gPet*(1.-gLat),gTre);
  float su=1.-smoothstep(.04,.36,gD),fi=smoothstep(.10,.30,gD)*(1.-smoothstep(.30,.62,gD));
  vec3 al=mix(tri(uM,vB,vNb,2.1),tri(uM2,vB,vNb,2.1),uMz);al=pow(al,vec3(2.2));
  float ti=nx(vec2(vU.y*9.,vU.w*3.));vec3 pi=mix(vec3(.0052,.0050,.0048),vec3(.0135,.0112,.0086),ti*.6+gR*.4);pi+=vec3(.030,.026,.021)*fi*.55;pi=mix(pi,vec3(.0035,.0028,.0024),su);pi=mix(pi,vec3(.030,.022,.012),smoothstep(.74,.92,abs(vU.y*2.-1.))*.7*(1.-su));
  vec3 or=uGr*mix(.90,1.06,gR);or=mix(vec3(.052,.021,.007),or,smoothstep(.02,.40,gD));or*=mix(.62,1.,smoothstep(.15,.85,gAO));
  vec3 ma=al*mix(.62,1.,smoothstep(.0,.45,gD));
  diffuseColor.rgb=mix(mix(pi,ma,gMar),or,met);gAO*=gSal;`)
    .replace('#include <roughnessmap_fragment>',`float mi=(nx(vec2(vU.y*900.,vU.w*140.))-.5);float rP=.30+.12*(gR-.5)+.26*su+mi*.08,rO=.205+.09*(gR-.5)+.32*su+mi*.06,rM=.30+.16*su;float roughnessFactor=mix(mix(rP,rM,gMar),rO,met)+min(.16,gLod*.035);`)
    .replace('#include <metalnessmap_fragment>','float metalnessFactor=met;')
    .replace('#include <normal_fragment_maps>',`{vec3 n0=normal,t=normalize(vTv-n0*dot(vTv,n0)),b=cross(n0,t);float k=mix(1.,.72,gMar);normal=normalize(t*gN.x*k+b*gN.y*k+n0*gN.z);}`)
    .replace('#include <clearcoat_normal_fragment_begin>','#include <clearcoat_normal_fragment_begin>\nclearcoatNormal=normal;')
    .replace('#include <lights_physical_fragment>',`#include <lights_physical_fragment>
  material.clearcoat=mix(mix(1.-su*.9,.30*(1.-su),gMar),.0,met);material.clearcoatRoughness=mix(.11+.09*gR,.14,gMar)+min(.2,gLod*.04);`)
    .replace('#include <emissivemap_fragment>',`totalEmissiveRadiance+=(mix(vec3(1.9,.62,.10),uAcc*.9,.25*(1.-gLat)))*gBor*(.25+1.5*su)*1.3;`)
    .replace('#include <aomap_fragment>',`{float a=gAO,gSalV=mix(mix(.02,.5,uPie),1.,smoothstep(0.,mix(.15,.06,uPie),uCorte-vU.x));vec3 nw=normalize(vNb);float en=vEn.x*uAO;float jun=mix(1.,mix(1.,.16,pow(abs(nw.y),2.2)*(nw.y>0.?vEn.y:1.)),en);a*=jun;float su2=uSue*(1.-smoothstep(.02,.12,vW.y));a*=1.-su2*.72;
  reflectedLight.indirectDiffuse*=a*a*.55+a*.45;float se=gSalV*clamp(pow(max(dot(normal,geometryViewDir),0.)+a,exp2(-16.*material.roughness-1.))-1.+a,0.,1.);reflectedLight.indirectSpecular*=mix(se,1.,.10);reflectedLight.directDiffuse*=mix(.35,1.,a);reflectedLight.directSpecular*=mix(.12,1.,a);clearcoatSpecularIndirect*=se;clearcoatSpecularDirect*=mix(.12,1.,a);
  if(gMar>.01){reflectedLight.indirectDiffuse+=al*gMar*vec3(.045,.038,.030)*(1.-a*.5);}}`)
    .replace('#include <opaque_fragment>','#include <opaque_fragment>\ngl_FragColor.a=foco(vViewPosition.z);');};
  const g=malla(K,L),o=new THREE.Mesh(g,m);o.frustumCulled=false;o.receiveShadow=true;const li0=new THREE.Mesh(malla(K,L,6),new THREE.MeshBasicMaterial({colorWrite:false,depthWrite:false}));li0.frustumCulled=false;li0.castShadow=true;
  const dp=new THREE.MeshDepthMaterial({depthPacking:THREE.RGBADepthPacking});dp.onBeforeCompile=s=>{Object.assign(s.uniforms,{uCam:u.uCam,uL:u.uL,uCorte:u.uCorte});s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\n'+VCOM).replace('#include <begin_vertex>','marco(uCam);vec3 transformed=gP.xyz+gM*position*fino();');};li0.customDepthMaterial=dp;
  // ojos
  const cab=new THREE.Group();cab.matrixAutoUpdate=false;const uo={uCol:{value:new THREE.Color('#38d94f')},uCie:{value:0},uPu:{value:.24},uGem:{value:0},uMir:{value:new THREE.Vector2()},uT:u.uT,...foco.u};
  for(let k=0;k<2;k++){const q=K.oj.slice(k*7,k*7+7),mo=new THREE.MeshPhysicalMaterial({color:'#000',roughness:.12,clearcoat:1,clearcoatRoughness:.02}),e=new THREE.Mesh(new THREE.SphereGeometry(q[6]*LH,48,32),mo);e.position.set(q[0]*LH,q[1]*LH,q[2]*LH);
    const n=new THREE.Vector3(q[3]*.72,q[4]*.72,q[5]*.72+.60).normalize(),x=new THREE.Vector3(0,1,0).cross(n).normalize(),y=n.clone().cross(x);e.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x,y,n));
    mo.onBeforeCompile=s=>{Object.assign(s.uniforms,uo);s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vO,vVo;').replace('#include <begin_vertex>','#include <begin_vertex>\nvO=normalize(position);vVo=(inverse(modelViewMatrix)*vec4(0.,0.,0.,1.)).xyz-position;');
      s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>\nvarying vec3 vO,vVo;uniform vec3 uCol;uniform float uCie,uPu,uGem,uT;uniform vec2 uMir;${foco.g}${ruidoGL}`)
      .replace('#include <map_fragment>',`vec3 no=normalize(vO),vi=normalize(vVo);vec3 re=refract(-vi,no,.75);vec3 p=no;float tt=(p.z-.80)/max(-re.z,.05);p+=re*clamp(tt,0.,.5)*step(.0,p.z);vec2 q=p.xy-uMir*.22;float R=length(q)*1.02,an=atan(q.y,q.x);
        float fb=nx(vec2(an*14.,R*3.))*.55+nx(vec2(an*37.,R*7.+3.))*.45;float fi=pow(nx(vec2(an*62.,R*2.5)),1.6);vec3 cl=mix(uCol,vec3(.95,.78,.22)*max(uCol.g,uCol.r),.42);vec3 ir=mix(cl*2.3,uCol*.95,smoothstep(.08,.36,R+(fb-.5)*.40));ir=mix(ir,uCol*uCol*.10,smoothstep(.42,.80,R+(fb-.5)*.22));ir*=.28+.85*fb+.75*fi*smoothstep(.75,.2,R);ir*=mix(1.,.30,smoothstep(-.10,.62,q.y+R*.15));
        float w=uPu*(1.+.05*sin(uT*1.7));float pu=length(q/vec2(w*(1.-smoothstep(.2,.82,abs(q.y))*.55)+.012,.80));float pp=1.-smoothstep(.86,1.05,pu);
        vec3 ge=uCol*(.22+1.5*pow(max(0.,1.-length(q-vec2(-.18,-.34))*1.25),2.))+uCol*uCol*.25*abs(sin(an*4.+R*7.))*(1.-R);ir=mix(mix(ir,vec3(.001),pp),ge,uGem);ir*=1.-smoothstep(.80,.97,R)*.92;diffuseColor.rgb=ir*.5;`)
      .replace('#include <emissivemap_fragment>','totalEmissiveRadiance+=ir*mix(.34,.20,uGem);').replace('#include <normal_fragment_maps>','').replace('#include <opaque_fragment>','#include <opaque_fragment>\ngl_FragColor.a=foco(vViewPosition.z);');};
    cab.add(e);}
  // lengua bífida
  const lg=new THREE.BufferGeometry(),lp=[],li=[];{const n=22;const tira=(sx)=>{const b=lp.length/3;for(let i=0;i<=n;i++){const t=i/n,h=Math.max(0,(t-.52)/.48),x=sx*h*h*.22,w=.030*(1-.82*ss(.1,1,t));lp.push(x-w,0,t,x+w,0,t);if(i)li.push(b+i*2-2,b+i*2-1,b+i*2,b+i*2-1,b+i*2+1,b+i*2);}};tira(1);tira(-1);}
  lg.setAttribute('position',new THREE.BufferAttribute(new Float32Array(lp),3));lg.setIndex(li);lg.computeVertexNormals();const ul={uS:{value:0},uV:{value:0},...foco.u},lm=new THREE.MeshPhysicalMaterial({color:'#1c0508',roughness:.3,clearcoat:.8,clearcoatRoughness:.15,side:THREE.DoubleSide});
  lm.onBeforeCompile=s=>{Object.assign(s.uniforms,ul);s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nuniform float uS,uV;').replace('#include <begin_vertex>',`vec3 transformed=position;float lz=transformed.z;transformed*=${(LH*.62).toFixed(4)}*vec3(1.,1.,uS);transformed.y+=lz*lz*uV*.022;`);s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\n'+foco.g).replace('#include <opaque_fragment>','#include <opaque_fragment>\ngl_FragColor.a=foco(vViewPosition.z);');};
  const len=new THREE.Mesh(lg,lm);len.position.set(0,-.052*LH,.945*LH);len.visible=false;cab.add(len);
  const T=new THREE.Vector3(),U=new THREE.Vector3(),B=new THREE.Vector3(),P=new THREE.Vector3();
  return{malla:o,ligera:li0,cab,u,uo,ul,len,m,L,cam,des,cabeza:P,mira:T,
    // P,U: listas planas de NP puntos del hocico a la cola; W: apoyo y si tiene otra vuelta encima
    pone(tx,P3,U3,W,dir){const a=tx.image.data;for(let i=0;i<NP;i++){const p=i*3,q=Math.max(0,i-1)*3,r=Math.min(NP-1,i+1)*3,k=(NP+i)*4,h=(NP*2+i)*4;a[i*4]=P3[p];a[i*4+1]=P3[p+1];a[i*4+2]=P3[p+2];a[i*4+3]=W[i*2];const x=P3[q]-P3[r],y=P3[q+1]-P3[r+1],z=P3[q+2]-P3[r+2],l=Math.hypot(x,y,z)||1;a[k]=x/l;a[k+1]=y/l;a[k+2]=z/l;a[h]=U3[p];a[h+1]=U3[p+1];a[h+2]=U3[p+2];a[h+3]=W[i*2+1];}
      if(dir)for(let i=0;i<NP;i++){const d=i/NF*DF;if(d>LH+.10)break;const w=1-ss(LH+.004,LH+.09,d),k=(NP+i)*4;let x=mix(a[k],dir.x,w),y=mix(a[k+1],dir.y,w),z=mix(a[k+2],dir.z,w);const l=Math.hypot(x,y,z)||1;a[k]=x/l;a[k+1]=y/l;a[k+2]=z/l;}tx.needsUpdate=true;
      if(tx===cam){const q=LH/DF*NF,i=q|0,f=q-i,g=(o,v)=>{const k=(o+i)*4;v.set(a[k]*(1-f)+a[k+4]*f,a[k+1]*(1-f)+a[k+5]*f,a[k+2]*(1-f)+a[k+6]*f);};g(0,P);g(NP,T);T.normalize();g(NP*2,U);U.addScaledVector(T,-U.dot(T)).normalize();B.crossVectors(U,T);cab.matrix.makeBasis(B,U,T).setPosition(P);cab.matrixWorldNeedsUpdate=true;}}};
}
