"""Troisieme lot : tres communes, du printemps a l'automne (premiere partie)."""
from plantes2 import *
r_=math.radians; _h3=th.half
PTS={'cirse':[(0,.16),(.07,.20),(.13,.80),(.19,.26),(.27,.28),(.34,1),(.41,.30),(.49,.30),(.55,.92),(.62,.28),(.69,.26),(.74,.66),(.80,.20),(.90,.16),(1,0)],
 'datura':[(0,.08),(.08,.40),(.19,.98),(.26,.60),(.36,1),(.44,.56),(.54,.84),(.62,.42),(.72,.56),(.80,.24),(1,0)],
 'trident':[(0,.10),(.34,.15),(.55,.74),(.80,1),(.86,.70),(.63,.26),(.72,.24),(.92,.20),(1,0)],
 'patte':[(0,0),(.14,.30),(.30,.98),(.40,.74),(.50,.80),(.60,.52),(.70,.50),(.80,.26),(1,0)]}
def half(kind,L,R,crn=0,k=7): return np.array([(u*L,v*R) for u,v in PTS[kind]]) if kind in PTS else _h3(kind,L,R,crn,k)
th.half=half
G1=(V1,V2,VR); G2=('#2c7a56','#43986a','#c8f0c0'); G3=('#3f8a50','#62ad66','#d0f0b0'); G4=('#4a9482','#79b8a2','#e6f6e6'); G5=('#23605a','#317468','#a9d8b8')
def pt(q,j): return q[int(min(max(j,0),39))]
def di(q,j): j=int(min(max(j,1),38)); d=q[j+1]-q[j-1]; return math.degrees(math.atan2(d[1],d[0]))
def rep(b,ang,L,cv,u,v): a=r_(ang); t=a+cv*u/L; return np.array([b[0]+u*math.cos(a+cv*u/L/2)-v*math.sin(t),b[1]+u*math.sin(a+cv*u/L/2)+v*math.cos(t)])
def rosette(c,b,L,R,kind,cols,angs,dl=0,**k): [feuille(c,b,a,L*(1-dl*(n%2)),R,kind,*cols[n%len(cols)],cv=(.22 if a<-90 else -.22)*(abs(a+90)/90),**k) for n,a in enumerate(angs)]
def folioles(c,p,a,L,R,n=3,ec=112,kind='petale',cols=G1,petit=1,coeur=False,chev=None,veins=2,**k):
    p=np.asarray(p,float)
    for i in sorted(range(n),key=lambda i:-abs(i-(n-1)/2)):
        t=i-(n-1)/2; f=1-(1-petit)*abs(t)/max(.5,(n-1)/2); l=L*f; b=a+t*ec; e=unit(r_(b)); o=np.array([-e[1],e[0]])
        if coeur: feuille(c,p+e*l,b+180,l,R*f,'coeur',cols[1],cols[0],cols[2],veins=0)
        else: feuille(c,p,b,l,R*f,kind,*cols,veins=veins,**k)
        if chev: c.line(s3([p+e*l*.40+o*R*f*.66,p+e*l*.64,p+e*l*.40-o*R*f*.66]),chev,2.3,.8)
def piquante(c,p,a,L,R,cols,cv=0,kind='cirse',col='#f6ecb0',lg=6):
    for u,v in PTS[kind]:
        if v>.5: [c.line(s3([rep(p,a,L,cv,u*L,s_*v*R),rep(p,a,L,cv,u*L+lg*.6,s_*(v*R+lg))]),col,1.7) for s_ in (-1,1)]
    e=rep(p,a,L,cv,L,0); c.line(s3([e,e+unit(r_(a)+cv)*lg]),col,1.7); feuille(c,p,a,L,R,kind,*cols,veins=3,cv=cv,vl=.8)
def soleil(c,x,y,r,lay,coeur=None,kind='spatule'):
    for n,l,w,ca,cb in lay: [petale(c,(x,y),360*i/n+l*50,r*l,r*w,ca,cb,kind) for i in range(n)]
    if coeur: q,ca,cb=coeur; c.circ((x*S,y*S),r*q*S,ca); [boule(c,x+r*q*.86*math.sqrt(i/40)*math.cos(i*2.4),y+r*q*.86*math.sqrt(i/40)*math.sin(i*2.4),r*q*.13,cb) for i in range(40)]
JAUNE=((21,1,.105,'#eeb42a','#ffd656'),(16,.74,.10,'#f5c43a','#ffe078'),(10,.46,.095,'#ffd656','#fff0a0'))
def globe(c,x,y,r,ca,cb,co,n=110):
    c.circ((x*S,y*S),r*.92*S,mix(ca,'#2a1030',.35))
    for i in range(n)[::-1]:
        q=r*math.sqrt((i+.5)/n); t=i*2.39996; p=(x+q*math.cos(t),y+q*math.sin(t)); s=r*1.55/math.sqrt(n); [petale(c,p,60*k+i*20,s,s*.38,ca if i%2 else cb,cb,'petale') for k in range(6)]; c.circ((p[0]*S,p[1]*S),s*.24*S,co)
