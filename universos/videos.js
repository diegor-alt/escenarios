// ---------- Piezas verticales ----------
// clip: [escena, entrada, tiempo local inicial, velocidad, transición, duración transición]
const PROMPT_LEN=3.6;
 const V={
 viaje:{end:57,clips:[['haiku',0,.8,1.4,0,0],['sonnet',5.4,.6,1.2,8,1.5],['opus',10.8,1.4,1.02,7,2.0],['luna',19,.8,1.2,8,1.5],['astra',24.2,.5,1.1,7,2.0],['nvidia',30.8,.8,1.2,9,1.5],['gemini',37.4,2.2,1.05,9,1.6],['muse',45,2.0,1.2,7,2.0],['visor',50,.6,1.35,7,2.0]],fadeIn:1.2,fadeOut:1.2,
  tit:[[.9,4.3,'Anthropic','Haiku',''],[6.5,9.6,'Anthropic','Sonnet',''],[12.1,14.4,'Anthropic','Opus',''],[15.6,18,'Anthropic','Fable',''],[20.1,23,'OpenAI','Luna',''],[25.5,27.3,'OpenAI','Sol',''],[28.2,30,'OpenAI','Astra',''],[32,36.4,'NVIDIA','Nemotron',''],[38.6,41.4,'Google','Gemini',''],[46.4,48.8,'Meta','Muse','']]},
 oro:{end:22.4,clips:[['merger',0,0.6,1,0,0],['nova',7.55,.0,1,0,0],['ring',13.6,.2,.8,7,2.0]],flash:[[7.55,3.2]],
  txt:[[.0,3.6,'Tu anillo de oro|no nació en la Tierra'],[4.0,7.2,'Dos estrellas muertas|a punto de chocar'],[9.2,13.0,'Choques así fabrican|gran parte del oro'],[17.2,21.8,'Esto es lo que llevas|en el dedo']],fadeOut:.5},
 caida:{end:18,gho:0,clips:[['hole',0,.2,1,0,0],['skim',7,.2,.95,7,1.8],['fall',12.4,.0,1,9,1.4]],txt:[[0,3.8,'¿Y si cayeras en|un agujero negro?'],[4.3,6.7,'Primero se dobla|la luz'],[7.7,11.8,'Luego se frena|el tiempo'],[14.6,17.6,'Desde fuera nadie|te vería llegar',.42]],endtxt:[18.9,20.1,'']},
 universo:{prompt:'inventa quince mundos',hook:'Una IA de 20 $ al mes|ha programado todo esto',end:25,clips:[],end3:21.6,
  list:[['storm',1.2,1.1],['luna',2.6,1],['merger',5.2,1.0],['opus',4.4,1.1],['hole',4,1],['gemini',7.2,1],['nova',1.9,1.1],['nvidia',3.2,1],['galaxy',2.2,1.2],['muse',5,1],['astra',3.9,1],['skim',2.4,1],['sonnet',2,1.3],['ring',2.3,1],['visor',.8,1.4]]},
 ojo:{end:24,loop:1,clips:[['iris',0,.6,1.0,0,0],['galaxy',4.6,.4,1.2,5,1.2],['storm',9,.6,1.1,7,1.8],['luna',12.4,1.2,1.1,7,1.8],['gemini',16,5.4,1.05,8,1.6],['visor',19.6,5.2,-1.25,7,1.8],['iris',23.4,0,1.0,5,1.2]],
  txt:[[.0,2.0,'Mira dentro|hasta el final'],[5.4,8.4,'Todo esto es código'],[13.2,15.6,'Lo programó una IA|de 20 $ al mes'],[20.6,23.0,'Vuelve a mirar']]}
};
{const v=V.universo;let t=PROMPT_LEN;for(const[i,c]of v.list.entries()){v.clips.push([c[0],+t.toFixed(3),c[1],c[2],i?0:5,i?0:.0001]);t+=1.2;}v.endAt=t;}
const bestY=.175;
function hookText(c,w,h,s,a,y=bestY,size=.062){const L=s.split('|');let fs=w*size;c.font=`400 ${fs}px ${FONT}`;const m=Math.max(...L.map(l=>c.measureText(l).width));if(m>w*.84){fs*=w*.84/m;c.font=`400 ${fs}px ${FONT}`;}c.textAlign='center';c.shadowColor=`rgba(0,0,0,${.75*a})`;c.shadowBlur=fs*.5;c.fillStyle=`rgba(255,252,247,${a})`;L.forEach((l,i)=>c.fillText(l,w/2,h*y+i*fs*1.16));c.shadowBlur=0;}
function videoFrame(E,name,T,q={}){const v=V[name],mv=v.pilot??.55,f={gho:v.gho??1,q:Object.assign({m:[mv*(.62*Math.sin(T*.62+.4)+.38*Math.sin(T*1.31+1.7)),mv*(.6*Math.sin(T*.79+2.1)+.4*Math.sin(T*1.53))],beat:Math.exp(-((T/.6)%1)*3)},q),fade:1};let i=-1;const C=v.clips;for(let j=0;j<C.length;j++)if(T>=C[j][1]-C[j][5]/2)i=j;
 const loc=j=>{const c=C[j];return Math.max(0,Math.min(DUR[c[0]]-.02,c[2]+(T-c[1])*c[3]));};E.tsh=0;let key='-',fn=()=>{};
 if(i<0){f.a=null;f.fade=0;}else{const c=C[i],x=c[5]?(T-(c[1]-c[5]/2))/c[5]:1;if(x<1&&i>0){f.a=C[i-1][0];f.ta=loc(i-1);f.b=c[0];f.tb=loc(i);f.mode=c[4];f.x=x;}else{f.a=c[0];f.ta=loc(i);}
  // golpe de luz en cada corte seco
  if(v.list&&T<v.endAt){const d=T-c[1];f.flash=.07*Math.exp(-d*16);f.fcol=[1,.95,.9];}}
 for(const[t,p]of v.flash||[]){const d=T-t;if(d>=-.12)f.flash=(f.flash||0)+(d<0?p*(1+d/.12):p*Math.exp(-d*13));}
 if(v.prompt){const P=v.prompt;if(T<PROMPT_LEN){const n=Math.min(P.length,Math.max(0,Math.floor((T-.45)/.072)));const k=sst(2.75,3.55,T);f.cursor=T<.45||T>2.3&&T<2.7?(T%.44<.28?1:0):1;f.fade=0;f.big=k;key='p'+n+k.toFixed(2);fn=(c,w,h)=>{hookText(c,w,h,v.hook,1);if(k<.35){const fs=w*.058;c.font=`300 ${fs}px ${FONT}`;c.fillStyle=`rgba(255,250,244,${1-k/.35})`;c.textAlign='center';const s=P.slice(0,n);c.fillText(s,w/2,h*.5+fs*.33);this_.cx=c.measureText(s).width/2/w+.022;}};}
  else if(T<v.endAt){key='h';fn=(c,w,h)=>hookText(c,w,h,v.hook,1);}
  else{const u=T-v.endAt;f.a=null;f.fade=0;f.b=null;f.flash=0;f.cursor=0;const al=sst(.3,.9,u);key='z'+al.toFixed(2);fn=(c,w,h)=>{hookText(c,w,h,'¿Con qué mundo|te quedas?',al,.46,.09);};}}
 for(const t of v.txt||[])if(T>=t[0]&&T<t[1]){const a=(t[0]<=0?1:sst(t[0],t[0]+.35,T))*(1-sst(t[1]-.35,t[1],T));key=t[2]+a.toFixed(2);fn=(c,w,h)=>hookText(c,w,h,t[2],a,t[3]);}
 for(const t of v.tit||[])if(T>t[0]&&T<t[1]){const a=sst(t[0],t[0]+.7,T)*(1-sst(t[1]-.5,t[1],T)),d=(T-t[0])/3;E.tsh=a*.7;key=t[3]+a.toFixed(3)+d.toFixed(2);fn=(c,w,h)=>title(c,w,h,t[2],t[3],t[4],a,d);}
 if(v.fadeIn)f.fade*=sst(0,v.fadeIn,T);
 if(v.fadeOut)f.fade*=1-sst(v.end-v.fadeOut,v.end-.05,T);
 const this_=videoFrame;E.text(name+key,fn);f.cx=f.cursor&&v.prompt?this_.cx||.02:0;E.frame(f);}
