"""Peu communes de Toulouse, cartes 308 à 347. Lancer à la racine."""
import plantes14
from plantes14 import *

RECETTES=plantes14.RECETTES
RECETTES.clear()

def carte(nom,scene,amb):
    def decorer(f):
        RECETTES[nom]=lambda:(scene,amb,f())
        return f
    return decorer

def tiges15(F,K=KA,w=5,col='#8da868',kind='ovale',L=70,R=18,js=(5,11,17,23),face=False,**kw):
    Q=[]
    def fond(c):
        Q.extend(pieds(c,F,w=w,col=col,k=.4))
        for i,q in enumerate(Q):
            k=1 if i==0 else .7
            (paires if face else alt)(c,q,js,L*k,R*k,kind,K,**kw)
    return Q,fond

def touffe15(c,a=1,K=KA):
    for i,angle in enumerate((-144,-36,-126,-54,-110,-70,-96,-85)):
        feuille(c,B0,angle,(172+i*12)*a,6*a,'epee',*K[i%2],cv=-(angle+90)*.011,veins=0)

def noeud15(c,p,ray,n,col):
    for j in range(n):
        a=j*2.4; r=ray*math.sqrt((j+.5)/n)
        boule(c,p[0]+r*math.cos(a),p[1]+r*math.sin(a),ray*1.35/math.sqrt(n),col[j%len(col)])

@carte('amaranthus-albus','ville','ete')
def blanche():
    Q=[]
    def vert(c):
        for i,a in enumerate((-65,65,-42,42,0,-24,24)):
            e=V(180+a*2,167+abs(a)*3.1)
            q=tige(c,[B0,V(180+a*1.7,416),e],6,2.4,'#e6dcb1');Q.append(q)
            alt(c,q,range(6,39,4),52-abs(a)*.35,12-abs(a)*.06,'spatule',KB,ec=44,veins=2)
    def glom(c):
        for q in Q:
            for j in range(10,39,4):
                p=q[j]
                for a in range(-160,-18,36):petale(c,p,a,13,1.8,'#a8b86c','#dce597','lance')
                noeud15(c,p,7,9,('#bad981','#99b454','#e6eaab'))
    return vert,glom

@carte('asplenium-ruta-muraria','mur','hiver')
def rue():
    def fronde(a,L,k):
        def f(c):
            p=V(179,516);u=unit(r_(a));e=p+u*L
            q=tige(c,[p,(p+e)/2+V(0,22),e],4,2,'#597b4a')
            for n,j in enumerate((16,24,31,39)):
                for d in ((-1,1) if j<39 else (0,)):
                    angle=a+d*(58-7*n);b=q[j];z=b+unit(r_(angle))*(62-n*11)*k
                    c.line(s3([b,z]),'#699360',2.4)
                    for side in (-1,1,0):
                        v=b+(z-b)*(.67 if side else 1);r=angle+side*58
                        for h in (-20,0,20):
                            feuille(c,v,r+h,28*k,8*k,'tronque',*KC[(n+side)%2],crn=.12,k=4,veins=0)
        return f
    return [fronde(a,l,k) for a,l,k in ((-90,314,1.25),(-114,224,1),(-65,211,1.05),(-139,135,.86),(-41,142,.84),(-94,162,.95))]

@carte('allium-vineale','colline','aube')
def vignes():
    F=((174,148,34),(92,232,26),(251,264,31))
    def t(c):
        touffe15(c,1.08,KC);pieds(c,F,w=5,col='#98b275')
    def fleurs(c):
        for i,(x,y,r) in enumerate(F):
            if i==1:petale(c,(x-r*.7,y),-72,90,16,'#d7c38c','#f1e4bc','lance')
            noeud15(c,(x,y),r,49,('#724055','#ac5865','#d88d84','#734039'))
            if i!=1:
                for a in range(-160,-24,27):
                    p=V(x,y)+unit(r_(a))*r;e=p+unit(r_(a))*22
                    c.line(s3([p,e]),'#b39592',1.8);etoile6(c,*e,10,a,'#c4799e','#f2bfce')
    return t,fleurs

@carte('ammi-majus','colline','nuit')
def ammi():
    F=((184,145,86),(87,251,54),(274,244,51))
    def feuilles(c):
        Q=pieds(c,[(x,y+r*.67) for x,y,r in F],w=6)
        for i,j,d,L in ((0,3,-1,96),(0,7,1,96),(0,14,-1,69),(0,20,1,60),(1,23,-1,42),(2,25,1,37)):
            pinnee(c,Q[i][j],-90+d*55,L,6,L*.37,*KA[i%2],kind='lance',ratio=.19,crn=.12,k=6)
    def ombelles(c):
        for x,y,r in F:
            b=V(x,y+.67*r)
            for a in (26,75,118,161):
                z=b+unit(r_(a))*r*.26
                for d in (-30,0,30):c.line(s3([b,z,z+unit(r_(a+d))*.23*r]),'#96c07a',2)
            for i in range(21):
                u=math.sqrt((i+.5)/21);p=V(x+r*u*math.cos(i*2.4),y+r*.4*u*math.sin(i*2.4))
                c.line(s3([b,p]),'#afc47c',1.6);noeud15(c,p,r*.17,11,('#fffdf3','#f4e9f2','#fff7cc'))
    return feuilles,ombelles