def chardon(c,x,y,r,ca='#a0489f',cb='#cb7cc8',inv=('#3b7a5e','#5a9a78')):
    for n,l,w,o in ((28,1.30,.055,0),(21,1.06,.06,3),(13,.80,.06,0)): [petale(c,(x,y-r*.05),-90+(i-(n-1)/2)*(112/n)+o,r*l,r*w,ca,cb,'spatule') for i in range(n)]
    feuille(c,(x,y+r*.98),-90,r*1.34,r*.66,'ovale',*inv,'#cfe8b8',veins=0)
    for yy,w in ((.68,.40),(.40,.60),(.12,.62),(-.12,.50)):
        [c.line(s3([(x+i*r*w*.42,y+r*yy),(x+i*r*w*.42+i*r*.07,y+r*(yy-.20))]),'#efe8b0',1.7) for i in range(-2,3)]; [c.line(s3([(x+s_*r*w,y+r*yy),(x+s_*r*(w+.24),y+r*(yy-.10))]),'#efe8b0',1.9) for s_ in (-1,1)]
def entonnoir(c,x,y,r,ca,cb,et='#ffffff'):
    t=np.linspace(0,2*np.pi,121); q=r*(1-.05*np.cos(5*t+math.pi/2)); c.fill(s3(np.stack([x+q*np.cos(t),y+q*np.sin(t)],1)),ca); [petale(c,(x,y),72*i-54,r*.96,r*.40,mix(ca,cb,.55),cb,'petale') for i in range(5)]; [petale(c,(x,y),72*i-90,r*.99,r*.13,et,et,'lance') for i in range(5)]; c.circ((x*S,y*S),r*.20*S,'#fff4c0'); [boule(c,x+r*.08*math.cos(i*1.26),y+r*.08*math.sin(i*1.26),r*.05,'#d9b84a') for i in range(5)]
def trompette(c,x,y,r,a):
    u=unit(r_(a)); o=np.array([-u[1],u[0]]); p=np.array([x,y],float); b=p-u*r*2.2; c.fill(s3([b+u*r*.5+o*r*.12,p+o*r*.50,p-o*r*.50,b+u*r*.5-o*r*.12]),'#d9d6ea'); c.fill(s3([b+u*r*.5,p,p-o*r*.50,b+u*r*.5-o*r*.12]),'#f1eff8'); feuille(c,b-u*r*.2,a,r*1.25,r*.25,'ovale','#5a9660','#7cb676','#cfe8a8',veins=0)
    t=np.linspace(0,2*np.pi,241); q=r*(.80+.30*np.abs(np.cos(t*2.5))**7); f=lambda q,t:p+np.outer(np.cos(t)*q,o)+np.outer(np.sin(t)*q*.60,u); c.fill(s3(f(q,t)),'#ffffff'); c.fill(s3(f(q[:121],t[:121])),'#eceaf6'); [c.line(s3(np.vstack([p,f(np.array([r*1.02]),np.array([k*2*np.pi/5]))])),'#c9c4e0',2) for k in range(5)]; c.fill(s3(f(np.full(60,r*.20),np.linspace(0,6.283,60))),'#b7c98a')
def bille(c,x,y,r,ca,cb,n=20,l=.42):
    [c.line(s3([(x,y),(x+r*(1+l)*math.cos(t),y+r*(1+l)*math.sin(t))]),cb,2) for t in np.linspace(0,2*np.pi,n,endpoint=False)]; c.circ((x*S,y*S),r*S,ca); [c.line(s3([(x+r*.6*math.cos(t),y+r*.6*math.sin(t)),(x+r*.95*math.cos(t),y+r*.95*math.sin(t))]),cb,1.7) for t in np.linspace(.2,6.4,11)]; c.circ(((x-r*.3)*S,(y-r*.3)*S),r*.2*S,'#ffffff',.35)
def fleur5(c,x,y,r,w,ca,cb,o=-90,kind='petale',co='#fff0b0',cr=.18,nerv=None):
    for i in range(5):
        a=o+72*i; petale(c,(x,y),a,r,r*w,ca,cb,kind)
        if nerv: [c.line(s3([(x+r*.22*math.cos(r_(a+d)),y+r*.22*math.sin(r_(a+d))),(x+r*.78*math.cos(r_(a+d)),y+r*.78*math.sin(r_(a+d)))]),nerv,1.4,.8) for d in (-10,0,10)]
    c.circ((x*S,y*S),r*cr*S,co)
