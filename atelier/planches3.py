"""Planches du petit livre des plantes, troisieme partie."""
from planches2 import *
R0=np.random.default_rng
from plantes9 import ronde,boutondor,grasse
import planches2
T_='#8fb56e'; BL='#f6e6c8'
def moit(c,x,y,r,col,a0=0,a1=360): t=np.radians(np.linspace(a0,a1,70)); c.fill(s3(np.vstack([[(x,y)],np.stack([x+r*np.cos(t),y+r*np.sin(t)],1)])),col)
def ell(c,x,y,rx,ry,col,a=1,lw=None): t=np.linspace(0,6.283,70); P=s3(np.stack([x+rx*np.cos(t),y+ry*np.sin(t)],1)); c.fill(P,col,a) if lw is None else c.line(P,col,lw,a,True)
def soleilp(c,x,y,r): [c.fill(s3([(x+r*math.cos(a-.12),y+r*math.sin(a-.12)),(x+(r*1.75 if i%2 else r*1.5)*math.cos(a),y+(r*1.75 if i%2 else r*1.5)*math.sin(a)),(x+r*math.cos(a+.12),y+r*math.sin(a+.12))]),'#f7c948') for i,a in enumerate(np.linspace(0,6.283,20,endpoint=False))]; c.circ((x*S,y*S),r*S,'#fbd968')
def nuages(im,L): return put(im,lambda c:[c.circ(((x+dx)*S,(y+dy)*S),r*S,'#f4f2fa') for x,y,k in L for dx,dy,r in ((-14*k,0,9*k),(0,-5*k,12*k),(14*k,0,9*k))],2,5,.2)
def racinesp():
    im=ciel('aube',(180,54),58); im=terre(im,86,pas=(0,60,112))
    def l1(c):
        q=tige(c,((58,88),(54,150),(60,226)),17,1.4,BL); [c.line(s3(bez(q[j],q[j]+[s_*13,4],q[j]+[s_*24,16],np.linspace(0,1,12))),BL,2) for j,s_ in ((9,1),(14,-1),(19,1),(25,-1),(30,1))]
        [c.line(s3(bez(np.array([138.,88]),np.array([138.,88])+unit(r_(a))*34+[0,-4],np.array([138.,88])+unit(r_(a))*l,np.linspace(0,1,20))),BL,2.2) for a,l in ((38,60),(52,82),(64,92),(76,100),(90,104),(104,100),(116,92),(128,82),(142,60))]
        q=tige(c,((226,88),(222,140),(230,206)),6,1,BL); [c.line(s3(tige(c,(q[j],q[j]+[s_*16,3],q[j]+[s_*30,14]),2.6,1,BL)),BL,1) for j,s_ in ((8,1),(12,-1),(18,1),(24,-1),(30,1))]; [boule(c,q[j][0]+s_*d,q[j][1]+e,4.6,'#e88a8a','#ffe0d8') for j,s_,d,e in ((8,1,16,5),(12,-1,14,5),(12,-1,26,11),(18,1,20,7),(24,-1,17,6),(30,1,12,6),(18,1,30,14))]
        q=tige(c,((306,88),(302,130),(306,176)),6,1.4,BL); [tige(c,(q[j],q[j]+[s_*14,4],q[j]+[s_*24,15]),2.6,1,BL) for j,s_ in ((10,1),(16,-1),(24,1),(30,-1))]
    def l2(c):
        rg=R0(5)
        for x,y in ((330,140),(278,150),(326,168),(284,178),(306,176)):
            for _ in range(7):
                p=np.array([x,y],float); P=[p]; a=rg.uniform(0,6.28)
                for _ in range(9): a+=rg.uniform(-.6,.6); p=p+unit(a)*6.5; p=np.array([min(max(p[0],256),354),min(max(p[1],100),244)]); P.append(p)
                c.line(s3(chaikin(P,2)),'#f2d28a',1.4,.95)
    def l3(c):
        rosette(c,(58,88),44,11,'pissenlit',(G3,G2),(-172,-150,-126,-54,-30,-8),.1,k=4,veins=0); tige(c,((58,88),(60,60),(58,40)),3,2.4,T_); fpis(c,58,36,13)
        [feuille(c,(138,90),a,l,4,'epee',*(G2 if n%2 else G3),veins=0,cv=v) for n,(a,l,v) in enumerate(((-150,48,.8),(-128,66,.5),(-108,76,.2),(-92,80,0),(-74,74,-.2),(-54,64,-.5),(-32,46,-.8)))]
        [ (tige(c,((226,88),(226+(x-226)*.5,70),(x,y)),2.4,1.8,T_),folioles(c,(x,y),-90+(x-226)*.5,13,8,3,112,'petale',G2,veins=0)) for x,y in ((206,64),(246,62),(226,50))]; tige(c,((226,88),(232,50),(236,34)),2.4,2,T_); pompon(c,236,28,11,('#b0488a','#d678b0','#f4bedb'))
        tige(c,((306,88),(304,60),(306,30)),4,3,T_); [feuille(c,(306,y),-90+s_*60,28,9,'ovale',*G2,veins=2) for y in (74,56,40) for s_ in (-1,1)]
        for x,k in ((342,1),(330,.7)): c.fill(s3([(x-3*k,92),(x+3*k,92),(x+2*k,74+(1-k)*30),(x-2*k,74+(1-k)*30)]),'#f8ecd8'); moit(c,x,76+(1-k)*30,11*k,'#c8573a',180,360); [c.circ(((x+dx*k)*S,(76+(1-k)*30+dy*k)*S),1.4*k*S,'#fff0d8') for dx,dy in ((-5,-4),(1,-7),(6,-3))]
    for f in (l1,l2,l3): im=put(im,f,3,6,.40)
    return put(im,nums([(24,150,(54,150)),(168,196,(150,176)),(206,232,(214,176)),(332,226,(322,196))]),2,4,.4),(226,132,150)
