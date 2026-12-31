"""Planches du petit livre des plantes : repere 360 x 252 (couverture 360 x 187), sortie 1000 x 700 et vignette 180 x 180."""
from plantes7 import *
ENC='#33234f'; CR='#fff0d8'
def taille(w,h): th.W,th.H=w*S,h*S; th.GR=noise(w*S,h*S,3.2,5,2)-.5; th.GR2=noise(w*S,h*S,70,6,3)-.5
def fond(cols,lune=None,ring=None,R=96):
    n=len(cols); yy=np.linspace(0,1,th.H); im=np.stack([np.interp(yy,np.linspace(0,1,n),[h2b(c)[k] for c in cols]) for k in range(3)],1)[:,None,:].repeat(th.W,1).astype(np.float32); im=np.clip(im*(1+.07*th.GR[...,None]+.08*th.GR2[...,None]),0,255).astype(np.uint8)
    if lune:
        for f,col in zip((1.55,1.28,1.0,.74),ring): im=put(im,lambda c:c.circ((lune[0]*S,lune[1]*S),R*f*S,col),3,8,.24)
    return im
def ciel(amb,lune=(180,96),R=80): a=AMB[amb]; return fond(a[0],lune,a[1],R)
def bosse(y,amp,seed,per=2.2,L=252):
    x=np.linspace(-10,370,90); p=np.random.default_rng(seed).uniform(0,6.3,3); yy=y+amp*(np.sin(x/360*per*math.pi+p[0])+.45*np.sin(x/360*per*2.3*math.pi+p[1])); return np.vstack([np.stack([x,yy],1),[(380,L+20),(-20,L+20)]])
def terre(im,y,cols=('#a4706a','#8a5a60','#6f4656'),pas=(0,26,54),amp=3,seed=4):
    rg=R0(seed)
    for i,(d,col) in enumerate(zip(pas,cols)):
        def f(c,d=d,col=col,i=i):
            c.fill(s3(bosse(y+d,amp,seed+i,2.4)),col)
            for _ in range(16): px,py=rg.uniform(0,360),y+d+rg.uniform(9,60); c.fill(s3(chaikin([(px-3,py),(px,py-2.4),(px+4,py-.6),(px+2,py+2.4),(px-2,py+2)],2)),mix(col,'#ffffff' if rg.random()>.5 else '#2a1030',.16))
        im=put(im,f,3,7,.30)
    return im
def txt(c,x,y,t,s=14,col=ENC,al=.5,font='Macondo Swash Caps'):
    g=c.c; g.select_font_face(font); g.set_font_size(s*S); e=g.text_extents(t); g.move_to(x*S-(e[2]*al+e[0]),y*S); c.src(col); g.show_text(t)
def nums(L,r=10.5):
    def f(c):
        for n,(x,y,*q) in enumerate(L,1):
            for (a,b) in q: c.line(s3([(x,y),(a,b)]),CR,3.4); c.line(s3([(x,y),(a,b)]),ENC,1.7); c.circ((a*S,b*S),2.1*S,ENC)
        for n,(x,y,*q) in enumerate(L,1): c.circ((x*S,y*S),(r+1.6)*S,CR); c.circ((x*S,y*S),r*S,ENC); txt(c,x,y+5.2,str(n),15,CR)
    return f
def racines(c,x,y,L,col='#f4e2c4',n=6,w=4.6,sd=1):
    rg=R0(sd); q=tige(c,((x,y),(x+rg.uniform(-5,5),y+L*.5),(x+rg.uniform(-4,4),y+L)),w,.8,col)
    for i in range(n):
        s_=1 if i%2 else -1; j=int(5+i*30/n); p=q[j]; l=L*(.62-.05*i); t=tige(c,(p,(p[0]+s_*l*.55,p[1]+l*.12),(p[0]+s_*l*.8,p[1]+l*.50)),w*.42,.6,col); [c.line(s3([t[k],t[k]+[s_*l*.10*z,l*.16]]),col,1.2) for k in (14,22,30) for z in (-1,1.4)]
def goutte(c,x,y,r,col='#5a9bd6'): c.fill(s3([(x,y-r*2.1)]+[(x+r*math.cos(t),y+r*math.sin(t)) for t in np.linspace(-.6,math.pi+.6,30)]),col); c.circ(((x-r*.3)*S,(y+r*.1)*S),r*.26*S,'#ffffff',.85)
def fleche(c,P,col,w=5):
    q=bez(*[np.array(p,float) for p in P],np.linspace(0,1,30)); c.line(s3(q[:-2]),col,w); d=unit(math.atan2(*(q[-1]-q[-4])[::-1])); o=np.array([-d[1],d[0]]); c.fill(s3([q[-1]+d*w*1.1,q[-1]-d*w*1.2+o*w*1.25,q[-1]-d*w*1.2-o*w*1.25]),col)
