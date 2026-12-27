# las poses de Juan y la Magdalena (iguales que en dolientes.py), para ponerles el pelo
def _b(P,u,l,w):
    for x,s in(('L',1),('R',-1)):
        for h,d in((f'upperarm01.{x}',u),(f'upperarm02.{x}',u),(f'lowerarm01.{x}',l),(f'lowerarm02.{x}',l),(f'wrist.{x}',w)): P[h]=dict(d=(d[0]*s,d[1],d[2]))
    return P
def pie(cab,giro=0,incl=0,u=(.12,-.40,-1),l=(-.42,-.62,.72),w=(-.35,-.25,.95),dob=0):
    P={'spine03':dict(r=((1,0,0),incl)),'neck01':dict(r=[((1,0,0),cab*.4),((0,0,1),giro*.4)]),'neck03':dict(r=[((1,0,0),cab*.3),((0,0,1),giro*.3)]),'head':dict(r=[((1,0,0),cab*.3),((0,0,1),giro*.3)])}
    for x,s in(('L',1),('R',-1)): P|={f'upperleg01.{x}':dict(d=(.05*s,-.05-dob,-1)),f'upperleg02.{x}':dict(d=(.05*s,-.05-dob,-1)),f'lowerleg01.{x}':dict(d=(.03*s,.06+dob,-1)),f'lowerleg02.{x}':dict(d=(.03*s,.06+dob,-1))}
    return _b(P,u,l,w)
def rodillas(cab=22):
    P=pie(cab,0,24,(.18,-.80,-.42),(-.20,-.86,.42),(-.1,-.5,.8))
    for x,s in(('L',1),('R',-1)): P|={f'upperleg01.{x}':dict(d=(.10*s,-.18,-1)),f'upperleg02.{x}':dict(d=(.10*s,-.18,-1)),f'lowerleg01.{x}':dict(d=(.02*s,1,-.16)),f'lowerleg02.{x}':dict(d=(.02*s,1,-.16)),f'foot.{x}':dict(d=(0,.55,-1))}
    P['spine04']=dict(r=((1,0,0),10)); return P
JUAN=pie(-24,0,-4,(.14,-.30,-1),(-.45,-.75,.10),(-.6,-.6,.1)); MAGDALENA=rodillas(26)
