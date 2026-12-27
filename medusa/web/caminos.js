// Por dónde pasa la serpiente: espiral del lavabo, cuello, eses por la encimera, segunda espiral y grifo.
import * as THREE from './three.module.min.js';
import {muestra,RB,NP} from './serpiente.js';
const V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z),mix=(a,b,t)=>a+(b-a)*t,lim=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=lim((x-a)/(b-a));return x*x*(3-2*x);};
export const VU=4.93,R1=.124,R2=.213,PASO=.0585,HC=PASO*3,PISO=.92;       // vueltas, radio abajo y arriba, alto, vuelta que apoya en el suelo
export const radioC=h=>R1+(R2-R1)*(1-Math.pow(1-h,1.75));
const altU=u=>{const z=lim((u-PISO)/(VU-1.91));return mix(z,z*z*(3-2*z),.10)*HC;};
const espiral=(cx,cz)=>{const p=[],n=1100;for(let i=0;i<=n;i++){const u=i/n*VU,a=u*Math.PI*2,h=altU(u)/HC,r=radioC(h)+.030*Math.exp(-a/.55);p.push(V(cx+r*Math.cos(a),h*HC,cz+r*Math.sin(a)));}return p;};
const curva=(pts,n=700)=>new THREE.CatmullRomCurve3(pts,false,'centripetal').getPoints(n);
const DS=.004;
class Ruta{constructor(p){const L=[0];for(let i=1;i<p.length;i++)L.push(L[i-1]+p[i].distanceTo(p[i-1]));const T=L[L.length-1],n=Math.round(T/DS);this.T=T;this.n=n;this.p=[];let k=0;for(let i=0;i<=n;i++){const s=T*i/n;while(k<L.length-2&&L[k+1]<s)k++;this.p.push(p[k].clone().lerp(p[k+1],(s-L[k])/Math.max(L[k+1]-L[k],1e-9)));}
  this.t=new Float32Array((n+1)*3);for(let i=0;i<=n;i++){const a=this.p[Math.max(0,i-1)],b=this.p[Math.min(n,i+1)],l=a.distanceTo(b)||1;this.t.set([(b.x-a.x)/l,(b.y-a.y)/l,(b.z-a.z)/l],i*3);}}
  suma(k,w,o){const i=Math.min(this.n,Math.max(0,Math.round(k/this.T*this.n)))*3;o[0]+=this.t[i]*w;o[1]+=this.t[i+1]*w;o[2]+=this.t[i+2]*w;}}