def boire():
    im=ciel('ete',(66,52),44); im=terre(im,190,pas=(0,28,50)); im=nuages(im,[(238,40,1),(300,58,.8)])
    im=put(im,lambda c:soleilp(c,66,52,24),3,7,.3)
    def l1(c): racines(c,150,192,54,n=8,w=8,sd=3); [goutte(c,x,y,3.6) for x,y in ((108,222),(126,240),(186,236),(196,216),(92,238),(210,240))]
    def l2(c): tige(c,((150,194),(146,130),(152,46)),13,8,'#7fa35e'); c.line(s3(bez(np.array([150.,196]),np.array([146.,130]),np.array([152.,50]),T)),'#5a9bd6',3.4); [feuille(c,(150,y),-90+s_*(66 if y>90 else 50),l,l*.32,'ovale',*G2,veins=4) for y,l,ss in ((158,62,(-1,)),(140,60,(1,)),(116,54,(-1,)),(96,52,(1,)),(70,44,(-1,1))) for s_ in ss]
    for f in (l1,l2): im=put(im,f,3,7,.38)
    def tuyau(c):
        c.fill(rect(236,90,120,130),'#b9d59a'); 
        for x in (258,284,310): c.fill(rect(x-9,90,18,130),'#8a6a4a'); c.fill(rect(x-6.4,90,12.8,130),'#d8ecf8'); [c.line(s3([(x-6.4,y),(x+6.4,y+4)]),'#8a6a4a',1.6) for y in range(94,216,10)]; [c.circ((x*S,y*S),4.6*S,'#5a9bd6') for y in range(98,216,11)]; [c.line(s3([(x,y+4),(x,y+8)]),'#2f6fae',1.6) for y in range(98,206,11)]
    im=fenetre(im,284,150,44,'#c9dfb0',tuyau)
    def stom(c):
        c.fill(rect(0,60,120,110),'#5fa56c'); [c.line(s3([(x,60),(x+14,86),(x,112),(x+14,140)]),'#4c8f5a',1.6) for x in range(6,110,20)]
        for s_ in (-1,1): c.fill(s3(chaikin([(52+s_*2,78),(52+s_*17,86),(52+s_*20,104),(52+s_*17,122),(52+s_*2,130),(52+s_*8,117),(52+s_*9.5,104),(52+s_*8,91),(52+s_*2,78)],2)),'#a6d98a')
        c.fill(s3(chaikin([(52,84),(59.5,96),(60,104),(59.5,112),(52,124),(44.5,112),(44,104),(44.5,96),(52,84)],2)),'#1f3f34'); [goutte(c,x,y,2.6,'#8fc4ec') for x,y in ((52,100),(50,112),(66,74),(40,74))]
    im=fenetre(im,52,118,34,'#5fa56c',stom)
    im=put(im,lambda c:(c.line(s3([(156,120),(240,140)]),CR,2),c.line(s3([(120,104),(86,112)]),CR,2),[c.line(s3(np.stack([x+4*np.sin(np.linspace(0,7,30)),np.linspace(y,y-22,30)],1)),'#8fc4ec',3,.95) for x,y in ((112,52),(132,36),(180,44),(204,66))]),2,4,.3)
    return put(im,nums([(222,226,(188,218)),(340,206),(24,166),(216,30,(200,46))]),2,4,.4),(284,150,96)
def tiges():
    im=ciel('crepuscule',(180,70),66); im=terre(im,112,pas=(0,48,96))
    def l1(c):
        [folioles(c,(x,y),a,l,l*.6,3,84,'ovale',G2,.92,veins=2,crn=.14,k=6) for x,y,a,l in ((22,96,-130,16),(44,92,-70,17),(98,98,-90,12))]; tige(c,((34,112),(62,84),(98,110)),2.6,2.2,'#c0605e'); racines(c,34,112,26,n=5,w=3.4); racines(c,98,112,18,n=4,w=2.6,sd=3); [tige(c,(p,((p[0]+q[0])/2,(p[1]+q[1])/2),q),2,1.8,'#c0605e') for p,q in (((34,112),(22,98)),((34,112),(44,94)))]; fleur5(c,34,78,10,.48,'#e9e6f4','#ffffff',co='#f2c64a',cr=.3)
        P=bez(np.array([136.,140]),np.array([164.,134]),np.array([196.,142]),T); c.line(s3(P),'#d8a870',13); c.line(s3(P-[0,3]),'#f0cc98',3); [c.line(s3([p-[0,6],p+[0,6]]),'#a8784a',1.6) for p in P[4::6]]; [feuille(c,(190,136),a,l,7,'epee',*G2,veins=0) for a,l in ((-104,72),(-88,88),(-72,70))]; [c.line(s3(bez(p,p+[2,10],p+[4,22],np.linspace(0,1,9))),BL,1.8) for p in P[3::7]]; tige(c,((144,138),(146,126),(144,114)),4,1.4,'#a8cc7a')
    def l2(c):
        tige(c,((252,112),(250,84),(254,50)),5,4,T_); [pinnee(c,(252,y),-90+s_*62,34,2,12,*G2,kind='ovale',ratio=.5) for y,s_ in ((98,-1),(88,1),(70,-1),(62,1))]; [petale(c,(254+d*7,46-abs(d)*-3),-90+72*i,6,2.4,'#e2cfe8','#ffffff') for d in (-1,1) for i in range(5)]
        for x,y,r in ((228,162,17),(262,178,20),(284,150,13)): c.line(s3(bez(np.array([252.,112]),np.array([(252+x)/2,130.]),np.array([x,y-r*.7]),np.linspace(0,1,14))),BL,2.6); c.fill(s3(chaikin([(x-r*1.2,y),(x-r*.7,y-r*.8),(x+r*.5,y-r*.86),(x+r*1.2,y-r*.1),(x+r*.8,y+r*.7),(x-r*.4,y+r*.8),(x-r*1.2,y)],3)),'#d8a86a'); [c.line(s3([(x+dx*r-3,y+dy*r),(x+dx*r,y+dy*r+1.6),(x+dx*r+3,y+dy*r)]),'#9a6a3a',2) for dx,dy in ((-.6,-.1),(.1,-.45),(.6,.1),(-.05,.4))]; tige(c,((x+r*.7,y-r*.5),(x+r*.9,y-r*.9),(x+r*.8,y-r*1.2)),3,1,'#b98ad0')
        x,y=324,150; [feuille(c,(x,y+14),-90+d,38,l,'goutte',*k,veins=0) for d,l,k in ((0,24,('#c98a5a','#e0ac7c','#f8dcb8')),(0,17,('#f0dcc0','#fbf0dc','#ffffff')),(0,9,('#d8e8b0','#eef6d0','#ffffff')))]; [feuille(c,(x,120),-90+d,54,4.6,'epee',*G3,veins=0,cv=-d*.01) for d in (-22,0,22)]; c.fill(s3([(x-10,y+12),(x+10,y+12),(x+7,y+18),(x-7,y+18)]),'#e88a5a'); [c.line(s3([(x+d,y+18),(x+d*1.7,y+36)]),BL,1.8) for d in (-6,-2,2,6)]
    for f in (l1,l2): im=put(im,f,3,6,.40)
    def vr(c): c.fill(rect(76,10,6,90),'#9a6f5e'); t=np.linspace(0,1,120); c.line(s3(np.stack([124-34*t+4.5*np.sin(t*44),56-8*t+6*np.cos(t*44)],1)),'#5f9a52',3); [c.line(s3([(75,y),(83,y-4)]),'#5f9a52',3) for y in (54,47,40)]; c.line(s3([(90,45),(83,43)]),'#5f9a52',3)
    im=fenetre(im,96,50,28,'#e6cfe6',vr)
    return put(im,nums([(66,132,(66,99)),(152,170,(164,146)),(222,206,(246,186)),(344,196,(332,168)),(136,34)]),2,4,.4),(250,146,124)