def abeille(c,x,y,k=1,s_=1,a=0):
    R_=np.array([[math.cos(r_(a)),-math.sin(r_(a))],[math.sin(r_(a)),math.cos(r_(a))]]); f=lambda P:s3([np.array([x,y])+R_@np.array([s_*u*k,v*k]) for u,v in P]); el=lambda cx,cy,rx,ry:f([(cx+rx*math.cos(t),cy+ry*math.sin(t)) for t in np.linspace(0,6.283,40)])
    [c.fill(el(-2+d,-9,5.5,9),'#ffffff',.82) for d in (-4,4)]; c.fill(el(0,0,12,7.6),'#f0b52e'); [c.fill(f([(u-1.7,-7),(u+1.7,-7),(u+1.7,7),(u-1.7,7)]),'#3a2436') for u in (-5.6,-.2,5)]; c.fill(el(12,-1,5,5),'#3a2436'); c.circ((*f([(13.6,-2)])[0],),1.1*k*S,'#ffffff'); [c.line(f([(13,-5),(17+z,-11)]),'#3a2436',1.6) for z in (0,3)]
def papillon(c,x,y,k,ca,cb,a=0):
    for s_ in (-1,1): feuille(c,(x-3*k*math.sin(r_(a)),y+3*k*math.cos(r_(a))),-90+a+s_*122,17*k,8.6*k,'petale',mix(ca,'#3a1c30',.18),ca,'#fff4d8',veins=2); feuille(c,(x,y),-90+a+s_*56,25*k,11.5*k,'spatule',ca,cb,'#fff4d8',veins=3); e=np.array([x,y])+unit(r_(-90+a+s_*56))*19*k; c.circ((e[0]*S,e[1]*S),2.6*k*S,'#fff4d8',.95)
    feuille(c,(x-10*k*math.sin(r_(a)),y+10*k*math.cos(r_(a))),-90+a,21*k,2.4*k,'ovale','#3a2436','#5a3a4e','#5a3a4e',veins=0); [c.line(s3([(x+9*k*math.sin(r_(a)),y-9*k*math.cos(r_(a))),(x+18*k*math.sin(r_(a+s_*22)),y-18*k*math.cos(r_(a+s_*22)))]),'#3a2436',1.5) for s_ in (-1,1)]
def haricot(c,x,y,k=1,a=0,ouvert=False):
    f=lambda P:s3([np.array([x,y])+np.array([[math.cos(r_(a)),-math.sin(r_(a))],[math.sin(r_(a)),math.cos(r_(a))]])@(np.array(p)*k) for p in P]); P=chaikin([(-15,2),(-13,-8),(0,-11),(13,-8),(15,2),(9,9),(3,5),(-3,5),(-9,9),(-15,2)],3); c.fill(f(P),'#a8483e'); c.fill(f(chaikin([(-11,-3),(-7,-7),(3,-8),(6,-6),(-4,-4),(-9,0)],2)),'#d88a72'); c.fill(f(chaikin([(-3,4),(0,2),(3,4),(0,6)],2)),'#fbe9d0')
# ---------- niveau 1
def parties():
    im=ciel('ete',(180,84),78); im=terre(im,174)
    def l1(c): racines(c,180,176,64,n=7,w=6)
    def l2(c):
        q=tige(c,((180,182),(174,120),(180,56)),7,5,'#5f9a5a'); tige(c,(q[17],(230,112),(262,92)),4.4,3.6,'#5f9a5a'); feuille(c,q[13],-154,86,25,'ovale',*G2,veins=5,lw=2); feuille(c,q[8],-24,82,23,'ovale',*G3,veins=5,lw=2); feuille(c,q[25],-128,44,13,'ovale',*G3,veins=3)
    def l3(c):
        fleur5(c,180,52,34,.56,'#d6598f','#f29abf',co='#f4c64a',cr=.26,nerv='#a83a72'); [boule(c,180+7*math.cos(t),52+7*math.sin(t),2,'#d98a1e') for t in np.linspace(0,5.6,8)]
        c.circ((272*S,102*S),27*S,'#c92f33'); c.circ((272*S,102*S),22.5*S,'#fbd2b4'); c.circ((272*S,102*S),11*S,'#f4b48e'); [feuille(c,(272+4*math.cos(t),102+4*math.sin(t)),math.degrees(t),10,3.4,'goutte','#6a3a2a','#8f5a42','#8f5a42',veins=0) for t in np.linspace(-1.57,3.46,5)]; [feuille(c,(268,78),a,13,4,'lance',*G2,veins=0) for a in (-150,-110,-60,-20)]
    im=put(im,l1,2,4,.34); im=put(im,l2,4,7,.40); im=put(im,l3,4,7,.42); return put(im,nums([(236,214,(196,206)),(146,142,(174,138)),(62,86,(108,100)),(118,30,(152,42)),(322,70,(294,86)),(312,136,(279,110))]),2,4,.4),(180,86,150)
