"""Une recette par plante : decor, ambiance, calques. Usage : python3 atelier/plantes.py [id ...]"""
from theatre import *
import theatre as th
R0=lambda s: np.random.default_rng(s)
_h=th.half
def half(kind,L,R,crn=0,k=7):
    if kind=='epee': t=np.linspace(0,1,60); w=np.minimum(1,(t+.02)**.12)*(1-t)**.42; return np.stack([t*L,R*w],1)
    return _h(kind,L,R,crn,k)
th.half=half
V1,V2,VR='#2f7468','#43917c','#a9d8b8'
def fviol(c,x,y,r,rot=0):
    for a,l,w,ca,cb in ((-128,1,.42,'#54338f','#6b47ad'),(-52,1,.42,'#5d3a99','#7650b4'),(168,.95,.40,'#6541a6','#7f5ac0'),(12,.95,.40,'#6541a6','#7f5ac0'),(90,1.12,.60,'#7650b8','#8f6bd0')): petale(c,(x,y),a+rot,r*l,r*w,ca,cb,'petale')
    c.circ((x*S,(y+r*.12)*S),r*.23*S,'#fbf2ff')
    for d in (-24,-12,0,12,24): e=unit(math.radians(90+rot+d)); c.line(s3([(x+e[0]*r*.2,y+e[1]*r*.2),(x+e[0]*r*.66,y+e[1]*r*.66)]),'#3b2070',1.7,.8)
    c.circ((x*S,(y+r*.02)*S),r*.11*S,'#f5a93c')
def violette():
    b=(180,514); L=dict(kind='coeur',ca=V1,cb=V2,rib=VR,crn=.07,k=9,veins=3,pet=b,pc='#5a9a7a')
    def l1(c):
        for x,y,a,l,r in ((112,418,-140,60,37),(248,418,-40,60,37),(90,474,-178,56,36),(270,474,-2,56,36),(180,400,-90,56,36)): feuille(c,(x,y),a,l,r,**{**L,'ca':'#275f5d','cb':'#33776c'})
    def l2(c):
        for x,y,a,l,r in ((146,452,-122,62,41),(216,450,-58,62,41),(122,494,-172,48,32),(238,494,-8,48,32),(181,474,-92,60,41)): feuille(c,(x,y),a,l,r,**L)
    F=((110,262,34,-12),(196,192,38,6),(262,282,33,14),(168,330,30,-4))
    def l3(c):
        for x,y,r,ro in F: d=(x-180)*.35; tige(c,(b,(180+d*.4,420),(x-d*.5,y-r*2.6),(x,y-r*.1)),3.2,2,'#6a9a6e')
        tige(c,(b,(230,430),(238,380),(236,372)),2.6,1.8,'#6a9a6e'); petale(c,(236,372),100,22,8,'#6541a6','#8f6bd0')
    def l4(c): [fviol(c,*f) for f in F]
    return 'ville','crepuscule',[l1,l2,l3,l4]
def fpaq(c,x,y,r,s=0):
    for n,l,ca,cb,o in ((20,1.10,'#e58fae','#f0b0c6',0),(20,1,'#f6e9ef','#fffdf8',0),(16,.80,'#fbf3f4','#ffffff',.1)):
        for i in range(n): a=360*i/n+o*57+s; e=unit(math.radians(a)); petale(c,(x+e[0]*r*.2,y+e[1]*r*.2),a,r*l*.82,r*.105,ca,cb,'spatule')
    c.circ((x*S,y*S),r*.33*S,'#e9a52c'); rg=R0(int(x)); 
    for i in range(46): q=math.sqrt(i/46)*r*.29; a=i*2.4; boule(c,x+q*math.cos(a),y+q*math.sin(a),r*.042,'#ffd257')
