"""Sixieme lot : communes, suite (121 a 141)."""
from plantes7 import *
PTS['oreille']=[(0,0),(-.03,.16),(-.10,.62),(-.04,.98),(.05,.60),(.13,.34),(.26,.36),(.50,.46),(.74,.36),(1,0)]
PTS['tronque']=[(0,0),(.0,.50),(.03,.80),(.12,.96),(.28,1),(.50,.80),(.68,.48),(.84,.20),(1,0)]
def epidense(c,p,a,L,R,cols,n=40,cv=0,l=1,w=.30,kind='goutte',fin=.35,ec=60):
    for i in range(n)[::-1]:
        t=i/(n-1); r=R*(1-(1-fin)*t**1.5)*min(1,.6+t*4); [petale(c,rep(p,a,L,cv,L*t,s_*r*.35),a+math.degrees(cv*t)+s_*(ec-20*t)+((i*37)%21-10),r*l,r*w,*cols[(i+s_)%len(cols)],kind) for s_ in (-1,1,0)]
def ronde(c,x,y,r,a,cols,pet=None,n=7,creux=.14,pc='#8fae72',nv='#d8f0c8'):
    """feuille ronde a lobes, ouverte vers le petiole ; a = direction de la pointe"""
    if pet is not None: tige(c,(pet,((pet[0]+x)/2,(pet[1]+y)/2+8),(x,y)),3,2.2,pc)
    t=np.linspace(-160,160,161); g=1-creux*np.abs(np.sin(np.radians(t/160*90*n)+(math.pi/2 if n%2==0 else 0)))**4; g=g*(.93+.07*np.cos(np.radians(t))); f=lambda t,g:np.stack([x+r*g*np.cos(np.radians(t+a)),y+r*g*np.sin(np.radians(t+a))],1); E=f(t,g)
    c.fill(s3(np.vstack([[(x,y)],E])),cols[0]); c.fill(s3(np.vstack([[(x,y)],E[80:]])),cols[1]); [c.line(s3([(x,y),(x+r*.84*math.cos(r_(a+d)),y+r*.84*math.sin(r_(a+d)))]),nv,1.6,.85) for d in np.linspace(-138,138,n)]
def pepins(c,q,js,cols,r=3.2,n=7):
    for j in js:
        p=pt(q,j)
        for i in range(n): t=i*2.4; boule(c,p[0]+r*1.5*math.sqrt(i+.3)*math.cos(t)*.62,p[1]+r*1.5*math.sqrt(i+.3)*math.sin(t)*.62,r,cols[i%len(cols)])
def capj(c,x,y,r,rouge=False,a=None):
    """petit capitule jaune a ligules ; a donne une tete vue de cote, avec le dessous rougeatre"""
    if a is None: soleil(c,x,y,r,((14,1,.13,'#eeb42a','#ffd656'),(10,.68,.13,'#f8cc44','#ffe88c'),(6,.36,.13,'#ffe070','#fff4b8'))); return
    [petale(c,(x,y),a+d,r*1.25,r*.17,'#c9603a' if rouge and i%2 else '#eeb42a','#ffd656','spatule') for i,d in enumerate((-46,46,-30,30,-14,14,0))]; feuille(c,np.array([x,y])-unit(r_(a))*r*.95,a,r*1.35,r*.42,'ovale','#4f8f5e','#79b276','#d8f0b8',veins=0)
def amarante():
    b=(180,522); K=(('#2f7f56','#4fa06c','#dcf4cc'),('#3a8a5c','#5fae74','#e4f8d2')); V=(('#7f9f5a','#b4cc84'),('#96b46c','#cfe2a2'),('#6f9052','#a0bc74'))
    def l1(c):
        q=tige(c,(b,(176,400),(180,250)),11,6,'#b0797a'); c.line(s3(q+[2,0]),'#dcb29c',2.4); poils(c,q,24,6)
        for j,s_,l in ((4,-1,92),(7,1,92),(12,-1,86),(16,1,84),(21,-1,72),(25,1,68),(30,-1,54),(33,1,50)): p=q[j]; a=-90+s_*(66-j*.4); e=p+unit(r_(a))*24; feuille(c,e,a,l,l*.38,'goutte',*K[j%2],veins=6,cv=s_*.12,pet=p,pc='#c08a84',crn=.03,k=9)
    def l2(c): [epidense(c,p,a,L,R,V,int(L*.42),v,1,.24) for p,a,L,R,v in (((174,322),-140,74,13,.3),((186,322),-40,74,13,-.3),((175,288),-122,104,15,.25),((185,288),-58,104,15,-.25))]
    def l3(c): epidense(c,(180,276),-90,150,21,V,58,.04,1,.23)
    return 'ville','crepuscule',[l1,l2,l3]
def panicaut():
    b=(180,524); K=('#6fa594','#9cc8b2','#f4faea'); F=((180,176,17),(104,206,15),(256,206,15),(60,266,13),(300,266,13),(140,268,12),(222,268,12))
    def l1(c): [piquante(c,b,a,l,34,K,v,col='#f4faea',lg=7) for a,l,v in ((-172,132,.2),(-8,132,-.2),(-146,150,.12),(-34,150,-.12),(-118,134,.05),(-62,134,-.05))]
    def l2(c):
        q=tige(c,(b,(180,430),(180,196)),6,3.6,'#a9cbb6')
        for x,y,r in F[1:]: j=20 if y<240 else (12 if y>262 and x in(60,300) else 26); p=q[j]; tige(c,(p,((p[0]+x)/2+(8 if x<180 else -8),p[1]-40),(x,y+r)),4,2.6,'#a9cbb6')
        for j in (12,20,26): [piquante(c,q[j],a,34,9,K,0,'cirse','#f4faea',5) for a in (-168,-12,-140,-40)]
    def l3(c):
        for x,y,r in F:
            for i in range(8): a=45*i+10; e=np.array([x,y])+unit(r_(a))*r*2.35; petale(c,(x,y),a,r*2.2,r*.24,'#86b8a6','#c4e0ce','lance'); c.line(s3([np.array([x,y])+unit(r_(a))*r*1.9,e]),'#f4faea',1.6)
            globe(c,x,y,r,'#a9c4cc','#d9e8ee','#ffffff',34)
    return 'colline','aube',[l1,l2,l3]
