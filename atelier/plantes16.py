"""Peu communes de Toulouse, cartes 348 à 377. Lancer à la racine."""
import plantes15
from plantes15 import *

RECETTES=plantes15.RECETTES
RECETTES.clear()

def trait16(c,p,z,col='#99b675',w=2):
    c.line(s3([p,z]),col,w)

def rayon16(p,a,L):
    return np.asarray(p)+unit(r_(a))*L

@carte('petroselinum-crispum','mur','hiver')
def persil():
    F=((171,127,72),(89,216,54),(272,223,52))
    def vert(c):
        pieds(c,[(x,y+r*.73) for x,y,r in F],w=6)
        for i,(a,l) in enumerate(((-137,140),(-44,141),(-115,208),(-66,202),(-90,236),(-156,107),(-26,112),(-99,116))):
            p=rayon16(B0,a,l);trait16(c,B0,p,'#8dc463',5)
            for d in (-56,56,0):
                pinnee(c,p,a+d,57,2,30,*KV[i%2],kind='lobe3',crn=.14,k=6,ratio=.51,tk=1.1)
    def ombrelles(c):
        for x,y,r in F:
            for j in range(15):
                u=math.sqrt((j+.4)/15);p=V(x+r*u*math.cos(j*2.4),y+r*.4*u*math.sin(j*2.4))
                trait16(c,(x,y+r*.73),p,'#c8d77c',1.8)
                noeud15(c,p,r*.18,10,('#eae98b','#fff5a4','#bfce57'))
    return vert,ombrelles

@carte('artemisia-campestris','colline','ete')
def armoise_champs():
    Q=[]
    def vert(c):
        Q.extend(pieds(c,[(173,111),(94,194),(258,172),(209,240)],w=6,col='#a65d50'))
        for i,q in enumerate(Q):
            for j in range(3,27,3):
                d=1 if j%2 else -1
                pinnee(c,q[j],-90+d*51,81-j*1.6,3,36-j*.77,*KC[j%2],kind='lance',ratio=.10)
    def fleurs(c):
        for q in Q:
            for j in range(22,40,2):
                d=1 if j%4 else -1
                p=q[j];e=rayon16(p,-90+d*43,46-(j-22)*1.8)
                trait16(c,p,e,'#bc805d',2.4)
                for k in range(3):
                    x,y=p+(e-p)*(.45+.28*k)
                    boule(c,x,y,6,'#a4a358');boule(c,x,y+3,3,'#ebc172')
    return vert,fleurs

def bromes16(long):
    Q=[]
    def vert(c):
        touffe(c,B0,15,144,6,KB)
        for i,(x,y) in enumerate(((175,139),(108,260),(237,238))):
            q=chaume(c,[B0,(x+34,385),(x-25,210), (x,y)],5,L=104,R=6)
            Q.append(q)
            if long:poils(c,q,32,5,'#fffada',1.2)
    def panicules(c):
        for i,q in enumerate(Q):
            for j in range(25,40,2):
                d=1 if j%4==1 else -1
                z=q[j]+V(d*(38-(j-25)*1.6),-34)
                tige(c,[q[j],z+V(-d*11,-17),z],2.7,1.8,'#b3bb79')
                if long:
                    epil(c,z,90-d*20,53,4.2,6,PA,ar=57,arc='#ffdf99',ev=16,aw=1.35)
                else:
                    epil(c,z,90-d*32,56,7.8,9,('#98aa5d','#ced889','#f3e4af'),ev=13)
    return vert,panicules

@carte('bromus-diandrus','ville','crepuscule')
def brome_deux():return bromes16(True)

@carte('bromus-catharticus','canal','aube')
def brome_purgatif():return bromes16(False)