def fleur():
    im=ciel('crepuscule',(180,104),92)
    def l0(c): [feuille(c,(180,200),a,l,R,'petale','#d987b4','#e8a6c8','#f8d6e6',veins=3,lw=1.6) for a,l,R in ((-112,162,40),(-68,162,40))]
    def l1(c): [feuille(c,(180,204),a,l,17,'goutte',*G2,veins=3,cv=v,lw=1.8) for a,l,v in ((-178,84,-.55),(-2,84,.55))]; tige(c,((180,262),(181,230),(180,204)),12,14,'#5f9a5a')
    def l2(c): [feuille(c,(180,200),a,l,R,'petale','#c2588f','#dc7fae','#f6c8de',veins=4,lw=1.8,cv=v) for a,l,R,v in ((-160,158,40,.25),(-20,158,40,-.25))]
    def l3(c):
        for s_ in (-1,1):
            for x,y in ((74,96),(50,74),(26,64)):
                e=(180+s_*x,y); tige(c,((180+s_*10,196),(180+s_*x*.9,160),e),3.4,2.6,'#fbe9d0'); feuille(c,(e[0]-9,e[1]-1),0,18,6.4,'ovale','#e8a92c','#f7cc55','#fff0b0',veins=0); [c.circ(((e[0]+d)*S,(e[1]+z)*S),1.4*S,'#ffe99a') for d,z in ((-7,-6),(0,-8),(7,-5),(4,7),(-4,6))]
        # Grains de pollen détachés, assez grands pour la flèche n° 4.
        for x,y,r in [(240,64,3.8),(234,60,2.4),(245,69,2.1)]:
            c.circ((x*S,y*S),r*S,'#ffe690')
            c.circ(((x-.6)*S,(y-.7)*S),r*.48*S,'#fff8c4')
    def l4(c):
        feuille(c,(180,212),-90,62,23,'goutte','#4f8f55','#6fae66','#cfe8a8',veins=0); feuille(c,(180,207),-90,44,14.5,'goutte','#dff0b8','#eef8d2','#cfe8a8',veins=0); [boule(c,180+d,y,4.6,'#ffffff','#ffffff') or c.circ(((180+d)*S,y*S),4.6*S,'#b9c98a',1,1.6) for d,y in ((-6,196),(6,196),(-6,185),(6,185),(0,174))]; tige(c,((180,156),(180,110),(180,66)),7,5,'#7fb56e'); [petale(c,(180,68),a,17,6.4,'#8fbf6a','#b9dc90','petale') for a in (-150,-90,-30)]; [c.circ((x*S,y*S),2*S,'#f7cc55') for x,y in ((168,58),(176,50),(186,52),(193,60),(181,60))]
    for f in (l0,l1,l2,l3,l4): im=put(im,f,4,8,.40)
    return put(im,nums([(64,226,(104,212)),(30,146,(58,154)),(81,43,(133,101),(125,74)),(268,36,(240,64)),(214,30,(184,64)),(286,214,(200,196)),(244,232,(187,197)),(261,126,(180,119))]),2,4,.4),(180,112,176)
def cerise(c,x,y,r,coupe=False):
    c.circ((x*S,y*S),r*S,'#c4262f'); c.circ(((x-r*.35)*S,(y-r*.38)*S),r*.22*S,'#ffffff',.6)
    if coupe: c.circ((x*S,y*S),r*.88*S,'#f2a08a'); feuille(c,(x,y+r*.52),-90,r*1.05,r*.42,'ovale','#a87a52','#c49a6e','#e2c49c',veins=0); feuille(c,(x,y+r*.32),-90,r*.66,r*.24,'ovale','#fff0d8','#fffaf0','#e2c49c',veins=0)
