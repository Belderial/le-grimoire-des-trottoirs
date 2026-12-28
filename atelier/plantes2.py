"""Deuxieme lot : plantes visibles de janvier a mars."""
from plantes import *
def croix(c,x,y,r,ca='#eef0fb',cb='#ffffff',co='#e6dc7a',o=0):
    for i in range(4): petale(c,(x,y),o+45+90*i,r,r*.36,ca,cb,'petale')
    c.circ((x*S,y*S),r*.2*S,co)
def pinnee(c,b,ang,L,n,r,ca,cb,rib,kind='petale',cv=0,ratio=.55,tk=1.5,**k):
    a=math.radians(ang); P=[np.array(b,float)]
    for i in range(1,31): P.append(P[-1]+unit(a+cv*i/30)*L/30)
    P=np.array(P); c.fill(s3(taper(P,3,1.6)),cb); m=n
    for i in range(m):
        j=int(7+i*(21/m)); d=math.degrees(a+cv*j/30); l=r*(.62+.38*i/m)
        for s_ in (-1,1): feuille(c,P[j],d+s_*72,l,l*ratio,kind,ca,cb,rib,veins=1,**k)
    feuille(c,P[-1],math.degrees(a+cv),r*tk,r*tk*ratio*1.1,kind,ca,cb,rib,veins=2,**k)
def ficaire():
    b=(180,514); L=dict(kind='coeur',ca='#2c8258',cb='#45a674',rib='#c8f0b4',crn=.03,k=5,veins=2,pet=b,pc='#6fae7a')
    def ff(c,x,y,r):
        for n,l,ca,cb in ((10,1,'#eeb51f','#ffd84a'),(7,.72,'#f8ca34','#ffe87e')):
            for i in range(n): petale(c,(x,y),360*i/n+l*20,r*l,r*.21,ca,cb,'lance')
        [boule(c,x+r*.2*math.cos(i*2.4)*math.sqrt(i/9),y+r*.2*math.sin(i*2.4)*math.sqrt(i/9),r*.05,'#fff2a8') for i in range(10)]; c.circ((x*S,y*S),r*.12*S,'#a8c84a')
    def l1(c): [feuille(c,(x,y),a,l,r,**{**L,'ca':'#1f6a50','cb':'#2f8562'}) for x,y,a,l,r in ((106,424,-142,60,40),(254,424,-38,60,40),(84,482,-178,56,38),(276,482,-2,56,38),(180,408,-90,58,40))]
    def l2(c): [feuille(c,(x,y),a,l,r,**L) for x,y,a,l,r in ((142,454,-124,62,44),(218,454,-56,62,44),(122,496,-170,48,34),(238,496,-10,48,34),(180,476,-90,60,44))]
    F=((108,250,40),(192,184,46),(264,272,38),(152,344,27))
    def l3(c): [tige(c,(b,(180+(x-180)*.3,430),(x,y)),4.2,3,'#7fb56a') for x,y,r in F]
    return 'colline','nuit',[l1,l2,l3,lambda c:[ff(c,*f) for f in F]]
def cardamine():
    b=(180,512); G='#2f7f6a','#4a9f82','#bfe8c4'
    def l1(c): [pinnee(c,b,a,l,4,23,*G,cv=v,ratio=.62) for a,l,v in ((-172,116,.35),(-150,128,.2),(-128,120,.1),(-8,116,-.35),(-30,128,-.2),(-52,120,-.1))]
    E=((102,214),(182,158),(262,222))
    def l2(c):
        for x,y in E:
            q=tige(c,(b,(180+(x-180)*.3,400),(x,y)),4,2.6,'#6f9a62')
            for j in range(18,38,3): s_=1 if j%2 else -1; p=q[j]; k=.6 if j>30 else 1; c.line(s3([p,p+[s_*15,-9],p+[s_*19,-9-46*k]]),'#7a5a86' if j<31 else '#7fa85e',3.6)
            for j in (12,17): p=q[j]; pinnee(c,p,-150 if j==12 else -30,46,2,13,*G,ratio=.5)
    def l3(c): [croix(c,x+dx,y+dy,14,o=dx) for x,y in E for dx,dy in ((0,-8),(-20,4),(20,4),(-9,16),(10,17),(0,-28))]
    return 'ville','aube',[l1,l2,l3]
