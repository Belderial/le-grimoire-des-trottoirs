"""Quarante peu communes de Toulouse, cartes 398 à 437."""
import plantes17
from plantes17 import *

RECETTES=plantes17.RECETTES
RECETTES.clear()

BL18=('#e0e5f4','#fffdf4')
OR18=('#efaa2d','#ffe25b')
VI18=('#7041ae','#af82eb')
RO18=('#d35b96','#f9aabc')
GR18=('#729047','#acc36a')
BR18=('#673d43','#a15a4a')
R18=rayon16
T18=trait16

def rosette18(c,K,l,r,kind='lance',crn=0):
    for i,a in enumerate((-149,-34,-126,-54,-109,-74,-95)):
        feuille(c,B0,a,l*(.65+i*.053),r,kind,*K[i%2],cv=-(90+a)*.008,veins=0 if kind=='epee' else 3,crn=crn)

def etoile18(c,p,r,n,K,o=-90,co='#efaa30',w=.36):
    for i in range(n):petale(c,p,o+i*360/n,r,r*w,*K,'petale')
    boule(c,*p,r*.18,co)

@carte('ophrys-sphegodes','colline','aube')
def araignee18():
    F=((173,148,1),(102,263,.83),(249,313,.76))
    def t(c):
        pieds(c,F,w=7);rosette18(c,KC,166,21)
    def f(c):
        for x,y,k in F:
            p=(x,y)
            for a in (-92,-173,-7):petale(c,p,a,64*k,17*k,'#7fa64e','#d1d979','ovale')
            for d in (-1,1):
                petale(c,p,-90+47*d,48*k,7*k,'#958349','#c4b65d','lance',crn=.12)
                ell_(c,x+23*d*k,y+26*k,14*k,19*k,'#6d382c')
            petale(c,p,90,75*k,32*k,'#542c33','#7d3b33','petale')
            for d in (-1,1):
                T18(c,(x+13*k*d,y+13*k),(x+9*k*d,y+46*k),'#ab96ac',6*k)
                boule(c,x+12*d*k,y+4*k,4*k,'#284651')
            T18(c,(x-10*k,y+29*k),(x+10*k,y+29*k),'#aca1ba',6*k)
            boule(c,x,y,9*k,'#d7c357')
    return t,f

