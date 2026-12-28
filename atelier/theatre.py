"""Theatre de papier : decors et pieces (feuilles, tiges, fleurs) communes a toutes les cartes. Reperes en 360x620."""
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from cairotools import *; from plante import *
W,H,S=1080,1860,3
GR=noise(W,H,3.2,5,2)-.5; GR2=noise(W,H,70,6,3)-.5; T=np.linspace(0,1,40)
def s3(P): return np.asarray(P,float)*S
def h2b(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (4,2,0))
MASQUE=[None]  # zones couvertes par la plante, pour n'allumer que les fenetres visibles
def put(im,f,dy=5,sg=9,op=.42,dx=2,col=(58,28,52)):
    c=C(W,H); f(c); p=c.np(); a=p[...,3]; MASQUE[0]=None if MASQUE[0] is None else np.maximum(MASQUE[0],a); im=shadow(im,a,int(dx*S/2),int(dy*S/2),sg*S/2.2,op,col)
    q=p.astype(np.float32); q[...,:3]=np.clip(q[...,:3]*(1+.10*GR[...,None]+.10*GR2[...,None]),0,255)
    A=a.astype(np.float32)/255; hi=np.clip(A-np.roll(np.roll(A,3,0),2,1),0,1); lo=np.clip(A-np.roll(np.roll(A,-3,0),-2,1),0,1)
    q[...,:3]=np.clip(q[...,:3]+hi[...,None]*46-lo[...,None]*26*A[...,None],0,255); q[...,:3]=np.minimum(q[...,:3],a[...,None]); return over(im,q.astype(np.uint8))
# ambiances : ciel (haut->bas), anneaux de la lune, plans (loin, milieu, pres), cadre, feuillage du cadre, etoiles
AMB={'crepuscule':(['#78689e','#be8eba','#ecb0ba','#fad6c0','#fad6be'],['#cda0c0','#dfb3c2','#f0cbc4','#fff1d8'],['#c596bf','#9470ac','#6b508f'],'#33234f','#4a3670','#ffe3a6'),
 'aube':(['#5f7fa6','#8fb0c4','#d9cdb4','#f6d9a8','#f8cf9c'],['#9dbccb','#c4d0c4','#ecdcb8','#fff4d6'],['#a9b9b4','#7f9a9c','#5b7a83'],'#23404f','#365a6b','#fff0b8'),
 'hiver':(['#5a6aa8','#8c9bd0','#b9c3e6','#dcdff2','#e6e2f0'],['#a3b0dd','#bcc8e9','#d7def3','#fbfaff'],['#a7b2da','#7d8bc0','#5b68a0'],'#26305e','#3b4884','#fff3c4'),
 'ete':(['#3f78b4','#7aa9d2','#bcd6de','#f3e8bc','#f9dc9a'],['#8bb5d8','#b3d0dc','#e8e0b6','#fff1b4'],['#a3c0b0','#74a198','#4f8088'],'#1c3d63','#2e5a86','#fff3b0'),
 'nuit':(['#16324a','#1f4c5c','#2f6e70','#5c9a86','#8dbd96'],['#28586a','#397a7c','#5fa08d','#d9ecbf'],['#3f7f7c','#2c5f68','#214a57'],'#12263a','#22425a','#e2f0a8'),
 'braise':(['#4a2348','#7c3350','#b95450','#e08a5c','#eeb070'],['#94405a','#bf5c56','#de8a62','#ffe0a4'],['#a9505c','#7c3a58','#5c2c50'],'#2b1533','#4a2550','#ffd98a')}
def hill(y,amp,seed,per=2.2):
    x=np.linspace(-10,370,90); r=np.random.default_rng(seed); p=r.uniform(0,6.3,3); yy=y+amp*(np.sin(x/360*per*math.pi+p[0])+.45*np.sin(x/360*per*2.3*math.pi+p[1])); return np.vstack([np.stack([x,yy],1),[(380,640),(-20,640)]]),x,yy