def paquerette():
    b=(180,512)
    def l1(c):
        [feuille(c,b,a,l,17,'spatule','#255c57','#316f66',VR,crn=.10,k=6,veins=1) for a,l in ((-166,92),(-140,98),(-112,92),(-68,92),(-40,98),(-14,92))]; [feuille(c,b,a,l,18,'spatule','#38867a','#4fa088','#c4ecc8',crn=.10,k=6,veins=1) for a,l in ((-177,78),(-153,84),(-126,84),(-90,78),(-54,84),(-27,84),(-3,78))]
    F=((112,268,38),(186,196,45),(256,276,38),(148,366,27))
    def l2(c):
        for x,y,r in F: tige(c,(b,(180+(x-180)*.25,y+(512-y)*.45),(x,y)),4.2,3,'#7fae78')
        tige(c,(b,(224,440),(236,378)),3.6,2.6,'#7fae78'); [petale(c,(236,384),a,26,6,'#eba9c0','#fbe3ea','goutte') for a in (-118,-104,-90,-76,-62)]; feuille(c,(236,388),-90,13,9,'ovale','#4f8a62','#5f9a6e',veins=0)
    def l3(c): [fpaq(c,x,y,r,x) for x,y,r in F]
    return 'colline','aube',[l1,l2,l3]
def fmour(c,x,y,r,o=0):
    for i in range(5): petale(c,(x,y),o+36+72*i,r*.98,r*.19,'#4f8a5c','#69a672','ovale')
    for i in range(5):
        for d in (-10,10): petale(c,(x,y),o+72*i+d,r*.95,r*.15,'#eef0fb','#ffffff','spatule')
    c.circ((x*S,y*S),r*.17*S,'#dfe9a0'); [boule(c,x+math.cos(math.radians(o+72*i))*r*.34,y+math.sin(math.radians(o+72*i))*r*.34,r*.07,'#8a3f63') for i in range(5)]
def mouron():
    b=(180,516); G=((58,356,-30),(108,250,-14),(182,186,4),(256,246,16),(306,352,30)); D={}
    def l1(c):
        for x,y,k in G:
            q=tige(c,(b,(180+(x-180)*.35+k,430),(x-(x-180)*.1,y+60),(x,y)),3.8,2.4,'#7d9a5e'); D[x]=q
        for x in D:
            q=D[x]
            for j in (10,19,28):
                p=q[j]; d=q[j+1]-q[j-1]; a=math.degrees(math.atan2(d[1],d[0])); l=42-j*.45
                for s_ in (-1,1): feuille(c,p,a+s_*62,l,l*.40,'goutte','#3a7f62','#55a07a','#b8e0b0',veins=2)
        q=D[182]
        for j in range(12,37): p=q[j]; c.line(s3([p,p+np.array([7.5,-3])]),'#ffffff',1.5,.9)
    def l2(c): [fmour(c,x,y-4,r,x) for (x,y,_),r in zip(G,(25,29,33,29,25))]; fmour(c,148,356,21,10); fmour(c,222,340,21,40)
    return 'ville','hiver',[l1,l2]
def fpis(c,x,y,r):
    for n,l,ca,cb in ((30,1,'#e9a322','#f6bd3a'),(26,.80,'#f3b52e','#ffcf4c'),(20,.58,'#f9c43e','#ffdc6e'),(12,.34,'#ffcf4c','#ffe68e')):
        for i in range(n): a=360*i/n+l*50; petale(c,(x,y),a,r*l,r*.085,ca,cb,'spatule')
def aigrette(c,x,y,r):
    rg=R0(3); c.circ((x*S,y*S),r*1.02*S,'#fffaf2',.20)
    for i in range(74):
        a=i*2.39996; q=r*math.sqrt((i+3)/77); e=np.array([math.cos(a),math.sin(a)]); p=np.array([x,y])+e*q; c.line(s3([(x,y)+e*4,p]),'#fdf6ea',1.0,.55)
        for d in range(7): f=unit(a+(d-3)*.42); c.line(s3([p,p+f*7.5]),'#ffffff',1.1,.9)
    c.circ((x*S,y*S),r*.11*S,'#8a6a4a')