def fruit():
    im=ciel('aube',(180,120),84); BR='#7a5648'
    def l1(c):
        q=tige(c,((-10,44),(110,10),(250,58),(372,24)),11,8,BR)
        for x,j in ((50,7),(134,15),(222,24),(306,32)): tige(c,(q[j],((q[j][0]+x)/2+6,q[j][1]+30),(x,96)),3,2.6,'#7fa35e')
        for j,a,l in ((3,60,44),(11,-62,40),(19,-70,42),(28,-58,42),(36,70,44)): feuille(c,q[j],a,l,13,'ovale',*G2,crn=.10,k=9,veins=4)
    def fl(c,x,y,r,L=range(5)): [petale(c,(x,y),-90+72*i,r,r*.52,'#f3d6e4','#ffffff','petale') for i in L]; c.circ((x*S,y*S),r*.20*S,'#a9c46a'); [(c.line(s3([(x,y),(x+r*.55*math.cos(t),y+r*.55*math.sin(t))]),'#ffffff',1.6),c.circ(((x+r*.58*math.cos(t))*S,(y+r*.58*math.sin(t))*S),1.9*S,'#e8a92c')) for t in np.linspace(0,5.8,12)]
    def l2(c):
        fl(c,50,122,34); fl(c,134,112,24,(1,)); [petale(c,(x,y),a,20,10,'#f3d6e4','#ffffff','petale') for x,y,a in ((106,160,20),(150,178,70),(122,204,-30),(166,150,120))]; boule(c,134,112,8,'#7fae4e','#e6f4c0')
        boule(c,222,116,16,'#8fb552','#eef8c8'); c.line(s3([(222,131),(224,142)]),'#8a5a4a',2); cerise(c,306,130,36,True)
    im=put(im,l1,4,8,.42); im=put(im,l2,4,8,.42); im=put(im,lambda c:abeille(c,72,100,1.15,-1,18),3,5,.4)
    return put(im,nums([(50,184),(134,234),(222,170),(306,196)]),2,4,.4),(90,120,150)
def graine():
    im=ciel('crepuscule',(180,70),74); im=terre(im,132,pas=(0,38,76)); B='#f6e6c8'
    def l1(c):
        haricot(c,40,170,1.15,-12); [goutte(c,x,y,4) for x,y in ((18,152),(62,150),(24,192),(60,194))]
        haricot(c,108,166,1.15,-20); tige(c,((108,172),(104,190),(112,210)),4.6,1.4,B)
        tige(c,((186,226),(182,196),(176,160)),1.6,6,B); racines(c,184,190,40,B,4,3,2); tige(c,((176,164),(172,118),(192,118),(194,140)),7,7,'#cfe0a0'); haricot(c,196,146,1.05,70)
        racines(c,252,140,82,B,6,4.6,3); tige(c,((252,144),(250,110),(254,82)),7,6,'#9fc47a'); racines(c,322,140,92,B,8,5.4,4); tige(c,((322,144),(318,100),(322,40)),7,5,'#7fb06a')
    def l2(c):
        for s_ in (-1,1): feuille(c,(254,84),-90+s_*62,33,13,'ovale','#8fb56a','#b4d48c','#e6f4c4',veins=0); feuille(c,(320,104),-90+s_*98,21,7,'ovale','#a9b46a','#c4cc8c','#e6ecb8',veins=0); feuille(c,(322,46),-90+s_*58,42,19,'coeur',*(G2 if s_<0 else G3),veins=4)
        feuille(c,(254,82),-90,18,6,'ovale',*G3,veins=0); feuille(c,(322,42),-90,20,6,'ovale',*G3,veins=1)
    im=put(im,l1,2,5,.36); im=put(im,l2,4,7,.4); return put(im,nums([(40,232),(112,232),(166,232),(228,232),(292,232)]),2,4,.4),(286,96,150)
def renard(c,x,y,k=1):
    f=lambda P,n=3:s3([(x+u*k,y+v*k) for u,v in chaikin(P,n)]); O='#d8743a'; O2='#ee9a58'
    c.fill(f([(-46,-4),(-76,-22),(-98,-10),(-92,8),(-66,10),(-44,8),(-46,-4)]),O); c.fill(f([(-84,-18),(-99,-10),(-93,8),(-82,8),(-90,-4)]),CR)
    [c.fill(f([(u,8),(u+9,8),(u+7,40),(u+1,40)],1),'#5a3040') for u in (-40,-28,16,28)]; c.fill(f([(-50,0),(-40,-16),(0,-20),(34,-22),(44,-6),(38,14),(0,18),(-40,16),(-50,0)]),O); c.fill(f([(-34,8),(0,12),(34,8),(30,17),(0,19),(-34,17)]),O2)
    c.fill(f([(30,-8),(34,-30),(56,-40),(74,-30),(94,-20),(72,-10),(48,-2),(30,-8)]),O); c.fill(f([(52,-14),(72,-24),(94,-20),(72,-10),(52,-6)]),CR); [c.fill(f(P,1),q) for P,q in (([(42,-34),(40,-58),(56,-38)],O),([(54,-38),(58,-60),(68,-34)],O),([(57,-40),(59,-53),(64,-37)],'#5a3040'))]; c.circ(((x+68*k)*S,(y-27*k)*S),2.3*k*S,'#1c1020'); c.circ(((x+93*k)*S,(y-20*k)*S),3.2*k*S,'#1c1020')
