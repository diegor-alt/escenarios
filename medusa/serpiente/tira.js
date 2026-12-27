// tira de fotogramas del recorrido en una sola página: node tira.js ancho alto dpr salida.jpg columnas "consulta" s1,s2,…  (cada s puede llevar @código)
const {chromium}=require('playwright');const fs=require('fs'),http=require('http'),path=require('path'),{execFileSync}=require('child_process'),D='/home/user/medusa/web';
(async()=>{const T={'.js':'text/javascript','.html':'text/html','.woff2':'font/woff2','.jpg':'image/jpeg','.png':'image/png','.css':'text/css','.webp':'image/webp'};const s=http.createServer((q,r)=>{const f=path.join(D,decodeURIComponent(q.url.split('?')[0]));if(!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);return r.end();}r.writeHead(200,{'content-type':T[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r);}).listen(0);
const [w,h,d,o,co,q,L]=process.argv.slice(2),t0=Date.now();const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:+d});let mal;const cae=new Promise((_,x)=>mal=x);cae.catch(()=>{});
p.on('console',m=>!/GPU stall|GL Driver/.test(m.text())&&console.log(m.text().slice(0,900)));p.on('pageerror',e=>{console.log('ERR',e.message,e.stack?.slice(0,400));mal(e);});await p.goto(`http://localhost:${s.address().port}/prueba_viaje.html?px=${d}&${q}`);await Promise.race([cae,p.waitForFunction('window.listo',null,{timeout:60000})]);const F=[];
for(const [i,x] of L.split(';').entries()){const [v,js]=x.split('@');await p.evaluate(([v,js])=>{T.S.s=+v;T.H.S.todo=Math.min(1,Math.max(0,(T.S.s-.3)/1.25));T.S.t=3+(+v)*.7;if(js)eval(js);T.pinta();},[v,js||'']);const f=o.replace(/\.jpg$/,`_${i}.png`);await p.screenshot({path:f});F.push(f);}
await b.close();s.close();console.log('seg',(Date.now()-t0)/1000);
execFileSync('/tmp/claude-0/s/805329790446/scratchpad/car/v/bin/python',['-I','-c',`import cv2,numpy as np,sys
f=sys.argv[3:];c=int(sys.argv[2]);I=[cv2.imread(x) for x in f]
while len(I)%c: I.append(np.zeros_like(I[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[k:k+c]) for k in range(0,len(I),c)]),[1,90])`,o,co,...F]);})();