@carte('arundo-donax','canal','nuit')
def canne():
    F=((166,99,1),(95,181,.74),(253,150,.84))
    def chaumes(c):
        for i,q in enumerate(pieds(c,[(x,y+122*k) for x,y,k in F],w=12,col='#cea762')):
            for j in range(4,40,5):
                d=1 if j%2 else -1
                trait16(c,q[j]-V(6,0),q[j]+V(6,0),'#755b4d',3)
                feuille(c,q[j],-90+d*47,(139-.8*j)*F[i][2],13,'epee',*KC[j%2],cv=d*.9,veins=0)
    def bouquet(c):
        for x,y,k in F:
            for i in range(-10,11):
                p=V(x,y+123*k);a=-90+i*2.6
                l=(141-abs(i)*5-14*(i%3))*k
                petale(c,p,a,l,4.7,("#bc8474","#f6d2b0")[i%2],"#ffe1b3",'lance',crn=.22,k=16)
                trait16(c,p,rayon16(p,a,l*1.07),"#fff5ce" if i%2 else "#d89462",1.3)
    return chaumes,bouquet

@carte('eleocharis-palustris','canal','hiver')
def scirpe_marais():
    F=[(x,y) for x,y in zip((54,84,108,149,179,210,239,276,302),(294,201,333,157,256,106,362,193,262))]
    def t(c):
        for i,(x,y) in enumerate(F):
            b=V(180+(x-180)*.65,524)
            tige(c,[b,(x+(-1)**i*13,381),(x,y+40)],8,6,('#5ca485','#418974')[i%2])
            petale(c,b,-90+(x-180)*.05,86,6,'#934b42','#d77c60','lance')
    def epis(c):
        for x,y in F:
            epil(c,V(x,y+43),-90,44,8,11,('#784849','#ad684a','#efbb85'))
            for j in range(8):
                d=(-1)**j;p=V(x+6*d,y+5+j*4);z=p+V(d*6,7)
                trait16(c,p,z,'#fff5cd',1.2);boule(c,*z,2,'#ffecb3')
    return t,epis

@carte('juncus-bufonius','colline','aube')
def crapauds():
    D=[]
    def joncs(c):
        touffe(c,B0,19,162,3.8,KA)
        for a,L in ((-114,245),(-76,280),(-96,360),(-60,190),(-125,159)):
            q=tige(c,[B0,rayon16(B0,a,112),rayon16(B0,a,L)],6,3,'#90a349')
            petale(c,B0,a,L*.4,5,'#ac5844','#dd9272','lance')
            for j in (20,27,34,39):
                p=q[j];z=rayon16(p,-90+(-1)**j*29,68)
                trait16(c,p,z,w=2.7)
                D.extend((z,p*.46+z*.54))
    def capsules(c):
        for p in D:
            for a in (-111,-69,-90):petale(c,p,a,26,4,'#7d8736','#c7c865','lance')
            boule(c,*rayon16(p,-90,10),6,'#a07642')
    return joncs,capsules

@carte('paspalum-distichum','canal','ete')
def paspale():
    F=((171,226,1),(262,313,.74),(86,332,.7))
    def t(c):
        touffe(c,B0,15,131,8,KA)
        chau(c,F,w=6,noeuds=(.21,.57),L=112,R=9,x0=.72)
    def duo(c):
        for x,y,k in F:
            for d in (-1,1):
                a=-90+24*d;e=rayon16((x,y),a,141*k)
                trait16(c,(x,y),e,'#adba64',5*k)
                for j in range(18):
                    p=rayon16((x,y),a,7.4*j*k)
                    petale(c,p,a+d*(12+j%2*23),18*k,5*k,'#7d983f','#c6d55e','ovale')
                    if j%3:boule(c,*rayon16(p,a+d*81,9*k),3*k,'#573954')
    return t,duo

@carte('lamium-hybridum','mur','crepuscule')
def hybride():
    Q=[]
    def t(c):
        Q.extend(pieds(c,[(177,147),(96,243),(264,266)],w=8,col='#b47672'))
        for i,q in enumerate(Q):
            for j in (6,15,23,31,38):
                for d in (-1,1):
                    a=-90+d*(93-j*.95);p=rayon16(q[j],a,24)
                    trait16(c,q[j],p,'#b98482',4)
                    feuille(c,p,a,69-j*.66,36-j*.32,'lobe3',*KA[i%2],crn=.28,k=5)
    def f(c):
        for q in Q:
            for j in (30,36,39):
                for d in (-1,1):flam(c,*q[j],d,1.27)
    return t,f