def pissenlit():
    b=(180,514)
    def l1(c):
        for a,l in ((-174,132),(-6,132),(-150,118),(-30,118)): feuille(c,b,a,l,30,'pissenlit','#2a6a62','#3a8074',VR,k=5,veins=0,cv=.18 if a<-90 else -.18)
    def l2(c):
        for a,l in ((-131,138),(-49,138),(-108,116),(-72,116)): feuille(c,b,a,l,28,'pissenlit',V1,V2,VR,k=5,veins=0)
    F=((190,180,46),(258,304,37))
    def l3(c):
        for x,y in ((96,276),(258,304),(190,180),(150,372)): tige(c,(b,(180+(x-180)*.2,y+(514-y)*.5),(x,y)),5,4,'#b78a76')
        feuille(c,(150,384),-92,34,12,'goutte','#4f8a62','#69a672',veins=0); [petale(c,(150,358),a,16,3,'#f3b52e','#ffcf4c') for a in (-110,-98,-86,-74)]
    def l4(c): [fpis(c,*f) for f in F]; aigrette(c,96,268,50)
    def l5(c):
        for x,y,a in ((52,196,.5),(92,158,.8),(38,238,.3),(128,206,1)):
            c.line(s3([(x,y),(x-9*math.cos(a),y+12)]),'#fdf6ea',1.4,.9); [c.line(s3([(x,y),(x+8*math.cos(t),y+8*math.sin(t))]),'#ffffff',1.3,.95) for t in np.linspace(-2.9,-.3,8)]; c.circ(((x-9*math.cos(a))*S,(y+13)*S),1.6*S,'#6a4a3a')
    return 'colline','crepuscule',[l1,l2,l3,l4,l5]
def fsen(c,x,y,a,k=1.0):
    e=unit(math.radians(a)); t=(x+e[0]*17*k,y+e[1]*17*k); [petale(c,t,a+d,8*k,2.6*k,'#f0ac28','#ffcf4c','spatule') for d in (-34,-17,0,17,34)]
    feuille(c,(x,y),a,21*k,7*k,'ovale','#4c7a48','#6b9a5c','#a8c98a',veins=0)
    for d in (-60,-25,25,60): f=unit(math.radians(a+d)); c.line(s3([(x+e[0]*3,y+e[1]*3),(x+e[0]*3+f[0]*6*k,y+e[1]*3+f[1]*6*k)]),'#1e1a22',2.6)
def senecon():
    b=(180,516); T_=((180,176),(104,232),(258,224),(128,330),(240,322)); O=((180,300),(176,360),(182,350),(178,430),(182,424))
    def l1(c):
        tige(c,(b,(176,380),(180,196)),6.5,4,'#7a8a52')
        for (x,y),o in zip(T_[1:],O[1:]): tige(c,(o,((o[0]+x)/2,(o[1]+y)/2+16),(x,y+14)),4.2,2.8,'#7a8a52')
        for x,y,a,l in ((178,478,-168,96),(182,470,-12,96),(178,418,-158,88),(182,404,-22,88),(179,350,-150,64),(181,338,-30,64),(180,270,-142,48),(180,262,-38,48),(132,300,-172,40),(232,296,-6,40)): feuille(c,(x,y),a,l,l*.30,'senecon','#3b6f4c','#558c5e','#b9d79a',k=4,veins=0,cv=.2 if a<-90 else -.2)
    def l2(c):
        for (x,y),n in zip(T_,(7,6,6,4,4)):
            for i in range(n): a=-90+(i-(n-1)/2)*(27 if n>4 else 32); e=unit(math.radians(a)); p=(x+e[0]*20,y+e[1]*20+14); c.line(s3([(x,y+14),p]),'#7a8a52',4); fsen(c,*p,a,1.12)
    def l3(c): aigrette(c,62,300,20); aigrette(c,300,300,20); tige(c,((130,330),(96,336),(62,316)),2.6,2,'#7a8a52'); tige(c,((238,322),(276,334),(300,316)),2.6,2,'#7a8a52')
    return 'ville','braise',[l1,l3,l2]
def ombelle(c,o,a,h,n,r,col,rr,sd=1):
    rg=R0(sd); e=unit(math.radians(a)); m=np.array(o)+e*h
    for i in range(n): q=r*math.sqrt((i+.5)/n); t=i*2.39996; p=m+np.array([math.cos(t),math.sin(t)*.86])*q; c.line(s3([o,p]),'#8a9a62',1.7)
    for i in range(n): q=r*math.sqrt((i+.5)/n); t=i*2.39996; p=m+np.array([math.cos(t),math.sin(t)*.86])*q; boule(c,p[0],p[1],rr,col,'#b9b0e6'); c.circ((p[0]*S,(p[1]+rr*.1)*S),rr*.42*S,'#120d20',.8,1.6)
