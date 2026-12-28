"""Planches du petit livre des plantes, quatrieme partie : botanique avancee."""
from planches3 import *
import planches3
def panneau(im,x,y,w,h,col='#eef0fb'):
    P=chaikin([(x,y+8),(x,y),(x+8,y),(x+w-8,y),(x+w,y),(x+w,y+8),(x+w,y+h-8),(x+w,y+h),(x+w-8,y+h),(x+8,y+h),(x,y+h),(x,y+h-8),(x,y+8)],2); return put(im,lambda c:c.fill(s3(P),col),4,8,.36)
def ruses():
    im=ciel('crepuscule',(180,126),104)
    def oph(c):
        [petale(c,(60,58),a,26,9,'#e8a8c8','#f8d0e2','petale') for a in (-90,-150,-30)]; c.fill(s3(chaikin([(60,54),(76,62),(80,80),(72,98),(60,104),(48,98),(40,80),(44,62),(60,54)],2)),'#5a2f24'); c.fill(s3(chaikin([(60,62),(69,68),(68,78),(60,82),(52,78),(51,68),(60,62)],2)),'#8fa4d8'); c.fill(s3(chaikin([(60,66),(65,70),(60,77),(55,70),(60,66)],2)),'#5a2f24'); [c.line(s3([(60+18*math.cos(r_(a)),80+22*math.sin(r_(a))),(60+25*math.cos(r_(a)),80+29*math.sin(r_(a)))]),'#8a5a3a',2) for a in range(-20,201,16)]; [c.circ((x*S,58*S),2*S,'#1f1420') for x in (55,65)]
        abeille(c,88,34,.9,-1,20)
    def pol(c): abeille(c,176,82,2.1,1,-14); [(c.line(s3([(200,72),(208+d,58)]),'#f0d060',2.4),feuille(c,(208+d,60),-80+d*3,17,5.4,'goutte','#eeb42a','#ffd656','#fff0b0',veins=0)) for d in (-3,7)]
    def ser(c): feuille(c,(300,30),70,54,26,'goutte','#b08ab0','#d0b0cc','#8a5a80',veins=3); c.fill(s3(chaikin([(282,58),(318,52),(322,84),(300,98),(280,84),(282,58)],2)),'#4a1a2c'); abeille(c,300,72,1.1,-1,70); feuille(c,(300,92),96,34,12,'goutte','#8a2f3a','#b04e4a','#e09a7a',veins=2)
    def vol(c): q=tige(c,((40,236),(70,214),(96,196)),3,2.6,T_); a=-34; p=np.array([84.,204]); feuille(c,p,a+180+8,64,15,'ovale','#d8609a','#ee94c0','#f8d0e4',veins=2); [petale(c,p+unit(r_(a))*2,a+d,26,8,'#e07ab0','#f8b4d2','petale') for d in (-34,0,34)]; c.circ((47*S,224*S),4*S,'#5a1f4e'); abeille(c,36,206,1.2,1,40)
    def eper(c):
        P=bez(np.array([262.,168]),np.array([270.,210]),np.array([244.,238]),T); c.fill(s3(taper(P,8,3)),'#dfe8c0'); c.fill(s3(taper(P[24:],4.4,1.6)),'#f0b52e'); [petale(c,(262,166),a,24,8,'#eef0fb','#ffffff','petale') for a in (-90,-150,-30,160,20)]; papillon(c,226,150,.95,'#8a7ca4','#c4b4d8',60); c.line(s3(bez(np.array([242.,152]),np.array([262.,150]),np.array([264.,178]),T)),'#3a2436',1.8); c.line(s3(P[4:28]),'#3a2436',1.6)
    for x,y,ca,f in ((62,72,'#e0e8cc',oph),(180,72,'#cfe2e8',pol),(298,72,'#dfe0f2',ser),(66,204,'#f6e2d0',vol),(250,196,'#33506a',eper)): im=fenetre(im,x,y,46,ca,f)
    return put(im,nums([(22,30),(140,30),(258,30),(124,214),(306,214)]),2,4,.4),(62,72,100)