def chondrille():
    b=(180,522); ST=(((180,522),(170,400),(150,300),(168,128)),((180,500),(220,400),(236,300),(262,160)),((178,480),(120,400),(100,330),(72,206)),((190,410),(260,360),(280,300),(312,232)),((172,400),(130,330),(128,260),(112,150)),((206,360),(214,280),(208,220),(218,122))); Q=[]; COL='#5f9a72'
    def l0(c): rosette(c,b,104,18,'pissenlit',(('#6f8a52','#93ab6c','#e4ecc0'),('#7f8f56','#a8b878','#eef2cc')),(-172,-150,-126,-54,-30,-8),.12,k=4,veins=0)
    def l1(c):
        for P in ST:
            q=tige(c,P,4.6,2,COL); Q.append(q); c.line(s3(q),'#a4d0a0',1.1)
            for j,s_ in ((14,1),(22,-1),(30,1)): e=q[j]+unit(r_(di(q,j)+s_*30))*(46-j*.7); tige(c,(q[j],(q[j]+e)/2+[s_*3,0],e),2.2,1.4,COL); feuille(c,q[j],di(q,j)+s_*16,26,2.4,'epee','#4f8a62','#76b084','#cfe8c0',veins=0)
        [c.line(s3([p,p+unit(r_(130 if k else 50))*7]),'#e6f0c8',1.5) for j in range(1,10) for k in (0,1) for p in [Q[0][j]]]
    def l2(c):
        for i,j,s_ in ((0,14,1),(0,22,-1),(0,30,1),(1,14,1),(1,22,-1),(1,30,1),(2,22,-1),(2,30,1),(3,22,-1),(4,30,1),(5,14,1),(5,30,1)): q=Q[i]; e=q[j]+unit(r_(di(q,j)+s_*30))*(46-j*.7); soleil(c,e[0],e[1],13,((9,1,.20,'#eeb42a','#ffd95e'),(6,.55,.20,'#f8cc44','#ffee9c')))
        for q in Q: p=q[39]; soleil(c,p[0],p[1],14.5,((10,1,.19,'#eeb42a','#ffd95e'),(6,.55,.20,'#f8cc44','#ffee9c')))
        for i,j in ((2,14),(3,14),(4,14),(4,22),(5,22),(3,30)): q=Q[i]; s_={14:1,22:-1,30:1}[j]; e=q[j]+unit(r_(di(q,j)+s_*30))*(46-j*.7); feuille(c,e+[0,5],-90+s_*10,15,3.4,'ovale','#4f8a62','#76b084','#cfe8c0',veins=0)
    return 'ville','ete',[l0,l1,l2]
def vesicules():
    b=(180,520); Q=[]
    def l1(c): rosette(c,b,120,26,'laiteron',(G3,G2),(-174,-152,-130,-50,-28,-6),.10,veins=0)
    def l2(c):
        for P,w in (((b,(178,400),(182,170)),7),(((178,420),(120,360),(98,232)),4.6),(((181,390),(240,340),(262,216)),4.6),(((179,330),(140,280),(134,170)),3.6),(((181,300),(226,250),(230,140)),3.6),(((130,340),(80,320),(60,284)),3),(((228,336),(290,310),(304,268)),3)): Q.append(tige(c,P,w,w*.62,'#a8787a' if w>6 else '#93ab6c'))
        for i,j in ((0,8),(0,13),(1,16),(2,16)): p=Q[i][j]; [feuille(c,p+np.array([-s_*5,2]),-90+s_*(72 if i else 64),40 if i else 58,14 if i else 20,'laiteron',*G3,veins=0,cv=s_*.2) for s_ in (-1,1)]
    def l3(c):
        for i,r in ((0,24),(1,21),(2,21),(3,18)): p=Q[i][39]; feuille(c,(p[0],p[1]+r*1.05),-90,r*1.2,r*.45,'ovale','#3f7a56','#66a070','#d8f0b8',veins=0); [petale(c,p,a,r*1.14,r*.12,'#c9603a','#e08a50','spatule') for a in range(0,360,24)]; capj(c,p[0],p[1],r)
        for i,a in ((4,-80),(5,-108),(6,-64)): p=Q[i][39]; capj(c,p[0],p[1],17,True,a)
    return 'colline','aube',[l1,l2,l3]
def galactite():
    b=(180,522); K=('#2f7a62','#4a987a','#f6fbf0'); B='#dfe6dc'
    def l1(c): [(piquante(c,p,a,l,R,K,v,col='#ffffff',lg=6),nerv(c,p,a,l,R,v,'cirse','#f6fbf0',(-.45,.45),2.6)) for p,a,l,R,v in ((b,-172,136,30,.2),(b,-8,136,30,-.2),(b,-148,146,32,.14),(b,-32,146,32,-.14),((178,430),-128,96,24,.1),((182,424),-52,96,24,-.1),((178,350),-140,72,18,.1),((183,344),-40,72,18,-.1))]
    H_=((182,196,29),(94,250,24),(272,240,25))
    def l2(c): [c.line(s3(tige(c,P,6 if n==0 else 4.6,4 if n==0 else 3.4,B)),'#ffffff',1.6,.8) for n,P in enumerate(((b,(176,380),(182,226)),((178,390),(110,350),(94,276)),((181,370),(250,340),(272,268))))]
    def l3(c):
        for x,y,r in H_:
            for i in range(13): a=-90+(i-6)*23; petale(c,(x,y),a,r*1.18,r*.075,'#c47ab8','#e2aad8','spatule'); e=np.array([x,y])+unit(r_(a))*r*1.0; [petale(c,e,a+d,r*.36,r*.055,'#dc9ad0','#f8d4f0','lance') for d in (-34,0,34)]
            [petale(c,(x,y-r*.05),-90+(i-5)*13,r*.74,r*.06,'#b05aa6','#d892cc','spatule') for i in range(11)]
            feuille(c,(x,y+r*1.05),-90,r*1.36,r*.60,'ovale','#a9bfa8','#cfdccb','#ffffff',veins=0); [c.line(s3([(x+i*r*.20,y+r*yy),(x+i*r*.27,y+r*(yy-.26))]),'#5f8a62',1.7) for yy in (.80,.46,.14) for i in (-1.8,-.9,0,.9,1.8)]
    return 'colline','crepuscule',[l1,l2,l3]
