# música y efectos a partir de las señales de cada película: son15.py 02  → tr/02-mus.wav y tr/02-fx.wav
import sys,json,os; src=open('/home/user/opus/sonido.py').read().split('# ------------ MÚSICA')[0]; exec(src)
exec(open('/home/user/motion/son.py').read().split("which=sys.argv[1]")[0].split('\n',1)[1])
_l=open('/home/user/opus/sonido.py').read().split('\n')
exec('\n'.join(_l[91:103]))
V=sys.argv[1]; D='/home/user/motion/v15/tr/'; J=json.load(open(D+V+'.json')); rg=np.random.default_rng(int(V)+11)
Bt=60/J['bpm']; TOT=J['tot']; FIN=TOT*Bt; n=int(FIN*F); mus=np.zeros((n+F*6,2)); fx=np.zeros_like(mus); kk=[]
M=lambda x,b,g=1,p=0:mete(mus,x,b*Bt,g,p)
E=lambda x,b,g=1,p=0:mete(fx,x,b*Bt,g,p)
# estilo: raíz midi, acordes (grados), tipo de batería, sonido principal, brillo
ES={'01':(45,'Am F C G','house','pluck',1.0),'02':(41,'Fm Db Ab Eb','electro','sierra',1.1),'03':(38,'Dm Bb F C','cine','arpa',.9),'04':(36,'Cm Cm Ab Bb','phonk','cencerro',1.),
'05':(40,'Em C G D','ambient','campana',.9),'06':(43,'Gm Eb Bb F','dnb','arpa',1.1),'07':(48,'C G Am F','pop','marimba',1.2),'08':(45,'Am G F E','house','arpa',1.1),
'09':(42,'F#m D A E','funk','pluck',1.1),'10':(44,'G#m E B F#','electro','arpa',1.1),'11':(41,'Fm Ab Eb Bb','lofi','campana',.8),'12':(37,'C#m A E B','cine','coro',.9),
'13':(45,'Am C G F','house','sierra',1.2),'14':(36,'Cm Ab Fm G','cine','coro',.8),'15':(40,'Em G D A','arcade','cuadrada',1.2),
 '16':(41,'Fm Db Ab Eb','house','pluck',1.1),'17':(37,'C#m A E B','cine','campana',.9),'18':(45,'Am F C G','cine','arpa',1.),'19':(42,'F#m D A E','house','campana',1.),'20':(38,'Dm Bb F C','cine','arpa',1.),'21':(36,'Cm Cm Ab Bb','phonk','sierra',1.),
 '22':(43,'Gm Eb Bb F','electro','arpa',1.1),'23':(40,'Em C G D','house','cuadrada',1.),'24':(41,'Fm Db Ab Eb','cine','campana',.9),'25':(45,'Am F C G','funk','marimba',1.1),'26':(42,'F#m D A E','house','pluck',1.1),
 '27':(45,'Am F C G','house','campana',1.1),'28':(36,'Cm Ab Fm G','phonk','coro',1.)}[V]
root,ac,bat,lead,bri=ES; NT={'C':0,'C#':1,'Db':1,'D':2,'D#':3,'Eb':3,'E':4,'F':5,'F#':6,'G':7,'G#':8,'Ab':8,'A':9,'A#':10,'Bb':10,'B':11}
def acorde(s):
    m=s.endswith('m'); r=NT[s.rstrip('m')]; b=36+r if r>=0 else 0; b=b-12 if b>43 else b; t=[0,3 if m else 4,7,10 if m else 14]; c=[60+((r+k)%12) for k in t]; return b,sorted(c)
P=[acorde(s) for s in ac.split()]
sq=lambda f,d,w=.5:fil(np.where((np.cumsum(np.full(int(d*F),f))/F)%1<w,1.,-1.),hi=7000)
def nota(m,d,v=1.):
    f=hz(m); t=tt(max(d,.35))
    if lead=='pluck': return pluck(f,.45,min(1.3,bri*v))
    if lead=='sierra': return fil(super_(f,.32,5,.012),hi=2600*bri*v+600)*np.exp(-tt(.32)*7)[:,None]*.9
    if lead=='arpa': return pluck(f,.32,bri*v)*.75+(np.sin(2*np.pi*f*2*tt(.32))*np.exp(-tt(.32)*14)*.25)[:,None]
    if lead=='campana': return camp(f*2,1.3)*.42
    if lead=='marimba': t=tt(.35); return (np.sin(2*np.pi*f*2*t)*np.exp(-t*13)+.35*np.sin(2*np.pi*f*7.9*t)*np.exp(-t*42))*1.0
    if lead=='cencerro': t=tt(.30); return fil(np.sign(np.sin(2*np.pi*f*t))+np.sign(np.sin(2*np.pi*f*1.483*t)),500,4200)*np.exp(-t*11)*.42
    if lead=='cuadrada': return sq(f*2,.16,.25)*np.exp(-tt(.16)*13)*.45
    t=tt(.9); return (fil(super_(f,.9,7,.014),350,2400*bri)*np.sin(np.pi*np.clip(t/.9,0,1))[:,None])*.8