def voleuses():
    im=ciel('aube',(180,58),62); im=terre(im,146,pas=(0,40,80)); BR='#7a5648'
    def l1(c):
        tige(c,((-6,60),(50,46),(124,54)),12,8,BR); [(tige(c,(p,(p[0]+dx*.5,p[1]+dy*.6),(p[0]+dx,p[1]+dy)),3,2.4,'#a8b85a'),[feuille(c,(p[0]+dx,p[1]+dy),a,20,5,'spatule','#8fa04a','#b8c86a','#eef4b8',veins=0) for a in (math.degrees(math.atan2(dy,dx))-34,math.degrees(math.atan2(dy,dx))+34)],boule(c,p[0]+dx,p[1]+dy,4.2,'#f4f0e0','#ffffff')) for p in ((58,56),) for dx,dy in ((-24,18),(0,30),(24,18),(-34,2),(34,4),(-14,26),(14,26))]
        q=tige(c,((112,230),(168,196),(222,206)),7,4,'#c98a6a'); tige(c,((150,212),(146,170),(150,146)),5,4,'#6a4a3c'); [feuille(c,(x,y),a,l,l*.9,'lierre','#24604f','#2f7a62','#b8dca8',veins=3) for x,y,a,l in ((134,146,-150,26),(166,146,-40,24))]
        x=196; tige(c,((x,200),(x,160),(x,92)),7,5,'#d8b48a'); [(petale(c,(x,y),-90+s_*50,17,5.4,'#e8d4b0','#fbecd0','petale')) for y in range(98,148,9) for s_ in (-1,1)]; feuille(c,(x,98),-90,18,6,'ovale','#d8b48a','#f0d8b4','#f0d8b4',veins=0)
    def l2(c):
        for x in (296,322,346): tige(c,((x,150),(x+3,110),(x-2,70)),4,3,T_); [feuille(c,(x,y),-90+s_*60,20,7,'ovale',*G2,veins=2) for y,s_ in ((132,1),(116,-1),(98,1),(82,-1))]
        t=np.linspace(0,1,220); [c.line(s3(np.stack([286+k*8+62*t+9*np.sin(t*21+k),134-54*t+k*9+7*np.cos(t*17+k*2)],1)),'#e07a5a',1.8) for k in range(3)]; [fleurp(c,x,y) for x,y in ((300,118),(326,104),(344,96),(318,132))]
    def fleurp(c,x,y): [c.circ(((x+4*math.cos(k*1.26))*S,(y+3.4*math.sin(k*1.26))*S),2.8*S,'#fbdce0') for k in range(5)]
    for f in (l1,l2): im=put(im,f,3,6,.40)
    def suc(c): c.fill(rect(210,170,110,90),'#c98a6a'); [c.line(s3([(x,170),(x,256)]),'#e8b898',3) for x in (276,286,296)]; c.fill(s3(chaikin([(214,190),(240,186),(262,198),(288,206),(290,212),(262,216),(240,224),(214,222),(214,190)],2)),'#fbecd0'); fleche(c,((284,209),(262,207),(236,206)),'#d98a4a',4)
    im=fenetre(im,264,206,34,'#c98a6a',suc)
    def neo(c): tige(c,((36,150),(34,120),(38,98)),4,3,'#e0c090'); [petale(c,(37,y),-90+s_*60,8,3,'#d0a870','#ecd0a0','petale') for y in (100,108,116,124) for s_ in (-1,1)]; rg=R0(3); [c.line(s3(chaikin([(36+rg.uniform(-4,4),154),(36+rg.uniform(-26,26),176),(40+rg.uniform(-30,40),200),(60+rg.uniform(-30,30),224)],3)),'#f2d28a',1.5) for _ in range(12)]; c.fill(s3([(74,150),(82,150),(80,136),(76,136)]),'#f8ecd8'); moit(c,78,138,10,'#b98a5a',180,360)
    im=put(im,neo,3,6,.38)
    return put(im,nums([(20,28),(222,120,(202,120)),(312,238),(276,68,(292,96)),(18,222,(36,196))]),2,4,.4),(64,70,100)
