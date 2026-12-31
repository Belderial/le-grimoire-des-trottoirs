"""Amaranthacées de Toulouse, cartes 438 à 447. Les planches reprennent les mêmes limbes."""
import plantes18
from plantes18 import *

RECETTES=plantes18.RECETTES
RECETTES.clear()

# Demi-contours, du pétiole à la pointe. Le premier décrochement des arroches est basal.
PTS.update({
 'etalee':[(0,0),(.21,.6),(.14,1),(.29,.76),(.39,.66),(.57,.53),(.82,.26),(1,0)],
 'couchee':[(0,0),(.025,.25),(-.035,.74),(.015,1),(.18,.79),(.28,.8),(.29,.72),(.53,.53),(.84,.24),(1,0)],
 'obier':[(0,0),(.14,.37),(.17,.64),(.27,.64),(.30,.9),(.45,1),(.54,.91),(.58,.68),(.68,.77),(.76,.71),(.77,.53),(.84,.56),(.92,.44),(.96,.2),(1,0)],
 'murs':[(0,0),(.32,.89),(.40,1),(.39,.76),(.57,.91),(.53,.71),(.67,.75),(.63,.56),(.8,.55),(.75,.38),(.91,.32),(.86,.21),(1,0)],
 'fetide':[(0,0),(.34,.85),(.44,1),(.57,.93),(.8,.57),(.99,.16),(1,0)],
 'epazote':[(0,0),(.16,.42),(.25,.78),(.26,.53),(.45,1),(.43,.64),(.64,.97),(.58,.57),(.77,.69),(.75,.38),(.9,.38),(.88,.22),(1,0)]
})
CENDRE=('#66998a','#90bc9b','#e2f2c8')
CITRON=('#7b9f3c','#afc94c','#eaf0a7')
BILLES=('#abc462','#ebea91','#8fa755')
GIVRE=('#b2ce8b','#e4f0c2','#96b998')
MAGENTA=('#bc315a','#ee5771','#8d2a55')

def poudre19(c,p,a,L,r,k):
    rg=R0(int(L*8))
    for j in range(k):
        t=rg.uniform(.13,.88)
        x=rayon16(rayon16(p,a,L*t),a+90,rg.uniform(-1,1)*r*min(.75,t*1.6,(1-t)*1.6))
        c.circ(x*S,rg.uniform(.32,.98)*S,'#fffada',.67)

def grain19(c,p,a,L,R,K=BILLES,n=10):
    trait16(c,p,rayon16(p,a,L),'#93aa67',2)
    for i in range(n):
        x=rayon16(p,a,L*i/(n-1))
        noeud15(c,rayon16(x,a+90,(-1)**i*R*.32),R*(1-.59*i/n),8,K)

def balai19(c,p,a,l,r,K):
    for i in range(6):
        x=rayon16(p,a,i*l*.106)
        grain19(c,x,a+(-1)**i*(42-i*2),l*(.54-i*.035),r*.74,K,8)
    grain19(c,p,a,l,r,K,15)

