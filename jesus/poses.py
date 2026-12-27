def cruz(cab=(26,-10,-12)):
    a,l,g=cab; CR={'spine03':dict(r=((1,0,0),5)),'spine01':dict(r=((0,1,0),-3)),'clavicle.L':dict(r=((0,1,0),-14)),'clavicle.R':dict(r=((0,1,0),14)),
    'neck01':dict(r=[((1,0,0),a*.9),((0,1,0),l)]),'neck03':dict(r=[((1,0,0),a*.6),((0,1,0),l*.8)]),'head':dict(r=[((1,0,0),a*.6),((0,1,0),l*.8),((0,0,1),g)])}
    for s,x in(('L',1),('R',-1)):
        CR|={f'upperarm01.{s}':dict(d=(x,.02,.34)),f'upperarm02.{s}':dict(d=(x,.03,.36)),f'lowerarm01.{s}':dict(d=(x,.05,.46)),f'lowerarm02.{s}':dict(d=(x,.07,.46)),f'wrist.{s}':dict(d=(x,.05,.36)),
         f'upperleg01.{s}':dict(d=(.12*x,-.42,-1)),f'upperleg02.{s}':dict(d=(-.10*x,-.46,-1)),f'lowerleg01.{s}':dict(d=(-.22*x,.40,-1)),f'lowerleg02.{s}':dict(d=(-.22*x,.40,-1)),f'foot.{s}':dict(d=(0,-.42,-1))}
    return CR
def carga(u=0.):
    """Camino del Calvario: encorvado, el madero sobre el hombro derecho. u: 0..1 un paso lento."""
    import math
    s=.5-.5*math.cos(math.pi*min(1,max(0,u))); m=lambda a,b:a+(b-a)*s; al=math.sin(math.pi*s)
    P={'spine05':dict(r=((1,0,0),13)),'spine04':dict(r=((1,0,0),10)),'spine03':dict(r=((1,0,0),8)),'spine02':dict(r=[((1,0,0),6),((0,1,0),m(-3,4))]),'spine01':dict(r=[((1,0,0),4),((0,1,0),4)]),
     'neck01':dict(r=((1,0,0),-8)),'neck03':dict(r=[((1,0,0),-6),((0,0,1),8)]),'head':dict(r=[((1,0,0),-4+5*al),((0,1,0),6),((0,0,1),8)]),
     'clavicle.R':dict(r=((0,1,0),10)),
     'upperarm01.R':dict(d=(-.55,-.75,.05)),'upperarm02.R':dict(d=(-.50,-.80,.10)),'lowerarm01.R':dict(d=(.10,-.45,.95)),'lowerarm02.R':dict(d=(.22,-.35,.95)),'wrist.R':dict(d=(.45,-.1,.8)),
     'upperarm01.L':dict(d=(.34,-.42,-.84)),'upperarm02.L':dict(d=(.30,-.46,-.84)),'lowerarm01.L':dict(d=(-.22,-.92,-.05)),'lowerarm02.L':dict(d=(-.28,-.92,.02)),'wrist.L':dict(d=(-.45,-.80,.25))}
    def pierna(x,q):  # q: -1 atrás .. 1 delante, k: rodilla
        k=al if (q[1]>q[0]) else 0.; f=m(*q); return {f'upperleg01.{x}':(0.,-.10-.42*f-.30*k,-1),f'upperleg02.{x}':(0.,-.10-.42*f-.35*k,-1),f'lowerleg01.{x}':(0,.22-.30*f+.75*k if f>0 else .35-.35*f+.75*k,-1),f'lowerleg02.{x}':(0,.22-.30*f+.75*k if f>0 else .35-.35*f+.75*k,-1),f'foot.{x}':(0,-1,-.45+.25*f-.35*k)}
    for x,q,sg in(('L',(-1,1),1),('R',(1,-1),-1)):
        for h,d in pierna(x,q).items(): P[h]=dict(d=(.05*sg,d[1],d[2]))
    return P