def chimie():
    im=fond(['#4a3a72','#5f4a88','#7a5a94']); im=put(im,lambda c:(c.fill(rect(-5,118,370,17),'#8a5a48'),c.fill(rect(-5,230,370,26),'#8a5a48')),5,9,.42)
    J=((62,120,'#8fd0a0'),(180,120,'#f0c56b'),(298,120,'#d86a7a'),(118,232,'#c9b8f0'),(244,232,'#f4f2fa'))
    def pots(c):
        for x,y,k in J: P=chaikin([(x-30,y),(x-34,y-10),(x-34,y-50),(x-30,y-62),(x-18,y-68),(x-18,y-78),(x+18,y-78),(x+18,y-68),(x+30,y-62),(x+34,y-50),(x+34,y-10),(x+30,y),(x-30,y)],2); c.fill(s3(P),'#cfe0ea',.94); c.fill(s3(chaikin([(x-27,y-4),(x-30,y-10),(x-30,y-42),(x+30,y-42),(x+30,y-10),(x+27,y-4),(x-27,y-4)],2)),k); c.line(s3([(x-28,y-52),(x-28,y-16)]),'#ffffff',3,.7); c.fill(rect(x-19,y-88,38,11),'#b98a5a')
    im=put(im,pots,5,9,.44); im=put(im,lambda c:[c.fill(s3(chaikin([(x-24,y-10),(x-24,y-38),(x+24,y-38),(x+24,y-10),(x-24,y-10)],1)),'#fff6e2') for x,y,k in J],2,4,.3)
    def etiq(c):
        x,y=62,96; [petale(c,(x,y),-90+72*i,10,2.8,'#e9e6f4','#ffffff','lance') for i in range(5)]; [boule(c,x+d,y+4,3.4,'#241a38') for d in (-15,15)]
        x,y=180,98; [feuille(c,(x,y),a,17,7.4,'ovale',*G2,crn=.1,k=5,veins=2) for a in (-150,-90,-30)]
        x,y=298,96; mure(c,x-9,y,8,'#2b1438','#4a2458'); feuille(c,(x+4,y+7),-50,20,8,'ovale',*G3,crn=.1,k=6,veins=2)
        x,y=118,208; [croix(c,x+d,y,8,'#f0be2c','#ffdf66','#c9b23a') for d in (-11,9)]
        x,y=244,208; tige(c,((x-14,y+8),(x-4,y),(x+2,y-10)),4,3.4,'#c0485a'); larme(c,x+8,y+3,4.6,'#dfe4f2')
        for (x,y,k),t in zip(J,('Alcaloïdes','Terpènes','Tanins','Moutardes','Latex')): txt(c,x,y+10.6,t,12.5,'#fff6e2')
    im=put(im,etiq,1,3,.3)
    def deco(c): [ (tige(c,((x,-4),(x+2,10),(x,24)),2,1.6,'#8fae72'),[feuille(c,(x,22),90+d,18,4.6,'ovale',*G4,veins=0) for d in (-40,-14,14,40)]) for x in (120,240)]
    im=put(im,deco,3,6,.4)
    return put(im,nums([(20,48),(138,48),(256,48),(76,160),(202,160)]),2,4,.4),(180,84,96)
def cellule():
    im=fond(['#2f5f5a','#4f8a72','#7fb58a']); Q=chaikin([(40,36),(60,24),(300,20),(326,40),(334,206),(312,230),(66,232),(38,212),(40,36)],2)
    im=put(im,lambda c:c.fill(s3(Q),'#e8f4c8'),5,10,.44); R_=(Q-np.array([186,126]))*[.955,.93]+[186,126]; im=put(im,lambda c:c.fill(s3(R_),'#a6d99a'),3,7,.34)
    im=put(im,lambda c:c.fill(s3(chaikin([(120,64),(190,56),(262,70),(284,118),(268,176),(196,196),(124,184),(96,128),(120,64)],3)),'#b9dcf0'),4,9,.36)
    def org(c):
        for x,y,a in ((78,74,-60),(74,116,-88),(80,168,-110),(120,206,8),(182,212,2),(236,204,-14),(298,150,80),(292,92,70),(230,46,10),(150,42,-6)): u=unit(r_(a))*15; feuille(c,np.array([x,y])-u,a,30,9,'ovale','#2f7a4a','#4a9a5c','#bfe8a8',veins=0); [c.line(s3([np.array([x,y])+u*k-unit(r_(a+90))*4,np.array([x,y])+u*k+unit(r_(a+90))*4]),'#bfe8a8',1.5) for k in (-.45,0,.45)]
        c.circ((292*S,196*S),21*S,'#c08ad0'); c.circ((290*S,194*S),17*S,'#d8aee4'); c.circ((295*S,198*S),6.4*S,'#8a4aa0')
        for x,y,a in ((108,44,30),(262,46,-24),(66,196,60),(152,218,-10),(272,222,20)): c.fill(s3([np.array([x,y])+unit(r_(a))*9*math.cos(t)+unit(r_(a+90))*4.6*math.sin(t) for t in np.linspace(0,6.283,30)]),'#e8904a'); c.line(s3([np.array([x,y])+unit(r_(a))*k+unit(r_(a+90))*(2.4 if i%2 else -2.4) for i,k in enumerate(np.linspace(-6,6,7))]),'#fff0d0',1.4)
    im=put(im,org,3,6,.40)
    def plas(c): [c.fill(rect(x,y,w,h),'#7fbf7a') for x,y,w,h in ((30,88,16,5),(30,150,16,5),(326,76,14,5),(328,128,14,5))]; [goutte(c,x,y,3.4,'#6fa8d8') for x,y in ((160,104),(214,92),(238,140),(180,158),(132,136))]
    im=put(im,plas,1,3,.24)
    return put(im,nums([(24,30,(46,42)),(190,126),(24,116,(66,116)),(346,226,(300,200)),(20,190,(38,154)),(336,20,(266,44))]),2,4,.4),(286,180,100)