def ombellec(c,x,y,r,n=30,br=True):
    b=np.array([x,y+r*.66]); P=[np.array([x+r*math.sqrt((i+.5)/n)*math.cos(i*2.4),y+r*.36*math.sqrt((i+.5)/n)*math.sin(i*2.4)]) for i in range(n)]
    if br: [(c.line(s3([b,b+unit(r_(a))*r*.52]),'#5f9a62',2.6),[c.line(s3([b+unit(r_(a))*r*.24,b+unit(r_(a))*r*.24+unit(r_(a+d))*r*.22]),'#5f9a62',1.8) for d in (-32,32)]) for a in (172,146,118,62,34,8)]
    [c.line(s3([b,(b+p)/2+[0,r*.04],p]),'#8fb072',1.8) for p in P]
    for i,p in sorted(enumerate(P),key=lambda z:z[1][1]):
        for k in range(8): d=(0,0) if k==7 else (r*.085*math.cos(k*.9),r*.06*math.sin(k*.9)); c.circ(((p[0]+d[0])*S,(p[1]+d[1])*S),r*.052*S,'#ffffff' if k%2 else '#efeaf8')
    c.circ((x*S,(y-r*.05)*S),r*.06*S,'#6a1f4a')
def grappe(c,p,a,L,n,r,cv,cols,ax,vert=0):
    P=[np.array(p,float)]
    for i in range(1,31): P.append(P[-1]+unit(r_(a)+cv*i/30)*L/30)
    P=np.array(P); c.fill(s3(taper(P,4,1.8)),ax)
    for i in range(n): j=int(3+i*26/n); d=P[j+1]-P[j-1]; o=np.array([-d[1],d[0]])/np.hypot(*d); k=1-.48*i/n; e=P[j]+o*(1 if i%2 else -1)*r*1.1*k; c.line(s3([P[j],e]),ax,1.7); boule(c,e[0],e[1],r*k,cols[0] if i<n-vert else '#8fae5a',cols[1])
def bec(c,x,y,a,l,ca='#4f8f5e',cb='#79b276'): feuille(c,(x,y),a,l*.30,l*.10,'ovale','#8a5a4a','#a87460','#d9b090',veins=0); feuille(c,np.array([x,y])+unit(r_(a))*l*.2,a,l*.85,l*.055,'epee',ca,cb,cb,veins=0)
# --- recettes ---
def poireau():
    b=(180,516)
    def l1(c): [feuille(c,b,a,l,9,'epee','#2f7a78','#4c9c92','#bfe6d8',veins=0,cv=v) for a,l,v in ((-160,170,.6),(-142,204,.5),(-124,186,.3),(-20,170,-.6),(-38,204,-.5),(-56,186,-.3),(-102,140,.1),(-78,140,-.1))]
    def l2(c): [tige(c,(b,(180+(x-180)*.35,410),(x,y)),6,4.4,'#7fa88a') for x,y in ((180,190),(102,300),(262,290))]
    def l3(c): globe(c,180,184,56,'#8e4f9c','#c792d2','#f6e2f6'); globe(c,262,282,36,'#8e4f9c','#c792d2','#f6e2f6',70); feuille(c,(102,310),-90,74,17,'goutte','#cdb7d6','#eadff0','#ffffff',veins=2)
    return 'ville','crepuscule',[l1,l2,l3]
def arabette():
    b=(180,514); E=((108,236),(184,166),(256,246))
    def l1(c): rosette(c,b,86,15,'spatule',(G5,G2),(-176,-160,-145,-130,-115,-65,-50,-35,-20,-4),.14,veins=1)
    def l2(c):
        for x,y in E:
            q=tige(c,(b,(180+(x-180)*.3,400),(x,y)),3.6,2.3,'#7f9f66')
            for n,j in enumerate(range(13,38,3)): s_=1 if n%2 else -1; p=q[j]; m=p+[s_*15,-7]; c.line(s3([p,m]),'#7f9f66',1.7); c.line(s3([m,m+[s_*24,-22]]),'#a8bf78',3.6)
            [feuille(c,q[j],-90+s_*44,34,6,'lance',*G2,veins=0) for j,s_ in ((8,-1),(10,1))]
    def l3(c): [croix(c,x+dx,y+dy,11,o=dx) for x,y in E for dx,dy in ((0,-14),(-14,-4),(14,-4),(-6,6),(7,6))]
    return 'mur','aube',[l1,l2,l3]
