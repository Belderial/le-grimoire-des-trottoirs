"""Cinquieme lot : communes, premiere partie."""
from plantes5 import *
def poils(c,q,n,l=5,col='#e6f4d4',w=1.2):
    for i in range(n): p=pt(q,2+i*36/n); a=di(q,2+i*36/n); [c.line(s3([p,p+unit(r_(a+s_*72))*l]),col,w) for s_ in (-1,1)]
def nerv(c,b,a,L,R,cv,kind,col,V=(-.62,-.32,.32,.62),w=1.4):
    P=th.half(kind,L,R)
    for v in V: c.line(s3([rep(b,a,L,cv,u,r*v) for u,r in P[4:-6]]),col,w,.8)
def fils(c,p,a,L,col,w=1.8,n=6,pr=1,ec=40):
    p=np.asarray(p,float); u=unit(r_(a)); c.line(s3([p,p+u*L]),col,w)
    for i in range(1,n+1):
        q=p+u*L*i/(n+.6)
        for s_ in (-1,1):
            l=L*.48*(1-.55*i/n)
            if pr: fils(c,q,a+s_*ec,l,col,w*.8,3,0,ec)
            else: c.line(s3([q,q+unit(r_(a+s_*ec))*l]),col,w*.8)
def plumet(c,p,a,L,R,ca,cb,cv=0,n=20):
    p=np.asarray(p,float); c.line(s3([rep(p,a,L,cv,u,0) for u in np.linspace(0,L,20)]),cb,2.4)
    for i in range(n):
        u=L*(.10+.88*i/n); r=R*math.sin(math.pi*(.12+.84*i/n))**.7
        for s_ in (-1,1):
            q=rep(p,a,L,cv,u,0); e=rep(p,a,L,cv,u+r*.45,s_*r); c.line(s3([q,e]),ca if s_<0 else cb,2.8); m=(q+e)/2; d=math.degrees(math.atan2(*(e-q)[::-1])); [c.line(s3([m,m+unit(r_(d+z))*r*.36]),ca if s_<0 else cb,1.5) for z in (-38,38)]
def ombj(c,x,y,r,n,ca,cb,ax,k=9,pl=.42,rr=.052):
    b=np.array([x,y+r*.70]); E=[np.array([x+r*math.sqrt((i+.5)/n)*math.cos(i*2.4),y+r*pl*math.sqrt((i+.5)/n)*math.sin(i*2.4)]) for i in range(n)]
    for p in E: c.line(s3(bez(b,(b+p)/2+[0,r*.06],p,np.linspace(0,1,14))),ax,2)
    for p in sorted(E,key=lambda z:z[1]):
        for i in range(k): q=r*.17*math.sqrt((i+.4)/k); t=i*2.4; c.circ(((p[0]+q*math.cos(t))*S,(p[1]+q*.72*math.sin(t))*S),r*rr*S,ca if i%2 else cb)
def plateau(c,x,y,r,n,ca='#ffffff',cb='#f1ecf8',co='#f0d98a',ax='#9fb58a',pl=.34):
    b=np.array([x,y+r*.80]); E=[np.array([x+r*math.sqrt((i+.5)/n)*math.cos(i*2.4),y+r*pl*math.sqrt((i+.5)/n)*math.sin(i*2.4)]) for i in range(n)]
    for p in E[::2]: c.line(s3(bez(b,(b+p)/2+[0,r*.10],p,np.linspace(0,1,14))),ax,2.2)
    for i,p in sorted(enumerate(E),key=lambda z:z[1][1]): fleur5(c,p[0],p[1],r*.155,.62,ca if i%2 else cb,ca,-90+i*31,co=co,cr=.34)
def ortie():
    ST=(((88,524),(74,430),(82,316),4.4,4,32),((272,524),(290,430),(280,304),4.4,4,32),((180,524),(174,330),(182,164),6.4,6,44))
    def mk(st):
        b,m,t,w,n,r0=st
        def f(c):
            q=tige(c,(b,m,t),w,w*.55,'#7fa866'); poils(c,q,22,7); L_=[(int(37-i*(33/n)),r0+i*r0*.17) for i in range(n)]
            for i,(j,l) in reversed(list(enumerate(L_))):
                p=q[j]
                for s_ in (-1,1):
                    feuille(c,p+np.array([s_*7,-2]),90-s_*(84-i*2),l,l*.31,'coeur',*(('#2c7a56','#43986a','#c8f0c0') if i%2 else ('#3a8a60','#58a878','#d8f6cc')),crn=.15,k=11,veins=4)
                    if i:
                        for d in (0,1): P=bez(p,p+np.array([s_*(16+d*13),-12+d*4]),p+np.array([s_*(24+d*16),18+i*3]),np.linspace(0,1,14)); c.line(s3(P),'#a8b86a',1.6); [c.circ((e[0]*S,e[1]*S),2.3*S,'#c6d284' if k%2 else '#eaf0b8') for k,e in enumerate(P[2:])]
            for s_ in (-1,1): feuille(c,q[39],-90+s_*24,r0*.7,r0*.24,'coeur','#3f8a50','#62ad66','#d0f0b0',crn=.14,k=9,veins=2)
        return f
    return 'colline','crepuscule',[mk(s) for s in ST]
