// Revelado: enfoque de cámara, brillo de las luces, curva de película y grano. La escena llega en luz lineal con el desenfoque en el canal alfa.
import * as THREE from './three.module.min.js';
export const TONO=`vec3 peli(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
vec3 inver(vec3 y){y=clamp(y,0.,.985);vec3 a=2.51-2.43*y,b=.03-.59*y,c=-.14*y;return(-b+sqrt(b*b-4.*a*c))/(2.*a);}
vec3 deCss(vec3 c){return inver(pow(c,vec3(2.2)));}
`;
const VS=`varying vec2 q;void main(){q=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}`;
export function revelado(r){
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array([-1,-1,0,3,-1,0,-1,3,0]),3));const o=new THREE.Mesh(g),e=new THREE.Scene(),c=new THREE.Camera();o.frustumCulled=false;e.add(o);
  const M=(fragmentShader,u)=>new THREE.ShaderMaterial({vertexShader:VS,fragmentShader,uniforms:u,depthTest:false,depthWrite:false,toneMapped:false}),T=(w,h,x)=>new THREE.WebGLRenderTarget(w,h,{type:THREE.HalfFloatType,depthBuffer:false,...x});
  let A=null,B=null,C=null,W=0,H=0;
  const mB=M(`uniform sampler2D t;uniform vec2 p;varying vec2 q;void main(){vec4 a=texture2D(t,q+p*vec2(-.5,-.5)),b=texture2D(t,q+p*vec2(.5,-.5)),c=texture2D(t,q+p*vec2(-.5,.5)),d=texture2D(t,q+p*vec2(.5,.5));vec4 w=1./(1.+vec4(dot(a.rgb,vec3(.33)),dot(b.rgb,vec3(.33)),dot(c.rgb,vec3(.33)),dot(d.rgb,vec3(.33))));gl_FragColor=(a*w.x+b*w.y+c*w.z+d*w.w)/dot(w,vec4(1.));gl_FragColor.rgb=min(gl_FragColor.rgb,vec3(24.));}`,{t:{value:null},p:{value:new THREE.Vector2()}});
  // disco dorado: cada muestra solo mancha hasta donde llega su propio desenfoque
  const mC=M(`uniform sampler2D t;uniform vec2 p;uniform float R;varying vec2 q;void main(){vec4 c=texture2D(t,q);float c0=(c.a*2.-1.),s0=abs(c0)*R,tot=1.,ra=1.5,an=.7;vec3 s=c.rgb;float me=0.;
    for(int i=0;i<46;i++){if(ra>R)break;vec2 o=vec2(cos(an),sin(an))*ra;vec4 k=texture2D(t,q+o*p);float kc=k.a*2.-1.,ks=abs(kc)*R;if(kc>c0)ks=min(ks,s0*2.);float m=smoothstep(ra-.75,ra+.75,ks);s+=mix(s/tot,k.rgb,m);tot+=1.;me+=m;ra+=1.5/ra;an+=2.39996;}
    gl_FragColor=vec4(s/tot,clamp(max(me/14.,smoothstep(.4,1.6,s0)),0.,1.));}`,{t:{value:null},p:{value:new THREE.Vector2()},R:{value:12}});
  const mF=M(TONO+`uniform sampler2D t,b,h;uniform vec2 p;uniform float uD,uBr,uVi,uT,uGr;uniform vec2 uRes;varying vec2 q;float hh(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
    vec3 blo(float l){vec2 e=exp2(l)*p*2.;return(textureLod(h,q,l).rgb*2.+textureLod(h,q+vec2(e.x,0.),l).rgb+textureLod(h,q-vec2(e.x,0.),l).rgb+textureLod(h,q+vec2(0.,e.y),l).rgb+textureLod(h,q-vec2(0.,e.y),l).rgb)/6.;}
    void main(){vec4 s=texture2D(t,q);vec3 c=s.rgb;if(uD>.001){vec4 d=texture2D(b,q);c=mix(c,d.rgb,d.a*uD);}
      if(uBr>.001){vec3 l=max(blo(2.)-1.,0.)*.5+max(blo(3.)-.9,0.)*.8+max(blo(4.)-.8,0.)*.9+max(blo(5.)-.7,0.);c+=l*uBr;}
      float v=length((q-.5)*vec2(.9,1.));c*=1.-uVi*pow(v*1.32,2.4);
      c=pow(peli(c),vec3(1./2.2));c+=(hh(gl_FragCoord.xy+fract(uT)*91.)-.5)*uGr;gl_FragColor=vec4(c,1.);}`,{t:{value:null},b:{value:null},h:{value:null},p:{value:new THREE.Vector2()},uD:{value:1},uBr:{value:.1},uVi:{value:0},uT:{value:0},uGr:{value:.016},uRes:{value:new THREE.Vector2()}});
  const pasa=(m,d)=>{o.material=m;r.setRenderTarget(d);r.render(e,c);};
  return{u:mF.uniforms,radio:mC.uniforms.R,get escena(){return A;},pasa,M,
    mide(w,h){w=Math.max(2,w|0);h=Math.max(2,h|0);if(w===W&&h===H)return;W=w;H=h;for(const x of[A,B,C])x?.dispose();const hw=Math.ceil(w/2),hh=Math.ceil(h/2);
      A=new THREE.WebGLRenderTarget(w,h,{type:THREE.HalfFloatType,samples:4,depthBuffer:true,stencilBuffer:false});B=T(hw,hh,{generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter});C=T(hw,hh);
      mB.uniforms.p.value.set(1/w,1/h);mC.uniforms.p.value.set(1/hw,1/hh);mF.uniforms.p.value.set(1/hw,1/hh);mF.uniforms.uRes.value.set(w,h);},
    revela(){const d=mF.uniforms.uD.value>.001;mB.uniforms.t.value=A.texture;pasa(mB,B);if(d){mC.uniforms.t.value=B.texture;pasa(mC,C);}mF.uniforms.t.value=A.texture;mF.uniforms.b.value=C.texture;mF.uniforms.h.value=B.texture;pasa(mF,null);}};
}
