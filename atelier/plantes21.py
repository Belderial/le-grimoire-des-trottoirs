"""Lot 21. Dessins des cartes, sur le modele d'atelier/modele_dessin.py."""
import plantes20
from plantes20 import *

RECETTES=plantes20.RECETTES
RECETTES.clear()

LAINE=(('#a9c0a2','#d3dfc2','#fbfdea'),('#98b295','#c4d4b6','#f2f8e0'))
def fleur4(c,x,y,r,w,ca,cb,o=45,co='#e9df8c',nerv=None):
    for i in range(4):
        a=o+90*i;petale(c,(x,y),a,r,r*w,ca,cb,'petale')
        if nerv:
            for d in (-11,0,11):trait16(c,rayon16((x,y),a+d,r*.25),rayon16((x,y),a+d,r*.82),nerv,1.2)
    boule(c,x,y,r*.16,co)
def folioles21(c,b,a,L,n,r,K,kind='ovale',ratio=.45,crn=0,k=6,w=2.6):
    """Feuille en plume, folioles nettes et espacées."""
    z=rayon16(b,a,L);trait16(c,b,z,K[1],w)
    for i in range(n):
        p=b+(z-b)*(.24+.66*i/n)
        for d in (-1,1):feuille(c,p,a+d*68,r,r*ratio,kind,*K,veins=1,crn=crn,k=k)
    feuille(c,z,a,r*1.15,r*ratio*1.15,kind,*K,veins=2,crn=crn,k=k)
def massette21(c,q,y,h,w,ecart,male):
    """Épi de massette : y haut de la partie brune, h sa hauteur, ecart : tige nue sous la partie mâle."""
    x=q[39][0];tige(c,((x,y-ecart-male),(x,y-ecart-male/2),(x,y-ecart)),w*.16,w*.42,'#c9a457');petale(c,(x,y-ecart+2),-90,male,w*.26,'#b98f48','#e2c377','ovale')
    c.fill(s3([(x-w/2,y+w*.3),(x-w*.36,y),(x+w*.36,y),(x+w/2,y+w*.3),(x+w/2,y+h-w*.3),(x+w*.36,y+h),(x-w*.36,y+h),(x-w/2,y+h-w*.3)]),'#6b3a26')
    c.fill(s3([(x,y),(x+w*.36,y),(x+w/2,y+w*.3),(x+w/2,y+h-w*.3),(x+w*.36,y+h),(x,y+h)]),'#8a4f33')
    for i in range(int(h/5)):trait16(c,(x-w*.34,y+5+i*5),(x+w*.34,y+4+i*5),'#a5694a' if i%2 else '#5a2f20',1)
def balsamine21(c,x,y,k,d,haut,bas,eperon):
    p=V(x,y);tige(c,(p+V(d*6,-4)*k,p+V(d*34,-4)*k,p+V(d*44,-22)*k),9*k,2*k,eperon)
    petale(c,p+V(0,4)*k,-90-d*6,36*k,19*k,*haut,'petale')
    for a in (62,118):petale(c,p+V(0,-2)*k,a,42*k,19*k,*bas,'petale')
    boule(c,*(p+V(0,3)*k),5.5*k,'#f6d65e')
    for h in (-3,3):boule(c,*(p+V(h,10)*k),1.5*k,'#b5523a')

@carte('typha-latifolia','canal','ete')
def latifolia21():
    F=((180,120),(92,210),(272,196));Q=[]
    def t(c):
        for n,(x,a,l,v) in enumerate(((-52,-112,300,.16),(54,-69,310,-.16),(-30,-101,372,.1),(32,-80,366,-.1),(-70,-124,226,.2),(72,-57,232,-.2),(-12,-96,300,.05),(14,-85,306,-.05))):feuille(c,(180+x*.7,524),a,l,11,'epee',*GLAUQUE[n%2],veins=0,cv=v)
        for x,y in F:Q.append(tige(c,(B0,(180+(x-180)*.8,(y+522)/2),(x,y+50)),6,5,'#8fb07a'))
    def f(c):
        for (x,y),q,k in zip(F,Q,(1,.82,.84)):massette21(c,q,y+62*k-10,118*k,27*k,0,58*k)
    return t,f

@carte('typha-angustifolia','canal','crepuscule')
def angustifolia21():
    F=((184,120),(98,186),(266,176),(138,262));Q=[]
    def t(c):
        for n,(x,a,l,v) in enumerate(((-50,-108,320,.16),(54,-71,326,-.16),(-30,-99,396,.1),(32,-82,390,-.1),(-66,-118,246,.2),(68,-61,250,-.2),(-8,-94,330,.04),(12,-87,340,-.04))):feuille(c,(180+x*.7,524),a,l,4.6,'epee',*KE[n%2],veins=0,cv=v)
        for x,y in F:Q.append(tige(c,(B0,(180+(x-180)*.8,(y+522)/2),(x,y)),4.6,3,'#9dbb7e'))
    def f(c):
        for (x,y),q,k in zip(F,Q,(1,.84,.86,.7)):massette21(c,q,y+96*k,112*k,13*k,26*k,66*k)
    return t,f

@carte('impatiens-balfourii','mur','aube')
def balfour21():
    F=((180,210),(96,286),(270,272));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=7,col='#c08a7a'))
        for i,q in enumerate(Q):alt(c,q,(5,12,19,26,32) if not i else (17,25,32),84 if not i else 60,27 if not i else 20,'ovale',KA,ec=66,crn=.07,k=12,veins=4)
    def f(c):
        for (x,y),k in zip(F,(1,.8,.82)):
            for dx,dy,d in ((-44,-34,-1),(42,-22,1),(4,-74,1)):
                p=V(x+dx*k,y+dy*k);tige(c,((x,y),(x+dx*k*.4,y+dy*k-16),p+V(0,-22*k)),2.4,1.4,'#b98a86');balsamine21(c,*p,k,d,('#efe9f2','#ffffff'),('#d9539f','#f59acb'),'#f4e4ec')
            petale(c,(x+18*k,y-4),-50,26*k,4,'#7ca25c','#bcd68a','ovale')
    return t,f

@carte('impatiens-glandulifera','canal','crepuscule')
def himalaya21():
    F=((180,178),(90,268),(274,258));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=11,col='#b5606a'))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,14,22,30) if not i else (18,28)):
                for d in (-1,1,.35*(-1)**n):feuille(c,q[j],-90+d*68,(96 if not i else 64)-n*8,(17 if not i else 12),'lance',*KE[(n+(d>0))%2],crn=.12,k=14,veins=3)
    def f(c):
        for (x,y),k in zip(F,(1.12,.84,.86)):
            for dx,dy,d in ((-40,-26,-1),(42,-20,1),(0,-58,1),(-4,8,-1)):
                p=V(x+dx*k,y+dy*k);tige(c,((x,y+6),(x+dx*k*.4,y+dy*k-16),p+V(0,-22*k)),2.4,1.4,'#b0566a');balsamine21(c,*p,k,d,('#a83a80','#d873b0'),('#c9488f','#f08cc0'),'#9c3a5e')
    return t,f