def clones():
    im=ciel('aube',(180,60),62); im=terre(im,118,pas=(0,46,92)); TR='#c0605e'
    def l1(c):
        for x,k in ((26,1),(74,.8),(116,.6)): rosette(c,(x,120),26*k,8*k,'spatule',(G2,G3),(-168,-140,-112,-68,-40,-12),.1,veins=1); racines(c,x,120,28*k,n=5,w=3*k,sd=int(x))
        [c.line(s3(bez(np.array([a,118.]),np.array([(a+b)/2,98.]),np.array([b,118.]),np.linspace(0,1,20))),TR,2.6) for a,b in ((26,74),(74,116))]; tige(c,((26,120),(28,92),(26,70)),3,2.4,T_); [petale(c,(26,70),-90+72*i,9,4.4,'#edb31e','#ffd638','petale') for i in range(5)]
        P=bez(np.array([150.,164]),np.array([190.,154]),np.array([234.,166]),T); c.line(s3(P),'#c98a5a',9); c.line(s3(P-[0,2]),'#e8b888',2.4); [c.line(s3([p-[0,4.4],p+[0,4.4]]),'#8a5a3a',1.8) for p in P[3::5]]
        for j,h in ((5,74),(20,92),(35,60)): p=P[j]; q=tige(c,(p,(p[0]+3,p[1]-h*.5),(p[0]-2,p[1]-h)),6,4.6,'#a8c46a'); [c.line(s3([q[k]-[3,0],q[k]+[3,0]]),TR,2) for k in (14,22,30)]; [feuille(c,q[k],-90+s_*62,22,11,'coeur',*G3,veins=2) for k,s_ in ((30,1),(36,-1))]
    def l2(c):
        for x,y,k in ((272,152,1),(262,164,.7),(284,166,.74),(273,172,.6)): feuille(c,(x,y+10*k),-90,26*k,8*k,'goutte','#e8d4dc','#fff4f4','#d8b0c0',veins=2); tige(c,((x,y-14*k),(x+2,y-26*k),(x,y-40*k)),2.6*k,1.6,'#8cc06a')
        [feuille(c,(272,118),a,l,4,'epee',*G2,veins=0) for a,l in ((-110,46),(-90,64),(-70,46))]; [c.line(s3([(272+d,164),(272+d*1.6,184)]),BL,1.6) for d in (-5,0,5)]
        feuille(c,(318,112),-14,30,7,'ovale','#8cc06a','#b4dc84','#e8f8b8',veins=0); [c.line(s3([(320+d,113),(318+d*1.4,134)]),BL,1.6) for d in (0,5,10)]; [feuille(c,(320,110),a,12,3.6,'ovale','#6fae54','#a4d07c','#e8f8b8',veins=0) for a in (-130,-95,-60)]; grasse(c,((342,118),(347,80),(338,40)),3,(('#4c8a40','#6fae54','#bfe09a'),('#8cc060','#b4dc84','#e8f8b8')),13,4,8); 
    for f in (l1,l2): im=put(im,f,3,6,.40)
    im=put(im,lambda c:(tige(c,((150,118),(152,84),(150,62)),3,2.4,T_),fpis(c,150,58,15),rosette(c,(150,118),26,7,'pissenlit',(G3,G2),(-165,-130,-50,-15),0,k=3,veins=0)),3,6,.38)
    im=put(im,lambda c:[(c.line(s3([(x,y),(x+2,y-11)]),'#ffffff',1.4),[c.line(s3([(x+2,y-11),(x+2+8*math.cos(r_(a)),y-11+8*math.sin(r_(a)))]),'#ffffff',1.2) for a in (-160,-130,-100,-70,-40,-15)],feuille(c,(x,y-1),96,7,2,'ovale','#8a6a4a','#b08a62','#b08a62',veins=0)) for x,y in ((184,52),(212,38),(236,60),(206,72))],2,4,.3)
    return put(im,nums([(50,82,(50,107)),(190,198,(192,164)),(252,196,(268,176)),(316,154,(320,124)),(248,30,(224,36))]),2,4,.4),(196,132,124)