def sub(m,d,g=1): t=tt(d); return np.tanh((np.sin(2*np.pi*hz(m)*t)+.3*np.sin(4*np.pi*hz(m)*t))*1.3)*env(d,.004,.04)*g
def b808(m,d): t=tt(d); f=hz(m)*(1+.9*np.exp(-t*26)); return np.tanh(np.sin(2*np.pi*np.cumsum(f)/F)*np.exp(-t*1.3)*2.4)*env(d,.002,.05)*.8
def reese(m,d): return fil(super_(hz(m+12),d,5,.02),hi=620)*env(d,.006,.04)[:,None]*.9
def caja(): d=.24; t=tt(d); return (fil(nz(d),900,9000)*np.exp(-t*19)*.62+np.sin(2*np.pi*(190+70*np.exp(-t*50))*t)*np.exp(-t*24)*.6)
def rim(): t=tt(.06); return np.sin(2*np.pi*1750*t)*np.exp(-t*95)*.5+fil(nz(.06),lo=3000)*np.exp(-t*160)*.3
def bom(b,g=.62): M(bombo(),b,g); kk.append(b*Bt)
def bat_(b,e,i): # un pulso b (relativo i) con energía e (0-3)
    f=i%4
    if e<=0: return
    if bat in('house','pop','funk','arcade','electro'):
        if e>=1.5: bom(b,.60)
        if e>=2 and i%2: M(palma() if bat!='electro' else caja(),b,.36)
        for k in(0,.25,.5,.75):
            if e>=1: M(hat(k==.5 and e>=2),b+k+(.05 if bat=='funk' and k in(.25,.75) else 0),(.26 if k==.5 else .11)*(.6+.2*e),.3*(-1)**int(k*4))
        if bat=='electro' and e>=2 and f==3: bom(b+.75,.42)
        if bat=='funk' and e>=2: M(rim(),b+.75,.20,-.4)
    elif bat=='phonk':
        if e>=1.5:
            if f in(0,) : bom(b,.75)
            if f==1: bom(b+.5,.62)
            if f==2: M(palma(),b,.5); M(caja(),b,.30)
            if f==3: bom(b+.25,.45)
        for k in np.arange(0,1,.25 if f!=3 else .125): M(hat(0),b+k,.17*(1 if k in(0,.5) else .6)*(e>=1),.25)
    elif bat=='dnb':
        if e>=1.5:
            if f==0: bom(b,.66)
            if f==1: M(caja(),b,.52)
            if f==2: bom(b+.5,.58)
            if f==3: M(caja(),b,.52); M(caja(),b+.75,.14)
        for k in(0,.25,.5,.75): M(hat(0),b+k,.15 if k in(0,.5) else .08,.3)
    elif bat=='lofi':
        if e>=1:
            if f in(0,): bom(b,.5)
            if f==2: bom(b+.5,.36)
            if f in(1,3): M(rim(),b,.42); M(caja(),b,.10)
        if e>=1.5:
            for k in(0,.58): M(fil(hat(0),hi=7000),b+k,.20,.25)
    elif bat=='ambient':
        if e>=2 and f==0: bom(b,.55)
        if e>=2 and f==2: M(caja(),b,.24)
        if e>=1.5:
            for k in(0,.5): M(hat(0),b+k,.10,.4)
    elif bat=='cine':
        if e>=2:
            if f==0: M(tom(52,1.2),b,.62); bom(b,.42)
            if f==1: M(tom(78,.7),b+.5,.26,-.4)
            if f==2: M(tom(60,.9),b,.42); M(caja(),b,.16)
            if f==3: M(tom(84,.6),b+.25,.24,.4); M(tom(70,.7),b+.5,.30,-.3)
        if e>=1.5:
            for k in(0,.25,.5,.75): M(fil(hat(0),lo=6000),b+k,.09 if k else .15,.35)