@carte('mahonia-aquifolium','ville','braise')
def mahonia21():
    F=((180,196),(92,284),(274,270));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=9,col='#94765f'))
        for i,q in enumerate(Q):
            for n,j in enumerate((7,15,23,31,37) if not i else (20,29,37)):
                folioles21(c,q[j],-90+(-1)**(n+i)*(74-n*3),(112 if not i else 78)-n*6,3,(40 if not i else 29)-n,KE[n%2] if n!=1 else ('#8a4a52','#b8736a','#f2c9b0'),'ovale',.5,.2,5)
    def f(c):
        for (x,y),k in zip(F,(1,.78,.8)):
            for a,L in ((-128,54),(-52,54),(-106,80),(-74,82),(-90,62)):
                for m in range(7):
                    p=rayon16((x,y),a,(14+m*(L-12)/6)*k)
                    for d in (-1,1):
                        z=p+V(d*(8-m*.7)*k,-2);boule(c,*z,(7.6-m*.5)*k,'#eab61f' if (m+(d>0))%2 else '#ffd84a','#fff6c0')
    return t,f

@carte('viburnum-lantana','colline','nuit')
def lantane21():
    F=((180,170,1),(90,262,.72),(274,250,.74));Q=[]
    def t(c):
        Q.extend(pieds(c,[(x,y+26*k) for x,y,k in F],w=9,col='#a58d76'))
        for i,q in enumerate(Q):paires(c,q,(8,18,28) if not i else (20,31),96 if not i else 64,33 if not i else 22,'ovale',LAINE if i==2 else KD,ec=72,crn=.08,k=16,veins=6)
    def f(c):
        for i,(x,y,k) in enumerate(F):
            b=V(x,y+26*k)
            for m in range(26):
                u=math.sqrt((m+.5)/26);p=V(x+62*k*u*math.cos(m*2.4),y+27*k*u*math.sin(m*2.4))
                trait16(c,b,p,'#b9b88a',1.5)
            for m in range(26):
                u=math.sqrt((m+.5)/26);p=V(x+62*k*u*math.cos(m*2.4),y+27*k*u*math.sin(m*2.4))
                if i==2:ell_(c,p[0],p[1],7.5*k,9.5*k,'#2a2030' if m%3==0 else '#d2382e');boule(c,p[0]-1,p[1]-2,3*k,'#e9685a' if m%3 else '#4b4058')
                else:fleur5(c,*p,10.5*k,.5,'#ece6d6','#fffdf2',o=m*31,co='#eadb8a',cr=.2)
    return t,f

@carte('knautia-integrifolia','colline','ete')
def knautie21():
    F=((180,140,40),(92,226,31),(268,214,32),(128,322,24));Q=[]
    def t(c):
        for n,a in enumerate((-166,-14,-146,-34)):feuille(c,B0,a,106,17,'senecon',*KA[n%2],veins=2)
        Q.extend(pieds(c,F,w=5,col='#9dba7a'));[poils(c,q,26,5) for q in Q]
        for i,q in enumerate(Q):paires(c,q,(13,24) if i<3 else (25,),62 if not i else 42,7,'lance',KA,ec=40,veins=1)
    def f(c):
        for x,y,r in F:
            for a in range(8,180,24):petale(c,(x,y),a,r*.8,r*.12,'#6f9c5c','#a9c77c','lance')
            for i in range(17):
                a=i*360/17;p=rayon16((x,y),a,r*.5)
                for d in (-22,0,22):petale(c,p,a+d,r*.6,r*.12,'#b57fc4','#e6c0ec','petale')
            for i in range(30):
                u=math.sqrt((i+.5)/30)*r*.55;p=V(x+u*math.cos(i*2.4),y+u*math.sin(i*2.4))
                for h in (0,90,180,270):petale(c,p,h+i*20,r*.13,r*.06,'#c795d4','#f0d4f2','petale')
                if i%2:boule(c,*p,1.7,'#6b5aa8')
    return t,f

@carte('euphorbia-sylvatica','canal','nuit')
def amandier21():
    F=((180,168),(96,252),(268,240));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=8,col='#b0525a'))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,10,14,18) if not i else (16,20)):
                for d in (-1,1):feuille(c,q[j],-90+d*(74-n*9),(92-n*6)*(1 if not i else .6),15*(1 if not i else .72),'spatule',*((('#35614f','#5b8a68','#e0b6a8'),('#5a4550','#8a6a68','#f0c8b4'))[(n+(d>0))%2]),veins=1)
            for n,j in enumerate((25,31)):
                d=(-1)**n;feuille(c,q[j],-90+d*52,36,8,'ovale',*KV[n%2],veins=1)
    def f(c):
        for (x,y),k in zip(F,(1,.78,.8)):
            for dx,dy,r in ((-62,22,19),(62,16,19),(-44,-20,22),(44,-26,22),(0,-58,24),(0,-6,24),(-26,40,15),(28,40,15)):
                p=V(x+dx*k,y+dy*k);tige(c,((x,y+56*k),((x+p[0])/2,p[1]+30*k),p),2.6,2,'#b9c26a')
                ell_(c,p[0],p[1],r*k,r*.72*k,'#a9be44');ell_(c,p[0],p[1]-1.5*k,r*.86*k,r*.58*k,'#d5e268')
                for h in (-6,0,6):boule(c,p[0]+h*k,p[1]-1*k-abs(h)*.2,3.4*k,'#c49a22','#fff0a0')
    return t,f

@carte('hippocrepis-emerus','colline','ete')
def emerus21():
    Q=[]
    def t(c):
        for P in ((B0,(150,350),(184,122)),((172,500),(60,400),(76,214)),((190,490),(310,390),(286,196))):Q.append(tige(c,P,8,3,'#8f9a62'))
        for i,q in enumerate(Q):
            for n,j in enumerate((8,16,24,32)):folioles21(c,q[j],-90+(-1)**(n+i)*64,74-n*5,3,23,KV[n%2],'spatule',.5)
        for p,a in ((Q[1][12],-166),(Q[2][12],-12)):
            for d in (-9,9):
                z=rayon16(p,a+d,24);trait16(c,p,z,'#a8b56c',2)
                g=a+d+70*(-1 if a<-90 else 1)
                for m in range(7):petale(c,rayon16(z,g,m*11),g,13,2.8,'#a5854f','#dcc084','ovale')
    def f(c):
        for i,q in enumerate(Q):
            for j,d in ((20,1),(28,-1),(38,0)):
                p=q[j]
                for h in (-1,0,1):
                    a=-90+d*50+h*32;e=rayon16(p,a,34);trait16(c,p,e,'#b6964e',2)
                    petale(c,rayon16(p,a,22),a,16,5,'#b06a3a','#d79a58','ovale');pois(c,*rayon16(p,a,44),19,a+20*h,('#eeb41f','#ffe15a'),('#e29c18','#ffca40'),'#b4602a')
    return t,f

@carte('coronilla-valentina-ssp-glauca','mur','nuit')
def glauque21():
    F=((180,166,1),(90,262,.8),(272,250,.82));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=7,col='#9aa884'))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,12,18,24,30) if not i else (14,21,28)):folioles21(c,q[j],-90+(-1)**(n+i)*68,(92 if not i else 66)-n*5,3,(27 if not i else 21),GLAUQUE[n%2],'tronque' if n%2 else 'spatule',.5)
    def f(c):
        for x,y,k in F:
            for n in range(9):
                a=-90+(n-4)*36;trait16(c,(x,y+4),rayon16((x,y),a,24*k),'#b9c98a',2);pois(c,*rayon16((x,y),a,33*k),20*k,a,('#f0b71c','#ffe45e'),('#e7a417','#ffd048'),'#c8801e')
            noeud15(c,(x,y),9*k,7,('#a8c176','#d5df9c'))
    return t,f

