// 22 · Un millón, mil millones, un billón (en segundos)
{const CR=[1.3,1.22,1.1],CI=[.45,1.15,1.5],RS=[1.6,.42,.72],AM=[1.6,1.02,.22];const PC=['#021a3a','#1f8bff','#d8f4ff'],PR=['#3a0626','#ff3d7a','#ffd9e4'],PA=['#4a1a00','#ff9a1f','#fff0c0'];
const nf=n=>String(Math.floor(n)).replace(/\B(?=(\d{3})+$)/g,'.');
// número con cifras de ancho fijo
const num=(s,o)=>{const px=o.px,w=px*.47,T=[...s].map(c=>c=='.'?w*.55:w),W_=T.reduce((a,b)=>a+b,0);let x=(o.x||0)-W_/2;[...s].forEach((c,i)=>{texto({s:c,f:ANT(px),x:x+T[i]/2,y:o.y,z:o.z||0,c:o.c,a:o.a??1});x+=T[i]})};
let pol;
const cifra=(b,A,B,c,o={})=>{texto({s:A,f:INT(cabe(A,p=>INT(p,600),820,112),600),ls:-4,y:-560,c:CR},LET.foco(b,.05,.03,.5));const q=ex(R(.9,1.5,b));gran(B,{an:o.an||900,max:o.max||520,y:o.y??-20,dy:0,c,s_:1+.03*b},LET.golpe(b,.95,.05,.5,2.2));if(o.d)texto({s:o.d,f:INT(66,500),ls:-2,y:o.dy_??400,c:CR},LET.foco(b,1.7,.025,.6))};
pelicula({bpm:112,c:'#7fd0ff',son:{en:[1,1.6,1.9,2.3,2.5,1.5],cue:[[2.4,'subida',.4],[4,'boom',.6],[17,'subida',.5],[20,'boom',.8]]},post:{bloom:.24,ana:.4,anc:[.5,.8,1],ca:.007,vi:.5},antes:async()=>{pol=nube(5200,FO.caja(1500,2300,2600),FO.galaxia(760,3),71)},rev:b=>({fl:destello(b,[4.95,8.95,12.95,20.1],.35,5),fc:[1,.97,.92]}),gol:[4.95,8.95,12.95],
E:[
{d:4,v:b=>{fondo('matriz',b*1.4,{pal:PC,A:[1,17,.55,9],Q:[0,.05,0,0]});camara({zoom:1+.03*b,...golpeC(b,[0],.02)});const n=b<2.2?1+Math.floor(b*4):Math.floor(9+Math.pow(R(2.2,4,b),4)*999991);panel({w:1000,h:470,r:60,y:-20,vidrio:1,c0:[.0,.02,.06,.75],c1:[0,.04,.1,.6],borde:[...CI,1],halo:.5});for(let i=0;i<9;i++)apunta('tecla',ESC+i/4);num(nf(n),{px:n>9999?290:n>99?340:400,y:-20+50,c:CR,z:8});gran('Cuenta hasta',{F:p=>INT(p,600),an:880,max:150,dy:0,y:-600,ls:-6,c:CR},LET.sube(b,-.6,.02,.5));gran('un millón.',{F:p=>INT(p,600),an:880,max:170,dy:0,y:-430,ls:-6,c:CI},LET.sube(b,.1,.03,.6));texto({s:'Un número por segundo.',f:INT(66,500),ls:-2,y:420,c:CR},LET.foco(b,1.3,.02,.6))}},
{d:4,tr:{t:'cristal',d:.8,s:2,c:'#7fd0ff'},v:b=>{fondo('tunel',b*1.1,{pal:PC,A:[.8,.5,.55,.8]});camara({zoom:1+.02*b,...golpeC(b,[.95],.03)});cifra(b,'Un millón','11 días',CI,{d:'y medio. Sin dormir.'})}},
{d:4,tr:{t:'zoom',d:.8,c:'#ff7aa8'},v:b=>{fondo('seda',b*.6+3,{pal:PR,A:[.4,.9,.75,1.5],Q:[0,0,3,0]});panel({w:1300,h:2100,r:0,c0:[.02,0,.01,.45],c1:[.02,0,.01,.45]});camara({zoom:1+.02*b,...golpeC(b,[.95],.04)});cifra(b,'Mil millones','31 años',RS,{d:'Media vida contando.'})}},
{d:4.4,tr:{t:'remolino',d:1,c:'#ffb04a'},v:b=>{fondo('espacio',b*.6,{pal:PA,A:[.10,.8,.8,0],Q:[3,1,0,0]});camara({rx:-.75,rz:b*.05,zoom:.9+.05*b});particulas(pol,{t:b,dt:.02,m:ss(R(-.2,1.8,b)),rotb:0,giro:2,amp:16,tam:3.4,a:.8,dof:.7,c0:[1.4,.55,.1],c1:[1.5,1.2,.8]});camara({zoom:1+.02*b,...golpeC(b,[.95],.05)});cifra(b,'Un billón','31.000',AM,{an:960,y:-40,d:'años. Había mamuts.'})}},
{d:7,tr:{t:'hex',d:.9,c:'#ffd27a'},v:b=>{fondo('foco',b*.8,{pal:PC,Q:[0,0,2,0]});
// un cuadrado de lado 24 = un millón; 759 = mil millones; 24.000 = un billón
const z2=ex(R(3.9,5.6,b));camara({zoom:1});const g=(1);const P=(l,c,t,k)=>{const q=mu(R(t,t+.6,b),5);if(q<=0)return;panel({w:l*q*k,h:l*q*k,r:Math.min(20,4*k),c0:[...c,1],c1:[...c.map(v=>v*.75),1],borde:[...c.map(v=>v*1.3),1],halo:.8,y:40})};
const k=1;if(b>3.9){const l=mix(0,24000,Math.pow(R(3.9,5.2,b),3));panel({w:l,h:l,r:0,c0:[1.05,.55,.06,1],c1:[1.2,.68,.12,1],y:40})}
if(b<4.9){P(759,[.85,.10,.32],2,k)}P(24,[.5,1.3,1.6],.3,k);
if(b<1.95){texto({s:'Esto es un millón.',f:INT(100,600),ls:-4,y:-560,c:CR},LET.foco(b,.25,.025,.5));onda({q:R(.35,1.3,b),r:300,y:40,c:'#7fd0ff'})}
else if(b<3.9)texto({s:'Esto, mil millones.',f:INT(100,600),ls:-4,y:-560,c:CR},LET.foco(b,2,.025,.5));
else if(b>4.7){const D=[.10,.04,0];gran('Un billón',{F:p=>INT(p,700),an:900,max:240,dy:0,y:-60,ls:-10,c:D},LET.golpe(b,4.75,.03,.4,1.2));gran('no cabe.',{F:p=>INT(p,700),an:900,max:240,dy:0,y:180,ls:-10,c:D},LET.golpe(b,5.35,.03,.4,1.2))}apunta('golpeC',ESC+.3,.02);apunta('golpeC',ESC+2,.03);apunta('golpeC',ESC+4.9,.05)}},
{d:5,tr:{t:'liquido',d:.9,s:5,c:'#7fd0ff'},v:b=>{fondo('seda',b*.4+7,{pal:PC,A:[.55,.95,.7,1.3],Q:[0,.1,5.2,0]});camara({zoom:1+.012*b});polvo(b,{c0:[.3,.8,1.4],c1:[.8,1.2,1.5]});rafaga(b-.1,{y:-200,c:'#7fd0ff'});texto({s:'Con 25 años has vivido',f:INT(70,500),ls:-2.5,y:-600,c:CR},LET.foco(b,.3,.02,.5));gran('788',{an:720,max:470,y:-260,dy:0,c:CI},LET.golpe(b,.9,.08,.5,2));texto({s:'millones de segundos.',f:INT(76,600),ls:-3,y:130,c:CR},LET.foco(b,1.5,.02,.5));gran('¿Cuántos llevas tú?',{F:p=>INT(p,600),an:900,max:120,dy:0,y:420,ls:-5,c:AM},LET.sube(b,2.4,.025,.6))}}
]})}