def rect(x,y,w,h): return s3([(x,y),(x+w,y),(x+w,y+h),(x,y+h)])
FEN={'colline':[(247.5,8),(260,8)],'ville':[],'mur':[]}
def fenetres(scene):
    if scene=='colline': y=np.interp(302,*hill(456,10,8,2.7)[1:])+4; return [(302+w-3.2,y-10.5,6.4,7.5) for w in (-6.5,6)]
    if scene=='ville': return [(39,447,6,9),(51,447,6,9),(296,452,6,9),(309,452,6,9),(321,470,6,9),(39,466,6,9)]
    if scene=='canal': return [(39,381,6,9),(51,381,6,9),(296,386,6,9),(309,386,6,9),(39,400,6,9)]
    return [(40,352,5,7),(52,352,5,7),(318,356,5,7)]
def onde(y,a,col,cl,ph=0):
    def f(c):
        x=np.linspace(-10,370,260); yy=y-a*np.abs(np.sin(x/19+ph)); c.fill(s3(np.vstack([np.stack([x,yy],1),[(380,640),(-20,640)]])),col); c.line(s3(np.stack([x,yy+5],1)),cl,1.8,.55)
    return f
def decor(scene,amb,mc=(180,186)):
    sky,ring,plan,cad,cadf,et=AMB[amb]; n=len(sky); yy=np.linspace(0,1,H); im=np.stack([np.interp(yy,[0,.28,.55,.8,1],[h2b(c)[k] for c in sky]) for k in range(3)],1)[:,None,:].repeat(W,1).astype(np.float32)
    im=np.clip(im*(1+.07*GR[...,None]+.08*GR2[...,None]),0,255).astype(np.uint8)
    for r,col in zip((158,130,103,77),ring): im=put(im,lambda c:c.circ((mc[0]*S,mc[1]*S),r*S,col),4,9,.26)
    if scene=='colline':
        P,_,_=hill(424,9,3); im=put(im,lambda c:c.fill(s3(P),plan[0]),4,9,.30); P2,x2,y2=hill(456,10,8,2.7)
        def l2(c):
            c.fill(s3(P2),plan[1])
            for x,h,w in ((40,30,11),(52,40,14),(66,28,11),(296,34,12),(310,46,15),(326,34,12),(341,26,10)):
                y=np.interp(x,x2,y2)+4
                for k in range(3): yb=y-h*(.18+.27*k); ww=w*(1-.24*k); c.fill(s3([(x-ww,yb),(x+ww,yb),(x,yb-h*.46)]),plan[1])
                c.fill(rect(x-1.5,y-h*.3,3,h*.3+2),plan[1])
        im=put(im,l2,4,9,.34); P3,x3,y3=hill(486,8,21,2.1)
        def l3(c):
            c.fill(s3(P3),plan[2])
        def l25(c):
            x=302; y=np.interp(x,x2,y2)+4; c.fill(rect(x-15,y-15,30,30),plan[2]); c.fill(s3([(x-20,y-13),(x+20,y-13),(x+4,y-36),(x-3,y-36)]),cadf); c.fill(rect(x+7,y-41,5,17),cadf)
        im=put(im,l25,4,7,.36); im=put(im,l3,5,9,.40)
    else:
        dy={'ville':0,'mur':-86,'canal':-66}[scene]
        def loin(c):  # clocher octogonal de Saint-Sernin et toits
            c.fill(rect(-5,436+dy,370,220),plan[0]); x=286; b=436+dy
            for k in range(5):
                w=26-k*4.2; y=b-14*(k+1); c.fill(rect(x-w/2,y,w,15),plan[0])
                for j in range(3): c.circ(((x-w/2+w*(j+.5)/3)*S,(y+6)*S),w*.085*S,plan[1]); c.fill(rect(x-w/2+w*(j+.5)/3-w*.085,y+6,w*.17,6),plan[1])
            c.fill(s3([(x-5,b-70),(x+5,b-70),(x,b-104)]),plan[0])
            for x,w,h in ((0,40,22),(44,50,34),(98,38,18),(140,54,28),(200,44,20),(318,50,26)): c.fill(rect(x,436+dy-h,w,h+3),plan[0]); c.fill(s3([(x-3,436+dy-h),(x+w+3,436+dy-h),(x+w/2,436+dy-h-9)]),plan[0])
        im=put(im,loin,4,9,.30)
        def maisons(c):
            for x,w,y in ((-6,34,462),(28,38,438),(66,30,456),(96,46,470),(142,34,458),(176,42,472),(218,32,460),(250,38,468),(288,42,442),(330,40,458)):
                y+=dy; c.fill(rect(x,y,w,200),plan[1]); c.fill(s3([(x-3,y+1),(x+w+3,y+1),(x+w-3,y-8),(x+3,y-8)]),cadf)
        im=put(im,maisons,4,9,.36)
        if scene=='ville':
            def trot(c):
                c.fill(rect(-5,492,370,60),plan[2]); c.fill(rect(-5,492,370,5),cadf)
                for i,x in enumerate(range(-20,380,46)): c.line(s3([(x+20,497),(x-6,540)]),cadf,2.2,.7)
                c.line(s3([(-5,515),(365,515)]),cadf,2.2,.7)
            im=put(im,trot,5,9,.42)
        elif scene=='canal':
            for y,a,t,ph,op in ((420,4,.30,0,.34),(446,5,.62,.9,.38),(478,6,1,.4,.42)): k=mix(plan[1],plan[2],t); im=put(im,onde(y,a,k,mix(k,'#ffffff',.5),ph),5,9,op)
        else:
            br='#b8707c' if amb in('crepuscule','aube','hiver','ete') else ('#7d4458' if amb=='nuit' else '#a4565a')
            def mur(c):
                c.fill(rect(-5,392,370,170),br); j=mix(br,'#ffffff',.22); rg=np.random.default_rng(4)
                for r in range(12):
                    y=402+r*12.5
                    for k in range(-1,14): x=k*30+(15 if r%2 else 0)+rg.uniform(-1,1); c.fill(rect(x,y,27.5,10),mix(br,'#ffffff' if rg.random()>.5 else '#3a1838',rg.uniform(.02,.16)))
                c.fill(rect(-5,384,370,14),mix(br,'#fff0d8',.45)); c.fill(rect(-5,396,370,3),mix(br,'#2a1030',.4))
            im=put(im,mur,5,10,.46)
    def vit(c):
        for x,y,w,h in fenetres(scene): c.fill(rect(x,y,w,h),mix(cad,plan[2],.35)); c.line(s3([(x+w/2,y),(x+w/2,y+h)]),plan[2],1.6); c.line(s3([(x,y+h/2),(x+w,y+h/2)]),plan[2],1.6)
    c=C(W,H); vit(c); return over(im,c.np())
