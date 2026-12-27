// Lavabo a medida: siempre se corta del mismo bloque, así al mover un mando cambia la forma y la veta se queda en su sitio.
import * as THREE from './three.module.min.js';
import {marmol,estudio} from './pieza.js';
const V=(x,y,z)=>new THREE.Vector3(x,y,z),mix=(a,b,t)=>a+(b-a)*t,lim=(x,a,b)=>Math.min(b,Math.max(a,x));
const MU=184,MV=58,FONDO=.030,DES=.023;
// contorno por fuera: elipse o rectángulo de esquinas suaves, con el mismo número de puntos para pasar de uno a otro
function elipse(a,b,o){for(let i=0;i<=MU;i++){const t=i/MU*Math.PI*2;o[i*2]=a*Math.cos(t);o[i*2+1]=b*Math.sin(t);}}
function recto(a,b,rc,o){const r=lim(rc,.003,Math.min(a,b)*.98),x=a-r,z=b-r;let k=0;const p=(u,v)=>{o[k++]=u;o[k++]=v;},l=(u0,v0,u1,v1,n)=>{for(let i=0;i<n;i++)p(mix(u0,u1,i/n),mix(v0,v1,i/n));},c=(u,v,g)=>{for(let i=0;i<24;i++){const t=g+i/24*Math.PI/2;p(u+r*Math.cos(t),v+r*Math.sin(t));}};
  l(a,0,a,z,11);c(x,z,0);l(x,b,-x,b,22);c(-x,z,Math.PI/2);l(-a,z,-a,-z,22);c(-x,-z,Math.PI);l(-x,-b,x,-b,22);c(x,-z,Math.PI*1.5);l(a,-z,a,0,11);p(a,0);}
// perfil: [cuánto se mete, altura, cuánto se cierra hacia el desagüe, dentro]
function perfil(re,a,b,h){const L=[],m=Math.min(a,b),rf=re?.005:.007,w=re?.024:.021,tp=re?.012:.022+.20*h,F=FONDO,rx=re?Math.min(.034,m*.3):m*.60,ry=re?Math.min(.034,h-rf-F):h-rf-F,inc=re?.006:0,ve=re?.36:.02;
  for(let k=0;k<12;k++){const t=k/11;L.push([tp*Math.pow(1-t,1.8),t*(h-rf),0,0]);}
  for(let k=1;k<=6;k++){const q=k/6*Math.PI/2;L.push([rf*(1-Math.cos(q)),h-rf+rf*Math.sin(q),0,0]);}
  L.push([w*.5,h,0,.5]);
  for(let k=0;k<=6;k++){const q=k/6*Math.PI/2;L.push([w-rf+rf*Math.sin(q),h-rf+rf*Math.cos(q),0,1]);}
  for(let k=1;k<=22;k++){const t=k/22;if(t<=ve){L.push([w+inc*t/ve,mix(h-rf,F+ry,t/ve),0,1]);}else{const q=(t-ve)/(1-ve)*Math.PI/2;L.push([w+inc+rx*(1-Math.cos(q)),F+ry*(1-Math.sin(q)),0,1]);}}
  for(let k=1;k<=10;k++){const c=k/10;L.push([w+inc+rx,F-.005*c,c,1]);}
  return L;}
const area=(re,a,b,d,rc)=>re?4*(a-d)*(b-d)-(4-Math.PI)*Math.max(rc-d,.003)**2:Math.PI*(a-d)*(b-d);
export function peso({forma,a,b,h}){ // kilos: volumen de la pieza por la densidad del mármol
  const re=forma==='recto',L=perfil(re,a,b,h),rc=.045;let v=0;for(let i=1;i<L.length-10;i++)v+=(area(re,a,b,L[i][0],rc)+area(re,a,b,L[i-1][0],rc))/2*(L[i][1]-L[i-1][1]);return v*2700;}