def vipérine():
    b=(180,522); Q=[]; K=(('#3a8a5c','#5fae74','#e4f8d2'),('#4a9460','#74ba7a','#ecfada'))
    def pustules(c,p,a,L,R,cv,n=9):
        for i in range(n): u=L*(.16+.72*i/n); v=R*(.5 if i%2 else -.45)*math.sin(math.pi*(.18+.72*i/n)); e=rep(p,a,L,cv,u,v); c.circ((e[0]*S,e[1]*S),2.5*S,'#f2fae4'); c.line(s3([e,e+[3,-7]]),'#fffdf0',1.5)
    def l1(c):
        for n,(a,l) in enumerate(((-174,126),(-6,126),(-150,140),(-30,140),(-122,120),(-58,120))): v=(.2 if a<-90 else -.2); feuille(c,b,a,l,27,'spatule',*K[n%2],veins=0,cv=v,crn=.05,k=8); pustules(c,b,a,l,25,v,11)
    def l2(c):
        for P,w in (((b,(182,400),(178,210)),7.4),(((180,420),(110,380),(82,270)),5),(((181,390),(250,350),(280,250)),5),(((180,300),(130,260),(122,180)),4),(((180,290),(226,250),(236,168)),4)): q=tige(c,P,w,w*.66,'#93ab6c'); Q.append(q); poils(c,q,20,7,'#f4fbe4',1.5)
        for i,j,s_,l in ((0,12,-1,66),(0,17,1,64),(1,20,-1,46),(2,20,1,46),(0,24,-1,46),(0,27,1,44)): p=Q[i][j]; a=-90+s_*64; feuille(c,p,a,l,l*.24,'lance',*K[1],veins=0,cv=s_*.15); pustules(c,p,a,l,l*.22,s_*.15,6)
    def l3(c):
        for i,r in ((0,24),(1,21),(2,21),(3,18),(4,18)):
            x,y=Q[i][39]; y-=4; [feuille(c,(x+math.cos(r_(a))*r*.18,y+r*.42),a,r*1.02,r*.40,'coeur','#3f8a5c','#6db07c','#e4f8d2',veins=0) for a in (158,22,124,56,90)]; [c.line(s3([(x+math.cos(r_(a))*r*k,y+r*.42+math.sin(r_(a))*r*k),(x+math.cos(r_(a))*r*k+3,y+r*.42+math.sin(r_(a))*r*k+5)]),'#fffdf0',1.4) for a in (158,22,124,56,90) for k in (.5,.8,1.05)]; capj(c,x,y-r*.10,r)
    return 'ville','ete',[l1,l2,l3]
def armoise():
    b=(180,522); T_='#8a4a5c'; V=('#2c6f52','#418c66','#cfeccb'); B=('#dfe8dc','#f4f8f0','#a9c0a8'); Q=[]
    def fa(c,p,a,l,cols,cv=0): [feuille(c,rep(p,a,l,cv,l*u,0),a+math.degrees(cv*u)+s_*(52-u*18),l*(.52-u*.22),l*.085,'lance',*cols,veins=0) for u in (.22,.42,.60,.76) for s_ in (-1,1)]; feuille(c,p,a,l,l*.075,'lance',*cols,veins=0,cv=cv)
    def l1(c):
        for P,w in (((b,(174,360),(182,130)),9),(((178,400),(110,330),(92,190)),6),(((181,380),(250,310),(276,180)),6)): q=tige(c,P,w,w*.4,T_); c.line(s3(q-[1.4,0]),'#c07a86',1.4); Q.append(q)
        for n,(i,j,s_,l,k) in enumerate(((0,3,-1,96,0),(0,6,1,96,0),(0,10,-1,86,1),(0,14,1,84,0),(1,8,-1,58,0),(2,8,1,58,1),(1,16,1,44,0),(2,16,-1,44,0),(0,20,-1,54,0),(0,23,1,52,0))): fa(c,Q[i][j],-90+s_*62,l,B if k else V,s_*.2)
    def l2(c):
        for q,R in zip(Q,(1.1,.85,.85)):
            for n,j in enumerate(range(22,40,2)):
                for s_ in (-1,1):
                    L=(44-n*3.4)*R; p=q[j]; a=di(q,j)+s_*46; e=p+unit(r_(a))*L; c.line(s3([p,e]),'#a8707a',1.8); [petale(c,p+unit(r_(a))*L*u+unit(r_(a+90))*z*2.4,a+z*38,8.4,3.2,*((('#b9a888','#e2d6b4'),('#a87a72','#d8aa98'))[(m+n)%2]),'goutte') for m,(u,z) in enumerate(((.30,1),(.44,-1),(.58,1),(.72,-1),(.86,1),(1,0)))]
    return 'canal','crepuscule',[l1,l2]
def moutarde(c,x,y,r,o=0): croix(c,x,y,r,'#f0be2c','#ffdf66','#c9b23a',o)
def silique(c,p,a,L,r,cols,n=4,bec=.5,poil=True):
    p=np.asarray(p,float); feuille(c,p,a,L*(1-bec)*1.06,r,'petale',*cols,veins=0); [boule(c,*(p+unit(r_(a))*L*(1-bec)*(i+.7)/(n+.4)),r*.72,cols[1],'#f4fbd8') for i in range(n)]; feuille(c,p+unit(r_(a))*L*(1-bec)*.94,a,L*bec,r*.52,'epee',cols[0],cols[1],cols[2],veins=0)
    if poil: [c.line(s3([p+unit(r_(a))*L*(1-bec)*i/8+unit(r_(a+s_*90))*r*.8,p+unit(r_(a))*L*(1-bec)*i/8+unit(r_(a+s_*70))*r*1.6]),'#f6fbe8',1.3) for i in range(1,8) for s_ in (-1,1)]