def bouger():
    im=deuxciels('ete','nuit',196); im=put(im,lambda c:c.circ((250*S,44*S),24*S,'#e8f0c4'),3,8,.3); im=put(im,lambda c:soleilp(c,42,42,17),3,7,.3); im=put(im,lambda c:c.fill(s3(bosse(214,4,3)),'#4f8a72'),3,8,.34); im=put(im,lambda c:(c.fill(rect(300,66,70,190),'#7d4458'),[c.fill(rect(302+k*24+(12 if r%2 else 0)-12,68+r*13,22,11),mix('#8d5468','#ffffff',.06*((k+r)%3))) for r in range(14) for k in range(4)]),4,8,.4)
    def l1(c): q=tige(c,((112,216),(116,160),(74,104)),7,5,T_); [feuille(c,q[j],di(q,j)+s_*58,30,10,'ovale',*G2,veins=2) for j,s_ in ((8,-1),(12,1),(20,-1),(24,1),(32,-1),(34,1))]; [petale(c,(72,102),-136+d,15,5,'#e8a02a','#ffd24e','petale') for d in (-60,-36,-12,12,36,60)]
    def l0(c): c.fill(rect(159,60,6,160),'#9a6f5e'); c.fill(rect(163,60,2,160),'#7a5248')
    def l2(c):
        t=np.linspace(0,1,160); x=162+11*np.sin(t*24); y=214-t*146; [c.line(s3(np.stack([x[i:i+9],y[i:i+9]],1)),T_,4.4) for i in range(0,152,4) if math.cos(t[i+4]*24)>-.25]; [feuille(c,(x[i],y[i]),a,22,10,'fleche',*G3,veins=1) for i,a in ((20,200),(46,-20),(74,196),(100,-24),(128,204))]; entonnoir(c,172,62,13,'#e8a4c4','#fbdcea')
    def l3(c):
        tige(c,((228,216),(228,196),(226,178)),2.6,2,T_); tige(c,((262,216),(262,196),(264,178)),2.6,2,T_)
        folioles(c,(226,178),-90,20,11,3,112,'petale',G2,veins=0); [feuille(c,(264,178),a,20,5,'petale',*G5,veins=0) for a in (62,118,-90+180)]
    def l4(c):
        q=tige(c,((330,240),(322,150),(334,70)),4,2.4,'#c05a52'); 
        for j,s_ in ((12,-1),(20,1),(28,-1)):
            p=q[j]; [ (c.line(s3([p,p+[s_*7,-2],p+[s_*13,d]]),'#c05a52',1.8),c.circ(((p[0]+s_*13)*S,(p[1]+d)*S),2.6*S,'#e8b89a')) for d in (-8,0,7)]
        [feuille(c,q[j]+[s_*6,0],-90+s_*70,24,15,'trois',*(('#a8283a','#cf4448','#f6b8a0') if j%2 else ('#c05a34','#de7e48','#ffd8a8')),veins=0) for j,s_ in ((8,1),(16,-1),(25,1),(35,-1))]
    for f in (l0,l1,l2,l3,l4): im=put(im,f,3,6,.40)
    return put(im,nums([(84,72,(74,90)),(186,104,(170,112)),(246,150),(292,190,(314,152))]),2,4,.4),(160,120,150)
def couleurs():
    im=ciel('crepuscule',(180,126),104)
    def cel(col,pts,n=16,r=5):
        def f(c,cx=0,cy=0):
            for i in range(-3,4):
                for j in range(-3,4): x=cx+i*30+(15 if j%2 else 0); y=cy+j*26; t=np.radians(np.arange(0,360,60)+30); c.fill(s3(np.stack([x+16.4*np.cos(t),y+16.4*np.sin(t)],1)),col if (i+j)%2 else mix(col,'#ffffff',.10)); c.line(s3(np.stack([x+16.4*np.cos(t),y+16.4*np.sin(t)],1)),mix(col,'#ffffff',.45),2,1,True); [c.circ(((x+8.4*math.cos(k*1.3+i))*S,(y+8.4*math.sin(k*1.3+i))*S),2.7*S,p) for k,p in enumerate(pts)]
        return f
    A=((54,66,40,'#cfe6bc',cel('#dcefc8',('#3f8a50','#4c9a5a','#3f8a50','#5aa868','#4c9a5a')),lambda c:feuille(c,(24,132),-40,54,18,'ovale',*G2,veins=4)),(148,66,40,'#fbe6a8',cel('#fff0c0',('#f0b020','#f8c840','#ee9420','#f8c840')),lambda c:capj_(c,148,122)),(242,66,40,'#e8c8ec',cel('#c49ae0',()),lambda c:None))
    for x,y,r,ca,f,_ in A: im=fenetre(im,x,y,r,ca,lambda c,f=f,x=x,y=y:f(c,x,y))
    def air(c): c.fill(rect(290,20,80,90),'#f6f4fb'); [c.circ(((296+i*12+(6 if j%2 else 0))*S,(30+j*11)*S),4.6*S,'#ffffff') or c.circ(((296+i*12+(6 if j%2 else 0))*S,(30+j*11)*S),4.6*S,'#cfd4ea',1,1.6) for i in range(7) for j in range(8)]
    im=fenetre(im,322,66,28,'#f6f4fb',air)
    def l1(c):
        [feuille(c,(30+i*18,146),-90+(i-1)*22,34,10,'ovale',*G2,veins=3) for i in range(3)]; fpis(c,148,132,20)
        for i,(ca,cb) in enumerate((('#d8406a','#f28aa8'),('#9a5ac8','#c49ae8'),('#4a78d0','#8cb0f4'))): fleur5(c,212+i*30,134,14,.46,ca,cb,co='#fff0a0',cr=.24)
        [petale(c,(322,130),72*i-90,17,8,'#e9e6f4','#ffffff','petale') for i in range(5)]; c.circ((322*S,130*S),4*S,'#f2c64a')
    im=put(im,l1,3,6,.4)
    im=put(im,lambda c:c.fill(s3(chaikin([(60,176),(300,176),(300,176),(312,188),(312,232),(300,244),(300,244),(60,244),(60,244),(48,232),(48,188),(60,176)],2)),CR),4,8,.42)
    def l2(c): c.fill(rect(60,184,116,52),'#f4e2b0'); c.fill(rect(184,184,116,52),'#5a4a9a'); [petale(c,(118,211),60*i,24,9,'#eeb42a','#ffd656','petale') for i in range(6)]; c.circ((118*S,211*S),6*S,'#e0a020'); [petale(c,(242,211),60*i,24,9,'#d8d0ff','#f6f2ff','petale') for i in range(6)]; [petale(c,(242,211),60*i,14,7,'#3a2a7a','#4a3a8a','petale') for i in range(6)]; c.circ((242*S,211*S),6*S,'#1f1448'); abeille(c,282,200,.8,-1)
    im=put(im,l2,2,4,.3)
    return put(im,nums([(18,30),(112,30),(206,30),(346,34),(180,166)]),2,4,.4),(148,84,104)
