"""Planches du petit livre des plantes, seconde partie, et couverture."""
from planches import *
def deuxciels(a,b,x=190):
    im=fond(AMB[a][0]); n=fond(AMB[b][0]); m=np.zeros((th.H,th.W),np.uint8); X=np.linspace(-10,262,60); cv2.fillPoly(m,[np.array([[int((x+8*math.sin(v/26))*S),int(v*S)] for v in X]+[[th.W+20,int(262*S)],[th.W+20,-30]],np.int32)],255,cv2.LINE_AA); im=shadow(im,m,-6,6,16,.42,(58,28,52)); a_=m[...,None].astype(np.float32)/255; return (im*(1-a_)+n*a_).astype(np.uint8)
def messagers():
    im=deuxciels('ete','nuit'); im=put(im,lambda c:c.circ((78*S,64*S),44*S,'#fff1b4'),3,8,.24); im=put(im,lambda c:c.circ((290*S,62*S),40*S,'#d9ecbf'),3,8,.24); im=put(im,lambda c:c.fill(s3(bosse(214,5,3)),'#4f7f86'),4,8,.34)
    def l1(c):
        q=tige(c,((58,232),(52,180),(60,128)),5,4,'#8a6a5a'); [feuille(c,(q[j][0]+s_*4,q[j][1]),90-s_*66,34,15,'coeur',*(G2 if j<16 else G3),crn=.10,k=8,veins=3) for j in (8,20) for s_ in (-1,1)]
        for j,k in ((28,1.0),(37,.86)): [flam(c,q[j][0]+s_*3,q[j][1],s_,1.25*k) for s_ in (-1,1)]
        feuille(c,(60,128),-90,20,8,'coeur',*G3,veins=1)
        for x,y in ((136,232),(160,234)): tige(c,((x,y),(x+4,y-50),(x-4,y-92)),4,3,'#8fb8a4'); [feuille(c,(x+1,y-28),-90+s_*60,28,9,'ovale','#4a9488','#79b8a8','#e6f6ee',veins=1) for s_ in (-1,1)]
        globe(c,132,132,22,'#c03a66','#e27092','#ffdce6',40); globe(c,160,144,18,'#c03a66','#e27092','#ffdce6',32)
    def l2(c):
        tige(c,((262,236),(256,190),(250,150)),5,4,'#7fae7a'); [feuille(c,(259,200),-90+s_*70,48,20,'fleche',*(G5 if s_<0 else G1),veins=3) for s_ in (-1,1)]; trompette(c,246,132,34,-128)
        for x,h,d in ((322,104,-10),(338,124,4),(352,92,10)):
            q=tige(c,((x,236),(x+d*.4,236-h*.5),(x+d,236-h)),2.6,1.8,'#9fb878')
            for i in range(9): p=q[39-i*2]; s_=1 if i%2 else -1; feuille(c,p,-90+s_*30,11,2.6,'goutte','#8fa06a','#c4cf9a','#f0f4d0',veins=0); c.circ(((p[0]+s_*7)*S,(p[1]+3)*S),1.4*S,'#f7cc55')
        rg=R0(5); [c.circ(((310-rg.uniform(0,52))*S,(104+rg.uniform(-26,40))*S),rg.uniform(1.0,1.9)*S,'#f7dc7a',.9) for _ in range(34)]
    im=put(im,l1,4,7,.40); im=put(im,l2,4,7,.44); im=put(im,lambda c:(abeille(c,92,104,1.35,-1,10),papillon(c,150,88,1.25,'#e8862e','#f7c04a',18),papillon(c,210,86,1.35,'#8a7a9a','#c9bcd4',52)),3,6,.42)
    return put(im,nums([(24,96),(182,62),(212,46),(296,150)]),2,4,.4),(130,120,170)
def fenetre(im,x,y,r,ca,f):
    im=put(im,lambda c:c.circ((x*S,y*S),(r+3)*S,CR),4,8,.42); im=put(im,lambda c:c.circ((x*S,y*S),r*S,ca),1,3,.30)
    def g(c): c.c.save(); c.c.new_path(); c.c.arc(x*S,y*S,r*S,0,2*math.pi); c.c.clip(); f(c); c.c.restore()
    return put(im,g,3,5,.38)