def mure(c,x,y,r,ca,cb):
    c.circ((x*S,y*S),r*.9*S,mix(ca,'#1a0a20',.4))
    for i in range(20): q=r*math.sqrt((i+.5)/20)*.94; t=i*2.39996; boule(c,x+q*math.cos(t)*.88,y+q*math.sin(t),r*.27,ca if i%3 else cb)
def ronce():
    Q=[]; K=(G2,G1)
    def l1(c):
        for P,w in ((((34,522),(10,130),(236,70),(334,330)),8.4),(((306,524),(262,360),(170,280),(56,372)),6.4)):
            q=tige(c,P,w,w*.5,'#8a3f52'); Q.append(q)
            for j in range(2,39,2): s_=1 if j%4 else -1; feuille(c,q[j],di(q,j)+s_*70,9,3,'lance','#d08a92','#e8b0ae','#e8b0ae',veins=0)
    def l2(c):
        for k,(i,j,s_,L) in enumerate(((0,8,1,48),(0,15,-1,46),(0,24,1,48),(0,33,-1,40),(1,9,-1,46),(1,20,1,44),(1,31,-1,42),(0,38,1,34))): p=Q[i][j]; a=di(Q[i],j)+s_*64; e=p+unit(r_(a))*22; c.line(s3([p,e]),'#a85a64',3); folioles(c,e,a,L,L*.36,5,58,'ovale',K[k%2],.62,crn=.12,k=7,veins=3)
    def l3(c):
        for P in (((140,150),(124,150),(112,136)),((226,122),(240,130),(254,120)),((62,262),(58,236),(68,214)),((214,122),(228,180),(206,222)),((214,122),(246,190),(240,238)),((214,122),(190,200),(180,250)),((214,122),(222,210),(216,264)),((110,332),(132,350),(120,388)),((110,332),(150,370),(152,410)),((110,332),(100,390),(92,416)),((272,406),(292,370),(290,380))): tige(c,P,2.4,1.8,'#a85a64')
        for x,y,r in ((112,136,20),(254,120,18),(68,214,16)): fleur5(c,x,y,r,.58,'#f3c2d4','#ffeaf1',co='#e4e0a0',cr=.20); [(c.line(s3([(x,y),(x+r*.44*math.cos(t),y+r*.44*math.sin(t))]),'#ffffff',1),c.circ(((x+r*.46*math.cos(t))*S,(y+r*.46*math.sin(t))*S),1.5*S,'#b79a5a')) for t in np.linspace(0,6.1,16)]
        for x,y,r,k in ((206,236,17,0),(240,252,15,1),(178,264,14,1),(214,280,16,0),(120,402,15,0),(150,424,13,2),(92,430,14,0),(290,392,13,1)): mure(c,x,y,r,*(('#33224f','#5b3f7c'),('#b3283f','#dc5a5e'),('#7f9f5a','#a9c47a'))[k]); [feuille(c,(x,y-r*.7),a,r*.7,r*.2,'lance','#5f8f5a','#86b070',veins=0) for a in (-150,-118,-62,-30)]
    return 'colline','ete',[l1,l2,l3]
def pavot(c,x,y,r,o=0):
    for a,l,w in ((178+o,1,.72),(2+o,1,.72),(-90+o,.98,.92),(90+o,.86,.92)):
        ca,cb=('#c42d2e','#d8433c') if abs(abs(a-o)-90)>45 else ('#dc3a32','#f0594a'); petale(c,(x,y),a,r*l,r*w*.80,ca,cb,'petale')
        [c.line(s3([(x+r*.2*math.cos(r_(a+d)),y+r*.2*math.sin(r_(a+d))),(x+r*l*(.92-abs(d)*.006)*math.cos(r_(a+d)),y+r*l*(.92-abs(d)*.006)*math.sin(r_(a+d)))]),'#a81f28',1.2,.6) for d in (-32,-20,-8,8,20,32)]; petale(c,(x,y),a,r*.46,r*.20,'#2a1420','#43202e','petale')
    for i in range(30): t=i*2.4; q=r*(.20+.12*(i%3)/2); c.circ(((x+q*math.cos(t))*S,(y+q*math.sin(t))*S),r*.035*S,'#1c1020')
    c.circ((x*S,y*S),r*.17*S,'#6f9a5e'); [c.line(s3([(x,y),(x+r*.15*math.cos(t),y+r*.15*math.sin(t))]),'#2f4a30',1.6) for t in np.linspace(0,5.6,9)]
def coquelicot():
    b=(180,518); F=((104,246,42),(196,176,54),(272,276,38))
    def l1(c): rosette(c,b,120,24,'senecon',(G3,G5),(-174,-154,-134,-112,-68,-46,-26,-6),.12,veins=0,k=5)
    def l2(c):
        for P in ((b,(130,420),(104,246)),(b,(190,360),(196,176)),(b,(240,420),(272,276)),(b,(90,430),(56,360))): poils(c,tige(c,P,3.8,2.8,'#8fae72'),24,6)
        q=tige(c,((206,400),(300,330),(316,392)),3,2.4,'#8fae72'); poils(c,q,14,5); feuille(c,(316,388),92,30,10,'goutte','#5f8f5a','#86b070','#d8f0b8',veins=0); c.line(s3([(317,392),(319,414)]),'#e0453c',3)
        x,y=56,352; feuille(c,(x,y+8),-90,30,12,'ovale','#9fae6a','#c4cf92','#eef2c4',veins=0); c.fill(s3([(x-13,y-17),(x+13,y-17),(x+9,y-23),(x-9,y-23)]),'#7a8a52'); [c.line(s3([(x+i*4.4,y-16),(x+i*3.4,y+4)]),'#7a8a52',1.4) for i in (-1.6,-.6,.6,1.6)]
    return 'colline','ete',[l1,l2,lambda c:[pavot(c,x,y,r,(x%7-3)*4) for x,y,r in F]]