@carte('trifolium-hybridum','colline','crepuscule')
def hybride21():
    F=((180,150,36),(94,226,29),(266,214,30),(132,312,24));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=5,col='#9ab877'))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,13,20,27) if not i else (16,25)):
                d=(-1)**(n+i);p=rayon16(q[j],-90+d*58,44 if not i else 32);trefle(c,p,-90+d*38,34-n*2 if not i else 25,15 if not i else 11,KA[n%2],pet=q[j],crn=.05,k=12)
    def f(c):
        for x,y,r in F:
            for a in (160,135,110,90,70,45,20):petale(c,rayon16((x,y),a,r*.35),a,r*.7,r*.13,'#c8608e','#eda4c0','spatule')
            for k,(n,l) in enumerate(((20,1),(18,.84),(15,.66),(11,.48),(6,.26))):
                for i in range(n):
                    a=360*i/n+k*13;bas=math.sin(r_(a))>.25
                    petale(c,rayon16((x,y),a,r*max(0,l-.42)),a,r*.46,r*.1,*(('#d679a4','#f6bcd2') if bas and k<3 else ('#eadfe8','#fffafc')),'spatule')
    return t,f

@carte('persicaria-hydropiper','canal','aube')
def poivre21():
    F=((180,196),(98,262),(266,250));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=7,col='#c4705f'))
        for i,q in enumerate(Q):
            for j in (8,16,24,32):ell_(c,*q[j],5.5,4,'#a24d4a')
            alt(c,q,(4,8,16,24,32) if not i else (12,20,29),98 if not i else 70,13 if not i else 10,'lance',KE,ec=58,veins=3)
    def f(c):
        for i,q in enumerate(Q):
            for j,d,L in ((38,1,120),(34,-1,104),(22,-1,84) if i!=2 else (22,1,84)):
                p=q[j];k=1 if not i else .78;r=tige(c,(p,p+V(d*34*k,-64*k),p+V(d*L*.62*k,-4*k)),2.4,1.2,'#a8b573')
                for m,h in enumerate(range(8,40,3)):
                    z=r[h];boule(c,z[0]+(-1)**m*2.4,z[1],5*k,'#a7bd7c' if m%2 else '#c9d69c','#ffffff');petale(c,z,90+(-1)**m*26,9*k,4*k,'#e7a0b0','#fbe3e4','ovale')
    return t,f

@carte('anagallis-arvensis-ssp-foemina','colline','nuit')
def mouronbleu21():
    Q=[]
    def t(c):
        for P in ((B0,(150,380),(182,206)),(B0,(80,440),(74,292)),(B0,(290,440),(290,280)),(B0,(110,505),(48,424)),(B0,(250,505),(314,416))):Q.append(tige(c,P,5,3.4,'#8fae6e'))
        for i,q in enumerate(Q):
            for n,j in enumerate((8,15,22,29,36)):
                for d in (-1,1):feuille(c,q[j],di(q,j)+d*66,(46-n*3)*(1 if i<3 else .8),(15-n)*(1 if i<3 else .8),'ovale',*KV[(n+(d>0))%2],veins=2)
    def f(c):
        for i,q in enumerate(Q):
            for j,d,L in ((20,1,50),(28,-1,48),(37,1,36)) if i<3 else ((26,-1,40),(37,1,30)):
                p=q[j];z=rayon16(p,di(q,j)+d*50,L);tige(c,(p,(p+z)/2+V(0,-8),z),2,1.5,'#9dbb78');r=25 if i<3 else 19
                for h in range(5):petale(c,z,-54+72*h,r*.95,r*.13,'#6f9c5a','#b0ce80','lance')
                fleur5(c,*z,r,.37,'#2b46b8','#5d80ee',co='#b0356e',cr=.2,kind='ovale')
                for h in range(5):boule(c,*rayon16(z,-90+72*h,r*.24),2.3,'#ffd94e')
    return t,f

@carte('xanthium-strumarium-ssp-italicum','canal','braise')
def lampourde21():
    F=((180,190),(96,272),(270,258));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=10,col='#a5976a'))
        for q in Q:
            for j in range(5,38,4):ell_(c,q[j][0]+(j%3-1)*2,q[j][1],2,3.4,'#7a3b4c')
        for i,q in enumerate(Q):
            for n,j in enumerate((7,15,23) if not i else (16,25)):
                d=(-1)**(n+i);a=-90+d*64;z=rayon16(q[j],a,34);feuille(c,z,a+d*10,(84 if not i else 60)-n*7,(54 if not i else 39)-n*4,'lierre',*KA[n%2],pet=q[j],crn=.08,k=9,veins=3)
    def f(c):
        for i,(q,(x,y)) in enumerate(zip(Q,F)):
            k=1 if not i else .78
            for dx,dy in ((-27,18),(27,14),(-20,-22),(22,-26),(0,-2)):
                p=V(x+dx*k,y+dy*k)
                for m in range(22):
                    a=m*360/22+dx;z=p+V(17*math.cos(r_(a)),24*math.sin(r_(a)))*k;e=p+V(25*math.cos(r_(a)),33*math.sin(r_(a)))*k;trait16(c,p,e,'#e6c26a',2.4);trait16(c,e,rayon16(e,a-70,5*k),'#e6c26a',2)
                ell_(c,*p,14*k,21*k,'#a68a3a');ell_(c,p[0]-3*k,p[1]-4*k,9*k,14*k,'#d0b658')
                for h in (-1,1):petale(c,p+V(h*3,-17)*k,-90+h*16,17*k,3.4*k,'#8a5c28','#c99a4c','lance')
                for m in range(10):boule(c,p[0]+9*k*math.sqrt(m/10)*math.cos(m*2.4),p[1]+15*k*math.sqrt(m/10)*math.sin(m*2.4),1.5,'#7c5a26')
    return t,f