def moutardeb():
    b=(180,522); Q=[]
    def l1(c):
        for P,w in (((b,(176,380),(184,212)),8),(((178,410),(112,350),(92,252)),5),(((181,390),(250,340),(276,240)),5)): q=tige(c,P,w,w*.55,'#8fb06e'); Q.append(q); poils(c,q,18,6)
        for n,(i,j,s_,l) in enumerate(((0,3,-1,112),(0,5,1,112),(0,11,-1,92),(0,14,1,90),(1,12,-1,56),(2,12,1,56),(0,22,-1,54),(0,25,1,50))): pinnee(c,Q[i][j],-90+s_*64,l,3,l*.24,*(G2 if n%2 else G3),kind='ovale',cv=s_*.2,ratio=.62,tk=1.75,crn=.16,k=5)
    def l2(c): [silique(c,Q[i][j],di(Q[i],j)+s_*58,44,6,(('#7fa35e','#a8c67c','#eaf6c8')),3,.52) for i,j,s_ in ((0,29,1),(0,31,-1),(0,34,1),(1,24,-1),(1,28,1),(1,32,-1),(2,24,1),(2,28,-1),(2,32,1))]
    def l3(c):
        for q,k in zip(Q,(1.15,.9,.9)): x,y=q[39]; [moutarde(c,x+34*k*math.sqrt((i+.3)/9)*math.cos(i*2.4),y-8*k+26*k*math.sqrt((i+.3)/9)*math.sin(i*2.4),14*k,i*23) for i in range(9)]; [boule(c,x+d*6*k,y-13*k-abs(d)*-2,3.4*k,'#d8d060') for d in (-1,0,1)]
    return 'colline','ete',[l1,l2,l3]
def ravenelle():
    b=(180,522); Q=[]
    def fl(c,x,y,r,o=0):
        for i in range(4): a=45+90*i+o; petale(c,(x,y),a,r,r*.40,'#ecebf6','#ffffff','petale'); [c.line(s3([(x+r*.18*math.cos(r_(a+d)),y+r*.18*math.sin(r_(a+d))),(x+r*.86*math.cos(r_(a+d*.7)),y+r*.86*math.sin(r_(a+d*.7)))]),'#8a5fae',1.3,.85) for d in (-20,-7,7,20)]
        [boule(c,x+r*.13*math.cos(t),y+r*.13*math.sin(t),r*.09,'#e8d060') for t in (0,1.57,3.14,4.71)]
    def l1(c):
        for P,w in (((b,(180,380),(176,190)),8),(((179,420),(110,370),(82,250)),5),(((180,390),(246,340),(284,230)),5)): q=tige(c,P,w,w*.5,'#8aa878'); Q.append(q); poils(c,q,18,6)
        for n,(i,j,s_,l) in enumerate(((0,2,-1,124),(0,4,1,124),(0,9,-1,100),(0,12,1,96),(1,12,-1,54),(2,12,1,54))): pinnee(c,Q[i][j],-90+s_*68,l,4,l*.20,*(G1 if n%2 else G2),kind='ovale',cv=s_*.25,ratio=.66,tk=2.1,crn=.14,k=5)
    def l2(c):
        for i,j,s_ in ((0,20,1),(0,24,-1),(0,28,1),(1,22,-1),(1,27,1),(2,22,1),(2,27,-1)):
            p=Q[i][j]; a=di(Q[i],j)+s_*62; e=p+unit(r_(a))*12; c.line(s3([p,e]),'#8aa878',2.2); [feuille(c,e+unit(r_(a))*k*10.4,a,13.4,5.4,'ovale','#a9b87a','#cfd8a0','#8fa062',veins=2,lw=.9) for k in range(4)]; feuille(c,e+unit(r_(a))*43,a,17,2.6,'epee','#a9b87a','#cfd8a0','#8fa062',veins=0)
    def l3(c):
        for q,k,N in zip(Q,(1.15,.95,.95),(6,5,5)): x,y=q[39]; [fl(c,x+34*k*math.sqrt((i+.25)/N)*math.cos(i*2.4+.6),y-4*k+30*k*math.sqrt((i+.25)/N)*math.sin(i*2.4+.6),19*k,i*17) for i in range(N)]
    return 'colline','aube',[l1,l2,l3]
def velaret():
    b=(180,522); Q=[]
    def l1(c):
        for P,w in (((b,(180,380),(180,246)),7.4),(((179,420),(118,370),(104,300)),4.8),(((181,400),(242,350),(262,286)),4.8)): Q.append(tige(c,P,w,w*.6,'#8fb06e'))
        for n,(i,j,s_,l) in enumerate(((0,2,-1,120),(0,4,1,120),(0,10,-1,102),(0,13,1,98),(0,21,-1,72),(0,24,1,68),(1,16,-1,46),(2,16,1,46))): pinnee(c,Q[i][j],-90+s_*62,l,3,l*.24,*(G2 if n%2 else G3),kind='lance',cv=s_*.2,ratio=.34,tk=2,crn=.08,k=5)
    def l2(c):
        for q,k in zip(Q,(1.2,.9,.9)):
            for n,j in enumerate(range(27,40,2)):
                for s_ in (-1,1): p=q[j]; a=-90+s_*(56-n*5.5); L=(118-n*4)*k; c.fill(s3(taper(bez(p,p+unit(r_(a))*L*.5,p+unit(r_(a-s_*20))*L,T),3.4,1.5)),'#6f9a52' if (n+s_)%2 else '#93b86c')
    def l3(c):
        for q,k in zip(Q,(1.2,.95,.95)): x,y=q[39]; [croix(c,x+22*k*math.sqrt((i+.3)/8)*math.cos(i*2.4),y-6*k+17*k*math.sqrt((i+.3)/8)*math.sin(i*2.4),8.6*k,'#eebb30','#ffe070','#c9b23a',i*23) for i in range(8)]
    return 'mur','ete',[l1,l2,l3]