const E1=espiral(0,0),F=E1[E1.length-1],aF=VU*Math.PI*2,tF=V(-Math.sin(aF),0,Math.cos(aF)),oF=V(Math.cos(aF),0,Math.sin(aF)),rel=(k,y,r)=>F.clone().addScaledVector(tF,k).addScaledVector(oF,r).add(V(0,y,0)),previo=E1[E1.length-60];
const RE=new Ruta(E1);export const LE=RE.T,LN=.70,L=LE+LN;
const corta=pts=>{const c=curva([previo,F,...pts],900);let j=0,b=1e9;c.forEach((x,i)=>{const d=x.distanceTo(F);if(d<b){b=d;j=i;}});return c.slice(j);};
const GRIFO=new Ruta(corta([rel(.095,.014,-.002),rel(.165,.082,-.006),rel(.172,.180,-.020),rel(.140,.262,-.060),rel(.082,.292,-.115),rel(.032,.262,-.166),rel(.004,.205,-.196),rel(-.006,.150,-.212)]));
const MIRA=new Ruta(corta([rel(.09,.018,.004),V(.232,.232,.062),V(.150,.272,.128),V(.045,.292,.125),V(-.040,.328,.088),V(-.066,.385,.062),V(-.045,.440,.082),V(-.014,.460,.150),V(.0,.450,.245),V(.002,.436,.36)]));
export const LM=MIRA.T;
export const vert={c2:V(0,0,2.25),alza:[V(.240,.218,.005),V(.268,.300,.090),V(.280,.350,.200),V(.284,.330,.320),V(.286,.245,.425),V(.285,.130,.500),V(.280,.040,.575),V(.262,.004,.665),V(.205,0,.770)],s:[V(.292,0,.06),V(.285,0,.26),V(.06,0,.47),V(-.24,0,.66),V(-.27,0,.90),V(-.02,0,1.10),V(.255,0,1.30),V(.262,0,1.58),V(.180,0,1.86),V(.156,0,2.08)]};
export const hori={c2:V(-2.12,0,.12),alza:[V(.240,.218,.005),V(.262,.310,.090),V(.215,.372,.200),V(.105,.360,.300),V(-.015,.275,.365),V(-.105,.160,.392),V(-.190,.055,.400),V(-.285,.004,.385),V(-.40,0,.330)],s:[V(.295,0,.05),V(.255,0,.30),V(.0,0,.44),V(-.30,0,.36),V(-.52,0,.08),V(-.78,0,-.14),V(-1.08,0,-.06),V(-1.30,0,.10),V(-1.56,0,.02),V(-1.80,0,-.26),V(-1.955,0,-.10)]};
// vuelta en la que está cada punto del cuerpo (para saber qué tiene debajo y encima)
const uDe=(()=>{const n=RE.n,t=new Float32Array(n+1);let ac=0;for(let i=1;i<=n;i++){const a=RE.p[i-1],b=RE.p[i];let d=Math.atan2(b.z,b.x)-Math.atan2(a.z,a.x);if(d<-1)d+=Math.PI*2;ac+=d/(Math.PI*2);t[i]=ac;}return a=>{const q=lim(a/LE)*n,i=Math.min(n-1,q|0);return mix(t[i],t[i+1],q-i);};})();
const arco=(()=>{const n=600,t=new Float32Array(n+1);for(let i=0;i<=n;i++){let lo=0,hi=LE;for(let k=0;k<22;k++){const m=(lo+hi)/2;uDe(m)<i/n*VU?lo=m:hi=m;}t[i]=lo;}return u=>{const q=lim(u/VU)*n,i=Math.min(n-1,q|0);return mix(t[i],t[i+1],q-i);};})();
const D=Float32Array.from({length:NP},(_,i)=>muestra(i,L));
export function camino(o){
  const E2=espiral(o.c2.x,o.c2.z),m=curva([V(previo.x,0,previo.z),V(F.x,0,F.z),...o.s,V(E2[0].x,0,E2[0].z),V(E2[40].x,0,E2[40].z)],2600);let i0=0,i1=0,a=1e9,b=1e9;m.forEach((p,i)=>{const d=Math.hypot(p.x-F.x,p.z-F.z),e=Math.hypot(p.x-E2[0].x,p.z-E2[0].z);if(i<900&&d<a){a=d;i0=i;}if(e<b){b=e;i1=i;}});
  const ME=new Ruta(m.slice(i0,i1+1)),ALZA=new Ruta(corta(o.alza)),R=[RE.p,ME.p.slice(1),new Ruta(E2).p.slice(1),GRIFO.p.slice(1).map(p=>p.clone().add(o.c2))],T=[LE,LE+ME.T,2*LE+ME.T,2*LE+ME.T+GRIFO.T];
  // todo seguido, con su distancia
  const pts=[].concat(...R),n=pts.length-1,xyz=new Float32Array((n+1)*3),dist=new Float32Array(n+1);pts.forEach((p,i)=>xyz.set([p.x,p.y,p.z],i*3));{const lo=[LE,ME.T,LE,GRIFO.T];let i=0,d0=0;R.forEach((q,j)=>{const m=q.length-(j?0:1);for(let k=1;k<=m;k++)dist[i+k]=d0+lo[j]*k/m;i+=m;d0+=lo[j];});}
  const TT=dist[n],bus=new Int32Array(4001);for(let i=0,j=0;i<=4000;i++){while(j<n-1&&dist[j+1]<i/4000*TT)j++;bus[i]=j;}
  const [a1,a2,a3]=T;let bx=0,by=0,bz=0;
  const en=a=>{if(a<=0){const l=Math.hypot(xyz[3]-xyz[0],xyz[5]-xyz[2]);bx=xyz[0]+(xyz[3]-xyz[0])/l*a;by=0;bz=xyz[2]+(xyz[5]-xyz[2])/l*a;return;}if(a>=TT){const k=n*3,l=dist[n]-dist[n-1],f=(a-TT)/l;bx=xyz[k]+(xyz[k]-xyz[k-3])*f;by=xyz[k+1]+(xyz[k+1]-xyz[k-2])*f;bz=xyz[k+2]+(xyz[k+2]-xyz[k-1])*f;return;}
    let j=bus[Math.min(4000,a/TT*4000|0)];while(j<n-1&&dist[j+1]<a)j++;const f=(a-dist[j])/(dist[j+1]-dist[j]||1),k=j*3;bx=xyz[k]+(xyz[k+3]-xyz[k])*f;by=xyz[k+1]+(xyz[k+4]-xyz[k+1])*f;bz=xyz[k+2]+(xyz[k+5]-xyz[k+2])*f;};
  const q3=[0,0,0];
  return{c2:o.c2,a1,a2,a3,fin:a3+LN,ini:a1+LN,
    // A: por dónde va el hocico. m,g,z: posturas del cuello (te mira, grifo, se alza). w: cuánto manda ya el camino. gi,ca: giro y cabeceo de la mirada
    pon({A,m=0,g=1,z=0,w=0,gi=0,ca=0,t=0,vida=0},P,U,W){
      // la última vuelta va por encima de la anterior y, al terminar, se asienta y cierra el borde
      const sube=PASO*(1-ss(a3+.24,a3+LN-.02,A));
      const aT=A-L,bj=aT>0?altU(uDe(aT)+PISO):0,rim=Math.max(0,HC-bj);
      for(let i=0;i<NP;i++){const a=A-D[i];en(a);if(a<a1){const y=by-bj;by=y>.012?y:y<-.012?0:(y+.012)*(y+.012)/.048;}else if(a<a2)by=rim*(1-ss(0,.55,a-a1));else if(sube>0)by+=sube*(a<a3?Math.max(0,uDe(a-a2)-VU+.99):.99);const k=i*3;P[k]=bx;P[k+1]=by;P[k+2]=bz;
        // apoyo: 1 si hay vuelta o suelo pegado; y si otra vuelta le pasa por encima
        const c1=1-ss(a1-.05,a1+.10,a),c2=ss(a2-.05,a2+.05,a)*(1-ss(a3-.05,a3+.10,a));let en1=Math.max(c1,c2),sob=0;if(c1>.01){const u=uDe(a);sob=u+1<VU?1-ss(-.25,.02,arco(u+1)-Math.min(A-.3,a1)):0;}else if(c2>.01){const u=uDe(a-a2);sob=u+1<VU?1-ss(-.25,.02,a2+arco(u+1)-Math.min(A-.3,a3)):0;}W[i*2]=en1;W[i*2+1]=sob;U[k]=0;U[k+1]=1;U[k+2]=0;}
      // cuello suelto: se integra desde el borde
      const E=A-a1;let io=-1;if(w<1&&E>0)for(let i=NP-1;i>=0;i--)if(A-D[i]>=a1){io=i;break;}
      if(io>=0){let ox=0,oy=0,oz=0,k=0;en(a1);let px=bx,py=rim,pz=bz;const v=1-w;
        for(let i=io;i>=0;i--){const k1=A-D[i]-a1,dk=k1-k,km=(k+k1)/2;q3[0]=q3[1]=q3[2]=0;if(m)MIRA.suma(km,m,q3);if(g)GRIFO.suma(km,g,q3);if(z)ALZA.suma(km,z,q3);let[x,y,zz]=q3;const l=Math.hypot(x,y,zz)||1;x/=l;y/=l;zz/=l;
          const f=km/E,al=ss(.38,1,f),yg=gi*al*.20+vida*(.075*Math.sin(t*.83+f*4.2)*f+.03*Math.sin(t*1.7+f*7.)*f),pg=ca*al*.20+vida*(.050*Math.sin(t*.61+f*3.4+1.3)*f);let c=Math.cos(yg),s=Math.sin(yg);[x,zz]=[x*c+zz*s,zz*c-x*s];c=Math.cos(pg);s=Math.sin(pg);[y,zz]=[y*c+zz*s,zz*c-y*s];
          const j=i*3,cx=P[j],cy=P[j+1],cz=P[j+2];ox+=(x*dk-(cx-px))*v;oy+=(y*dk-(cy-py))*v;oz+=(zz*dk-(cz-pz))*v;px=cx;py=cy;pz=cz;P[j]=cx+ox;const yy=cy+oy;P[j+1]=yy>.02?yy:yy<-.02?0:(yy+.02)*(yy+.02)/.08;P[j+2]=cz+oz;k=k1;}}
      // la espalda acompaña la curva sin retorcerse
      const lleva=(i0,rec)=>{let ux=0,uy=1,uz=0;for(let i=i0;i>=0;i--){const a=Math.max(0,i-1)*3,b=Math.min(NP-1,i+1)*3;let x=P[a]-P[b],y=P[a+1]-P[b+1],z=P[a+2]-P[b+2];const l=Math.hypot(x,y,z)||1;x/=l;y/=l;z/=l;const d=ux*x+uy*y+uz*z;ux-=x*d;uy-=y*d;uz-=z*d;const n=Math.hypot(ux,uy,uz)||1;ux/=n;uy/=n;uz/=n;U[i*3]=ux;U[i*3+1]=uy;U[i*3+2]=uz;
          if(i===26&&rec>.001){const vx=-y*x,vy=1-y*y,vz=-y*z,c=ux*vx+uy*vy+uz*vz,s=(uy*vz-uz*vy)*x+(uz*vx-ux*vz)*y+(ux*vy-uy*vx)*z;lleva.f=Math.atan2(s,c)*rec;}}};
      const rueda=(i0,f,E)=>{for(let i=i0;i>=0;i--){const g=f*ss(0,.85,1-D[i]/E),a=Math.max(0,i-1)*3,b=Math.min(NP-1,i+1)*3,j=i*3;let x=P[a]-P[b],y=P[a+1]-P[b+1],z=P[a+2]-P[b+2];const l=Math.hypot(x,y,z)||1;x/=l;y/=l;z/=l;const c=Math.cos(g),s=Math.sin(g),ux=U[j],uy=U[j+1],uz=U[j+2];U[j]=ux*c+(y*uz-z*uy)*s;U[j+1]=uy*c+(z*ux-x*uz)*s;U[j+2]=uz*c+(x*uy-y*ux)*s;}};
      if(io>=0){lleva.f=0;lleva(io,m);if(m>.001)rueda(io,lleva.f,Math.max(.2,E));if(w>0)for(let i=io;i>=0;i--)U[i*3+1]+=w/(1.001-w)*.6;}
      else if(A>a3){for(let i=NP-1;i>=0;i--)if(A-D[i]>=a3){lleva(i,0);break;}}
      return{bj,rim,aT};}};}