@carte('scorzonera-laciniata','colline','aube')
def scorzonere21():
    F=((180,160),(98,236),(262,222));Q=[]
    def t(c):
        for n,a in enumerate((-168,-12,-150,-30,-132,-48,-114,-66)):
            L=150-8*(n//2);z=rayon16(B0,a,L);feuille(c,B0,a,L,4.5,'epee',*KV[n%2],veins=0)
            for h in (.34,.5,.66):
                for d in (-1,1):feuille(c,V(*B0)+(z-V(*B0))*h,a+d*34,44-h*26,3,'lance',*KV[n%2],veins=0)
        Q.extend(pieds(c,F+((224,330),),w=5,col='#9dbb78'))
        for q in Q[:3]:feuille(c,q[16],-118,50,3,'lance',*KV[0],veins=0);feuille(c,q[24],-60,42,3,'lance',*KV[1],veins=0)
    def f(c):
        for (x,y),k in zip(F,(1,.8,.82)):
            for m,(n,L) in enumerate(((15,40),(12,29),(8,18))):
                for i in range(n):petale(c,(x,y),360*i/n+m*11,L*k,5*k,'#eac32c','#ffec78','tronque')
            noeud15(c,(x,y),6*k,6,('#d19a22','#f6cf4e'));
            for d in (-22,0,22):petale(c,(x,y+50*k),-90+d*.5,42*k,8*k,'#6f9a5a','#b0cd84','lance')
        x,y=224,330
        for i in range(34):
            a=i*137.5;u=36*math.sqrt((i+.5)/34);z=rayon16((x,y),a,u);trait16(c,(x,y),z,'#d8d0b8',1)
            for d in (-40,-14,14,40):trait16(c,z,rayon16(z,a+d,10),'#fbf7ea',1)
        boule(c,x,y,4,'#a88c5c')
    return t,f

@carte('erigeron-sumatrensis','ville','hiver')
def sumatra21():
    Q=[]
    def t(c):
        for n,a in enumerate((-166,-14,-148,-32)):feuille(c,B0,a,98,15,'spatule',*KD[n%2],crn=.13,k=6,veins=2)
        q=tige(c,(B0,(172,320),(184,104)),8,3,'#93ab78');Q.append(q);poils(c,q,44,6)
        for n,j in enumerate(range(5,27,2)):feuille(c,q[j],-90+(-1)**n*(62-n),88-n*4,7.5,'lance',*KD[n%2],veins=1)
        for n,j in enumerate(range(15,38,3)):
            d=(-1)**n;L=108-(j-15)*3.4;r=tige(c,(q[j],rayon16(q[j],-90+d*62,L*.5),rayon16(q[j],-90+d*40,L)),2.8,1.6,'#9fb583');Q.append(r)
            if n%2 or 1:feuille(c,r[14],-90+d*70,24,3,'lance',*KD[0],veins=0)
    def f(c):
        def cap(p,a,k=1):
            petale(c,p,a,15*k,6.2*k,'#7f9c5f','#b9cf92','ovale')
            for d in (-34,-17,0,17,34):petale(c,rayon16(p,a,10*k),a+d,10*k,2*k,'#ddd6bc','#fffaea','lance')
        for i,r in enumerate(Q):
            for n,j in enumerate(range(12 if i else 30,39,5 if i else 3)):
                for d in (-1,1):z=rayon16(r[j],di(r,j)+d*48,15-n);trait16(c,r[j],z,'#a5b98a',1.4);cap(z,di(r,j)+d*34,.9)
            cap(r[39],di(r,39),1.1)
    return t,f

@carte('eruca-vesicaria-ssp-sativa','ville','ete')
def roquette21():
    F=((180,150),(94,240),(268,228));Q=[]
    def t(c):
        for n,a in enumerate((-168,-12,-148,-32,-128,-52)):feuille(c,B0,a,128-n*3,27,'senecon',*KA[n%2],veins=3)
        Q.extend(pieds(c,F,w=6,col='#a2937a'))
        for i,q in enumerate(Q):alt(c,q,(13,20) if not i else (20,),70 if not i else 48,15,'senecon',KV,ec=50,veins=2)
        for q in Q:
            for n,j in enumerate((24,28,32)):petale(c,q[j],-90+(-1)**n*24,36,4.5,'#6f9c5a','#b4cf86','ovale')
    def f(c):
        for (x,y),k in zip(F,(1,.78,.8)):
            for d in (-16,0,16):petale(c,(x+d*.4,y-10),-90+d,24*k,6*k,'#7c4f6a','#b98aa0','ovale')
            for dx,dy,r in ((-36,10,31),(36,6,31),(-18,-32,28),(22,-36,28),(0,24,30)):
                petale(c,(x+dx*k,y+dy*k+20*k),-90,22*k,5*k,'#8a6a78','#c3a2a8','ovale');fleur4(c,x+dx*k,y+dy*k,r*k,.38,'#f1ead0','#fffdee',45+dx,nerv='#7a4560')
    return t,f

@carte('rorripa-amphibia','canal','ete')
def amphibie21():
    F=((180,152),(96,236),(266,222),(228,312));Q=[]
    def t(c):
        for y,w in ((508,150),(520,166)):trait16(c,(180-w,y),(180+w,y),'#a9d4d4',2)
        Q.extend(pieds(c,F,w=9,col='#8fb07a'))
        for i,q in enumerate(Q):alt(c,q,(4,10,16,22,28) if not i else (15,23,29),108 if not i else 70,18 if not i else 13,'lance',KE,ec=56,crn=.2,k=9,veins=3)
    def f(c):
        for (x,y),k in zip(F,(1,.8,.8,.64)):
            for m in range(7):
                for d in (-1,1):
                    p=V(x,y+(72-m*9)*k);z=p+V(d*(38-m*2.5)*k,-12*k);trait16(c,p,z,'#8fae5c',2)
                    if m<5:ell_(c,*z,5.4*k,3.8*k,'#a9c46c')
            for m in range(15):
                u=34*math.sqrt((m+.5)/15)*k;fleur4(c,x+u*math.cos(m*2.4),y+u*.8*math.sin(m*2.4),14*k,.42,'#efc122','#ffea62',45+m*17,'#b9a52e')
    return t,f

@carte('oxalis-debilis','ville','aube')
def debilis21():
    F=((180,160),(98,226),(262,216));
    def t(c):
        for x,y,r in ((74,420,34),(284,412,34),(118,352,33),(240,346,33),(180,412,36),(52,484,27),(308,480,27),(122,474,31),(238,472,31)):
            tige(c,(B0,(180+(x-180)*.5,(y+522)/2+18),(x,y)),2.8,2.2,'#b0a07a');trefle(c,V(x,y),-90+(x-180)*.1,r,r*.66,KV[int(x)%2],coeur=True,ec=120)
        for x,y in F:tige(c,(B0,(180+(x-180)*.4,(y+522)/2),(x,y+26)),4,3,'#a9b98a')
    def f(c):
        for (x,y),k in zip(F,(1,.8,.82)):
            b=V(x,y+26)
            for dx,dy,r in ((-46,2,27),(46,-2,27),(-24,-42,28),(26,-46,28),(0,-8,30)):
                p=V(x+dx*k,y+dy*k);tige(c,(b,(b+p)/2+V(0,-6),p),2,1.5,'#b2a586');fleur5(c,*p,r*k,.36,'#c965ae','#f2a9dc',o=-90+dx,kind='petale',co='#dff0a8',cr=.17,nerv='#a04390')
    return t,f

@carte('orobanche-picridis','colline','hiver')
def picride21():
    Q=[]
    def t(c):
        for n,a in enumerate((-172,-8,-156,-24)):feuille(c,(180,520),a,112,15,'lance',*KV[n%2],crn=.1,k=8,veins=2)
        for x,y in ((180,112),(98,232),(266,218)):
            q=tige(c,(B0,(180+(x-180)*.7,400),(x,y)),12 if x==180 else 9,7,'#a98a86');Q.append(q);poils(c,q,26,5,'#f4e6da')
            for j in range(4,20,3):petale(c,q[j],-90+(-1)**j*22,34,7,'#8a5f5c','#c79a88','lance')
    def f(c):
        for i,q in enumerate(Q):
            for j in range(18,40,2):
                k=(1.5-j*.022)*(1 if not i else .8);p=q[j];d=(-1)**(j//2)
                petale(c,p,-90+d*20,44*k,6*k,'#8a6058','#c39a80','lance');z=p+V(d*38,-20)*k
                tige(c,[p,p+V(d*16,-30)*k,z],10*k,19*k,'#f4ead8')
                for m in (-5,0,5):tige(c,[p,p+V(d*15,-27+m)*k,z+V(0,m*k)],1.3,1,'#9a78b8')
                for h in (-46,34,78):petale(c,z,90+d*(h-90),12*k,6*k,'#e6d6d2','#fffdf4','petale')
                boule(c,*z,3.2*k,'#7d3d78')
            petale(c,q[39],-90,20,7,'#a07468','#dcb9a0','ovale')
    return t,f

@carte('tordylium-maximum','colline','hiver')
def tordyle21():
    F=((180,140,58),(90,234,42),(272,222,44));Q=[]
    def t(c):
        Q.extend(pieds(c,[(x,y+r*.66) for x,y,r in F],w=6,col='#9db07a'));[poils(c,q,40,5) for q in Q]
        for i,q in enumerate(Q):
            for n,j in enumerate((5,13,21) if not i else (18,)):folioles21(c,q[j],-90+(-1)**(n+i)*62,(102 if not i else 64)-n*10,2,(38 if not i else 27)-n*4,KA[n%2],'ovale',.42,.2,6)
    def f(c):
        for i,(x,y,r) in enumerate(F):
            b=V(x,y+r*.66)
            if i<2:
                ombelle20(c,b,x,y,r,14,.34,.17)
                for a in range(0,360,24):
                    p=V(x+r*math.cos(r_(a)),y+r*.36*math.sin(r_(a)))
                    for d in (-22,22):petale(c,p,a+d,r*.2,r*.06,'#f3e6ec','#fffdf8','petale')
            else:
                for m in range(15):
                    u=math.sqrt((m+.5)/15);p=V(x+r*1.05*u*math.cos(m*2.4),y+r*.6*u*math.sin(m*2.4));trait16(c,b,p,'#a9a066',2)
                for m in range(15):
                    u=math.sqrt((m+.5)/15);p=V(x+r*1.05*u*math.cos(m*2.4),y+r*.6*u*math.sin(m*2.4));ell_(c,*p,9.5,11.5,'#fbf3d2');ell_(c,*p,6.6,8.4,'#a98a52');trait16(c,p+V(0,-6),p+V(0,6),'#7a5c34',1.4)
    return t,f

@carte('linaria-simplex','mur','aube')
def simplex21():
    F=((180,176),(118,236),(244,226),(66,316),(300,304));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=3.6,col='#9dbba0'))
        for i,q in enumerate(Q):
            for n,j in enumerate(range(5,26,3)):
                for d in ((-1,1) if j<14 else ((-1)**n,)):feuille(c,q[j],-90+d*(40+n*2),48-n*3,2.6,'epee',*GLAUQUE[n%2],veins=0)
    def f(c):
        for i,(x,y) in enumerate(F):
            k=1.25 if not i else 1.05 if i<3 else .85;q=Q[i]
            for j in (29,33):
                d=(-1)**(j//4+i);z=q[j]+V(d*9,-6);ell_(c,*z,6*k,6.5*k,'#8fae6a');petale(c,z+V(0,4),-90,13*k,3,'#a886a0','#d6b8c8','lance')
            for dx,dy,d in ((-13,8,-1),(13,2,1),(-9,-17,-1),(9,-24,1)):
                p=V(x+dx*k,y+dy*k)
                petale(c,p,92-d*8,19*k,2.6*k,'#c79bb4','#f2dca8','lance')
                for a in (-90-22,-90+22):petale(c,p,a,15*k,5*k,'#f0c81e','#ffee70','petale')
                for a in (58,90,122):petale(c,p,a,11*k,4.8*k,'#f3cf30','#fff088','petale')
                ell_(c,p[0],p[1]+2*k,4.4*k,3.4*k,'#f4a21e')
    return t,f

@carte('allium-sphaerocephalon','colline','crepuscule')
def teteronde21():
    F=((180,150,36),(96,232,29),(266,216,30),(134,306,22))
    def t(c):
        for n,(x,a,l,v) in enumerate(((-20,-130,170,.3),(20,-48,176,-.3),(-10,-112,200,.2),(12,-70,206,-.2))):feuille(c,(180+x*.5,522),a,l,3,'epee',*KC[n%2],veins=0,cv=v)
        for x,y,r in F:tige(c,(B0,(180+(x-180)*.4,(y+522)/2),(x,y+r)),4.4,3.4,'#93b184')
    def f(c):
        for x,y,r in F:
            for d in (-40,40):petale(c,(x,y+r*.9),90+d*1.6,r*.5,r*.14,'#d3c6a4','#f6eed6','lance')
            for i in range(74)[::-1]:
                u=math.sqrt((i+.5)/74);a=i*137.5;p=V(x+r*.86*u*math.cos(r_(a)),y+r*1.02*u*math.sin(r_(a))-r*.08)
                h=(-90+(p[0]-x)/r*80);petale(c,p+V(0,r*.1),h,r*.36,r*.13,*(('#7a1f5c','#b84a92') if i%3 else ('#96307a','#d873b4')),'ovale')
                if i%4==0:trait16(c,rayon16(p,h,r*.26),rayon16(p,h,r*.44),'#f0b8dc',1.4)
    return t,f

@carte('arum-maculatum','canal','braise')
def gouet21():
    def t(c):
        for n,(x,y,a,L,R) in enumerate(((76,372,-112,112,44),(284,362,-66,114,44),(126,420,-96,96,38),(238,426,-82,92,36))):
            feuille(c,(x,y),a,L,R,'fleche',*KE[n%2],pet=(180+(x-180)*.2,522),veins=4)
            for m in range(8):
                p=rayon16((x,y),a+((m*53)%40-20),L*(.18+.08*m));ell_(c,*p,5.5-m*.35,4,'#3a2340')
        tige(c,((186,522),(184,420),(176,330)),9,8,'#8fb07e');tige(c,((196,522),(262,420),(286,268)),9,7,'#8fb07e')
    def f(c):
        feuille(c,(174,336),-92,214,50,'ovale','#a9c07a','#d5e2a4','#eef4c8',veins=0,cv=.18);petale(c,(174,330),-92,178,33,'#8aa468','#b9cc8a','ovale',cv=.16)
        tige(c,((175,326),(172,280),(176,240)),7,8,'#dfe0a0');petale(c,(176,252),-90,92,9.5,'#5a2048','#9a4a7e','spatule')
        petale(c,(168,344),-60,64,24,'#b6cb84','#dfeab0','ovale',cv=.3)
        for i in range(30):
            u=i/30;p=V(287+13*math.cos(i*2.4)*(1-.3*u),288-u*82);ell_(c,*p,8.4,8.4,'#8f1f1a');boule(c,*p,7.2,('#e03a22','#f0752e','#d22c1c')[i%3])
    return t,f

@carte('cota-tinctoria','mur','ete')
def teinturier21():
    F=((180,146,40),(92,232,31),(270,218,32),(222,318,24));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#a5b48a'));[poils(c,q,24,4) for q in Q]
        for i,q in enumerate(Q):
            for n,j in enumerate((5,11,17,23) if not i else (15,23)):pinnee(c,q[j],-90+(-1)**(n+i)*58,(96 if not i else 62)-n*7,7,24 if not i else 17,*LAINE[n%2] if n%2 else KD[0],kind='lance',ratio=.3,crn=.3,k=3)
    def f(c):
        for x,y,r in F:soleil(c,x,y,r,((24,1,.1,'#edb01c','#ffdc4c'),(20,.9,.09,'#f6c02e','#ffe674')),(.46,'#c98412','#f6b934'),'tronque')
    return t,f

@carte('carduus-nutans','colline','crepuscule')
def penche21():
    F=((206,150,1),(88,240,.76),(290,258,.78));Q=[]
    def t(c):
        for n,a in enumerate((-170,-10,-150,-30)):feuille(c,B0,a,132,29,'cirse',*KD[n%2],veins=3)
        for (x,y,k),P in zip(F,(((180,300),(168,90)),((130,300),(118,190)),((240,330),(252,200)))):
            q=bez3(*[np.array(p,float) for p in (B0,P[0],P[1],(x,y-18*k))],np.linspace(0,1,40));c.fill(s3(taper(q,8,6)),'#aabd94');Q.append(q)
        for i,q in enumerate(Q):
            for n,j in enumerate((6,12,18,24) if not i else (14,21)):feuille(c,q[j],di(q,j)+(-1)**(n+i)*58,(90 if not i else 58)-n*8,(22 if not i else 15),'cirse',*KD[n%2],veins=2)
            for j in range(4,28,2):petale(c,q[j],di(q,j)+(-1)**(j//2)*70,13,3.4,'#8fa97c','#eef2c8','lance')
    def f(c):
        for (x,y,k),s_ in zip(F,(1,-1,1)):
            A=90-s_*32;p=V(x,y)
            for m in range(40):
                d=(m-19.5)*3.9;petale(c,p,A+d,(64-abs(d)*.12+(m*7)%6)*k,3.6*k,*(('#a8246e','#e0609e') if m%2 else ('#8a1a66','#c8458c')),'lance')
            for rang,(L,n) in enumerate(((44,11),(35,10),(24,8))):
                for m in range(n):
                    d=(m-(n-1)/2)*(190/n);petale(c,p-V(math.cos(r_(A)),math.sin(r_(A)))*6*k,A+d,L*k*(1 if abs(d)<70 else .9),5.5*k,'#6a8a58','#b9cf9a','lance');trait16(c,rayon16(p,A+d,L*.74*k),rayon16(p,A+d,(L+4)*k),'#fbf2c4',1.6)
    return t,f

@carte('ambrosia-artemisifolia','ville','nuit')
def ambroisie21():
    F=((180,120),(92,212),(270,200));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=7,col='#b08a72'));[poils(c,q,36,5) for q in Q]
        for i,q in enumerate(Q):
            for n,j in enumerate((4,10,16,22) if not i else (14,21)):
                for d in (-1,1):composee20(c,q[j],-90+d*(66-n*3),(94 if not i else 60)-n*9,(60 if not i else 40)-n*6,KA[(n+(d>0))%2],3,'lance',.34)
    def f(c):
        for i,q in enumerate(Q):
            k=1 if not i else .78
            for d,L in ((-34,84),(34,80),(0,110)):
                p=q[28 if d else 24];z=rayon16(p,-90+d,L*k);r=tige(c,(p,rayon16(p,-90+d*1.4,L*k*.5),z),2.6,1.6,'#a6b57a')
                for m,h in enumerate(range(6,40,2)):
                    e=r[h]+V((-1)**m*5*k,2);ell_(c,*e,6.2*k,4.6*k,'#8fa94e');ell_(c,e[0],e[1]+1.6*k,4.4*k,2.6*k,'#e2dc78')
    return t,f

@carte('nasturtium-officinale','canal','ete')
def cresson21():
    F=((180,214),(98,280),(264,266),(56,368),(308,356));Q=[]
    def t(c):
        for y,w in ((506,154),(518,168)):trait16(c,(180-w,y),(180+w,y),'#a9d4d4',2)
        Q.extend(pieds(c,F,w=8,col='#9dbd7c'))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,14,22,30) if i<3 else (20,30)):folioles21(c,q[j],-90+(-1)**(n+i)*62,(88 if not i else 66)-n*6,2,(25 if not i else 20)-n,KE[n%2],'petale',.72)
    def f(c):
        for (x,y),k in zip(F,(1,.84,.84,.66,.66)):
            for m in range(4):
                for d in (-1,1):p=V(x,y+(56-m*9)*k);z=p+V(d*26,-5)*k;tige(c,(p,p+V(d*14,4)*k,z),1.8,1.4,'#a9c182');petale(c,z,-90+d*36,20*k,3*k,'#7ea862','#b9d48e','ovale')
            for m in range(13):
                u=29*math.sqrt((m+.5)/13)*k;fleur4(c,x+u*math.cos(m*2.4),y+u*.78*math.sin(m*2.4),12.5*k,.42,'#e9e6ef','#fffefa',45+m*19,'#efd75e')
    return t,f