def mentheaq():
    ST=((86,522,90,322,.80),(274,522,272,300,.82),(180,522,182,226,1.12)); K=(('#2f7a66','#4c9a80','#e6d2dc'),('#3c8a6c','#5fae86','#f0dce4'))
    def mk(st):
        x0,y0,x,y,k=st
        def f(c):
            q=tige(c,((x0,y0),((x0+x)/2-6,(y0+y)/2),(x,y)),6.4*k,4.4*k,'#a04a66'); poils(c,q,16,5,'#f0d8e0')
            for n,j in enumerate((4,12,20,27)): p=q[j]; l=(60-n*6)*k; [feuille(c,p+np.array([s_*9*k,-3]),-90+s_*(64-n*3),l,l*.44,'ovale',*K[n%2],crn=.08,k=8,veins=4,pet=p,pc='#a04a66') for s_ in (-1,1)]
            for X,Y,r in ((q[31][0],q[31][1],15*k),(x,y-6*k,25*k)):
                [feuille(c,(X,Y+r*.6),-90+s_*76,r*1.5,r*.42,'ovale',*K[0],veins=2) for s_ in (-1,1)]; [c.line(s3([(X,Y),(X+r*1.24*math.cos(t),Y+r*1.16*math.sin(t))]),'#e8c4ea',1.4) for t in np.linspace(0,6.1,24)]; globe(c,X,Y,r,'#a878c4','#cfa6e0','#f8ecff',46 if r>20 else 26); [c.circ(((X+r*1.24*math.cos(t))*S,(Y+r*1.16*math.sin(t))*S),1.5*S,'#7a4a9c') for t in np.linspace(0,6.1,24)]
        return f
    return 'canal','crepuscule',[mk(s) for s in ST]
def levres(c,x,y,s_,k,ca='#c9b4e4',cb='#f0e6fa',tache='#8a62b8'):
    a=-90+s_*62; e=np.array([x,y])+unit(r_(a))*13*k; petale(c,(x,y),a,15*k,3.4*k,ca,cb,'spatule'); petale(c,e,a-s_*34,8*k,4*k,ca,cb,'petale'); [petale(c,e,a+s_*d,8.6*k,3.4*k,mix(ca,cb,.5),cb,'petale') for d in (22,60,96)]; c.circ(((e[0]+s_*1.6*k)*S,(e[1]+1.4*k)*S),1.5*k*S,tache)
def nepeta():
    b=(180,520); E=((74,250),(126,190),(182,150),(238,186),(292,246),(100,340),(264,336)); K=(('#5a9472','#80b48e','#e8f6dc'),('#4c8a66','#70a884','#dff2d2')); Q=[]
    def l1(c):
        for x,y in E:
            q=tige(c,(b,(180+(x-180)*.72,(y+520)/2+26),(x,y)),4,2,'#a08070'); Q.append(q); poils(c,q,14,4)
            for n,j in enumerate(range(5,37,5)): l=30-j*.42; [feuille(c,q[j],di(q,j)+s_*66,l,l*.56,'ovale',*K[n%2],crn=.07,k=5,veins=2) for s_ in (-1,1)]
    def l2(c):
        for q in Q: [levres(c,*(q[j]+np.array([s_*3,-4])),s_,1.18-(j-14)*.012) for j in range(14,39,5) for s_ in (-1,1)]; p=q[39]; [levres(c,p[0],p[1]+2,s_,.9) for s_ in (-1,1)]
    return 'mur','aube',[l1,l2]
def valves(c,q,j0,K,k=1,pas=1,n=5):
    for j in range(j0,40,pas):
        p=pt(q,j); f=k*(1-.45*(j-j0)/(40-j0))
        for i in range(n): a=di(q,j)+(-1 if i%2 else 1)*(38+i*22); e=p+unit(r_(a))*(4+i*1.9)*f; feuille(c,e,a,8.6*f,4.3*f,'coeur',*K[(i+j)%len(K)],veins=0,lw=.8)
def crepue():
    b=(180,522); K=(('#8a4630','#b8704a','#f0c89a'),('#a85a38','#cf8a5a','#ffdcae'),('#7a5a34','#a88a54','#ecdcae')); Q=[]
    def l1(c):
        for n,(a,l) in enumerate(((-172,150),(-8,150),(-150,172),(-30,172),(-126,160),(-54,160))): v=(.3 if a<-90 else -.3)*abs(a+90)/90; feuille(c,b,a,l,17,'lance',*(G2 if n%2 else G3),veins=0,cv=v,crn=.42,k=13,lw=2.6); nerv(c,b,a,l,13,v,'lance','#dcf4cc',(-.4,.4),1.2)
    def l2(c):
        for P,w in (((b,(178,360),(182,112)),8),(((179,330),(140,280),(126,172)),4),(((181,316),(222,266),(238,158)),4),(((180,372),(116,330),(86,240)),4),(((181,360),(246,318),(280,226)),4)): Q.append(tige(c,P,w,w*.4,'#a8605a'))
        [feuille(c,Q[0][j],-90+s_*48,70,9,'lance',*G2,veins=0,crn=.36,k=8,cv=s_*.2) for j,s_ in ((9,-1),(12,1))]
    def l3(c): [valves(c,q,j,K,k) for q,j,k in zip(Q,(20,8,8,10,10),(1.35,1.05,1.05,1.05,1.05))]
    return 'colline','aube',[l1,l2,l3]
def acetosella():
    b=(180,522); E=((66,236),(112,176),(162,136),(212,150),(258,190),(302,250)); Q=[]
    def l1(c):
        for n,(x,y,a,l) in enumerate(((78,470,-168,58),(282,470,-12,58),(102,424,-142,64),(258,424,-38,64),(140,388,-112,62),(222,388,-68,62),(128,484,-156,54),(234,484,-24,54),(180,416,-90,66))): feuille(c,(x,y),a,l,l*.36,'oreille',*(G2 if n%2 else G3),veins=1,pet=(180+(x-180)*.25,516),pc='#b86a62')
    def l2(c):
        for x,y in E:
            q=tige(c,(b,(180+(x-180)*.5,(y+522)/2),(x,y)),3.4,1.8,'#b8545a'); Q.append(q); j=11; feuille(c,q[j],di(q,j)+(36 if x<180 else -36),38,9,'oreille',*G3,veins=0)
            for n,j in enumerate(range(17,39,3)):
                s_=1 if n%2 else -1; e=q[j]+unit(r_(di(q,j)+s_*36))*(30-n*3); c.line(s3([q[j],e]),'#b8545a',1.6); [boule(c,*(q[j]+(e-q[j])*u+unit(r_(k*137))*2.8),2.9,('#c8424a','#e87868','#a83244')[k%3],'#ffe0d0') for k,u in enumerate((.35,.5,.65,.8,.95,1.08))]
            [boule(c,q[39][0]+d*2.6,q[39][1]+abs(d)*4,2.8,'#d8524e','#ffe0d0') for d in (-1,0,1)]
    return 'colline','crepuscule',[l1,l2]