def bourse():
    b=(180,514); G='#2f7468','#43917c','#a9d8b8'
    def l1(c): [feuille(c,b,a,l,30,'senecon',*G,k=4,veins=0,cv=v) for a,l,v in ((-174,112,.2),(-152,120,.1),(-128,112,0),(-6,112,-.2),(-28,120,-.1),(-52,112,0))]
    E=((108,232,.8),(186,164,1),(262,244,.8))
    def l2(c):
        for x,y,k in E:
            q=tige(c,(b,(180+(x-180)*.25,390),(x,y)),4.6,3,'#7f9f66'); n=0
            for j in range(9,37,4):
                n+=1; s_=1 if n%2 else -1; p=q[j]; w=1.15-(j-9)*.017; e=p+np.array([s_*30*w,-15*w]); c.line(s3([p,e]),'#8fae72',2); d=unit(math.atan2(-15,s_*30)); L_=23*w*k; feuille(c,e+d*L_,math.degrees(math.atan2(-15,s_*30))+180,L_,13.5*w*k,'coeur','#5f9a58','#86bd70','#d6efb0',veins=0)
            feuille(c,q[7],-90-42,34,8,'fleche',*G,veins=0); feuille(c,q[7],-90+42,34,8,'fleche',*G,veins=0)
    def l3(c): [croix(c,x+dx,y+dy,13*k,o=dx) for x,y,k in E for dx,dy in ((0,-14),(-17,-3),(17,-3),(-8,9),(9,10),(0,-1))]
    return 'colline','crepuscule',[l1,l2,l3]
def robert():
    b=(180,516); T_=((104,244),(190,176),(268,256)); N=((132,400,-160),(228,396,-20),(150,452,-172),(214,456,-8),(118,318,-150),(246,322,-30))
    def l1(c):
        for x,y in T_: tige(c,(b,(180+(x-180)*.35,390),(x,y)),6,3.4,'#a8404e')
        for x,y,a in N: tige(c,((180+(x-180)*.35,y+34),((x+180)/2,y+14),(x,y)),3.4,2.6,'#a8404e')
    def l2(c):
        for x,y,a in N:
            for d,l in ((-104,30),(104,30),(-52,42),(52,42),(0,48)): feuille(c,(x,y),a+d,l,l*.36,'senecon','#38795a','#569a6c','#d29a8a',k=3,veins=0)
    def l3(c):
        for x,y in ((146,214),(230,226)): tige(c,((180+(x-180)*.4,320),((x+180)/2,270),(x,y+34)),3,2.4,'#a8404e'); feuille(c,(x,y+36),-90,14,8,'ovale','#8a4a4a','#a8605a',veins=0); feuille(c,(x,y+26),-90,40,3.4,'epee','#8a4a4a','#b87068',veins=0)
    def fr(c,x,y,r):
        for i in range(5):
            a=72*i-90; petale(c,(x,y),a,r,r*.36,'#d0609c','#ea92bf','petale'); e=unit(math.radians(a)); [c.line(s3([(x+e[0]*r*.25,y+e[1]*r*.25),(x+math.cos(math.radians(a+d))*r*.85,y+math.sin(math.radians(a+d))*r*.85)]),'#f8cfe2',1.8,.9) for d in (-9,0,9)]
        c.circ((x*S,y*S),r*.15*S,'#fbe6b0'); [boule(c,x+r*.24*math.cos(i*1.05),y+r*.24*math.sin(i*1.05),r*.06,'#c8523a') for i in range(6)]
    return 'ville','crepuscule',[l1,l2,l3,lambda c:[fr(c,x,y,r) for (x,y),r in zip(T_,(33,38,32))]]