def voyages():
    im=ciel('crepuscule',(196,92),82); im=put(im,lambda c:c.fill(s3(bosse(176,7,3)),'#b98ab4'),3,8,.3); im=put(im,lambda c:c.fill(s3(bosse(204,5,8,2.7)),'#7a5a94'),3,8,.34)
    def para(c,x,y,k,a): e=np.array([x,y])+unit(r_(a))*-15*k; c.line(s3([(x,y),e]),'#fffaf0',1.3); [c.line(s3([(x,y),(x+11*k*math.cos(r_(a+d)),y+11*k*math.sin(r_(a+d)))]),'#ffffff',1.5) for d in range(-75,76,15)]; feuille(c,e,a+180,7*k,1.7*k,'ovale','#6a4a3a','#8f6a52',veins=0)
    def l1(c): tige(c,((46,214),(40,180),(48,148)),4,3.4,'#8fae72'); [feuille(c,(46,214),a,36,8,'pissenlit',*G2,k=3,veins=0) for a in (-165,-140,-40,-15)]
    def l2(c): aigrette(c,48,136,25); [para(c,*p) for p in ((86,92,1.2,-60),(118,60,1.3,-80),(150,96,1.1,-50),(158,36,1.2,-70),(82,44,1.1,-85),(196,62,1.0,-60))]
    def l3(c):
        q=tige(c,((372,34),(320,54),(258,48)),7,3,'#7a5648'); [feuille(c,q[j],a,28,9,'ovale',*G3,veins=3) for j,a in ((8,60),(18,-60),(28,64),(38,170))]; [(c.line(s3([(q[j][0],q[j][1]),(q[j][0]+d,q[j][1]+15)]),'#7a5648',1.6),boule(c,q[j][0]+d,q[j][1]+19,5.4,'#d8352f')) for j,d in ((12,-4),(12,7),(33,-5),(33,6))]
    def l4(c): renard(c,140,188,.82); [burr(c,x,y,4.4) for x,y in ((112,178),(127,185),(148,176),(164,183),(99,186))]
    def l5(c):
        tige(c,((300,236),(296,204),(300,178)),4,3.4,'#a9bf8a'); feuille(c,(300,232),-150,44,25,'coeur','#4a866c','#74a88a','#e4f4dc',veins=3); feuille(c,(300,232),-24,42,24,'coeur','#5a9478','#86b89a','#eef8e4',veins=3); u=unit(r_(-40)); p=np.array([304,170.]); feuille(c,p,-40,42,12,'ovale','#7f9f5a','#a5c078','#eef8d0',veins=0); [c.circ(((p+u*42*t+[0,d])[0]*S,(p+u*42*t+[0,d])[1]*S),1.3*S,'#f4fae0') for t in (.25,.45,.65,.8) for d in (-4,2)]
        for i in range(30): t=i/30; a=r_(-158+((i*37)%30-15)*1.0); q=p+unit(a)*(8+t*62)+[0,t*t*30]; c.circ((q[0]*S,q[1]*S),(2.6-1.2*t)*S,'#eefaf6',.95); (i%5==2) and feuille(c,q,math.degrees(a),8,2.8,'ovale','#4a2f2a','#7a5244',veins=0)
    def l6(c):
        for i,x in enumerate((58,96,134,172)):
            y=236+math.sin(i)*1.5; [c.circ(((x+d)*S,y*S),r*S,'#2a1626') for d,r in ((-6,4),(0,2.8),(5.5,3.4))]; [c.line(s3([(x+d,y),(x+d+z,y+6)]),'#2a1626',1.4) for d in (-3,0,3) for z in (-3,3)]; feuille(c,(x-2,y-8),0,12,3.8,'ovale','#a8764e','#cfa075',veins=0); c.circ(((x+11)*S,(y-8)*S),2.4*S,'#fff6e0')
    for f in (l1,l2,l3,l4,l5,l6): im=put(im,f,4,7,.38)
    im=put(im,lambda c:oiseau(c,292,34,.8,-1),3,6,.4)
    return put(im,nums([(24,72),(336,84),(226,136),(340,138),(208,236)]),2,4,.4),(150,150,150)