def lins16(champ):
    F=((174,153,67),(97,251,43),(269,223,46),(250,352,32)) if champ else ((135,155,48),(70,261,32),(225,215,41),(284,300,34),(168,331,28))
    def t(c):
        for i,(x,y,r) in enumerate(F):
            b=V(176,418) if champ and i else V(180+(x-180)*.42,524)
            q=tige(c,[b,(b[0]+(x-b[0])*.25,(b[1]+y)/2),(x,y)],4.6,2.4,'#86ac66')
            alt(c,q,range(1,34,4),67 if champ else 51,6 if champ else 4,'lance',KC,ec=34,veins=0)
            p=q[25];z=p+V(31,-31);trait16(c,p,z)
            boule(c,*z,10 if champ else 7,'#a9b467')
            for d in (-26,0,26):petale(c,z,d-90,12,2,'#548c60','#7cac69','lance')
    def fleurs(c):
        for i,(x,y,r) in enumerate(F):
            a,b=('#4272d2','#81baf9') if champ else ('#9299e2','#c0d8ff')
            fleur5(c,x,y,r,.45,a,b,-98+i*21,co='#fffadc',nerv='#5152a6')
            for j in range(5):boule(c,*rayon16((x,y),72*j,r*.18),3,'#faca56')
    return t,fleurs

@carte('linum-usitatissimum','colline','braise')
def cultive16():return lins16(True)

@carte('hibiscus-syriacus','mur','aube')
def althea():
    F=((166,182,96),(264,322,59),(85,381,47))
    def t(c):
        for i,q in enumerate(pieds(c,F,w=12,col='#88513f')):
            alt(c,q,range(4,31,7),96 if not i else 61,43 if not i else 28,'lobe3',KA,crn=.14,k=9)
            p=q[24];e=p+V(-27,-58)
            trait16(c,p,e,w=4)
            petale(c,e,-120,48,14,'#dc648c','#fca7be')
            for a in (-158,-123,-91):petale(c,e,a,26,7,'#5d884a','#8db95d','lance')
    def corolles(c):
        for x,y,r in F:
            for j in range(5):
                a=-84+j*72
                petale(c,(x,y),a,r,r*.49,'#ee91bc','#ffd5dd','petale',cv=.23,crn=.026,k=14)
                petale(c,(x,y),a,r*.38,r*.15,'#9b1850','#c63568','petale')
                for k in (-9,0,8):trait16(c,rayon16((x,y),a+k,r*.27),rayon16((x,y),a+k+4,r*.62),'#de608d',1.5)
            p=V(x+r*.26,y-r*.32)
            trait16(c,(x,y),p,'#fff2bf',r*.088)
            noeud15(c,p,r*.115,14,('#ffd76e','#fff9de'))
            for a in range(-96,33,32):boule(c,*rayon16(p,a,r*.14),r*.034,'#f3a955')
    return t,corolles