def capj_(c,x,y): fpis(c,x,y,18)
def horloges():
    im=fond(['#4a5aa0','#8a7ab8','#e0a8b8','#f6d0a8']); 
    H_=((4,'#eeb42a'),(6,'#e8c040'),(8,'#f4f2fa'),(11,'#ffffff'),(17,'#d8589a'),(20,'#f6d850'))
    def d1(c): c.circ((180*S,126*S),116*S,'#fff0d8')
    def d2(c):
        for i in range(24): a=i*15-90; k=max(0,math.sin((i-6)*math.pi/12)); c.fill(s3([(180,126)]+[(180+108*math.cos(r_(a+t)),126+108*math.sin(r_(a+t))) for t in np.linspace(-7.5,7.5,6)]),mix(mix('#3a3f7a','#f2b48a',min(1,max(0,math.sin((i-5)*math.pi/14))) if 5<=i<=19 else 0),'#fbe6a0',k*.9))
    def d3(c): c.circ((180*S,126*S),58*S,'#fff0d8'); [c.line(s3([(180+100*math.cos(r_(i*15-90)),126+100*math.sin(r_(i*15-90))),(180+108*math.cos(r_(i*15-90)),126+108*math.sin(r_(i*15-90)))]),CR,3 if i%6==0 else 1.4) for i in range(24)]; [txt(c,180+44*math.cos(r_(h*15-90)),131+44*math.sin(r_(h*15-90)),t,13) for h,t in ((0,'0 h'),(6,'6 h'),(12,'12 h'),(18,'18 h'))]
    for f in (d1,d2,d3): im=put(im,f,4,8,.38)
    def fl(c):
        P=lambda h:(180+82*math.cos(r_(h*15-90)),126+82*math.sin(r_(h*15-90)))
        x,y=P(4.5); [petale(c,(x,y),30*i,18,3.4,'#3f8a5c','#6db07c','lance') for i in range(8)]; soleil(c,x,y,15,((13,1,.12,'#eeb42a','#ffd656'),(9,.62,.12,'#f8cc44','#ffe88c')))
        x,y=P(7.5); fpis(c,x,y,16); x,y=P(11); etoile6(c,x,y,18); x,y=P(17); fleur5(c,x,y,17,.50,'#d0458c','#f08ac0',co='#ffe070',cr=.2); x,y=P(20.5); [feuille(c,np.array([x,y])+unit(r_(45+90*i))*17,225+90*i,17,10,'coeur','#f6cf3e','#ffe97c','#e8b830',veins=0) for i in range(4)]
        tige(c,((180,150),(176,130),(180,112)),3,2.4,T_); [feuille(c,(180,140),-90+s_*54,24,9,'ovale',*G2,veins=2) for s_ in (-1,1)]; c.circ((180*S,108*S),7*S,'#f0c56b')
    im=put(im,fl,3,6,.42)
    P=lambda h,r:(180+r*math.cos(r_(h*15-90)),126+r*math.sin(r_(h*15-90)))
    return put(im,nums([P(4.5,126-14)[:0] or (300,60),(302,136),(250,232),(56,118),(66,50)]) if 0 else nums([(302,98,P(4.5,96)),(290,196,P(7.5,98)),(196,238,P(11,100)) if 0 else (236,232,P(11,98)),(60,146,P(17,98)),(84,48,P(20.5,96))]),2,4,.4),(180,126,190)
def ancetres():
    im=ciel('ete',(180,120),96); im=put(im,lambda c:c.fill(s3(bosse(226,4,3)),'#8fb09a'),3,8,.3); C1=('#4a9482','#79b8a2','#e6f6e6')
    def sauv(c): tige(c,((180,196),(178,160),(180,104)),9,5,'#a8bf8a'); [feuille(c,(180,y),-90+s_*a,l,l*.44,'ovale',*C1,crn=.12,k=5,veins=3) for y,a,l in ((190,76,44),(170,62,42),(150,48,34)) for s_ in (-1,1)]; [croix(c,180+x,98+y,8.6,'#f0d04a','#fff0a0','#c9b23a',x*3) for x,y in ((0,-10),(-13,0),(13,0),(-6,10),(8,10),(0,2))]
    im=put(im,sauv,3,7,.40)
    def pomme(c): [c.circ(((60+dx)*S,(66+dy)*S),r*S,k) for dx,dy,r,k in ((0,0,30,'#5fa56c'),(0,-1,27,'#8cc47e'),(2,-2,22,'#b4dc98'))]; [c.line(s3(bez(np.array([60.,92]),np.array([60+d*.7,74.]),np.array([60+d,48+abs(d)*.6]),np.linspace(0,1,14))),'#eef8d8',1.8) for d in (-22,-11,0,11,22)]; feuille(c,(38,92),-120,46,18,'ovale',*G2,crn=.08,k=6,veins=3); feuille(c,(82,92),-60,46,18,'ovale',*G2,crn=.08,k=6,veins=3)
    def brux(c): tige(c,((60,222),(58,190),(60,158)),11,8,'#a8c48a'); [boule(c,60+s_*8,214-i*9,6.4,'#8cc47e' if i%2 else '#6fae6c','#eef8d8') for i in range(6) for s_ in (-1,1)]; [feuille(c,(60,162),-90+a,24,10,'ovale',*G2,crn=.08,k=5,veins=2) for a in (-66,-30,30,66)]
    def rave(c): c.circ((300*S,72*S),24*S,'#b98ac8'); c.circ((298*S,70*S),20*S,'#d2aede'); [tige(c,((300+d,56),(300+d*1.8,40),(300+d*2.6,30)),3,2.4,'#c8a0d4') for d in (-12,0,12)]; [feuille(c,(300+d*2.6,32),-90+d*2.4,22,9,'ovale',*G2,veins=2) for d in (-12,0,12)]; tige(c,((300,94),(300,102),(301,110)),6,1.4,'#e8dcc0')
    def fleurc(c): [feuille(c,(300,214),-90+a,48,16,'ovale',*G2,crn=.06,k=6,veins=3) for a in (-86,-52,52,86,-24,24)]; [c.circ(((300+dx)*S,(190+dy)*S),r*S,k) for dx,dy,r,k in ((-14,4,12,'#efe6cc'),(14,4,12,'#efe6cc'),(0,8,13,'#f4ecd6'),(-8,-7,12,'#f8f2e0'),(8,-7,12,'#f8f2e0'),(0,-2,12,'#fffaf0'))]; [c.circ(((300+17*math.sqrt(i/24)*math.cos(i*2.4))*S,(188+13*math.sqrt(i/24)*math.sin(i*2.4))*S),2.2*S,'#ffffff' if i%2 else '#e6dcbc') for i in range(24)]
    def kale(c): [feuille(c,(180,60),-90+a,40,13,'ovale','#3a6a5a','#5a8c74','#cfe4c8',crn=.36,k=10,veins=3) for a in (-70,-40,-14,14,40,70)]
    for f in (pomme,brux,rave,fleurc): im=put(im,f,3,7,.40)
    im=put(im,lambda c:[fleche(c,P,'#f0c56b',5) for P in (((146,128),(120,112),(104,92)),((146,176),(120,186),(92,192)),((214,128),(236,112),(260,92)),((214,176),(236,182),(252,192)))],3,5,.36)
    return put(im,nums([(180,222),(24,30),(24,158),(340,32),(342,158)]),2,4,.4),(60,66,92)