function malla(){const g=new THREE.BufferGeometry(),n=(MU+1)*MV,A=(k,m)=>{const a=new THREE.BufferAttribute(new Float32Array(n*m),m);g.setAttribute(k,a);return a.array;},P=A('position',3),N=A('normal',3),Q=A('bloque',3),U=A('uv',2),O=A('ao',1),ix=[];A('tang',3).fill(.577);
  for(let j=0;j<MV-1;j++)for(let i=0;i<MU;i++){const a=j*(MU+1)+i;ix.push(a,a+MU+1,a+1,a+1,a+MU+1,a+MU+2);}g.setIndex(ix);g.boundingSphere=new THREE.Sphere(V(0,.1,0),2);
  const o1=new Float32Array((MU+1)*2),o2=new Float32Array((MU+1)*2);
  g.userData.pone=(a,b,h,mo)=>{const Le=perfil(false,a,b,h),Lr=perfil(true,a,b,h);
    for(let j=0;j<MV;j++){const e=Le[j],r=Lr[j],d=mix(e[0],r[0],mo),y=mix(e[1],r[1],mo),c=e[2],de=e[3];elipse(a-d,b-d,o1);if(mo>0)recto(a-d,b-d,.045-d,o2);const oc=de>.6?mix(.50,1,lim((y-FONDO)/(h-FONDO),0,1)):mix(.55,1,lim(y/.05,0,1));
      for(let i=0;i<=MU;i++){let x=o1[i*2],z=o1[i*2+1];if(mo>0){x=mix(x,o2[i*2],mo);z=mix(z,o2[i*2+1],mo);}if(c>0){const l=Math.hypot(x/a,z/b)||1;x=mix(x,DES*x/a/l,c);z=mix(z,DES*z/b/l,c);}const k=j*(MU+1)+i;P[k*3]=x;P[k*3+1]=y;P[k*3+2]=z;U[k*2]=de;O[k]=oc;}}
    Q.set(P);
    for(let j=0;j<MV;j++)for(let i=0;i<=MU;i++){const k=j*(MU+1)+i,ia=j*(MU+1)+(i?i-1:MU-1),ib=j*(MU+1)+(i<MU?i+1:1),ja=(j?j-1:0)*(MU+1)+i,jb=(j<MV-1?j+1:j)*(MU+1)+i,ux=P[ib*3]-P[ia*3],uy=P[ib*3+1]-P[ia*3+1],uz=P[ib*3+2]-P[ia*3+2],vx=P[jb*3]-P[ja*3],vy=P[jb*3+1]-P[ja*3+1],vz=P[jb*3+2]-P[ja*3+2];
      let nx=vy*uz-vz*uy,ny=vz*ux-vx*uz,nz=vx*uy-vy*ux;const l=Math.hypot(nx,ny,nz)||1;N[k*3]=nx/l;N[k*3+1]=ny/l;N[k*3+2]=nz/l;}
    for(const k of['position','normal','bloque','uv','ao'])g.attributes[k].needsUpdate=true;};
  return g;}
