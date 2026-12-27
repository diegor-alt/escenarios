// 1 · Una frase: de una línea escrita a una web viva
{const AM='#ff8a2a';const web=(id,c0,c1,c2,ac)=>tex(id,900,1240,x=>{let g=x.createLinearGradient(0,0,700,1240);g.addColorStop(0,c0);g.addColorStop(.55,c1);g.addColorStop(1,c2);x.fillStyle=g;x.fillRect(0,0,900,1240);
dChispa(x,86,92,34,'#fff');tx(x,'Obras',430,104,INT(32,500),'#ffffffd8',-.5);tx(x,'Estudio',560,104,INT(32,500),'#ffffffd8',-.5);tx(x,'Precio',716,104,INT(32,500),'#ffffffd8',-.5);
tx(x,'Diseño',56,500,INT(168,600),'#fff',-9);tx(x,'que se mueve',56,645,INT(122,600),'#fff',-6);tx(x,'Webs, vídeo y marca para',62,744,INT(40,400),'#ffffffc8',-.8);tx(x,'negocios que quieren verse.',62,798,INT(40,400),'#ffffffc8',-.8);
rr(x,60,880,330,104,30,'#fff');tx(x,'Ver precios',116,945,INT(40,600),'#1a120c',-1);rr(x,418,880,250,104,30);x.strokeStyle='#ffffff90';x.lineWidth=2.5;x.stroke();tx(x,'Obras',482,945,INT(40,500),'#fff',-1);
for(let i=0;i<3;i++){rr(x,60+i*268,1050,244,150,26,'#ffffff1c');x.strokeStyle='#ffffff38';x.lineWidth=2;x.stroke()}},1.2);
const COD=cod(`
import { luz } from 'estudio'
const web = await crea('estudio')
web.color = 'ámbar'
web.titulo = 'Diseño que se mueve'
for (const obra of obras) {
  web.muestra(obra)
}
if (web.lista) {
  web.anima({ ritmo: 128 })
  return web.abre()
}
export const precio = 'claro'
function brilla(luz) {
  return luz * 2
}
const menu = ['Obras','Estudio','Precio']
await web.publica()
`);
const COD2=[...COD,...COD,...COD,...COD];let esp;
pelicula({bpm:128,c:'#ffb04a',post:{bloom:.24,ana:.35,anc:[1,.62,.25]},
antes:async()=>{esp=nube(5200,i=>{const r=260+1500*Math.sqrt(rnd(i+.2)),a=rnd(i+.6)*2*PI;return[Math.cos(a)*r,Math.sin(a)*r,(rnd(i+3)-.5)*1500]},FO.chispa(330),2)},
rev:(b)=>({fl:destello(b,[4,16],.55,5)}),
gol:[8,15.5,24.3],
E:[
{d:4,v:(b,u)=>{fondo('seda',b*.55,{pal:'ambar',A:[-.62,.92,1.25*ss(b/1.2)+.25,1.5],Q:[0,.05,1.3,0]});const g=golpeC(b,[2.6]);camara({z:0,zoom:1+.10*b+.8*ei(R(3.2,4,b)),rz:.05*Math.sin(b*.7),...g});
particulas(esp,{t:b*.5,dt:.02,m:ss(R(.1,2.7,b))*1.02,giro:6.5,vuelo:260,caos:.7,tam:3.6,a:1.15,dof:.7,c0:[1,.5,.12],c1:[1,.92,.7],lar:1.6});
const f=R(2.45,3.3,b);if(f>0)chispa({s:330*(1+.05*Math.sin(b*4)),g:f,rz:.0,c:[1.5,1.15,.85],a:ss(f*2)});polvo(b*.5)}},
{d:4,tr:{t:'liquido',d:1.1,s:3,dir:[.4,.7],c:'#ffc04a'},v:(b,u)=>{fondo('seda',2.2+b*.5,{pal:'ambar',A:[-.62+.05*b,.80-.03*b,1.15,1.35],Q:[0,-.02,1.3,0]});camara({zoom:1+.035*b+1.6*ei(R(3.3,4,b)),ry:.20*Math.sin(b*.6-.6),rx:.08*Math.cos(b*.5)});polvo(b);
const L=[['Crear','brush'],['Escribir','pen'],['Programar','code'],['Vivir','cup'],['Aprender','cap']];const cu=b>1.2;const ap=(i)=>mu(R(.25+i*.13,1.15+i*.13,b),5);L.forEach(([s,ic],i)=>{const e=ap(i),y=(i-2)*176,h=i==2?ss(R(1.9,2.2,b)):0,p=Math.sin(PI*R(2.55,2.95,b))*(i==2?1:0),sale=i==2?0:ei(R(2.8,3.5,b));ficha({s,ic,px:66,w:640,x:(i%2?1:-1)*900*(1-e)+(i%2?1:-1)*900*sale,y,z:200*(1-e)+120*h,rz:(i%2?-.25:.25)*(1-e),e:1+.10*h-.07*p,a:ss(e*2),halo:.55+1.5*h+2*Math.exp(-Math.max(0,b-2.7)*4)*(b>2.7&&i==2?1:0),c:i==2?'#ffd08a':'#ff9e7a',c0:[.06+.8*h,.03+.32*h,.02,.40+.25*h],brillo:mix(-1,1,R(1+i*.1,2+i*.1,b))})});
if(cu){const q=io(R(1.2,2.2,b));cursor({x:mix(560,150,q),y:mix(980,30,q)-120*Math.sin(PI*q),z:200,s:1.25,p:Math.sin(PI*R(2.5,2.9,b)),rz:-.25*(1-q)})}onda({x:150,y:30,z:190,q:R(2.7,3.6,b),r:520,c:'#ffd9a0'})}},
{d:4.5,tr:{t:'zoom',d:.9},v:(b,u)=>{fondo('foco',b*.6+2,{pal:'ambar',A:[0,0,1,0],Q:[0,0,1]});const n=R(.5,2.9,b)*33,k=io(R(2.6,3.4,b)),s1=ei(R(3.75,4.5,b));camara({x:mix(-250+300*R(.3,2.8,b),0,k),y:mix(-60,0,k)+900*s1,zoom:mix(1.75,1.02,k),rz:mix(-.05,0,k),ry:mix(.25,-.12,k),rx:mix(-.12,.06,k)+.2*s1});polvo(b*.7,{a:.7});
cajaClaude({w:960,h:390,px:66,lin:['Hazme una web para','mi estudio de diseño'],n:n*38/33+(b>2.9?9:0),t:b,pul:R(3.45,4.4,b),y:-40,luz:-2.2+b*.9,acento:'#ff7a1f',halo:.7+1.5*Math.exp(-Math.max(0,b-3.5)*3)*(b>3.5?1:0),brillo:mix(-1,1,R(3.45,4.3,b))})}},
{d:3.5,tr:{t:'latigo',d:.55,dir:[0,-1]},v:(b,u)=>{fondo('foco',b*.6+5,{pal:'ambar',A:[0,0,1.05,0],Q:[-.2,.3,2]});const e=R(0,3.5,b);camara({ry:-.50+.40*e,rx:.20,rz:.07-.04*e,zoom:1.05+.5*ei(R(2.8,3.5,b))});polvo(b);
for(let k=0;k<3;k++)codigo(COD2,{x:-[1500,900,500][k]+[0,140,0][k],y:-[1900,1300,830][k],z:[-1500,-650,60][k],px:[58,54,56][k],u:7+b*[17,13,11][k],scroll:Math.max(0,b*[9,7,5.2][k]-[3,2,1][k]),blur:[13,5,0][k],a:[.45,.65,1][k],br:[1.2,1.3,1.6][k],zi:5})}},
{d:4.5,tr:{t:'cristal',d:1.1,s:2,c:'#ffb04a'},v:(b,u)=>{fondo('foco',b*.5+7,{pal:'ambar',A:[0,0,1.1,0],Q:[.1,-.1,3]});const e=mu(R(0,1.6,b),4),z=ei(R(3.8,4.5,b));camara({zoom:1.0+.05*b+1.1*z,y:260*z});polvo(b);
tarjeta({tex:web('wA','#ff8a1e','#8a3a06','#e0a012'),w:900,h:1240,x:0,y:0,z:-700*(1-e),ry:mix(1.5,-.28,e)+.16*Math.sin(b*.9),rx:mix(.5,.07,e)+.05*Math.cos(b*.8),c:'#ffc46a',halo:.9,brillo:mix(-1,1.2,R(1.2,2.6,b)),bw:2.4,r:60,luz:-2+b})}},
{d:3.5,tr:{t:'latigo',d:.6,dir:[0,1]},v:(b,u)=>{const bl=0;fondo('foco',b*.5+9,{pal:'ambar',A:[0,0,1,0],Q:[0,.2,3]});const e=ex(R(0,.9,b));camara({y:200*(1-e),zoom:1.1+.05*b+2.2*ei(R(2.7,3.5,b)),ry:.18-.06*b,rx:-.05});polvo(b);
tarjeta({tex:web('wA'),w:900,h:1240,y:-840,z:-60,c:'#ffc46a',halo:.7,bw:2.4,r:60});cajaClaude({w:960,h:320,px:72,lin:['Ahora en azul'],n:R(.45,1.7,b)*14,t:b,pul:R(2.2,3.2,b),y:60,acento:b>2.25?'#3d74ff':'#ff7a1f',halo:.8+1.6*Math.exp(-Math.max(0,b-2.25)*3)*(b>2.25?1:0),luz:-2+b,brillo:mix(-1,1,R(2.2,3,b))})}},
{d:4,tr:{t:'portal',d:1,c:'#5a9bff'},v:(b,u)=>{fondo('seda',b*.6+4,{pal:'azul',A:[.7,.85,1.25,1.7],Q:[0,0,2.3,0]});const e=ex(R(-.3,1.2,b));camara({ry:.34*Math.sin(b*.7-.4),rx:.10*Math.cos(b*.9),zoom:.86+.05*b+1.5*ei(R(3.2,4,b)),rz:.03*Math.sin(b)});polvo(b,{c0:[.3,.5,1],c1:[.8,.9,1]});
[[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([x,y],i)=>{const q=mu(R(.5+i*.12,1.7+i*.12,b),5);tarjeta({id:'mini'+i,w:430,h:300,k:1.4,dib:g=>{rr(g,0,0,430,300,40,['#0a1f8a','#1546ff','#0b2bb8','#08124f'][i]);if(i==0){tx(g,'Visitas',34,62,INT(30,500),'#cfe0ff',-.5);tx(g,'8.214',34,140,INT(84,600),'#fff',-4);g.strokeStyle='#9fd4ff';g.lineWidth=7;g.lineCap='round';g.beginPath();for(let k=0;k<12;k++)g.lineTo(34+k*33,255-k*5-28*Math.sin(k*1.3));g.stroke()}else if(i==1){tx(g,'Reservar',215,170,INT(58,600),'#fff',-2,'center')}else if(i==2){dChispa(g,215,150,92,'#fff')}else{for(let k=0;k<5;k++)rr(g,34,48+k*44,[360,290,330,180,250][k],20,10,k==3?'#5aa0ff':'#ffffff38')}},x:x*mix(120,415,q),y:y*mix(200,800,q),z:mix(-900,260,q),a:ss(q*2),ry:-x*.35,rx:y*.2,rz:x*y*.06,c:'#8fc0ff',halo:.6,blur:0,r:40})});
tarjeta({tex:web('wB','#0b1fd0','#050b55','#0d7be0'),w:900,h:1240,z:-120,s:.94+.06*e,ry:-.10*Math.sin(b),c:'#9cc4ff',halo:1.1,brillo:mix(-1,1.2,R(.6,1.9,b)),bw:2.4,r:60,luz:-2+b})}},
{d:7,tr:{t:'chispa',d:1.2,c:'#ffb27a'},v:(b,u)=>{fondo('seda',b*.35+1,{pal:'ambar',A:[-.62,.95,.62+.35*Math.exp(-b),1.25],Q:[0,.08,1.3,0]});camara({zoom:1+.02*b,...golpeC(b,[.5],.012)});polvo(b);rafaga(b-.3,{y:-60});cierre(b-.2,{lema:['Una frase.','*Una web.'],lp:92})}}
]})}