def epig(c,q,j0,cols,r=2.6,n=26):
    for i in range(n): j=j0+(39-j0)*i/(n-1); p=pt(q,j); d=di(q,j)+90; [boule(c,*(p+unit(r_(d))*s_*r*1.15*(1-.35*i/n)),r*(1-.35*i/n),cols[(i+s_)%len(cols)]) for s_ in (-1,0,1)]
def majeur():
    b=(180,508); E=((92,262),(140,196),(184,160),(228,202),(272,270))
    def l1(c):
        for x,y in E: epig(c,tige(c,(b,(180+(x-180)*.5,410),(x,y)),4,3,'#a9b478'),15,('#8a8a4a','#b0a862','#6f8a52'),3,34)
    def l2(c):
        for a,l,R in ((-176,132,40),(-4,132,40),(-150,126,44),(-30,126,44),(-122,112,42),(-58,112,42),(-90,96,38)):
            u=unit(r_(a)); p=np.array(b)+u*34; c.fill(s3(taper(bez(np.array(b,float),np.array(b)+u*18,p,T),9,6)),'#8fb87c'); v=(.20 if a<-90 else -.20)*abs(a+90)/90; feuille(c,p,a,l-20,R,'ovale',*(G2 if l>120 else G3),veins=0,cv=v,crn=.03,k=6); nerv(c,p,a,l-20,R,v,'ovale','#d8f4c4',(-.66,-.36,.36,.66),1.7)
    return 'ville','aube',[l1,l2]
PTS['cerf']=[(0,.10),(.22,.10),(.30,.62),(.36,.60),(.36,.14),(.48,.13),(.58,1),(.64,.94),(.62,.18),(.72,.13),(.82,.66),(.86,.56),(.84,.10),(1,0)]
def cornecerf():
    b=(180,486); E=((74,372,.9),(104,270,.7),(152,206,.4),(210,200,-.4),(258,268,-.7),(290,370,-.9))
    def l1(c):
        for x,y,k in E: epig(c,tige(c,(b,(180+(x-180)*1.15,470),(x,y)),3,2.6,'#a9b478'),19,('#a8a05a','#c9c07c','#7f8f52'),2.9,24)
    def l2(c): [feuille(c,b,a,118-(n%2)*22,17,'cerf',*(G3 if n%2 else G1),veins=0,lw=2,cv=(.15 if a<-90 else -.15)) for n,a in enumerate((-190,-172,-155,-138,-121,-104,-76,-59,-42,-25,-8,10,-90))]
    return 'ville','ete',[l1,l2]
def fenouil():
    F=((176,164,62),(92,250,42),(270,256,44))
    def l1(c):
        q=tige(c,((182,524),(186,360),(176,206)),9,5,'#8fb56e'); [tige(c,P,5,3.4,'#8fb56e') for P in ((q[17],(120,350),(92,280)),(q[21],(250,330),(270,288)))]; [feuille(c,q[j],-90+s_*20,34,7,'goutte','#a9cc86','#c8e2a4',veins=0) for j,s_ in ((4,-1),(10,1),(17,-1),(21,1))]
        for j,a,l in ((3,-160,128),(3,-20,128),(10,-34,118),(10,-146,112),(16,-150,84),(20,-30,84),(26,-138,62),(26,-42,62)): fils(c,q[j],a,l,'#3f8f58' if a<-90 else '#5fae6a',2.9,6)
    return 'ville','ete',[l1,lambda c:[ombj(c,x,y,r,17,'#ffe066','#f0b92e','#a9bd62') for x,y,r in F]]
def alliaire():
    ST=(((180,524),(174,360),(180,206),6.6,1),((186,430),(120,380),(102,282),4.2,.72),((178,410),(250,360),(262,266),4.2,.74)); Q=[]
    def l1(c):
        for P in ST: Q.append(tige(c,P[:3],P[3],P[3]*.6,'#8fb06e'))
        for n,(j,l) in enumerate(((3,64),(8,60),(13,54),(19,46),(25,36),(30,26))): p=Q[0][j]; s_=1 if n%2 else -1; e=p+np.array([s_*26,-14]); feuille(c,e,-90+s_*62,l,l*.60,'coeur',*(G2 if n%2 else G3),crn=.11,k=9,veins=3,pet=p,pc='#8fb06e')
        for q in Q[1:]: [feuille(c,q[j]+np.array([s_*14,-6]),-90+s_*56,30,18,'coeur',*G3,crn=.11,k=8,veins=2,pet=q[j],pc='#8fb06e') for j,s_ in ((14,-1),(22,1),(30,-1))]
    def l2(c):
        for q,P in zip(Q,ST):
            k=P[4]; x,y=P[2]; [c.line(s3(bez(np.array([x+s_*2,y+i*9.]),np.array([x+s_*14*k,y+i*9.]),np.array([x+s_*26*k,y-30*k+i*9.]),np.linspace(0,1,9))),'#7fa35e',2.4) for i in (1,2,3) for s_ in (-1,1)]
            for i in range(9): t=i*2.4; r=34*k*math.sqrt((i+.4)/9); croix(c,x+r*math.cos(t),y-16*k+r*.62*math.sin(t),13*k,'#eef0fb','#ffffff','#dfe08a',i*20)
            [boule(c,x+d*5*k,y-22*k-abs(d)*-2,3.2*k,'#c9dc9a') for d in (-1,0,1)]
    return 'colline','aube',[l1,l2]