def tissus():
    im=ciel('ete',(180,126),110)
    def base(c): 
        for x in (96,264): c.circ((x*S,130*S),80*S,'#5fa56c'); c.circ((x*S,130*S),75*S,'#cfe8b0')
        c.circ((96*S,130*S),36*S,'#f0f6dc')
    im=put(im,base,5,10,.44)
    def f(c):
        for i in range(12):
            a=30*i; u=unit(r_(a)); p=np.array([96,130])+u*54; o=unit(r_(a+90)); c.fill(s3([p+u*18*math.cos(t)+o*9.6*math.sin(t) for t in np.linspace(0,6.283,30)]),'#a8d08a'); [c.circ((*s3(p-u*k+o*d),),2.7*S,'#d8483a') for k,d in ((5,-4),(5,4),(11,0),(1,0))]; [c.circ((*s3(p+u*k+o*d),),2.2*S,'#e8a02a') for k,d in ((9,-3.6),(9,3.6),(13.6,0))]
        t=np.linspace(0,6.283,120); c.line(s3(np.stack([96+59*np.cos(t),130+59*np.sin(t)],1)),'#3f7fd0',2.4,1,True)
        for i in range(34):
            r=66*math.sqrt((i+.6)/34); t=i*2.39996; x,y=264+r*math.cos(t),130+r*math.sin(t); k=1.0-.25*(r/66); a=t; u=unit(a); o=unit(a+1.57); p=np.array([x,y]); c.fill(s3([p+u*8.6*k*math.cos(z)+o*6.4*k*math.sin(z) for z in np.linspace(0,6.283,24)]),'#9cc87e'); [c.circ((*s3(p-u*1.6*k+o*d*k),),2.1*k*S,'#d8483a') for d in (-2.7,2.7)]; c.circ((*s3(p+u*4.4*k),),2.2*k*S,'#e8a02a')
        [boule(c,96+d[0],130+d[1],5,'#fbfdf2','#ffffff') for d in ((0,0),(-13,-8),(13,-7),(-9,11),(11,12),(0,-19),(1,23),(-22,4),(22,5))]
    im=put(im,f,1,3,.3); im=put(im,lambda c:(txt(c,96,30,'Eudicotylédone',15),txt(c,264,30,'Monocotylédone',15)),0,1,.05)
    return put(im,nums([(20,60,(34,80)),(20,196,(52,158)),(66,232,(74,190)),(176,60,(146,99)),(178,196,(110,136))]),2,4,.4),(96,130,150)
def calvin():
    im=fond(['#2f6f8a','#5fa0a0','#a8cfa0']); im=put(im,lambda c:ell(c,190,130,160,102,'#3f8a50'),5,11,.46); im=put(im,lambda c:ell(c,190,130,152,94,'#a8dc98'),3,8,.34)
    im=put(im,lambda c:soleilp(c,34,34,16),3,7,.3)
    def thy(c):
        for x,n in ((86,6),(128,5)):
            for i in range(n): y=176-i*13-(6 if x>100 else 0); ell(c,x,y,21,6.4,'#2f7a4a'); ell(c,x,y-1.6,18,4,'#4fa060')
        c.fill(rect(100,146,16,4),'#2f7a4a')
    im=put(im,thy,3,6,.42)
    def cyc(c): t=np.linspace(-1.2,4.4,80); c.line(s3(np.stack([258+34*np.cos(t),128+34*np.sin(t)],1)),'#f0f8dc',9); P=[(258+34*math.cos(a),128+34*math.sin(a)) for a in (4.0,4.25,4.5)]; fleche(c,P,'#f0f8dc',9); [boule(c,258+34*math.cos(a),128+34*math.sin(a),5.4,'#5a6a88') for a in (-1.0,.2,1.4,2.6,3.6)]
    im=put(im,cyc,3,6,.38)
    def m(c):
        fleche(c,((50,50),(62,70),(76,94)),'#f7c948',7); fleche(c,((64,226),(74,210),(84,190)),'#5a9bd6',5); [goutte(c,x,y,4.4) for x,y in ((46,232),(62,240))]; fleche(c,((118,104),(120,74),(110,42)),'#8fc4ec',5); [c.circ(((108+dx)*S,(26+dy)*S),5*S,'#e8f6ff') or c.circ(((108+dx)*S,(26+dy)*S),5*S,'#4f94c8',1,2) for dx,dy in ((-6,0),(6,2))]
        fleche(c,((148,132),(182,110),(212,118)),'#f0903a',7); [(c.fill(s3([(x+7*math.sin(k*math.pi/3*1.0),y-7*math.cos(k*math.pi/3)) for k in range(6)]),'#ffd45a'),txt(c,x,y+3,'é' if 0 else '+',9,ENC)) for x,y in ((166,104),(186,96))]; fleche(c,((214,150),(182,168),(150,156)),'#c9b8a0',4)
        fleche(c,((322,44),(306,64),(288,92)),'#8a94a8',6); [c.circ((x*S,y*S),5.4*S,'#6a7488') or c.circ(((x+6)*S,y*S),3.6*S,'#c9d0dc') for x,y in ((330,30),(342,42))]; fleche(c,((284,160),(300,184),(308,214)),'#d98a4a',6); [c.fill(s3([(x+7.4*math.cos(k*math.pi/3),y+7.4*math.sin(k*math.pi/3)) for k in range(6)]),'#f2b45c') for x,y in ((312,232),(328,226))]
    im=put(im,m,2,5,.36)
    return put(im,nums([(66,30),(28,214),(140,40),(204,86),(316,132,(292,128)),(284,238)]),2,4,.4),(110,140,130)
