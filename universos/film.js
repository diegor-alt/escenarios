// ---------- Montaje ----------
const DUR={haiku:8,sonnet:7,opus:10,luna:7,astra:8,nvidia:9,gemini:10,muse:8.5,visor:12};
// in: segundo en que entra; mode: transición de entrada; td: duración
const CUTS=[{s:'haiku',in:4},{s:'sonnet',in:11,mode:6,td:.7},{s:'opus',in:17,mode:6,td:.7},{s:'luna',in:26,mode:1,td:1.8},{s:'astra',in:32,mode:6,td:.7},{s:'nvidia',in:39,mode:2,td:1.6},{s:'gemini',in:47,mode:3,td:1.6},{s:'muse',in:56,mode:4,td:1.8},{s:'visor',in:63.5,mode:5,td:1.6}];
const END=79;
// rótulos: [inicio, fin, universo, modelo, nota]
const TITLES=[[5.6,10.4,'Anthropic','Haiku','cinco · siete · cinco'],[11.6,16.4,'Anthropic','Sonnet','catorce anillos, uno por verso'],[17.6,20.7,'Anthropic','Opus','la obra mayor'],[21.9,25.2,'Anthropic','Fable','el mundo que se escribe solo'],
[27.2,29.2,'OpenAI','Luna',''],[29.5,31.6,'OpenAI','Terra',''],[32.7,34.8,'OpenAI','Sol',''],[35.6,38.4,'OpenAI','Astra','hacia las estrellas'],[40.3,46.2,'NVIDIA','Nemotron','dentro del silicio'],
[48.6,51.6,'Google','Gemini','dos mundos, un gesto'],[57.4,62.6,'Meta','Muse','un planeta que dibuja la música']];
const sst=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x);};
const FONT='"Jost","Futura","Century Gothic",sans-serif';
function spaced(c,s,x,y,sp){c.letterSpacing=sp+'px';c.fillText(s,x,y);c.letterSpacing='0px';}
function title(c,w,h,uni,mod,note,a,drift=0){const vt=h>w,u=vt?w/72:h/100,x=w*(vt?.08:.065),y=h*(vt?.745:.865);c.textAlign='left';c.fillStyle=`rgba(255,250,244,${a})`;c.font=`300 ${9.2*u}px ${FONT}`;spaced(c,mod,x,y,(.02+.02*drift)*9.2*u);c.fillStyle=`rgba(255,250,244,${a*.78})`;c.font=`400 ${2.7*u}px ${FONT}`;spaced(c,uni,x+.4*u,y-10.2*u,.06*2.7*u);if(note){c.fillStyle=`rgba(255,250,244,${a*.7})`;c.fillText(note,x+.4*u,y+5.2*u);}}
const PROMPT='llévame lejos';
function filmText(E,T){const w=E.w,h=E.h,u=h/100;let k='-',fn=()=>{};E.tsh=0;
 if(T<4.2&&T>1){const n=Math.min(PROMPT.length,Math.max(0,Math.floor((T-1.1)/.11)));const a=1-sst(2.9,3.5,T);if(n&&a>0){k='p'+n+a.toFixed(2);fn=c=>{c.font=`300 ${5.2*u}px ${FONT}`;c.fillStyle=`rgba(255,250,244,${a})`;c.textAlign='right';c.fillText(PROMPT.slice(0,n),w/2-2.4*u,h/2+1.7*u);};}}
 for(const t of TITLES){if(T>t[0]&&T<t[1]){const a=sst(t[0],t[0]+.7,T)*(1-sst(t[1]-.5,t[1],T)),d=(T-t[0])/3;E.tsh=a;k=t[3]+a.toFixed(3)+d.toFixed(2);fn=c=>title(c,w,h,t[2],t[3],t[4],a,d);}}
 if(T>74.6){const S='¿a dónde vamos ahora?';const n=Math.min(S.length,Math.max(0,Math.floor((T-75.2)/.075)));k='e'+n+(T>78.2?T.toFixed(2):'');const a=1-sst(78.3,78.9,T);fn=c=>{c.font=`300 ${5.2*u}px ${FONT}`;c.fillStyle=`rgba(255,250,244,${a})`;c.textAlign='right';c.fillText(S.slice(0,n),w/2-2.4*u,h/2+1.7*u);};}
 E.text(k,fn);}
function beatAt(T){const b=(T*1.0)%1;return Math.exp(-b*3.2);}
function filmFrame(E,T,q={}){let i=-1;for(let j=0;j<CUTS.length;j++)if(T>=CUTS[j].in-(CUTS[j].td||0)/2)i=j;const f={q:Object.assign({beat:beatAt(T)},q),fade:1};
 if(i<0){f.a=null;f.fade=0;}else{const c=CUTS[i],x=c.td?(T-(c.in-c.td/2))/c.td:1;const loc=j=>{const d=CUTS[j];return T-d.in+(d.td||0)/2;};
  if(x<1&&i>0){f.a=CUTS[i-1].s;f.ta=loc(i-1);f.b=c.s;f.tb=loc(i);f.mode=c.mode;f.x=x;}else{f.a=c.s;f.ta=loc(i);}}
 if(T<4.6){const bl=T<1.1?(T%.7<.42&&T>.25?1:0):1;f.cursor=bl*(1-sst(4.0,4.6,T));f.horizon=sst(2.9,4.1,T);f.fade=sst(3.9,5.4,T);}
 else f.fade=T<5.4?sst(3.9,5.4,T):1;
 if(T>73)f.fade=1-sst(73,74.7,T);
 if(T>74.4){f.cursor=(T%.7<.42||(T>75.1&&T<77)?1:0)*sst(74.4,74.7,T)*(1-sst(78.3,78.9,T));f.horizon=0;}
 filmText(E,T);E.frame(f);}
