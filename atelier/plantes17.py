"""Vingt peu communes, cartes 378 à 397. Lancer à la racine du Grimoire."""
import plantes16
from plantes16 import *

RECETTES=plantes16.RECETTES
RECETTES.clear()

@carte('acanthus-mollis','mur','crepuscule')
def acanthe():
    Q=[]
    def vert(c):
        Q.extend(pieds(c,[(187,94),(95,202)],w=11,col='#9a806f'))
        for i,(a,l) in enumerate(((-94,210),(-123,211),(-55,223),(-141,166),(-34,168),(-112,138),(-74,149))):
            feuille(c,B0,a,l,l*.31,'senecon',*KC[i%2],veins=7,k=5,cv=(a+90)*.005)
    def epi(c):
        for i,q in enumerate(Q):
            for j in range(19,40,2):
                k=(1.34-j*.017)*(1-i*.27);d=(-1)**(j//2)
                p=q[j];a=-90+d*57
                petale(c,p,a,64*k,17*k,'#664164','#996080','lance',crn=.12,k=5)
                z=rayon16(p,a,24*k)
                for h in (-29,0,29):
                    petale(c,z,90-34*d+h,k*33,k*10,'#e5d6e8','#fff8e9','petale')
                petale(c,p,a+d*17,44*k,11*k,'#784675','#b679a0','goutte')
                trait16(c,p,rayon16(p,a+d*17,55*k),'#e0ad93',1.4)
    return vert,epi

@carte('alisma-lanceolatum','canal','nuit')
def fluteau():
    F=[]
    def vert(c):
        q=pieds(c,[(166,117)],w=6)[0]
        for j in (20,27,34):
            for i in (-2,2,-1,1):
                p=q[j];a=-90+31*i+j%6;z=rayon16(p,a,(136-j*2.6)*(.75 if abs(i)==1 else 1))
                trait16(c,p,z,w=3)
                for d in (-57,6,53):
                    e=rayon16(z,a*.67-33+d,35+(d+j*i)%17)
                    trait16(c,z,e,w=1.8);F.append(e)
        F.append(q[-1])
        for i,a in enumerate((-135,-44,-111,-67,-97,-78)):
            p=rayon16(B0,a,81)
            feuille(c,p,a,126+i%3*13,23,'lance',*KC[i%2],pet=B0,veins=0)
            for d in (-1,1):
                tige(c,[p,rayon16(p,a+d*23,69),rayon16(p,a,122)],1.5,.9,'#b2d8ab')
    def fleurs(c):
        for i,p in enumerate(F):
            if i%3==0:boule(c,*p,7,'#c7cd76');continue
            for a in range(i*41,360+i*41,120):
                petale(c,p,a,13+i%3*2,7,'#f2b1d1','#fff1ed','petale')
            noeud15(c,p,5,6,('#ffb238','#ffed82'))
    return vert,fleurs

@carte('commelina-communis','ville','ete')
def misere():
    F=((166,174,1),(82,284,.64),(257,265,.83),(221,385,.59))
    def t(c):
        for i,q in enumerate(pieds(c,F,w=8)):
            for j in (5,13,22,32):
                p=q[j];d=(-1)**(i+j//4)
                boule(c,*p,6,'#a98057')
                feuille(c,p,-90+d*64,90-j*.66,18,'lance',*KA[i%2],veins=0,cv=d*.36)
                petale(c,p,-90,26,6,'#508450','#8dc769','lance')
    def f(c):
        for x,y,k in F:
            p=V(x,y)
            feuille(c,p+V(-28,16)*k,18,92*k,30*k,'ovale',*KV[1],veins=0)
            petale(c,p,78,43*k,17*k,'#d7e7fa','#fffdf7','petale')
            for a in (-130,-51):
                z=rayon16(p,a,16*k)
                trait16(c,p,z,'#8bd7ff',5*k)
                petale(c,z,a,65*k,35*k,'#1756de','#4f9afa','petale')
            for d in (-1,1):
                z=p+V(d*21,57)*k
                tige(c,[p,p+V(d*7,74)*k,z],2.7,1.4,'#fff6bd')
                petale(c,z,160,14*k,5*k,'#97602c','#fdb034','ovale')
            for a in (-149,-82,-14):
                z=rayon16(p,a,17*k)
                trait16(c,p,z,'#fff796',2)
                for j in range(4):petale(c,z,90*j+a,9*k,3*k,'#ffb41c','#ffea3b','ovale')
    return t,f

@carte('pteridium-aquilinum','colline','braise')
def aigle():
    def fronde(b,a,l):
        def dessiner(c):
            z=rayon16(b,a,l)
            q=tige(c,[b,(b+z)*.5+V(-10,0),z],l*.022,2,'#b7b460')
            for j in range(16,39,4):
                n=(j-16)//4
                for d in (-1,1):
                    r=l*(.31-.047*n)
                    pinnee(c,q[j],a+d*(64-5*n),r,9-n,r*.21,*KA[(n+(d>0))%2],kind='ovale',ratio=.22,crn=.22,k=8,tk=1.1,cv=d*.31)
        return dessiner
    return [fronde(V(184,524),-90,419),fronde(V(143,524),-109,180),fronde(V(206,524),-69,207)]

@carte('leersia-oryzoides','canal','aube')
def leersie():
    Q=[]
    def t(c):
        touffe(c,B0,12,164,5,KV)
        for x,y in ((166,116),(107,229),(249,198)):
            q=chaume(c,[B0,(x+12,377),(x-22,198),(x,y)],5,noeuds=(.25,.44,.61),R=7,L=112,cols=H2)
            Q.append(q)
            for j in (10,17,24):
                for a in range(-150,-20,17):trait16(c,q[j],rayon16(q[j],a,10),'#efface',1.35)
    def fleurs(c):
        def grain(c,p,a):
            petale(c,p,a,19,4,'#a3b149','#dae87f','ovale')
            trait16(c,p,rayon16(p,a,18),'#fff2b6',1.3)
        for q in Q:panicule(c,q,24,40,3,49,43,grain,'#aeaf5e',n=(1,.76,.53,.32))
    return t,fleurs

@carte('salpichroa-origanifolia','mur','nuit')
def pampas():
    Q=[]
    def t(c):
        for i,x in enumerate((175,106,258)):
            q=tige(c,[B0,(x+66,431),(x-59,256),(x,111+89*bool(i))],6,3,'#9b9556')
            Q.append(q)
            alt(c,q,range(1,40,3),59,24,'ovale',KA,ec=74,dl=.022,veins=3)
    def cloches(c):
        for i,q in enumerate(Q):
            for j in (10,22,34):
                p=q[j];z=p+V(-21 if i==1 else 21,16)
                tige(c,[p,z-V(0,39),z],3,1.7,'#c2d376')
                if j==10 and i!=1:
                    ell_(c,z[0],z[1]+24,17,25,'#f9f2cc')
                else:
                    petale(c,z,90,44,16,'#dfddee','#fffef2','ovale')
                    for a in (43,90,137):petale(c,z+V(0,35),a,16,6,'#ddd8ef','#ffffef','lance')
                for a in (23,91,157):petale(c,z,a,15,4,'#6f9951','#abd36f','lance')
    return t,cloches

@carte('bidens-tripartita','canal','ete')
def tripartite():
    F=((174,146,34),(92,240,27),(263,237,25))
    def vert(c):
        q=pieds(c,F,w=7,col='#985347')[0]
        for j in (6,15,24,31):
            for d in (-1,1):
                a=-90+d*65;b=q[j];p=rayon16(b,a,28)
                petale(c,b,a,39,6,'#4e8d55','#82af5c','lance')
                for h in (-42,42,0):
                    feuille(c,p,a+h,114-j*1.6-22*bool(h),19-j*.18,'lance',*KA[j%2],crn=.18,k=8,veins=4)
    def fleurs(c):
        for x,y,r in F:
            for a in range(0,360,45):petale(c,(x,y),a,r*2.19,r*.25,'#588c4a','#a7c753','lance')
            noeud15(c,(x,y),r*.84,48,('#ab6915','#ea9b14','#ffdf49'))
    return vert,fleurs

@carte('onopordum-acanthium','ville','crepuscule')
def anes():
    F=((162,176,58),(265,286,40),(82,325,37))
    def t(c):
        for i,q in enumerate(pieds(c,F,w=11,col='#97ad92')):
            for j in range(3,29,4):
                d=(-1)**(j//4+i);a=-90+d*64
                for s in (-1,1):petale(c,q[j],-90+s*23,49,10,'#6da096','#b6cabc','lance',crn=.27,k=6)
                if i and d==(-1 if i==2 else 1):continue
                l=119-j*1.6
                feuille(c,q[j],a,l,34,'senecon',*KD[i%2],k=5)
                for h in (-1,1):
                    for n in range(1,5):
                        z=rayon16(rayon16(q[j],a,l*n/6),a+h*90,20)
                        petale(c,z,a+h*58,19,3,'#bfd0a1','#fff2c8','lance')
    def tetes(c):
        for x,y,r in F:
            chardon(c,x,y,r,'#ba3182','#f279c4',('#679785','#a4bca7'))
            for a in range(0,360,14):
                p=V(x,y+r*.35)
                if a<210 or a>330:petale(c,rayon16(p,a,r*.42),a,r*.48,r*.064,'#9db699','#fff6cb','lance')
            for j in range(30):
                p=V(x+r*.51*math.cos(j*2.4),y+r*(.79-j*.033))
                a=-90+(p[0]-x)*61/r
                petale(c,p,a,r*.36,r*.097,'#759486','#ebeed4','lance')
                trait16(c,p,rayon16(p,a,r*.44),'#f6ead0',1)
    return t,tetes

@carte('crepis-setosa','canal','hiver')
def crepide_soies():
    F=((187,139,49),(84,234,37),(262,222,39),(225,343,34),(123,316,26))
    def t(c):
        for i,q in enumerate(pieds(c,F,w=5)):
            alt(c,q,(5,13,21),84,18,'laiteron',KB,veins=3)
            poils(c,q,63,8,'#ffe9a8',1.5)
            for a in range(-130,-40,9):
                p=q[34];z=rayon16(p,a,47)
                trait16(c,p,z,'#9fa64c',5);trait16(c,z,rayon16(z,a,10),'#fff3b1',1.5)
    def f(c):
        for x,y,r in F:soleil(c,x,y,r,JAUNE,(.22,'#eca214','#ffed69'),'tronque')
    return t,f

@carte('lepidium-campestre','ville','aube')
def passerage():
    Q=[]
    def t(c):
        Q.extend(pieds(c,[(178,109),(89,216),(266,192)],w=6))
        for q in Q:
            alt(c,q,(4,9,15,20),70,27,'oreille',KC,crn=.09,veins=3)
            poils(c,q,31,5)
    def fruits(c):
        for q in Q:
            for j in range(21,40):
                d=(-1)**j;p=q[j];z=p+V(d*(43-j*.7),-16)
                trait16(c,p,z)
                if j<33:
                    a=-90+d*30
                    for h in (-17,17):petale(c,z,a+h,24,10,'#a4bf67','#ccdb87','ovale')
                    trait16(c,z,rayon16(z,a,22),'#689853',1.5)
                else:
                    for a in range(45,360,90):petale(c,z,a+j*25,14,6,'#f6eafa','#fffef4','petale')
                    boule(c,*z,3,'#f8b42d')
    return t,fruits

def triples17(c,q,k,velu):
    poils(c,q,45,5,'#fff2cd')
    for j in (5,13,22,32):
        d=(-1)**(j//5+k);a=-90+d*59;p=q[j];z=rayon16(p,a,33)
        trefle(c,z,a,39,14 if velu else 18,KB[k%2],pet=p,ec=67,kind='ovale' if velu else 'petale',crn=.06,k=8,veins=4)
        if velu:
            for h in (-67,0,67):
                for i in range(-39,40,9):
                    e=rayon16(z,a+h+i,40-abs(i)*.56)
                    trait16(c,e,rayon16(e,a+h+i,4),'#f4e3bf',1)

@carte('medicago-minima','colline','aube')
def petite_luzerne():
    F=((158,174),(93,285),(251,248),(205,341))
    def t(c):
        for i,q in enumerate(pieds(c,F,w=4,k=.64)):
            triples17(c,q,i,False)
    def f(c):
        for j,(x,y) in enumerate(F):
            if j in (0,2):
                for a in range(-151,34,41):
                    pois(c,*rayon16((x,y),a,28),21,a,('#ffc41b','#fff180'),('#efa416','#ffdf46'))
            else:
                boule(c,x,y,32,'#93a033')
                t=np.linspace(0,8*math.pi,170);r=32-t*1.14
                c.line(s3(np.stack([x+r*np.cos(t),y+r*np.sin(t)],1)),'#dcd66a',3)
                for a in range(0,360,16):
                    p=rayon16((x,y),a,27);z=rayon16(p,a,18)
                    tige(c,[p,z,rayon16(z,a+114,8)],4,1,'#e1dea1')
    return t,f

@carte('trifolium-striatum','ville','ete')
def strie():
    F=((172,157,42),(89,247,32),(271,282,30),(164,368,27))
    def t(c):
        for i,q in enumerate(pieds(c,F,w=6,col='#ba815e')):
            triples17(c,q,i,True)
            for a in (-155,-24):feuille(c,q[37],a,48,20,'ovale',*KA[i%2],veins=5)
    def f(c):
        for x,y,r in F:
            ell_(c,x,y,r*.76,r,'#ba695d')
            for j in range(48):
                a=j*2.4;u=math.sqrt((j+.5)/48)
                p=V(x+r*.71*u*math.cos(a),y+r*.83*u*math.sin(a))
                d=-90+43*u*math.cos(a)
                petale(c,p,d,r*.55,r*.15,'#af514e','#eb9673','ovale')
                for h in (-26,0,26):trait16(c,p,rayon16(p,d+h,r*.53),'#ffe3bd',1.1)
                if j%4:petale(c,rayon16(p,d,r*.38),d,r*.35,r*.15,'#ec91a3','#ffe8d9','petale')
    return t,f

@carte('vicia-bithynica','colline','hiver')
def bithynie():
    F=((174,143),(99,256),(245,311))
    def t(c):
        for i,q in enumerate(pieds(c,F,w=5)):
            for j in (7,16,25,34):
                d=(-1)**(i+j);a=-90+d*53
                p=q[j];z=rayon16(p,a,68)
                trait16(c,p,z,w=3)
                for h in (-1,1):
                    feuille(c,p,a+h*81,34,12,'senecon',*KA[i%2],k=3,veins=1)
                    for k in (.27,.71):
                        feuille(c,p+(z-p)*k,a+h*44,55,10,'lance',*KC[(j+i)%2],veins=1)
                vrille(c,z,a,70,d)
    def duo(c):
        for x,y in F:
            for i,a in enumerate((-112,-47)):
                p=V(x-28+57*i,y+19*i)
                trait16(c,(x,y+49),p,w=3)
                pois(c,*p,43-i*11,a,('#6922a4','#bc73e2'),('#d9dcfa','#fffff2'),'#7f388e')
    return t,duo

def hypericum17(aile):
    F=((174,143,41),(99,182,32),(263,170,35),(164,250,27),(228,231,23)) if aile else ((85,337,39),(238,178,42),(157,269,32),(269,374,34))
    def vert(c):
        for i,(x,y,r) in enumerate(F):
            b=B0 if aile else (x,520)
            if not aile:tige(c,[B0,(x,495),b],6,4,'#a45649')
            q=tige(c,[b,(x+(-1)**i*44,381 if aile else 480),(x,y)],7 if aile else 4,3,'#85aa58' if aile else '#b36852')
            if aile:
                for d in (-1,1):c.line(s3(q+V(d*4,0)),'#c7df87',2)
            for j in (5,12,19,26,33):
                for d in (-1,1):
                    a=-90+61*d
                    feuille(c,q[j],a,52,19,'ovale',*KA[i%2],veins=2)
                    if not aile:
                        for k in (-1,1):
                            for n in range(3):
                                p=rayon16(rayon16(q[j],a,13+n*11),a+90*k,14)
                                boule(c,*p,1.7,'#33243c',hl='#362341')
    def or_(c):
        for i,(x,y,r) in enumerate(F):
            for a in range(-54,306,72):petale(c,(x,y),a+i*13,r*(.66 if aile else 1.04),r*.17,'#528850','#b5bb54','lance')
            fleur5(c,x,y,r,.34,'#f9b218','#ffed65',-90+i*13,'ovale',co='#da7d1f')
            for a in range(0,360,15 if aile else 30):
                z=rayon16((x,y),a,r*(.32+.14*(a%7)/6))
                trait16(c,(x,y),z,'#fffa8a',1.4);boule(c,*z,2,'#ee8914')
    return vert,or_

@carte('hypericum-tetrapterum','canal','braise')
def quatre_ailes():return hypericum17(True)

@carte('hypericum-humifusum','mur','crepuscule')
def couche17():return hypericum17(False)

@carte('orobanche-minor','colline','ete')
def du_trefle():
    Q=[]
    def ecailles(c):
        for x,y in ((176,107),(93,218),(264,262)):
            q=tige(c,[(x+6,524),(x-28,315),(x,y)],14,8,'#bc7f5a');Q.append(q)
            for j in range(3,22,3):
                petale(c,q[j],-90+(-1)**j*26,47,10,'#915341','#de9b76','lance')
        for x,y in ((68,460),(139,427),(210,466),(272,422)):
            trefle(c,V(x,y),-90,32,14,KA[0],pet=(x+17,520),ec=103,tache='#c0d996')
    def f(c):
        for i,q in enumerate(Q):
            for j in range(17,40,2):
                k=(1.68-j*.027)*(1-.11*i);p=q[j];d=(-1)**(j//2)
                a=-90+44*d
                petale(c,p,a-d*26,53*k,8*k,'#7f4860','#b97679','lance')
                z=p+V(d*45,-29)*k
                tige(c,[p,p+V(d*22,-40)*k,z],11*k,22*k,'#f7d8ac')
                for m in (-8,-1,6):
                    tige(c,[p,p+V(d*19,-34+m)*k,z+V(0,m*k)],1.8,1.2,'#ae567b')
                for h in (-50,38,77):petale(c,z,90+d*(h-90),14*k,7*k,'#d37e91','#ffe4cd','petale')
                boule(c,*z,3.8*k,'#862a6a')
    return ecailles,f

@carte('ranunculus-sardous','colline','nuit')
def sarde():
    F=((162,159,61),(87,264,39),(265,251,46),(214,349,33))
    def t(c):
        for q in pieds(c,F,w=6):poils(c,q,35,7)
        for i,(a,L) in enumerate(((-137,116),(-47,125),(-94,161),(-119,76),(-60,73))):
            p=rayon16(B0,a,L)
            trait16(c,B0,p,w=5)
            for h in (-54,54,0):feuille(c,p,a+h,62,27,'lobe3',*KV[i%2],crn=.18,k=6)
    def fleurs(c):
        for i,(x,y,r) in enumerate(F):
            if i==2:
                for a in range(51,131,21):petale(c,(x,y),a,34,8,'#538d47','#afce6e','lance')
                for a in (-154,-25,-130,-48,-90):petale(c,(x,y),a,r,r*.37,'#e89d0e','#ffea39','petale')
            else:boutondor(c,x,y,r,i*15,False)
    return t,fleurs

@carte('veronica-chamaedrys','canal','aube')
def petit_chene():
    Q=[]
    def t(c):
        q=pieds(c,[(189,238)],w=8)[0]
        poils(c,q,60,8,'#fff8dd',1.5)
        paires(c,q,(5,14,24,34),86,35,'ovale',KA,crn=.20,k=8)
        for i,d in enumerate((-1,1,-1,1)):
            p=q[14 if i<2 else 24];x=180+d*(112 if i<2 else 49)
            Q.append(tige(c,[p,(x,337-i*44),(x,238-i*40)],4,2,'#80a968'))
    def azur(c):
        for i,q in enumerate(Q):
            for j in (13,24,36):
                d=(-1)**(j+i);p=q[j]+V(d*14,-8);r=32-j*.36
                trait16(c,q[j],p)
                for a in (-93,2,88,176):
                    l=r*(.69 if a==88 else 1)
                    petale(c,p,a,l,l*.51,'#2362ca','#67bcff','petale')
                    for h in (-13,6):trait16(c,p,rayon16(p,a+h,l*.72),'#334ba7',1)
                boule(c,*p,r*.26,'#fffbef')
                for h in (-152,-26):
                    z=rayon16(p,h,r*.55)
                    trait16(c,p,z,'#fff7fd',1.8);boule(c,*z,2,'#332566')
    return t,azur

@carte('viola-arvensis','ville','ete')
def champs17():
    F=((172,169,61),(92,247,39),(265,266,47),(155,338,34))
    def t(c):
        for i,q in enumerate(pieds(c,F,w=5)):
            for j in (6,15,23,31):
                d=(-1)**(j+i);a=-90+d*59;p=q[j]
                feuille(c,p,a+d*37,42,12,'senecon',*KA[i%2],k=3,veins=0)
                feuille(c,rayon16(p,a,12),a,55,17,'ovale',*KB[i%2],pet=p,crn=.15,k=6)
    def f(c):
        for x,y,r in F:
            for a in range(-90,270,72):petale(c,(x,y),a,r*1.09,r*.19,'#538c48','#9aba55','lance')
            for a in (-123,-57,8,172,90):
                if a<0:petale(c,(x,y),a,r,r*.39,'#aea0db','#8c76c6','petale')
                petale(c,(x,y),a,r*(.82 if a<0 else 1),r*.43,'#fff2b1','#fffdf2','petale')
            for a in (15,50,90,130,165):
                petale(c,(x,y),a,r*.48,r*.15,'#ffbe12','#ffdd50','ovale')
                trait16(c,(x,y),rayon16((x,y),a,r*.43),'#753558',1.8)
            boule(c,x,y,5,'#693064')
    return t,f

@carte('viola-riviniana','colline','hiver')
def rivinus():
    F=((174,167,59),(86,261,40),(247,273,48),(179,345,31))
    def t(c):
        pieds(c,F,w=4,col='#a28071')
        for i,(x,y,a,l) in enumerate(((92,391,-143,63),(249,390,-34,71),(176,425,-95,70),(109,469,-172,56),(244,475,-9,60),(173,493,-108,47))):
            feuille(c,V(x,y),a,l,l*.67,'coeur',*KA[i%2],veins=4,crn=.084,k=9,pet=B0)
    def f(c):
        for i,(x,y,r) in enumerate(F):
            if i==2:
                for a in (-21,-9):petale(c,(x,y),a,r*1.47,12,'#dad0f9','#fff8ff','petale')
                petale(c,(x,y),-39,32,12,'#5b9546','#8bc168','lance')
            for a in ((-104,-140,-175,136,104) if i==2 else (-129,-53,8,172,90)):
                petale(c,(x,y),a,r,r*.46,'#6948b2','#aa86ef','petale')
            a=144 if i==2 else 90
            petale(c,(x,y),a,r*.54,r*.21,'#ddd8fc','#fff8ff','petale')
            for d in range(-28,29,14):trait16(c,(x,y),rayon16((x,y),a+d,r*.62),'#422468',1.8)
            boule(c,x,y,4,'#ffbf35')
    return t,f

if __name__=='__main__':
    from multiprocessing import Pool
    cv2.setNumThreads(1)
    with Pool(2) as pool:print(pool.map(rendre,sys.argv[1:] or list(RECETTES),chunksize=1))