@carte('malva-moschata','colline','aube')
def musquee21():
    F=((180,156,40),(94,234,32),(268,222,33),(140,318,25));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#a5b886'));[poils(c,q,28,6) for q in Q]
        for i,q in enumerate(Q):
            for n,j in enumerate((6,13,20,27) if not i else (16,25)):
                d=(-1)**(n+i);p=rayon16(q[j],-90+d*64,34 if not i else 24);trait16(c,q[j],p,'#a5b886',2.4)
                for h in (-100,-50,0,50,100):
                    a=-90+d*44+h;L=(46 if not i else 32)-n*3-abs(h)*.1;z=rayon16(p,a,L*.45);trait16(c,p,z,'#6fa46a',2.6)
                    for g in (-32,0,32):feuille(c,z,a+g,L*.6,3.6,'lance',*KV[n%2],veins=0)
    def f(c):
        for n,(x,y,r) in enumerate(F):
            for h in range(5):petale(c,(x,y),-54+72*h+n*9,r*.66,r*.14,'#7fa56a','#b9d292','lance')
            for h in range(5):                       # pétales échancrés : des coeurs posés à l'envers
                a=-90+72*h+n*9;feuille(c,rayon16((x,y),a,r),a+180,r,r*.5,'coeur','#f9cfe8','#e29cca','#fbe3f1',veins=0)
                for d in (-13,0,13):trait16(c,rayon16((x,y),a+d,r*.22),rayon16((x,y),a+d,r*.8),'#b65a9c',1.3)
            for h in range(12):boule(c,x+r*.13*math.cos(h*.52),y-r*.02+r*.13*math.sin(h*.52),r*.055,'#f4d8ea')
            boule(c,x,y-2,r*.08,'#ffffff')
    return t,f