def lierre():
    A=dict(kind='lierre',rib='#eef6d4',veins=3,lw=2.1,vl=.60)
    st=[((70,535),(30,420),(130,330),(82,206)),((120,535),(190,440),(110,380),(150,280)),((250,535),(300,470),(236,410),(272,330))]; Q=[]
    def l1(c): [Q.append(tige(c,p,5.5,3,'#6a4a3c')) for p in st]; Q.append(tige(c,((150,282),(176,236),(236,240)),4,3,'#6a4a3c'))
    def l2(c):
        for i,q in enumerate(Q[:3]):
            for j in range(3,40,5): s_=1 if (j//5+i)%2 else -1; p=q[min(j,39)]; feuille(c,p+np.array([s_*13,-5]),-90+s_*62,45-j*.38,34-j*.28,ca='#1f5f50',cb='#2f7a62',pet=p,pc='#7a9a62',**A)
    def l3(c):
        for x,y,a,l in ((82,206,-100,38),(150,282,-150,40),(272,330,-70,44),(200,470,-100,50),(100,440,-70,46),(300,420,-60,44)): feuille(c,(x,y),a,l,l*.74,ca='#2a705a',cb='#3d8c6c',**A)
        for x,y,a in ((196,226,-150),(214,262,120),(262,214,-20),(300,262,40),(262,300,80)): feuille(c,(x,y),a,46,19,'goutte','#24695a','#358066','#cfe6b0',veins=3)
    def l4(c): ombelle(c,(222,240),-78,44,17,25,'#2b2342',6.6,1); ombelle(c,(250,246),-8,46,15,23,'#2b2342',6.4,2); ombelle(c,(236,250),92,40,13,21,'#2b2342',6.2,3)
    return 'mur','nuit',[l1,l2,l3,l4]
def capsule(c,x,y,k=1.0,o=0):
    for a in (-158,-22,-90):
        a+=o; feuille(c,(x,y),a,56*k,17*k,'ovale','#a98a4e','#c9ab6a','#e6cf96',veins=0); e=unit(math.radians(a)); n=np.array([-e[1],e[0]])
        for i in range(5):
            for s_ in (-1,1): p=np.array([x,y])+e*(14+i*7.6)*k+n*s_*4.6*k*(1 if 0<i<4 else .7); boule(c,p[0],p[1],4.9*k,'#e2502a','#ffd9b0')
def iris():
    def l1(c):
        for x,a,l in ((128,-119,250),(236,-61,250),(142,-110,300),(222,-70,300)): feuille(c,(x,524),a,l,10,'epee','#1f5a58','#2c7068','#8fc7a8',veins=0,cv=.16 if a>-90 else -.16)
    def l2(c):
        for x,y in ((106,262),(190,176),(262,276)): tige(c,((180+(x-180)*.2,522),(180+(x-180)*.35,y+120),(x,y)),5.5,4,'#8aa15c')
        for x,a,l in ((156,-102,336),(206,-78,336),(168,-95,300),(194,-85,290),(181,-91,372)): feuille(c,(x,524),a,l,10.5,'epee','#2a7268','#3f8f7c','#a9dcb8',veins=0,cv=.10 if a>-90 else -.10)
    def l3(c): capsule(c,106,262,1,-8); capsule(c,190,178,1.12); capsule(c,262,276,1,8)
    return 'colline','nuit',[l1,l2,l3]
def arum():
    b=(180,520); A=dict(kind='fleche',ca='#1f5a4c',cb='#2f7560',rib='#f6f8dc',veins=7,lw=2.7,vl=.84,pet=b,pc='#8fb070')
    def l1(c):
        for x,y,a,l in ((92,372,-112,128),(258,404,-58,120)): feuille(c,(x,y),a,l,l*.60,**A)
    def l2(c):
        tige(c,(b,(186,470),(180,400)),11,9,'#a9c07a'); feuille(c,(180,406),-90,214,45,'goutte','#cbd88c','#e4ebb4','#f4f7d6',veins=3,vl=.7); feuille(c,(180,462),-90,92,17,'ovale','#b9c978','#cfdc94','#e4ebb4',veins=0)
    def l3(c): feuille(c,(180,388),-90,92,8.5,'epee','#e9a72c','#ffcb4c','#ffe08a',veins=0)
    def l4(c):
        for x,y,a,l in ((112,470,-158,98),(246,474,-22,98)): feuille(c,(x,y),a,l,l*.60,**A)
    def l5(c):
        tige(c,(b,(276,470),(306,330)),6,5,'#a9c07a')
        for r in range(7):
            for i,dx in enumerate((-9,0,9) if r%2 else (-5,5)): boule(c,306+dx,328-r*9.5,6.4,('#d8452a','#ee6a34','#e2552e')[(r+i)%3],'#ffe0c0')
    return 'colline','nuit',[l1,l2,l3,l5,l4]
def rond(c,x,y,r,o,pet):
    pet=np.array(pet,float); p=np.array([x,y],float); c.fill(s3(taper(bez(pet,(pet+p)/2+np.array([6,8]),p,T),4,3)),'#a8c98a'); a=np.linspace(0,2*math.pi,121); q=r*(1-.07*np.abs(np.cos(a*5.5))**4); P=np.stack([x+q*np.cos(a),y+q*np.sin(a)*.94],1)
    c.fill(s3(P),'#4f9a78'); h=(a>=math.radians(o))&(a<=math.radians(o+180)); c.fill(s3(np.vstack([P[h],[[x,y]]])),'#64b08a')
    for i in range(11): t=2*math.pi*(i+.5)/11; c.line(s3([(x+r*.24*math.cos(t),y+r*.22*math.sin(t)),(x+r*.80*math.cos(t),y+r*.75*math.sin(t))]),'#c4e8bc',1.6,.7)
    c.circ((x*S,y*S),r*.20*S,'#2f7560'); c.circ(((x+r*.03)*S,(y+r*.05)*S),r*.13*S,'#8fd0a4')
def nombril():
    def ep(c,x0,x1,y1,sd):
        q=tige(c,((x0,470),(x0+(x1-x0)*.3,330),(x1,y1)),6,2.4,'#b9785e'); rg=R0(sd)
        for j in range(10,40,2):
            for s_ in (-1,1): p=q[j]; l=21-(j-10)*.42; e=p+np.array([s_*l*.42,-l*.10]); c.line(s3([p,e]),'#b9785e',2.2); petale(c,e,90-s_*(16+(j%4)*3),l,l*.36,'#c9d08a','#eef0c0','petale')
    def l1(c): ep(c,132,118,166,1); ep(c,226,246,190,2); ep(c,182,180,240,3)
    def l2(c):
        for x,y,r,o in ((78,432,26,20),(282,436,27,60),(122,404,28,10),(236,404,28,40),(180,398,26,0)): rond(c,x,y,r,o,(180,500))
    def l3(c):
        for x,y,r,o in ((52,486,24,30),(308,490,24,10),(104,474,33,15),(254,476,33,45),(158,452,34,5),(208,458,31,50),(180,502,33,20),(132,512,25,30),(230,512,25,0)): rond(c,x,y,r,o,(180,522))
    return 'mur','aube',[l1,l2,l3]
def corymbe(c,x,y,r,n,sd):
    rg=R0(sd); P=[(x+r*math.sqrt((i+.5)/n)*math.cos(i*2.4),y+r*.62*math.sqrt((i+.5)/n)*math.sin(i*2.4)) for i in range(n)]
    for p in P: c.line(s3([(x,y+r*1.05),p]),'#8a4a52',2)
    for i,p in enumerate(P):
        if i%5==4: boule(c,p[0],p[1],4.6,'#e58aa0','#ffe3ea'); continue
        for k in range(5): a=72*k+i*20; e=unit(math.radians(a)); c.circ(((p[0]+e[0]*4.3)*S,(p[1]+e[1]*4.3)*S),3.9*S,'#fff7f4' if k%2 else '#ffe9ea')
        c.circ((p[0]*S,p[1]*S),2.1*S,'#f2c86a')
def lauriertin():
    BR='#6b2f3a'; Lm=[((180,522),(176,430),(180,350),13,8),((180,380),(168,290),(186,196),8,4),((180,420),(120,370),(100,262),7,4),((180,410),(246,360),(268,266),7,4),((176,440),(100,430),(66,376),6,3.4),((184,440),(262,432),(300,384),6,3.4)]; Q=[]
    def l1(c): [Q.append(tige(c,p[:3],p[3],p[4],BR)) for p in Lm]
    def l2(c):
        for i,q in enumerate(Q[1:]):
            for j in (8,17,26,35):
                p=q[j]; d=q[min(j+1,39)]-q[j-1]; a=math.degrees(math.atan2(d[1],d[0]))
                for s_ in (-1,1): feuille(c,p,a+s_*56,56-j*.35,17,'goutte','#1d5148' if s_<0 else '#24604f','#2f7a62','#a8d2a4',veins=4)
    def l3(c): corymbe(c,100,240,36,24,1); corymbe(c,188,168,42,30,2); corymbe(c,268,244,36,24,3)
    def l4(c):
        for x,y,n in ((62,350,8),(304,360,8),(182,318,9)):
            for i in range(n): q=22*math.sqrt((i+.4)/n); t=i*2.4; px,py=x+q*math.cos(t),y+q*.8*math.sin(t); c.line(s3([(x,y+26),(px,py)]),'#a24a52',2.2)
            for i in range(n): q=22*math.sqrt((i+.4)/n); t=i*2.4; boule(c,x+q*math.cos(t),y+q*.8*math.sin(t),7.6,'#2c5ea6','#e4f1ff')
    return 'ville','braise',[l1,l2,l3,l4]
def flam(c,x,y,s_,k=1.0):
    petale(c,(x,y),-90+s_*58,25*k,5.5*k,'#c86aa4','#e08cbc','spatule'); e=unit(math.radians(-90+s_*58)); p=(x+e[0]*22*k,y+e[1]*22*k); petale(c,p,-90+s_*12,16*k,7*k,'#d47ab0','#f0a6cc','ovale')
    for d in (55,100): petale(c,p,-90+s_*d,14*k,6*k,'#e08cbc','#f8c4de','spatule')
    c.circ(((p[0]+s_*7*k)*S,(p[1]+3*k)*S),1.6*S,'#8a2f6a')
def lamier():
    ST=(((112,524),(96,400),(96,262),5,27),((248,524),(266,400),(268,250),5,27),((180,524),(178,360),(182,164),6,33)); 
    def mk(st,front):
        b,m,t,n,r0=st
        def f(c):
            q=tige(c,(b,m,t),7,5,'#8a4468'); c.line(s3(q),'#b86a8c',2.2); L_=[]
            for i in range(n):
                y=i/(n-1); j=int(39-i*(25/n)); p=q[j]; sz=r0+y*13; col=mix('#7d3f78','#3f7f66',min(1,y*1.25)); cb=mix('#a765a0','#5aa07e',min(1,y*1.25)); L_.append((p,sz,col,cb))
            for i,(p,sz,ca,cb) in reversed(list(enumerate(L_))):
                for s_ in (-1,1): feuille(c,p+np.array([s_*(7+i),2]),90-s_*(52+i*4),sz*1.15,sz*.66,'coeur',ca,cb,mix(cb,'#ffffff',.45),crn=.12,k=8,veins=3)
                if 0<i<5: [flam(c,p[0]+s_*3,p[1]-2,s_,1.05 if n<6 else 1.25) for s_ in (-1,1)]
            feuille(c,t if not isinstance(t,tuple) else np.array(t),-90,r0*.8,r0*.4,'coeur','#7d3f78','#a765a0','#d6a8d0',crn=.1,k=7,veins=2)
            [feuille(c,q[4]+np.array([s_*34,-14]),90-s_*68,34,21,'coeur','#3f7f66','#5aa07e','#bfe4b0',crn=.12,k=8,veins=3,pet=q[3],pc='#8a4468') for s_ in (-1,1)]
        return f
    return 'colline','hiver',[mk(ST[0],0),mk(ST[1],0),mk(ST[2],1)]
def fver(c,x,y,r,o=0):
    for a,l,w,ca,cb in ((90,.86,.50,'#8fb4ea','#b3cff6'),(180,1,.58,'#4a7fd0','#6a9be2'),(0,1,.58,'#4a7fd0','#6a9be2'),(-90,1.05,.66,'#3a6cc2','#588bd8')):
        petale(c,(x,y),a+o,r*l,r*w*1.06,ca,cb,'petale')
        for d in (-26,-13,0,13,26): e=unit(math.radians(a+o+d)); c.line(s3([(x+e[0]*r*.24,y+e[1]*r*.24),(x+e[0]*r*.74*l,y+e[1]*r*.74*l)]),'#24489a',1.4,.75)
    c.circ((x*S,y*S),r*.23*S,'#fdfdf4')
    for s_ in (-1,1): c.line(s3([(x,y),(x+s_*r*.30,y-r*.26)]),'#ffffff',2.4); c.circ(((x+s_*r*.32)*S,(y-r*.28)*S),r*.075*S,'#1f3f8c')
def veronique():
    b=(180,518); G=((52,330),(112,226),(196,186),(268,250),(312,346)); D=[]
    def l1(c):
        for x,y in G: D.append(tige(c,(b,(180+(x-180)*.3,430),(x+(180-x)*.12,y+70),(x,y)),4.4,2.6,'#8a6a5a'))
        for n,q in enumerate(D):
            for j in range(6,39,6):
                s_=1 if (j//6+n)%2 else -1; p=q[j]; d=q[min(j+1,39)]-q[j-1]; a=math.degrees(math.atan2(d[1],d[0])); feuille(c,p,a+s_*58,38-j*.22,22-j*.14,'ovale','#3a7f5c','#55a074','#bfe4b0',crn=.24,k=5,veins=3)
    F=((60,286,24),(134,176,28),(222,142,26),(286,206,27),(300,300,23),(168,276,29),(104,372,21),(236,352,23))
    def l2(c):
        for (x,y,r),o in zip(F,((60,336),(112,232),(196,190),(268,256),(306,346),(186,330),(118,410),(226,410))): tige(c,(o,(x+(o[0]-x)*.2,(y+o[1])/2),(x,y)),2.2,1.7,'#9fb77e')
    def l3(c): [fver(c,x,y,r,(x%7-3)*4) for x,y,r in F]
    return 'mur','crepuscule',[l1,l2,l3]
RECETTES={'viola-odorata':violette,'bellis-perennis':paquerette,'stellaria-media':mouron,'taraxacum-officinale':pissenlit,'senecio-vulgaris':senecon,'hedera-helix':lierre,'iris-foetidissima':iris,'arum-italicum':arum,'umbilicus-rupestris':nombril,'viburnum-tinus':lauriertin,'lamium-purpureum':lamier,'veronica-persica':veronique}
def rendre(k):
    scene,amb,cal=RECETTES[k](); f=f'/tmp/decor_{scene}_{amb}.png'; im=cv2.imread(f) if os.path.exists(f) else None
    if im is None: im=decor(scene,amb); cv2.imwrite(f,im)
    th.MASQUE[0]=np.zeros((H,W),np.uint8)
    for l in cal: im=put(im,l,5,8,.40)
    im=cadre(im,amb); m=th.MASQUE[0]; th.MASQUE[0]=None; fx=allume(scene); fx[...,3]=(fx[...,3].astype(np.uint16)*(255-m)//255).astype(np.uint8); fx=cv2.resize(fx,(540,930),interpolation=cv2.INTER_AREA); __import__('PIL.Image',fromlist=['Image']).fromarray(fx[...,[2,1,0,3]]).save(f'img/feux/{k}.webp',quality=80,method=6)
    save(f'img/cartes/{k}.webp',im,78); save(f'img/vignettes/{k}.webp',cv2.resize(im,(396,682),interpolation=cv2.INTER_AREA),74); return k
if __name__=='__main__':
    from multiprocessing import Pool
    ks=sys.argv[1:] or list(RECETTES)
    os.makedirs('img/feux',exist_ok=True)
    with Pool(2) as p: print(p.map(rendre,ks))