def plantain():
    b=(180,514)
    def lf(c,a,l,r,cv,ca,cb):
        feuille(c,b,a,l,r,'lance',ca,cb,'#c4e8c0',veins=0,cv=cv); P=half('lance',l,r); an=math.radians(a)
        for s_ in (-.62,-.31,.31,.62): u=P[6:-10,0]; v=P[6:-10,1]*s_; th_=an+cv*u/l; c.line(s3(np.stack([b[0]+u*np.cos(an+cv*u/l/2)-v*np.sin(th_),b[1]+u*np.sin(an+cv*u/l/2)+v*np.cos(th_)],1)),'#c4e8c0',1.4,.7)
    def l1(c): [lf(c,a,l,17,v,'#255c57','#316f66') for a,l,v in ((-160,150,.3),(-134,170,.2),(-112,180,.1),(-20,150,-.3),(-46,170,-.2),(-68,180,-.1))]
    def l2(c): [lf(c,a,l,17,v,V1,V2) for a,l,v in ((-174,120,.3),(-147,156,.2),(-122,170,.1),(-6,120,-.3),(-33,156,-.2),(-58,170,-.1),(-90,150,0))]
    H_=((106,230),(150,276),(188,170),(232,300),(264,236))
    def l3(c): [tige(c,(b,(180+(x-180)*.4,y+130),(x,y)),4,3,'#8fae72') for x,y in H_]
    def l4(c):
        for i,(x,y) in enumerate(H_):
            k=1.15 if i==2 else 1; feuille(c,(x,y+12*k),-90,52*k,11.5*k,'ovale','#4a2f2a','#6b463a','#8a6252',veins=0); yy=y-(18 if i%2 else 10)*k
            for j in range(16): t=2*math.pi*j/16; p=(x+math.cos(t)*21*k,yy+math.sin(t)*6*k); c.line(s3([(x+math.cos(t)*9*k,yy+math.sin(t)*3*k),p]),'#f4ecd4',1.5); boule(c,*p,2.9*k,'#fff3cf')
    return 'colline','aube',[l1,l2,l3,l4]
def peplus():
    b=(180,516); G='#4f9150','#6fb163','#cdeaa0'
    def bract(c,x,y,k,o=0): [feuille(c,(x,y),a+o,34*k,19*k,'ovale','#6cae58','#8ecb72','#e0f4b4',veins=2) for a in (-150,-30)]; boule(c,x,y-7*k,5.4*k,'#d6dc62','#fffbd0'); [c.line(s3([(x+s_*3*k,y-10*k),(x+s_*9*k,y-15*k)]),'#e8e27a',2.6) for s_ in (-1,1)]
    R_=((98,262,-6),(180,226,0),(262,262,6)); E=[(x+dx,y+dy) for x,y,_ in R_ for dx,dy in ((-32,-46),(32,-46))]
    def l1(c):
        tige(c,(b,(178,430),(180,336)),7,5,'#8f7a5a')
        for x,y,_ in R_: tige(c,((180,340),((180+x)/2,y+46),(x,y)),4.6,3.6,'#7f9f5a')
        for (x,y),r in zip(E,[r for r in R_ for _ in (0,1)]): tige(c,(r[:2],((x+r[0])/2+2,(y+r[1])/2-4),(x,y)),3.4,2.6,'#7f9f5a')
        for i in range(8): y=498-i*20; s_=1 if i%2 else -1; feuille(c,(180,y),-90+s_*62,46,15,'spatule',*G,veins=2)
    def l2(c): [bract(c,x,y,1.05,o) for x,y,o in R_]; [feuille(c,(180,342),a,38,18,'ovale','#6cae58','#8ecb72','#e0f4b4',veins=2) for a in (-168,-12,-90)]
    def l3(c): [bract(c,x,y,.86) for x,y in E]
    def l4(c): tige(c,((181,452),(214,446),(236,424)),4.4,4,'#8f7a5a'); larme(c,238,440,7.5,'#ffffff')
    return 'ville','nuit',[l1,l2,l3,l4]