def carbone():
    im=fond(['#7aa9d2','#bcd6de','#f3e8bc']); X=(0,120,240)
    im=put(im,lambda c:c.fill(rect(120,-5,120,262),'#f0c890'),3,8,.3); im=put(im,lambda c:c.fill(rect(240,-5,125,262),'#33406f'),3,8,.34); im=put(im,lambda c:c.fill(rect(300,-5,65,262),'#f8dca0'),3,8,.34)
    im=put(im,lambda c:(c.circ((270*S,30*S),12*S,'#e8f0c4'),soleilp(c,332,30,11)),2,5,.3)
    def pl(c):
        rosette(c,(60,92),30,9,'spatule',(G2,G3),(-170,-140,-40,-10),0,veins=1); tige(c,((60,92),(58,74),(60,58)),2.4,2,T_); soleil(c,60,52,13,((15,1,.14,'#f0ecf6','#ffffff'),),(.36,'#e09a22','#ffcf4a'))
        [feuille(c,(180,94),a,l,4.4,'epee',*(H2_ if n%2 else G3),veins=0,cv=v) for n,(a,l,v) in enumerate(((-150,44,.7),(-124,58,.4),(-56,58,-.4),(-30,44,-.7),(-90,40,0)))]; tige(c,((180,94),(180,60),(180,44)),2.4,2,'#a8b86a'); [c.line(s3([(180,44),(180+24*math.cos(r_(a)),44+24*math.sin(r_(a)))]),'#8a5a7a',3) for a in (-160,-125,-90,-55,-20)]
        [grasse(c,P,3.4,(('#5f9a72','#8cc096','#e0f4d0'),('#b0605a','#d08a7c','#f8d8c4')),15,4.4,7) for P in (((302,98),(294,76),(288,52)),((306,98),(318,80),(324,58)),((304,98),(304,84),(306,66)))]
    im=put(im,pl,3,6,.42)
    im=panneau(im,14,112,92,122,'#cfe8b0'); im=panneau(im,134,112,92,122,'#cfe8b0'); im=panneau(im,254,112,46,122,'#7a94b8'); im=panneau(im,306,112,46,122,'#cfe8b0')
    def co(c,x,y): c.circ((x*S,y*S),4.8*S,'#6a7488'); c.circ(((x+5.4)*S,y*S),3.2*S,'#f0f4fa')
    def roue(c,x,y,r,col='#2f7a4a'): c.circ((x*S,y*S),r*S,col); t=np.linspace(-1.2,4.2,50); c.line(s3(np.stack([x+r*.6*np.cos(t),y+r*.6*np.sin(t)],1)),'#e8f8c8',3); c.fill(s3([(x+r*.6*math.cos(4.2)+4,y+r*.6*math.sin(4.2)-5),(x+r*.6*math.cos(4.2)+5,y+r*.6*math.sin(4.2)+4),(x+r*.6*math.cos(4.2)-5,y+r*.6*math.sin(4.2)+1)]),'#e8f8c8')
    def suc(c,x,y,r=6): c.fill(s3([(x+r*math.cos(k*math.pi/3),y+r*math.sin(k*math.pi/3)) for k in range(6)]),'#f2b45c')
    def sch(c):
        co(c,54,130); fleche(c,((58,140),(58,148),(58,154)),'#6a7488',4); roue(c,60,176,17); fleche(c,((60,196),(60,204),(60,212)),'#d98a4a',4); suc(c,60,224)
        co(c,174,126); fleche(c,((178,134),(178,140),(178,145)),'#6a7488',4); c.fill(rect(142,148,76,24),'#a8d08a'); [boule(c,x,160,4.6,'#8a5aa8') for x in (158,170,182,194)]; fleche(c,((180,166),(180,176),(180,182)),'#8a5aa8',4); c.circ((180*S,204*S),23*S,'#7fae5a'); roue(c,180,203,15); suc(c,212,224)
        co(c,272,130); fleche(c,((276,140),(276,150),(276,156)),'#c9d0dc',4); c.circ((277*S,190*S),18*S,'#b9c8e0'); [boule(c,277+dx,190+dy,4.4,'#8a5aa8') for dx,dy in ((-7,-5),(6,-6),(0,5),(-8,7),(9,6))]; fleche(c,((290,206),(304,212),(318,196)),'#8a5aa8',4); roue(c,330,176,15); suc(c,330,222); fleche(c,((330,194),(330,200),(330,208)),'#d98a4a',4); c.line(s3([(320,118),(340,118)]),'#8a2f3a',4)
    im=put(im,sch,1,3,.3); return put(im,nums([(16,20),(136,20),(256,20) if 0 else (252,60)]),2,4,.4),(180,190,110)