@carte('bidens-frondosa','canal','aube')
def bidens():
    F=((174,141,25),(80,231,20),(277,205,23),(230,294,17))
    def feuillage(c):
        q=pieds(c,F,w=6,col='#a86755')[0]
        for j,L in ((5,73),(15,63),(23,52),(31,39)):
            for d in (-1,1):
                pinnee(c,q[j],-90+d*63,L,2,L*.68,*KA[(j//6)%2],kind='lance',ratio=.34,crn=.15,k=8)
    def tetes(c):
        for x,y,r in F:
            for a in range(0,360,45):feuille(c,(x,y),a,r*2.24,r*.25,'lance',*KB[0],veins=1,crn=.1)
            noeud15(c,(x,y),r*.82,40,('#a26119','#ea9525','#ffd35e'))
    return feuillage,tetes

@carte('eupatorium-cannabinum','canal','braise')
def eupatoire():
    F=((180,174,70),(99,254,44),(257,230,45))
    def vert(c):
        Q=pieds(c,F,w=7,col='#985560')
        for q in Q:poils(c,q,16,5)
        for j,L in ((4,96),(13,82),(22,74),(30,52)):
            for d in (-1,1):
                for a in (-34,34,0):feuille(c,Q[0][j],-90+d*60+a,L*(1 if not a else .73),L*.16,'lance',*KA[(j+d)%2],crn=.14,k=9)
    def rose(c):
        for x,y,r in F:
            for a in range(-158,-20,22):
                z=V(x,y)+unit(r_(a))*r*.88
                c.line(s3([(x,y+18),z]),'#95596a',3)
                for j in range(11):
                    p=z+V((j-5)*3.6,math.sin(j)*7)
                    petale(c,p,-90,17,4,'#c55986','#e98faa','spatule')
                    for d in (-1,1):c.line(s3([p-[0,14],p+[d*3,-23]]),'#ffe0eb',1.2)
    return vert,rose

@carte('dittrichia-graveolens','ville','braise')
def inule():
    F=[(180,108),(122,176),(242,162),(88,240),(268,223),(54,328),(310,326)]
    Q,f=tiges15(F,KB,4,'#ae8b5c','lance',52,5,range(7,38,3),ec=38,veins=0)
    def jaune(c):
        for i,q in enumerate(Q):
            poils(c,q,28,4)
            for j in (20,27,34,39):
                a=-90+(-1 if (i+j)%2 else 1)*(32 if j<39 else 0)
                e=q[j]+unit(r_(a))*18
                petale(c,q[j],a,21,6,'#7c873e','#b9b95b','ovale')
                soleil(c,*e,12,((9,1,.16,'#f3ac30','#ffdf5a'),));noeud15(c,e,5,8,('#ffba22','#f7a020'))
    return f,jaune

@carte('sonchus-tenerrimus','mur','aube')
def delicat():
    F=((171,154,31),(94,234,25),(266,196,26),(214,287,19),(130,305,21))
    def l(c):
        q=pieds(c,F,w=4,k=.17)[0]
        for j,L,d in ((1,108,-1),(5,112,1),(10,100,-1),(14,87,1),(18,72,-1),(23,64,1)):
            pinnee(c,q[j],-90+d*67,L,5,L*.39,*KC[j%2],kind='lance',ratio=.16,tk=1.1,crn=.08)
    return l,lambda c:[capj(c,*v) for v in F]

@carte('pulicaria-dysenterica','canal','ete')
def pulicaire():
    F=((183,145,37),(83,210,29),(263,236,36),(125,291,25),(237,131,19))
    Q,feu=tiges15(F,KD,5,'#8e9d66','lance',87,17,(4,9,14,19,24,29,34),ec=67,crn=.06,veins=4)
    def jaune(c):
        for x,y,r in F:
            soleil(c,x,y,r,((24,1,.071,'#e8a11e','#ffde48'),))
            noeud15(c,(x,y),r*.51,60,('#eb8220','#f6ac1c','#ffbe22'))
    return feu,jaune

@carte('scolymus-hispanicus','colline','ete')
def scolymus():
    def fond(c):
        q=tige(c,[B0,(172,310),(186,115)],11,7,'#a5a85a')
        aile(c,q,2,39,12)
        for i in range(11):
            a=-90+(-1)**i*(75-3*i);L=120-i*6
            piquante(c,q[2+3*i],a,L,L*.29,KB[i%2],.1*(-1)**i,'cirse','#fff4ba',6)
    def fleurs(c):
        for x,y,r in ((186,126,33),(146,202,25),(212,266,25),(132,328,28),(227,404,21)):
            for a in range(0,360,60):petale(c,(x,y),a,1.64*r,r*.22,'#76a142','#bed35c','lance')
            soleil(c,x,y,r,((15,1,.135,'#f38410','#ffb825'),(11,.6,.18,'#ffb515','#ffdf45')))
    return fond,fleurs

@carte('heliotropium-europaeum','ville','nuit')
def heliotrope():
    Q,feu=tiges15(((176,220),(117,298),(223,317)),KD,6,'#9b9f7a','ovale',83,31,(3,10,17,25,32),ec=64)
    def crosses(c):
        for i,q in enumerate(Q):
            d=-1 if i==1 else 1;p=q[39];poils(c,q,24)
            for j in range(16):
                a=j*.275;k=1-j*.034;r=k*53
                e=p+V(d*(43-r*math.cos(a)), -20-r*math.sin(a))
                c.line(s3([p if not j else z,e]),'#8ca462',4)
                fleur5(c,*e,12*k,.41,'#deddf2','#ffffff',co='#f3c64b',cr=.26)
                z=e
    return feu,crosses

@carte('pulmonaria-affinis','colline','hiver')
def pulmonaire():
    F=((183,187),(92,245),(245,232))
    def t(c):
        for i,(x,y,a,l) in enumerate(((104,475,-128,91),(138,448,-127,104),(218,423,-52,99),(242,477,-37,81),(190,493,-90,105))):
            feuille(c,(x,y),a,l,32,'ovale',*KC[i%2],pet=B0)
            for d in (-1,1):
                for j in range(4):
                    p=V(x,y)+unit(r_(a))*(.21+j*.162)*l+unit(r_(a+90))*d*(12+(i+j)%3*3)
                    ell_(c,*p,5,4,'#c7dab1')
        for q in pieds(c,F,w=6,col='#996078'):poils(c,q,28,5);alt(c,q,(18,24,30),51,16,veins=2)
    def cloches(c):
        for x,y in F:
            for j,a in enumerate((-100,-52,-150,8,157,66)):
                e=V(x,y)+unit(r_(a))*35
                K=(('#c33f7e','#f580ac'),('#92499e','#c57ee0'),('#4444b6','#7672dd'),('#384da8','#6287ed'))[min(j,3)]
                petale(c,(x,y),a,39,9,*K,'spatule')
                fleur5(c,*e,15,.58,*K,co='#392658',cr=.23)
    return t,cloches

def crucifere15(F,K,forme,r,jaune):
    Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=5 if r>10 else 3,col=K[0][1]))
        for i,q in enumerate(Q):
            alt(c,q,range(4,26,4 if r>10 else 3),r*4.8,r*1.35,forme,K,ec=60,veins=2)
            for j in range(17,30,3):
                a=di(q,j)+(-1)**j*45
                petale(c,q[j],a,r*(3.3 if forme=='ovale' else 1.8),r*.27,*K[0][:2],'lance' if forme=='ovale' else 'ovale')
    def fleurs(c):
        for q in Q:
            for j in range(16):
                w=math.sqrt((j+.5)/16);p=q[39]+V(math.cos(2.4*j)*2.65*r*w,math.sin(2.4*j)*1.98*r*w)
                c.line(s3([q[29],p]),K[0][1],1.7)
                if j%5:croix(c,*p,r*(.86+.14*(j%3)),*jaune,o=j*17)
                else:boule(c,*p,r*.56,'#aac954')
    return t,fleurs
OR15=('#f2b922','#ffea4f','#e89122')
@carte('brassica-napus','ville','braise')
def colza():return crucifere15(((183,146),(91,237),(271,224)),KG,'ovale',18,OR15)

@carte('lobularia-maritima','mur','aube')
def lobulaire():
    return crucifere15(((179,182),(109,227),(255,253),(72,323),(287,351),(173,344),(227,156)),KD,'lance',10,('#e4e6f4','#fffefc','#ffc949'))

@carte('rorippa-palustris','canal','ete')
def rorippe():return crucifere15(((196,136),(102,227),(251,248),(76,326),(280,310)),KA,'senecon',12,OR15)

@carte('spergularia-rubra','ville','crepuscule')
def spergulaire():
    F=((160,187),(101,241),(247,222),(53,343),(314,354),(197,292))
    def l(c):
        for x,y in F:
            q=tige(c,[B0,(180+(x-180)*1.15,465),(x,y)],4,2,'#b86174')
            paires(c,q,range(7,37,5),47,4,'lance',KB,ec=54,veins=0)
            for j in range(7,37,5):
                petale(c,q[j],-88,13,4,'#dab59e','#ffe6cc','lance')
                for d in (-1,1):petale(c,q[j],di(q,j)+d*23,26,2,'#88ba70','#aed596','lance')
    def pink(c):
        for x,y in F:
            for a in range(-54,306,72):petale(c,(x,y),a,28,6,'#628b61','#98b96f','lance')
            fleur5(c,x,y,23,.39,'#c04881','#f68dbc',co='#ffd978')
            for j in range(8):boule(c,x+6*math.cos(j*.79),y+6*math.sin(j*.79),1.6,'#ffb643')
    return l,pink

@carte('sedum-rubens','mur','ete')
def orpinrouge():
    F=((174,179),(103,244),(251,275),(75,344),(284,350))
    def l(c):
        for q in pieds(c,F,w=6,col='#c85c65'):
            for j in range(3,36,2):
                k=1-j/80;a=di(q,j)+(-1 if j%4==1 else 1)*(48+j%3*13)
                K=(('#b65156','#ee8f76'),('#8e9356','#edaf80'),('#a95e50','#d56965'))[j%3]
                petale(c,q[j],a,53*k,9*k,*K,'spatule')
    def etoiles(c):
        for x,y in F:
            for a in (-151,-90,-24):
                e=V(x,y)+unit(r_(a))*30;c.line(s3([(x,y),e]),'#c87369',3)
                fleur5(c,*e,19,.22,'#fde1dc','#ffffff',kind='lance',nerv='#db6582',co='#cc4960')
    return l,etoiles

@carte('dipsacus-laciniatus','canal','aube')
def carderelac():
    F=((180,165,44),(85,259,34),(271,240,31))
    def l(c):
        Q=pieds(c,[(x,y+1.05*r) for x,y,r in F],w=6)
        for q in Q:
            for j in (7,14,21,28):
                for d in (-1,1):petale(c,q[j],-90+d*120,9,2,'#bd9353','#ffe8a6','lance')
        paires(c,Q[0],(3,12,22),121,32,'senecon',KB,ec=71,dl=.15,veins=5,k=5)
    def t(c):
        for x,y,r in F:
            for a in (-163,-130,-50,-17):petale(c,(x,y+r),a,r*1.43,4,'#849245','#c2ce76','lance')
            ell_(c,x,y,r*.76,r*1.23,'#94aa4f')
            for j in range(140):
                z=math.sqrt(j/140);p=V(x+r*.75*z*math.cos(2.4*j),y+r*1.22*z*math.sin(2.4*j))
                petale(c,p,-90+(p[0]-x)*1.6,r*.34,r*.059,'#939d4f','#dce28c','lance')
            for i in range(-8,9):
                for dy in (0,-6):fleur5(c,x+i*r*.089,y+dy+math.cos(i)*2,r*.124,.4,'#ece7f4','#ffffff')
    return l,t

@carte('equisetum-telmateia','canal','nuit')
def geante():
    def t(c):
        for x,y,k in ((254,281,.83),(158,121,1.14)):
            q=tige(c,[(x,524),(x+18,337),(x,y)],13*k,7*k,'#ebdfab')
            for j in range(2,40,3):
                p=q[j];L=(100-2.25*j)*k
                for a in range(-180,6,15):
                    if abs(a+90)<25:continue
                    e=p+unit(r_(a))*L
                    r=tige(c,[p,(p+e)/2+V(0,12),e],3,1,'#6ea059' if a%2 else '#a7c963')
                    for m in (11,23,35):boule(c,*r[m],1.6,'#dac879')
                c.line(s3([p-V(7,0),p+V(7,0)]),'#765341',4)
    def fertile(c):
        q=tige(c,[(83,525),(80,428),(73,303)],11,9,'#e1b583')
        for p in q[3::7]:
            for a in range(-130,-40,15):petale(c,p,a,17,3,'#905944','#c38b63','lance')
        ell_(c,73,276,15,37,'#bb8144')
        for i in range(55):r=math.sqrt(i/55);boule(c,73+14*r*math.cos(2.4*i),276+34*r*math.sin(2.4*i),3.7,'#ad6237','#ffd790')
    return t,fertile

@carte('onobrychis-viciifolia','colline','aube')
def sainfoin():
    Q=[]
    def l(c):
        Q.extend(pieds(c,((173,114),(90,224),(269,195)),w=5))
        for j in range(3,24,4):
            pinnee(c,Q[0][j],-90+(-1)**(j//4)*65,103,7,23,*KB[j%3%2],kind='ovale',ratio=.34)
    def f(c):
        for i,q in enumerate(Q):
            for j in range(25,40):
                k=(1 if not i else .85)*(1-(j-25)*.038)
                for d in (-1,1):
                    p=q[j]+V(d*k*(10+6*(j%2)),5*(j%2))
                    pois(c,*p,18*k,-90+d*43,('#ce4180','#ff98b8'),('#a62262','#db477e'),'#90245b')
    return l,f

def graminees15(fine):
    Q=[]
    def f(c):
        F=((183,114),(108,178),(251,151),(69,250),(288,243))
        touffe(c,B0,23,156,2.4 if fine else 5.4,KB,70)
        for i,(x,y) in enumerate(F):
            if fine:x+=9;y+=29
            q=chaume(c,[B0,(180+(x-180)*.55,400),(x-25 if fine else x,201),(x,y)],3 if fine else 5,L=100,R=2 if fine else 6)
            Q.append(q)
            if not fine:poils(c,q,35,5,'#fffada',1.2)
    def epi(c):
        for i,q in enumerate(Q):
            if fine:
                for j in range(22,40):
                    a=di(q,j)+(-1 if j%2 else 1)*13
                    epil(c,q[j],a,26,3.8,5,PA,ar=22,arc='#f4da9e',aw=1.1)
            else:
                def satin(c,p,a):
                    epil(c,p,a,15,4,2,('#b3798d','#e9bbba','#ffefd2'))
                    boule(c,*p,1.8,'#ffecb6')
                panicule(c,q,19,40,2,41 if i<3 else 31,41,satin,'#bd986e',n=(1,.72,.44))
    return f,epi

@carte('holcus-lanatus','colline','aube')
def houlque():return graminees15(False)

@carte('vulpia-myuros','ville','ete')
def vulpie():return graminees15(True)

@carte('lemna-minor','canal','hiver')
def lentilles():
    F=((165,159,1.15),(80,238,.8),(261,248,1),(190,328,1.2),(68,390,.68),(266,424,.83),(140,442,.72))
    def racines(c):
        for x,y,k in F:
            for d in (-26,0,23):
                tige(c,[(x+d,y),(x+d-15,y+48*k),(x+d+20,y+65*k),(x+d,y+83*k)],2.3,.7,'#e1e6b4')
    def vert(c):
        for i,(x,y,k) in enumerate(F):
            for j,a in enumerate((i*37-70,i*37+76,i*37+186)):
                L=(54-j*9)*k;p=V(x,y)
                feuille(c,p,a,L,L*.4,'ovale','#63a646','#99d456','#dff7a0',veins=0)
                for d in (-1,1):
                    c.line(s3([p+unit(r_(a))*.09*L,p+unit(r_(a+32*d))*.45*L,p+unit(r_(a+12*d))*.76*L]),'#cee890',1.6)
            boule(c,x+3,y-2,4.6,'#b4d981')
    return racines,vert

@carte('muscari-neglectum','colline','nuit')
def muscarine():
    F=((181,130),(100,242),(253,205))
    def fond(c):touffe15(c,.94);pieds(c,F,w=6)
    def grappes(c):
        for x,y in F:
            k=1 if x==181 else .81
            for j in range(11):
                m=min(1,.38+j*.15);r=10*m*k
                for d in (-1,1,0):
                    p=x+d*r*1.93;z=y+(j*13+3*(d==0))*k
                    ell_(c,p,z,r,1.25*r,'#6f7ce2' if j<3 else '#282681')
                    ell_(c,p-2,z-3,.68*r,.91*r,'#adc0f9' if j<3 else '#5044b9')
                    ell_(c,p,z+r,r*.62,3,'#f8f6ff');ell_(c,p,z+r,r*.4,1.8,'#241863')
    return fond,grappes

def malvacees15(grande):
    F=((177,125,32),(142,192,42),(222,231,51),(131,286,49),(218,342,36)) if grande else ((121,246,33),(200,173,39),(256,261,32),(162,317,28),(227,374,27))
    K=KA if grande else KD
    def vert(c):
        q=tige(c,[B0,(185,305),(176,103)],9 if grande else 6,4,'#82a162')
        for j in range(3,39,4):
            d=(-1)**(j//4);r=57-j*1.27;p=q[j];v=p+V(d*r*1.73,-r*.54)
            c.line(s3([p,v]),'#78a361',3)
            for a in range(-2,3):
                u=-90+d*51+38*a
                feuille(c,v,u,r*(1.15-abs(a)*.14),r*.41,'ovale',*K[a%2],crn=.12,k=6,veins=2)
        for x,y,r in F:tige(c,[(179,y+32),(x,y+30),(x,y)],4,2,'#83a574')
        for i in range(4):boule(c,176+(-1)**i*(5+i*5),93+14*i,8+i,'#86ae67')
    def fleurs(c):
        for x,y,r in F:
            ca,cb,veine=('#ba2c60','#ff7294','#9d2b58') if grande else ('#f2c5d8','#fff3f4','#de97b6')
            fleur5(c,x,y,r,.68,ca,cb,o=x,co='#9d2252',nerv=veine)
            c.line(s3([(x,y),(x+3,y-r*.37)]),'#ffdfb8',5)
            noeud15(c,(x+3,y-r*.33),r*.14,11,('#ffce74','#fff3c9') if grande else ('#ad5276','#d47992'))
    return vert,fleurs

@carte('althaea-officinalis','canal','crepuscule')
def guimauve():return malvacees15(False)

@carte('alcea-rosea','ville','ete')
def passerose():return malvacees15(True)

def orchid15(F,mode):
    Q=[]
    def t(c):
        rosette(c,B0,113,22 if mode!='spirale' else 14,'lance',KA,(-161,-132,-110,-65,-41,-15),.17,veins=0)
        Q.extend(pieds(c,F,w=5 if mode!='spirale' else 3,col='#9aaf58'))
        for q in Q: alt(c,q,(5,11,16,22),65,10,'lance',KB,ec=22,dl=.18,veins=0)
    def f(c):
        for i,q in enumerate(Q):
            k=1 if not i else .76
            if mode=='abeille':
                for j,d in ((20,-1),(27,1),(34,-1),(39,1)):
                    p=q[j]+V(d*21,-4);x,y=p;r=k*(44-(j-20)*.69)
                    petale(c,q[j],-90+d*64,30,7,'#639753','#aec867','lance')
                    for a in (-155,-90,-25):petale(c,p,a,r,r*.29,'#c45b99','#ffacd3','ovale')
                    for a in (-117,-63):petale(c,p,a,r*.44,r*.085,'#84a353','#bbcc72','lance')
                    ell_(c,x,y+r*.38,.44*r,.57*r,'#562334')
                    for d_ in (-1,1):
                        ell_(c,x+d_*r*.4,y+r*.31,r*.19,r*.27,'#803635')
                        c.line(s3([p+V(r*d_*.32,r*.13),p+V(r*d_*.21,r*.56),p+V(0,r*.39)]),'#ffc763',3)
                    boule(c,x,y,r*.2,'#a8b944');boule(c,x,y+r*.87,r*.087,'#edc853')
            elif mode=='bouc':
                for j in range(22,40,2):
                    for d in (-1,1):
                        p=q[j]+V(d*(12+10*(j%3)),4*d);x,y=p
                        c.line(s3([q[j],p]),'#a4a45d',2.4)
                        for a in (-146,-29,-90):petale(c,p,a,20*k,8*k,'#7c8157','#d1d39a','ovale')
                        boule(c,x,y,7*k,'#f7e9c7','#ab6086')
                        for a in (21,145):petale(c,p,a,21*k,2.7*k,'#8a5768','#d7ad94','lance')
                        l=72*k;u=np.linspace(0,1,60);z=np.array([p+V(d*l*(t*.8+.1*math.sin(12*t)),l*t) for t in u])
                        c.fill(s3(taper(z,5,2)),'#95556f' if j%4 else '#b5847b')
            elif mode=='pourpre':
                for j in range(21,40,2):
                    r=k*(21-(j-21)*.42)
                    for d in (-1,1,0):
                        x,y=q[j]+V(d*r*1.55,6 if not d else -4)
                        for a in (-155,-90,-25):petale(c,(x,y),a,r,r*.58,'#541943','#872658','ovale')
                        for a in (8,172,66,114):
                            petale(c,(x,y),a,r,r*.27,'#dda2d1','#fff1ed','spatule')
                            for l in (.32,.65):boule(c,x+r*l*math.cos(r_(a)),y+r*l*math.sin(r_(a)),1.6,'#93255e','#bd4f84')
            else:
                poils(c,q,26,4)
                for j in range(17,40):
                    a=j*.82;p=q[j];d=math.cos(a);e=p+V(d*20,5*math.sin(a))
                    petale(c,p,-90+d*58,19,5,'#739e4d','#a7bf74','lance')
                    c.line(s3([p,e]),'#edefc5',7)
                    ell_(c,*e,k*9,k*8,'#fffef1');ell_(c,*e,k*4,k*4,'#a9d172')
    return t,f

@carte('ophrys-apifera','colline','aube')
def ophrys():return orchid15(((168,156),(266,265),(79,253)),'abeille')

@carte('himantoglossum-hircinum','ville','crepuscule')
def bouc():return orchid15(((179,111),(102,222),(258,218)),'bouc')

@carte('orchis-purpurea','canal','aube')
def pourpre():return orchid15(((185,132),(91,246),(266,216)),'pourpre')

@carte('spiranthes-spiralis','colline','crepuscule')
def spiranthe():return orchid15(((174,106),(105,228),(245,180),(77,315)),'spirale')

@carte('fumaria-densiflora','ville','hiver')
def dense():
    Q=[]
    def gris(c):
        Q.extend(pieds(c,((182,116),(94,189),(254,204),(144,256),(293,319)),w=3.6))
        for q in Q[:3]:
            for j in (5,13,21):
                for d in (-1,1):
                    p=q[j];a=di(q,j)+d*58
                    for n in range(1,5):
                        z=p+unit(r_(a))*n*15
                        c.line(s3([p,z]),'#8ab093',2)
                        for h in (-52,52):
                            for b in (-21,0,21):petale(c,z,a+h+b,21,2.1,'#558e77','#8ac0a2','lance')
    def fleurs(c):
        for i,q in enumerate(Q):
            for j in range(25,40):
                d=(-1)**j;r=34-(j-25)*.95;p=q[j];a=di(q,j)+d*(68-(j-25)*2.5)
                e=p+unit(r_(a))*r
                petale(c,p,a,r,5,'#c33678','#ff86ab','spatule')
                petale(c,p,a+d*24,r*.5,6,'#cf88b2','#ffcef2','ovale')
                boule(c,*e,4.2,'#762147','#be4775')
    return gris,fleurs

@carte('fallopia-convolvulus','ville','aube')
def vrillee():
    def l(c):
        tige(c,[B0,(165,323),(182,96)],8,4,'#b38865')
        for k in range(5):
            y=516-k*77
            tige(c,[(163,y),(236,y-34),(122,y-42),(163,y-77)],5,4,'#a35f59')
            d=(-1)**k; p=V(178,y-24);e=p+V(d*62,-30)
            feuille(c,e,-90+d*57,67,43,'fleche',*KA[k%2],pet=p,pc='#b06061')
            petale(c,p,-93,19,6,'#ca987a','#e8c793','spatule')
    def t(c):
        for i in range(5):
            d=-(-1)**i;p=V(176,495-i*77)
            for k in range(6):
                z=p+V((k+1)*d*10,-(k+1)*11)
                c.line(s3([p,z]),'#938c54',2)
                noeud15(c,z,7,5,('#bdd16c','#fff0cd','#dfac8f'))
    return l,t

@carte('lysimachia-vulgaris','canal','aube')
def lysimaque():
    Q=[]
    def feu(c):
        Q.extend(pieds(c,((181,121),(96,221),(249,218)),w=6))
        for j in (4,11,18,24):
            for a in (-158,-22,-115,-65):
                feuille(c,Q[0][j],a,108-j*1.35,19,'lance',*KA[(a+j)%2],veins=4)
    def jaune(c):
        for i,q in enumerate(Q):
            for j in (26,31,35,39):
                for d in ((-1,1) if j!=39 else (0,)):
                    p=q[j]+V(d*(41-j*.44),-18)
                    c.line(s3([q[j],p]),'#90a850',3)
                    fleur5(c,*p,24-i*3,.41,'#f1ae17','#ffde40',o=j*11,kind='ovale',co='#d37525')
                    noeud15(c,p,5,6,('#ffb22b','#ffd737'))
    return feu,jaune

def levres15(c,p,d,r,K,gorge):
    a=-90+d*57; e=p+unit(r_(a))*r*.74
    petale(c,p,a,r,r*.32,*K,'spatule')
    for v in (8,29):
        petale(c,e,a-d*(70-v),r*.78,r*.28,*K,'petale')
    for v in (0,24,48):petale(c,e,a+d*(31+v),r*.51,r*.21,*K,'petale')
    ell_(c,*e,r*.22,r*.17,gorge)

@carte('lathraea-clandestina','canal','nuit')
def lathree():
    def ecaille(c):
        for x,y,a in ((140,422,-116),(148,340,-133),(207,321,-58),(216,424,-22),(154,476,-73),(179,270,-97)):
            petale(c,(x,y+40),a,105,33,'#947290','#cca5af','ovale')
            for d in (-1,1):petale(c,(x,y+44),a+d*36,55,18,'#d7b6ac','#e9cbb5','lance')
    def fleurs(c):
        for i,(x,y,d) in enumerate(((179,270,1),(148,340,-1),(207,321,1),(140,422,-1),(216,424,1),(154,476,-1))):
            a=-90+32*d;p=V(x,y);e=p+unit(r_(a))*94
            petale(c,p,a,144,31,'#632694','#b05cda','lance',cv=d*.36)
            petale(c,p,a+d*20,111,24,'#7737aa','#aa60e0','ovale')
            for j in (25,53,78):petale(c,e,a+d*j,54,18,'#8e39c4','#d998ee','petale')
            c.line(s3([e,e+unit(r_(a+16*d))*53]),'#edd1ff',2.4)
    return ecaille,fleurs

@carte('parentucellia-viscosa','colline','ete')
def visqueuse():
    Q,f=tiges15(((176,121),(93,218),(269,236)),KB,6,'#9baf58','lance',67,15,(5,11,17,23,28,33),True,ec=44,crn=.28,k=5)
    def l(c):
        for q in Q:
            poils(c,q,32,5)
            for j in range(21,40,3):
                d=(-1)**j;petale(c,q[j],di(q,j)+d*39,36,9,'#689544','#b1c95c','lance')
                levres15(c,q[j],d,30-(j-21)*.65,('#eab625','#ffea4f'),'#ffac29')
    return f,l

@carte('antirrhinum-majus','mur','crepuscule')
def gueule():
    Q,f=tiges15(((178,125),(104,233),(254,257)),KA,6,'#6f9a58','lance',68,10,(4,9,14,19,24),True,ec=46)
    def roses(c):
        for i,q in enumerate(Q):
            for j in range(20,37,4):
                d=(-1)**(j//4)
                levres15(c,q[j],d,(56-3*i)-(j-20)*.87,('#bd2858','#ff7297'),'#ffcf6e')
            for j in (37,39):petale(c,q[j],di(q,j)+(-1 if j==37 else 1)*26,27,11,'#aa466b','#e18c98','ovale')
    return f,roses

@carte('scrophularia-auriculata','canal','braise')
def scrofulaire():
    Q,f=tiges15(((182,125),(97,204),(259,230)),KC,8,'#906066','ovale',83,31,(3,10,17),True,ec=60,crn=.13,k=8)
    def boutons(c):
        for q in Q:
            for j in (3,10,17):
                for d in (-1,1):petale(c,q[j],d*94,19,8,'#438960','#78b28a','ovale')
            for j in range(22,40,5):
                for d in (-1,1):
                    p=q[j];e=p+V(d*32,-21)
                    c.line(s3([p,e]),'#8a5955',2.8)
                    for h in range(-1,2):
                        v=e+V(h*12,-abs(h)*10)
                        c.line(s3([e,v]),'#8a5955',2)
                        boule(c,*v,9,'#7f9647','#d6db86')
                        if h!=d:levres15(c,v,d,12,('#69213f','#ab4557'),'#e5b145')
    return f,boutons

@carte('veronica-beccabunga','canal','ete')
def beccabunga():
    Q,f=tiges15(((179,191),(103,278),(260,282)),KA,7,'#ad6964','ovale',74,29,(4,11,18,25,32,39),True,ec=62,crn=.06,veins=3)
    def bleu(c):
        for q in Q:
            for j,d in ((25,-1),(32,1),(39,-1)):
                for i in range(4):
                    e=q[j]+V((i+1)*d*12+(-1)**i*8,-(i+1)*25)
                    c.line(s3([q[j],e]),'#89a869',2)
                    fver(c,*e,15-i,i*14)
    return f,bleu

@carte('veronica-cymbalaria','mur','hiver')
def cymbalaire():
    Q,f=tiges15(((183,181),(92,226),(251,258),(68,362),(304,350)),KB,4,'#a97356','coeur',43,29,(6,14,22,30,38),False,ec=63,crn=.28,k=3)
    def blanc(c):
        for i,q in enumerate(Q):
            poils(c,q,28,5)
            for j in (20,31,39):
                p=q[j]+V(20*(-1)**(j+i),-34)
                c.line(s3([q[j],p]),'#93a55c',1.8)
                for a in range(-90,270,90):petale(c,p,a,19 if a!=90 else 13,10,'#eaeafb','#ffffff','petale')
                boule(c,*p,4,'#cce2a7')
                for d in (-1,1):boule(c,*(p+V(6*d,-4)),2.1,'#6f5c99')
    return f,blanc

@carte('viola-tricolor','ville','aube')
def pensee():
    F=((179,161,53),(83,242,42),(264,250,42),(151,336,39),(235,376,33))
    def t(c):
        Q=pieds(c,F,w=4)
        for i,q in enumerate(Q):
            for j in (6,14,23,30):
                d=(-1)**(i+j//4);a=di(q,j)+62*d;p=q[j];e=p+unit(r_(a))*14
                feuille(c,p,a+d*34,38,10,'senecon',*KA[i%2],k=3,veins=0)
                feuille(c,e,a,46,16,'ovale',*KB[i%2],pet=p,crn=.13,k=6,veins=2)
    def fleurs(c):
        for x,y,r in F:
            for a in (-126,-54,-2,182,90):
                K=('#54248b','#8351ca') if a<-5 else ('#f2ae19','#ffeb69') if a==90 else ('#e3dbfc','#fff8f1')
                petale(c,(x,y),a,r,r*.47,*K,'petale')
                if a>=-2:
                    for d in (-20,0,20):c.line(s3([(x,y),V(x,y)+unit(r_(a+d))*r*.54]),'#4c2673',2)
            boule(c,x,y,6,'#ffc125')
    return t,fleurs

if __name__=='__main__':
    from multiprocessing import Pool
    cv2.setNumThreads(1)
    with Pool(2) as pool:print(pool.map(rendre,sys.argv[1:] or list(RECETTES),chunksize=1))