def achillee():
    b=(180,518); F=((180,176,56),(92,262,38),(268,254,40))
    def l1(c): [plumet(c,b,a,l,15,'#3f8a66','#6db088',v) for a,l,v in ((-174,132,.25),(-156,150,.2),(-136,150,.12),(-6,132,-.25),(-24,150,-.2),(-44,150,-.12))]
    def l2(c):
        for x,y,r in F:
            q=tige(c,(b,(180+(x-180)*.4,400),(x,y+r*.8)),4.4,3.4,'#8fae72'); [plumet(c,q[j],di(q,j)+s_*42,46-j*.5,8,'#3f8a66','#6db088',-s_*.2,12) for j,s_ in ((10,-1),(16,1),(22,-1),(28,1),(33,-1))]
    return 'colline','crepuscule',[l1,l2,lambda c:[plateau(c,x,y,r,26 if r>50 else 17,*(('#ffffff','#f3eef8') if n!=1 else ('#f6c8d8','#ffe9f0'))) for n,(x,y,r) in enumerate(F)]]
def burr(c,x,y,r):
    [petale(c,(x,y-r*.5),-90+(i-7)*8.5,r*1.02,r*.09,'#a0489f','#cf86cc','spatule') for i in range(15)]
    for i in range(40): t=i*2*math.pi/40; e=unit(t); l=1.42 if i%2 else 1.22; p=np.array([x,y])+e*r*l; c.line(s3([np.array([x,y])+e*r*.6,p,p+unit(t+2.1)*r*.18]),'#a9c47a' if i%2 else '#7fa35e',1.8)
    c.circ((x*S,y*S),r*.90*S,'#5a8a52'); [c.line(s3([(x+q*r*math.cos(t),y+q*r*math.sin(t)),(x+(q+.22)*r*math.cos(t),y+(q+.22)*r*math.sin(t))]),'#c8dc94',1.6) for q,n in ((.18,6),(.42,11),(.64,16)) for t in np.linspace(0,6.28,n,endpoint=False)]
def bardane():
    b=(180,520); F=((178,186,23),(120,226,20),(236,220,20),(82,296,18),(280,290,18),(196,268,18))
    def l1(c):
        q=tige(c,(b,(172,360),(178,208)),10,5,'#a07a6a'); [tige(c,(q[j],((q[j][0]+x)/2,y+44),(x,y+r)),4.6,3.4,'#a07a6a') for (x,y,r),j in zip(F[1:],(26,24,16,14,30))]; [feuille(c,q[j]+np.array([s_*12,-4]),-90+s_*64,l,l*.52,'coeur',*(G2 if s_>0 else G3),veins=3,crn=.04,k=7,pet=q[j]) for j,s_,l in ((20,-1,50),(27,1,42))]
    def l2(c):
        for a,l,R,K in ((-164,150,66,G2),(-16,150,66,G2),(-128,132,60,G3),(-52,132,60,G3)): u=unit(r_(a)); p=np.array(b)+u*40+[0,4]; feuille(c,p,a,l-30,R,'coeur',*K,crn=.05,k=8,veins=5,lw=2,pet=b,pc='#a07a6a',cv=(.12 if a<-90 else -.12))
    return 'canal','crepuscule',[l1,lambda c:[burr(c,x,y,r) for x,y,r in F],l2]
def marie():
    b=(180,520); K=('#2f8068','#4a9e80','#f4fbf0')
    def f(c,p,a,L,R,cv):
        piquante(c,p,a,L,R,K,cv,'datura','#f6ecb0',7); [c.line(s3([rep(p,a,L,cv,u*L,0),rep(p,a,L,cv,(u+.07)*L,s_*R*.34),rep(p,a,L,cv,(u+.10)*L,s_*R*.60)]),'#f4fbf0',4.4,.92) for u in (.08,.20,.32,.44,.56,.68) for s_ in (-1,1)]; c.line(s3([rep(p,a,L,cv,u,0) for u in np.linspace(0,L*.92,16)]),'#ffffff',4.4)
    def l1(c):
        q=tige(c,(b,(176,360),(182,214)),8,6,'#9fbf8c'); q2=tige(c,(q[15],(262,360),(276,290)),6,4.6,'#9fbf8c'); [f(c,q[j],-90+s_*58,l,l*.34,-s_*.3) for j,s_,l in ((15,-1,92),(22,1,76),(29,-1,60))]
    def tete(c,x,y,r):
        for n,l,o in ((13,1.62,0),(10,1.30,14)): [feuille(c,(x,y+r*.35),25+(i*(310/(n-1)))-90+o-65+25,r*l,r*.15,'lance','#4a8a66','#7fb58a','#e4f4c4',veins=0) for i in range(n) if not 35<(25+i*(310/(n-1))+o)%360-180+145<145]
        chardon(c,x,y,r)
    def l2(c): [f(c,b,a,l,R,v) for a,l,R,v in ((-172,142,38,.2),(-8,142,38,-.2),(-146,150,42,.15),(-34,150,42,-.15),(-116,128,38,.05),(-64,128,38,-.05))]
    return 'ville','ete',[l1,lambda c:[tete(c,182,190,36),tete(c,276,284,24)],l2]