def defenses():
    im=ciel('crepuscule',(180,126),104)
    def epine(c): q=tige(c,((0,104),(60,70),(126,44)),13,10,'#4a3446'); [c.fill(s3(taper(np.array([q[j],q[j]+unit(r_(di(q,j)+s_*68))*32]),8,.4)),'#4a3446') for j,s_ in ((14,-1),(24,1),(33,-1))]; [feuille(c,q[j],di(q,j)+a,26,9,'ovale',*G3,veins=2) for j,a in ((19,60),(28,-62))]
    def aig(c): q=tige(c,((112,70),(180,20),(246,92)),12,11,'#8a3f52'); [c.fill(s3(chaikin([q[j]-unit(r_(di(q,j)))*8,q[j]+unit(r_(di(q,j)+s_*70))*17+unit(r_(di(q,j)))*-5,q[j]+unit(r_(di(q,j)))*5],1)),'#d08a92') for j,s_ in ((9,-1),(16,1),(20,-1),(27,1),(31,-1))]
    def poil(c):
        c.fill(s3(bosse(104,4,2)),'#43986a'); 
        for x,h in ((272,34),(290,46),(309,52),(328,42)): c.fill(s3([(x-6,112),(x-5,100),(x-1.4,104-h),(x+1.4,104-h),(x+5,100),(x+6,112)]),'#dff0f4',.95); c.circ((x*S,(103-h)*S),3*S,'#ffffff'); c.fill(s3([(x-4,110),(x-3,98),(x+3,98),(x+4,110)]),'#e8c84a')
        [goutte(c,x,y,2.6,'#e8c84a') for x,y in ((318,40),(330,46),(326,58))]
    def lait(c): tige(c,((70,236),(100,204),(120,172)),12,10,'#c0485a'); [feuille(c,(92,212),a,36,13,'ovale',*G2,veins=2) for a in (-160,30)]; c.circ((121*S,170*S),5.4*S,'#ffffff'); larme(c,132,186,7,'#ffffff'); larme(c,128,208,4.6,'#ffffff')
    def odeur(c): feuille(c,(204,214),-34,66,34,'coeur',*G3,crn=.10,k=9,veins=4); [c.line(s3(np.stack([232+i*13+5*np.sin(np.linspace(0,6.5,30)+i),np.linspace(172,146,30)-abs(i-1)*-4],1)),'#f7f0c0',3,.9) for i in range(3)]; c.line(s3([(226,196),(240,204),(236,214)]),'#f7f0c0',2.2); feuille(c,(262,210),172,26,5,'ovale','#e8c84a','#f6e08a','#fff4c0',veins=0); [c.circ(((x)*S,206*S),3.4*S,'#6a4a5a') for x in (262,)]
    for x,y,ca,f in ((62,74,'#e6cfe6',epine),(180,64,'#f6dcc0',aig),(300,74,'#cfe2e8',poil),(110,186,'#f2d2cc',lait),(244,186,'#d6e8cc',odeur)): im=fenetre(im,x,y,47,ca,f)
    return put(im,nums([(24,30),(140,22),(340,30),(64,226),(292,226)]),2,4,.4),(180,64,104)
