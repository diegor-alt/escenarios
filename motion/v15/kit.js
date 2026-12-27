// Piezas comunes: destello, letras animadas, caja de Claude, código, tarjetas, cursor, cierre.
const INT=(p,w=500)=>`${w} ${p}px Int`,SER=(p,w=500)=>`${w} ${p}px Ser`,MONO=p=>`${p}px Mono`,ANT=p=>`${p}px Anton`,UNB=p=>`${p}px Unb`,SYN=p=>`${p}px Syne`,RAJ=(p,w=500)=>`${w} ${p}px Raj`,ARC=p=>`${p}px Archi`,SPG=p=>`${p}px Spg`,ISI=p=>`italic ${p}px Isi`;
const BAR='#e2602f',CREMA=C('#fbefe2'),TIN=C('#1d1a17');
const ICO={code:'M8 6 2.5 12 8 18M16 6l5.5 6-5.5 6M13.5 4l-3 16',pen:'M4 20l1-4.5L16.5 4 20 7.5 8.5 19 4 20z',cap:'M2 9l10-5 10 5-10 5L2 9zM6 11.5V17c3 2.5 9 2.5 12 0v-5.500M22 9v6',cup:'M4 9h13v6a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5V9zM17 10h2a2.5 2.5 0 0 1 0 6h-2M8 3v3M12 3v3',brush:'M20 4 10 14M9 13c-3 0-4 2-4 4s-1 3-2.5 3c5 1.5 9 0 9-4',up:'M12 20V5M5.5 11 12 4.5 18.5 11',mas:'M12 4v16M4 12h16',che:'M5 13l4.5 4.5L19 7',fl:'M6 9l6 6 6-6',mic:'M12 3a3 3 0 0 1 3 3v5a3 3 0 0 1-6 0V6a3 3 0 0 1 3-3zM5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21',
onda:'M3 10v4M7 7v10M11 4v16M15 8v8M19 10v4',mail:'M3 6h18v12H3zM3 7l9 7 9-7',cal:'M4 6h16v14H4zM4 10h16M8 3v4M16 3v4',doc:'M6 3h8l4 4v14H6zM14 3v4h4M9 12h6M9 16h6',chat:'M4 5h16v11H10l-5 4v-4H4z',graf:'M4 20V4M4 20h16M8 16v-5M12 16V7M16 16v-8',bolsa:'M5 8h14l-1 12H6zM9 8V6a3 3 0 0 1 6 0v2',mus:'M9 18V6l10-2v12M9 18a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0zM19 16a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0z',lupa:'M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM16 16l5 5',casa:'M3 11 12 4l9 7M6 9.5V20h12V9.5',luna:'M20 14a8 8 0 1 1-9-10 6.5 6.5 0 0 0 9 10z',sol:'M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2',play:'M8 5l11 7-11 7z',git:'M6 4v16M6 14c0-5 12-1 12-8M6 4a2 2 0 1 0 .1 0M18 4a2 2 0 1 0 .1 0M6 20a2 2 0 1 0 .1 0',ojo:'M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6z',tel:'M7 2h10v20H7zM11 19h2',avion:'M3 12 21 4l-6 17-3.5-7z',tabla:'M3 5h18v14H3zM3 10h18M3 14.500h18M9 5v14M15 5v14',rayo:'M13 2 5 14h6l-1 8 9-13h-6z',mund:'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM3 12h18M12 3c3 3 3.500 6 3.500 9S15 18 12 21c-3-3-3.500-6-3.500-9S9 6 12 3z',caja:'M12 3 3.500 7.500v9L12 21l8.500-4.500v-9zM3.500 7.500 12 12l8.500-4.500M12 12v9',cora:'M12 20S3 14.500 3 8.500A4.500 4.500 0 0 1 12 7a4.500 4.500 0 0 1 9 1.500C21 14.500 12 20 12 20z'};
function dIcon(x,k,X,Y,s,c='#fff',w=1.8,fill){x.save();x.translate(X,Y);x.scale(s/24,s/24);x.lineWidth=w;x.lineCap=x.lineJoin='round';const p=new Path2D(ICO[k]);if(fill){x.fillStyle=c;x.fill(p)}else{x.strokeStyle=c;x.stroke(p)}x.restore()}
const icono=(k,s=96,w=1.8)=>tex('ic'+k+s+w,s,s,x=>dIcon(x,k,0,0,s,'#fff',w));
const rr=(x,X,Y,w,h,r,c)=>{x.beginPath();x.roundRect(X,Y,w,h,r);if(c){x.fillStyle=c;x.fill()}};
const tx=(x,s,X,Y,f,c,ls=0,al='left')=>{x.font=f;x.letterSpacing=ls+'px';x.textAlign=al;if(c)x.fillStyle=c;x.fillText(s,X,Y);x.textAlign='left';x.letterSpacing='0px'};
// ── destello ──
function dChispa(x,cx,cy,r,c){x.save();x.translate(cx,cy);x.fillStyle=c;for(let i=0;i<12;i++){x.save();x.rotate(i*PI/6);const l=r*(.86+.14*Math.sin((i>5?i-12:i)*2.6+1));x.beginPath();x.moveTo(0,-r*.045);x.lineTo(l-r*.05,-r*.075);x.quadraticCurveTo(l+r*.03,0,l-r*.05,r*.075);x.lineTo(0,r*.045);x.fill();x.restore()}x.beginPath();x.arc(0,0,r*.17,0,7);x.fill();x.restore()}
// g: 0..1 crecimiento de los rayos; s: radio
function chispa(o){const T=tex('rayo',420,80,x=>{x.fillStyle='#fff';x.beginPath();x.moveTo(6,26);x.lineTo(380,10);x.quadraticCurveTo(438,40,380,70);x.lineTo(6,54);x.fill()},1),N=tex('nuc',160,160,x=>{x.fillStyle='#fff';x.beginPath();x.arc(80,80,72,0,7);x.fill()});const g=o.g??1,c=o.c||CREMA;grupo({x:o.x||0,y:o.y||0,z:o.z||0,rx:o.rx,ry:o.ry,rz:o.rz,s:(o.s||150)/400},()=>{for(let i=0;i<12;i++){const q=mu(cl(g*1.7-i*.055),7);if(q<=.01)continue;const l=.86+.14*Math.sin((i>5?i-12:i)*2.6+1),a=i*PI/6+(1-q)*.9,L=400*l*q;imagen({tex:T,w:L,h:62*(o.gr||1),x:Math.cos(a)*L*.5,y:Math.sin(a)*L*.5,rz:a,tin:c,a:(o.a??1)*cl(g*4),blur:o.blur,add:o.add})}imagen({tex:N,w:136*Math.min(1,g*2),h:136*Math.min(1,g*2),tin:c,a:o.a??1,blur:o.blur,add:o.add})})}
// ── entradas y salidas de letras: devuelven función por letra ──
const LET={
foco:(b,t0,p=.07,d=1)=>(i)=>{const q=R(t0+i*p,t0+i*p+d,b),e=ex(q);return{a:ss(q*2.2),x:70*(1-e),blur:26*(1-e),s:1+.18*(1-e)}},
sube:(b,t0,p=.06,d=.9,h=150)=>(i)=>{const q=R(t0+i*p,t0+i*p+d,b),e=mu(q,5);return{a:ss(q*3),y:h*(1-e),rx:-1.3*(1-e),blur:8*(1-ex(q))}},
curva:(b,t0,p=.075,d=1.1)=>(i)=>{const q=R(t0+i*p,t0+i*p+d,b),e=ex(q),u=1-e;return{a:ss(q*3),x:-150*u+60*Math.sin(u*3),y:260*u*u+120*u,rz:1.1*u,blur:7*u}},
golpe:(b,t0,p=.05,d=.7,k=3)=>(i)=>{const q=R(t0+i*p,t0+i*p+d,b),e=ex(q);return{a:ss(q*4),s:1+k*(1-e),blur:30*(1-e),rz:(i%2?1:-1)*.12*(1-e)}},
gira:(b,t0,p=.06,d=1)=>(i)=>{const q=R(t0+i*p,t0+i*p+d,b),e=mu(q,5);return{a:ss(q*4),ry:-2.2*(1-e),z:500*(1-e),x:-90*(1-e),blur:10*(1-ex(q))}},
cae:(b,t0,p=.05,d=.9)=>(i)=>{const q=R(t0+i*p,t0+i*p+d,b),e=mu(q,6);return{a:ss(q*5),y:-420*(1-e),sy:1+1.2*(1-ex(q)),blur:14*(1-ex(q))}},
tecla:(b,t0,p=.1,ca=[1,.45,.15],c=[1,1,1])=>(i)=>{const q=b-(t0+i*p);if(q<0)return null;const e=ss(q/(p*3.2));return{a:cl(q/.05),c:ca.map((v,j)=>mix(v*1.25,c[j],e)),y:-6*(1-ss(q/.12))}}};
const sal=(f,b,t1,o={})=>(i,n,l,A)=>{const g=f(i,n,l,A);if(!g)return g;const q=ei(R(t1+i*(o.p||0),t1+i*(o.p||0)+(o.d||.5),b));if(q<=0)return g;return{...g,a:(g.a??1)*(1-q),s:(g.s??1)*(1+(o.s??0)*q),x:(g.x||0)+(o.x||0)*q,y:(g.y||0)+(o.y||0)*q,z:(g.z||0)+(o.z||0)*q,blur:(g.blur||0)+(o.blur??18)*q,rx:(g.rx||0)+(o.rx||0)*q}};
// ajusta el cuerpo de letra al ancho
const cabe=(s,F,w,max=400,ls=0)=>{const a=ancho(s,F(200),ls);return Math.min(max,200*w/a)};
// ── caja de Claude ──
// n: letras escritas (decimal); lin: líneas; pul: 0..1 pulsación
function cajaClaude(o){const w=o.w||900,h=o.h||330,c=C(o.acento||BAR),bo=o.borde||[...c,1.1],claro=o.claro,ti=claro?TIN:[1,1,1],gr=claro?C('#7d746b'):C('#cfc6be');grupo({x:o.x,y:o.y,z:o.z,rx:o.rx,ry:o.ry,rz:o.rz,s:o.s??1},()=>{
panel({w,h,r:o.r??64,vidrio:claro?0:(o.vidrio??1),c0:claro?[.985,.96,.92,1]:(o.c0||[.02,.014,.012,.72]),c1:claro?[.95,.92,.87,1]:(o.c1||[.05,.03,.025,.55]),borde:bo,halo:o.halo??.55,sombra:o.sombra??.6,luz:o.luz,brillo:o.brillo,bw:1.8,a:o.a??1});
const px=o.px||58;let k=0;(o.lin||[]).forEach((s,j)=>{const m=k;texto({s,f:INT(px,500),ls:-px*.022,al:'i',x:-w/2+54,y:-h/2+54+px*.42+j*px*1.24,z:2,a:o.a??1},i=>{const q=(o.n??999)-(m+i);if(q<=0)return null;const e=ss(q/3.2);return{c:c.map((v,z)=>mix(v*1.35,ti[z],e)),a:cl(q*1.5),y:-7*(1-ss(q/1.2))}});k+=s.length});
// cursor de escritura
if(o.n!==undefined&&o.lin){let q=Math.max(0,Math.floor(o.n)),j=0;while(j<o.lin.length-1&&q>o.lin[j].length){q-=o.lin[j].length;j++}const A=atlas(o.lin[j],INT(px,500),-px*.022);q=Math.min(q,A.L.length);const X=q>0?A.L[q-1].x+A.L[q-1].w:0;if(!(o.pul>0)&&(o.n%1!==0||Math.sin((o.t||0)*7)>-.2))panel({w:4,h:px*1.06,r:2,c0:[...c.map(v=>v*1.5),1],x:-w/2+54+X+7,y:-h/2+54+px*.42+j*px*1.24,z:3,a:o.a??1})}
const yb=h/2-66;imagen({tex:icono('mas',96,1.5),w:52,h:52,x:-w/2+78,y:yb,tin:gr,z:2,a:o.a??1});
const M=o.modelo||'Opus 5.6';texto({s:M,f:INT(34,400),ls:-.5,al:'d',x:w/2-270,y:yb-2,z:2,c:gr,a:o.a??1});imagen({tex:icono('fl',96,1.8),w:26,h:26,x:w/2-244,y:yb+2,tin:gr,z:2,a:o.a??1});imagen({tex:icono('mic',96,1.7),w:44,h:44,x:w/2-184,y:yb,tin:gr,z:2,a:o.a??1});
const p=o.pul||0,e=1-.20*Math.sin(PI*cl(p*2));panel({w:88*e,h:88*e,r:28*e,c0:[...c.map(v=>v*(1+.9*Math.exp(-p*5)*(p>0?1:0))),1],x:w/2-84,y:yb,z:3,halo:p>0?1.6*Math.exp(-p*3):0,borde:[...c,0],a:o.a??1});imagen({tex:icono('up',96,2.4),w:48*e,h:48*e,x:w/2-84,y:yb,z:5,a:o.a??1})})}
// ── código: líneas de [texto,color] ──
const KC={k:'#ff8a5c',s:'#9be28a',f:'#7cc4ff',n:'#ffd479',c:'#7a716a',w:'#f4ece4',r:'#ff5a5a',g:'#54e08a',a:'#ffb14a'};
const lineaCod=(l,px)=>{const id='L'+px+l.map(q=>q.join('')).join('|');if(_t[id])return _t[id];const x0=lienzo(4,4).x;x0.font=MONO(px);const w=x0.measureText(l.map(q=>q[0]).join('')).width+24;return tex(id,w,px*1.7,x=>{x.font=MONO(px);let X=10;l.forEach(([s,c])=>{x.fillStyle=KC[c]||c;x.fillText(s,X,px*1.2);X+=x.measureText(s).width})})};
const cod=s=>s.trim().split('\n').map(l=>{const o=[];l.replace(/(\/\/.*|#.*$)|("[^"]*"|'[^']*'|`[^`]*`)|\b(const|let|await|async|function|return|if|else|import|from|export|new|for|of|def|class|in)\b|(\b[a-zA-Z_áéíóúñ]+(?=\())|(\b\d[\d.]*\b)|([^\w"'`\/#]+|\w+|[\/#áéíóúñ])/g,(m,c,s_,k,f,n)=>{o.push([m,c?'c':s_?'s':k?'k':f?'f':n?'n':'w']);return m});return o});
// u: líneas reveladas (decimal)
function codigo(L,o){const px=o.px||34,lh=px*1.62;grupo({x:o.x,y:o.y,z:o.z,rx:o.rx,ry:o.ry,rz:o.rz,s:o.s??1},()=>L.forEach((l,i)=>{const q=(o.u??999)-i;if(q<=0||!l.length)return;const T=lineaCod(l,px);const dy=i*lh-(o.scroll||0)*lh;if(o.alto&&(dy<-20||dy>o.alto))return;const fa=o.alto?ss(R(-20,60,dy))*(1-ss(R(o.alto-120,o.alto,dy))):1;imagen({tex:T,x:(o.al==='c'?0:T.w/2),y:dy,corte:Math.min(2,q*1.15),a:(o.a??1)*fa,blur:(o.blur||0)+(q<1?5*(1-q):0),tin:q<1.4?[1.5,1.35,1.2]:[o.br||1.05,o.br||1.05,o.br||1.05],add:o.add??.35,z:(o.zi||0)*i})}))}
// ── cursor ──
const tCur=()=>tex('cur',200,240,x=>{x.shadowColor='rgba(0,0,0,.55)';x.shadowBlur=22;x.shadowOffsetY=10;x.beginPath();x.moveTo(40,24);x.lineTo(40,178);x.lineTo(80,142);x.lineTo(106,202);x.lineTo(136,189);x.lineTo(110,130);x.lineTo(162,128);x.closePath();x.fillStyle='#fff';x.fill();x.shadowColor='transparent';x.lineWidth=11;x.lineJoin='round';x.strokeStyle='#0c0b0b';x.stroke()});
let cursor=o=>grupo({x:o.x,y:o.y,z:o.z||20,rz:o.rz||0,s:(o.s||1)*(1-.16*(o.p||0))},()=>imagen({tex:tCur(),x:60,y:96,a:o.a??1,tin:o.c}));
// onda de clic
const onda=(o)=>{const q=o.q;if(q<=0||q>=1)return;const s=o.r*ex(q);panel({w:s*2,h:s*2,r:s,x:o.x,y:o.y,z:o.z||6,borde:[...C(o.c||'#fff'),2.2*(1-q)],bw:5*(1-q)+.5,halo:.4*(1-q),a:1-q*q})};
// ── ficha con icono (botón de cristal) ──
function ficha(o){const px=o.px||40,tw=ancho(o.s,INT(px,500),-px*.02),w=o.w||tw+px*(o.ic?3.1:1.8),h=o.h||px*2.3,c=C(o.c||'#ffb9a0');grupo({x:o.x,y:o.y,z:o.z,rx:o.rx,ry:o.ry,rz:o.rz,s:o.e??1},()=>{panel({w,h,r:o.r??h*.34,vidrio:o.vidrio??1,c0:o.c0||[.04,.02,.015,.35],c1:o.c1||[.10,.05,.03,.20],borde:[...c,o.b??1.5],halo:o.halo??.7,bw:2,a:o.a??1,brillo:o.brillo,blur:o.blur});let X=-tw/2;if(o.ic){imagen({tex:icono(o.ic,96,1.9),w:px*1.12,h:px*1.12,x:-w/2+px*1.15,y:0,z:2,a:o.a??1,blur:o.blur,tin:o.ci||[1,1,1]});X=-w/2+px*2.1}texto({s:o.s,f:INT(px,500),ls:-px*.02,al:'i',x:X,y:-px*.02,z:2,a:o.a??1,blur:o.blur,c:o.ct||[1,1,1]})});return w}
// tarjeta con dibujo 2D
function tarjeta(o){const T=o.tex||tex(o.id,o.w,o.h,o.dib,o.k||1.3);panel({r:46,borde:[...C(o.c||'#ffb98a'),1.2],halo:.35,sombra:.7,bw:1.8,...o,tex:T})}
// ── túnel de palabras ──
function tunelPal(P,o){const n=o.n||11;for(let r=0;r<n;r++){let d=((r/n+(o.u||0))%1+1)%1;const rad=(o.r0||60)*Math.pow(o.k||26,d),m=Math.min(13,5+r%4+Math.floor(d*4+2)),K=[6,8,9,10][r%4];for(let i=0;i<K;i++){const s=P[(i*5+r*3)%P.length],a=i/K*2*PI+(r%2?1:-1)*(o.g||0)+r;const e=rad/560;texto({s,f:o.f||INT(90,600),ls:-2,x:(o.x||0)+Math.cos(a)*rad,y:(o.y||0)+Math.sin(a)*rad,rz:a+PI/2,k:e,a:ss(d*6)*(1-ss(R(.88,1,d)))*(o.a??1),blur:(o.dof||0)*Math.abs(d-.55)*60,c:(i*7+r*5)%6==0?o.c1:o.c0})}}}
// ── cierre: destello + Claude + lema ──
function cierre(b,o){const c=C(o.c||'#ff8a5a'),y=o.y??-60,m=mu(R(.75,1.9,b),5),n=o.n||'Claude',px=o.px||176,F=(o.F||(p=>SER(p,600)))(px),an=ancho(n,F,-px*.035),G=(o.G||px*.74),sep=px*.16,tot=G*2*.92+sep+an;
const k=R(0,1,b);chispa({x:mix(0,-tot/2+G*.92,m),y,s:mix(o.s0||250,G,m),rz:-2.6*(1-ex(k))+b*.10,g:R(-.1,.75,b),c:c.map(v=>v*(1.05+.5*Math.exp(-b*1.5))),a:1});
texto({s:n,f:F,ls:-px*.035,al:'i',x:-tot/2+G*1.84+sep,y:y-6,c:o.cn||CREMA},LET.foco(b,.95,.075,1));
const L=o.lema||[],lp=o.lp||78;L.forEach((s,j)=>{const it=s.startsWith('*');const q=it?s.slice(1):s;texto({s:q,f:it?SER(lp,500):SER(lp,400),ls:-lp*.025,x:0,y:y+235+j*lp*1.24,c:it?c.map(v=>v*1.15):CREMA},LET[o.le||'curva'](b,1.75+j*.42,.032,.9))})}
// chispas/polvo flotando
let _pol;const polvo=(t,o={})=>{_pol=_pol||nube(520,FO.caja(1700,2600,2200),null,3);particulas(_pol,{t,dt:.02,amp:120,tam:o.tam||3.2,a:(o.a??1)*.55,dof:o.dof??1.2,c0:o.c0||[1,.55,.25],c1:o.c1||[1,.9,.75],e:o.e||1})};
// rayos que salen del centro
function rafaga(b,o={}){const q=R(0,o.d||1.4,b);if(q<=0||q>=1)return;const n=o.n||34,c=C(o.c||'#ffa066');for(let i=0;i<n;i++){const a=i/n*2*PI+rnd(i)*.2,v=.5+.9*rnd(i+4),r1=1500*v*ex(q),r0=r1*ss(q*1.15);linea([(o.x||0)+Math.cos(a)*r0,(o.y||0)+Math.sin(a)*r0,0],[(o.x||0)+Math.cos(a)*r1,(o.y||0)+Math.sin(a)*r1,0],{c,w:1.5+3*rnd(i+2),g:26,a0:0,a1:1.3*(1-q)})}}
let golpeC=(b,L,k=.02)=>{let x=0,y=0,r=0,z=0;L.forEach(t=>{const q=b-t;if(q>0&&q<2){const e=Math.exp(-q*5.5);x+=Math.sin(q*41+t)*e;y+=Math.cos(q*37+t*2)*e;r+=Math.sin(q*33+t)*e;z+=e}});return{x:x*900*k,y:y*900*k,rz:r*k*.9,z}};
const destello=(b,L,k=.7,v=6)=>L.reduce((s,t)=>s+(b>=t?Math.exp(-(b-t)*v)*k:Math.pow(R(t-.22,t,b),3)*k*.6),0);
// ── objetos 3D prerenderizados: giro(id, vueltas) ──
async function objeto(id,i0=0,i1=96){const L=SEQ[id]=[];await Promise.all(Array.from({length:i1-i0},(_,k)=>{const n=((k+i0)%96+96)%96;return carga(`seq/${id}/${String(n).padStart(3,'0')}.webp`).then(i=>{L[n]=sube(i)}).catch(()=>{})}));let u=null;for(let k=0;k<192;k++){const n=k%96;if(L[n])u=L[n];else if(u)L[n]=u}}
function giro3d(id,v,o){const L=SEQ[id];let f=((v*96)%96+96)%96;const i=Math.floor(f),k=f-i,A=L[i],B=L[(i+1)%96];if(!A)return;const w=o.w||800;imagen({...o,tex:A,w,h:w});if(k>.02&&B!==A)imagen({...o,tex:B,w,h:w,a:(o.a??1)*k})}
// ── palabra gigante ajustada al ancho ──
function gran(s,o,f){const px=o.px||cabe(s,o.F||ANT,o.an||980,o.max||900,0);return texto({s,f:(o.F||ANT)(Math.round(px)),y:-px*(o.dy??-.16),...o,s_:o.e||1},f)}
// ── anillos de interfaz ──
const hud=k=>tex('hud'+k,1000,1000,x=>{x.translate(500,500);x.strokeStyle='#fff';x.fillStyle='#fff';const arc=(r,a,b,w)=>{x.lineWidth=w;x.beginPath();x.arc(0,0,r,a,b);x.stroke()};if(k==0){for(let i=0;i<120;i++){x.save();x.rotate(i*PI/60);x.fillRect(470,-1,i%5?10:24,i%5?2:4);x.restore()}arc(448,0,7,1.5)}
if(k==1){[[0,1.3],[1.6,2.1],[2.4,4.1],[4.5,5.9]].forEach(([p,q])=>arc(440,p,q,10));arc(420,0,7,1.2)}
if(k==2){for(let i=0;i<36;i++){x.save();x.rotate(i*PI/18);x.fillRect(430,-14,34,i%4?6:22);x.restore()}arc(410,.3,2.8,3);arc(410,3.5,5.7,3)}
if(k==3){arc(470,0,7,2);for(let i=0;i<3;i++)arc(452,i*2.09,i*2.09+.9,14);x.font='500 22px Raj';for(let i=0;i<24;i++){x.save();x.rotate(i*PI/12);x.fillText(String((i*37+113)%997).padStart(3,'0'),395,8);x.restore()}}},1);
const aro=(k,r,o)=>imagen({tex:hud(k),w:r*2,h:r*2,add:1,...o});
// ventana de terminal
const term=(id,L,w=820,h=520,t='zsh',px=30)=>tex(id,w,h,x=>{x.fillStyle='#0d0a09';x.fillRect(0,0,w,h);x.fillStyle='#1b1512';x.fillRect(0,0,w,64);['#ff5f57','#febc2e','#28c840'].forEach((c,i)=>{x.fillStyle=c;x.beginPath();x.arc(36+i*36,32,10,0,7);x.fill()});tx(x,t,w/2,42,MONO(24),'#8d8178',0,'center');L.forEach((l,i)=>{x.font=MONO(px);let X=34;l.forEach(([s,c])=>{x.fillStyle=KC[c]||c;x.fillText(s,X,64+px*1.7+i*px*1.62);X+=x.measureText(s).width})})},1.2);
// ── señales para el sonido: cada letra, golpe y ráfaga deja apuntado cuándo suena ──
let CUE=null,ESC=0;const apunta=(k,t,x)=>{if(!CUE)return;const q=k+t.toFixed(3);if(!CUE.has(q))CUE.set(q,[k,+t.toFixed(3),x||0])};
{const T0=LET.tecla;LET.tecla=(b,t0,p=.1,...r)=>{const f=T0(b,t0,p,...r);return CUE?(i,...a)=>{apunta('tecla',ESC+t0+i*p);return f(i,...a)}:f};
for(const k of['foco','sube','curva','golpe','gira','cae']){const g=LET[k];LET[k]=(b,t0,...r)=>{apunta(k,ESC+t0);return g(b,t0,...r)}}}
const _go=golpeC,_ra=rafaga,_ci=cierre,_fi=ficha,_cu=cursor;golpeC=(b,L,k)=>{L.forEach(t=>apunta('golpeC',ESC+t,k||.02));return _go(b,L,k)};rafaga=(b,o)=>{apunta('rafaga',AB-b);return _ra(b,o)};cierre=(b,o)=>{apunta('cierre',AB-b);return _ci(b,o)};cursor=o=>{if((o.p||0)>.9)apunta('clic',Math.round(AB*4)/4);return _cu(o)};
let AB=0;escena=(e,b)=>{camara({});ESC=e.i;AB=b;e.v(b-e.i,(b-e.i)/e.d,b)};
window.senales=()=>{CUE=new Map();const n=Math.round(PEL.tot*6);a(esA);for(let i=0;i<=n;i++){const b=i/6;const e=PEL.E.find(e=>b<e.f);if(e)escena(e,b)}if(PEL.rev){const d0=destello;for(let i=0;i<1;i++)PEL.rev(0,{})}return{bpm:PEL.bpm||128,tot:PEL.tot,gol:PEL.gol||[],son:PEL.son||{},E:PEL.E.map(e=>({i:e.i,d:e.d,tr:e.tr?e.tr.t:null,td:e.tr?(e.tr.d??1):0})),C:[...CUE.values()].sort((p,q)=>p[1]-q[1])}};
const mix3=(a,b,u)=>a.map((v,i)=>mix(v,b[i],u));
// dibuja f en un lienzo aparte (misma cámara de frente) y devuelve su textura, para meter una escena dentro de una pantalla
let esP=null;function pantalla(f){esP=esP||fbo(W,H);const d=dst,p=VP,m=VM;a(esP);gl.clearColor(0,0,0,1);gl.clear(gl.COLOR_BUFFER_BIT);camara({});f();a(d);VP=p;VM=m;return esP}

// ── serie de negocios ──
// plano a pantalla completa de una secuencia de fotogramas (f decimal, con fundido entre vecinos)
function plano(id,f,o={}){const L=SEQ[id],n=L.length;f=Math.max(0,Math.min(n-1.001,f));const i=Math.floor(f),k=f-i,w=o.w||1080,h=o.h||w*16/9;imagen({...o,tex:L[i],w,h});if(k>.03)imagen({...o,tex:L[i+1],w,h,a:(o.a??1)*k})}
// móvil con lo que dibuje f dentro (752×1372, centrado)
function movil(o,f){grupo({x:o.x||0,y:o.y||0,z:o.z||0,rx:o.rx,ry:o.ry,rz:o.rz,s:o.s??1},()=>{panel({w:800,h:1420,r:130,c0:[.045,.045,.05,1],borde:o.borde||[.9,.88,.86,1],bw:4,sombra:.8,z:-10,halo:o.halo??.25});panel({w:752,h:1372,r:108,c0:o.c0||[.02,.02,.025,1],c1:o.c1||o.c0||[.02,.02,.025,1],tex:o.tex,tin:o.tin,z:-6});f&&f();panel({w:210,h:56,r:28,y:-620,z:14,c0:[0,0,0,1]})})}
// botón que se pulsa: p 0..1
function boton(s,o){const p=o.p||0,e=1-.07*Math.sin(PI*cl(p*1.6)),c=o.c||[1,1,1];panel({w:o.w*e,h:(o.h||130)*e,r:(o.r??44),x:o.x||0,y:o.y,z:o.z||6,c0:[...c.map(v=>v*(1+.8*Math.exp(-p*6)*(p>0?1:0))),1],borde:[...c,.6],halo:p>0?1.6*Math.exp(-p*3):.25,a:o.a??1});texto({s,f:INT(o.px||54,600),ls:-1.5,x:o.x||0,y:o.y-3,z:(o.z||6)+3,c:o.ct||[.05,.03,.02],a:o.a??1})}
// final de la serie: frase del vídeo y pregunta al dueño
function firma(b,o){const c=o.c||[1.2,.8,.5],F=o.F||(p=>SER(p,500));o.l.forEach((s,i)=>gran(s,{F,an:o.an||880,max:o.max||150,dy:0,y:(o.y??330)+i*(o.dy||150),c:i==o.l.length-1?c:[1.25,1.22,1.18],ls:o.ls??-4},LET.sube(b,.5+i*.5,.03,.7)));texto({s:'¿Y tu negocio?',f:INT(58,500),ls:-1.5,y:(o.y??330)+o.l.length*(o.dy||150)+40,c:[.80,.78,.76]},LET.foco(b,2.3,.03,.7))}