def lapsane():
    b=(180,518); D=[]
    def l1(c):
        q=tige(c,(b,(174,370),(182,250)),6,3.4,'#8fae72'); [feuille(c,q[j],-90+s_*a,l,l*.36,k_,*(G3 if s_>0 else G2),veins=2,cv=-s_*.25) for j,s_,a,l,k_ in ((1,-1,78,92,'laiteron'),(1,1,78,92,'laiteron'),(6,-1,60,96,'laiteron'),(9,1,58,90,'laiteron'),(15,-1,54,64,'lance'),(20,1,52,54,'lance'),(26,-1,48,38,'lance'))]
        for j,x,y in ((20,72,300),(24,112,214),(28,288,300),(31,252,206),(36,150,170),(39,206,158),(33,310,232),(29,58,232)):
            p=q[j]; m=np.array([(p[0]+x)/2+(x-p[0])*.18,(p[1]+y)/2+10]); t=tige(c,(p,m,(x,y)),2.6,1.7,'#8fae72'); D.append((x,y))
            for k,s_ in ((22,1),(28,-1)): g=t[k]+np.array([s_*20,-24]); tige(c,(t[k],t[k]+[s_*12,-6],g),1.9,1.4,'#8fae72'); D.append(tuple(g))
    def l2(c):
        for n,(x,y) in enumerate(D):
            feuille(c,(x,y+3),-90,15,4.6,'ovale','#4f8f62','#79b27a','#e0f4c4',veins=0)
            if n%5!=4: soleil(c,x,y-11,12.5,((10,1,.17,'#f0be30','#ffdf60'),(6,.6,.18,'#ffdf60','#fff0a0')))
    return 'ville','crepuscule',[l1,l2]
def salsifis():
    b=(180,518); F=((108,252,38),(262,300,32))
    def fl(c,x,y,r): [feuille(c,(x,y),45*i+10,r*1.22,r*.13,'lance','#3f8a5c','#6db07c','#d8f0b8',veins=0) for i in range(8)]; soleil(c,x,y,r*.92,((13,1,.11,'#eeb42a','#ffd656'),(9,.66,.11,'#f8cc44','#ffe788'),(6,.36,.10,'#ffdd62','#fff2a8')))
    def l1(c):
        for a,l,v in ((-168,176,.5),(-150,190,.4),(-130,196,.25),(-12,176,-.5),(-30,190,-.4),(-50,196,-.25)): feuille(c,b,a,l,6,'epee','#4a9482','#79b8a2','#e6f6e6',veins=0,cv=v)
        for P in (((180,518),(120,400),(108,252)),((180,518),(190,360),(196,188)),((180,518),(236,420),(262,300))): q=tige(c,P,4.6,4,'#8fb58a'); [feuille(c,q[j],di(q,j)+s_*20,76-j*.7,5,'epee','#4a9482','#79b8a2','#e6f6e6',veins=0,cv=s_*.5) for j,s_ in ((9,-1),(17,1),(25,-1))]
        [feuille(c,(196,188),a,64,5,'lance','#7f9a6a','#a9bd8a','#e0ecc0',veins=0) for a in (70,96,122,48,144)]
    return 'colline','ete',[l1,lambda c:aigrette(c,196,170,62),lambda c:[fl(c,*f) for f in F]]
def menthe():
    ST=(((96,522),(80,430),(92,330),5,34),((264,522),(282,430),(270,322),5,34),((180,522),(176,370),(182,236),6.4,42)); K=('#5a9a7c','#86bd9c','#eaf8e4')
    def mk(st):
        b,m,t,w,r0=st
        def f(c):
            q=tige(c,(b,m,t),w,w*.6,'#a98a86'); n=6
            for i in range(n)[::-1]:
                p=q[int(37-i*5.6)]; l=r0*(.62+.13*i); [feuille(c,p,90-s_*(66-i*2),l*1.05,l*.52,'ovale',*K,crn=.09,k=10,veins=5) for s_ in (-1,1)]
            x,y=t; tige(c,((x,y),(x+2,y-40),(x,y-84*w/6)),2.6,1.6,'#a98a86'); [tige(c,((x,y+4),(x+s_*18,y-8),(x+s_*24,y-46*w/6)),2.2,1.4,'#a98a86') for s_ in (-1,1)]
            for x0,x1,h,r in ((x,x,86*w/6,7),(x,x+24,48*w/6,5),(x,x-24,48*w/6,5)):
                N=int(h/6)
                for i in range(N): u=i/N; px=x0+(x1-x0)*min(1,.55+u*.5); py=y-6-u*h; R=r*(1.1-.62*u); [boule(c,px+d*R*.82,py+abs(d)*1.5,R*.50,('#e6c3dc','#f7e6f2','#cf9fc6')[(i+d)%3]) for d in (-1,0,1)]
        return f
    return 'canal','aube',[mk(s) for s in ST]