def cymbalaire():
    O=(180,398); T_=((44,470),(92,512),(262,512),(318,474),(112,300),(236,286),(180,516))
    def l1(c): D.extend(tige(c,(O,((x+180)/2,(y+O[1])/2-26),(x,y)),3.4,2.2,'#a0586a') for x,y in T_)
    D=[]
    def l2(c):
        for n,q in enumerate(D):
            for j in range(5,39,6): s_=1 if (j//6+n)%2 else -1; p=q[j]; e=p+np.array([s_*13,-13]); feuille(c,e,-90+s_*24,30-j*.18,23-j*.14,'lierre','#3a8468','#58a582','#cdeec0',veins=2,pet=p,pc='#a0586a')
    def fc(c,x,y,r,o=0):
        petale(c,(x,y+r*.1),62+o,r*.8,r*.13,'#8f6cc4','#a585d4','lance')
        for a,l in ((-112,1),(-68,1),(165,.72),(15,.72),(90,.78)): petale(c,(x,y),a+o,r*l,r*.33,'#a98ade','#cbb2f0','petale')
        for a in (-116,-104,-76,-64): e=unit(math.radians(a+o)); c.line(s3([(x+e[0]*r*.3,y+e[1]*r*.3),(x+e[0]*r*.8,y+e[1]*r*.8)]),'#6a46a8',1.6)
        for s_ in (-1,1): boule(c,x+s_*r*.17,y+r*.12,r*.2,'#f6cf4a','#fff6c0')
    F=((112,272,25),(236,256,27),(60,420,21),(300,424,22),(150,344,21),(206,342,20),(128,470,21),(234,474,21),(182,470,18))
    def l3(c): [tige(c,((x+(180-x)*.12,y+34),(x+4,y+20),(x,y)),2,1.6,'#a0586a') for x,y,_ in F]
    return 'mur','aube',[l1,l2,l3,lambda c:[fc(c,x,y,r,(x%5-2)*6) for x,y,r in F]]
def parietaire():
    b=(180,520); T_=((60,330),(112,236),(180,178),(250,240),(304,336)); D=[]
    def l1(c): D.extend(tige(c,(b,(180+(x-180)*.45,430),(x,y)),6,3,'#a34a52') for x,y in T_)
    def l2(c):
        for n,q in enumerate(D):
            for j in range(8,39,5): s_=1 if (j//5+n)%2 else -1; p=q[j]; d=q[min(j+1,39)]-q[j-1]; a=math.degrees(math.atan2(d[1],d[0])); l=62-j*.55; feuille(c,p,a+s_*56,l,l*.36,'goutte','#2f7a58','#4c9c70','#d8f0b8',veins=4)
            feuille(c,q[39],-90,34,11,'goutte','#3b8a64','#5aac7c','#d8f0b8',veins=2)
    def l3(c):
        for n,q in enumerate(D):
            for j in range(10,38,5): p=q[j]; [boule(c,p[0]+6.5*math.cos(i*1.26),p[1]+4.5*math.sin(i*1.26),3.5,('#d8c08a','#e2a08a','#c8d890')[i%3],'#fff4e0') for i in range(5)]
    return 'mur','crepuscule',[l1,l2,l3]
def gratteron():
    T_=(((150,522),(84,400),(104,196)),((184,522),(196,380),(178,140)),((214,522),(290,410),(262,206))); D=[]
    def l1(c):
        for P in T_:
            q=tige(c,P,5,3,'#6f9a52'); D.append(q); [c.line(s3([p,p+[s_*5,3.4]]),'#dff0b0',1.4) for p in q[2:38] for s_ in (-1,1)]
    def verti(c,p,l):
        for i in range(8): t=2*math.pi*i/8+.2; e=np.array([math.cos(t),math.sin(t)*.46-.16]); feuille(c,p,math.degrees(math.atan2(e[1],e[0])),l*np.linalg.norm(e),l*.12,'spatule','#3f8a50','#62ad66','#d0f0b0',veins=0)
    def l2(c): [verti(c,q[j],46-j*.55) for q in D for j in range(4,40,7)]
    def l3(c):
        for q in D:
            for j,s_ in ((36,-1),(36,1),(29,1),(29,-1),(22,-1)):
                p=q[j]; e=p+np.array([s_*24,-17]); c.line(s3([p,e]),'#8fb56e',2)
                if j>=29: croix(c,e[0],e[1],9.5,co='#e6f0a8')
                else: [(boule(c,e[0]+d,e[1],7.5,'#8a9a4a','#e8f0b0'),[c.line(s3([(e[0]+d+7*math.cos(t),e[1]+7*math.sin(t)),(e[0]+d+10.5*math.cos(t),e[1]+10.5*math.sin(t))]),'#f0f4c8',1.3) for t in np.linspace(0,6.28,11)]) for d in (-6,6)]
            croix(c,q[39][0],q[39][1]-4,10.5,co='#e6f0a8')
    return 'colline','hiver',[l1,l2,l3]
def verolierre():
    b=(180,518); G=((44,362),(92,262),(160,206),(226,218),(284,280),(318,370)); D=[]
    def l1(c):
        D.extend(tige(c,(b,(180+(x-180)*.4,440),(x,y)),4,2.4,'#8a8f62') for x,y in G)
        for n,q in enumerate(D):
            for j in range(7,40,6): s_=1 if (j//6+n)%2 else -1; p=q[min(j,39)]; d=q[min(j+1,39)]-q[j-1]; a=math.degrees(math.atan2(d[1],d[0])); feuille(c,p+s_*unit(math.radians(a+90))*7,a+s_*52,38-j*.2,25-j*.13,'lobe3','#33806a','#50a286','#c6ecc8',veins=2,pet=p,pc='#7fa87a')
    F=[]
    def l2(c):
        for n,q in enumerate(D):
            for j,r in ((39,17),(26,15)) if n%2 else ((39,18),(31,15)): s_=1 if (n+j)%2 else -1; p=q[j]; e=p+np.array([s_*(6 if j==39 else 20),-30]); tige(c,(p,p+np.array([s_*12,-12]),e),2.2,1.7,'#a9c78e'); F.append((e[0],e[1],r))
    def fv(c,x,y,r):
        for a,w in ((90,.40),(180,.5),(0,.5),(-90,.56)): petale(c,(x,y),a,r,r*w,'#a9b4ec','#cfd6fb','petale'); e=unit(math.radians(a)); c.line(s3([(x+e[0]*r*.3,y+e[1]*r*.3),(x+e[0]*r*.8,y+e[1]*r*.8)]),'#7080d0',1.5)
        c.circ((x*S,y*S),r*.25*S,'#ffffff')
    return 'colline','aube',[l1,l2,lambda c:[fv(c,*f) for f in F]]
def mache():
    b=(180,514); G='#3f8f58','#5fb070','#d2f2b8'
    def l1(c): [feuille(c,b,a,l,20,'spatule',*(('#2c7350','#3f8c62','#b8e4b0') if n%2 else G),veins=3) for n,(a,l) in enumerate(((-176,96),(-160,112),(-144,112),(-128,100),(-4,96),(-20,112),(-36,112),(-52,100)))]
    A=((180,360),(180,360)); E=[]
    def l2(c):
        tige(c,(b,(181,440),(180,372)),5.4,4.4,'#7fa85e'); feuille(c,(180,374),-158,46,12,'spatule',*G,veins=2); feuille(c,(180,374),-22,46,12,'spatule',*G,veins=2)
        for s_ in (-1,1):
            m=(180+s_*46,296); tige(c,((180,374),(180+s_*34,336),m),4.2,3.4,'#7fa85e'); [feuille(c,m,-90+t,34,9,'spatule',*G,veins=1) for t in (-72,72)]
            for d in (-1,1):
                n=(m[0]+d*28,238-(8 if s_*d<0 else -6)); tige(c,(m,(m[0]+d*20,268),n),3.4,2.8,'#7fa85e'); E.append(n)
    def l3(c):
        for x,y in E:
            [feuille(c,(x,y),a,24,7,'spatule',*G,veins=0) for a in (-165,-15,-125,-55)]
            for i in range(17): q=20*math.sqrt((i+.5)/17); t=i*2.4; px,py=x+q*math.cos(t),y-14+q*.62*math.sin(t); [c.circ(((px+3*math.cos(k*1.257))*S,(py+3*math.sin(k*1.257))*S),2.6*S,'#d4def8' if k%2 else '#f2f6ff') for k in range(5)]; c.circ((px*S,py*S),1.5*S,'#8aa0dc')
    return 'ville','crepuscule',[l1,l2,l3]
def laiteron():
    b=(180,518); G='#2f7f78','#4a9c90','#c6ecdc'; F=((108,232,27),(186,170,31),(258,240,27)); 
    def l1(c):
        tige(c,(b,(182,400),(184,300)),10,7,'#8fb58a')
        for x,y,r in F: tige(c,((184,304),((184+x)/2,y+64),(x,y)),5,3.6,'#8fb58a')
        for x,y,a,l,v in ((178,486,-172,124,.25),(182,480,-8,124,-.25),(178,420,-160,112,.2),(182,414,-20,112,-.2),(180,356,-146,84,.1),(184,350,-34,84,-.1)): feuille(c,(x,y),a,l,l*.36,'laiteron',*G,veins=0,cv=v)
    def l2(c):
        for x,y in ((146,268),(224,282),(222,196)): tige(c,((186,310),((x+186)/2,y+46),(x,y+14)),3.6,3,'#8fb58a'); feuille(c,(x,y+18),-90,32,11,'goutte','#3f8a72','#5fae8e','#c6ecdc',veins=0); [petale(c,(x,y-8),a,12,2.6,'#f3b52e','#ffcf4c') for a in (-112,-90,-68)]
        for x,y,r in F: feuille(c,(x,y+20),-90,26,14,'ovale','#3f8a72','#5fae8e','#c6ecdc',veins=0)
    return 'ville','aube',[l1,l2,lambda c:[fpis(c,*f) for f in F]]
def chelidoine():
    b=(180,516); G='#3f8a68','#62ac80','#d8f0c0'; F=((106,238,30),(190,172,34),(264,252,30),(148,316,22))
    def l1(c):
        for x,y,r in F: tige(c,(b,(180+(x-180)*.35,400),(x,y)),5.4,3.4,'#8fae62')
        for x,y,a,l,v in ((172,492,-168,104,.2),(188,492,-12,104,-.2),(170,430,-152,98,.1),(190,430,-28,98,-.1),(160,372,-140,66,0),(204,368,-40,66,0)): pinnee(c,(x,y),a,l,2,l*.40,*G,kind='lobe3',cv=v,ratio=.62,tk=1.15)
    def l2(c):
        for x,y in ((228,196),(136,262)): tige(c,((190+(x-190)*.5,y+80),(x,y+40),(x,y+12)),3,2.4,'#8fae62'); feuille(c,(x,y+14),-90,26,9,'ovale','#9ab04a','#bccb62','#eef2b4',veins=0)
        tige(c,((184,470),(222,468),(246,446)),4.6,4.2,'#8fae62'); larme(c,249,463,8,'#f5821f')
    def fl(c,x,y,r):
        for i in range(4): petale(c,(x,y),20+90*i,r,r*.55,'#f0b422','#ffd450','petale')
        for i in range(18): t=2*math.pi*i/18; c.line(s3([(x,y),(x+r*.42*math.cos(t),y+r*.42*math.sin(t))]),'#d8901a',1.4); boule(c,x+r*.42*math.cos(t),y+r*.42*math.sin(t),r*.055,'#ffeb9a')
        feuille(c,(x,y+r*.12),-90,r*.42,r*.09,'ovale','#6f9a3a','#8fb852',veins=0)
    return 'mur','braise',[l1,l2,lambda c:[fl(c,*f) for f in F]]
def mauve():
    b=(180,516); G='#2f7a62','#479a7a'
    def fm(c,x,y,a,r,pet):
        pet=np.array(pet,float); p=np.array([x,y],float); c.fill(s3(taper(bez(pet,(pet+p)/2+[5,8],p,T),4.4,3.2)),'#7fae7a'); t=np.linspace(-math.pi*.86,math.pi*.86,161); q=r*(1-.20*np.abs(np.sin(t*2.9))**2.2)*(1-.05*np.abs(np.cos(t*17))); A_=math.radians(a); P=np.stack([x+q*np.cos(t+A_),y+q*np.sin(t+A_)],1); P=np.vstack([[p],P])
        c.fill(s3(P),G[0]); c.fill(s3(np.vstack([[p],P[81:]])),G[1])
        for k in range(-2,3): e=unit(A_+k*.98); c.line(s3([p,p+e*r*.82]),'#c2e8c0',1.9,.85); [c.line(s3([p+e*r*.42,p+e*r*.42+unit(A_+k*.98+d)*r*.27]),'#c2e8c0',1.3,.7) for d in (-.6,.6)]
    def l1(c): [fm(c,*v) for v in ((94,430,-150,48,(180,512)),(266,430,-30,48,(180,512)),(180,404,-90,44,(180,512)))]
    def l2(c): [fm(c,*v) for v in ((132,478,-140,48,(180,514)),(228,478,-40,48,(180,514)),(74,496,-172,34,(180,514)),(286,496,-8,34,(180,514)))]
    F=((102,266,38),(194,188,46),(268,290,37),(146,352,27))
    def l3(c): [tige(c,(b,(180+(x-180)*.35,410),(x,y)),6,4,'#8fae72') for x,y,_ in F]; [feuille(c,(x,y),-90,24,10,'goutte','#4f8f62','#6fae7a',veins=0) for x,y in ((232,232),(134,226))]; [tige(c,((190,300),((x+190)/2,262),(x,y)),3,2.4,'#8fae72') for x,y in ((232,232),(134,226))]
    def fl(c,x,y,r):
        for i in range(5):
            a=72*i-90
            for d in (-13,13): petale(c,(x,y),a+d,r,r*.27,'#b257a8','#cf82c6','petale')
            for d in (-15,0,15): e=unit(math.radians(a+d)); c.line(s3([(x+e[0]*r*.16,y+e[1]*r*.16),(x+e[0]*r*(.86 if d else .72),y+e[1]*r*(.86 if d else .72))]),'#6a1f70',2.5,.85)
        c.circ((x*S,y*S),r*.13*S,'#f3dcee'); [boule(c,x+r*.13*math.cos(i*.9),y+r*.13*math.sin(i*.9),r*.05,'#ffffff') for i in range(7)]
    return 'colline','crepuscule',[l1,l2,l3,lambda c:[fl(c,*f) for f in F]]
RECETTES.clear(); RECETTES.update({'ranunculus-ficaria':ficaire,'cardamine-hirsuta':cardamine,'capsella-bursa-pastoris':bourse,'geranium-robertianum':robert,'plantago-lanceolata':plantain,'euphorbia-peplus':peplus,'cymbalaria-muralis':cymbalaire,'parietaria-judaica':parietaire,'galium-aparine':gratteron,'veronica-hederifolia':verolierre,'valerianella-locusta':mache,'sonchus-oleraceus':laiteron,'chelidonium-majus':chelidoine,'malva-sylvestris':mauve})
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p: print(p.map(rendre,sys.argv[1:] or list(RECETTES)))