def japon():
    K=(('#3f8a50','#66b06a','#e4f6c8'),('#357c4c','#58a064','#d8f0bc')); Z=(((180,524),(170,470),(186,412),(172,352),(190,292),(178,232),(196,172)),((92,524),(84,470),(98,414),(80,358),(92,304),(70,250)),((272,524),(282,466),(266,408),(284,350),(270,296),(294,240)))
    def l1(c):
        for P in Z[1:]+Z[:1]:
            for a,b_ in zip(P,P[1:]): c.fill(s3(taper(np.linspace(a,b_,12),8.4 if P is Z[0] else 6.8,7.6 if P is Z[0] else 6)),'#8fae62'); [c.circ(((a[0]+(b_[0]-a[0])*u+d)*S,(a[1]+(b_[1]-a[1])*u)*S),1.15*S,'#a83a4a') for u,d in ((.2,-1.4),(.35,1.6),(.5,-.8),(.65,1.8),(.8,-1.6))]
            for p in P[1:]: c.fill(rect(p[0]-6,p[1]-2.4,12,4.8),'#c06a5a')
    def l2(c):
        n=0
        for P in Z:
            for i,p in enumerate(P[1:]): s_=(1 if i%2 else -1); l=(82 if P is Z[0] else 62)*(1-.06*i); a=-90+s_*(82-i*4); e=np.array(p)+unit(r_(a))*12; feuille(c,e,a,l,l*.42,'tronque',*K[n%2],veins=4,cv=s_*.35,pet=p,pc='#c06a5a'); n+=1
    def l3(c):
        for P in Z:
            for i,p in enumerate(P[2:]):
                s_=(-1 if i%2 else 1)
                for d,L in ((-16,46),(6,54),(26,42)):
                    a=-90+s_*(34+d*.6); q=bez(np.array(p,float),np.array(p)+unit(r_(a))*L*.6,np.array(p)+unit(r_(a+s_*14))*L,T); c.line(s3(q),'#c9d8a0',1.6); [fleur5(c,q[j][0]+(3 if j%4 else -3),q[j][1],3.8,.44,'#f0eedc','#fffff6',co='#d8e0a0',cr=.26) for j in range(8,40,4)]
    return 'canal','ete',[l1,l2,l3]
def negligee():
    K=(('#3f8a62','#64ae80','#dcf4cc'),('#4a9468','#74ba8c','#e6f8d4')); F=((116,214,30),(246,196,31),(182,300,32),(66,320,25),(300,308,26))
    def l0(c): [tige(c,((180,508),((180+x)/2,y+(508-y)*.35),(x,y)),4,2.8,'#a8787a') for x,y,_ in F]; [tige(c,((180,510),(m,520),(x,y)),4.6,3,'#a8787a') for m,x,y in ((110,40,470),(250,322,470))]
    def l1(c): [ronde(c,x,y,r,a,K[n%2],(180+(x-180)*.35,470),7,.16,'#a8787a') for n,(x,y,r,a) in enumerate(((72,438,42,-150),(290,436,42,-30),(120,386,44,-120),(242,384,44,-60),(60,248,28,-140),(306,238,28,-40),(178,232,30,-90)))]
    def l2(c): [ronde(c,x,y,r,a,K[(n+1)%2],(180,512),7,.16,'#a8787a') for n,(x,y,r,a) in enumerate(((112,470,44,-160),(250,470,44,-20),(180,424,46,-90)))]
    def l3(c):
        for n,(x,y,r) in enumerate(F):
            for i in range(5):
                a=-90+72*i+n*23; feuille(c,np.array([x,y])+unit(r_(a))*r,a+180,r,r*.42,'coeur','#fbf2fb','#e6d4ec','#d9bfe0',veins=0); [c.line(s3([(x+r*.24*math.cos(r_(a+d)),y+r*.24*math.sin(r_(a+d))),(x+r*.86*math.cos(r_(a+d)),y+r*.86*math.sin(r_(a+d)))]),'#a874b8',1.4,.8) for d in (-16,0,16)]
            globe(c,x,y,r*.15,'#e8dcf0','#ffffff','#ffffff',9)
        for x,y in ((136,350),(232,346)): [feuille(c,(x,y),a,19,6,'goutte','#4a9468','#74ba8c','#e6f8d4',veins=0) for a in (-150,-30,90,30,150)]; [petale(c,(x,y),36*i,9.6,3.4,'#a9b874','#cfd8a0','ovale') for i in range(10)]; c.circ((x*S,y*S),2.4*S,'#8a9a5a')
    return 'ville','aube',[l0,l1,l2,l3]