def hiver():
    im=ciel('hiver',(206,66),62); im=put(im,lambda c:c.fill(s3(bosse(118,6,3)),'#c9d2ec'),3,8,.26); im=terre(im,142,('#8a6a78','#6f5068','#553a54'),(6,40,74),3); im=put(im,lambda c:c.fill(s3(np.vstack([bosse(140,3,4,2.4)[:90],bosse(150,2.4,9,3.1)[:90][::-1]])),'#fbfaff'),2,5,.3); B='#f4e2c4'
    def l1(c):
        [feuille(c,(66,146),a,44,11,'pissenlit',*(G5 if i%2 else G2),k=4,veins=1) for i,a in enumerate((-178,-160,-140,-40,-20,-2))]; racines(c,66,148,72,B,7,8,6)
        racines(c,190,212,18,B,4,3,3); feuille(c,(190,216),-90,44,18,'goutte','#c9a06a','#e6c694','#fff0d0',veins=4,vl=.95); feuille(c,(190,180),-90,17,4.6,'goutte',*G3,veins=0)
        for x,y in ((246,170),(262,190),(278,172),(254,208),(292,196)): feuille(c,(x-6,y),0,13,4.8,'ovale','#4a2f2a','#8a5a48','#c49a7a',veins=0)
    def l2(c):
        q=tige(c,((-10,20),(70,44),(136,18)),8,4,'#6f5460'); r2=tige(c,(q[20],(90,60),(112,72)),4.6,3,'#6f5460')
        for p,a in ((q[12],-60),(q[27],70),(q[39],-20),(r2[20],-50),(r2[39],36)): feuille(c,p,a,20,6.4,'goutte','#8a4a4a','#b4685e','#e6a890',veins=0); u=unit(r_(a)); [c.line(s3([p+u*20*t-np.array([-u[1],u[0]])*5*(1-t),p+u*20*(t+.16),p+u*20*t+np.array([-u[1],u[0]])*5*(1-t)]),'#6a3440',1.3) for t in (.25,.5)]
        t=tige(c,((336,270),(334,130),(340,-10)),34,30,'#7a5a62'); [c.line(s3([(328+i*6,250),(326+i*7,130),(330+i*6,0)]),'#5f4452',1.6,.7) for i in range(4)]
        P=[(318,30),(346,52),(312,72),(344,96),(316,116),(340,136)]; c.line(s3(chaikin([(330,150),*P[::-1],(330,0)],3)),'#6b2f3a',3.4); [feuille(c,(x,y),(-150 if x<330 else -30)+20*math.sin(i),32,27,'lierre','#1d5148','#2f7a62','#b8dca8',veins=3) for i,(x,y) in enumerate(P)]
        for x,y,r in ((160,50,5),(226,24,6),(262,62,5),(40,96,5),(124,104,4.6),(286,28,4),(190,108,4),(20,62,4)): [c.line(s3([(x-r*math.cos(z),y-r*math.sin(z)),(x+r*math.cos(z),y+r*math.sin(z))]),'#ffffff',1.7,.95) for z in (0,math.pi/3,2*math.pi/3)]
    im=put(im,l1,3,6,.40); im=put(im,l2,4,7,.42); return put(im,nums([(24,170),(152,24),(156,196),(318,214),(290,112)]),2,4,.4),(76,150,176)
def trottoir():
    im=ciel('ete',(120,58),50); im=put(im,lambda c:[c.fill(rect(x,92-h,w,h+60),'#8fb0b8') or c.fill(s3([(x-3,92-h),(x+w+3,92-h),(x+w-3,84-h),(x+3,84-h)]),'#4f7f8a') for x,w,h in ((60,46,20),(108,36,34),(146,54,14),(204,40,28),(330,40,20))],3,7,.3)
    im=terre(im,152,('#a4706a','#7f5260','#5f3f52'),(0,34,68),2)
    def mur(c):
        c.fill(rect(-5,-5,46,158),'#b8707c'); rg=R0(4)
        for k in range(13): [c.fill(rect(-20+j*24+(12 if k%2 else 0),2+k*12,22,10),mix('#b8707c','#ffffff' if rg.random()>.5 else '#3a1838',rg.uniform(.03,.16))) if -20+j*24+(12 if k%2 else 0)<18 else None for j in range(3)]
        c.fill(rect(39,-5,4,158),mix('#b8707c','#2a1030',.35))
    im=put(im,mur,4,8,.36)
    def dalle(c):
        for x0,x1 in ((36,166),(178,268),(272,372)): c.fill(s3([(x0,140),(x1,140),(x1-2,158),(x0+2,158)]),'#8f86a4'); c.fill(rect(x0,138,x1-x0,5),'#b9b0ca'); [c.circ((x*S,(149+(x*7)%5)*S),1.1*S,'#6f6688') for x in range(int(x0)+8,int(x1)-6,11)]
    def l1(c): racines(c,172,144,96,'#f4e2c4',9,8,7); racines(c,270,146,34,'#f4e2c4',4,4,3)
    def l2(c):
        [feuille(c,(172,142),a,l,12,'pissenlit',*(G2 if i%2 else G3),k=4,veins=1) for i,(a,l) in enumerate(((-176,50),(-156,56),(-24,56),(-4,50),(-128,44),(-52,44)))]; tige(c,((172,142),(166,110),(174,80)),4,3.4,'#a9b87a'); soleil(c,174,76,20,JAUNE)
        [feuille(c,(270,140),a,34,5.4,'cerf',*G3,veins=0,lw=1.6) for a in (-179,-168,-150,-30,-12,-1)]; [epig(c,tige(c,((270,140),(270+d*1.4,134),(270+d*1.8,118)),2,1.8,'#a9b478'),18,('#a8a05a','#c9c07c'),1.7,12) for d in (-9,9)]
        [c.line(s3(np.stack([46+i*11+3*np.sin(np.linspace(0,9,40)),np.linspace(128,86,40)],1)),'#f2a04a',2.6,.85) for i in range(3)]
        for x in (74,96,118): [c.circ(((x+d)*S,134*S),r*S,'#2a1626') for d,r in ((-5,3.2),(0,2.2),(4.4,2.8))]; [c.line(s3([(x+d,134),(x+d+z,139)]),'#2a1626',1.2) for d in (-3,0,3) for z in (-2,2)]
    def pied(c): c.fill(s3(chaikin([(286,20),(334,14),(338,70),(330,92),(330,112),(262,116),(246,110),(250,98),(276,90),(292,74)],2)),'#5b437c'); c.fill(s3(chaikin([(244,108),(332,110),(334,120),(246,120)],1)),'#33234f'); [c.line(s3([(284+i*3,82-i*13),(302+i*3,84-i*13)]),'#f0c56b',2.6) for i in range(4)]; c.fill(s3([(284,8),(336,2),(337,26),(286,31)]),'#7a5a9c')
    im=put(im,l1,2,5,.36); im=put(im,dalle,4,7,.42); im=put(im,l2,3,6,.40); im=put(im,pied,5,10,.44)
    return put(im,nums([(212,170,(182,152)),(136,216,(164,212)),(300,136),(66,72),(96,112)]),2,4,.4),(172,110,176)