export const ACABADOS={pulido:{n:'Pulido',r:.15,c:.45,b:0},apomazado:{n:'Apomazado',r:.52,c:.001,b:0},abujardado:{n:'Abujardado',r:.46,c:.001,b:.85}};
export async function medida(T,{k='macael',piedras}){
  const {r,tex,S:S0}=T,e=new THREE.Scene();e.environment=estudio(r);e.environmentIntensity=.95;
  const M=marmol(await tex(k),{pulido:.15,barniz:.45,esc:1.7,bujarda:0}),g=malla(),o=new THREE.Mesh(g,M);o.castShadow=o.receiveShadow=true;o.frustumCulled=false;e.add(o);
  const lat=new THREE.MeshStandardMaterial({color:'#e2a955',metalness:1,roughness:.26}),des=new THREE.Mesh(new THREE.CylinderGeometry(DES*.97,DES*.97,.005,48),lat);des.position.y=FONDO-.0035;e.add(des);const hu=new THREE.Mesh(new THREE.TorusGeometry(.0135,.0022,12,48),new THREE.MeshStandardMaterial({color:'#15100a',roughness:.6}));hu.rotation.x=Math.PI/2;hu.position.y=.0021;des.add(hu);
  // suelo que solo recoge la sombra, y el bloque del que sale, dibujado a línea
  const su=new THREE.Mesh(new THREE.PlaneGeometry(4,4),new THREE.ShadowMaterial({opacity:.42}));su.rotation.x=-Math.PI/2;su.receiveShadow=true;e.add(su);
  const cs=document.createElement('canvas');cs.width=cs.height=256;{const x=cs.getContext('2d'),q=x.createRadialGradient(128,128,40,128,128,127);q.addColorStop(0,'rgba(0,0,0,.72)');q.addColorStop(.55,'rgba(0,0,0,.38)');q.addColorStop(.8,'rgba(0,0,0,.10)');q.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=q;x.fillRect(0,0,256,256);}
  const sm=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(cs),transparent:true,depthWrite:false}));sm.rotation.x=-Math.PI/2;sm.position.y=.0008;e.add(sm);
  const li=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(1,1,1)),new THREE.LineBasicMaterial({transparent:true,opacity:.34,color:'#fff'}));e.add(li);
  const sol=new THREE.DirectionalLight('#fff1de',2.1);sol.position.set(-1.3,1.9,1.1);sol.castShadow=true;sol.shadow.mapSize.set(1024,1024);Object.assign(sol.shadow.camera,{left:-.9,right:.9,top:.9,bottom:-.9,near:.5,far:5});sol.shadow.radius=7;sol.shadow.bias=-.0004;sol.shadow.normalBias=.008;e.add(sol);
  const c=new THREE.PerspectiveCamera(27,1,.05,20),Q={forma:'ovalado',a:.30,b:.20,h:.14,acabado:'pulido'},A={a:.30,b:.20,h:.14,mo:0,r:.15,c:.45,bu:0},S={giro:.55,alt:.52,vg:.55,va:.52,piedra:k,mz:1,D:1.6,W:1,H:1},p=V();let hecho=false,ult='';
  const api={S,Q,e,c,
    mide(){S.W=T.S.W;S.H=T.S.H;c.aspect=S.W/S.H;c.updateProjectionMatrix();ult='';},
    async piedra(k){S.pide=k;if(k===S.piedra)return;const t=await tex(k),u=M.userData.u;if(S.pide!==k)return;u.uM.value=u.uM2.value;u.uM2.value=t;u.uMz.value=0;S.piedra=k;S.mz=0;},
    tinta(c){li.material.color.set(c);},
    paso(dt,ya){const s=ya?1:1-Math.exp(-dt*8),f=ACABADOS[Q.acabado],b=Q.forma==='redondo'?Q.a:Q.b;S.mz=Math.min(1,S.mz+(ya?1:dt*1.6));M.userData.u.uMz.value=S.mz*S.mz*(3-2*S.mz);
      A.a=mix(A.a,Q.a,s);A.b=mix(A.b,b,s);A.h=mix(A.h,Q.h,s);A.mo=mix(A.mo,Q.forma==='recto'?1:0,s);if(A.mo<.002)A.mo=0;if(A.mo>.998)A.mo=1;A.r=mix(A.r,f.r,s);A.c=mix(A.c,f.c,s);A.bu=mix(A.bu,f.b,s);
      M.roughness=A.r;M.clearcoat=A.c;M.userData.u.uBu.value=A.bu;const q=[A.a,A.b,A.h,A.mo].map(x=>x.toFixed(4)).join();if(q!==ult){ult=q;g.userData.pone(A.a,A.b,A.h,A.mo);li.scale.set(A.a*2+.012,A.h+.006,A.b*2+.012);li.position.y=(A.h+.006)/2;sm.scale.set(A.a*2.62,A.b*2.62,1);}
      S.giro=mix(S.giro,S.vg,s);S.alt=mix(S.alt,S.va,s);const ve=c.fov*Math.PI/360,ho=Math.atan(Math.tan(ve)*c.aspect),R=Math.hypot(A.a,A.b)*.93+.105,al=A.h*.5+Math.min(A.a,A.b)*.55+.09;S.D=mix(S.D,Math.max(R/Math.sin(ho),al/Math.sin(ve)),s);},
    pinta(){const y=A.h*.42;c.position.set(Math.sin(S.giro)*Math.cos(S.alt)*S.D,y+Math.sin(S.alt)*S.D,Math.cos(S.giro)*Math.cos(S.alt)*S.D);c.lookAt(0,y,0);r.render(e,c);},
    // líneas de cota: van siempre por el lado que mira a la cámara
    cotas(){const sx=Math.sin(S.giro)>=0?1:-1,sz=Math.cos(S.giro)>=0?1:-1,a=A.a+.006,b=A.b+.006,f=.055,P=(x,y,z)=>{p.set(x,y,z).project(c);return[(p.x*.5+.5)*S.W,(.5-p.y*.5)*S.H];};
      return[{k:'an',p:P(-a,0,sz*(b+f)),q:P(a,0,sz*(b+f)),t:Math.round(Q.a*200)},{k:'fo',p:P(sx*(a+f),0,-b),q:P(sx*(a+f),0,b),t:Math.round((Q.forma==='redondo'?Q.a:Q.b)*200)},{k:'al',p:P(-sx*(a+.028),0,sz*b),q:P(-sx*(a+.028),A.h+.006,sz*b),t:Math.round(Q.h*100)}];}};
  return api;}