@carte('najas-marina','canal','hiver')
def naiade():
    Q=[]
    def t(c):
        for i,(x,y) in enumerate(((156,110),(281,203),(79,261),(217,307))):
            q=tige(c,[B0,(x+36,391),(x-34,277),(x,y)],8,4,'#699567')
            Q.append(q)
            for j in range(6,39,2):
                d=(-1)**(j//2)
                petale(c,q[j],-90+d*58,13,3,'#82b470','#cede67','lance')
    def dents(c):
        for q in Q:
            for j in (6,17,28,38):
                for a in (-136,-48):
                    p=q[j];l=90-j
                    feuille(c,p,a,l,9,'lance',*KC[j%2],veins=0)
                    for d in (-1,1):
                        for i in range(1,6):
                            z=rayon16(rayon16(p,a,l*i/7),a+d*90,6)
                            petale(c,z,a+d*43,11,2.8,'#5e9970','#c3db71','lance')
                boule(c,*q[j],5,'#ada356')
    return t,dents

def dentelle16(c,q):
    for j in range(4,25,4):
        for d in (-1,1):
            pinnee(c,q[j],-90+d*60,79-j,4,43-j,*KA[(j//4)%2],kind='lance',ratio=.078)

@carte('consolida-ajacis','ville','braise')
def ajacis():
    Q=[]
    def t(c):
        Q.extend(pieds(c,[(174,104),(87,221),(263,202)],w=6))
        for q in Q:dentelle16(c,q)
    def epi(c):
        for i,q in enumerate(Q):
            for j in range(22,40,3):
                d=(-1)**j;p=q[j];r=(41-j*.44)*(1-i*.11)
                z=p+V(d*r,-9)
                trait16(c,p,z,w=3)
                petale(c,z,-90-d*57,r*1.95,r*.24,'#5343a7','#a685f8','lance',cv=-d*.35)
                fleur5(c,*z,r,.42,'#513caf','#a376f6',-90+d*13,co='#372175')
                for a in (-122,-56):petale(c,z,a,r*.52,r*.19,'#dad0ff','#efeaff','petale')
    return t,epi

def resedas16(jaune):
    F=((175,108),(100,210),(255,192),(74,316),(274,304)) if jaune else ((139,176),(232,210),(79,309),(278,329))
    Q=[]
    def vert(c):
        Q.extend(pieds(c,F,w=5))
        for i,q in enumerate(Q):
            if jaune:
                for j in range(4,24,4):
                    pinnee(c,q[j],-90+(-1)**(j//4)*59,61,2,34,*KA[i%2],kind='lance',ratio=.18)
            else:alt(c,q,(5,10,16,22),76,21,'spatule',KB,crn=.06,k=4)
    def grappes(c):
        for i,q in enumerate(Q):
            for j in range(23,40):
                d=(-1)**j;p=q[j];r=14-(j-23)*.45
                z=p+V(d*(r*1.8-4*(j%3)), -9)
                trait16(c,p,z)
                if j<27:
                    petale(c,z,70 if not jaune else -82,22,9,'#94b646','#c8d376','tronque')
                    continue
                ca,cb=('#f2ce31','#fff184') if jaune else ('#f2e6ce','#fffefa')
                for a in range(0,360,60):
                    for h in (-12,12):petale(c,z,a+h,r if a>180 else r*.6,r*.15,ca,cb,'spatule')
                noeud15(c,z,r*.48,6,('#e38554','#be5f39','#ffe3a6'))
    return vert,grappes

@carte('reseda-lutea','mur','crepuscule')
def reseda_jaune():return resedas16(True)

@carte('reseda-phyteuma','canal','ete')
def reseda_raiponce():return resedas16(False)

@carte('solanum-villosum','ville','nuit')
def morelle_jaune():
    F=((167,170),(85,292),(270,276),(198,375))
    Q,t=tiges15(F,KB,6,kind='ovale',L=88,R=35,js=(4,13,21,30),crn=.11,k=4)
    def fruits(c):
        for j,(x,y) in enumerate(F):
            for i in range(3):
                z=V(x+(i-1)*38,y+34*(i%2))
                tige(c,[(x,y),(x+(i-1)*40,y-54),z],3.7,2.6,'#89b051')
                if j in (0,2):
                    fleur5(c,*z,31,.21,'#dfdcff','#ffffff',-90+i*25,'lance')
                    for a in (68,90,112):petale(c,z,a,14,3,'#f5a217','#ffe35b','lance')
                else:
                    boule(c,z[0],z[1]+18,20,('#f14b1a','#ff9318','#ff6513')[i])
                    for a in (29,86,151):petale(c,z,a,14,4,'#518341','#9acc5c','lance')
    return t,fruits

@carte('vinca-minor','colline','nuit')
def petite_pervenche():
    F=((168,167,61),(77,287,42),(263,260,51),(188,365,37))
    def t(c):
        for i,q in enumerate(pieds(c,F,w=5)):
            paires(c,q,(5,14,23,31,38),73,21,'ovale',KC,ec=68,veins=2)
        for d in (-1,1):
            q=tige(c,[B0,(180+d*121,505),(180+d*135,393)],5,3,'#81a565')
            paires(c,q,(13,24,36),39,14,'ovale',KA)
    def moulins(c):
        for x,y,r in F:
            for a in range(0,360,72):
                petale(c,(x,y),a,r,r*.38,'#6152d6','#a596ff','tronque',cv=.54)
                petale(c,(x,y),a,r*.34,r*.08,'#dcd7ff','#ffffff','lance')
            boule(c,x,y,r*.105,'#322366')
    return t,moulins

@carte('centaurea-nigra','colline','aube')
def noire():
    F=((177,164,58),(90,259,40),(262,306,43))
    Q,t=tiges15(F,KC,6,kind='lance',L=91,R=18,js=(4,10,17,25,33))
    def tetes(c):
        for x,y,r in F:
            ell_(c,x,y+r*.48,r*.66,r*.64,'#482a3b')
            for j in range(4):
                for i in range(-2,3):
                    p=V(x+i*r*.21,y+r*(.92-.225*j))
                    petale(c,p,-90,r*.36,r*.14,'#442e40','#785267','ovale')
                    for a in range(-145,-24,24):trait16(c,p,rayon16(p,a,r*.32),'#b58679',1.2)
            for i in range(45):
                p=V(x+r*.47*math.cos(2.4*i),y+r*.12*math.sin(2.4*i))
                a=-90+(p[0]-x)*76/r
                e=rayon16(p,a,r*(.66+.09*(i%5)))
                trait16(c,p,e,'#bc4a96',4)
                for d in (-18,0,18):petale(c,e,a+d,r*.23,2,'#e168c1','#ffaff0','lance')
    return t,tetes

def salsifis16(violet):
    F=((173,179,73),(96,310,47),(259,268,48)) if violet else ((145,180,69),(256,240,54),(99,364,42))
    def t(c):
        touffe15(c,.83,KG)
        for q in pieds(c,F,w=7):
            alt(c,q,(5,13,22),115,8,'epee',KG,ec=34,cv=.64,veins=0)
            petale(c,q[26],di(q,36),np.linalg.norm(q[-1]-q[26]),13 if violet else 17,'#579e70','#98bc75','spatule')
    def capitules(c):
        for x,y,r in F:
            for a in range(-90,270,36):
                petale(c,(x,y),a,r*1.44,r*.105,'#458665','#93bf78','lance')
            lay=((18,1,.11,'#823990','#df69c4'),(13,.68,.11,'#612661','#a34d94')) if violet else JAUNE
            soleil(c,x,y,r,lay,(.32,'#512447' if violet else '#dc8d1c','#ffda59'),'tronque')
    return t,capitules

@carte('tragopogon-porrifolius','ville','ete')
def salsifis_blanc():return salsifis16(True)

@carte('tragopogon-dubius','canal','crepuscule')
def douteux():return salsifis16(False)

@carte('cardamine-pratensis','canal','aube')
def cardamine_pres():
    F=((161,155,40),(237,131,31),(104,215,34),(213,225,38),(285,236,27),(87,302,26))
    def t(c):
        for i,q in enumerate(pieds(c,F,w=4)):
            if i%2:pinnee(c,q[16],-139 if i==5 else -44,70,4,36,*KC[i%2],kind='lance',ratio=.18)
        for i,a in enumerate((-151,-31,-126,-54,-99)):
            pinnee(c,B0,a,126,4,26,*KA[i%2],kind='ovale',ratio=.61,tk=1.55)
    def croix(c):
        for i,(x,y,r) in enumerate(F):
            for a in range(i*23,360+i*23,90):
                petale(c,(x,y),a,r,r*.44,'#e1c0ed','#fff0ff','petale')
                trait16(c,(x,y),rayon16((x,y),a,r*.75),'#b57db1',1.3)
            noeud15(c,(x,y),r*.23,6,('#efc435','#ffed95'))
    return t,croix

def oeillets16(mode):
    coucou=mode=='coucou';points=mode=='armeria'
    F=((178,154,54),(83,251,43),(263,226,41),(150,343,34)) if coucou else ((148,183,42),(254,266,38),(100,332,30))
    def vert(c):
        touffe(c,B0,12,126,7 if coucou else 4,KB)
        for q in pieds(c,F,w=4.5):
            paires(c,q,(8,17,26),71,9 if coucou else 5,'lance',KA,ec=32,veins=0)
            if points:poils(c,q,50,5,'#ffecbe',1)
            if not coucou:
                for a in range(-130,-40,15):
                    petale(c,q[-1],a,82 if points else 63,6 if points else 11,* (('#60954f','#adc15d') if points else ('#783f36','#b96b44')),'lance')
    def fleurs(c):
        for x,y,r in F:
            for j in ([0] if coucou else [-1,1,0]):
                p=V(x+j*r*.83,y-abs(j)*r*1.08);l=r if not j else r*.73
                if j:trait16(c,(x,y),p,'#815b38',4)
                for a in range(-95,265,72):
                    if coucou:
                        petale(c,p,a,l*.52,l*.14,'#bb478c','#fface2','spatule')
                        for d in (-30,-10,10,30):
                            petale(c,rayon16(p,a,l*.38),a+d,l*(.68 if abs(d)<20 else .43),l*.071,'#e55eaa','#ffadda','lance')
                    else:
                        ca,cb=('#d454a5','#f992c4') if points else ('#ba145c','#f847a3')
                        petale(c,p,a,l,l*.36,ca,cb,'tronque',crn=.06,k=12)
                        for d in range(-14,17,7):
                            petale(c,rayon16(p,a+d,l*.78),a+d,l*.26,l*.068,ca,cb,'lance')
                        if points:
                            for d in (-14,1,13):boule(c,*rayon16(p,a+d,l*(.7 if d==1 else .53)),1.9,'#fff6fa')
                noeud15(c,p,l*.16,7,('#8d2957','#ffe3cc'))
    return vert,fleurs

@carte('dianthus-armeria','ville','nuit')
def armeria():return oeillets16('armeria')

@carte('lychnis-flos-cuculi','canal','nuit')
def coucou16():return oeillets16('coucou')

@carte('dianthus-carthusianorum','colline','ete')
def chartreux():return oeillets16('chartreux')

@carte('trifolium-arvense','colline','braise')
def lievre():
    F=((177,213,1),(88,269,.76),(260,252,.81),(235,370,.62))
    def t(c):
        for i,q in enumerate(pieds(c,F,w=6,col='#bd8d66')):
            for j in (6,15,24,31):
                d=-1 if (i+j)%2 else 1
                a=-90+d*51;p=rayon16(q[j],a,36)
                trefle(c,p,a,56-j*.5,10,KC[i%2],pet=q[j],ec=47,kind='ovale',veins=2)
    def pompons(c):
        for x,y,k in F:
            ell_(c,x,y-54*k,29*k,58*k,'#cd9278')
            for j in range(108):
                u=math.sin(j*2.4);d=-1 if u<0 else 1
                p=V(x+k*u*22,y-k*(j*.92+5))
                a=-90+u*69
                petale(c,p,a,21*k,6*k,'#d58a93' if j<60 else '#f7beac','#ffe6cf','lance')
                for m in (-14,0,14):trait16(c,p,rayon16(p,a+m,(23+j%6)*k),'#fff2e1',1)
    return t,pompons

@carte('centaurium-erythraea','colline','hiver')
def erythree():
    F=((180,141),(121,178),(231,180),(84,144),(277,145),(73,249),(214,246),(153,234),(282,243))
    def vert(c):
        rosette(c,B0,126,26,'spatule',KA,(-155,-27,-131,-53,-103,-80))
        q=pieds(c,[(180,258)],w=7)[0]
        paires(c,q,(8,20,33),63,16,'ovale',KB)
        for i,(x,y) in enumerate(F):
            b=q[27] if i>4 else q[36];p=V((x+b[0])*.5,y+61)
            tige(c,[b,p,(x,y)],4,2.7,'#88b358')
            for d in (-1,1):petale(c,(x,y+41),-90+d*22,34,6,'#49823d','#91bd67','lance')
    def f(c):
        for i,(x,y) in enumerate(F):
            fleur5(c,x,y,32 if i%3==0 else 27,.31,'#df4986','#ff98b7',i*25,'ovale',co='#fff3c1')
            noeud15(c,(x,y),6,5,('#f2a733','#ffe05c'))
    return vert,f

@carte('linum-bienne','colline','aube')
def lin_bisannuel():return lins16(False)

@carte('nigella-damascena','ville','nuit')
def damas():
    F=((160,178,66),(263,299,42),(88,339,37))
    def t(c):
        for q in pieds(c,F,w=5):dentelle16(c,q)
        for x,y,r in F:
            for a in range(-90,270,30):
                pinnee(c,V(x,y),a,r*1.3,4,r*.39,*KC[a%4//2],kind='lance',ratio=.075)
    def bleu(c):
        for x,y,r in F:
            fleur5(c,x,y,r,.44,'#4e71c0','#8cceff',nerv='#3e579c')
            fleur5(c,x,y,r*.79,.39,'#759bec','#cee7ff',-54)
            for a in range(0,360,18):
                p=rayon16((x,y),a,r*.45)
                trait16(c,(x,y),p,'#363457',2);boule(c,*p,r*.05,'#382741')
            for a in range(0,360,72):petale(c,(x,y),a,r*.32,r*.065,'#54816a','#bee5a0','lance',cv=.6)
    return t,bleu

@carte('agrimonia-eupatoria','canal','crepuscule')
def aigremoine():
    Q=[]
    def t(c):
        Q.extend(pieds(c,[(166,98),(100,199),(258,162)],w=6))
        for i,q in enumerate(Q):
            poils(c,q,63,5,'#dcd7a8',1.2)
            for j in (4,10,16):
                a=-90+(-1)**(j//2+i)*61
                pinnee(c,q[j],a,94-j,4,29,*KA[i%2],kind='ovale',ratio=.38,crn=.13,k=7)
                pinnee(c,q[j],a,81-j,3,13,*KB[i%2],kind='ovale',ratio=.37,tk=.1)
    def bouquets(c):
        for q in Q:
            for j in range(19,40):
                p=q[j]+V((-1)**j*(12 if j<36 else 5),0)
                trait16(c,q[j],p)
                if j<25:
                    boule(c,*p,8,'#a58a4c')
                    for a in range(18,170,23):
                        z=rayon16(p,a,15);trait16(c,p,z,'#dbad6c',1.6);trait16(c,z,z+V(2,-3),'#dbad6c',1.6)
                elif j<37:fleur5(c,*p,18-(j-25)*.46,.41,'#ffc01b','#fff571',j*18,co='#e78923')
                else:boule(c,*p,7,'#cad462')
    return t,bouquets

@carte('cruciata-laevipes','colline','aube')
def croisette():
    Q=[]
    def vert(c):
        Q.extend(pieds(c,[(182,125),(87,205),(266,235)],w=6))
        for q in Q:
            poils(c,q,60,6,'#ffedb9',1.4)
            for j in range(5,40,7):
                for a in (-171,-9,-126,-54):
                    p=q[j];L=65-j*.56
                    feuille(c,p,a,L,L*.36,'ovale',*KV[j%2],veins=0)
                    for d in (-1,1):trait16(c,p,rayon16(p,a+d*17,L*.82),'#c4da85',1.1)
    def f(c):
        for q in Q:
            for j in range(12,40,7):
                for i in range(-2,3):
                    p=q[j]+V(i*14,9+8*(i%2))
                    trait16(c,q[j],p)
                    for a in range(0,360,90):petale(c,p,a+i*27,11,4,'#eeb01a','#fff369','lance')
                    boule(c,*p,2,'#ac7929')
    return vert,f

if __name__=='__main__':
    from multiprocessing import Pool
    cv2.setNumThreads(1)
    with Pool(2) as pool:print(pool.map(rendre,sys.argv[1:] or list(RECETTES),chunksize=1))