@carte('primula-veris','colline','ete')
def coucou21():
    F=((180,166,1),(100,238,.78),(262,226,.8))
    def t(c):
        for n,a in enumerate((-170,-10,-152,-28,-134,-46)):feuille(c,B0,a,130-n*4,31,'spatule',*KD[n%2],crn=.05,k=14,veins=7)
        for x,y,k in F:tige(c,(B0,(180+(x-180)*.5,(y+522)/2),(x,y)),6,4.6,'#a9bf8a')
    def f(c):
        for x,y,k in F:
            for m,(dx,dy) in enumerate(((-58,16),(58,12),(-44,44),(46,42),(-20,58),(22,60),(0,30))):
                e=V(x+dx*k,y+dy*k);b=V(x,y);tige(c,(b,V(x+dx*.6*k,y-26*k+abs(dx)*.1),e+V(0,-24*k)),2.4,1.8,'#b4c68f')
                a=90-dx*.35;q=e+V(0,-26*k)
                petale(c,q,a,34*k,10.5*k,'#b9cc96','#e4edbf','ovale');z=rayon16(q,a,31*k)
                for h in range(5):petale(c,z,a-72+36*h,13*k,6*k,'#eec11e','#ffe759','tronque')
                for h in (-50,0,50):boule(c,*rayon16(z,a+h,4.5*k),1.9*k,'#e8781e')
            for a in (-150,-120,-60,-30,-90):petale(c,(x,y),a,13*k,2.6*k,'#8fae74','#cfdfa4','lance')
    return t,f