def mix(a,b,t): A,B=h2b(a),h2b(b); return '#%02x%02x%02x'%tuple(int(round(A[k]*(1-t)+B[k]*t)) for k in (2,1,0))
def allume(scene,plan2='#573f7a'):
    c=C(W,H); g=np.zeros((H,W),np.uint8)
    for x,y,w,h in fenetres(scene): c.fill(rect(x,y,w,h),'#ffd884'); c.line(s3([(x+w/2,y),(x+w/2,y+h)]),plan2,1.8); c.line(s3([(x,y+h/2),(x+w,y+h/2)]),plan2,1.8); cv2.circle(g,(int((x+w/2)*S),int((y+h/2)*S)),int(9*S),255,-1)
    p=c.np().astype(np.float32); G=blur(g,22).astype(np.float32)/255*.62; ha=np.dstack([G*110,G*190,G*255,G*255]); out=p+ha*(1-p[...,3:]/255); a=out[...,3:]; out[...,:3]=np.where(a>0,out[...,:3]*255/np.maximum(a,1),0); return np.clip(out,0,255).astype(np.uint8)
def cadre(im,amb,seed=17):
    sky,ring,plan,cad,cadf,et=AMB[amb]; rg=np.random.default_rng(seed)
    def frame(c):
        g=c.c; g.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); g.rectangle(0,0,W,H); g.move_to(20*S,520*S); g.line_to(20*S,176*S); g.curve_to(20*S,70*S,92*S,22*S,180*S,20*S); g.curve_to(268*S,22*S,340*S,70*S,340*S,176*S); g.line_to(340*S,520*S)
        xs=np.linspace(340,20,60); yb=520+7*np.sin(xs/360*math.pi*5)
        for x,y in zip(xs,yb): g.line_to(x*S,y*S)
        g.close_path(); c.src(cad); g.fill(); g.set_fill_rule(cairo.FILL_RULE_WINDING)
        for (x,y,a,l) in ((22,506,-66,38),(338,506,246,38),(24,140,38,34),(336,140,142,34),(56,72,62,30),(304,72,118,30)):
            lf=leaf((x,y),math.radians(a),l,pairs=2,teeth=7,ratio=.46,veins=0)
            for q in lf['leaflets']: c.fill(s3(q['out']),cad); c.line(s3(q['mid'][20:-30]),cadf,1.8)
            c.line(s3(lf['rachis']),cad,4)
        for i in range(92):
            x=10+i*3.72+rg.uniform(-1.5,1.5); h=rg.uniform(8,20); b=rg.uniform(-9,9); q=bez(np.array([x,530]),np.array([x+b*.15,530-h*.6]),np.array([x+b,530-h]),np.linspace(0,1,12)); c.fill(s3(taper(q,2.6,.2)),cad)
    im=put(im,frame,8,13,.62,dx=3)
    def stars(c):
        for x,y,r in ((104,92,6.5),(256,92,6.5),(140,58,4.6),(220,58,4.6)):
            top=20+(abs(x-180)/160)**2.4*150*.55; c.line(s3([(x,top-4),(x,y-r)]),et,1.6,.8); c.fill(s3([(x+(r if i%2==0 else r*.44)*math.sin(math.pi*i/5),y-(r if i%2==0 else r*.44)*math.cos(math.pi*i/5)) for i in range(10)]),et)
    im=put(im,stars,4,6,.40)
    def r1(c):
        for s_ in (-1,1): c.fill(s3([(180+s_*124,556),(180+s_*158,560),(180+s_*147,575),(180+s_*158,592),(180+s_*124,588)]),'#e2bfa6')
    im=put(im,r1,3,5,.40)
    def r2(c): t=np.linspace(-1,1,60); up=np.stack([180+t*134,546+7*t*t],1); dn=np.stack([180+t[::-1]*134,586+7*t[::-1]**2],1); c.fill(s3(np.vstack([up,dn])),'#fff0d8')
    return put(im,r2,5,8,.50)