def histoire():
    im=ciel('ete',(180,86),82); X=[0,72,144,216,288]; H_=[206,186,166,146,126]; K=['#3f86a8','#6f9f8a','#5f8f86','#4f7f86','#3f6f86']
    for i in range(5)[::-1]:
        x=X[i]; y=H_[i]; im=put(im,lambda c:c.fill(s3(chaikin([(x-12,262),(x-12,y+7),(x+4,y),(x+72,y-2),(x+90,y+10),(x+90,262)],2)),K[i]),4,8,.36)
    def l0(c): [c.line(s3(np.stack([np.linspace(-4,72,40),y+2.4*np.sin(np.linspace(0,12,40)+y)],1)),'#a9d8ea',2.2,.8) for y in (214,224,234,244)]
    def l1(c):
        for x,h,s_ in ((18,46,1),(32,60,-1),(48,44,1)): t=np.linspace(0,1,40); q=np.stack([x+6*s_*np.sin(t*9),236-h*t],1); c.fill(s3(taper(q,7,2)),'#5fbf8a'); c.line(s3(q),'#bff0cc',1.3)
        for x in range(86,142,7): h=13+(x*7)%9; q=tige(c,((x,188),(x+1,188-h*.5),(x+2,188-h)),1.6,1.2,'#a8704a'); feuille(c,(x+2,189-h),-60,7,2.4,'ovale','#a87a3a','#cfa05a',veins=0); [feuille(c,(x,188-z),-90+s_*50,6,1.8,'lance','#4f9a4a','#7fc46a',veins=0) for z in (0,4,8) for s_ in (-1,1)]
        def fr(p,a,L,cv):
            c.line(s3([rep(p,a,L,cv,u,0) for u in np.linspace(0,L,20)]),'#2f6a46',2.4)
            for i in range(13): u=L*(.14+.84*i/13); w=(17*(1-i/13)+3)*(.6 if i==0 else 1); d=math.degrees(r_(a)+cv*u/L); [feuille(c,rep(p,a,L,cv,u,0),d+s_*70,w,w*.20,'lance',*(G2 if s_<0 else G3),veins=0,lw=.8) for s_ in (-1,1)]
        [fr((182,168),*v) for v in ((-90,78,.05),(-128,72,-.5),(-52,72,.5),(-158,54,-.5),(-22,54,.5))]; P=np.array([[214+(9-t*1.1)*math.cos(t),132+(9-t*1.1)*math.sin(t)] for t in np.linspace(0,7.4,40)]); c.line(s3(np.vstack([[(210,168),(222,150)],P])),'#7fc46a',3.4)
        c.fill(rect(250,120,8,30),'#7a5648'); [c.fill(s3([(254-w,y),(254+w,y),(254,y-34)]),k) for w,y,k in ((33,126,'#1f5a4c'),(27,104,'#2a6a58'),(20,82,'#357a64'),(13,62,'#408a70'))]; [feuille(c,(254+d,y),90,15,4.6,'ovale','#8a5a3a','#b07f52','#d8b08a',veins=0) for d,y in ((-18,112),(16,108),(-8,88))]
        q=tige(c,((324,130),(320,90),(326,52)),5,4,'#5f9a5a'); feuille(c,q[12],-150,34,11,'ovale',*G2,veins=3); feuille(c,q[18],-34,32,10,'ovale',*G3,veins=3); fleur5(c,326,48,25,.56,'#d6598f','#f29abf',co='#f4c64a',cr=.24,nerv='#a83a72'); feuille(c,(342,128),-70,44,6,'epee',*G3,veins=0); feuille(c,(300,130),-112,40,6,'epee',*G2,veins=0)
    im=put(im,l0,1,3,.2); im=put(im,l1,4,7,.42); im=put(im,lambda c:abeille(c,296,34,1.0,1,12),3,5,.4); return put(im,nums([(34,162),(112,146),(150,112),(222,44),(288,72)]),2,4,.4),(254,96,150)