def origan():
    b=(180,520); F=((70,300,19),(112,226,22),(178,182,27),(244,220,23),(292,296,19),(146,262,17),(212,258,17)); Q=[]
    def l1(c):
        for x,y,r in F:
            q=tige(c,(b,(180+(x-180)*.7,(y+520)/2+26),(x,y+r*.6)),4,2.6,'#a85a62'); Q.append(q)
            for n,j in enumerate(range(5,36,5)): [feuille(c,q[j],di(q,j)+s_*58,27-j*.32,11-j*.12,'ovale',*(G2 if n%2 else G3),veins=2) for s_ in (-1,1)]
    def l2(c):
        for x,y,r in F: [feuille(c,(x,y+r*.7),a,r*.8,r*.26,'goutte','#7a3a5c','#a45c80','#d8a0bc',veins=0) for a in (-168,-140,-112,-68,-40,-12)]; globe(c,x,y,r,'#c25a94','#e38fbd','#ffe6f2',34)
    return 'colline','crepuscule',[l1,l2]
def brunelle():
    ST=((98,522,96,316,.80),(266,522,266,306,.82),(180,522,182,232,1.15))
    def mk(st):
        x0,y0,x,y,k=st
        def f(c):
            q=tige(c,((x0,y0),((x0+x)/2+6,(y0+y)/2),(x,y)),5.4,4.4,'#a06a6a'); [feuille(c,q[j],90-s_*(58-i*3),(60-i*5)*k,(17-i*1.6)*k,'ovale',*(G2 if i%2 else G1),veins=3) for i,j in enumerate((4,13,22,31)) for s_ in (-1,1)]; [feuille(c,(x,y+3),90-s_*78,36*k,11*k,'ovale',*G3,veins=2) for s_ in (-1,1)]
            for i in range(7)[::-1]:
                w=1-.07*i; yy=y-6*k-i*14.5*k
                for s_ in (-1,1):
                    petale(c,(x+s_*6*k,yy),-90+s_*52,25*k*w,8*k*w,'#6a4fb0','#9a80dc','spatule'); petale(c,(x+s_*20*k*w,yy-9*k),20 if s_>0 else 160,10*k,4.6*k,'#b9a4ec','#dccff8','petale'); petale(c,(x+s_*3*k,yy-2*k),-90+s_*18,20*k*w,6*k*w,'#7a5cc0','#a88fe4','spatule')
                feuille(c,(x-19*k*w,yy+3*k),0,38*k*w,5.6*k,'ovale','#7a4a5a','#a06a72','#d8b0a8',veins=0)
        return f
    return 'colline','aube',[mk(s) for s in ST]
def amplexicaule():
    ST=((92,522,94,300,4,.80),(268,522,266,290,4,.82),(180,522,182,190,5,1.08))
    def mk(st):
        x0,y0,x,y,n,k=st
        def f(c):
            q=tige(c,((x0,y0),((x0+x)/2-5,(y0+y)/2),(x,y)),5,3.6,'#9a5a70'); [feuille(c,q[4]+np.array([s_*20,-10]),-90+s_*62,30*k,18*k,'coeur',*G3,crn=.12,k=7,veins=2,pet=q[4],pc='#9a5a70') for s_ in (-1,1)]
            for i in range(n):
                j=int(12+i*(27/(n-1))); p=q[j]; R=(46-i*5.5)*k; t=np.linspace(0,2*np.pi,181); g=1+.10*np.abs(np.cos(t*5.5)); E=np.stack([p[0]+R*g*np.cos(t),p[1]+R*.40*g*np.sin(t)],1); K=G2 if i%2 else G1
                c.fill(s3(E),K[0]); c.fill(s3(np.vstack([E[90:],[p]])),mix(K[1],'#ffffff',.08))
                [petale(c,(p[0]+d*R*.42,p[1]-4),-90+d*24,34*k*(1.1-abs(d)*.15),3.6*k,'#c0408c','#e070b0','spatule') for d in (-1,-.4,.4,1)]
                for d in (-1,-.4,.4,1): e=np.array([p[0]+d*R*.42,p[1]-4])+unit(r_(-90+d*24))*34*k*(1.1-abs(d)*.15); petale(c,e+[0,2],-90+d*24,13*k,5.4*k,'#d05a9e','#f0a0cc','petale'); [petale(c,e+[0,2],-90+d*24+s_*82,10*k,4*k,'#e88abf','#fbd0e6','petale') for s_ in (-1,1)]
                F=E[:91]; c.fill(s3(np.vstack([F,[p]])),mix(K[0],'#ffffff',.06)); [c.line(s3([p,p+(E[m]-p)*.86]),K[2],1.7,.8) for m in (12,29,45,61,78)]
        return f
    return 'ville','hiver',[mk(s) for s in ST]
def baies(c,x,y,r,n,a=90,ax='#a8405a',ca='#241a35',rr=.115,cv=1):
    b=np.array([x,y],float)
    for i in range(n): q=r*math.sqrt((i+.5)/n); t=i*2.4; p=b+unit(r_(a))*r*.86+np.array([q*math.cos(t),q*.62*math.sin(t)]); c.line(s3([b,b+(p-b)*.55+[0,-2 if a>0 else 2],p]),ax,2)
    for i in range(n): q=r*math.sqrt((i+.5)/n); t=i*2.4; p=b+unit(r_(a))*r*.86+np.array([q*math.cos(t),q*.62*math.sin(t)]); boule(c,p[0],p[1],r*rr,ca,'#b9a8e0')