def aster():
    b=(180,516); D=[]
    def tete(c,p,a,k,gr=False):
        p=np.asarray(p,float); u=unit(r_(a)); e=p+u*17*k
        if gr: [c.line(s3([e,e+unit(r_(a+d))*15*k]),'#ffffff',1.3,.9) for d in range(-54,55,12)]
        else: [petale(c,e-u*2,a+d,13*k,2.3*k,'#e3bfe0','#ffffff','spatule') for d in (-74,-54,-36,-18,0,18,36,54,74)]
        feuille(c,p,a,21*k,5.6*k,'ovale','#3f8a6a','#63aa84','#cfe8c0',veins=0)
        if not gr: [boule(c,*(e+unit(r_(a+d))*4*k),1.7*k,'#f3c545') for d in (-60,0,60)]
    def l1(c):
        q=tige(c,(b,(174,350),(182,150)),6.4,3,'#7a9a6a'); D.append((q[39],-90,0))
        for n,j in enumerate(range(9,38,3)):
            s_=1 if n%2 else -1; p=q[j]; L=(38-j)*4.1+30; e=p+unit(r_(-90+s_*40))*L; t=tige(c,(p,(p+e)/2+[s_*9,9],e),2.8,1.7,'#7a9a6a'); D.append((e,-90+s_*22,n)); m=max(1,min(4,int(L/32)))
            for i in range(m): f=t[int(12+i*22/m)]; w=-1 if i%2 else 1; g=f+np.array([w*13,-17]); c.line(s3([f,g]),'#7a9a6a',1.5); D.append((g,-90+w*24,n+i+1))
            feuille(c,p,-90+s_*62,30,2.6,'epee',*G2,veins=0)
        [feuille(c,q[j],-90+s_*50,84-j*2,5.5,'epee',*G2,veins=0) for j,s_ in ((2,-1),(3,1),(5,-1),(7,1))]
    def l2(c): [tete(c,p,a,1.05,n%5==3) for p,a,n in D]
    return 'ville','ete',[l1,l2]
def bette():
    b=(180,516); K=('#2a7552','#429468','#ef9db0')
    def l1(c): [feuille(c,rep(b,a,l,0,34,0),a,l,r,'ovale',*K,crn=.06,k=5,veins=4,lw=2.4,cv=v,pet=b,pc='#c9506e') for a,l,r,v in ((-164,120,36,.2),(-134,138,40,.1),(-16,120,36,-.2),(-46,138,40,-.1))]
    def l2(c):
        for (x,y),w in zip(((104,216),(182,142),(258,228)),(3.4,4.4,3.4)):
            q=tige(c,(b,(180+(x-180)*.3,390),(x,y)),7,w-1,'#b85a72')
            for j in range(13,40,2):
                p=q[j]; [boule(c,p[0]+d*(8-j*.09),p[1]+(3 if d else -2),4.6-j*.045,('#a9c46e','#c8da8e')[(j+d)%2],'#fbffd8') for d in (-1,0,1)]
                if j%8==5: feuille(c,p,-90+(56 if j%16==5 else -56),30-j*.35,8,'lance',*K,veins=1)
    def l3(c): [feuille(c,rep(b,a,l,0,20,0),a,l,r,'ovale','#358a5e','#56ab78','#f7b3c2',crn=.07,k=5,veins=4,lw=2.4,cv=v,pet=b,pc='#d8607c') for a,l,r,v in ((-176,104,31,.2),(-148,112,34,.1),(-4,104,31,-.2),(-32,112,34,-.1),(-112,92,30,0),(-68,92,30,0))]
    return 'colline','crepuscule',[l1,l2,l3]
def chenopode():
    b=(180,518); rg=R0(5)
    def ep(c,p,a,L,k=1):
        for i in range(int(L/5)): t=i*5; e=np.asarray(p,float)+unit(r_(a))*t; w=(1-t/L)*6.5*k+2; [boule(c,e[0]+d*w,e[1]+rg.uniform(-2,2),4.2*k,('#b9d3b2','#dcebcf','#cfe2c4')[(i+d)%3],'#ffffff') for d in (-1,0,1)]
    def l1(c):
        q=tige(c,(b,(176,340),(182,196)),10,4,'#8fa86e'); [c.line(s3(q[:34]+[d,0]),'#c0506e',1.5,.8) for d in (-1.6,1.8)]
        for n,j in enumerate(range(4,37,4)):
            s_=1 if n%2 else -1; p=q[j]; l=88-j*1.35; feuille(c,p+np.array([s_*12,-8]),-90+s_*(64-j*.4),l,l*.40,'patte',*G4,veins=3,pet=p,pc='#8fa86e',cv=s_*.1)
            if j>14: e=p+np.array([s_*34,-46]); tige(c,(p,p+[s_*24,-14],e),2.6,2,'#8fa86e'); ep(c,e+[0,6],-90+s_*10,46,.8)
        [c.circ((x*S,y*S),1.2*S,'#ffffff',.6) for x,y in zip(rg.normal(180,42,90),rg.uniform(210,420,90))]
    def l2(c): [ep(c,(182+s_*4,y),-90+s_*24,l,.8) for s_ in (-1,1) for y,l in ((262,56),(232,50),(204,38))]; ep(c,(182,236),-90,118,1.1)
    return 'ville','aube',[l1,l2]