@carte('orchis-morio','colline','crepuscule')
def bouffon18():
    Q=[]
    def t(c):
        Q.extend(pieds(c,[(201,111),(91,254)],w=8))
        rosette18(c,KA,175,17)
    def f(c):
        for i,q in enumerate(Q):
            for j in range(39,18,-3):
                k=(1-i*.32)*(1.36-j*.014);a=-90+(-1)**(j//3)*52
                p=R18(q[j],a,39*k);x,y=p
                petale(c,q[j],a,50*k,8*k,'#9055aa','#c880c5')
                for d in (-1,0,1):petale(c,p,90+d*51,33*k,16*k,'#87348c','#cf57ae','petale')
                petale(c,p,90,24*k,11*k,'#efb3db','#fff3f3','petale')
                for d in (-1,0,1):boule(c,x+d*6*k,y+(12+4*(d==0))*k,2.4*k,'#8e2478')
                for d in (-1,0,1):
                    petale(c,p,-90+d*40,24*k,10*k,'#9b479d','#d689cd','ovale')
                    T18(c,p,R18(p,-90+d*40,21*k),'#507c54',2)
    return t,f

@carte('gladiolus-segetum','ville','nuit')
def glai18():
    Q=[]
    def t(c):
        Q.extend(pieds(c,[(136,108),(245,245)],w=7))
        for i,a in enumerate((-119,-61,-108,-73,-93)):
            feuille(c,B0,a,226+31*i,11,'epee',*KC[i%2],veins=0)
    def f(c):
        for i,q in enumerate(Q):
            for j in range(38,14,-6):
                z=q[j];a=-28-124*i;k=(1-.28*i)*(1.26-j*.012)
                petale(c,z,a-32*(-1)**i,60*k,10*k,*GR18,'lance')
                p=R18(z,a,38*k)
                petale(c,z,a,48*k,11*k,'#9a2c71','#d94d82')
                for d in (-65,60,-38,37,-12,12):
                    petale(c,p,a+d,48*k,15*k,'#af245d','#fc6598','petale')
                    if abs(d)>25:T18(c,p,R18(p,a+d,32*k),'#ffe3eb',6*k)
    return t,f

def cloche18(c,p,r,a):
    z=R18(p,a,r*.88)
    for d in (-25,0,25):petale(c,p,a+d,r, r*.31,*VI18,'spatule')
    for j in range(5):petale(c,z,a+j*72,r*.42,r*.19,'#6743ad','#b399ff','lance')
    T18(c,z,R18(z,a+5,r*.68),'#eee6ff',3)

@carte('campanula-muralis','mur','hiver')
def murale18():
    F=((161,158,56),(77,252,44),(257,211,51),(160,309,41),(272,350,34))
    def t(c):
        pieds(c,F,w=4)
        for i,(x,y) in enumerate(((139,229),(228,282),(89,359),(207,382),(285,443),(91,457),(175,472))):
            ronde(c,x,y,36+i*2,-100+i*43,KA[i%2],pet=B0,n=9,creux=.25)
    def f(c):
        for x,y,r in F:
            for a in range(-90,270,72):petale(c,(x,y),a,r,r*.44,*VI18,'ovale')
            for a in range(-90,270,72):T18(c,(x,y),R18((x,y),a,r*.61),'#674398',2)
            boule(c,x,y,7,'#eeeafa')
    return t,f

@carte('campanula-rapunculoides','colline','ete')
def rampe18():
    Q,t=tiges15([(118,97),(263,282)],KA,6,kind='coeur',L=88,R=33,js=(4,9,14,19),crn=.08)
    def f(c):
        for i,q in enumerate(Q):
            for j in range(18,40,6):
                a=-15+210*i;k=(1-i*.22)*(1.37-j*.014)
                p=R18(q[j],a,44*k)
                T18(c,q[j],p,w=3)
                for d in (-60,0,60):petale(c,p,90+d,23*k,5,*GR18,'lance')
                cloche18(c,p,54*k,71+i*42)
    return t,f

@carte('cerastium-fontanum','ville','aube')
def ceraiste18():
    F=((166,153,41),(83,242,34),(263,202,36),(222,299,28),(117,341,26))
    Q,t=tiges15(F,KB,5,L=65,R=20,js=(7,16,25,32),face=True,veins=2)
    def f(c):
        for q,(x,y,r) in zip(Q,F):
            poils(c,q,24,5,'#dae9c3')
            fendue(c,x,y,r,o=x,ec=9,w=.23,sep=1.18)
    return t,f

def rubia18(baies):
    F=((175,131),(113,244),(245,266))
    Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6 if baies else 4))
        for i,q in enumerate(Q):
            for j in ([6,14,23,32] if i==0 else [16,27]):
                for k in range(6 if baies else 8):
                    a=k*(60 if baies else 45)+j
                    feuille(c,q[j],a,(74 if baies else 62)*(1-.19*i),16 if baies else 8,'lance',*(KA if baies else KB)[k%2],veins=1,crn=.05 if baies else 0)
    def f(c):
        for i,q in enumerate(Q):
            for j in range(27,40,4):
                for d in (-1,1):
                    p=q[j];a=-90+53*d;z=R18(p,a,53-(j-28)*2)
                    T18(c,p,z,w=2)
                    for h in (-41,7,51):
                        e=R18(z,a+h,21)
                        T18(c,z,e,w=1.6)
                        if baies and i!=0:boule(c,*e,11,'#372945' if j>29 else '#92aa4e')
                        else:etoile18(c,e,14 if baies else 10,5 if baies else 4,('#a8c454','#e6e891') if baies else BL18,j,w=.25)
    return t,f