def ailleurs():
    im=ciel('aube',(180,70),70); im=put(im,onde(150,4,'#6f9fb0','#d8eef0'),4,8,.32); im=put(im,lambda c:c.fill(s3([(150,262),(166,176),(200,160),(372,156),(372,262)])),4,8,.38) if 0 else put(im,lambda c:c.fill(s3(chaikin([(140,262),(158,196),(190,168),(260,160),(372,158),(372,262),(140,262)],2)),'#8fae7a'),4,8,.38); im=put(im,onde(196,4,'#4f86a0','#bfe0e8',1) if 0 else (lambda c:None),1,2,.1)
    def navire(c):
        c.fill(s3([(16,140),(128,140),(116,168),(30,168)]),'#7a4a5a'); c.fill(s3([(16,140),(128,140),(126,146),(18,146)]),'#d8a07a'); [c.fill(rect(x,58,3.4,84),'#6a4a3a') for x in (50,92)]
        for x,y,w,h in ((36,64,32,30),(34,100,36,32),(78,60,30,30),(76,96,36,34)): c.fill(s3(chaikin([(x,y),(x+w,y),(x+w+7,y+h*.5),(x+w,y+h),(x,y+h),(x+5,y+h*.5),(x,y)],2)),'#fbe9d0')
        [c.fill(rect(x,126,13,13),k) for x,k in ((24,'#b98a5a'),(106,'#a87a4a'))]; [feuille(c,(30+d,126),-90+d*8,12,3.6,'ovale',*G2,veins=0) for d in (-2,1,3)]
    def mouton(c): [c.circ(((226+dx)*S,(176+dy)*S),r*S,k) for dx,dy,r,k in ((-14,2,11,'#f0e8dc'),(-4,-6,13,'#fbf6ec'),(10,-5,12,'#f4ecdf'),(16,3,10,'#efe6d8'),(0,5,13,'#fffaf0'))]; [c.fill(rect(x,186,3.6,14),'#4a3446') for x in (212,220,232,240)]; c.fill(s3(chaikin([(200,164),(212,162),(212,176),(202,180),(197,172),(200,164)],2)),'#4a3446'); c.circ((204*S,169*S),1.3*S,'#ffffff'); [soleil(c,226+x,172+y,5,((8,1,.2,'#eeb42a','#ffd656'),)) for x,y in ((-6,-4),(10,2),(2,8))]
    def voie(c): c.fill(rect(150,226,216,4),'#6a5a6a'); c.fill(rect(146,240,220,4.6),'#5a4a5a'); [c.fill(s3([(x,222),(x+7,222),(x+4,250),(x-5,250)]),'#8a5a4a') for x in range(156,366,20)]; [(tige(c,((x,236),(x+2,222),(x,206)),2.4,1.8,T_),soleil(c,x,204,8,((10,1,.16,'#eeb42a','#ffd656'),),(.3,'#d98a1e','#ffcf4a')),feuille(c,(x,224),-40,13,3,'lance',*G3,veins=0)) for x in (184,206,262)]
    def jard(c):
        q=tige(c,((338,206),(330,150),(300,112)),5,3.6,'#9a8478'); q2=tige(c,((338,206),(344,150),(338,104)),5,3.6,'#9a8478'); [feuille(c,g[j],di(g,j)+s_*56,28,5,'lance',*G4,veins=0) for g in (q,q2) for j in (12,22,32) for s_ in (-1,1)]
        for (x,y),a in (((300,112),-138),((338,104),-98)):
            for i in range(44): t=i/44; e=np.array([x,y])+unit(r_(a))*46*t+unit(r_(a+90))*math.sin(i*4.1)*8*(1-t*.8); [petale(c,e,45+90*m,4.4,2,('#7a4fa8','#8c5cb8','#6a429a')[i%3],'#b890dc','petale') for m in range(4)]
        [ (c.fill(s3([(x,168),(x+5,160),(x+10,168),(x+10,212),(x,212)]),'#fbe9d0')) for x in range(276,366,16)]; [c.fill(rect(272,y,96,4),'#f0d8b8') for y in (178,198)]
    im=put(im,navire,4,8,.42); im=put(im,onde(166,4,'#4f86a0','#d8eef0',.7) if 0 else (lambda c:c.fill(s3(np.vstack([np.stack([np.linspace(-10,176,90),164-4*np.abs(np.sin(np.linspace(-10,176,90)/14))],1),[(150,262),(-20,262)]])),'#4f86a0')),4,8,.36)
    for f in (mouton,jard,voie): im=put(im,f,3,6,.40)
    im=put(im,lambda c:ailes_(c,274,76),2,5,.36)
    return put(im,nums([(22,84),(196,146),(258,96,(290,112)),(166,206)]),2,4,.4),(74,108,120)
def ailes_(c,x,y):
    from plantes9 import ailes; ailes(c,x,y,.62,'#d9772f','#f0a04c',24)