H2_=('#6f9a4a','#98c06a','#e8f4c0')
def fecondation():
    im=ciel('crepuscule',(140,120),110)
    def pis(c): c.fill(s3(chaikin([(96,34),(108,24),(130,28),(150,24),(162,34),(150,46),(144,60),(144,110),(178,140),(184,190),(160,232),(130,240),(100,232),(76,190),(82,140),(116,110),(116,60),(108,46),(96,34)],3)),'#6cae58')
    im=put(im,pis,5,10,.44); im=put(im,lambda c:c.fill(s3(chaikin([(130,130),(164,146),(170,188),(150,220),(130,226),(110,220),(90,188),(96,146),(130,130)],3)),'#dff0c0'),3,6,.34); im=put(im,lambda c:c.fill(s3(chaikin([(130,146),(156,160),(158,188),(130,212),(102,188),(104,160),(130,146)],3)),'#fbf6e4'),3,6,.34)
    def tub(c): boule(c,130,18,10,'#f0b52e'); [c.circ(((130+7*math.cos(t))*S,(18+7*math.sin(t))*S),1.6*S,'#c9861a') for t in np.linspace(0,5.6,8)]; boule(c,106,22,7.6,'#f0b52e'); c.line(s3(chaikin([(130,26),(127,60),(133,100),(128,130),(130,158)],3)),'#fbe08a',7); [boule(c,x,y,3,'#d8483a') for x,y in ((130,120),(129,134))]
    im=put(im,tub,2,5,.4)
    def sac(c): boule(c,130,170,6,'#e88a5a'); [boule(c,x,166,4,'#e8c8b0') for x in (118,142)]; [boule(c,x,186,5,'#6f9fd8') for x in (125,136)]; [boule(c,x,202,3.6,'#c9b8a0') for x in (120,130,140)]
    im=put(im,sac,1,3,.3)
    def graineg(c): c.fill(s3(chaikin([(286,150),(318,164),(326,200),(306,232),(272,232),(250,200),(256,164),(286,150)],3)),'#a86a4a'); c.fill(s3(chaikin([(286,158),(312,170),(318,200),(302,225),(274,225),(258,200),(263,170),(286,158)],3)),'#f8ecd0'); feuille(c,(286,218),-90,30,9,'ovale','#8cc06a','#b4dc84','#e8f8b8',veins=0); [feuille(c,(286,194),-90+s_*18,24,7,'petale','#8cc06a','#b4dc84','#e8f8b8',veins=0) for s_ in (-1,1)]
    im=put(im,graineg,4,8,.42); im=put(im,lambda c:fleche(c,((188,180),(216,168),(244,182)),'#f0c56b',6),3,6,.38)
    return put(im,nums([(164,16,(140,17)),(88,84,(128,84)),(188,112,(133,128)),(60,160,(125,170)),(60,206,(124,187)),(338,150,(306,176))]),2,4,.4),(130,176,120)