def chicoree():
    b=(180,516); F=((106,222,36),(210,160,41),(266,276,34),(144,336,26))
    def l1(c): rosette(c,b,112,25,'pissenlit',(G5,G1),(-174,-152,-130,-50,-28,-6),.08,k=5,veins=0)
    def l2(c):
        q=tige(c,(b,(196,380),(206,300),(210,164)),6,3.6,'#7f9f72')
        for x,y,j in ((106,222,16),(266,276,12),(144,336,8)): p=q[j]; tige(c,(p,(p+[x,y])/2+[0,16],(x,y)),4,3,'#7f9f72'); feuille(c,p,-90+(40 if x>180 else -40),34,6,'fleche',*G1,veins=0)
        for j,s_ in ((24,-1),(30,1)): p=q[j]; e=p+[s_*17,-22]; c.line(s3([p,e]),'#7f9f72',3.4); feuille(c,e+[0,5],-90+s_*8,25,7.5,'ovale','#3f7f8a','#6aa8b0','#cfe8d8',veins=0); petale(c,e+np.array([0,-15]),-90+s_*8,12,3.4,'#4f7fd6','#8fb2f2')
    def fl(c,x,y,r):
        soleil(c,x,y,r,((18,1,.125,'#4a78d2','#7ea6ee'),(14,.76,.12,'#5a8ae0','#96b9f5'),(8,.44,.10,'#6f9aea','#b3ccf9')))
        for i in range(12): e=unit(i*.5236); c.line(s3([(x+e[0]*r*.08,y+e[1]*r*.08),(x+e[0]*r*.34,y+e[1]*r*.34)]),'#24408e',2.2); c.circ(((x+e[0]*r*.36)*S,(y+e[1]*r*.36)*S),r*.035*S,'#ffffff')
    return 'colline','ete',[l1,l2,lambda c:[fl(c,*f) for f in F]]
def cirsech():
    b=(180,518); F=((86,250,17),(134,198,19),(184,160,21),(236,204,19),(284,262,17),(158,276,16),(222,288,16))
    def l1(c):
        q=tige(c,(b,(180,400),(182,300)),7,5,'#7f9f66'); [tige(c,(pt(q,34-abs(x-180)*.10),((x+182)/2,y+56),(x,y+r*.7)),3.8,3,'#7f9f66') for x,y,r in F]
        for n,j in enumerate((3,8,13,18,24,30)): s_=1 if n%2 else -1; piquante(c,q[j],-90+s_*(74-j*.5),112-j*1.4,24-j*.2,G2,cv=-s_*.25)
    return 'colline','hiver',[l1,lambda c:[chardon(c,x,y,r,'#a86fc0','#d3a4e2') for x,y,r in F]]
def cirsecom():
    b=(180,518); F=((180,186,38),(98,284,27),(264,276,28)); K=('#2f7058','#478c6e','#cfe8b8')
    def l1(c):
        for x,y,r in F[::-1]:
            q=tige(c,(b,(180+(x-180)*.3,410),(x,y+r*.8)),7,5,'#5f8f62')
            for j in range(5,37,3):
                p=q[j]; a=di(q,j)
                for s_ in (-1,1): o=unit(r_(a+s_*90)); e=p+o*13+unit(r_(a))*5; c.fill(s3([p-unit(r_(a))*9,e,p+unit(r_(a))*9]),K[1] if s_>0 else K[0]); c.line(s3([e,e+(o+unit(r_(a))*.4)*6]),'#f6ecb0',1.8)
        for x,y,a,l,v in ((180,496,-168,136,.3),(180,496,-12,136,-.3),(178,430,-150,122,.2),(182,430,-30,122,-.2),(176,366,-132,84,.1),(184,366,-48,84,-.1)): piquante(c,(x,y),a,l,l*.27,K,cv=v,lg=8)
    return 'colline','crepuscule',[l1,lambda c:[chardon(c,*f) for f in F]]
def liseron():
    t=np.linspace(0,1,240); Q=np.stack([180+(15-5*t)*np.sin(t*22),516-t*386],1); F=((100,238,37,1),(258,196,38,0),(264,346,32,1),(98,392,29,0)); X=[(j,s_) for j,s_ in ((24,-1),(52,1),(84,-1),(110,1),(140,-1),(168,1),(196,-1),(222,1))]
    def l1(c): c.fill(s3(taper(Q,4.4,2.6)),'#6f9a5e')
    def l2(c): c.fill(rect(175.5,122,9,400),'#8d6a62'); c.fill(rect(175.5,122,3.4,400),'#a9837a')
    def l3(c):
        for k in range(8):
            m=(t*22/(2*math.pi)>=k*.5+.0)&(t*22/(2*math.pi)<k*.5+.5)
            if k%2==0 and m.sum()>3: c.fill(s3(taper(Q[m],4.2,3.4)),'#83b06c')
        for x,y,r,_ in F: j=int(np.argmin(np.abs(Q[:,1]-y-46))); tige(c,(Q[j],((Q[j][0]+x)/2,y+40),(x,y)),2.8,2.4,'#83b06c')
        for j,s_ in X: p=Q[j]; feuille(c,p+np.array([s_*17,-3]),-90+s_*(104 if j<120 else 80),56-j*.09,20-j*.03,'fleche','#2f7a5a','#4a9a70','#c6ecc0',veins=2,pet=p,pc='#83b06c')
    return 'ville','nuit',[l1,l2,l3,lambda c:[entonnoir(c,x,y,r,*(('#d9789f','#f2adc6') if k else ('#dfd3ea','#ffffff')),et='#ffffff' if k else '#f6c6d8') for x,y,r,k in F]]
