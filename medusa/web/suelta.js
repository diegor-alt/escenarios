// La serpiente suelta: nace en el pelo de Medusa y la cabeza va, sin prisa, detrás del ratón. El cuerpo sale del pelo según lo necesita.
import * as THREE from './three.module.min.js';
import {LH} from './serpiente.js';
const V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z),lim=(x,a,b)=>Math.min(b,Math.max(a,x));
export function suelta(D){
  // muelle amortiguado: llega sin rebotar; w manda en la prisa
  const mu=()=>({p:V(),v:V()}),tira=(m,x,w,dt)=>{const e=Math.exp(-w*dt),dx=m.p.x-x.x,dy=m.p.y-x.y,dz=m.p.z-x.z,ax=(m.v.x+w*dx)*dt,ay=(m.v.y+w*dy)*dt,az=(m.v.z+w*dz)*dt;m.v.set((m.v.x-w*ax)*e,(m.v.y-w*ay)*e,(m.v.z-w*az)*e);m.p.set(x.x+(dx+ax)*e,x.y+(dy+ay)*e,x.z+(dz+az)*e);};
  const H=mu(),B=mu(),C=mu(),N=mu(),lado={p:1,v:0},R=V(),A=V(),q=V(),mirar=V(0,0,1),o=V(),pts=[R,A,B.p,N.p,C.p,H.p],cv=new THREE.CatmullRomCurve3(pts,false,'centripetal'),n=190,X=Array.from({length:n+1},()=>V()),l=new Float32Array(n+1);const ac=new Float64Array(n+2),T1=new Float64Array(n+1),T2=new Float64Array(n*2+2);let ya=false,E=.01,tt=0,onda=1;
  return{cabeza:H.p,vel:H.v,mirar,get largo(){return E;},reinicia(){ya=false;},
    // raiz: punto del pelo; meta: dónde está el ratón en el plano de la cabeza; ojo: la cámara
    paso(dt,t,raiz,meta,ojo,vida,an=1){R.copy(raiz);tt=t;onda=vida*an;
      if(!ya){ya=true;H.p.copy(R);B.p.copy(R);C.p.copy(R);N.p.copy(R);N.v.set(0,0,0);H.v.set(0,0,0);B.v.set(0,0,0);C.v.set(0,0,0);lado.p=lado.s=meta.x>=R.x-.06?1:-1;if(!dt){H.p.copy(meta);}}
      if(meta.x-R.x>.05)lado.s=1;else if(meta.x-R.x<-.05)lado.s=-1;lado.p+=(lado.s-lado.p)*(1-Math.exp(-dt*1.1));const L=lado.p;
      q.copy(meta);q.x+=vida*(.012*Math.sin(t*.46)+.006*Math.sin(t*.97+1.));q.y+=vida*(.011*Math.sin(t*.38+2.)+.005*Math.sin(t*.83));q.z+=vida*.014*Math.sin(t*.31);
      const sal=lim(H.p.distanceTo(R)/.45,0,1);
      if(dt)tira(H,q,1.75,dt);
      o.copy(ojo).sub(H.p).normalize();mirar.set(o.x+lim(H.v.x*1.9,-.62,.62)+vida*.07*Math.sin(t*.43+.6),o.y+lim(H.v.y*1.6,-.42,.42)-.05+vida*.04*Math.sin(t*.57),o.z).normalize();
      const dx=H.p.x-R.x;A.set(R.x+L*(.075+(1-an)*.20)+dx*.14+vida*.010*Math.sin(t*.7),R.y+.110+.010*Math.sin(t*.52)*vida,R.z+.13);A.lerp(R,1-sal);
      // la curva grande: el cuerpo se abre por fuera de la cabeza y vuelve
      q.set(R.x+dx*.46+L*(.05*an+(1-an)*.38)+.016*Math.sin(t*.5)*vida,R.y*.42+H.p.y*.58+.050+.016*Math.sin(t*.41+1.)*vida,R.z*.52+H.p.z*.48);q.lerp(R,(1-sal)*.8);if(dt)tira(B,q,1.3,dt);else B.p.copy(q);
      q.set(H.p.x+L*(.190+.012*Math.sin(t*.44+2.)*vida)*an,H.p.y-.100+.012*Math.sin(t*.53)*vida,H.p.z-.20);q.lerp(R,(1-sal)*.7);if(dt)tira(N,q,1.6,dt);else N.p.copy(q);
      q.copy(H.p).addScaledVector(mirar,-.165);q.x+=L*.060*an;q.y+=.012;q.lerp(H.p,(1-sal)*.6);if(dt)tira(C,q,2.6,dt);else C.p.copy(q);
      },
    pon(P,U,NP){for(let i=0;i<=n;i++)cv.getPoint(1-i/n,X[i]);
      // sin codos: se redondea varias veces, y una onda lenta le recorre el lomo
      for(let v=0;v<4;v++){const r=13;for(let c=0;c<3;c++){let a=0;ac[0]=0;for(let i=0;i<=n;i++){a+=X[i].getComponent(c);ac[i+1]=a;}for(let i=1;i<n;i++){const k=Math.min(r,i,n-i);T1[i]=(ac[i+k+1]-ac[i-k])/(2*k+1);}for(let i=1;i<n;i++)X[i].setComponent(c,T1[i]);}}
      {const g=onda*Math.min(1,E/.6);if(g>.01)for(let i=1;i<n;i++){const f=i/n,k=Math.sin(f*Math.PI)*Math.min(1,Math.max(0,(f-.10)/.25)),dx=X[i+1].x-X[i-1].x,dy=X[i+1].y-X[i-1].y,m=Math.hypot(dx,dy)+1e-4,a=.026*g*k*Math.sin(f*E*15.-tt*.75)*Math.min(1,m/.004);T2[i*2]=-dy/m*a;T2[i*2+1]=dx/m*a;}for(let i=1;i<n;i++){X[i].x+=(g>.01?T2[i*2]:0);X[i].y+=(g>.01?T2[i*2+1]:0);}}
      l[0]=0;for(let i=1;i<=n;i++)l[i]=l[i-1]+X[i].distanceTo(X[i-1]);E=l[n];const tx=0,ty=-.12,tz=-1,tl=Math.hypot(tx,ty,tz)||1;
      let j=0;for(let i=0;i<NP;i++){const d=D[i],k=i*3;if(d>=E){const g=(d-E);P[k]=X[n].x+tx/tl*g;P[k+1]=X[n].y+ty/tl*g;P[k+2]=X[n].z+tz/tl*g;continue;}while(j<n-1&&l[j+1]<d)j++;const f=(d-l[j])/(l[j+1]-l[j]||1),a=X[j],b=X[j+1];P[k]=a.x+(b.x-a.x)*f;P[k+1]=a.y+(b.y-a.y)*f;P[k+2]=a.z+(b.z-a.z)*f;}
      let ux=0,uy=1,uz=0;for(let i=0;i<NP;i++){const a=Math.max(0,i-1)*3,b=Math.min(NP-1,i+1)*3;let x=P[a]-P[b],y=P[a+1]-P[b+1],z=P[a+2]-P[b+2];const m=Math.hypot(x,y,z)||1;x/=m;y/=m;z/=m;const d=ux*x+uy*y+uz*z;ux-=x*d;uy-=y*d;uz-=z*d;const w=Math.hypot(ux,uy,uz)||1;ux/=w;uy/=w;uz/=w;U[i*3]=ux;U[i*3+1]=uy;U[i*3+2]=uz;}}};
}