def sureaunoir():
    BR='#8a6a5e'; Q=[]; K=(('#2f7a5a','#4a9a72','#d0f0c4'),G2)
    def l1(c): Q.extend(tige(c,P,w,w*.34,BR) for P,w in ((((186,524),(176,400),(182,232)),12),(((182,420),(110,370),(84,250)),7),(((180,400),(262,350),(284,236)),7)))
    def l2(c):
        for n,(i,j,s_,l) in enumerate(((0,9,-1,96),(0,14,1,96),(1,16,-1,72),(1,24,1,66),(2,16,1,72),(2,25,-1,66),(0,30,-1,62),(0,30,1,62))): p=Q[i][j]; pinnee(c,p,di(Q[i],j)+s_*62,l,2,l*.40,*K[n%2],kind='ovale',cv=s_*.35,ratio=.40,tk=1.1,crn=.06,k=11)
    return 'ville','ete',[l1,l2,lambda c:[plateau(c,182,176,62,34,'#fffdf2','#f3ecd4','#f2d070','#b5c48a',.42),plateau(c,88,226,38,18,'#fffdf2','#f3ecd4','#f2d070','#b5c48a',.42)],lambda c:[baies(c,284,232,46,20),baies(c,254,340,34,14)]]
def prunellier():
    BR='#3a2c3c'; Q=[]
    def l1(c):
        for P,w in ((((196,524),(150,420),(196,300),(160,140)),13),(((178,400),(110,360),(80,270),(50,220)),7),(((186,340),(250,300),(290,250),(322,180)),7),(((176,240),(110,200),(110,160),(92,112)),5),(((180,270),(236,220),(240,170),(262,118)),5),(((182,440),(260,430),(290,380),(326,372)),6)):
            q=tige(c,P,w,w*.35,BR); Q.append(q); [c.fill(s3(taper(np.array([q[j],q[j]+unit(r_(di(q,j)+s_*62))*(22-j*.2)]),4.4,.4)),BR) for j,s_ in ((8,1),(15,-1),(22,1),(29,-1),(35,1))]
    def l2(c):
        for i,js in ((0,(30,35,39)),(1,(14,20,26,32,38)),(3,(12,20,28,36)),(4,(18,28,37)),(0,(22,))):
            for n,j in enumerate(js): p=Q[i][j]+unit(r_(di(Q[i],j)+(90 if n%2 else -90)))*12; x,y=p; fleur5(c,x,y,16.5,.44,'#e6e9f8','#ffffff',-90+j*9,co='#dfe6b0',cr=.13); [(c.line(s3([(x,y),(x+7.4*math.cos(t),y+7.4*math.sin(t))]),'#ffffff',1.2),c.circ(((x+7.8*math.cos(t))*S,(y+7.8*math.sin(t))*S),1.1*S,'#d98a34')) for t in np.linspace(0,5.6,8)]
    def l3(c):
        for i,j,s_ in ((2,12,1),(2,20,-1),(2,28,1),(2,36,-1),(5,12,1),(5,22,1),(5,32,-1),(5,38,1)): p=Q[i][j]; e=p+np.array([s_*4,17]); c.line(s3([p,e]),BR,2); boule(c,e[0],e[1]+8,12.5,'#3a4a8a','#dfe8ff'); c.circ(((e[0]+2)*S,(e[1]+9)*S),9*S,'#7f92cc',.35)
        [feuille(c,Q[i][j],di(Q[i],j)+a,24,8,'ovale',*G3,crn=.06,k=8,veins=2) for i,j,a in ((2,8,-60),(2,24,58),(5,8,-60),(5,27,-62),(2,33,62),(5,18,-58))]
    return 'colline','hiver',[l1,l2,l3]
PTS['houblon']=[(.02,0),(-.10,.10),(-.17,.26),(-.10,.36),(-.12,.50),(.00,.60),(.00,.76),(.12,.84),(.20,1.0),(.27,.84),(.33,.80),(.33,.62),(.39,.50),(.47,.50),(.52,.42),(.62,.42),(.66,.32),(.76,.30),(.80,.18),(.90,.13),(1,0)]
def cone(c,x,y,r,a=90):
    u=unit(r_(a)); o=np.array([-u[1],u[0]]); p0=np.array([x,y],float)
    for i in range(7)[::-1]:
        w=math.sin(math.pi*(.18+.72*(i+.5)/7)); p=p0+u*r*2.3*i/7
        for k in ((-1,1) if i%2 else (-1.5,0,1.5)): petale(c,p+o*k*r*.40*w,a+k*-14,r*.98,r*.42*w+2,'#a9c46a' if k<=0 else '#bcd47e','#dcecaa','goutte')