SC=J['E']; NE=len(SC)
EN=J['son'].get('en') or [1]+[2.5]*(NE-2)+[1.6]
PAT={'pluck':[0,.5,.75],'sierra':[0,.25,.75],'arpa':[0,.25,.5,.75],'campana':[0,.5],'marimba':[0,.25,.5],'cencerro':[0,.5,.75],'cuadrada':[0,.25,.5,.75],'coro':[0]}[lead]
MEL=[0,2,1,3,2,0,3,1,0,3,2,1,3,2,1,0]
for si,(s,en) in enumerate(zip(SC,EN)):
    i0,d=s['i'],s['d']; nb=int(np.ceil(d))
    for i in range(nb):
        b=i0+i; r=min(1,i0+d-b); ab=int(b); ba,c=P[(ab//4)%len(P)]
        if i%2==0: M(colchon([m-(12 if lead=='coro' else 0) for m in c],min(2.15,d-i+.15)*Bt,(520+520*en)*bri),b,.050+.008*en)
        bat_(b,en,ab)
        if en>=1:
            if bat=='phonk':
                if ab%4 in(0,) or (ab%4==1 and False): M(b808(ba-12 if ba>38 else ba,1.45*Bt),b,.62)
                if ab%4==2: M(b808(ba-12 if ba>38 else ba,.8*Bt),b+.5,.55)
            elif bat=='dnb': M(reese(ba-12,min(r,1)*Bt),b,.24); M(sub(ba-12,min(r,1)*Bt),b,.30)
            elif bat=='cine': M(sub(ba-12,min(r,1)*Bt*.98),b,.34); [M(fil(super_(hz(ba),.13,5,.01),hi=700+300*en)*np.exp(-tt(.13)*12)[:,None],b+k,.30) for k in(0,.25,.5,.75) if en>=1.5]
            elif bat in('lofi','ambient'): M(sub(ba-12,min(r,1)*Bt*.95),b,.30)
            else:
                for k in((.25,.5,.75) if bat!='funk' else (0,.38,.75)):
                    if k<r: dd=Bt*.21; M(fil(sier(hz(ba-12),dd)*.5+sier(hz(ba-12),dd,.006)*.4,hi=460*bri)*env(dd,.004,.03)+sub(ba-12,dd,.7),b+k,.34)
        if en>=1.4 or lead in('campana','coro'):
            for q,k in enumerate(PAT):
                if k<r: M(nota(c[MEL[(ab*len(PAT)+q)%16]%len(c)]+(12 if lead in('pluck','arpa','sierra') else 0),.3,.5+.25*en),b+k,(.10+.02*en)*{'campana':.8,'coro':.8,'cencerro':1.25,'marimba':1.3}.get(lead,1),.45*(-1)**q)
    # llegada y subida
    if si and en-EN[si-1]>=.9: M(golpe(),i0,.85); M(plato(),i0,1.); M(subida(min(2,SC[si-1]['d']*.5)*Bt),i0-min(2,SC[si-1]['d']*.5),.30)
    elif si and si%2==0: M(plato(1.8),i0,.55)
M(golpe(),TOT-1.2,.35); M(colchon(P[0][1],1.6*Bt,1200),TOT-1.6,.05)
# ── efectos ──
WH={'zoom':lambda d:silbo(d,250,6500,.55),'latigo':lambda d:silbo(d*.8,900,7000,.45),'cristal':lambda d:silbo(d,400,2500,.5),'liquido':lambda d:silbo(1.1,250,1900,.4)+sum(np.pad(pop(f),(int(a*F),int(1.1*F)))[:int(1.1*F)]*.35 for f,a in((300,.2),(420,.34),(260,.47),(520,.6))),'portal':None,'trama':lambda d:silbo(d,300,3000,.5),'hex':lambda d:silbo(d,500,4200,.5),'rendija':lambda d:silbo(d,300,5200,.5),'bloques':lambda d:silbo(d,200,2600,.5),'remolino':lambda d:silbo(d*1.2,180,3800,.55),'cubo':lambda d:silbo(d,250,2200,.5),'brasas':lambda d:silbo(d,200,1500,.5),'chispa':lambda d:silbo(d,600,8000,.65),'barrido':lambda d:silbo(d,400,7500,.5)}
def vidrio():
    y=np.zeros(int(1.3*F)); 
    for k in range(26): a=int(rg.random()**2*.35*F); t=tt(.5); z=np.sin(2*np.pi*rg.uniform(2200,8200)*t)*np.exp(-t*rg.uniform(9,30))*rg.uniform(.05,.2); y[a:a+len(z)]+=z[:len(y)-a]
    return y+fil(nz(1.3),lo=3500)*np.exp(-tt(1.3)*16)*.35
def glitch(d):
    y=np.zeros(int(d*F)); k=0
    while k<len(y): m=int(rg.uniform(.012,.05)*F); y[k:k+m]=(sq(rg.uniform(120,2400),m/F+.001)[:m]*.35 if rg.random()<.7 else 0)*np.ones(m)[:len(y)-k][:m] if k+m<=len(y) else 0; k+=m
    return y
for s in SC:
    t=s['tr']; d=max(.35,s['td']*Bt*1.35)
    if not t or t=='corte':
        if t=='corte': E(clic(),s['i'],.45); E(tom(60,.6),s['i'],.35)
        continue
    b=s['i']-s['td']*.6
    if t=='portal': E(portal(),s['i']-.8,.55)
    else:
        w=WH[t](d); E(np.stack([w*(1.15-.6*np.linspace(0,1,len(w))),w*(.55+.6*np.linspace(0,1,len(w)))],1),b,.62)
    if t=='cristal': E(vidrio(),s['i']-.05,.42)
    if t in('bloques','hex'): E(glitch(d*.8),b+.1,.16); E(pop(240),s['i'],.2)
    if t in('brasas',): E(chisp(d*1.4),b,.8)
    if t in('chispa','barrido'): E(camp(hz(P[int(s['i'])//4%len(P)][1][0]+12),1.8),s['i'],.12)
    E(tom(48,.9),s['i'],.34)
ul={}
for k,t,x in J['C']:
    if t<0 or t>TOT-.2: continue
    if k!='tecla' and k in ul and t-ul[k]<.10: continue
    ul[k]=t; p=rg.uniform(-.35,.35)
    if k=='tecla': E(tecla(),t,.30*rg.uniform(.7,1.1),p*.6)
    elif k=='golpeC': E(tom(56,.8),t,min(.85,.25+x*9)); E(fil(nz(.12),lo=1200)*np.exp(-tt(.12)*50),t,.18)
    elif k=='golpe': E(silbo(.22,900,5000,.7),t-.18,.22,p); E(tom(80,.4),t+.12,.26)
    elif k in('foco','sube','curva'): E(silbo(.45,700,3800,.4),t,.13,p)
    elif k in('gira','cae'): E(silbo(.4,300,3200,.6),t,.24,p)
    elif k=='rafaga': E(golpe(),t,.55); E(plato(2.),t,.6); E(chisp(.9),t,.6)
    elif k=='cierre': E(camp(hz(P[0][1][0]+12),2.4),t+.9,.18,-.2); E(camp(hz(P[0][1][2]+12),2.4),t+1.05,.13,.25)
    elif k=='clic': E(clic(),t,.75)
for g in J['gol']: E(golpe(),g,.40)
for t,k,g in J['son'].get('cue',[]):
    E({'latido':lambda:tom(46,.5),'clic':clic,'pop':lambda:pop(520),'camp':lambda:camp(hz(P[0][1][0]+24),1.6),'moneda':lambda:np.r_[sq(988,.07)*.4,sq(1319,.3)*np.exp(-tt(.3)*9)*.4],'metal':lambda:sum(np.sin(2*np.pi*f*tt(1.4))*np.exp(-tt(1.4)*q)*a for f,q,a in((412,5,.5),(1130,7,.35),(1870,9,.25),(3010,14,.2)))+tom(44,1.4)[:int(1.4*F)]*1.1,'zumbido':lambda:portal()[:,0]*.7,'subida':lambda:subida(2*Bt),'viento':lambda:viento(2.2)[:,0]*env(2.2,.6,.9),'boom':golpe}[k](),t,g)
# ── mezcla ──
du=np.ones(len(mus))
for k in kk: i=int(k*F); m=min(int(.24*F),len(du)-i); du[i:i+m]=np.minimum(du[i:i+m],.42+.58*(np.arange(m)/m)**1.3)
hp=fil(mus,lo=150); lo=mus-hp; mm=lo+hp*(.35+.65*du)[:,None]; mm=mm+.14*rev(fil(mus,lo=300),1.8); ff=fx+.20*rev(fx,1.5,seed=3)
fd=np.clip((FIN-np.arange(n)/F)/.45,0,1)[:,None]
def fin(x,f): x=fil(x[:n],lo=28)*fd; x/=np.percentile(np.abs(x),99.7)/.62; wf.write(f,F,(np.tanh(x)*.9*32767).astype(np.int16))
r=lambda x:np.sqrt((x[:n]**2).mean()); fin(mm/r(mm)+ff/r(ff)*.58,D+V+'-mus.wav'); fin(ff,D+V+'-fx.wav'); print(V,'son ok',round(FIN,2),'s')