def bleuatre():
    K=(('#3f8a50','#66b06a','#e4f6c8'),('#357c4c','#58a064','#d8f0bc')); Q=[]
    def l1(c):
        for P,w in ((((40,520),(60,300),(230,250),(320,150)),5.6),(((330,520),(290,380),(150,370),(50,260)),5),(((120,360),(170,250),(150,190),(176,126)),4)):
            q=tige(c,P,w,w*.55,'#8a9aa0'); Q.append(q); [c.fill(s3([q[j]-unit(r_(di(q,j)))*2,q[j]+unit(r_(di(q,j)+s_*80))*7,q[j]+unit(r_(di(q,j)))*2]),'#c08a8a') for n,j in enumerate(range(3,38,3)) for s_ in ((1,) if n%2 else (-1,))]
    def l2(c):
        for n,(i,j,s_,l) in enumerate(((0,6,-1,46),(0,13,1,50),(0,21,-1,48),(0,29,1,46),(1,7,1,48),(1,16,-1,48),(1,25,-1,46),(1,34,1,40),(2,14,-1,42),(2,27,1,40),(2,38,-1,38))): p=Q[i][j]; a=di(Q[i],j)+s_*66; e=p+unit(r_(a))*22; tige(c,(p,(p+e)/2,e),2.6,2,'#8a9aa0'); folioles(c,e,a,l,l*.40,3,72,'goutte',K[n%2],.86,veins=3,crn=.12,k=8)
    def l3(c):
        for x,y,r,i,j in ((104,292,22,1,26),(226,330,24,0,17),(270,232,20,0,30),(142,424,22,0,8)):
            p=Q[i][j]; tige(c,(p,((p[0]+x)/2,min(p[1],y-r)-10),(x,y-r*.7)),2.6,2,'#8a9aa0')
            [feuille(c,(x,y-r*.7),a,r*.9,r*.26,'goutte','#5a9462','#84b880','#e4f6c8',veins=0) for a in (-160,-125,-90,-55,-20)]
            for dx,dy in ((0,.55),(-.52,.28),(.52,.28),(-.34,-.30),(.34,-.30),(0,-.02)): boule(c,x+dx*r,y+dy*r,r*.42,'#46568f','#cfdcff'); c.circ(((x+dx*r+r*.05)*S,(y+dy*r+r*.05)*S),r*.32*S,'#93a6d8',.55)
        for x,y in ((70,232),(300,178),(196,186)): fleur5(c,x,y,20,.46,'#e6e8f4','#ffffff',co='#dfe6b0',cr=.22); [c.circ(((x+9*math.cos(t))*S,(y+9*math.sin(t))*S),1.1*S,'#c9a44a') for t in np.linspace(0,5.9,14)]
    return 'canal','ete',[l1,l2,l3]
def tomate():
    b=(180,522); K=(('#3a8a4c','#5fae64','#dcf4c4'),('#2f7c48','#4f9e5c','#cfecb8')); Q=[]; T0='#86a85e'
    def l1(c):
        for P,w in (((b,(168,380),(188,150)),9),(((174,410),(110,350),(92,210)),6),(((178,380),(250,320),(272,190)),6)): q=tige(c,P,w,w*.5,T0); Q.append(q); poils(c,q,20,5)
        for n,(i,j,s_,l) in enumerate(((0,3,-1,112),(0,7,1,112),(1,16,-1,70),(2,16,1,70),(0,24,1,70),(0,27,-1,70),(1,34,1,56),(2,34,-1,56),(1,38,-1,58),(2,38,1,58),(0,39,-1,60))): pinnee(c,Q[i][j],di(Q[i],j)+s_*62,l,2,l*.40,*K[n%2],kind='lobe3',cv=s_*.25,ratio=.60,tk=1.3)
    def l2(c):
        for x,y,G_ in ((136,330,((-20,20,17,1),(12,16,18,1),(-4,46,17,1),(26,42,14,0))),(238,372,((-18,20,18,1),(16,18,17,1),(0,48,16,0))),(214,250,((-12,18,14,2),(14,20,14,0)))):
            tige(c,((x+6,y-24),(x+2,y-10),(x,y+4)),3,2.4,T0)
            for dx,dy,r,m in G_: ca={1:'#d8352f',0:'#8fb85a',2:'#ee9a3a'}[m]; c.line(s3([(x,y),(x+dx,y+dy-r)]),T0,2.4); c.circ(((x+dx)*S,(y+dy)*S),r*S,ca); c.circ(((x+dx-r*.08)*S,(y+dy-r*.08)*S),r*.86*S,mix(ca,'#ffffff',.10)); c.circ(((x+dx-r*.34)*S,(y+dy-r*.38)*S),r*.20*S,'#ffffff',.75); [petale(c,(x+dx,y+dy-r*.86),a,r*.72,r*.13,'#3f8a50','#6db06c','lance') for a in (-170,-130,-10,-50,30,150)]
    def l3(c):
        for x,y,i,j in ((62,292,1,22),(306,276,2,22),(150,196,0,33),(214,176,0,30)): p=Q[i][j]; tige(c,(p,((p[0]+x)/2,min(p[1],y)-8),(x,y-6)),2.2,1.8,T0); [petale(c,(x,y),-90+60*i,15,3.8,'#efb92e','#ffe066','lance') for i in range(6)]; feuille(c,(x,y-2),90,10,3,'ovale','#e09a20','#f8c23c','#f8c23c',veins=0)
    return 'ville','ete',[l1,l2,l3]
def lyciet():
    Q=[]; K=(('#4f9070','#76b08c','#e4f4d8'),('#458664','#68a480','#d8eecb')); BR='#b0a090'
    def l1(c):
        for P,w in ((((150,524),(60,360),(90,180),(230,150)),7),(((190,524),(250,340),(330,280),(318,150)),6.4),(((170,524),(170,360),(110,290),(48,300)),5),(((180,524),(200,380),(260,330),(306,378)),5),(((176,460),(180,330),(170,250),(196,212)),4.4)): Q.append(tige(c,P,w,w*.4,BR))
        for i,q in enumerate(Q): [feuille(c,q[j],di(q,j)+s_*(48+j%5*4),32-j*.2,6.6-j*.03,'lance',*K[(j+i)%2],veins=0) for n,j in enumerate(range(7,39,3)) for s_ in ((1,-1) if n%2 else (-1,1))[:2]]
    def l2(c):
        for i,j,s_ in ((0,19,1),(0,27,1),(0,34,1),(1,16,-1),(1,25,-1),(1,33,-1),(2,20,-1),(2,30,1),(3,24,1),(3,34,1),(4,20,1),(4,30,-1)): p=Q[i][j]; e=p+np.array([s_*5,14.]); c.line(s3([p,e]),'#8fae72',1.8); feuille(c,e-[0,2],90,8,3.6,'goutte','#5f9a62','#8fbe84','#e4f4d8',veins=0); feuille(c,e,90,20,6.4,'ovale','#d8432c','#f06a44','#ffc8a8',veins=0); c.circ(((e[0]-2)*S,(e[1]+7)*S),1.7*S,'#ffffff',.8)
    def l3(c):
        for x,y,k in ((128,180,17),(206,136,17),(296,214,16),(92,268,15),(210,262,16),(256,330,14)): fleur5(c,x,y,k,.30,'#8a5ab4','#b98ad8',co='#f2e6fa',cr=.18); [(c.line(s3([(x,y),(x+k*.72*math.cos(t),y+k*.72*math.sin(t))]),'#f8f0ff',1.4),c.circ(((x+k*.76*math.cos(t))*S,(y+k*.76*math.sin(t))*S),1.5*S,'#f0d080')) for t in np.linspace(.6,5.7,5)]
    return 'mur','crepuscule',[l1,l2,l3]