def houblon():
    t=np.linspace(0,1,40); Q=[]
    def l0(c): c.fill(rect(176,96,8,430),'#9a6f5e'); c.fill(rect(181,96,3,430),'#7a5248')
    def l1(c):
        for ph,w in ((0,5),(math.pi,4)): P=np.stack([180+24*np.sin(t*5*math.pi+ph)*(1+.3*t),520-400*t],1); q=np.array(P); c.fill(s3(taper(q,w,2.4)),'#8fb56e'); Q.append(q)
        [vrille(c,(180,120),a,60,s_) for a,s_ in ((-60,1),(-130,-1))]
        for n,(x,y,L) in enumerate(((84,440,56),(276,430,56),(74,330,52),(288,316,52),(88,216,44),(270,196,42))): j=int(np.clip((520-y-26)/10.3,1,38)); p=Q[n%2][j]; feuille(c,(x+(180-x)*.36,y+6),-90+(-1 if x<180 else 1)*72,L*1.22,L*.74,'houblon',*(G2 if n%2 else G3),veins=4,pet=p,pc='#8fb56e')
    def l2(c):
        for x,y,r in ((120,268,17),(148,300,15),(102,306,14),(232,252,17),(258,280,15),(214,294,14),(128,392,15),(236,380,16),(152,170,14),(212,154,14)): c.line(s3([(180+(x-180)*.35,y-22),(x,y-14),(x,y)]),'#8fb56e',2); cone(c,x,y,r)
    return 'canal','aube',[l0,l1,l2]
def centranthe():
    b=(180,418); F=((86,250,34),(150,190,40),(220,176,42),(284,238,34),(180,276,28)); K=('#4a9488','#79b8a8','#e6f6ee'); Q=[]
    def l1(c):
        for x,y,r in F:
            q=tige(c,((180+(x-180)*.25,430),(180+(x-180)*.8,(y+430)/2+20),(x,y+r*.6)),5,3.4,'#8fb8a4'); Q.append(q)
            for i,j in enumerate((5,13,21,29)): [feuille(c,q[j],di(q,j)+s_*56,46-i*6,15-i*2,'ovale',*K,veins=2,cv=s_*-.2) for s_ in (-1,1)]
        for x,a in ((120,-170),(236,-10),(150,120),(214,64)): feuille(c,(x,424),a,52,16,'ovale',*K,veins=2)
    def l2(c):
        for x,y,r in F: [c.line(s3([(x,y+r*.8),(x+(d*r*.5),y+r*.2)]),'#8fb8a4',2) for d in (-1.2,-.6,0,.6,1.2)]; globe(c,x,y,r,'#c03a66','#e27092','#ffdce6',62)
    return 'mur','crepuscule',[l1,l2]
def etoile6(c,x,y,r,o=0,ca='#eceefb',cb='#ffffff',ne=None,co=('#dfe8b0','#f2d45a'),w=.34):
    for k in (0,1): [(petale(c,(x,y),o+120*i+60*k,r,r*w,ca,cb,'petale'),ne and c.line(s3([(x+r*.15*math.cos(r_(o+120*i+60*k)),y+r*.15*math.sin(r_(o+120*i+60*k))),(x+r*.9*math.cos(r_(o+120*i+60*k)),y+r*.9*math.sin(r_(o+120*i+60*k)))]),ne,r*.16*S/3,.75)) for i in range(3)]
    c.circ((x*S,y*S),r*.17*S,co[0]); [(c.line(s3([(x,y),(x+r*.40*math.cos(t),y+r*.40*math.sin(t))]),'#ffffff',1.6),boule(c,x+r*.42*math.cos(t),y+r*.42*math.sin(t),r*.065,co[1])) for t in np.linspace(.5,.5+5.236,6)]
def ailnaples():
    b=(180,520); F=((112,264,.80),(196,196,1.1),(276,290,.72))
    def l1(c): [feuille(c,b,a,l,11,'epee','#3f8a5c','#6db07c','#d8f0b8',veins=0,cv=v) for a,l,v in ((-158,176,.7),(-136,206,.5),(-112,170,.2),(-22,176,-.7),(-44,206,-.5),(-68,170,-.2))]; [tige(c,(b,(180+(x-180)*.4,400),(x,y)),5,4,'#8fb872') for x,y,_ in F]; feuille(c,(180,534),-90,34,17,'goutte','#d9cfe0','#f4eef6','#ffffff',veins=0)
    def l2(c):
        for x,y,k in F:
            P=[(x+44*k*math.sqrt((i+.4)/11)*math.cos(i*2.4),y-30*k+34*k*math.sqrt((i+.4)/11)*math.sin(i*2.4)) for i in range(11)]; feuille(c,(x,y+2),160,34*k,8*k,'goutte','#d8c8b8','#f2e6d6',veins=0); [c.line(s3([(x,y),p]),'#a9c48a',2) for p in P]; [etoile6(c,px,py,16.5*k,i*23,'#e9ecfa','#ffffff',None,('#8faa6a','#c9d8a0'),.40) for i,(px,py) in enumerate(P)]
    return 'ville','hiver',[l1,l2]
RECETTES.clear(); RECETTES.update({'urtica-dioica':ortie,'rubus-fruticosus':ronce,'papaver-rhoeas':coquelicot,'plantago-major':majeur,'plantago-coronopus':cornecerf,'foeniculum-vulgare':fenouil,'alliaria-petiolata':alliaire,'achillea-millefolium':achillee,'arctium-lappa':bardane,'silybum-marianum':marie,'lapsana-communis':lapsane,'tragopogon-pratensis':salsifis,'mentha-suaveolens':menthe,'origanum-vulgare':origan,'prunella-vulgaris':brunelle,'lamium-amplexicaule':amplexicaule,'sambucus-nigra':sureaunoir,'prunus-spinosa':prunellier,'humulus-lupulus':houblon,'centranthus-ruber':centranthe,'allium-neapolitanum':ailnaples})
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p: print(p.map(rendre,sys.argv[1:] or list(RECETTES)))