def crepide():
    b=(180,514); F=((78,262,20),(126,206,23),(172,250,18),(208,160,26),(258,214,22),(292,284,19))
    def l1(c): rosette(c,b,104,21,'pissenlit',(G5,G2),(-176,-156,-136,-116,-64,-44,-24,-4),.12,k=4,veins=0)
    def l2(c):
        for m,L in (((132,352),F[:3]),((232,340),F[3:])):
            tige(c,(b,(180+(m[0]-180)*.3,430),m),4.6,3.8,'#8a9f5e'); [tige(c,(m,((m[0]+x)/2,(m[1]+y)/2+18),(x,y+4)),3.2,2.6,'#8a9f5e') for x,y,_ in L]; feuille(c,m,-90+(30 if m[0]>180 else -30),22,3.6,'lance',*G2,veins=0)
        for x,y,r in F: feuille(c,(x,y+r*.95),-90,r*.9,r*.42,'ovale','#4f8a5a','#74ac72','#d8ecb0',veins=0)
        for x,y in ((106,300),(272,250)): c.line(s3([(x+(-6 if x>180 else 8),y+26),(x,y+6)]),'#8a9f5e',2.6); feuille(c,(x,y+9),-90,20,6.5,'ovale','#4f8a5a','#74ac72','#d8ecb0',veins=0); petale(c,(x,y-6),-90,9,3,'#f0b830','#ffd860')
    return 'colline','aube',[l1,l2,lambda c:[soleil(c,x,y,r,JAUNE) for x,y,r in F]]
def datura():
    b=(180,520); K=('#255f56','#397c6a','#b8e0b0')
    def l1(c):
        tige(c,(b,(178,440),(180,356)),13,9,'#6f7f6a'); [tige(c,((180,360),(180+s_*38,322),(180+s_*74,282)),8,5,'#6f7f6a') for s_ in (-1,1)]; tige(c,((180,360),(182,320),(180,290)),7,5,'#6f7f6a')
        for x,y,a,l,v in ((178,470,-166,118,.2),(182,470,-14,118,-.2),(152,336,-172,96,.1),(208,336,-8,96,-.1),(110,290,-134,74,.1),(252,290,-46,74,-.1)): feuille(c,rep((x,y),a,l,0,16,0),a,l,l*.36,'datura',*K,veins=4,cv=v,pet=(x,y),pc='#6f7f6a')
    def l2(c): trompette(c,180,176,46,-90); trompette(c,96,232,32,-112); tige(c,((250,286),(262,276),(264,262)),5,4,'#6f7f6a'); feuille(c,(264,272),-90,22,17,'ovale','#5a9660','#7cb676','#cfe8a8',veins=0); bille(c,264,236,24,'#5f9a62','#dff0b8')
    def l3(c): [feuille(c,rep((x,y),a,l,0,14,0),a,l,l*.38,'datura','#2f7060','#48907a','#c6ecc0',veins=4,cv=v,pet=(x,y),pc='#6f7f6a') for x,y,a,l,v in ((176,404,-150,92,.1),(184,404,-30,92,-.1),(180,366,-90,62,0))]
    return 'ville','nuit',[l1,l2,l3]
def carotte():
    b=(180,518); F=((176,184,68),(92,280,42)); K=('#3a8262','#58a37a','#c8ecc0')
    def l1(c): [pinnee(c,b,a,l,5,30,*K,kind='senecon',cv=v,ratio=.36,tk=1.1,k=3) for a,l,v in ((-172,128,.35),(-148,146,.2),(-124,132,.1),(-8,128,-.35),(-32,146,-.2),(-56,132,-.1))]
    def l2(c):
        for x,y,w in ((176,228,6.4),(92,306,4.6),(270,318,4.6)):
            q=tige(c,(b,(180+(x-180)*.35,420),(x,y)),w,w-2,'#7fa06c'); [c.line(s3([p,p+[s_*4.6,2]]),'#dcecc0',1.1,.9) for p in q[3:37:2] for s_ in (-1,1)]
    def l3(c):
        o=np.array([270,318.]); [tige(c,(o,(270+d*2.1,292),(270+d*.62,252+abs(d)*.18)),2,1.8,'#a89a62') for d in range(-20,21,5)]; [(boule(c,270+d*.62+rx,250+abs(d)*.18+ry,3.6,'#b98a5a','#f6dcae')) for d in range(-20,21,5) for rx,ry in ((-3,0),(3,1),(0,-4))]
        for x,y,r in F: ombellec(c,x,y,r)
    return 'colline','ete',[l1,l2,l3]