# --- pieces botaniques ---
def chaikin(P,n=2):
    P=np.asarray(P,float)
    for _ in range(n): Q=[P[0]]; [Q.extend([a*.75+b*.25,a*.25+b*.75]) for a,b in zip(P,P[1:])]; Q.append(P[-1]); P=np.array(Q)
    return P
def half(kind,L,R,crn=0,k=7):
    t=np.linspace(0,1,90)
    ab={'ovale':(.55,.75),'lance':(.8,.9),'spatule':(1.7,.35),'goutte':(.42,.95),'petale':(.62,.40)}
    if kind in ab:
        a,b=ab[kind]; w=t**a*(1-t)**b; w/=w.max()
        if kind=='spatule': w=np.maximum(w,.12*(t>0)*(1-t)**.2)
        return np.stack([t*L,R*w*(1-crn*np.abs(np.cos(k*math.pi*t))**3)],1)
    if kind=='coeur':
        P=chaikin([(0,0),(-.13,.10),(-.25,.30),(-.26,.55),(-.12,.82),(.12,.97),(.38,.93),(.62,.72),(.83,.38),(1,0)],3); q=P-[.36,0]; an=np.arctan2(q[:,1],q[:,0]); f=1-crn*np.abs(np.cos(k*an))**3*np.clip(P[:,1]*4,0,1); return (q*f[:,None]+[.36,0])*[L,R]
    pts={'lierre':[(-.08,0),(-.26,.20),(-.36,.44),(-.20,.66),(-.02,.72),(.10,1),(.24,.74),(.42,.56),(.62,.42),(1,0)],
         'fleche':[(0,0),(-.10,.10),(-.34,.40),(-.46,.62),(-.20,.60),(.02,.50),(.30,.56),(.60,.42),(.84,.18),(1,0)],
         'laiteron':[(0,.34),(.05,.46),(.12,.18),(.24,.20),(.29,.60),(.37,.24),(.48,.26),(.54,.86),(.64,.40),(.70,.42),(.74,1),(.88,.64),(1,0)],
         'lobe3':[(0,0),(.1,.35),(.34,.95),(.48,.52),(.62,.62),(.8,.36),(1,0)]}
    if kind in pts: return chaikin([(u*L,v*R) for u,v in pts[kind]],2 if kind not in('lierre','laiteron') else 1)
    if kind=='pissenlit':
        P=[(0,.05)]
        for i in range(k): u=.16+i*.62/k; w=.26+.62*(i+1)/k; P+=[(u+.045,.13),(u-.02,w),(u+.05,w*.62),(u+.085,.16)]
        P+=[(.80,.22),(.74,.92),(.86,.62),(1,0)]; return np.array([(u*L,v*R) for u,v in P])
    if kind=='senecon':
        P=[(0,.10)]
        for i in range(k): u=.06+i*.76/k; w=.5+.5*math.sin(math.pi*(i+.8)/(k+.6)); P+=[(u+.03,.17),(u+.02,w),(u+.06,w*.8),(u+.085,w*.97),(u+.10,.20)]
        P+=[(.88,.34),(.93,.20),(1,0)]; return chaikin([(u*L,v*R) for u,v in P],1)