def sol():
    im=ciel('ete',(180,60),62); X=[0,72,144,216,288,362]; K=(('#6a4a3a','#54382e'),('#e0d0ac','#c8b48a'),('#b0785a','#94604a'),('#8a8088','#6f6670'),('#5a6a78','#465666'))
    def terres(c):
        for i,(a,b_) in enumerate(K): c.fill(rect(X[i]-1,140,73,120),a); c.fill(rect(X[i]-1,196,73,60),b_); rg=R0(i); [c.circ((rg.uniform(X[i]+6,X[i]+66)*S,rg.uniform(150,246)*S),rg.uniform(1.4,3.4)*S,mix(a,'#ffffff' if rg.random()>.4 else '#1a1020',.22)) for _ in range(20)]
        [c.fill(s3(chaikin([(x-8,y),(x-3,y-6),(x+7,y-4),(x+9,y+3),(x,y+7),(x-8,y)],2)),'#f6ecd4') for x,y in ((92,176),(120,192),(100,216),(128,226))]; [c.line(s3([(220,y),(284,y)]),'#a49aa2',2.2) for y in (150,156,163,171,180)]; [goutte(c,x,y,3.6) for x,y in ((302,172),(322,164),(340,178),(310,206),(334,214),(352,200))]
    im=put(im,terres,4,8,.40); im=put(im,lambda c:[c.fill(rect(x-1,134,2.6,130),CR) for x in X[1:-1]],2,4,.3)
    def pl(c):
        q=tige(c,((36,142),(34,100),(36,60)),4.4,3,T_); [feuille(c,q[j],-90+s_*68,l,l*.44,'ovale',*G2,crn=.16,k=7,veins=2) for j,l in ((5,30),(14,27),(23,22),(32,16)) for s_ in (-1,1)]
        tige(c,((108,142),(106,110),(108,72)),3,2.4,T_); [petale(c,(108,68),a,17,9,'#dc3a32','#f0594a','petale') for a in (0,90,180,270)]; c.circ((108*S,68*S),4.6*S,'#2a1420'); rosette(c,(108,142),28,7,'senecon',(G3,G2),(-160,-125,-55,-20),0,k=3,veins=0)
        [tige(c,((180,142),(180+d*.6,110),(180+d,74+abs(d)*.6)),2.2,1.4,'#b8545a') for d in (-18,0,18)]; [boule(c,180+d*(.6+.4*t),74+abs(d)*.6+30*(1-t)+((i%2)*4-2),2.6,'#c8424a' if i%2 else '#e87868') for d in (-18,0,18) for i,t in enumerate(np.linspace(0,1,8))]; [feuille(c,(180,140),a,24,8,'oreille',*G3,veins=0) for a in (-158,-128,-52,-22)]
        [feuille(c,(252,144),a,32,13,'ovale',*(G2 if n%2 else G3),veins=2) for n,a in enumerate((-172,-8,-148,-32))]; [epig(c,tige(c,((252,142),(252+d*.6,110),(252+d,80+abs(d)*.5)),2.4,2,'#a9b478'),16,('#8a8a4a','#b0a862','#6f8a52'),2,16) for d in (-16,0,16)]
        for d in (-14,2,18): q=tige(c,((324+d*.8,142),(324+d,100),(324+d*1.1,58+abs(d-2)*.8)),4,2.4,'#5f9a7c'); [(c.line(s3([q[j]-[2.6,0],q[j]+[2.6,0]]),'#2a3a34',2.4),[c.line(s3([q[j],q[j]+unit(r_(-90+s_*46))*(14-j*.25)]),'#6fab88',1.6) for s_ in (-1,1)]) for j in (6,13,20,27,34)]
    im=put(im,pl,3,6,.42)
    return put(im,nums([(36,232),(108,232),(180,232),(252,232),(324,236)],10),2,4,.4),(108,104,110)
def generations():
    im=ciel('nuit',(180,126),108)
    def grande(c):
        p=(84,238); 
        for a,L in ((-104,150),(-76,120),(-134,112)):
            q=bez(np.array(p,float),np.array(p)+unit(r_(a))*L*.55,np.array(p)+unit(r_(a+(-14 if a<-90 else 14)))*L,T); c.line(s3(q),'#5a3a34',3)
            for j in range(5,39,2): l=(26-abs(j-13)*.75)*(L/150); [feuille(c,q[j],di(q,j)+s_*72,max(4,l),max(1.6,l*.22),'lance',*(G2 if j%4 else G3),veins=0) for s_ in (-1,1)]
    im=put(im,grande,4,8,.42)
    def dessous(c): c.fill(rect(120,0,120,100),'#a8d8a0'); feuille(c,(128,58),-20,96,34,'lance','#5fa56c','#74b87e','#cfeeb8',veins=5,lw=2.4); [ (c.circ((x*S,y*S),6*S,'#8a5230'),[c.circ(((x+3.4*math.cos(t))*S,(y+3.4*math.sin(t))*S),1.5*S,'#c98a5a') for t in np.linspace(0,5.4,6)]) for x,y in ((150,40),(168,32),(188,26),(156,62),(174,54),(194,46))]
    im=fenetre(im,172,44,34,'#a8d8a0',dessous)
    im=put(im,lambda c:[boule(c,x,y,r,'#a8683a','#ffe0b8') for x,y,r in ((232,28,3.4),(248,40,3),(264,34,3.4),(256,54,2.8),(278,52,3.2),(290,68,3),(272,70,2.6))],2,4,.4)
    def proth(c): c.fill(rect(250,90,110,100),'#8a5a60'); feuille(c,(306,106),90,60,36,'coeur','#6cae58','#8ecb72','#cfeea8',veins=0); [c.line(s3([(306+d,152),(306+d*1.8,176)]),BL,1.6) for d in (-9,-4,0,4,9)]; [boule(c,306+d,150,3.4,'#e88a6a','#ffe8d8') for d in (-13,0,13)]; [boule(c,306+d,122,3.8,'#f2c64a','#fff8d8') for d in (-6,6)]
    im=fenetre(im,306,132,40,'#c9a08a',proth)
    def jeune(c): c.fill(s3(bosse(232,3,5)),'#5a3a4a')
    im=put(im,jeune,3,7,.34)
    def l5(c): feuille(c,(208,238),-150,26,16,'coeur','#6cae58','#8ecb72','#cfeea8',veins=0); q=tige(c,((206,232),(212,200),(200,176)),3,2,'#8fae52'); vrille(c,(201,178),-110,40,1,'#8fae52',3.4); [feuille(c,q[j],di(q,j)+s_*68,12,3.4,'ovale',*G3,veins=0) for j in (14,21,28) for s_ in (-1,1)]
    im=put(im,l5,3,6,.4)
    im=put(im,lambda c:[fleche(c,P,'#f0c56b',4.6) for P in (((122,80),(130,66),(138,56)),((210,30),(216,26),(224,26)),((296,76),(302,82),(304,88)),((276,176),(256,200),(234,210)),((186,222),(150,236),(120,226)))],3,5,.36)
    return put(im,nums([(28,150),(134,18),(300,40),(346,176),(238,184)]),2,4,.4),(306,132,92)