def fraisier():
    b=(180,516); K=('#2c7452','#449268','#c8f0c0')
    def fo(c,x,y,a,l): tige(c,(b,((x+180)/2,(y+516)/2+14),(x,y)),3,2.4,'#a8605e'); folioles(c,(x,y),a,l,l*.60,3,84,'ovale',K,.92,veins=3,crn=.16,k=7)
    def l1(c): [fo(c,*v) for v in ((82,430,-150,46),(278,430,-30,46),(128,396,-116,46),(234,396,-64,46))]; tige(c,(b,(280,500),(322,514)),2.6,2,'#c0605e')
    def l2(c): [fo(c,*v) for v in ((112,488,-168,42),(248,488,-12,42),(180,446,-90,50))]
    def l3(c):
        for x,y in ((184,238),(100,300),(262,290),(148,344)): tige(c,(b,(180+(x-180)*.35,430),(x,y)),3.4,2.6,'#a8605e')
    def l4(c):
        for x,y,r in ((184,206,35),(148,336,18)):
            [petale(c,(x,y+r*.72),a,r*.86,r*.24,'#4f9460','#74b87a','ovale') for a in (-172,-146,-34,-8,-112,-68)]; P=half('coeur',r*2,r*1.0); c.circ((x*S,y*S),r*S,'#d8323a'); c.circ(((x-r*.2)*S,(y-r*.2)*S),r*.72*S,'#ea4a4c'); [boule(c,x+r*.88*math.sqrt((i+.5)/46)*math.cos(i*2.4),y+r*.88*math.sqrt((i+.5)/46)*math.sin(i*2.4),r*.075,'#a81c2c','#ffb0a0') for i in range(46)]
        for x,y,r in ((100,276,29),(262,264,31)): [folioles(c,(x,y),36+72*i,r*1.04,r*.30,1,0,'petale',K,veins=0) for i in range(5)]; fleur5(c,x,y,r*.92,.40,'#f0ba2c','#ffdc5c',co='#f3b024',cr=.24); [boule(c,x+r*.30*math.cos(i*.52),y+r*.30*math.sin(i*.52),r*.055,'#ffeb9a') for i in range(12)]
    return 'ville','crepuscule',[l1,l2,l3,l4]
def vergerette():
    b=(180,518); D=[]
    def l1(c):
        q=tige(c,(b,(178,340),(180,138)),8,3,'#7f9a62')
        for n,j in enumerate(range(1,22)): s_=1 if n%2 else -1; feuille(c,q[j],-90+s_*(66-j*.6),88-j*1.7,6.4-j*.08,'epee',*(G2 if n%3 else G3),veins=0,cv=s_*.35)
        for n,j in enumerate(range(17,38,2)):
            s_=1 if n%2 else -1; p=q[j]; L=(39-j)*4+22; e=p+unit(r_(-90+s_*44))*L; t=tige(c,(p,(p+e)/2+[s_*8,8],e),2.6,1.6,'#7f9a62'); D.append(e); m=max(2,int(L/17))
            for i in range(m): f=t[int(8+i*30/m)]; w=-1 if i%2 else 1; g=f+np.array([w*9,-12]); c.line(s3([f,g]),'#7f9a62',1.3); D.append(g)
        D.append(q[39])
    def l2(c):
        for i,p in enumerate(D): feuille(c,p+np.array([0,5]),-90,10,3.6,'ovale','#4f8f5e','#74b078','#d8f0c0',veins=0); [petale(c,p-np.array([0,3]),-90+d,7.4,1.5,'#efe6f4','#ffffff','spatule') for d in (-80,-52,-26,0,26,52,80)]; c.circ((p[0]*S,(p[1]-4)*S),1.9*S,'#f3cf56')
    return 'ville','hiver',[l1,l2]