@carte('amaranthus-blitoides','mur','braise')
def fausseblette19():
    def t(c):
        for i,(x,y) in enumerate(((43,467),(314,444),(67,353),(301,341),(103,252),(252,229))):
            q=tige(c,[B0,(180,416),(x+(-1)**i*80,y+78),(x,y)],7,3,'#cf8066')
            for j in range(6,40,4):
                p=q[j];a=-90+(1 if (j//4+i)%2 else -1)*(78-j*.7)
                feuille(c,rayon16(p,a,8),a,48-j*.34,14-j*.09,'spatule',*G3,pet=p,veins=2)
                noeud15(c,p,6,9,BILLES)
    return t,

def panache19(rouge):
    F=((179,270,-94,176),(123,320,-123,114),(245,351,-60,125),(215,254,-72,117))
    def t(c):
        for i,(x,y,a,l) in enumerate(F):
            q=tige(c,[B0,(x,418),(x,y)],8,4,'#bf5466' if rouge else '#93ae58')
            for j in (9,18,28,37):
                p=q[j];b=-90+(1 if (j//9+i)%2 else -1)*(85-j*.87)
                L=(113-j*1.4)*(1 if i==0 else .8)
                feuille(c,rayon16(p,b,L*.28),b,L,L*.4,'ovale',*(G3 if (i+j)%2 else G2),pet=p,pc='#c55762' if rouge else '#8ab859')
    def f(c):
        for i,(x,y,a,l) in enumerate(F):
            if not rouge:
                for j in range(7):
                    epi=rayon16((x,y),a,l*j*.093)
                    grain19(c,epi,a+(-1)**j*32,l*(.4-j*.021),7,BILLES,11)
                grain19(c,(x,y),a,l,10,BILLES,25)
                continue
            for j in range(6):
                p=rayon16((x,y),a,l*j*.10)
                grain19(c,p,a+(-1)**j*26,l*(.52-.031*j),9,MAGENTA,14)
            grain19(c,(x,y),a,l,13,MAGENTA,30)
    return t,f

@carte('amaranthus-cruentus','ville','ete')
def cruentus19():return panache19(True)

@carte('amaranthus-hybridus','colline','nuit')
def hybride19():return panache19(False)

def valves19(c,p,a,r):
    for s_ in (-1,1):
        feuille(c,p,a+12*s_,r,r*.34,'fetide','#d59157','#dab756','#ffdf88',veins=2,lw=.75)

def arroche19(large):
    F=[(172,240,-104),(86,332,-124),(247,314,-58),(209,198,-78)] if large else [(180,204,-89),(92,297,-108),(276,327,-62),(80,420,-138)]
    def t(c):
        for i,(x,y,a) in enumerate(F):
            q=tige(c,[B0,(x,426),(x,y)],7,3,'#bc735a' if large else '#8cab61')
            for j in (10,19,29,37):
                p=q[j];b=-90+(1 if (j+i)%2 else -1)*(90-.91*j)
                l=(110-j*1.43)*(1 if i==0 else .76)
                k=G4 if large else G3
                feuille(c,rayon16(p,b,17),b,l,l*(.47 if large else .26),'couchee' if large else ('etalee' if j<30 else 'lance'),*k,pet=p,pc='#bd775d')
    def f(c):
        for i,(x,y,a) in enumerate(F):
            l=(116,96,98,78 if large else 44)[i];z=rayon16((x,y),a,l)
            trait16(c,(x,y),z,'#95aa64',3)
            for j in range(8):
                p=rayon16((x,y),a,l*j/7)
                if j<4:valves19(c,p,a+(-1)**j*58,17-j)
                else:noeud15(c,p,6,9,GIVRE)
            if i<3:grain19(c,(x,y),a+42,54,4,GIVRE,7)
    return t,f

@carte('atriplex-patula','canal','aube')
def etalee19():return arroche19(False)

@carte('atriplex-prostrata','canal','crepuscule')
def couchee19():return arroche19(True)

def anserine19(kind,k,r,K,axes,grain=GIVRE,poudre=0,col='#96af72'):
    def t(c):
        for i,(x,y,a,l) in enumerate(axes):
            q=tige(c,[B0,(x+(x-180)*.27,391),(x,y)],7,2.7,col)
            for u,j in enumerate((7,13,20,27,34,39)):
                p=q[j];b=-90+(-1)**(u+i)*(91-j*1.22)
                L=(k-j*k*.012)*(1 if not i else .76)
                z=rayon16(p,b,L*.23)
                feuille(c,z,b,L,r*L,kind,*K[(i+j)%2],pet=p,pc=col,veins=3)
                if poudre:poudre19(c,z,b,L,L*r,poudre)
    def f(c):
        for i,(x,y,a,l) in enumerate(axes):
            if kind=='epazote':
                for j in range(4):
                    p=rayon16((x,y),a,l*j*.19)
                    feuille(c,p,a+(-1)**j*41,56-8*j,6,'lance',*G3,veins=1)
                grain19(c,(x,y),a,l,6,grain,14)
            elif kind=='ovale':
                for j in (-1,0,1):grain19(c,(x,y),a+j*25,l*(1-abs(j)*.25),4.4,grain,12)
            else:balai19(c,(x,y),a,l,9 if not i else 6,grain)
    return t,f

@carte('chenopodium-album-ssp-opulifolium','ville','crepuscule')
def obier19():
    return anserine19('obier',97,.48,[CENDRE,G4],[(174,231,-94,126),(96,346,-130,84),(269,340,-53,90),(83,407,-154,63)],poudre=75)

@carte('chenopodium-murale','mur','braise')
def murs19():
    return anserine19('murs',106,.36,[G2,G3],[(182,186,-94,66),(216,229,-58,48),(123,333,-128,58),(248,296,-47,63),(89,412,-146,53)],BILLES)

@carte('chenopodium-polyspermum','colline','aube')
def polysperme19():
    return anserine19('ovale',85,.33,[G3,G2],[(180,257,-85,144),(90,330,-108,112),(273,368,-73,102),(242,258,-52,92)],('#b65061','#e29684','#802e44'),col='#bb6661')

@carte('chenopodium-vulvaria','canal','hiver')
def fetide19():
    return anserine19('fetide',70,.37,[CENDRE,G4],[(163,310,-102,80),(87,377,-122,70),(269,388,-62,68),(85,457,-156,60),(267,465,-20,53)],poudre=90)

@carte('dysphania-ambrosioides','canal','nuit')
def epazote19():
    return anserine19('epazote',113,.21,[CITRON,G3],[(184,226,-90,138),(109,322,-109,124),(249,286,-69,122),(258,415,-44,80)],BILLES,col='#cc885d')

if __name__=='__main__':
    from multiprocessing import Pool
    cv2.setNumThreads(1)
    with Pool(3) as pool:print(pool.map(rendre,sys.argv[1:] or list(RECETTES),chunksize=1))