@carte('anemone-nemorosa','canal','nuit')
def sylvie21():
    F=((180,176,46),(92,266,36),(270,252,37));Q=[]
    def feuil(c,p,k,A=(-172,-8,-90)):
        for a in A:
            z=rayon16(p,a,18*k);trait16(c,p,z,'#7fa76c',2.4)
            for d in (-48,0,48):feuille(c,z,a+d,46*k-abs(d)*.1,13*k,'trident',*KA[(d>0)%2],veins=1)
    def t(c):
        for n,(x,y) in enumerate(((66,446),(296,440),(150,470),(222,474))):trait16(c,(180+(x-180)*.4,522),(x,y),'#a98a72',3);feuil(c,V(x,y),.82,(-160,-20,-90))
        for x,y,r in F:
            q=tige(c,(B0,(180+(x-180)*.5,(y+522)/2),(x,y)),4.4,3,'#a9756c');Q.append(q);feuil(c,q[24],1 if r>40 else .78)
    def f(c):
        for n,(x,y,r) in enumerate(F):
            for h in range(7):petale(c,(x,y),h*360/7+n*13,r,r*.27,'#e6dcec','#ffffff','ovale')
            for h in range(26):
                a=h*360/26;z=rayon16((x,y),a,r*(.34 if h%2 else .26));trait16(c,(x,y),z,'#f4f0d0',1.2);boule(c,*z,2.3,'#f2d14a')
            noeud15(c,(x,y),r*.15,12,('#a6c25c','#d3e08a'))
    return t,f

@carte('escholtzia-californica','ville','braise')
def californie21():
    F=((180,154,46),(90,238,36),(272,224,37),(132,330,26));Q=[]
    def t(c):
        for n,a in enumerate((-168,-12,-146,-34,-124,-56)):composee20(c,B0,a,96,52,GLAUQUE[n%2],3,'lance',.2)
        Q.extend(pieds(c,F,w=5,col='#9dbba6'))
        for i,q in enumerate(Q[:3]):
            for n,j in enumerate((12,20,28) if not i else (20,)):composee20(c,q[j],-90+(-1)**(n+i)*54,60-n*5,34,GLAUQUE[n%2],3,'lance',.2)
        q=tige(c,(B0,(240,440),(236,318)),4,3,'#9dbba6');petale(c,q[39],-90,46,8,'#c8703a','#f0b070','lance')
    def f(c):
        for n,(x,y,r) in enumerate(F):
            ell_(c,x,y+r*.55,r*.3,r*.1,'#e7a79a')
            for a,w in ((-90,.62),(180,.56),(0,.56),(90,.6)):petale(c,(x,y),a+n*12,r,r*w*.98,'#ee7f12' if a!=90 else '#f6951c','#ffb72e' if a!=90 else '#ffcb52','petale')
            for h in range(14):
                a=h*360/14;trait16(c,(x,y),rayon16((x,y),a,r*.3),'#ffd75a',2.2);boule(c,*rayon16((x,y),a,r*.3),2,'#c9560e')
    return t,f

@carte('verbascum-thapsus','ville','aube')
def bouillon21():
    Q=[]
    def t(c):
        for n,a in enumerate((-172,-8,-154,-26,-136,-44)):feuille(c,B0,a,152-n*4,36,'ovale',*LAINE[n%2],veins=5)
        q=tige(c,(B0,(178,320),(182,200)),17,13,'#bfcfa8');Q.append(q)
        for n,j in enumerate((7,12,17,22,27,32,36)):feuille(c,q[j],-90+(-1)**n*(58-n*3),118-n*12,25-n*2,'ovale',*LAINE[n%2],veins=4)
    def f(c):
        p=V(182,226);epidense(c,p,-90,140,23,(('#8fa882','#cfdcb4'),('#a2b892','#e2ebc8')),n=34,kind='ovale',w=.42,fin=.35)
        for n,(dx,dy,r) in enumerate(((-20,-12,18),(20,-18,18),(-2,-30,17),(-23,-46,17),(22,-52,17),(2,-66,15),(-17,-82,14),(17,-92,13),(-10,-112,10))):fleur5(c,182+dx,226+dy,r,.56,'#eec02a','#ffe866',o=-90+n*23,co='#f19a2a',cr=.2)
    return t,f

@carte('clinopodium-vulgare','colline','crepuscule')
def clinopode21():
    F=((180,136),(96,226),(266,212));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#ab8f80'));[poils(c,q,44,6) for q in Q]
        for i,q in enumerate(Q):paires(c,q,(5,12,20,28,37) if not i else (19,28,37),64 if not i else 46,21 if not i else 15,'ovale',KA,ec=70,dl=.07,crn=.05,k=8,veins=4)
    def f(c):
        for i,q in enumerate(Q):
            k=1 if not i else .78
            for n,j in enumerate((22,30,38) if not i else (29,38)):
                p=q[j]+V(0,-6)
                for m in range(34):
                    a=m*360/34;r=(28 if m%2 else 22)*k;petale(c,p,a,r*(1 if abs(math.cos(r_(a)))>.4 else .8),2.4*k,'#7c4a66','#b98aa0','lance')
                for a in (-172,-8,-146,-34,-112,-68,160,20):
                    z=p+V(30*math.cos(r_(a)),17*math.sin(r_(a)))*k;d=1 if math.cos(r_(a))>0 else -1
                    levres15(c,z,d,19*k,('#b83a8e','#e985c4'),'#fbd9ee')
    return t,f

@carte('teucrium-chamaedrys','mur','nuit')
def petitchene21():
    F=((180,178),(112,236),(248,226),(60,312),(304,300));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#a5766a'))
        for i,q in enumerate(Q):
            for n,j in enumerate((7,13,19,25,31) if i<3 else (15,22,29)):
                for d in (-1,1):feuille(c,q[j],-90+d*(66-n*2),(48 if i<3 else 36)-n*3,(19 if i<3 else 14)-n,'ovale',*KE[(n+(d>0))%2],crn=.24,k=6,veins=3)
    def f(c):
        for i,q in enumerate(Q):
            k=1 if i<3 else .78
            for n,j in enumerate((29,33,37,39)):
                p=q[j]+V(0,-8*n*k)
                for d in (-1,1):
                    petale(c,p,-90+d*62,17*k,5*k,'#6f4a62','#a67c92','ovale');z=p+V(d*15,-9)*k
                    petale(c,z,90-d*34,24*k,9*k,'#c2508f','#f2a0c8','petale')
                    for a in (58,84):petale(c,z,90-d*a,13*k,4*k,'#b04484','#e48cba','lance')
                    for h in (-8,8):trait16(c,z,rayon16(z,-90+d*(20+h),13*k),'#f6cfe2',1.4)
            petale(c,q[39]+V(0,-26*k),-90,20*k,7*k,*KE[0][:2],'ovale')
    return t,f

@carte('physalis-peruviana','ville','ete')
def physalis21():
    F=((180,150),(88,236),(276,222));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=8,col='#a5a37c'));[poils(c,q,34,5) for q in Q]
        for i,q in enumerate(Q):
            for n,j in enumerate((8,17,26,37) if not i else (19,29,38)):
                d=(-1)**(n+i);a=-90+d*60;z=rayon16(q[j],a,28);feuille(c,z,a+d*6,(88 if not i else 62)-n*6,(50 if not i else 36)-n*3,'coeur',*KD[n%2],pet=q[j],crn=.06,k=7,veins=4)
    def f(c):
        def lanterne(p,k,ouv=0):
            for a,R,ca,cb in ((90,33,'#d9b873','#efd9a0'),(90,17,'#e6cb8c','#f8ebc0')):petale(c,p,a,62*k,R*k,ca,cb,'coeur' if R>20 else 'ovale')
            for d in (-15,0,15):tige(c,(p,p+V(d*1.6,26)*k,p+V(0,58)*k),1.5,1,'#a67c42')
            if ouv:
                z=p+V(0,44)*k;boule(c,*z,15*k,'#f0901e','#ffe9b0')
                for a in (60,90,120):petale(c,z+V(0,19)*k,a,15*k,5*k,'#c9a560','#f3e0ac','lance')
        for q,j,d,k,o in ((Q[0],30,-1,1,1),(Q[0],22,1,.95,0),(Q[1],30,1,.78,0),(Q[2],30,-1,.8,1)):
            p=q[j]+V(d*24,8);tige(c,(q[j],q[j]+V(d*22,-10),p),2.6,2,'#a5a37c');lanterne(p,k,o)
        for x,y,r in ((204,212,22),(262,300,16)):
            fleur5(c,x,y,r,.56,'#ecd257','#fbf09a',kind='tronque',co='#f6ec9a')
            for h in range(5):ell_(c,*rayon16((x,y),-90+72*h,r*.34),r*.15,r*.15,'#5a3226')
    return t,f