def sentado(v):
    """v=0 Jesús (alza el pan); 1 atento, manos en la mesa; 2 mano al pecho; 3 inclinado hacia el centro; 4 manos juntas."""
    P={}
    for x,sg in(('L',1),('R',-1)):
        P|={f'upperleg01.{x}':dict(d=(.16*sg,-1,-.10)),f'upperleg02.{x}':dict(d=(.16*sg,-1,-.10)),f'lowerleg01.{x}':dict(d=(0,.10,-1)),f'lowerleg02.{x}':dict(d=(0,.10,-1)),f'foot.{x}':dict(d=(.1*sg,-1,-.45))}
    def b(x,u,l,w): 
        for h,d in((f'upperarm01.{x}',u),(f'upperarm02.{x}',u),(f'lowerarm01.{x}',l),(f'lowerarm02.{x}',l),(f'wrist.{x}',w)): P[h]=dict(d=d)
    if v==0:
        b('L',(.40,-.50,-.76),(-.58,-.78,.34),(-.30,-.90,.30)); b('R',(-.40,-.50,-.76),(.58,-.78,.34),(.30,-.90,.30)); P['neck03']=dict(r=((1,0,0),6)); P['head']=dict(r=((1,0,0),8))
    if v==1:
        P['spine03']=dict(r=((1,0,0),9)); b('L',(.35,-.55,-.76),(-.45,-.88,-.02),(-.3,-.95,-.1)); b('R',(-.35,-.45,-.82),(.25,-.95,.02),(.1,-.98,-.12)); P['neck03']=dict(r=((0,0,1),18)); P['head']=dict(r=[((0,0,1),22),((1,0,0),3)])
    if v==2:
        P['spine03']=dict(r=((1,0,0),4)); b('L',(.40,-.30,-.86),(-.86,-.45,.42),(-.9,-.1,.35)); b('R',(-.38,-.45,-.80),(.30,-.95,.0),(.2,-.97,-.1)); P['neck03']=dict(r=((0,0,1),24)); P['head']=dict(r=[((0,0,1),24),((0,1,0),6)])
    if v==3:
        P['spine04']=dict(r=((1,0,0),12)); P['spine03']=dict(r=[((1,0,0),12),((0,0,1),8)]); b('L',(.25,-.75,-.60),(-.2,-.97,.02),(0,-.98,-.12)); b('R',(-.45,-.55,-.70),(.75,-.62,.18),(.7,-.6,.1)); P['neck03']=dict(r=[((0,0,1),20),((1,0,0),-6)]); P['head']=dict(r=[((0,0,1),26),((1,0,0),-8)])
    if v==4:
        P['spine03']=dict(r=((1,0,0),7)); b('L',(.38,-.62,-.70),(-.62,-.62,.48),(-.45,-.45,.75)); b('R',(-.38,-.62,-.70),(.62,-.62,.48),(.45,-.45,.75)); P['neck03']=dict(r=((1,0,0),12)); P['head']=dict(r=[((1,0,0),14),((0,0,1),12)])
    return P
def resucitado():
    P={'neck03':dict(r=((1,0,0),-2))}
    for x,s in(('L',1),('R',-1)):
        P|={f'upperarm01.{x}':dict(d=(.42*s,-.10,-1)),f'upperarm02.{x}':dict(d=(.42*s,-.12,-1)),f'lowerarm01.{x}':dict(d=(.50*s,-.50,-.80)),f'lowerarm02.{x}':dict(d=(.52*s,-.52,-.78)),f'wrist.{x}':dict(d=(.5*s,-.5,-.75)),
            f'upperleg01.{x}':dict(d=(.05*s,0,-1)),f'upperleg02.{x}':dict(d=(.05*s,0,-1)),f'lowerleg01.{x}':dict(d=(.03*s,.05,-1)),f'lowerleg02.{x}':dict(d=(.03*s,.05,-1))}
    return P
def ecce():
    P={'neck01':dict(r=((1,0,0),8)),'neck03':dict(r=[((1,0,0),7),((0,1,0),-5)]),'head':dict(r=[((1,0,0),9),((0,1,0),-6),((0,0,1),-8)]),'spine01':dict(r=((1,0,0),4))}
    for x,s in(('L',1),('R',-1)): P|={f'upperarm01.{x}':dict(d=(.16*s,-.12,-1)),f'upperarm02.{x}':dict(d=(.14*s,-.15,-1)),f'lowerarm01.{x}':dict(d=(-.35*s,-.7,-.55)),f'lowerarm02.{x}':dict(d=(-.35*s,-.7,-.55))}
    return P
