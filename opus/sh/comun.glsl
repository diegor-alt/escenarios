#version 450
out vec4 o; uniform vec2 R; uniform vec2 J; uniform float T; uniform vec3 ro; uniform mat3 cam; uniform float foc; uniform vec4 tr[28]; uniform vec4 cur; uniform float sem; uniform sampler2D tn; uniform float P0,P1,P2,P3;
#define PI 3.14159265
float h1(float n){return fract(sin(n)*43758.5453);} 
float h2(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
vec3 h32(vec2 p){vec3 q=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));q+=dot(q,q.yxz+33.33);return fract((q.xxy+q.yzz)*q.zyx);}
float n2(vec2 x){return textureLod(tn,(x+.5)/256.,0.).x;}
float n2s(vec2 x){vec2 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return textureLod(tn,(i+f+.5)/256.,0.).x;}
float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);vec2 u=i.xy+vec2(37.,239.)*i.z+f.xy;vec2 g=textureLod(tn,(u+.5)/256.,0.).yx;return mix(g.x,g.y,f.z);}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
const mat2 m2=mat2(1.6,1.2,-1.2,1.6);
float fb2(vec2 p,int n){float a=.5,s=0.;for(int i=0;i<n;i++){s+=a*n2s(p);p=m2*p;a*=.5;}return s;}
float fb3(vec3 p,int n){float a=.5,s=0.;for(int i=0;i<n;i++){s+=a*n3(p);p=p*2.03+vec3(1.7,9.2,3.1);a*=.5;}return s;}
float sst(float a,float b,float x){return smoothstep(a,b,x);}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
vec3 celda(vec2 p){vec2 i=floor(p),f=fract(p);float a=9.,b=9.;float id=0.;for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec2 g=vec2(x,y);vec3 k=h32(i+g);float d=length(g+k.xy-f);if(d<a){b=a;a=d;id=k.z;}else b=min(b,d);}return vec3(b-a,a,id);}
// estela del cursor: distancia del rayo a cada tramo, tapada por lo que haya delante
vec3 estela(vec3 r0,vec3 rd,float tm,float gr){vec3 c=vec3(0);
 for(int i=0;i<27;i++){vec3 a=tr[i].xyz,b=tr[i+1].xyz;if(tr[i+1].w<=0.)break;vec3 u=b-a,w=r0-a;float A=dot(u,u)+1e-6,B=dot(u,rd),D=dot(u,w),E=dot(rd,w),d=A-B*B;float s=clamp((D-B*E)/max(d,1e-5),0.,1.);vec3 q=a+u*s;float t=max(dot(q-r0,rd),.01);if(t>tm+.5)continue;float l=length(r0+rd*t-q);float k=mix(tr[i].w,tr[i+1].w,s);float g=gr*k;c+=k*k*(vec3(1.,.72,.34)*2.6*exp(-l*l/(g*g*.045))+vec3(1.,.36,.08)*.30*exp(-l/(g*1.3)))*.55;}
 return c;}
vec3 luzcur(vec3 r0,vec3 rd,float tm,float sz){vec3 q=cur.xyz-r0;float t=dot(q,rd);if(t<0.||t>tm+sz*2.)return vec3(0);vec3 d=r0+rd*t-cur.xyz;vec3 ld=transpose(cam)*d;vec2 e=abs(ld.xy)-vec2(.30,.62)*sz;float b=length(max(e,0.))+min(max(e.x,e.y),0.);float px=1.5*t/R.y;return cur.w*(vec3(1.9,1.25,.55)*2.4*(1.-sst(-px,px+sz*.05,b))+vec3(1.,.40,.10)*1.15*exp(-max(b,0.)/(sz*.55))+vec3(1.,.3,.06)*.35*exp(-max(b,0.)/(sz*2.6)));}
vec3 rayo(vec2 f){vec2 p=(2.*(f+J)-R)/R.x;return normalize(cam*vec3(p,foc));}