def vies():
    im=fond(['#cfe0e6','#f2e2cc','#f6d2b4']); C_=[(24,'#a9c9d2'),(100,'#e6c6b8'),(176,'#cdbcdc')]
    for y,col in C_: im=put(im,lambda c:c.fill(rect(34,y,320,68),mix(col,'#ffffff',.42)),3,7,.32); im=put(im,lambda c:c.fill(rect(34,y+46,320,22),'#8a5a60'),1,3,.25)
    def l0(c): [c.line(s3([(x,16),(x,246)]),ENC,1.4,.35) for x in (141,248)]; [txt(c,x,16,t,13) for x,t in ((88,'1re année'),(195,'2e année'),(301,'3e année'))]
    def pousse(c,x,y,k=1): tige(c,((x,y),(x-1,y-6*k),(x,y-12*k)),2,1.6,'#7fb06a'); [feuille(c,(x,y-11*k),-90+s_*56,11*k,4*k,'ovale',*G3,veins=0) for s_ in (-1,1)]
    def pav(c,x,y,h): tige(c,((x,y),(x-3,y-h*.5),(x,y-h)),2.4,2,'#7fa35e'); [feuille(c,(x,y),a,20,6,'senecon',*G2,k=3,veins=0) for a in (-160,-125,-55,-20)]; pavot(c,x,y-h,12)
    def ros(c,x,y,L,n=7): [feuille(c,(x,y),-180+i*180/(n-1),L*(1-.12*(i%2)),L*.24,'ovale',*(G2 if i%2 else G3),veins=1) for i in range(n)]
    def sec(c,x,y,h): tige(c,((x,y),(x+3,y-h*.5),(x+1,y-h)),2.2,1.8,'#b08a5a'); feuille(c,(x+1,y-h+5),-90,13,5,'ovale','#a87a4a','#cba070','#e8cfa4',veins=0)
    def gr(c,L): [feuille(c,(x-3,y),0,6,2.3,'ovale','#5a342a','#8a5a48',veins=0) for x,y in L]
    def a1(c): gr(c,((48,80),)); pousse(c,62,70); pav(c,90,70,32); sec(c,122,70,30); gr(c,((112,80),(124,84),(132,79))); gr(c,((158,81),)); pousse(c,170,70); pav(c,196,70,32); sec(c,228,70,30); gr(c,((220,81),(233,84))); pousse(c,276,70); pav(c,302,70,32); sec(c,334,70,30)
    def a2(c): gr(c,((50,156),)); ros(c,92,146,29); racines(c,92,146,18,n=4,w=5); ros(c,164,146,21); tige(c,((186,146),(184,124),(186,112)),3,2.4,'#7fa35e'); ros(c,186,146,16,5); racines(c,186,146,16,n=3,w=4); chardon(c,186,114,9); tige(c,((226,146),(228,126),(227,114)),2.6,2,'#b08a5a'); feuille(c,(227,118),-90,14,6,'ovale','#a87a4a','#cba070','#e8cfa4',veins=0); gr(c,((214,156),(236,158),(226,161)))
    def viv(c,x,y,k,f):
        racines(c,x,y,20*k**.3,n=5,w=5*k); [feuille(c,(x,y),a,24*k,5*k,'spatule',*(G2 if i%2 else G3),veins=1) for i,a in enumerate((-170,-145,-120,-60,-35,-10))]
        for d in range(f): dx=(d-(f-1)/2)*12*k; tige(c,((x,y),(x+dx*.6,y-14*k),(x+dx,y-25*k)),1.8,1.5,'#7fa35e'); soleil(c,x+dx,y-27*k,7.4*k,((13,1,.13,'#eef0fb','#ffffff'),),(.40,'#eeb42a','#ffe38a'))
    def a3(c): viv(c,88,222,.72,0); viv(c,195,222,1.0,2); viv(c,301,222,1.25,4)
    for f in (l0,a1,a2,a3): im=put(im,f,2,5,.34)
    return put(im,nums([(18,58),(18,134),(18,210)]),2,4,.4),(110,130,170)