@carte('galium-mollugo','canal','ete')
def blanc18():return rubia18(False)

@carte('rubia-peregrina','mur','crepuscule')
def garance18():return rubia18(True)

@carte('gaura-lindheimeri','ville','aube')
def gaura18():
    F=((178,121),(86,215),(267,193),(199,292))
    Q,t=tiges15(F,KC,4,'#a66766','lance',82,11,(4,9,14,19,24,29))
    def f(c):
        for i,q in enumerate(Q):
            for z in range(3):
                p=q[39-6*z];a=(-1)**(z+i)
                if z==1:petale(c,p,-90+a*41,55,7,*RO18);continue
                k=(1-i*.1)
                for d in (-66,-22,22,66):petale(c,p,-90+d+a*13,46*k,14*k,*((BL18,('#efb7c1','#fffafa'))[z//2]),'petale')
                for d in range(-35,36,10):
                    e=R18(p,90+d,39*k);T18(c,p,e,'#fff2e4',1.45);boule(c,*e,2.7,'#ffb541')
    return t,f

@carte('epilobium-parviflorum','canal','hiver')
def epi18():
    F=((188,134),(103,225),(266,262))
    Q,t=tiges15(F,KA,6,kind='lance',L=103,R=17,js=(6,13,20,27),face=True,crn=.043)
    def f(c):
        for i,q in enumerate(Q):
            poils(c,q,30,4,'#f9f4dc')
            for j in (25,31,37):
                a=-90+(-1)**(j//2+i)*28;z=R18(q[j],a,69)
                petale(c,q[j],a,74,4,'#85525e','#b57775','epee')
                if j==37:petale(c,z,a,22,7,*RO18);continue
                fendue(c,*z,33-i*5,'#d15f96','#fda6cf',o=j,n=4,ec=12,w=.26)
                etoile18(c,z,8,4,BL18,co='#ffdb74')
    return t,f

@carte('lithospermum-officinale','canal','braise')
def gremil18():
    Q,t=tiges15([(162,117),(90,224),(260,183)],KC,6,kind='lance',L=106,R=18,js=range(5,37,4),veins=5,ec=56)
    def f(c):
        for i,q in enumerate(Q):
            for j in range(19,40,3):
                z=R18(q[j],-90+(-1)**j*55,30)
                T18(c,q[j],z,w=3)
                if j>29:etoile18(c,z,20-i*2,5,('#dde8b6','#fffcde'),co='#98aa62')
                else:
                    for k in range(4):petale(c,z,-153+k*42,20,4,*GR18,'lance')
                    for d in (-1,1):boule(c,z[0]+d*8,z[1]-7,8,'#f7efdb')
    return t,f

@carte('viola-alba','colline','hiver')
def blanche18():
    F=((168,166,52),(83,260,40),(252,240,45),(201,330,31))
    def t(c):
        pieds(c,F,w=4)
        for i,(x,y,a,l) in enumerate([(154,313,-125,69),(251,370,-49,71),(96,393,-125,72),(175,420,-80,88),(263,466,-9,59),(109,476,-154,67)]):
            feuille(c,(x,y),a,l,l*.67,'coeur',*KA[i%2],pet=B0,crn=.08,k=9)
    def f(c):
        for x,y,r in F:
            for a in (-119,-56,6,166,85):petale(c,(x,y),a,r,r*.47,*BL18,'petale')
            for a in (68,84,101):T18(c,(x,y),R18((x,y),a,r*.6),'#9676b5',1.8)
            boule(c,x,y,5,'#eaa22d')
    return t,f


@carte('verbascum-pulverulentum','ville','nuit')
def mousse18():
    Q=[]
    def t(c):
        Q.extend(pieds(c,[(182,93)],w=9,col='#b4bd91'))
        rosette18(c,KD,183,43,'ovale',.07)
        alt(c,Q[0],(9,13,17,21),120,38,'ovale',KD,ec=75,dl=.15,crn=.065)
    def f(c):
        q=Q[0]
        for j in (20,24,28,32,36):
            for d in (-1,1):
                u=R18(q[j],-90+d*58,(40-j)*7)
                v=u+[d*8,-46]
                z=tige(c,[q[j],u,v],5,2,'#b5bd91')
                for i in range(13,40,4):
                    p=z[i]
                    if (i+j+d)%5<2:boule(c,*p,7,'#cedeae');continue
                    fleur5(c,*p,15+(i+j)%6,.46,*OR18,o=i,co='#a45b28')
        for p in q[32::2]:fleur5(c,*p,14,.48,*OR18)
    return t,f

@carte('pallenis-spinosa','colline','ete')
def pallenis18():
    F=((183,158,49),(84,255,36),(268,291,38),(161,346,26))
    Q,t=tiges15(F,KD,5,kind='lance',L=88,R=16,js=(5,12,19,25,32))
    def f(c):
        for x,y,r in F:
            for a in range(-95,265,36):
                feuille(c,(x,y),a,r*1.67,r*.23,'lance',*KC[(a//36)%2],veins=0)
                T18(c,R18((x,y),a,r*1.4),R18((x,y),a,r*1.85),'#dac385',2)
            soleil(c,x,y,r,((20,1,.119,*OR18),))
            noeud15(c,(x,y),r*.57,58,('#dd8e1e','#ffbd27','#ecab23'))
    return t,f

@carte('dittrichia-viscosa','mur','braise')
def glue18():
    Q,t=tiges15([(175,99),(79,216),(277,166)],KA,6,'#ac8158','lance',87,16,range(4,36,3),crn=.08,ec=67)
    def f(c):
        for i,q in enumerate(Q):
            for j in range(24,40,3):
                a=-90+(-1)**j*54
                z=R18(q[j],a,43)
                petale(c,q[j],a,42,7,*GR18)
                soleil(c,*z,27-i*4,((14,1,.11,*OR18),))
                noeud15(c,z,11-i,21,('#e38510','#ffb718'))
    return t,f

@carte('carduus-tenuiflorus','ville','crepuscule')
def aigu18():
    Q,t=tiges15([(174,199),(83,301),(255,337)],KC,8,kind='senecon',L=120,R=41,js=(4,9,15,21,29),ec=65,crn=.13,k=6)
    def f(c):
        for i,q in enumerate(Q):
            for j in range(5,36,3):
                petale(c,q[j],-90+(-1)**j*48,20,5,*GR18,'lance')
            for d in (0,-2,2,-1,1):
                a=-90+d*17;k=1-.18*i
                p=R18(q[-1],a,(58-11*abs(d))*k)
                petale(c,q[-1],a,58*k,12*k,*GR18,'ovale')
                for h in range(-45,46,15):
                    petale(c,p,a+h,34*k,3*k,'#af4099','#f4acdf','spatule')
                    T18(c,p,R18(p,a+h,(42-h%8)*k),'#efc4f1',1.25)
                for j in range(10,45,11):
                    for z in (-1,1):
                        petale(c,R18(p,a+180,j*k),a+z*38,25*k,5*k,'#63865a','#98b565','lance')
    return t,f

def croix18(n):
    jaune=n!=20
    r={17:20,18:11,19:32,20:7}[n]
    K={17:KB,18:KA,19:KC,20:KA}[n];Q=[]
    def t(c):
        F={17:[(190,122),(102,227),(245,262)],18:[(165,119),(49,252),(300,217)],19:[(170,134),(92,233),(254,246)],20:[(167,196),(51,351),(301,337),(136,379)]}[n]
        Q.extend(pieds(c,F,w=4 if n!=19 else 7,k=.11 if n==18 else .54))
        for i,q in enumerate(Q):
            if n==20:
                for j in (7,14,21,28):
                    pinnee(c,q[j],di(q,j)+(-1)**j*59,112 if i==0 else 64,6,36 if i==0 else 21,*K[j%2],kind='senecon',ratio=.22)
            else:alt(c,q,range(4,26,3 if n==19 else 5),102 if i==0 else 78,19 if n==19 else 32,'lance' if n==19 else 'senecon',K,ec=63,crn=.015 if n==19 else .08)
    def f(c):
        for i,q in enumerate(Q):
            for j in range(21,34,2):
                a=di(q,j)+(-1)**(j//2)*(11 if n==18 else 28)
                if n==17:
                    p=R18(q[j],a,24);T18(c,q[j],p,w=3)
                    boule(c,*p,8,'#92a853');T18(c,p,R18(p,a,13),w=2)
                elif n==20:
                    p=R18(q[j],a,18);T18(c,q[j],p)
                    for d in (-4,4):boule(c,p[0]+d,p[1],5,'#abc965')
                else:petale(c,q[j],a,43 if n==18 else 67,3,*GR18,'epee')
            for j in range(8):
                a=47*j;z=R18(q[36+j%4],a,r*1.15)
                T18(c,q[34],z,w=2)
                if j%4==0:boule(c,*z,r*.36,'#b4ce6f');continue
                k=(('#cc591c','#ff9028') if j%2 else ('#ae4327','#ee711b')) if n==19 else OR18 if jaune else BL18
                etoile18(c,z,r*(1-i*.1),4,k,a,co='#ffdf62' if n==19 else '#e99113',w=.47)
    return t,f

@carte('rapistrum-rugosum','ville','ete')
def rapistre18():return croix18(17)
@carte('sisymbrium-officinale','mur','hiver')
def chantre18():return croix18(18)
@carte('cheiranthus-cheiri','mur','nuit')
def ravenelle18():return croix18(19)
@carte('lepidium-didymum','ville','aube')
def corne18():return croix18(20)

def legume18(n):
    F=[(180,126),(101,266),(249,224)] if n!=21 else [(151,213),(69,323),(263,266),(223,396)]
    Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=5))
        for i,q in enumerate(Q):
            for j in ((6,13,20,27) if i==0 else (12,21,30)):
                a=-90+(-1)**(j+i)*65;k=(1-.17*i)*(1-j*.009)
                p=R18(q[j],a,55*k)
                trefle(c,p,a,57*k,(23 if n==21 else 14)*k,KA[(j+i)%2],pet=q[j],ec=59,crn=.08 if n!=24 else 0,veins=4)
                if n==24:
                    for d in (-1,1):feuille(c,q[j],a+d*36,31,9,'lance',*KB[0],veins=1)
    def f(c):
        for i,q in enumerate(Q):
            if n==21:
                x,y=q[-1];p=(x,y-14)
                for j in range(19):
                    a=j*137.5;z=R18(p,a,29*math.sqrt(j/19))
                    petale(c,z,a,25,3,'#945038','#d6ac6a','lance')
                    pois(c,*z,13,a,BL18,('#e7c2ac','#f3d9bd'))
            elif n==24:
                p=q[-1]
                for d in (-1,1):
                    a=-90+d*33
                    if i==1 or (i==2 and d==1):petale(c,p,a,98,4,'#855336','#c58b3d','lance')
                    else:pois(c,*p,40,a,OR18,('#df821c','#ffb237'))
            else:
                for j in range(39,24 if n==22 else 30,-1):
                    d=(-1)**j;p=q[j];r=(20 if n==22 else 14)*(1-i*.13)*(1-(j-28)*.03)
                    z=R18(p,90+d*70,r)
                    T18(c,p,z,w=2)
                    pois(c,*z,r,90+d*56,BL18 if n==22 else OR18,('#dad8e3','#fff9ec') if n==22 else ('#e5990e','#ffce21'))
    return t,f

@carte('trifolium-scabrum','colline','crepuscule')
def rude18():return legume18(21)
@carte('melilotus-alba','canal','nuit')
def blanc_s18():return legume18(22)
@carte('melilotus-indicus','ville','braise')
def indien18():return legume18(23)
@carte('lotus-angustissimus','colline','ete')
def grele18():return legume18(24)

@carte('sedum-telephium','mur','hiver')
def reprise18():
    Q,t=tiges15([(180,159),(89,247),(252,289)],KC,10,'#b36a69','ovale',102,36,(5,11,17,23,29),crn=.086,ec=75)
    def f(c):
        for i,q in enumerate(Q):
            for j in range(7):
                a=-155+j*21
                p=R18(q[35],a,69-i*7)
                T18(c,q[33],p,'#ad755e',4)
                for k in range(8):
                    z=R18(p,k*137,7*math.sqrt(k))
                    if k%3==0:boule(c,*z,7,'#a64671')
                    else:etoile18(c,z,12,5,RO18 if j%2 else ('#ee82ab','#ffd7d9'),o=k,w=.24)
    return t,f

@carte('elodea-nuttallii','canal','crepuscule')
def eau18():
    def t(c):
        for i,x in enumerate((133,266,73,203)):
            q=tige(c,[B0,(x+50,395),(x-46,283),(x,121+i*59)],5,3,'#789840')
            for j in range(6,40,3):
                for a in (-1,0,1):
                    feuille(c,q[j],di(q,j)+a*81+j%7,74-j*.9,6,'lance',*KB[(a+j)%2],cv=a*.96 if a else .46,veins=0)
    def f(c):
        p=(133,121)
        for x,y in ((168,80),(89,112)):
            T18(c,p,(x,y),'#dfcad7',1.4)
            f3(c,x,y,17)
    return t,f

@carte('potamogeton-crispus','canal','aube')
def crepu18():
    def t(c):
        for i,x in enumerate((180,93,260)):
            q=pieds(c,[(x,174+i*74)],w=6)[0]
            alt(c,q,range(4,40,4),136 if not i else 98,19,'lance',KC,ec=48,cv=.34,crn=.18,k=9,veins=0)
        T18(c,(180,176),(180,93),w=5)
    def f(c):epidense(c,(180,141),-90,55,12,[GR18,('#896536','#c59762')],n=14,fin=.95,w=.45)
    return t,f

@carte('persicaria-lapathifolia','canal','ete')
def renouee18():
    Q,t=tiges15([(182,183),(92,263),(245,290)],KA,7,'#b95659','lance',129,27,(6,13,20,27),ec=60,veins=6)
    def f(c):
        for i,q in enumerate(Q):
            for j in (6,13,20,27):petale(c,q[j],di(q,j),29,8,'#c89e78','#e6c6a9','epee')
            a=-123+i*22
            for j in range(18):
                p=rep(q[-1],a,100,.48,j*5,0)
                for k in (-1,0,1):boule(c,p[0]+k*10,p[1]+(k+j)%4,6,(RO18+BL18)[(j+k)%4])
    return t,f


@carte('juncus-conglomeratus','canal','aube')
def jonc18():
    Q=[]
    def t(c):
        for i,x in enumerate((171,104,235,48,284,72,200,146,224)):
            y=[93,181,137,313,252,238,218,191,291][i]
            q=pieds(c,[(x,y)],w=8,k=.32,col=('#588669','#94ae74','#588865')[i%3])[0]
            Q.append(q)
            c.line(s3(q+[1,0]),'#b9ca82',1.2)
            petale(c,q[0],di(q,0),75+i%3*13,6,'#945745','#bf8459','epee')
    def f(c):
        for i,q in enumerate(Q[:3]):
            d=(-1)**i
            p=q[29];z=p+[33*d,1]
            T18(c,p,z,w=4)
            for k in range(32):
                a=k*137.5;u=R18(z,a,5*math.sqrt(k))
                etoile18(c,u,8,6,('#6c3931','#a45636') if k%2 else ('#a55b38','#cd8644'),k,w=.21,co='#edc785')
    return t,f

@carte('juncus-articulatus','canal','ete')
def articule18():
    Q=[]
    def t(c):
        Q.extend(pieds(c,[(163,197),(115,334),(242,286)],w=7))
        for i,q in enumerate(Q):
            for j in (5,17):
                z=R18(q[j],di(q,j)+(-1)**(j//4+i)*32,146)
                u=pieds(c,[z],b=q[j],w=9,k=.2)[0]
                for h in range(6,36,6):T18(c,u[h]-[4,0],u[h]+[4,0],'#537759',2)
    def f(c):
        for i,q in enumerate(Q):
            for a in range(-142,-26,28):
                z=R18(q[-1],a,71-i*12)
                T18(c,q[-1],z,w=3)
                for d in (-41,12,54):
                    p=R18(z,a+d,28-i*4)
                    T18(c,z,p)
                    for h in (-67,-32,0,38,77):petale(c,p,a+h,16,5,*BR18,'lance')
                    boule(c,*p,5,'#b07448')
    return t,f

def laiche18(mode):
    haut=mode=='haute';rive=mode=='rive'
    Q=[]
    def t(c):
        Q.extend(pieds(c,[(182,170),(117,284),(239,258)],w=5,k=.28))
        touffe15(c,.82 if haut else 1.06,KC)
        for i in range(6):
            a=-138+19*i;p=R18(B0,a,55)
            feuille(c,B0,a,231+i*13,12 if rive else 6,'epee',*KA[i%2],veins=0,cv=(a+90)*.013)
            if haut:petale(c,B0,a,112,7,'#956044','#c49b58','epee')
    def f(c):
        for i,q in enumerate(Q):
            k=1-i*.17
            for j in ((23,30,36) if not haut else (26,33)):
                p=q[j];d=(-1)**(j//3+i);a=di(q,j)+d*23
                feuille(c,p,a+d*8,111*k if not haut else 76*k,6,'epee',*KA[1],veins=0)
                z=R18(p,a,30*k);T18(c,p,z,w=3)
                if rive and j==23:z=p+[42*d,0];T18(c,p,z,w=3);a=90-d*16
                K=[('#557641','#90a757'),('#95a455','#bcc979')] if mode=='velue' else [BR18,('#62383b','#a36846')] if haut else [('#61472e','#98713f'),('#817046','#b49359')]
                epidense(c,z,a,(94 if rive else 64)*k,(17 if rive else 13)*k,K,n=26,fin=.74,w=.36)
                if mode=='velue':
                    for b in range(5,63,5):
                        for h in (-1,1):
                            v=R18(z,a,b*k)
                            T18(c,v,R18(v,a+h*43,22*k),'#e5e9be',1)
                if haut:
                    for b in range(9,45,6):
                        for h in (-1,1):
                            v=R18(z,a,b*k)
                            T18(c,v,R18(v,a+h*56,23*k),'#f8f2d3',1.8)
            epidense(c,q[-1],di(q,38),78*k,11*k,[BR18,('#994c34','#cd8843')],n=24,fin=.8)
    return t,f

@carte('carex-riparia','canal','crepuscule')
def rive18():return laiche18('rive')
@carte('carex-elata','canal','hiver')
def haute18():return laiche18('haute')
@carte('carex-hirta','colline','aube')
def velue18():return laiche18('velue')

def graminee18(mode):
    F={'millet':[(147,108),(248,212)],'vulpin':[(179,78),(105,199),(228,172),(270,251)],
       'roseau':[(165,135),(102,256),(248,191)],'bois':[(136,130),(249,206)],
       'flouve':[(188,114),(92,226),(251,259),(149,281)]}.get(mode,[(183,91),(87,206),(264,151)])
    Q=[]
    def t(c):
        if mode=='agrostis':rampant(c)
        Q.extend(pieds(c,F,w=6 if mode=='roseau' else 4,k=.36,col='#95a567'))
        touffe15(c,.77,KB)
        for i,q in enumerate(Q):
            alt(c,q,(6,13,21) if mode in ('agrostis','fleole','roseau') else (4,11,17),159 if i==0 else 99,17 if mode=='roseau' else 12 if mode=='bois' else 5,'epee',KC if mode=='roseau' else KA,ec=24 if mode in ('vulpin','millet') else 42,cv=.78 if mode=='bois' else .45,veins=0)
            for j in (6,13,21):boule(c,*q[j],3.2,'#acbd7f')
    def f(c):
        for i,q in enumerate(Q):
            k=1-i*.115
            if mode in ('agrostis','millet','roseau'):
                for j in range(22,39,3):
                    a=di(q,j);r=(39-j)*4.3+24
                    for d in [-1,1]:
                        b=a+d*(46 if mode!='roseau' else 28)
                        z=R18(q[j],b,r*k)
                        T18(c,q[j],z,w=2)
                        for h in range(3 if mode=='roseau' else 5):
                            p=q[j]+(z-q[j])*(.37+h*.14)
                            e=R18(p,b-32*d+h*6,21*k+(h%3)*6)
                            T18(c,p,e,'#cfb982',1.2)
                            if mode=='roseau':
                                epidense(c,e,b-13*d,16*k,7*k,[('#98708c','#d499a4'),('#988054','#e0c274')],n=5,fin=.5)
                            else:
                                for u in (-14,14):
                                    petale(c,e,b+u,(13 if mode=='agrostis' else 18)*k,3.8*k,*(('#a65670','#d6939b') if mode=='agrostis' else ('#a88a53','#edd394')),'ovale')
            elif mode=='bois':
                for j in range(19,39,4):
                    a=di(q,j)+(-1)**(j//4)*29
                    epiplat(c,q[j],a,60*k,22*k,6,KB,cv=.28,ar=25*k,tranche=True)
            else:
                vul=mode=='vulpin';flo=mode=='flouve'
                a=di(q,37)
                K=[BR18,('#755568','#aa8398')] if vul else [GR18,('#b59038','#f5d875')] if flo else [('#7f924e','#b4cb79'),('#b08d89','#e3c0ac')]
                p=q[27 if flo else 23];l=(106 if flo else 152)*k
                epidense(c,p,a,l,(11 if vul else 22 if flo else 17)*k,K,n=31 if flo else 52,fin=.23 if vul or flo else .95,l=1.6 if flo else 1,w=.32)
                for j in range(3,41):
                    b=a+(-1)**j*(22 if vul else 54)
                    z=R18(p,a,j*l/41);u=R18(z,b,(30 if vul else 23)*k)
                    T18(c,z,u,'#ecdb99' if not vul else '#b77f70',1.1)
                    if not vul:boule(c,*u,2.4,'#e1ba76' if flo else '#d79eb8')
    return t,f

@carte('agrostis-stolonifera','canal','hiver')
def agrostis18():return graminee18('agrostis')
@carte('phalaris-arundinacea','canal','nuit')
def phalaris18():return graminee18('roseau')
@carte('brachypodium-sylvaticum','colline','crepuscule')
def bois18():return graminee18('bois')
@carte('phleum-pratense','ville','ete')
def fleole18():return graminee18('fleole')
@carte('anthoxanthum-odoratum','colline','braise')
def flouve18():return graminee18('flouve')
@carte('alopecurus-myosuroides','ville','aube')
def vulpin18():return graminee18('vulpin')
@carte('piptatherum-miliaceum','mur','hiver')
def millet18():return graminee18('millet')


if __name__=='__main__':
    from multiprocessing import Pool
    cv2.setNumThreads(1)
    with Pool(3) as pool:print(pool.map(rendre,sys.argv[1:] or list(RECETTES),chunksize=1))