def soi():
    im=ciel('hiver',(180,126),104)
    def f1(c): [ (tige(c,((x,118),(x+2,92),(x,72)),3,2.4,T_),[petale(c,(x,66),-90+72*i+d,15,5,'#e6e8f6','#ffffff','petale') for i in range(5) for d in (-12,12)]) for x in (38,82)]; [(c.line(s3([(38,66),(38+9*math.cos(t),66+9*math.sin(t))]),'#c9a84a',1.4),c.circ(((38+10*math.cos(t))*S,(66+10*math.sin(t))*S),2.2*S,'#f0b52e')) for t in np.linspace(0,5.6,7)]; [c.line(s3([(82,66),(82+11*math.cos(t),66+11*math.sin(t))]),'#8fae52',2.4) for t in (-2.6,-2.1,-1.57,-1.0,-.5)]
    def f2(c):
        for x,m in ((155,0),(206,1)): tige(c,((x,120),(x,96),(x,80)),3,2.4,T_); [petale(c,(x,80),-90+d,24,8,'#c77ab8','#e8aedc','petale') for d in (-64,-32,0,32,64)]; ([ (c.line(s3([(x,78),(x+d,50)]),CR,1.8),c.circ(((x+d)*S,50*S),3.2*S,'#f0b52e')) for d in (-9,-3,3,9)] if not m else (c.line(s3([(x,80),(x,44)]),'#8fd08a',3),[c.line(s3([(x,46),(x+d,38)]),'#8fd08a',2.4) for d in (-6,0,6)]))
    def f3(c):
        c.fill(s3(chaikin([(306,34),(320,30),(334,34),(328,60),(334,100),(320,126),(306,100),(312,60),(306,34)],2)),'#8cc47e'); c.fill(s3(chaikin([(314,84),(326,84),(329,100),(320,116),(311,100),(314,84)],2)),'#dff0c0'); [c.circ((x*S,y*S),3*S,'#ffffff') for x,y in ((320,94),(317,103),(323,103))]
        boule(c,312,28,5,'#d8483a'); boule(c,328,27,5,'#f0b52e'); c.line(s3([(312,30),(314,44),(313,50)]),'#d8483a',2.4); [c.line(s3([(309+k,53-k),(317-k*1,57)]) if 0 else s3([(309,50),(317,58)]) if k==0 else s3([(317,50),(309,58)]),'#a31f45',2.4) for k in (0,1)]; c.line(s3([(328,30),(326,60),(323,92)]),'#f0b52e',2.4)
    def f4(c):
        for x,long in ((56,1),(124,0)):
            c.fill(s3([(x-7,232),(x+7,232),(x+9,176),(x-9,176)]),'#f4e8b0'); [petale(c,(x,176),-90+d,26,9,'#f0d060','#fbe89a','petale') for d in (-72,-40,40,72)]; boule(c,x,226,5,'#8cc47e'); h=182 if long else 206; c.line(s3([(x,226),(x,h)]),'#5f9a52',2.4); boule(c,x,h,3.6,'#a8d87a'); y=204 if long else 182; [petale(c,(x+d,y+4),-90,9,2.6,'#e8902a','#f8b84a') for d in (-5,5)]
    def f5(c): q=tige(c,((250,240),(238,214),(222,204)),2.4,2,T_); feuille(c,(222,204),130,18,6,'goutte',*G3,veins=0); fviol(c,296,186,22) ; tige(c,((250,240),(284,226),(292,206)),2.4,2,T_); [feuille(c,(250,240),a,34,18,'coeur',*G2,veins=2) for a in (-110,-70)]
    for x,y,w,h,f in ((60,72,104,112,f1),(180,72,104,112,f2),(312,76,84,116,f3) if 0 else (300,72,104,112,None),(90,196,160,96,f4),(260,196,160,96,f5)):
        im=put(im,lambda c:c.fill(s3(chaikin([(x-w/2,y-h/2+8),(x-w/2,y-h/2),(x-w/2+8,y-h/2),(x+w/2-8,y-h/2),(x+w/2,y-h/2),(x+w/2,y-h/2+8),(x+w/2,y+h/2-8),(x+w/2,y+h/2),(x+w/2-8,y+h/2),(x-w/2+8,y+h/2),(x-w/2,y+h/2),(x-w/2,y+h/2-8),(x-w/2,y-h/2+8)],2)),'#eef0fb'),4,8,.36)
        im=put(im,f if f else (lambda c:(c.c.save(),c.c.translate(-20*S,-4*S),f3(c),c.c.restore())),3,6,.38)
    return put(im,nums([(20,28),(140,28),(260,28),(22,162),(192,162)]),2,4,.4),(90,196,90)
RECETTES=planches2.RECETTES; RECETTES.clear(); RECETTES.update({'racines':racinesp,'boire':boire,'tiges':tiges,'clones':clones,'bouger':bouger,'couleurs':couleurs,'horloges':horloges,'ancetres':ancetres,'ailleurs':ailleurs,'sol':sol,'generations':generations,'soi':soi})
import planches; planches.RECETTES=RECETTES
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p: print(p.map(rendre_p,sys.argv[1:] or list(RECETTES),chunksize=1))