def noms():
    im=ciel('ete',(180,120),96)
    def bte(x,y,w,h,col,r=8):
        def f(c): t=np.linspace(0,np.pi/2,10); P=[]; [P.extend([(cx+r*math.cos(a+k*np.pi/2),cy+r*math.sin(a+k*np.pi/2)) for a in t]) for k,(cx,cy) in enumerate(((x+w-r,y+h-r),(x+r,y+h-r),(x+r,y+r),(x+w-r,y+r)))]; c.fill(s3(P),col)
        return f
    im=put(im,bte(12,12,336,228,'#5b437c',12),4,9,.42); im=put(im,lambda c:txt(c,180,38,'Famille des Astéracées',20,'#fff0d8'),1,2,.3)
    for x,g_,e in ((26,'Bellis','Bellis perennis'),(184,'Taraxacum','Taraxacum officinale')):
        im=put(im,bte(x,50,150,178,'#c9a6cf'),3,7,.40); im=put(im,lambda c:txt(c,x+75,71,'Genre '+g_,16),0,1,.1); im=put(im,bte(x+10,80,130,138,'#fff0d8',6),3,6,.36); im=put(im,lambda c:txt(c,x+65+10,208,e,13.5 if len(e)>16 else 15,'#6b3f8f'),0,1,.05)
    def l(c):
        [feuille(c,(101,190),a,34,8.4,'spatule',*G3,veins=1) for a in (-170,-145,-35,-10)]; tige(c,((101,190),(98,160),(101,128)),3.4,3,'#7fa35e'); soleil(c,101,122,28,((20,1,.10,'#e9ecfa','#ffffff'),(20,.82,.10,'#ffffff','#ffffff')),(.36,'#eeb42a','#ffe38a'))
        [feuille(c,(259,190),a,42,10,'pissenlit',*G2,k=3,veins=1) for a in (-172,-148,-32,-8)]; tige(c,((259,190),(262,160),(259,128)),3.8,3.4,'#a9b87a'); soleil(c,259,122,28,JAUNE)
    im=put(im,l,3,6,.40); return put(im,nums([(28,32),(40,64),(44,94)],9.5),2,4,.4),(101,140,136)
# ---------- niveau 2
def deux():
    im=fond(['#b9d6de','#e6e8d4','#f8e2b8']); im=put(im,lambda c:c.fill(rect(180,-5,190,270),'#eccbd2'),3,9,.34)
    for x0,cc in ((0,'#a4c6d0'),(180,'#dcb0c4')): im=put(im,lambda c:c.circ(((x0+90)*S,112*S),70*S,mix(cc,'#ffffff',.45)),3,8,.24)
    im=terre(im,160,('#a4706a','#7f5260'),(0,48)); B='#f6e6c8'
    def l1(c):
        for i,a in enumerate((58,74,90,106,122,66,114,82,98)): u=unit(r_(a)); tige(c,((88,176),np.array([88,176])+u*26+[0,4],np.array([88,176])+u*(56-i%3*7)),2.6,1,B)
        racines(c,268,172,66,B,8,7,5)
    def l2(c):
        feuille(c,(88,186),-90,24,9,'ovale','#d8a04a','#eec678','#fff0c0',veins=0); feuille(c,(88,170),-94,112,8.6,'lance',*G3,veins=0,cv=.30,lw=2); nerv(c,(88,170),-94,112,8.6,.30,'lance','#d0f0b0',(-.5,.5),1.2)
        tige(c,((268,174),(266,150),(268,118)),6,5,'#8fb56e'); [feuille(c,(268,120),-90+s_*60,31,12,'ovale','#8fb56a','#b4d48c','#e6f4c4',veins=0) for s_ in (-1,1)]; feuille(c,(268,118),-90,16,5.4,'ovale',*G3,veins=0)
    def l3(c):
        feuille(c,(24,142),-78,108,15,'lance',*G2,veins=0,lw=2); nerv(c,(24,142),-78,108,15,0,'lance','#c8f0c0',(-.72,-.44,-.2,.2,.44,.72),1.3)
        feuille(c,(210,134),-84,92,27,'ovale',*G2,veins=6,lw=2,crn=.05,k=9); P=[(210+math.cos(r_(-84))*t,134+math.sin(r_(-84))*t) for t in (22,38,54,70)]; [c.line(s3([(x+s_*7,y-6),(x+s_*13,y+3),(x+s_*18,y-7)]),'#c8f0c0',1.1) for x,y in P for s_ in (-1,1)]
    def l4(c):
        etoile6(c,146,64,30,0,'#8a5ac0','#b48ae0',None,('#dfe8b0','#f2d45a'),.40); fleur5(c,326,64,31,.52,'#d6598f','#f29abf',co='#f4c64a',cr=.22,nerv='#a83a72')
    for f in (l1,l2,l3,l4): im=put(im,f,3,6,.40)
    im=put(im,lambda c:(txt(c,90,22,'Monocotylédone',16),txt(c,270,22,'Eudicotylédone',16)),0,1,.05)
    A=[(124,128,(96,128)),(56,58,(34,70)),(146,108,(146,88)),(132,214,(106,206))]; im=put(im,nums(A),2,4,.4); return put(im,nums([(318,140,(286,116)),(246,58,(222,70)),(326,108,(326,88)),(316,214,(280,200))]),2,4,.4),(268,110,176)