def feuille(c,base,ang,L,R,kind='ovale',ca='#2f6f7e',cb='#3f8791',rib='#a9d3c4',crn=0,k=7,cv=0,veins=4,lw=1.6,vl=.75,pet=None,pc=None):
    a=math.radians(ang); P=half(kind,L,R,crn,k); base=np.asarray(base,float)
    if pet is not None: pet=np.asarray(pet,float); m=(pet+base)/2+np.array([-(base-pet)[1],(base-pet)[0]])*.12; c.fill(s3(taper(bez(pet,m,base,T),lw*1.5,lw)),pc or cb)
    def tr(Q):
        Q=np.asarray(Q,float); u,v=Q[...,0],Q[...,1]; th=a+cv*u/L; ux=u*np.cos(a+cv*u/L/2); uy=u*np.sin(a+cv*u/L/2); return np.stack([base[0]+ux-v*np.sin(th),base[1]+uy+v*np.cos(th)],-1)
    ax=np.stack([np.linspace(P[-1,0],P[0,0],30),np.zeros(30)],1)
    c.fill(s3(np.vstack([tr(P),tr(ax)])),ca); Q=P*[1,-1]; c.fill(s3(np.vstack([tr(Q),tr(ax)])),cb); c.line(s3(tr(ax[1:])),rib,lw*1.3)
    for i in range(veins):
        u0=L*(.08+.66*i/max(1,veins)); 
        for s_ in (1,-1):
            j=np.argmin(np.abs(P[:,0]-(u0+L*.20))+(P[:,1]<R*.12)*L); e=np.array([P[j,0],P[j,1]*vl]); c.line(s3(tr(np.array([[u0,0],[(u0+e[0])/2,e[1]*.42],e])*[1,s_])),rib,lw*.8,.75)
def tige(c,P,w0,w1,col):
    P=[np.asarray(p,float) for p in P]; q=bez(P[0],P[1],P[2],T) if len(P)==3 else bez3(*P,T); c.fill(s3(taper(q,w0,w1)),col); return q
def petale(c,o,ang,L,R,ca,cb=None,kind='goutte',**k): feuille(c,o,ang,L,R,kind,ca,cb or ca,mix(ca,'#ffffff',.25),veins=0,lw=.7,**k)
def larme(c,x,y,r,col): t=np.linspace(-.62,math.pi+.62,40); c.fill(s3([(x,y-r*2.3)]+[(x+r*math.cos(a),y+r*math.sin(a)) for a in t]),col); c.circ(((x-r*.32)*S,(y+r*.05)*S),r*.24*S,'#ffffff',.8)
def boule(c,x,y,r,col,hl='#ffffff'): c.circ((x*S,y*S),r*S,col); c.circ(((x-r*.32)*S,(y-r*.34)*S),r*.26*S,hl,.75)