@carte('verbena-bonariensis','ville','crepuscule')
def buenosaires21():
    F=((180,130,1),(84,224,.76),(278,208,.8),(132,292,.56),(226,302,.58));Q=[]
    def t(c):
        for n,a in enumerate((-166,-14,-144,-36)):feuille(c,B0,a,112,13,'lance',*KE[n%2],crn=.14,k=10,veins=3)
        for x,y,k in F:
            q=tige(c,(B0,(180+(x-180)*.25,(y+560)/2),(x,y+26*k)),5.4,3.6,'#7fa382');Q.append(q);c.line(s3(q),'#c3d9b4',1.3)
        for j in (11,21):
            for d in (-1,1):feuille(c,Q[0][j],-90+d*46,76 if j<15 else 52,7,'lance',*KE[d>0],crn=.14,k=9,veins=1)
    def f(c):
        for x,y,k in F:
            b=V(x,y+30*k)
            for m in range(11):
                u=math.sqrt((m+.5)/11);p=V(x+44*u*k*math.cos(m*2.4),y+20*u*k*math.sin(m*2.4));trait16(c,b,p,'#8a6f92',1.8);petale(c,p+V(0,15*k),-90,20*k,5.5*k,'#5a3a72','#8a5fa0','ovale')
            for m in range(38):
                u=math.sqrt((m+.5)/38);fleur5(c,x+50*u*k*math.cos(m*2.4),y+23*u*k*math.sin(m*2.4),8.6*k,.5,*(('#8d4fc4','#c793f0') if m%3 else ('#a566d4','#deb4f8')),o=m*29,co='#f7e6ff',cr=.2)
    return t,f

@carte('berula-erecta','canal','nuit')
def berle21():
    F=((180,150,54),(92,234,40),(272,222,42));Q=[]
    def t(c):
        for y,w in ((508,154),(520,168)):trait16(c,(180-w,y),(180+w,y),'#a9d4d4',2)
        for n,a in enumerate((-160,-20)):folioles21(c,V(*B0),a,136,5,27,KA[n],'ovale',.46,.18,7)
        Q.extend(pieds(c,[(x,y+r*.66) for x,y,r in F],w=8,col='#8fb56c'))
        for i,q in enumerate(Q):
            for n,j in enumerate((8,16,24) if not i else (17,27)):folioles21(c,q[j],-90+(-1)**(n+i)*58,(104 if not i else 64)-n*12,4,(25 if not i else 17)-n*2,KV[n%2],'ovale',.46,.22,6)
    def f(c):
        for x,y,r in F:
            b=V(x,y+r*.66)
            for a in (160,130,50,20):feuille(c,b,a,r*.5,r*.09,'lance',*KV[0],veins=0)
            ombelle20(c,b,x,y,r,14,.4,.16)
    return t,f

@carte('symphytum-tuberosum','canal','nuit')
def consoudetub21():
    F=((180,186,1),(98,268,.8),(266,256,.82));Q=[]
    def t(c):
        for n,a in enumerate((-166,-14,-144,-36)):feuille(c,B0,a,116,29,'ovale',*KA[n%2],veins=5)
        Q.extend(pieds(c,F,w=8,col='#93b174'));[poils(c,q,40,6) for q in Q]
        for i,q in enumerate(Q):alt(c,q,(10,18,26,34) if not i else (19,29,36),92 if not i else 64,25 if not i else 18,'ovale',KV,ec=58,veins=4)
        for x,y,r in ((132,528,13),(158,534,11),(206,535,12),(232,528,14)):ell_(c,x,y,r*1.2,r*.7,'#9a7a5c');ell_(c,x-3,y-2,r*.7,r*.35,'#c4a582')
    def f(c):
        for x,y,k in F:
            for dx,dy in ((-46,18),(46,14),(-24,36),(26,36),(0,16)):
                q=V(x+dx*k,y+dy*k-20*k);tige(c,((x,y),(x+dx*.6*k,y-32*k),q),3,2,'#a5bd80');a=90-dx*.3
                for d in (-20,0,20):petale(c,q,a+d,22*k,4*k,'#6f9a5a','#a9c77e','lance')
                e=rayon16(q,a,44*k);tige(c,(rayon16(q,a,6*k),rayon16(q,a,24*k),e),9*k,17*k,'#f1e6a6');trait16(c,rayon16(q,a,12*k),rayon16(q,a,36*k),'#fff9d8',3*k)
                for d in (-46,0,46):petale(c,rayon16(q,a,41*k),a+d,10*k,4*k,'#e9d88c','#fdf4c0','petale')
                trait16(c,e,rayon16(e,a,13*k),'#c9a24a',1.6)
    return t,f

@carte('sedum-rupestre','mur','ete')
def rupestre21():
    F=((180,176,1),(96,250,.8),(266,238,.82));Q=[]
    def t(c):
        for x,y in ((52,440),(104,414),(256,412),(310,436),(150,452),(212,450)):
            q=tige(c,((180+(x-180)*.75,522),(x,500),(x,y)),5,4,'#b98f80')
            for n in range(26):
                j=8+n*31//26;d=(-1)**n;petale(c,q[j],-90+d*(70-n*2.4),21,3.4,*(('#6f9c98','#b3d3c4') if n%3 else ('#b0807e','#e0b8a4')),'ovale')
        for x,y,k in F:
            q=tige(c,(B0,(180+(x-180)*.5,(y+522)/2),(x,y+22*k)),5.4,4.4,'#b9877a');Q.append(q)
            for n,j in enumerate(range(6,34,2)):petale(c,q[j],-90+(-1)**n*40,24*k,3.6*k,'#7fa69c','#c0dac4','ovale')
    def f(c):
        for x,y,k in F:
            b=V(x,y+24*k)
            for m,(dx,dy) in enumerate(((-58,6),(58,2),(-40,-12),(40,-16),(-20,-24),(20,-28),(0,-32),(-28,10),(28,8),(0,-6))):
                p=V(x+dx*k,y+dy*k);tige(c,(b,V(x+dx*.5*k,y+12*k),p),2.6,2,'#a9b070')
            for m,(dx,dy) in enumerate(((0,-32),(-20,-24),(20,-28),(-40,-12),(40,-16),(-58,6),(58,2),(0,-6),(-28,10),(28,8))):
                p=V(x+dx*k,y+dy*k)
                for h in range(7):petale(c,p,h*360/7+m*17,15.5*k,3.6*k,'#edc21e','#fff07a','lance')
                for h in range(7):boule(c,*rayon16(p,h*360/7+25+m*17,8*k),1.5*k,'#e38e1a')
                noeud15(c,p,3.6*k,5,('#d8c23a','#f6e98a'))
    return t,f

if __name__=='__main__':
    from multiprocessing import Pool
    cv2.setNumThreads(1)
    with Pool() as pool:pool.map(rendre,sys.argv[1:] or list(RECETTES),chunksize=1)