def abc():
    im=ciel('ete',(180,120),104); K=('#5fae6a','#e58fb4','#f0b52e','#8a5ac0')
    def bandes(c):
        for x,w,y,col,t in ((42,136,30,'#6fae6c','A'),(110,136,58,'#e58fb4','B'),(178,140,30,'#8a6ad0','C')): c.fill(s3(chaikin([(x,y),(x,y-4),(x+4,y-4),(x+w-4,y-4),(x+w,y-4),(x+w,y),(x+w,y+16),(x+w,y+20),(x+w-4,y+20),(x+4,y+20),(x,y+20),(x,y+16),(x,y)],1)),col); txt(c,x+w/2,y+14.6,t,19,'#fff6e2')
    im=put(im,bandes,3,7,.4)
    def org(c):
        X=(76,144,212,284); y=118
        feuille(c,(X[0],y+16),-90,40,13,'ovale',*G2,veins=3); petale(c,(X[1],y+18),-90,46,19,'#d6598f','#f29abf','petale'); c.line(s3([(X[2],y+18),(X[2],y-14)]),'#fff0d8',4); [feuille(c,(X[2]+d,y-10),-90,17,5,'ovale','#e8a02a','#ffd24e','#fff0b0',veins=0) for d in (-4,4)]; feuille(c,(X[3],y+18),-90,38,13,'goutte','#6cae58','#8ecb72','#cfeea8',veins=0); boule(c,X[3],y-22,4.6,'#c9e88a')
        [c.line(s3([(x,86),(x,146)]),'#ffffff',1.6,.6) for x in (110,178,248)]
    im=put(im,org,3,6,.4)
    def fl(c,x,y,cs):
        for r,n,k in ((38,5,cs[0]),(30,5,cs[1]),(18,8,cs[2])):
            for i in range(n):
                a=-90+360*i/n+(36 if r==30 else 0)
                if k=='s': feuille(c,(x,y),a,r,r*.30,'ovale',*G2,veins=1)
                elif k=='p': petale(c,(x,y),a,r,r*(.40 if r>20 else .30),'#d6598f','#f29abf','petale')
                elif k=='e': e=np.array([x,y])+unit(r_(a))*r*.92; c.line(s3([(x,y),e]),'#fff0d8',2); c.circ((*s3(e),),3*S,'#f0b52e')
                else: feuille(c,(x,y),a,r*.8,r*.26,'goutte','#6cae58','#8ecb72','#cfeea8',veins=0)
        k=cs[3]; boule(c,x,y,7,'#8ecb72') if k=='c' else [petale(c,(x,y),60*i,10,4,'#e58fb4','#f8c0d6','petale') for i in range(6)]
    im=put(im,lambda c:(fl(c,70,204,'speC' .lower()),fl(c,180,204,'sppp'),fl(c,290,204,'ssCc'.lower())),4,8,.42)
    return put(im,nums([(76,156),(144,156),(212,156),(284,156),(126,232,(150,218)),(236,232,(260,218))],9.5),2,4,.4),(180,204,90)
def genomes():
    im=ciel('ete',(180,60),70); im=put(im,lambda c:c.fill(s3(bosse(232,4,3)),'#d8b46a'),3,8,.3)
    def epi_(c,x,y,h,n,cols,ar=0):
        c.line(s3([(x,y),(x,y-h)]),'#a8b86a',2.4)
        for i in range(n)[::-1]:
            yy=y-h*.40-i*h*.60/n
            for s_ in (-1,1): feuille(c,(x,yy),-90+s_*28,h*.60/n*2.0,h*.60/n*.62,'goutte',*cols,veins=0); (c.line(s3([(x+s_*4,yy-h*.6/n*1.4),(x+s_*(9+i*.4),yy-h*.6/n*1.4-ar)]),cols[1],1.2) if ar else None)
    A=('#b87a3a','#dca45a','#fbe0a8'); B_=('#8a9a4a','#b4c46a','#eef4c0'); D_=('#7a6a9a','#a896c4','#e8e0f4'); Z=('#c98a2a','#f0bc4a','#fff0b8')
    def ep(c): epi_(c,46,104,84,7,A,16); epi_(c,130,104,76,5,B_,14); epi_(c,88,214,86,8,Z,18); epi_(c,214,214,66,5,D_,8); epi_(c,306,196,112,10,Z,0)
    im=put(im,ep,3,6,.42)
    def chrom(c):
        def paire(x,y,k): [c.line(s3([(x+d,y-6),(x+d*1.3,y),(x+d,y+6)]),k,3.6) for d in (-2.6,2.6)]
        for x,y,L in ((46,118,'A'),(130,118,'B'),(88,228,'AB'),(214,228,'D'),(306,212,'ABD')):
            for i,k in enumerate(L): paire(x+(i-(len(L)-1)/2)*20,y,{'A':'#d8483a','B':'#3f8a50','D':'#6a4ab8'}[k])
        [txt(c,x,y,t,22,ENC) for x,y,t in ((88,72,'x'),(152,186,'x'))]; fleche(c,((88,120),(88,126),(88,132)),'#7a5a8a',5); fleche(c,((238,176),(256,164),(276,152)),'#7a5a8a',5)
    im=put(im,chrom,2,4,.3)
    return put(im,nums([(20,40),(158,40),(52,160),(186,168),(342,60)]),2,4,.4),(306,130,120)