def capitule():
    im=ciel('aube',(122,120),92)
    def l1(c):
        tige(c,((120,262),(121,236),(120,206)),13,15,'#6f9f5a'); [feuille(c,(120+s_*x,212-abs(x)*.30),-90+s_*(66+x*.5),40,10,'goutte',*(G2 if s_<0 else G3),veins=1) for x in (10,30,50) for s_ in (-1,1)]
        [feuille(c,(120+s_*62,184),-90+s_*a,l,14,'spatule','#e6e9f8','#ffffff','#c9cfe8',veins=2,cv=s_*.2) for a,l in ((58,92),(84,96),(34,86)) for s_ in (-1,1)]
    def l2(c):
        X=np.linspace(-1,1,60); D=np.stack([120+72*X,196-46*np.sqrt(1-X**2*.92)],1); c.fill(s3(np.vstack([D,[(186,204),(150,216),(120,220),(90,216),(54,204)]])),'#cfe0a0'); c.line(s3(D),'#8fae5a',2.4)
        for i,x in enumerate(np.linspace(-.94,.94,17)):
            y=196-46*math.sqrt(1-x*x*.92); a=-90+x*46; p=np.array([120+72*x,y]); h=34-8*abs(x) if i%2 else 30-8*abs(x); u=unit(r_(a)); o=np.array([-u[1],u[0]]); c.fill(s3([p-o*2.6,p+u*h*.86-o*4,p+u*h-o*5.6,p+u*h*.9,p+u*h+o*5.6,p+u*h*.86+o*4,p+o*2.6]),'#eeb42a' if i%2 else '#f7cc4a'); feuille(c,p-u*7,a,9,3,'ovale','#8a6a3a','#b8965a','#b8965a',veins=0); c.line(s3([p+u*h*.7,p+u*(h+6)]),'#b8761e',1.8); [c.line(s3([p+u*(h+6),p+u*(h+9)+o*z*3]),'#b8761e',1.6) for z in (-1,1)]
    def z1(c):
        c.fill(s3([(262,96),(258,62),(246,42),(258,44),(268,36),(278,44),(290,42),(278,62),(274,96)]),'#f7cc4a'); c.fill(s3([(268,96),(268,36),(278,44),(290,42),(278,62),(274,96)]),'#eeb42a'); feuille(c,(268,116),-90,24,9,'ovale','#a8c06a','#cfe0a0','#eef8d0',veins=0); c.line(s3([(268,96),(268,26)]),'#b8761e',2.6); [c.line(s3([(268,27),(268+d*9,18)]),'#b8761e',2.6) for d in (-1,1)]; c.fill(rect(264,44,8,18),'#c9862a')
    def z2(c): feuille(c,(272,206),-62,82,19,'spatule','#e6e9f8','#ffffff','#c9cfe8',veins=2); feuille(c,(268,222),-76,22,8,'ovale','#a8c06a','#cfe0a0','#eef8d0',veins=0); c.line(s3([(272,204),(282,176)]),'#b8761e',2.4); [c.line(s3([(282,177),(282+d,168)]),'#b8761e',2.2) for d in (-5,7)]
    im=put(im,l1,4,8,.42); im=put(im,l2,3,6,.40); im=fenetre(im,268,66,56,'#cfe0ea',z1); im=fenetre(im,290,190,52,'#e6cfe6',z2)
    im=put(im,lambda c:[c.line(s3(P),CR,2.4) for P in (((150,122),(214,82)),((206,160),(240,176)))],1,3,.3)
    return put(im,nums([(18,106,(30,146)),(108,92,(116,122)),(70,234,(94,208)),(214,232,(200,208)),(326,112,(272,106))]),2,4,.4),(122,150,176)