def usine():
    im=ciel('ete',(66,58),46)
    im=put(im,lambda c:[c.fill(s3([(66+34*math.cos(a-.10),58+34*math.sin(a-.10)),(66+(62 if i%2 else 52)*math.cos(a),58+(62 if i%2 else 52)*math.sin(a)),(66+34*math.cos(a+.10),58+34*math.sin(a+.10))]),'#f7c948') for i,a in enumerate(np.linspace(0,6.283,24,endpoint=False))] and c.circ((66*S,58*S),32*S,'#fbd968'),3,7,.34)
    def l1(c): tige(c,((36,262),(56,222),(92,196)),13,11,'#6f9f5a'); feuille(c,(88,198),-25,262,62,'ovale',*G2,veins=7,lw=3,crn=.03,k=8)
    def l2(c):
        f=lambda P:s3(P); t=np.linspace(0,6.283,60); c.circ((206*S,142*S),35*S,CR); c.circ((206*S,142*S),32*S,'#5fae6a'); c.line(s3([(206,142),(206,142)]),CR,1)
        for i in range(3): x,y=206+(-13,12,0)[i],142+(-9,-6,14)[i]; feuille(c,(x-11,y),0,22,7,'ovale','#2f7a4a','#4a9a5c','#bfe8a8',veins=0); [c.line(s3([(x-6+k*5,y-4),(x-6+k*5,y+4)]),'#bfe8a8',1.4) for k in range(3)]
        for i,(x,y) in enumerate(((58,226),(76,206),(108,192),(138,180))): goutte(c,x,y,4.6)
    def l3(c):
        fleche(c,((96,84),(130,96),(164,118)),'#f7c948',7); fleche(c,((250,238),(236,214),(222,186)),'#8a94a8',6); fleche(c,((250,112),(280,84),(308,58)),'#4f94c8',6); fleche(c,((168,166),(130,206),(96,232)),'#d98a4a',6)
        [c.circ((x*S,y*S),r*S,'#8a94a8') or c.circ(((x+r*1.1)*S,y*S),r*.62*S,'#c9d0dc') for x,y,r in ((262,232,6),(282,226,5),(272,214,4.4))]; [c.circ((x*S,y*S),r*S,'#e8f6ff') or c.circ((x*S,y*S),r*S,'#4f94c8',1,2) for x,y,r in ((318,44,6),(332,56,4.6),(312,30,4),(334,34,5))]
        for x,y in ((86,240),(104,236),(74,230)): c.fill(s3([(x+6.4*math.cos(k*math.pi/3),y+6.4*math.sin(k*math.pi/3)) for k in range(6)]),'#f2b45c'); c.circ(((x-1.6)*S,(y-1.8)*S),1.7*S,'#ffffff',.8)
    for f in (l1,l2,l3): im=put(im,f,3,7,.38)
    return put(im,nums([(138,66),(30,206),(300,206),(136,232),(340,82)]),2,4,.4),(206,140,190)
RECETTES={'parties':parties,'fleur':fleur,'fruit':fruit,'graine':graine,'voyages':voyages,'vies':vies,'noms':noms,'deux':deux,'usine':usine}
def rendre_p(k):
    taille(360,187 if k=='couverture' else 252); im,m=RECETTES[k](); w,h=(1000,520) if k=='couverture' else (1000,700); os.makedirs('img/planches/mini',exist_ok=True)
    save(f'img/planches/{k}.webp',cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA),78)
    if m: x,y,t=m; x0=int(np.clip((x-t/2)*S,0,th.W-t*S)); y0=int(np.clip((y-t/2)*S,0,th.H-t*S)); save(f'img/planches/mini/{k}.webp',cv2.resize(im[y0:y0+t*S,x0:x0+t*S],(180,180),interpolation=cv2.INTER_AREA),76)
    return k
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p: print(p.map(rendre_p,sys.argv[1:] or list(RECETTES),chunksize=1))