def especes():
    im=ciel('nuit',(180,126),108); O='#c98a6a'
    def arbre(c):
        L=[((180,248),(180,214),10),((180,214),(74,160),7),((180,214),(230,176),8),((74,160),(40,92),5),((230,176),(150,120),6),((150,120),(112,72),4.6),((150,120),(176,72),4.6),((230,176),(290,126),6.4),((290,126),(244,72),4.6),((290,126),(322,72),4.6)]
        for a,b_,w in L: tige(c,(a,((a[0]+b_[0])/2+(b_[0]-a[0])*.22,(a[1]+b_[1])/2+8),b_),w,w*.8,O)
        [c.circ((x*S,y*S),5*S,'#ffe3a6') for x,y in ((180,214),(230,176),(150,120),(290,126))]
    im=put(im,lambda c:ell(c,284,96,72,70,'#5fa08d'),3,8,.3); im=put(im,arbre,3,7,.42)
    def bouts(c):
        q=(40,92); [feuille(c,q,-90+d,40,7,'cerf',*G2,veins=0) for d in (-24,0,24)]
        [feuille(c,(112,72),a,42,4.4,'epee',*G3,veins=0) for a in (-110,-90,-70)]; etoile6(c,112,34,13,0,'#8a5ac0','#b48ae0'); etoile6(c,176,48,17)
        soleil(c,322,48,18,((15,1,.14,'#f0ecf6','#ffffff'),),(.36,'#e09a22','#ffcf4a')); fver(c,244,50,17)
    im=put(im,bouts,3,6,.42)
    def dep(c): t=np.linspace(0,1,14); P=bez(np.array([214.,150]),np.array([196.,96]),np.array([224.,60]),t); [c.line(s3([P[i],P[i+1]]),'#ffe3a6',3) for i in range(0,12,2)]; fleche(c,(P[10],P[12],P[13]+[2,-2]),'#ffe3a6',4)
    return put(im,nums([(204,232,(182,215)),(346,152,(330,134)),(212,40,(228,48)),(20,170,(74,160))]),2,4,.4),(284,92,130)
def hormones():
    im=ciel('ete',(54,48),44); im=terre(im,204,pas=(0,24,44)); im=put(im,lambda c:soleilp(c,54,48,20),3,7,.3)
    def l1(c):
        racines(c,170,206,40,n=6,w=6,sd=2); q=tige(c,((170,208),(186,140),(134,60)),8,5,T_)
        for j,s_,l in ((7,-1,48),(12,1,50),(18,-1,44),(23,1,44),(29,-1,36),(33,1,34)): feuille(c,q[j],di(q,j)+s_*62,l,l*.34,'ovale',*G2,veins=4)
        [feuille(c,q[39],di(q,39)+d,20,6.4,'ovale','#8cc06a','#b4dc84','#e8f8b8',veins=0) for d in (-24,0,24)]
        tige(c,((300,20),(300,34),(296,48)),4,3,'#8a6a4a'); [ (feuille(c,(298,46),a,50,12,'ovale',k,mix(k,'#ffffff',.18),mix(k,'#ffffff',.5),veins=0,cv=.5)) for a,k in ((60,'#8fb84a'),(84,'#e8c83a'),(108,'#f0b52e'))]
        q2=tige(c,((258,206),(260,150),(258,96)),5,3.4,T_); [feuille(c,q2[j],-90+s_*66,24,9,'ovale',*G3,veins=2) for j,s_ in ((6,-1),(6,1),(20,-1),(20,1),(36,-1),(36,1))]; q3=tige(c,((314,206),(314,196),(314,184)),5,3.4,T_); [feuille(c,q3[j],-90+s_*66,24,9,'ovale',*G3,veins=2) for j,s_ in ((6,-1),(6,1),(20,-1),(20,1),(36,-1),(36,1))]
    im=put(im,l1,3,6,.42)
    def sig(c): [boule(c,x,y,3.4,'#e0486a','#ffd8e0') for x,y in ((140,70),(148,80),(155,92),(161,104),(166,118))]; [boule(c,x,y,3.2,'#4f7fd8','#dfe8ff') for x,y in ((170,236),(168,222),(174,196),(176,180))]; [boule(c,x,y,3.2,'#8a5ac8','#ecdcff') for x,y in ((260,180),(261,160),(260,136),(259,116))]; [c.circ((x*S,y*S),4*S,'#fff0b0',.9) for x,y in ((330,70),(342,86),(332,100),(262,62),(266,82))]
    im=put(im,sig,1,3,.3)
    def st(c):
        c.fill(rect(10,120,90,90),'#5fa56c'); [c.fill(s3(chaikin([(56+s_*1,142),(56+s_*13,150),(56+s_*15,166),(56+s_*13,182),(56+s_*1,190),(56+s_*2,166),(56+s_*1,142)],2)),'#a6d98a') for s_ in (-1,1)]; [boule(c,x,y,3.6,'#f0903a','#ffe8c8') for x,y in ((30,150),(34,176),(80,158),(78,182))]
    im=fenetre(im,56,166,34,'#5fa56c',st)
    return put(im,nums([(168,42,(146,74)),(286,170,(266,160)),(132,228,(166,226)),(18,132),(340,122,(332,102))]),2,4,.4),(152,96,130)
RECETTES=planches3.RECETTES; RECETTES.clear(); RECETTES.update({'ruses':ruses,'voleuses':voleuses,'chimie':chimie,'cellule':cellule,'tissus':tissus,'calvin':calvin,'carbone':carbone,'fecondation':fecondation,'abc':abc,'genomes':genomes,'especes':especes,'hormones':hormones})
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p: print(p.map(rendre_p,sys.argv[1:] or list(RECETTES),chunksize=1))