def boutondor(c,x,y,r,o=0,sep=True):
    if sep: [petale(c,(x,y),-54+72*i+o,r*.96,r*.20,'#8fae52','#c4d68a','ovale') for i in range(5)]
    for i in range(5): a=-90+72*i+o; petale(c,(x,y),a,r,r*.52,'#edb31e','#ffd638','petale'); e=np.array([x,y])+unit(r_(a-14))*r*.60; c.fill(s3([e+unit(r_(a+t))*r*.20*(1 if abs(t)<90 else .5) for t in (0,60,120,180,240,300)]),'#fff6b8',.7)
    [c.circ(((x+r*(.16+.12*(i%3)/2)*math.cos(i*2.4))*S,(y+r*(.16+.12*(i%3)/2)*math.sin(i*2.4))*S),r*.045*S,'#c98a14' if i%2 else '#ffe87a') for i in range(30)]; globe(c,x,y,r*.15,'#a9c45a','#cfe08a','#eef6b8',10)
def palmee(c,p,a,L,K,n=5,ec=40,pet=None,pc='#8fae72'):
    if pet is not None: tige(c,(pet,((pet[0]+p[0])/2,(pet[1]+p[1])/2+6),p),3.2,2.4,pc)
    for i in sorted(range(n),key=lambda i:-abs(i-(n-1)/2)): t=i-(n-1)/2; feuille(c,p,a+t*ec,L*(1-.10*abs(t)),L*.27,'trident',*K,veins=1)
def acre():
    b=(180,522); F=((180,166,30),(104,214,27),(256,206,27),(62,286,23),(300,278,23)); K=(('#2a6a52','#408a66','#a8dcb0'),('#33785a','#4c986e','#b8e8bc'))
    def l1(c): [palmee(c,(x,y),a,l,K[n%2],5,42,(180+(x-180)*.2,514),'#5f9a72') for n,(x,y,a,l) in enumerate(((84,452,-156,62),(276,452,-24,62),(126,404,-120,62),(236,404,-60,62),(180,440,-90,60)))]
    def l2(c):
        for x,y,r in F: q=tige(c,(b,(180+(x-180)*.45,(y+522)/2),(x,y)),4.4,2.8,'#7fae7a'); poils(c,q,14,5,'#d8f0c8')
        [palmee(c,(x,y),a,34,K[0],3,40,(180+(x-180)*.7,y+16),'#7fae7a') for x,y,a in ((136,330,-130),(228,326,-50),(180,300,-96))]
    return 'colline','nuit',[l1,l2,lambda c:[boutondor(c,x,y,r,n*19) for n,(x,y,r) in enumerate(F)]]
def bulbeuse_r():
    F=((178,170,31),(90,232,27)); K=(('#3f8a5c','#62ad72','#dcf4c0'),('#357c52','#549c66','#cceab4')); b=(180,478)
    def f3(c,x,y,a,l):
        tige(c,(b,((180+x)/2,(478+y)/2+10),(x,y)),3.2,2.4,'#9fb86a'); [feuille(c,(x,y),a+s_*66,l*.80,l*.34,'trident',*K[0],veins=1) for s_ in (-1,1)]; e=np.array([x,y])+unit(r_(a))*l*.34; c.line(s3([(x,y),e]),'#9fb86a',2.6); feuille(c,e,a,l*.92,l*.36,'trident',*K[1],veins=1)
    def l0(c):
        for a,l in ((70,46),(90,52),(110,46),(52,38),(128,38)): c.line(s3(bez(np.array([180.,500]),np.array([180.,500])+unit(r_(a))*l*.5+[3,0],np.array([180.,500])+unit(r_(a))*l*.62,np.linspace(0,1,12))),'#f0dcc0',2.2)
        feuille(c,(180,514),-90,40,24,'goutte','#c9a87a','#ecd2a4','#fff0cc',veins=3)
    def l1(c): [f3(c,*v) for v in ((78,424,-152,52),(282,424,-28,52),(118,380,-120,54),(244,380,-60,54))]
    def l2(c):
        for x,y in ((178,176),(90,238),(268,252)): q=tige(c,(b,(180+(x-180)*.4,(y+478)/2),(x,y)),4.4,3,'#b0b86a'); poils(c,q,14,5,'#f4f0c8')
        f3(c,180,420,-90,50)
    def l3(c):
        [boutondor(c,x,y,r,n*19,False) for n,(x,y,r) in enumerate(F)]
        x,y,r=268,240,27; [petale(c,(x,y+8),90+s_*d,r*.86,r*.20,'#8fae52','#d2e09a','ovale') for s_,d in ((-1,58),(1,58),(-1,28),(1,28),(1,2))]; [petale(c,(x,y+8),-90+d,r*1.06,r*.40,'#e4a61c','#ffcf34','petale') for d in (-46,46,-16,16)]; c.fill(s3([(x-6,y-8),(x+6,y-12),(x+4,y-4)]),'#fff6b8',.7)
    return 'colline','braise',[l0,l1,l2,l3]
RECETTES.clear(); RECETTES.update({'amaranthus-retroflexus':amarante,'eryngium-campestre':panicaut,'chondrilla-juncea':chondrille,'crepis-vesicaria':vesicules,'galactites-tomentosa':galactite,'picris-echioides':vipérine,'artemisia-vulgaris':armoise,'sinapis-alba':moutardeb,'raphanus-raphanistrum':ravenelle,'sisymbrium-irio':velaret,'mentha-aquatica':mentheaq,'clinopodium-nepeta':nepeta,'rumex-crispus':crepue,'rumex-acetosella':acetosella,'fallopia-japonica':japon,'malva-neglecta':negligee,'rubus-caesius':bleuatre,'lycopersicum-esculentum':tomate,'lycium-barbarum':lyciet,'ranunculus-acris':acre})  # bulbeuse_r : autre version de la renoncule bulbeuse, non utilisee
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p: print(p.map(rendre,sys.argv[1:] or list(RECETTES)))