def bdg(musc):
    b=(180,516); K=(('#2f7a60','#49987a','#c4ecc8') if not musc else ('#337a50','#54a06c','#d4f2bc')); f=('#c9609e','#ec9cc8','#8a2f6a') if not musc else ('#a45cc0','#cf9ae2','#6a2f8a'); T_=((102,262),(186,188),(266,270))
    def l1(c):
        for a,l,v in ((-174,130,.35),(-154,142,.25),(-130,136,.12),(-108,116,.05),(-6,130,-.35),(-26,142,-.25),(-50,136,-.12),(-72,116,-.05)): pinnee(c,b,a,l,5,(26 if not musc else 25),*K,kind='senecon' if not musc else 'ovale',cv=v,ratio=.42 if not musc else .60,tk=1.15,**(dict(k=3) if not musc else dict(crn=.18)))
    def l2(c):
        for x,y in T_:
            tige(c,(b,(180+(x-180)*.35,410),(x,y)),4.4,3.4,'#a8605e'); [c.line(s3([(x,y),(x+dx,y+dy)]),'#a8605e',2.4) for dx,dy in ((-28,-26),(0,-36),(28,-26),(-34,2),(34,2))]
        for x,y in T_[:1]+T_[2:]: s_=-1 if x<180 else 1; [bec(c,x+dx,y+dy,a,62) for dx,dy,a in ((-34*s_*-1,2,-90+s_*16),(28*s_,-26,-90+s_*8))]
        bec(c,186-34,190,-104,66); bec(c,186+34,190,-76,66)
    def l3(c): [fleur5(c,x+dx,y+dy,r,.30 if not musc else .36,f[0],f[1],o=-90+dx,nerv=f[2],co='#fbe6b0',cr=.15) for x,y in T_ for dx,dy,r in (((0,-40,21),(-30*(1 if x<180 else -1),-28,18)) if x!=186 else ((-26,-30,21),(26,-30,21),(0,-52,22)))]
    return ('ville','ete',[l1,l2,l3]) if not musc else ('colline','crepuscule',[l1,l2,l3])
def drave():
    b=(180,514); E=((74,300),(116,222),(164,262),(196,170),(244,226),(288,306))
    def l1(c): rosette(c,b,66,11,'lance',(G5,G2),(-178,-164,-150,-136,-122,-108,-72,-58,-44,-30,-16,-2),.16,veins=1)
    def l2(c):
        for x,y in E:
            q=tige(c,(b,(180+(x-180)*.35,420),(x,y)),2.8,2,'#a07a72')
            for n,j in enumerate(range(18,37,4)): s_=1 if n%2 else -1; p=q[j]; m=p+[s_*17,-12]; c.line(s3([p,m]),'#a07a72',1.5); feuille(c,m,-90+s_*46,21,6.6,'ovale','#a9bf82','#cfdda6','#f4f9d8',veins=0)
    def bf(c,x,y,r):
        for i in range(4): [petale(c,(x,y),45+90*i+d,r,r*.19,'#e9ebfa','#ffffff','spatule') for d in (-12,12)]
        c.circ((x*S,y*S),r*.17*S,'#dfe28a')
    return 'mur','hiver',[l1,l2,lambda c:[bf(c,x+dx,y+dy,r) for x,y in E for dx,dy,r in ((0,-12,13),(-13,2,11),(13,2,11))]]
def reveil():
    b=(180,518); K=('#5a9a4a','#82bd5e','#e6f4a8'); C_=((82,238),(124,184),(180,162),(236,184),(278,238))
    def l1(c):
        q=tige(c,(b,(180,420),(180,318)),8,6,'#a8685e')
        for n,j in enumerate(range(2,34,3)): s_=1 if n%2 else -1; feuille(c,q[j],-90+s_*(74-j*.5),44+j*.55,14+j*.14,'spatule','#3a8a58','#58aa70','#d0f0b0',crn=.06,k=9,veins=1)
        [tige(c,((180,320),(180+(x-180)*.55,274),(x,y)),4.4,3.4,'#9aa85e') for x,y in C_]
    def l2(c): [feuille(c,(180,320),a,56,24,'spatule',*K,crn=.05,k=9,veins=2) for a in (-176,-140,-90,-40,-4)]
    def l3(c):
        for x,y in C_:
            a0=math.degrees(math.atan2(y-320,x-180)); [feuille(c,(x,y),a0+d,34,18,'spatule','#8dbb3e','#b9d95c','#f6fbbe',crn=.05,k=9,veins=1) for d in (-118,118,0)]
            for d in (-60,60,180): p=np.array([x,y])+unit(r_(a0+d))*11; boule(c,*p,5.2,'#e3c63a','#fff6b0'); boule(c,p[0],p[1]-6,2.6,'#9ac04a')
            boule(c,x,y,5.6,'#eed24a','#fffbd0')
    return 'colline','nuit',[l1,l2,l3]
RECETTES.clear(); RECETTES.update({'allium-ampeloprasum':poireau,'arabidopsis-thaliana':arabette,'aster-squamatus':aster,'beta-vulgaris':bette,'chenopodium-album':chenopode,'cichorium-intybus':chicoree,'cirsium-arvense':cirsech,'cirsium-vulgare':cirsecom,'convolvulus-arvensis':liseron,'crepis-sancta':crepide,'datura-stramonium':datura,'daucus-carota':carotte,'duchesnea-indica':fraisier,'erigeron-canadensis':vergerette,'erodium-cicutarium':lambda:bdg(False),'erodium-moschatum':lambda:bdg(True),'erophila-verna':drave,'euphorbia-helioscopia':reveil})
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p: print(p.map(rendre,sys.argv[1:] or list(RECETTES)))