def couverture():
    im=ciel('crepuscule',(180,84),74); P,x,y=None,None,None
    for yy,a,sd,col,pr in ((128,6,3,'#b98ab4',2.2),(146,5,8,'#8a66a4',2.7)): im=put(im,lambda c:c.fill(s3(bosse(yy,a,sd,pr,187)),col),3,8,.3)
    t=np.linspace(0,1,30); hg=bez(np.array([180.,150.]),np.array([118.,118.]),np.array([34.,138.]),t); bg=bez(np.array([180.,172.]),np.array([118.,142.]),np.array([30.,162.]),t); mir=lambda Q:np.stack([360-Q[:,0],Q[:,1]],1)
    def cuir(c): c.fill(s3([(22,144),(180,160),(338,144),(344,172),(182,186),(178,186),(16,172)]),'#5b2f58')
    def pages(c):
        for k in range(4)[::-1]:
            for Q,B_ in ((hg,bg),(mir(hg),mir(bg))): c.fill(s3(np.vstack([Q,(B_+[0,k*2.4])[::-1]])),'#fff0d8' if k==0 else ('#e2c9a8' if k%2 else '#f2dcbc'))
        for Q,s_ in ((hg,-1),(mir(hg),1)):
            for i in range(4): u=np.linspace(.18,.86 if i<3 else .5,20); X=180+s_*u*146; Y=np.interp(u,np.linspace(0,1,30),hg[:,1])+5+i*4.4; c.line(s3(np.stack([X,Y],1)),'#a88aa0',1.8,.75)
        c.line(s3([(180,150),(180,180)]),'#c9a888',2.4)
    im=put(im,cuir,5,10,.46); im=put(im,pages,4,7,.40)
    def l1(c):
        q=tige(c,((180,152),(176,104),(182,52)),6,4.4,'#7fa35e'); [feuille(c,q[j],-90+s_*a,l,l*.32,'ovale',*(G2 if s_<0 else G3),veins=4) for j,s_,a,l in ((7,-1,66,46),(10,1,64,44),(19,-1,56,34),(22,1,54,32))]
        a=tige(c,((178,154),(130,124),(116,78)),4,3,'#7fa35e'); [feuille(c,a[j],di(a,j)+s_*56,20,6,'ovale',*G3,veins=1) for j,s_ in ((14,1),(20,-1),(28,1))]; b=tige(c,((182,154),(232,124),(246,84)),4,3,'#7fa35e'); [feuille(c,b[j],di(b,j)+s_*56,20,6,'ovale',*G2,veins=1) for j,s_ in ((14,1),(20,-1),(28,1))]
        P=np.array([[84+(13-u*1.5)*math.cos(u+2.4),92+(13-u*1.5)*math.sin(u+2.4)] for u in np.linspace(0,7.6,46)]); c.line(s3(np.vstack([[(172,156),(110,144),(78,118)],P])),'#5f9a5a',4); tige(c,((186,156),(262,146),(290,104)),3,2.4,'#8fae72'); [feuille(c,(176,154),z,40,6.4,'epee',*G3,veins=0,cv=-.5) for z in (-164,-150)]; [feuille(c,(184,154),z,40,6.4,'epee',*G2,veins=0,cv=.5) for z in (-16,-30)]
    def l2(c): soleil(c,182,48,32,((22,1,.105,'#e9ecfa','#ffffff'),(22,.84,.10,'#ffffff','#ffffff')),(.36,'#eeb42a','#ffe38a')); pavot(c,114,74,20); globe(c,248,78,18,'#7a5cc0','#a88fe4','#eadcff',34)
    im=put(im,l1,4,7,.40); im=put(im,l2,4,7,.42); im=put(im,lambda c:aigrette(c,292,92,22),2,5,.3)
    im=put(im,lambda c:(papillon(c,66,46,1.1,'#e8862e','#f7c04a',-24),abeille(c,222,36,.95,-1,-8)),3,6,.42)
    def etoiles(c): [(c.line(s3([(x,-4),(x,y-r)]),'#ffe3a6',1.5,.8),c.fill(s3([(x+(r if i%2==0 else r*.44)*math.sin(math.pi*i/5),y-(r if i%2==0 else r*.44)*math.cos(math.pi*i/5)) for i in range(10)]),'#ffe3a6')) for x,y,r in ((28,34,6),(108,22,4.6),(268,20,4.6),(332,38,6))]
    return put(im,etoiles,3,6,.4),None
RECETTES.clear(); RECETTES.update({'messagers':messagers,'defenses':defenses,'hiver':hiver,'trottoir':trottoir,'histoire':histoire,'capitule':capitule,'couverture':couverture})
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p: print(p.map(rendre_p,sys.argv[1:] or list(RECETTES),chunksize=1))
