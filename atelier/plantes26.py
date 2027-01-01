"""Lot 26. Dessins des cartes, sur le modele d'atelier/modele_dessin.py."""
import plantes25
from plantes25 import *

RECETTES=plantes25.RECETTES
RECETTES.clear()

CARMIN=('#b0505a','#d8868a')
def rameau26(c,p,a,L,n,r,K,w=3,ec=46,kind='lance'):
    """Feuille finement divisée : un axe, n paires de lanières elles-mêmes fourchues."""
    e=rayon16(p,a,L);trait16(c,p,e,K[0],w)
    for i in range(n):
        t=.22+.7*i/n;z=rayon16(p,a,L*t);l=r*(1-.55*t)
        for s in (-1,1):
            d=a+s*ec;petale(c,z,d,l,w*1.15,*K[:2],kind)
            for s2 in (-1,1):petale(c,rayon16(z,d,l*.42),d+s2*36,l*.5,w,*K[:2],kind)
    petale(c,e-(e-V(*p))*.12,a,r*.5,w*1.2,*K[:2],kind)
def main26(c,p,a,L,K,n=5,ec=42,w=.24,crn=0,kind='ovale',**k):
    """Feuille à n doigts partant du même point."""
    for i in sorted(range(n),key=lambda i:-abs(i-(n-1)/2)):d=i-(n-1)/2;feuille(c,p,a+d*ec,L*(1-.14*abs(d)),L*w,kind,*K,veins=1,crn=crn,k=5,**k)
def branche26(c,q,j,s,L,w,col,ec=44,cour=.18):
    """Rameau courbe parti du point j ; renvoie ses 40 points."""
    a=di(q,j)+s*ec;e=rayon16(q[j],a-s*ec*.35,L);m=rayon16(q[j],a,L*.5);return tige(c,(q[j],m,e),w,w*.6,col)
def etoile26(c,p,r,n,ca,cb,o=-90,w=.2,kind='lance'):
    for i in range(n):petale(c,p,o+360*i/n,r,r*w,ca,cb,kind)
def plumes26(c,p,r,n=26):
    """Boule de graines à aigrettes."""
    for i in range(n):
        a=i*137.5;e=rayon16(p,a,r*(.62+.3*(i%3)/2));trait16(c,p,e,'#e9dcc0',1.1)
        for d in (-50,-25,0,25,50):trait16(c,e,rayon16(e,a+d,r*.3),'#fffdf2',1.1)
    boule(c,*p,r*.2,'#a88058')
def ligule26(c,x,y,r,ca,cb,co):
    for n,l,w in ((18,1,.1),(13,.72,.1),(8,.44,.1)):
        for i in range(n):petale(c,(x,y),360*i/n+l*40,r*l,r*w,ca,cb,'tronque' if l==1 else 'spatule')
    boule(c,x,y,r*.13,co)
def laine26(c,q,w=1.5,n=34):
    for i in range(n):p=q[2+i*36//n];s=(-1)**i;trait16(c,p,p+V(s*(5+i%3),-3+i%4),'#fbfcf2',w)

@carte('caucalis-platycarpos','colline','aube')
def caucalis26():
    F=((180,168),(104,262),(258,246));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#a3ad74'))
        for i,q in enumerate(Q):
            poils(c,q,22,5)
            for n,j in enumerate((3,9,15,22) if not i else (14,22,30)):rameau26(c,q[j],di(q,j)+(-1)**(n+i)*58,98-n*13 if not i else 66-n*8,5,40-n*3,KA[n%2],2.4)
    def fruit(c,p,a,k):
        e=rayon16(p,a,30*k)
        for m in range(5):
            z=rayon16(p,a,(4+m*5.6)*k)
            for s in (-1,1):
                for d in (62,92):trait16(c,z,rayon16(z,a+s*d,15*k),'#f4d49a',2)
        petale(c,p,a,32*k,8.5*k,'#8aa35a','#c9cf86','ovale');trait16(c,p,e,'#e8e6ae',1.6)
    def f(c):
        for i,(x,y) in enumerate(F):
            k=1.15 if not i else .92;b=V(x,y)
            for s in (-1,0,1):
                e=b+V(s*50,-34-10*(s==0))*k;trait16(c,b,e,'#a9b878',3)
                for d in (-58,0,58):fruit(c,e,-90+s*16+d,k*.82) if s else None
                if not s:
                    for dx,dy in ((-16,2),(16,2),(0,-12),(-7,-3),(9,-6)):fleur5(c,*(e+V(dx,dy)*k),10.5*k,.42,'#efcfd6','#fffdf8',kind='petale')
    return t,f

@carte('seseli-montanum','canal','crepuscule')
def seseli26():
    F=((180,150),(96,216),(266,206),(58,318),(304,308));Q=[]
    def t(c):
        for a in (-172,-8,-154,-26,-136,-44):rameau26(c,B0,a,112,6,40,GLAUQUE[a%4//2],2.8,40)
        Q.extend(pieds(c,[(x,y+30) for x,y in F],w=5,col='#94b0a0'))
        for i,q in enumerate(Q[:3]):
            for n,j in enumerate((12,20,28)):rameau26(c,q[j],di(q,j)+(-1)**(n+i)*40,52-n*7,4,22,GLAUQUE[n%2],2.4)
    def f(c):
        for (x,y),r in zip(F,(52,42,43,31,31)):
            ombelle20(c,V(x,y+32),x,y,r,19,.46,.21,('#fffdf6','#f6e6ea','#e6b4bc'),'#a8bca0')
    return t,f

@carte('bowlesia-incana','ville','hiver')
def bowlesia26():
    P=[((180,518),(120,470),(70,420),(40,330)),((180,518),(240,470),(292,420),(320,324)),((180,518),(140,420),(110,320),(96,212)),((180,518),(224,420),(252,320),(264,204)),((180,518),(176,400),(190,280),(180,150))];Q=[];N=[]
    def t(c):
        for p in P:Q.append(liane(c,p,4.4,'#9ab88a'))
        for i,q in enumerate(Q):
            poils(c,q,26,4)
            for n,j in enumerate((9,17,25,32,38)):
                s=(-1)**(n+i);a=di(q,j)+s*52;L=40-n*2.6;p=rayon16(q[j],a,22);trait16(c,q[j],p,'#9ab88a',2.4);N.append((q[j],-s));K=(KB if (n+i)%2 else SAUGE)[n%2]
                main26(c,p,a,L,K,5,48,.26)
                for d in range(6):z=rayon16(p,a-60+d*24,L*(.45+.15*(d%2)));[trait16(c,z,rayon16(z,60*m,3.4),'#fbfdea',1) for m in range(6)]
    def f(c):
        for p,s in N:
            for d in (-34,0,34):
                e=rayon16(p,-90+s*48+d,15);trait16(c,p,e,'#b8cc92',1.8);etoile26(c,e,6.4,5,'#d8dca0','#fbf8d8',w=.4,kind='petale');boule(c,*e,2,'#b0688a')
    return t,f

@carte('cyclospermum-leptophyllum','ville','nuit')
def cyclo26():
    F=((180,130),(92,206),(272,196),(44,320),(316,310));Q=[];U=[]
    def t(c):
        Q.extend(pieds(c,F,w=4,col='#8fb87c'))
        for i,q in enumerate(Q):
            for n,j in enumerate((7,14,21,28,35) if i<3 else (18,27,35)):
                s=(-1)**(n+i);a=di(q,j)+s*50;L=74-n*9;b=q[j]
                for d in (-34,0,34):
                    e=rayon16(b,a+d,L*(1 if not d else .78));trait16(c,b,e,'#9cc98a',2.1)
                    for u in (.45,.7):
                        z=b+(e-b)*u
                        for h in (-34,34):trait16(c,z,rayon16(z,a+d+h,L*.3),'#b6dc9c',1.8)
                U.append((q[j],a-s*92,1 if n else .85))
            U.append((q[39],-90,1.1))
    def f(c):
        for p,a,k in U:
            o=rayon16(p,a,15*k);trait16(c,p,o,'#a8cc90',2)
            for d in (-70,-42,-14,14,42,70):
                e=rayon16(o,a+d,19*k);trait16(c,o,e,'#a8cc90',1.3);etoile26(c,e,5.6*k,5,'#dfe6c8','#fffef4',w=.45,kind='petale');boule(c,*e,1.5,'#9abf6a')
    return t,f

@carte('artemisia-verlotiorum','canal','crepuscule')
def verlot26():
    F=((180,110),(92,196),(268,188));Q=[]
    def fe(c,p,a,L,K):
        for u in (.3,.5):
            z=rayon16(p,a,L*u)
            for s in (-1,1):
                petale(c,z,a+s*33,L*.5,L*.065,'#c4d2c4','#eef2e4','lance');feuille(c,z+V(0,-2),a+s*29,L*.5,L*.052,'lance',*K,veins=0)
        petale(c,p,a+3,L,L*.085,'#c4d2c4','#eef2e4','lance');feuille(c,p,a,L,L*.07,'lance',*K,veins=0)
    def t(c):
        Q.extend(pieds(c,F,w=7,col='#a2707a'))
        for i,q in enumerate(Q):
            for n,j in enumerate((3,8,13,18,23) if not i else (12,18,24)):fe(c,q[j],di(q,j)+(-1)**(n+i)*56,118-n*12 if not i else 82-n*9,SOMBRE[n%2])
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate(range(23,40,2)):
                s=(-1)**n;L=(44-n*3.6)*(1 if not i else .8);e=rayon16(q[j],di(q,j)+s*48,L);trait16(c,q[j],e,'#b08a80',2)
                if n%2:feuille(c,q[j],di(q,j)+s*62,L*.95,3.4,'lance',*SOMBRE[0],veins=0)
                for m in range(4):
                    z=q[j]+(e-q[j])*(.3+.24*m);petale(c,z,62,11,4.4,'#a88a7c','#dcc8a8','ovale');boule(c,*rayon16(z,62,10),2.6,'#c8524a')
            petale(c,q[39],-90,13,5,'#a88a7c','#dcc8a8','ovale')
    return t,f

@carte('laphangium-luteoalbum','mur','hiver')
def laphangium26():
    F=((180,146),(102,206),(262,198),(46,296),(314,288));Q=[]
    def t(c):
        for n,a in enumerate((-170,-10,-148,-32,-126,-54)):feuille(c,B0,a,96,15,'spatule',*LAINE[n%2],veins=1)
        Q.extend(pieds(c,F,w=7,col='#dde4d0'))
        for i,q in enumerate(Q):alt(c,q,(5,11,17,23,29) if i<3 else (16,24,31),62 if not i else 46,6.5,'lance',LAINE,ec=34,veins=1);laine26(c,q)
    def f(c):
        for (x,y),k in zip(F,(1.2,1,1,.8,.8)):
            for dx,dy in ((-30,4),(30,2),(-17,-13),(18,-15),(0,-24),(0,0),(-14,10),(14,10)):
                p=V(x+dx*k,y+dy*k);trait16(c,(x,y+28*k),p,'#e4e8d8',3)
                for d in (-40,40,-20,20,0):petale(c,p+V(0,11*k),-90+d,21*k,5*k,'#d9b45a','#fbeeb0','ovale')
                for d in (-14,0,14):boule(c,*rayon16(p+V(0,11*k),-90+d,18*k),2*k,'#e8806a')
    return t,f

@carte('filago-vulgaris','colline','ete')
def filago26():
    Q=[];B=[]
    def t(c):
        q=tige(c,(B0,(176,440),(180,330)),7,6,'#d4dcc4');Q.append(q)
        for s in (-1,1):
            r=tige(c,((180,330),(180+s*54,290),(180+s*64,206)),5.6,4.6,'#d4dcc4');Q.append(r)
            for s2,L in ((s,54),(-s,46)):Q.append(tige(c,(r[39],r[39]+V(s2*L*.8,-26),r[39]+V(s2*L*.86,-78)),4.4,3.6,'#d4dcc4'))
        for s in (-1,1):Q.append(tige(c,((178,470),(180+s*70,440),(180+s*112,350)),5,4,'#d4dcc4'))
        for i,q in enumerate(Q):
            for n,j in enumerate(range(4,38,6 if i in(0,1,4) else 9)):
                for s in (-1,1):feuille(c,q[j+(s>0)*2],di(q,j)+s*28,38 if i else 46,5,'lance',*LAINE[(n+(s>0))%2],veins=1)
            laine26(c,q,1.3,26);B.append((q[39],1 if i in(0,1,4) else .88))
    def f(c):
        for p,k in B:
            for d in (-150,-30,-120,-60):petale(c,p+V(0,12*k),d,32*k,4.5*k,'#b4c6a4','#e6ecd4','lance')
            ell_(c,*p,20*k,19*k,'#dfe4cc')
            for i in range(20):a=i*137.5;r=19*k*math.sqrt((i+.5)/20);z=rayon16(p,a,r*.72);petale(c,z,a,11*k,3.6*k,'#c9a13e','#f6e69a','lance')
            noeud15(c,p,7*k,7,('#fbf6d8','#e0bb58'))
    return t,f

@carte('gnaphalium-antillanum','ville','aube')
def antilles26():
    F=((180,130),(112,214),(250,206),(62,300),(302,292));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=5.4,col='#c8d2b6',k=.55))
        for i,q in enumerate(Q):
            for n,j in enumerate(range(4,30,4)):
                s=(-1)**(n+i);a=di(q,j)+s*40;L=74-n*6 if not i else 54-n*4;petale(c,q[j],a+s*4,L,5.4,'#dfe7dc','#fbfcf4','spatule');feuille(c,q[j],a,L,4.4,'spatule',*KA[n%2],veins=1,cv=s*.14)
    def f(c):
        for i,q in enumerate(Q):
            k=1 if not i else .82
            for n,j in enumerate((20,24,28,32,36,39)):
                p=q[j];w=(16-n*1.2)*k
                if n<4:feuille(c,p,di(q,j)+(-1)**n*58,40*k,3.8,'lance',*KA[0],veins=0)
                for s in (-1,0,1):
                    b=p+V(s*w*.75,-abs(s)*2)
                    for d in (-18,18,0):petale(c,b+V(0,5),-90+s*32+d,20*k,4.4*k,'#96623a','#d9a866','ovale')
                    boule(c,*rayon16(b+V(0,5),-90+s*32,18*k),2.6*k,'#f4e0b4')
                ell_(c,p[0],p[1]+6,8*k,4*k,'#f2f4e6')
    return t,f

@carte('crepis-pulchra','ville','ete')
def pulchra26():
    F=((180,110),(112,156),(250,148),(64,222),(300,212),(150,240),(228,250));Q=[]
    def t(c):
        for n,a in enumerate((-172,-8,-150,-30)):feuille(c,B0,a,118,23,'spatule',*CLAIR[n%2],veins=5,crn=.12,k=8)
        q=tige(c,(B0,(178,420),(180,330)),9,6,'#a5bd78');Q.append(q);poils(c,q,24,5)
        for n,j in enumerate((8,18,28)):feuille(c,q[j],-90+(-1)**n*52,92-n*14,20-n*3,'laiteron',*CLAIR[n%2],veins=3)
        for x,y in F:r=tige(c,((180,334),((180+x)/2,(y+300)/2+10),(x,y+28)),3.6,2.4,'#a5bd78');Q.append(r);feuille(c,r[14],di(r,14)+30,22,3,'lance',*CLAIR[0],veins=0)
    def f(c):
        for n,(x,y) in enumerate(F):
            k=1.1 if n<3 else .95;p=V(x,y+4)
            if n in(4,5):
                for d in (-5,0,5):petale(c,p+V(d,26*k),-90+d,40*k,4.4*k,'#7ea35c','#bcd48c','ovale')
                petale(c,p+V(0,-8*k),-90,11*k,3.6*k,'#eab42e','#ffdf6a','ovale');continue
            for d in np.linspace(-72,72,11):petale(c,p,-90+d,25*k,4*k,'#eebd30','#ffe272','tronque')
            for d in np.linspace(-46,46,7):petale(c,p,-90+d,16*k,3.2*k,'#f6cf4a','#fff0a0','spatule')
            for d in (-7,-3.5,0,3.5,7):petale(c,p+V(d*.5,28*k),-90+d*.6,31*k,3.4*k,'#6f9654','#b4cf88','lance')
            for d in (-34,34):petale(c,p+V(0,27*k),-90+d,9*k,2.4*k,'#6f9654','#a8c67c','lance')
    return t,f

@carte('crepis-foetida','colline','aube')
def fetide26():
    Q=[]
    def t(c):
        for n,a in enumerate((-174,-6,-154,-26,-132,-48)):feuille(c,B0,a,112,21,'pissenlit',*OLIVE[n%2],veins=1)
        for P,w in ((((180,520),(150,380),(104,210)),6),(((180,520),(190,360),(206,150)),7),(((180,520),(240,400),(292,262)),6)):q=tige(c,P,w,w*.6,'#a5a87c');Q.append(q);poils(c,q,30,6,'#fbf4dc');alt(c,q,(13,22),48,9,'laiteron',OLIVE,ec=40,veins=1)
        for (x0,y0),(x1,y1),(x,y) in (((136,324),(80,300),(52,350)),((196,300),(250,210),(284,186)),((270,330),(318,330),(330,380))):Q.append(tige(c,((x0,y0),(x1,y1),(x,y)),4,3,'#a5a87c'))
    def f(c):
        def inv(p,a,k):
            for d in (-26,26,-13,13,0):petale(c,p,a+d,30*k,5*k,'#8a9a70','#c6cca4','lance')
        for x,y,r in ((104,206,38),(206,144,44)):
            for i in range(16):petale(c,(x,y),22.5*i+8,r*1.05,r*.1,'#c8604a','#e89058','tronque')
            ligule26(c,x,y,r*.97,'#eeb82e','#ffe070','#e09a24')
        plumes26(c,(290,190),40);plumes26(c,(292,266),30,20)
        for x,y in ((52,352),(330,382)):inv((x,y-4),90,1);petale(c,(x,y+20),90,14,5,'#d8664a','#f0a050','ovale')
    return t,f

@carte('inula-conyza','colline','crepuscule')
def conyze26():
    F=((180,178),(88,246),(274,236));Q=[]
    def t(c):
        for n,a in enumerate((-170,-10,-140,-40)):feuille(c,B0,a,110,30,'ovale',*KC[n%2],veins=5,crn=.05)
        Q.extend(pieds(c,F,w=8,col='#a07a70'))
        for i,q in enumerate(Q):alt(c,q,(7,14,21,28) if not i else (17,26),92 if not i else 64,25 if not i else 17,'ovale',KC,ec=54,veins=5,crn=.07)
    def f(c):
        for (x,y),k in zip(F,(1.2,.95,.97)):
            for dx,dy in ((-46,2),(46,0),(-30,-20),(31,-23),(-13,-36),(14,-38),(0,-12),(-20,8),(22,8)):
                p=V(x+dx*k,y+dy*k);tige(c,((x,y+46*k),(x+dx*.6*k,y+26*k),p+V(0,8)),2.6,2,'#a07a70')
                for d in (-20,20,-8,8):petale(c,p+V(0,17*k),-90+d,24*k,4.6*k,'#8f8a4e','#c8c078','lance')
                for d in (-28,28,-14,14):petale(c,rayon16(p+V(0,17*k),-90+d*.5,15*k),-90+d,9*k,2.6*k,'#9a4054','#c8687a','lance')
                for d in np.linspace(-34,34,6):petale(c,p+V(0,-3*k),-90+d,11*k,2.3*k,'#e29a24','#ffce50','spatule')
    return t,f

@carte('erigeron-bonariensis','ville','crepuscule')
def buenos26():
    F=((180,216),(84,140),(276,132),(38,256),(322,246));Q=[]
    def t(c):
        q0=tige(c,(B0,(180,380),(180,216)),8,5,'#9fb08c');Q.append(q0)
        for (x,y),j in zip(F[1:],(20,22,13,15)):Q.append(tige(c,(q0[j],(x+(180-x)*.25,y+110),(x,y)),5,3.4,'#9fb08c'))
        for i,q in enumerate(Q):
            poils(c,q,26,5)
            for n,j in enumerate(range(3,36,5) if not i else range(10,36,7)):feuille(c,q[j],di(q,j)+(-1)**n*44,92-n*9 if not i else 48-n*4,5.4,'lance',*GRIS[n%2],veins=1,cv=(-1)**n*.25)
    def f(c):
        for i,(x,y) in enumerate(F):
            k=1.1 if i<3 else .9
            for dx,dy in ((-26,14),(27,10),(-17,-12),(18,-16),(0,-32),(0,2)):
                p=V(x+dx*k,y+dy*k);tige(c,((x,y+44*k),(x+dx*.5*k,y+28*k),p+V(0,10)),2.4,1.8,'#9fb08c')
                for d in np.linspace(-24,24,7):petale(c,p+V(0,-4*k),-90+d,12*k,2*k,'#f2e2da','#fffdf6','spatule')
                ell_(c,p[0],p[1]+4*k,9.4*k,10.5*k,'#7f9f72')
                for d in (-24,-8,8,24):petale(c,p+V(0,14*k),-90+d,22*k,3*k,'#6c8f64','#b2c89c','lance')
                for d in (-10,10):boule(c,*(p+V(d*.5*k,-12*k)),1.7*k,'#c87a80')
    return t,f

@carte('symphyotrichum-x-salignum','canal','aube')
def saule26():
    F=((180,136,33),(112,176,29),(250,168,30),(60,246,27),(302,238,27),(146,250,25),(218,246,25));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#9a8a6c',k=.3))
        for i,q in enumerate(Q[:5]):alt(c,q,(5,11,17,23,29) if not i else (14,21,28),88 if not i else 58,9 if not i else 6.5,'lance',KA if i%2 else KB,ec=50,veins=1,dl=.1)
    def f(c):
        for n,(x,y,r) in enumerate(F):
            ca,cb=(('#b9b0e4','#f2eefc'),('#e4e0f2','#ffffff'))[n%2]
            for i in range(20):petale(c,(x,y),18*i+n*7,r*(1 if i%2 else .93),r*.085,ca,cb,'spatule')
            coeur25(c,x,y,r*.27,14,'#e0a02c' if n%3 else '#b8604a','#ffe070')
    return t,f

@carte('cotula-australis','mur','hiver')
def cotule26():
    F=((180,166),(104,222),(256,214),(52,312),(308,302),(140,330),(226,324));Q=[]
    def t(c):
        for n,a in enumerate((-174,-6,-158,-22,-140,-40,-120,-60)):rameau26(c,B0,a,126-(n%2)*16,5,42,KB[n%2] if n%3 else CLAIR[0],5,44,'spatule')
        for x,y in ((96,420),(262,416),(180,400)):
            q=tige(c,(B0,((180+x)/2,480),(x,y)),3.4,2.6,'#9cc07e')
            for n,a in enumerate((-150,-90,-30)):rameau26(c,q[39],a,66,4,30,CLAIR[n%2],4,44,'spatule')
        Q.extend(pieds(c,F,w=2.8,col='#a9c48a'))
        for q in Q:poils(c,q,18,4)
    def f(c):
        for n,(x,y) in enumerate(F):
            r=17 if n<3 else 14
            for i in range(12):petale(c,(x,y),30*i,r*1.22,r*.24,'#7fa862','#b9d68c','ovale')
            coeur25(c,x,y,r*.86,30,'#dfe2a8','#fdfbe2');coeur25(c,x,y,r*.4,9,'#c9cf7a','#f0eca2')
    return t,f

@carte('potentilla-argentea','colline','ete')
def argentee26():
    F=((180,146),(98,196),(266,188),(52,300),(306,292),(150,262),(222,270));Q=[]
    def mainb(c,p,a,L,n=5):
        for d in (-2,2,-1,1,0):
            b=a+d*40;l=L*(1-.1*abs(d));petale(c,p,b+4,l*1.04,l*.24,'#d4dcd4','#f6f8ee','spatule');feuille(c,p,b,l,l*.19,'pissenlit' if L>44 else 'spatule',*SOMBRE[int(d)%2],veins=1,crn=.1,k=4)
    def t(c):
        for a in (-168,-12,-140,-40):p=rayon16(B0,a,62);trait16(c,B0,p,'#c0b49c',3);mainb(c,p,a,56)
        Q.extend(pieds(c,F,w=4.6,col='#cfc4b4'))
        for i,q in enumerate(Q[:5]):
            for n,j in enumerate((9,18,27) if not i else (17,27)):mainb(c,q[j]+V((-1)**(n+i)*12,-5),di(q,j)+(-1)**(n+i)*46,48-n*5 if not i else 38-n*4)
    def f(c):
        for n,(x,y) in enumerate(F):
            r=31 if n<3 else 25
            for i in range(5):petale(c,(x,y),-54+72*i,r*.8,r*.15,'#a9bd94','#e2ead2','lance')
            for i in range(5):petale(c,(x,y),-90+72*i,r,r*.43,'#eab820','#ffe65c','petale')
            for i in range(14):e=rayon16((x,y),i*25.7,r*.36);trait16(c,(x,y),e,'#f6e48c',1.2);boule(c,*e,1.8,'#d8901e')
            boule(c,x,y,r*.16,'#cdd66a')
    return t,f

@carte('lepidium-graminifolium','mur','crepuscule')
def passerage26():
    Q=[];H=[]
    def t(c):
        for n,a in enumerate((-172,-8,-150,-30,-130,-50)):feuille(c,B0,a,100,9,'pissenlit' if n%2 else 'lance',*KB[n%2],veins=1)
        for x,y in ((180,112),(104,160),(258,152)):
            q=tige(c,(B0,(180+(x-180)*.3,360),(x,y)),5.4,2.6,'#93b584');Q.append(q);H.append(q)
            for n,j in enumerate((11,17,23,29)):
                s=(-1)**n if x==180 else (1 if (x>180)==(n%2==0) else -1);r=branche26(c,q,j,s,118-n*16,2.8,'#93b584',46);H.append(r);feuille(c,q[j],di(q,j)+s*66,40-n*4,2.8,'lance',*KB[0],veins=0)
    def f(c):
        for q in H:
            for n,j in enumerate(range(17,36,3)):
                s=(-1)**n;e=rayon16(q[j],di(q,j)+s*58,11);trait16(c,q[j],e,'#a8c090',1.4);petale(c,e-(e-q[j])*.2,di(q,j)+s*46,11,4,'#8ba85c','#dbe29a','ovale')
            p=q[39]
            for dx,dy in ((-9,3),(9,3),(0,-9),(0,2),(-5,-4),(6,-4)):croix(c,*(p+V(dx,dy)),8.4,'#e6dff0','#ffffff','#b9a2c4',dx*5)
    return t,f

@carte('sisymbrium-orientale','ville','aube')
def orient26():
    F=((180,140),(98,216),(266,206));Q=[]
    def t(c):
        for n,a in enumerate((-170,-10,-144,-36)):feuille(c,B0,a,116,22,'pissenlit',*GRIS[n%2],veins=1)
        Q.extend(pieds(c,F,w=7,col='#a6b184'))
        for i,q in enumerate(Q):
            poils(c,q,26,5)
            for n,j in enumerate((5,11,17) if not i else (16,)):s=(-1)**(n+i);feuille(c,q[j],di(q,j)+s*58,88-n*12 if not i else 54,13-n*2,'fleche' if n else 'pissenlit',*OLIVE[n%2],veins=1)
    def f(c):
        for i,(q,(x,y)) in enumerate(zip(Q,F)):
            k=1 if not i else .82
            for n,j in enumerate(range(21,38,2)):
                s=(-1)**n;a=di(q,j)+s*(58-n*2.4);L=(112-n*7)*k;p=tige(c,(q[j],rayon16(q[j],a,L*.5),rayon16(q[j],a-s*12,L)),3.6,2.6,'#9fb878')
                trait16(c,p[3],p[36],'#dbe6a8',1)
            for dx,dy in ((-27,7),(27,5),(-16,-13),(17,-15),(0,-27),(0,0)):p=V(x+dx*k,y+dy*k);trait16(c,(x,y+20*k),p,'#a6b184',2);croix(c,*p,17*k,'#ecd048','#fff29a','#c8b83a',dx*3)
            for d in (-8,8,0):petale(c,(x+d*k,y-22*k),-90+d*2,13*k,4*k,'#b4bf5e','#e6e08a','ovale')
    return t,f

@carte('thlaspi-perfoliatum','colline','hiver')
def perfolie26():
    F=((180,150),(104,234),(258,226));Q=[]
    def t(c):
        for n,a in enumerate((-172,-8,-148,-32,-122,-58)):feuille(c,B0,a,76,19,'spatule',*GLAUQUE[n%2],veins=1)
        Q.extend(pieds(c,F,w=6,col='#9cbcae'))
        for i,q in enumerate(Q):
            for n,j in enumerate((7,13,19) if not i else (13,20)):
                s=(-1)**(n+i);b=q[j];a=di(q,j)+s*38;L=(84-n*9)*(1 if not i else .78)
                for d in (-1,1):petale(c,b,a+180+d*34,L*.24,L*.11,*GLAUQUE[n%2][:2],'ovale')
                feuille(c,b,a,L,L*.25,'ovale',*GLAUQUE[n%2],veins=3)
    def f(c):
        for i,(q,(x,y)) in enumerate(zip(Q,F)):
            k=1 if not i else .82
            for n,j in enumerate(range(24,38,2)):
                s=(-1)**n;a=di(q,j)+s*82;L=(38-n*2)*k;e=rayon16(q[j],a,L);trait16(c,q[j],e,'#9cbcae',2)
                b=e;u=-90+s*34
                for d in (-1,1):petale(c,b,u+d*21,25*k,8.5*k,'#a3bf72','#e0e6a4','petale')
                petale(c,b,u,16*k,5*k,'#7f9f5c','#b4cc84','ovale')
            for dx,dy in ((-17,4),(17,4),(-9,-10),(10,-10),(0,2),(0,-20)):croix(c,x+dx*k,y+dy*k,12.5*k,'#e8ecf6','#ffffff','#e2d86a',dx*4)
    return t,f

@carte('campanula-erinus','mur','crepuscule')
def erine26():
    Q=[];B=[]
    def pousse(c,p,a,L,n,w,s):
        q=tige(c,(p,rayon16(p,a+s*8,L*.55),rayon16(p,a,L)),w,w*.8,'#b09a80');Q.append(q);poils(c,q,14,5)
        for d in (-1,1):feuille(c,q[38],a+d*72,30+n*5,10+n*2.5,'ovale',*KB[int(d>0)],veins=2,crn=.15,k=4)
        if n>1:
            for d,j in ((-1,16),(1,26)):feuille(c,q[j],a+d*58,26+n*6,10+n*2,'ovale',*KB[int(d>0)],veins=2,crn=.15,k=4)
        B.append((q[39],a,n))
        if n:
            for d in (-1,1):pousse(c,q[39],a+d*((27,27,21,24)[n]),L*.86,n-1,w*.84,d)
    def t(c):
        for n,a in enumerate((-168,-12,-140,-40)):feuille(c,B0,a,72,20,'spatule',*KB[n%2],veins=3,crn=.14,k=5)
        pousse(c,B0,-90,112,3,6,0)
        for s in (-1,1):pousse(c,V(180,505),-90+s*52,104,1,4.4,s)
    def f(c):
        for p,a,n in B:
            e=rayon16(p,a+(0 if not n else 0),12 if not n else 9);k=1 if not n else .84
            for i in range(5):petale(c,e,a+(i-2)*52,21*k,4.6*k,'#6f9a5c','#b0cf8a','lance')
            for d in (-44,44,-22,22,0):petale(c,e,a+d,19*k,5.4*k,'#a9b2ea','#eef0ff','petale')
            boule(c,*rayon16(e,a,7*k),2.6*k,'#fffbe0')
    return t,f

@carte('scleranthus-annuus','ville','ete')
def gnavelle26():
    P=[((180,516),(110,500),(50,470),(28,400)),((180,516),(250,500),(310,470),(332,392)),((180,516),(120,450),(80,380),(62,296)),((180,516),(240,450),(284,380),(300,286)),((180,516),(150,400),(130,300),(124,204)),((180,516),(214,400),(232,300),(240,196)),((180,516),(176,440),(184,360),(182,290))];Q=[]
    def t(c):
        for p in P:Q.append(liane(c,p,4,'#b88a68'))
        for i,q in enumerate(Q):
            for n,j in enumerate(range(5,39,4)):
                for s in (-1,1):feuille(c,q[j],di(q,j)+s*(52+n%3*6),42-n*1.4,2.7,'epee',*CLAIR[(n+(s>0))%2],veins=0,cv=-s*.3)
    def f(c):
        for i,q in enumerate(Q):
            for m,j in enumerate((24,32,39)):
                for dx,dy in (((-14,2),(14,0),(0,-16),(0,5)) if j==39 else ((-10,0),(11,-3))):
                    p=q[j]+V(dx,dy);r=14.5 if j==39 else 11.5
                    for a in range(5):petale(c,p,-90+72*a+m*20,r,r*.27,'#f2f4dc','#ffffff','lance');petale(c,p,-90+72*a+m*20,r*.9,r*.17,'#7fae4a','#bcdc7c','lance')
                    boule(c,*p,r*.22,'#d9c860')
    return t,f

def tapis26(c,Q,N,P,col,K,L,velu,gr):
    """Herniaire : tiges en étoile sur le sol, petites feuilles et paquets de fleurs vertes."""
    for p in P:Q.append(liane(c,p,4.4,col,2.6))
    for i,q in enumerate(Q):
        velu and poils(c,q,34,5,'#fbfdf0',1.3)
        for n,j in enumerate(range(5,40,4)):
            for s in (-1,1):
                a=di(q,j)+s*62;feuille(c,q[j],a,L*(1-n*.025),L*.3,'ovale',*K[(n+(s>0))%2],veins=0)
                if velu:
                    for h in (-50,-25,0,25,50):z=rayon16(q[j],a+h*.45,L*(1-n*.025)*.86);trait16(c,z,rayon16(z,a+h*1.3,6.5),'#fdfef4',1.2)
            if n>1:N.append((q[j],(-1)**n,n))
@carte('herniaria-glabra','ville','crepuscule')
def glabre26():
    P=[((180,500),(110,500),(50,470),(24,410)),((180,500),(250,500),(310,470),(336,404)),((180,500),(100,450),(60,370),(40,280)),((180,500),(260,450),(300,370),(322,272)),((180,500),(140,400),(110,290),(98,190)),((180,500),(220,400),(250,290),(264,182)),((180,500),(170,380),(188,260),(180,140))];Q=[];N=[]
    def t(c):tapis26(c,Q,N,P,'#b87a60',CLAIR,23,False,1)
    def f(c):
        for p,s,n in N:
            z=p+V(s*8,-6)
            noeud15(c,z,12,9,('#c4dc5c','#eef29a','#a4c44a'));[boule(c,*rayon16(z,a,6),1.5,'#fdfbd8') for a in (20,140,260)]
    return t,f
@carte('herniaria-hirsuta','mur','hiver')
def hirsute26():
    P=[((180,512),(120,490),(60,500),(26,440)),((180,512),(240,490),(300,500),(334,432)),((180,512),(130,440),(70,410),(44,330)),((180,512),(230,440),(290,410),(318,322)),((180,512),(150,410),(116,330),(90,226)),((180,512),(212,410),(246,330),(272,218)),((180,512),(184,400),(168,300),(180,170))];Q=[];N=[]
    def t(c):tapis26(c,Q,N,P,'#a89a84',SAUGE,27,True,1)
    def f(c):
        for p,s,n in N:
            z=p+V(s*8,-5)
            for a in range(0,360,30):trait16(c,rayon16(z,a,7),rayon16(z,a,15),'#fdfef4',1.2)
            noeud15(c,z,11,8,('#a9c08c','#dfe8c4','#c0cf9c'));boule(c,*z,1.8,'#f4e690')
    return t,f

@carte('myosoton-aquaticum','canal','aube')
def aquatique26():
    F=((180,140,36),(96,196,31),(270,188,32),(140,278,26),(226,284,26));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=5,col='#9ab57c'))
        for s in (-1,1):Q.append(liane(c,((180,518),(180+s*60,500),(180+s*110,450),(180+s*138,380)),5,'#9ab57c'))
        for i,q in enumerate(Q):
            for n,j in enumerate((7,15,23,31) if i in(0,5,6) else (20,29)):
                for s in (-1,1):L=(64-n*7) if not i else 42-n*4;feuille(c,q[j],di(q,j)+s*(66-n*3),L,L*.34,'coeur',*(KA if i%2 else CLAIR)[(n+(s>0))%2],veins=3)
    def f(c):
        for n,(x,y,r) in enumerate(F):
            for i in range(5):petale(c,(x,y),-54+72*i,r*.72,r*.17,'#6f9f58','#aed08a','ovale')
            for i in range(5):
                for d in (-15,15):petale(c,(x,y),-90+72*i+d,r,r*.12,'#e2e8f4','#ffffff','spatule')
            for i in range(10):e=rayon16((x,y),36*i+9,r*.4);trait16(c,(x,y),e,'#f4f6e4',1.2);boule(c,*e,1.9,'#a86a8a')
            boule(c,x,y,r*.14,'#cfe08a')
        for p in (Q[5][39],Q[6][39]):petale(c,p,-70,20,7,'#8ab46a','#c4dc94','ovale')
    return t,f

@carte('chamaesyce-peplis','canal','braise')
def peplide26():
    P=[((180,486),(120,500),(60,470),(30,400)),((180,486),(240,500),(300,470),(330,392)),((180,486),(120,420),(70,370),(52,276)),((180,486),(240,420),(290,370),(308,268)),((180,486),(160,390),(120,290),(118,180)),((180,486),(204,390),(240,290),(246,172)),((180,486),(170,390),(188,300),(182,226))];Q=[];N=[]
    def t(c):
        for p in P:Q.append(liane(c,p,8,'#c2405a',4.4))
        for i,q in enumerate(Q):
            for n,j in enumerate(range(7,40,5)):
                for s in (-1,1):
                    a=di(q,j)+s*64;L=41-n*2;petale(c,rayon16(q[j],a+s*60,2),a-s*52,L*.36,L*.2,*GLAUQUE[1][:2],'ovale');feuille(c,q[j],a,L,L*.3,'ovale',*(GLAUQUE if n%3 else (('#8a8f98','#b9b6ae','#f0d8cc'),)*2)[(n+(s>0))%2],veins=1,cv=-s*.35)
                if n:N.append((q[j],(-1)**n))
    def f(c):
        for p,s in N:
            z=p+V(s*7,-7)
            for d in (-60,0,60):ell_(c,*rayon16(z,-90+d,4.6),4,4,'#d86a6a')
            for a in (-40,220):boule(c,*rayon16(z,a,5),2,'#ffe2a0')
            boule(c,*z,2.2,'#7a2a40')
    return t,f

def plumeuse26(c,p,a,L,n,l,r,K,velu=False,pc='#8fb072'):
    """Feuille composée : n paires de folioles et une au bout."""
    e=rayon16(p,a,L);trait16(c,p,e,pc,2.4)
    for i in range(n):
        z=rayon16(p,a,L*(.2+.72*i/max(1,n-1)))
        for s in (-1,1):feuille(c,z,a+s*64,l*(1-.25*i/n),r,'spatule',*K[(i+(s>0))%2],veins=1 if not velu else 0);velu and trait16(c,rayon16(z,a+s*64,l*.8),rayon16(z,a+s*50,l*1.12),'#f4fbe4',1.2)
    feuille(c,e,a,l,r,'spatule',*K[0],veins=1)
@carte('coronilla-cretica','colline','aube')
def crete26():
    F=((180,158),(92,236),(270,226));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=5,col='#a0b582'))
        for s in (-1,1):Q.append(liane(c,((180,518),(180+s*50,480),(180+s*100,440),(180+s*136,350)),4.4,'#a0b582'))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,14,22) if not i else (15,25,35)):plumeuse26(c,q[j],di(q,j)+(-1)**(n+i)*58,82-n*9 if not i else 58-n*3,5,21 if not i else 16,7.4 if not i else 5.6,KB if i%2 else KA)
    def f(c):
        for i,(x,y) in enumerate(F):
            k=1.15 if not i else .92;q=Q[i]
            for m,j in enumerate((29,34) if not i else (30,)):
                s=(-1)**(m+i);o=rayon16(q[j],di(q,j)+s*50,30*k);trait16(c,q[j],o,'#a0b582',2.6)
                for d in (-20,-4,12):
                    e=rayon16(o,-90+s*20+d,72*k);p=tige(c,(o,rayon16(o,-90+s*34+d,38*k),e),4.4,2.4,'#b0844a')
                    for h in (10,18,26,33):trait16(c,p[h]-V(3,0),p[h]+V(3,0),'#f0d8a0',1.5)
            for d in (-76,-38,0,38,76):
                p=rayon16((x,y+6*k),-90+d,24*k);trait16(c,(x,y+20*k),p,'#a0b582',2);pois(c,*p,15*k,-90+d,('#f0b8cc','#fff4f6') if d%76 else ('#dd8fb0','#f8d4e0'),('#f6dbe6','#fffafc'));boule(c,*rayon16(p,90+d,8*k),2.3*k,'#6a2450')
    return t,f

@carte('lathyrus-hirsutus','colline','nuit')
def hirsute_g26():
    F=((180,170),(92,236),(270,226));Q=[]
    def t(c):
        for s in (0,-1,1):
            x=180+s*92;q=tige(c,(B0,(180+s*70,380),(x,160 if not s else 250)),5,3.6,'#8fb87c');Q.append(q)
            for h in (-5,5):c.line(s3(q[2:38]+V(h,0)),'#b4d69a',1.8)
            for n,j in enumerate((6,15,24,33) if not s else (14,25,36)):
                z=(-1)**(n+(s>0));a=di(q,j)+z*50;p=rayon16(q[j],a,20);trait16(c,q[j],p,'#8fb87c',3)
                for d in (-20,20):feuille(c,p,a+d,80-n*7 if not s else 60-n*4,7.6,'lance',*KB[(n+(d>0))%2],veins=1)
                vrille(c,p,a,30,z)
                for d in (-1,1):petale(c,q[j],di(q,j)+d*34,16,3.6,*KB[0][:2],'lance')
    def f(c):
        for i,(j,s,L) in enumerate(((20,1,86),(31,-1,74),(20,-1,66),(20,1,66))):
            q=Q[(0,0,1,2)[i]];e=q[j]+V(s*L*.62,-L*.72);p=tige(c,(q[j],q[j]+V(s*L*.5,-L*.25),e),2.8,2,'#a0c48a');k=1.25 if i<2 else 1.05
            petale(c,e+V(0,6),90,15*k,6*k,'#7f9f62','#b8d08e','ovale');pois(c,*e,27*k,-90+s*12,('#8a2a8e','#c65cc8'),('#8f92e4','#d6dcff'),'#5a1a66')
        for (x,y,a) in ((206,120,-70),(64,330,110),(300,330,70)):
            p=V(x,y)
            if y<200:continue
            petale(c,p,a,58,10,'#8a9a5c','#c8cf8e','ovale')
            for m in range(9):
                z=rayon16(p,a,6+m*5.4)
                for s in (-1,1):e=rayon16(z,a+s*90,7*math.sin(math.pi*(m+1)/10)+1);trait16(c,e,rayon16(e,a+s*70,6),'#fdf8dc',1.3)
        q=Q[0];tige(c,(q[36],q[36]+V(6,-22),V(184,118)),2.6,1.8,'#a0c48a');pois(c,184,118,30,-96,('#8a2a8e','#c65cc8'),('#8f92e4','#d6dcff'),'#5a1a66')
    return t,f

@carte('ornithopus-compressus','ville','aube')
def pied26():
    F=((180,166),(100,214),(260,206),(50,320),(310,312));Q=[]
    def t(c):
        for a in (-166,-14):plumeuse26(c,B0,a,120,10,17,4.6,SAUGE,True)
        Q.extend(pieds(c,F,w=4,col='#a9b58a',k=.6))
        for i,q in enumerate(Q):
            poils(c,q,24,5)
            for n,j in enumerate((8,17,26) if i<3 else (20,)):plumeuse26(c,q[j],di(q,j)+(-1)**(n+i)*52,96-n*16 if not i else 74-n*12,9,15-n,4.2,KD if n%2 else SAUGE,True)
    def f(c):
        for i,(x,y) in enumerate(F):
            k=1.15 if i<3 else .95;o=V(x,y)
            for s in (-1,1) if i<3 else ((-1,) if i==3 else (1,)):
                for d in (0,16):
                    p=tige(c,(o,o+V(s*(34+d),14-d)*k,o+V(s*(60+d*.4),-30-d*1.6)*k),6*k,2.6*k,'#b08a54')
                    for h in range(4,34,5):trait16(c,p[h]-V(1.4,3.4)*k,p[h]+V(1.4,3.4)*k,'#ecd49c',1.5)
            plumeuse26(c,o+V(0,10)*k,-90,34*k,5,13*k,3.8*k,SAUGE,True)
            for d in (-58,-20,20,58):p=rayon16(o,-90+d,15*k);pois(c,*p,13.5*k,-90+d,('#eab61e','#ffe25a'),('#f0c83a','#fff09a'),'#c8702a')
    return t,f

@carte('trifolium-glomeratum','ville','crepuscule')
def aggl26():
    P=[((180,508),(110,500),(50,460),(30,380)),((180,508),(250,500),(310,460),(330,370)),((180,508),(120,420),(80,340),(76,238)),((180,508),(240,420),(280,330),(286,228)),((180,508),(170,400),(190,270),(180,150))];Q=[];N=[]
    def t(c):
        for p in P:Q.append(liane(c,p,5,'#b8806a'))
        for i,q in enumerate(Q):
            for n,j in enumerate((10,19,28,37)):
                s=(-1)**(n+i);a=di(q,j)+s*58;p=rayon16(q[j],a,26);trefle(c,p,a,25,13,(KA if (i+n)%2 else KB)[n%2],q[j],ec=92,kind='petale',crn=.06,k=7);N.append((q[j],-s,n));a2=di(q,j)-s*84;p2=rayon16(q[j],a2,30);n%2 and trefle(c,p2,a2,20,10,KB[0],q[j],ec=92,crn=.06,k=7)
    def f(c):
        for p,s,n in N:
            r=19 if n<3 else 17;z=p+V(s*4,-5)
            for i in range(14):a=i*360/14;petale(c,rayon16(z,a,r*.45),a,r*.85,r*.15,'#7f9a5e','#c2cf92','lance')
            for m,(h,l) in enumerate(((12,1),(8,.68),(4,.34))):
                for i in range(h):a=360*i/h+m*17;petale(c,rayon16(z,a,r*l*.35),a,r*.55,r*.13,'#d68aa4','#fbdde4','ovale')
    return t,f

@carte('trifolium-resupinatum','ville','ete')
def perse26():
    F=((180,146,38),(96,210,31),(268,200,32),(48,318,25),(312,308,25));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=4.4,col='#9fbf7a'))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,13,20,27) if not i else (13,22)):s=(-1)**(n+i);a=di(q,j)+s*62;p=rayon16(q[j],a,40-n*3);trefle(c,p,a,31 if not i else 24,16 if not i else 12,CLAIR[n%2],q[j],ec=94,crn=.06,k=8)
    def f(c):
        for n,(x,y,r) in enumerate(F):
            if n<3:
                for h,l,w in ((13,1,.15),(11,.74,.14),(8,.48,.13)):
                    for i in range(h):a=360*i/h+l*70;petale(c,rayon16((x,y),a,r*l*.25),a,r*l*.8,r*w,'#cf5f9e' if l==1 else '#dd83b6','#f8c6de','spatule')
                for i in range(7):petale(c,(x,y),51*i,r*.24,r*.06,'#b04a88','#f4b8d6','lance')
            else:
                for i in range(15):z=rayon16((x,y),i*137.5,r*math.sqrt((i+.5)/15)*.86);ell_(c,*z,r*.34,r*.34,'#d9b8a4');ell_(c,*(z-V(1.6,1.8)),r*.25,r*.25,'#fbeee2');[trait16(c,z,rayon16(z,i*137.5+d,r*.5),'#c8788e',1.3) for d in (-14,14)]
    return t,f

@carte('vicia-narbonensis-ssp-serratifolia','canal','crepuscule')
def narbonne26():
    F=((180,140),(88,230),(272,220));Q=[];N=[]
    def t(c):
        Q.extend(pieds(c,F,w=8,col='#94b288'))
        for i,q in enumerate(Q):
            for n,j in enumerate((7,16,25,34) if not i else (18,31)):
                s=(-1)**(n+i);a=di(q,j)+s*54;L=86-n*9 if not i else 66-n*8;e=rayon16(q[j],a,L);trait16(c,q[j],e,'#94b288',3)
                for m,u in enumerate((.42,.86)):
                    for d in (-1,1):feuille(c,rayon16(q[j],a,L*u),a+d*50,L*.56,L*.2,'ovale',*(KC if (n+m)%2 else GLAUQUE)[int(d>0)],veins=4,crn=.16,k=7)
                vrille(c,e,a,24,s)
                for d in (-1,1):feuille(c,q[j],di(q,j)+d*86,20,9,'ovale',*KC[0],veins=1,crn=.2,k=4)
                N.append((q[j],-s,1-n*.06 if not i else .84))
            feuille(c,q[39],-90,38,13,'ovale',*KC[1],veins=3,crn=.16,k=6)
    def f(c):
        for p,s,k in N:
            for dx,dy,d in ((17,-8,58),(24,-27,38),(8,-26,14)):
                z=p+V(s*dx,dy)*k;petale(c,z,90+s*d*.6-s*90,14*k,5*k,'#8a9a6c','#c4cc98','ovale');pois(c,*z,21*k,-90+s*d,('#4a1a44','#8a3a72'),('#2e0f34','#5a2352'),'#c8709c')
    return t,f

@carte('erodium-ciconium','colline','crepuscule')
def ciconium26():
    F=((180,164),(96,232),(266,222));Q=[]
    def t(c):
        for n,a in enumerate((-168,-12,-140,-40)):rameau26(c,B0,a,112,5,40,KB[n%2],6,50,'spatule')
        Q.extend(pieds(c,F,w=6,col='#b08a78'))
        for i,q in enumerate(Q):
            poils(c,q,26,5)
            for n,j in enumerate((8,17,26) if not i else (18,)):
                for s in (-1,1):rameau26(c,q[j],di(q,j)+s*60,68-n*13 if not i else 52,4,28-n*3,KA[n%2],5,48,'spatule')
    def f(c):
        def bec(o,a,L,k):
            e=rayon16(o,a,L*.28);trait16(c,o,e,'#b08a78',2.6)
            for d in (-34,34,-12,12):petale(c,e-V(0,0),a+d,17*k,4.4*k,'#7f9f5e','#bcd08e','lance')
            for d in (-16,16,0):petale(c,e,a+d,17*k,5*k,'#a8744a','#d8ac70','ovale')
            z=rayon16(e,a,8*k);tige(c,(z,rayon16(z,a,L*.5),rayon16(z,a,L)),8*k,1.6,'#c89a5c');trait16(c,z,rayon16(z,a,L*.9),'#f4e0ac',1.4)
        for i,(x,y) in enumerate(F):
            k=1.1 if not i else .9;o=V(x,y+22*k)
            for s,L in ((-1,96),(1,106)):bec(o,-90+s*(62 if not i else 68),L*k*.84,k)
            p=V(x,y-10*k);trait16(c,o,p,'#b08a78',2.8)
            for d in range(5):petale(c,p,-54+72*d,17*k,4*k,'#8aa06a','#c4d49c','lance')
            fleur5(c,*p,31*k,.38,'#6a62c8','#a9a4f2',nerv='#5a2a86',co='#e6d8f6',cr=.15)
            for d in range(5):boule(c,*rayon16(p,72*d-54,7*k),2*k,'#c04a6a')
    return t,f

@carte('oenothera-x-fallax','ville','ete')
def fallax26():
    F=((180,180,1),(84,268,.78),(276,258,.78));Q=[]
    def t(c):
        for n,a in enumerate((-172,-8,-146,-34)):feuille(c,B0,a,116,20,'lance',*KB[n%2],veins=4)
        Q.extend(pieds(c,F,w=9,col='#b8a070'))
        for i,q in enumerate(Q):
            for n in range(26):p=q[3+n*35//26]+V((-1)**n*2,0);boule(c,*p,1.9,'#b8303e')
            alt(c,q,(5,10,15,20,25) if not i else (14,22),88 if not i else 62,13 if not i else 10,'lance',KA,ec=54,veins=3,crn=.06)
    def f(c):
        for (x,y,k),q in zip(F,Q):
            for s,a,L in ((-1,-142,66),(1,-38,66),(-1,-112,76),(1,-68,76),(0,-90,80)):
                p=rayon16((x,y+20*k),a,L*.62*k);tige(c,((x,y+26*k),(x+s*10*k,y),p),5*k,3.6*k,'#a8b070')
                petale(c,p,a,34*k,6.4*k,'#a8b068','#dcdc9c','ovale')
                for d in (-5,5):trait16(c,rayon16(p,a+d*2,5*k),rayon16(p,a+d*.7,30*k),'#c8404a',2)
            for s,u,r in ((-1,8,36),(1,2,38),(0,-34,40)):
                p=V(x+s*41*k,y+u*k)
                for h in range(4):petale(c,p,-90+90*h+45+s*14,r*.9*k,r*.13*k,'#d06a5a','#ecc08a','lance')
                for h in range(4):petale(c,p,-90+90*h+s*14,r*k,r*.56*k,'#eecb26','#fff27a','coeur' if 0 else 'petale')
                for h in range(8):e=rayon16(p,45*h,r*.42*k);trait16(c,p,e,'#fbf0a0',1.6);boule(c,*e,2.5*k,'#e09a24')
                for h in range(4):trait16(c,p,rayon16(p,45+90*h,r*.3*k),'#f2f8b8',3)
    return t,f

@carte('oxalis-fontana','ville','hiver')
def fontaines26():
    F=((180,166),(100,232),(262,224));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=5,col='#b58a78'))
        for s in (-1,1):Q.append(liane(c,((180,518),(180+s*50,490),(180+s*104,450),(180+s*132,370)),4.4,'#b58a78'))
        for i,q in enumerate(Q):
            poils(c,q,22,4)
            for n,j in enumerate((6,14,22,30) if not i else (15,24,33)):
                for s in ((-1,1) if not i else ((-1)**n,)):
                    a=di(q,j)+s*(64-n*3);p=rayon16(q[j],a,48-n*5 if not i else 36);trefle(c,p,a,27 if not i else 22,16 if not i else 13,(CLAIR if (n+i)%2 else KA)[int(s>0)],q[j],coeur=True,ec=118)
    def f(c):
        for i,(x,y) in enumerate(F):
            k=1.15 if not i else .95;o=V(x,y+14*k)
            for dx,dy,m in ((-30,-20,1),(32,-22,1),(0,-44,1),(-18,-50,0),(20,-54,0),(-44,6,0),(46,2,0)):
                p=o+V(dx,dy)*k;trait16(c,o,p,'#b5b878',2)
                if m:
                    for h in range(5):petale(c,p,-90+72*h+dx,17*k,6.6*k,'#eebb22','#ffee6c','petale')
                    boule(c,*p,3*k,'#a8c24a')
                else:
                    a=-90+dx*.25;petale(c,p,a,31*k,4.6*k,'#7fa856','#c4dc84','lance')
                    for d in (-40,40):petale(c,p,a+d,9*k,2.4*k,'#7fa856','#c4dc84','lance')
    return t,f

def fumee26(c,Q,F,K,w,col,js):
    Q.extend(pieds(c,F,w=4.4,col=col))
    for i,q in enumerate(Q):
        for n,j in enumerate(js if not i else js[2:]):rameau26(c,q[j],di(q,j)+(-1)**(n+i)*54,(88-n*9) if not i else 62-n*3,4,34-n*3 if not i else 25,K[n%2],w,42,'spatule' if w>3 else 'lance')
def tube26(c,p,a,L,ca,cb,t1,t2=None):
    """Fleur de fumeterre : tube bossu, pointe foncée."""
    petale(c,rayon16(p,a,-L*.22),a-8,L*.5,L*.2,ca,cb,'ovale')
    petale(c,p,a+4,L,L*.16,ca,cb,'ovale');petale(c,rayon16(p,a+10,L*.12),a+10,L*.82,L*.1,cb,'#fff6f6','ovale')
    boule(c,*rayon16(p,a+2,L*.95),L*.085,t1)
    if t2:boule(c,*rayon16(p,a+16,L*.84),L*.06,t2)
@carte('fumaria-bastardii','ville','hiver')
def bastard26():
    F=((180,122),(92,204),(270,194),(46,330),(314,322));Q=[]
    def t(c):fumee26(c,Q,F[:3],KA,4.4,'#a9b488',(4,10,16,22));Q.extend(pieds(c,F[3:],w=3.4,col='#a9b488'))
    def f(c):
        for i,q in enumerate(Q):
            k=1 if not i else .82 if i<3 else .7
            for n,j in enumerate(range(23,40)):
                s=(-1)**n;a=di(q,j)+s*(76-n*2.6);L=(42-n*1)*k;b=rayon16(q[j],a,8*k);trait16(c,q[j],b,'#a9b488',2);tube26(c,b,a,L,'#dc8fa0','#fbd6d4','#5a1434')
            petale(c,q[39],-90,18*k,4*k,'#dc8fa0','#fbd6d4','ovale')
    return t,f
@carte('fumaria-vaillantii','ville','aube')
def vaillant26():
    F=((180,150),(108,204),(254,196),(54,290),(308,282),(148,262),(216,268));Q=[]
    def t(c):fumee26(c,Q,F[:3],GLAUQUE,2.3,'#9fbcae',(3,8,13,18,23,28));Q.extend(pieds(c,F[3:],w=2.8,col='#9fbcae'))
    def f(c):
        for i,q in enumerate(Q):
            k=1 if i<3 else .85
            for n,j in enumerate((26,29,32)):s=(-1)**n;p=rayon16(q[j],di(q,j)+s*62,12*k);trait16(c,q[j],p,'#9fbcae',1.8);ell_(c,*p,4.8*k,4.8*k,'#8fb06a');boule(c,*(p-V(1.2,1.4)),1.8*k,'#e2f0b8')
            for n,j in enumerate((34,36,38,39,39)):s=(-1)**n;a=di(q,j)+(s*(64-n*10) if n<4 else 0);tube26(c,rayon16(q[j],a,5*k),a,25*k,'#e0b0cc','#fff0f4','#8a2050','#8a2050')
    return t,f

@carte('rumex-hydrolapathum','canal','ete')
def eau26():
    Q=[]
    def t(c):
        for x,a,L,R,k in ((60,-118,250,31,0),(300,-62,250,31,1),(112,-103,320,35,1),(250,-77,310,35,0)):
            b=(180+(x-180)*.25,522);feuille(c,b,a,L,R,'lance',*(KA if k else KC)[k],veins=11,cv=(.12 if a<-90 else -.12),lw=1.6);trait16(c,b,rayon16(b,a,L*.5),'#e4ecc0',4)
        q=tige(c,(B0,(182,330),(180,112)),10,4,'#b08068');Q.append(q)
        for j,s in ((17,-1),(20,1),(24,-1),(27,1),(31,-1),(33,1)):Q.append(branche26(c,q,j,s,138-j*2.6,4,'#b08068',36))
        for n,j in enumerate((6,11)):feuille(c,q[j],-90+(-1)**n*34,128-n*24,15,'lance',*KA[n],veins=6)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate(range(27 if not i else 10,40,3 if i else 2)):
                p=q[j]
                for d in range(6):
                    e=rayon16(p,d*60+n*23,9.5);petale(c,e+V(0,-4),90+(d-2.5)*12,11.5,5,*((('#8fae5c','#d0da8c') if (n+d)%3 else ('#b8705a','#e0a884'))),'goutte')
    return t,f

@carte('persicaria-mitis','canal','crepuscule')
def douce26():
    F=((180,210),(100,290),(262,276));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#a8a86e'))
        for i,q in enumerate(Q):
            for n,j in enumerate((5,12,19,26,33) if not i else (13,22,31)):
                petale(c,q[j]+V(0,7),di(q,j),24,5,'#d6b890','#f4e4c4','tronque')
                for h in (-9,0,9):trait16(c,rayon16(q[j]+V(0,7),di(q,j),22),rayon16(q[j]+V(0,7),di(q,j)+h,33),'#fff4dc',1.1)
                feuille(c,q[j],di(q,j)+(-1)**(n+i)*56,106-n*10 if not i else 78-n*8,12.5-n if not i else 9.5,'lance',*KA[n%2] if i%2 else CLAIR[n%2],veins=5)
    def f(c):
        for i,q in enumerate(Q):
            k=1 if not i else .82
            for j,s,L in ((38,-.25,112),(34,1,98),(30,-1,92)) if not i else ((38,-1 if i==1 else 1,104),(30,1 if i==1 else -1,76)):
                p=q[j];r=tige(c,(p,p+V(s*18*k,-L*.6*k),p+V(s*50*k,-L*k)),2.4,1.4,'#a8b070')
                for m,h in enumerate(range(9,40,3)):
                    z=r[h]+V((-1)**m*3.4,0);a=di(r,h)+(-1)**m*34
                    for d in (-26,26,0):petale(c,z,a+d,12.5*k,4*k,'#e090a8','#fff0f0','ovale')
                    ell_(c,*z,2.8*k,2.8*k,'#a8bf78')
    return t,f

def gaillet26(c,Q,F,col,nb,L,R,kind,K,js,ext):
    """Tiges grêles carrées à couronnes de feuilles, puis rameaux fleuris ; renvoie les bouts."""
    B=[];Q.extend(pieds(c,F,w=3.6,col=col,k=.6))
    for i,q in enumerate(Q):
        for n,j in enumerate(js):
            l=L*(1-.07*n)*(1 if i<3 else .85)
            for m in range(nb):a=di(q,j)+90+(m-(nb-1)/2)*360/nb+(0 if nb>4 else 45);feuille(c,q[j],a,l,R,kind,*K[m%2],veins=1 if R>4 else 0)
            if n>=2:
                for s in (-1,1):r=branche26(c,q,j,s,ext*(1-.16*n),2.2,col,42);B.append(r[39])
        B.append(q[39])
    return B
@carte('galium-debile','canal','hiver')
def debile26():
    F=((180,130),(104,190),(258,180),(48,300),(314,292));Q=[];B=[]
    def t(c):B.extend(gaillet26(c,Q,F,'#a8a888',6,34,2.5,'epee',KB,(6,14,22,30),76))
    def f(c):
        for n,p in enumerate(B):
            for dx,dy in ((-11,0),(11,-1),(0,-12)):
                z=p+V(dx,dy);trait16(c,p+V(0,8),z,'#a8b890',1.4)
                for h in range(4):petale(c,z,45+90*h+n*7,8.6,3.2,'#f0c4d0','#fffafa','petale')
                boule(c,*z,1.7,'#d08a9a')
    return t,f
@carte('galium-palustre','canal','ete')
def palustre26():
    F=((180,126),(92,202),(270,192),(40,318),(322,310));Q=[];B=[]
    def t(c):B.extend(gaillet26(c,Q,F,'#96b47c',4,35,7.4,'spatule',KA,(6,15,24,32),92))
    def f(c):
        for n,p in enumerate(B):
            for dx,dy in ((-18,3),(18,2),(-9,-13),(10,-14),(0,-1)):
                z=p+V(dx,dy);trait16(c,p+V(0,12),z,'#a6c48a',1.6)
                for h in range(4):petale(c,z,45+90*h+n*9,11,4,'#e6ecf6','#ffffff','petale')
                for h in range(4):boule(c,*rayon16(z,90*h+n*9,5),1.4,'#7a5a3a')
    return t,f

@carte('linaria-arvensis','colline','crepuscule')
def champs26():
    F=((180,160),(108,226),(254,216),(56,324),(306,314));Q=[]
    def t(c):
        for s in (-1,1):
            for n in range(3):feuille(c,(180+s*6,518),-90+s*(48+n*17),84-n*6,4.4,'lance',*GLAUQUE[n%2],veins=0)
        Q.extend(pieds(c,F,w=4.4,col='#9ab4a8',k=.55))
        for i,q in enumerate(Q):
            for n,j in enumerate(range(4,27,4)):
                for s in (-1,1) if n<4 else ((-1)**n,):feuille(c,q[j],di(q,j)+s*(46-n*3),56-n*5 if not i else 42-n*3,3.4,'lance',*GLAUQUE[(n+(s>0))%2],veins=0)
    def f(c):
        for i,(x,y) in enumerate(F):
            k=1.3 if not i else 1.05 if i<3 else .88;q=Q[i]
            for n,j in enumerate((29,33)):s=(-1)**n;z=q[j]+V(s*9*k,-3);trait16(c,q[j],z,'#9ab4a8',2);ell_(c,*z,6.5*k,6.5*k,'#9aae74');[petale(c,z+V(0,5),-90+d,13*k,2.8*k,'#6a7a78','#a8b8a8','lance') for d in (-30,0,30)]
            for d in range(9):petale(c,(x,y-4*k),-90+(d-4)*19,(27-abs(d-4)*1.6)*k,3.6*k,'#5d6a86','#98a4bc','spatule')
            for dx,dy,s in ((-20,4,-1),(20,2,1),(0,-18,1)):
                p=V(x+dx*k,y+dy*k);c.line(s3(bez(p,p+V(s*3,20)*k,p+V(s*12,26)*k,T)),'#b9b2ee',3.2*k)
                for d in (-24,24):petale(c,p,-90+d,19*k,5.6*k,'#5a50c0','#9a90f0','petale')
                for d in (-48,48,0):petale(c,p,90+d,14*k,6.4*k,'#6e64d0','#b4acf8','petale')
                ell_(c,p[0],p[1]+3*k,5*k,3.6*k,'#f6f2ff')
    return t,f

@carte('chaenorrhinum-minus','ville','aube')
def petitelin26():
    F=((180,120),(100,190),(264,182),(44,292),(318,284));Q=[];N=[]
    def t(c):
        Q.extend(pieds(c,F,w=5,col='#b0a080',k=.5))
        for i,q in enumerate(Q):
            poils(c,q,36,5,'#f8f8e0')
            for n,j in enumerate(range(5,39,5)):
                s=(-1)**(n+i);feuille(c,q[j],di(q,j)+s*50,64-n*5 if not i else 46-n*3,6.4-n*.4,'spatule',*KB[n%2],veins=1)
                if n<2:feuille(c,q[j],di(q,j)-s*50,58 if not i else 42,6,'spatule',*KA[n%2],veins=1)
                if n>1:N.append((q[j],di(q,j)-s*44,s,n,1 if not i else .86))
    def f(c):
        for p,a,s,n,k in N:
            e=rayon16(p,a,26*k);trait16(c,p,e,'#b0a080',2)
            if n==2:
                ell_(c,*e,7*k,8*k,'#b8a468');[petale(c,e+V(0,7*k),-90+d,19*k,2.8*k,'#7f9a5c','#bcd090','spatule') for d in (-36,-12,12,36)];continue
            for d in (-34,0,34):petale(c,e,a+d,13*k,2.8*k,'#7f9a5c','#bcd090','spatule')
            z=rayon16(e,a,9*k);petale(c,e,a+180-s*30,10*k,2.8*k,'#d8b8e0','#f4e4f6','lance')
            for d in (-20,20):petale(c,z,-90+d,13*k,4.2*k,'#9a62b8','#d6a8e8','petale')
            for d in (-42,0,42):petale(c,z,90+d,12*k,5*k,'#d2b4e6','#fbf2ff','petale')
            ell_(c,*z,3.6*k,2.8*k,'#f4d868')
    return t,f

@carte('scrophularia-peregrina','mur','crepuscule')
def peleri26():
    F=((180,122),(90,222),(272,212));Q=[];N=[]
    def t(c):
        Q.extend(pieds(c,F,w=8,col='#a0686a'))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,15,24,32) if not i else (16,25,33)):
                for s in (-1,1):
                    L=(88-n*15) if not i else 60-n*11;p=rayon16(q[j],di(q,j)+s*56,18-n*2);feuille(c,p,di(q,j)+s*(74-n*3),L,L*.36,'ovale',*CLAIR[(n+(s>0))%2] if i else KA[(n+(s>0))%2],veins=4,crn=.15,k=8,pet=q[j],pc='#a0686a')
                    if n:N.append((q[j],s,n,1 if not i else .85))
            feuille(c,q[39],-90,28,9,'ovale',*CLAIR[0],veins=2,crn=.12,k=5)
    def f(c):
        for p,s,n,k in N:
            o=p+V(s*20,-30)*k;tige(c,(p,p+V(s*8,-20)*k,o),2.6,2,'#a8a070')
            for dx,dy,m in ((-13,-8,0),(13,-7,1),(1,-20,1)):
                z=o+V(dx,dy)*k;trait16(c,o,z,'#a8a070',1.8)
                if not m:ell_(c,*z,6*k,6.6*k,'#9ab05c');trait16(c,z,z-V(0,11*k),'#9ab05c',1.8);continue
                for d in (-72,-36,0,36,72):petale(c,z,90+d,10*k,3.4*k,'#7fa452','#bcd484','ovale')
                ell_(c,*z,8*k,7.4*k,'#7a1a34')
                for d in (-26,26):petale(c,z,-90+d,12.5*k,5*k,'#8a1f3a','#c84a5e','petale')
                ell_(c,z[0],z[1]+1.5*k,4.6*k,3.6*k,'#3c0c1e')
                for d in (-2.6,2.6):boule(c,z[0]+d*k,z[1]+5*k,1.8*k,'#f8dc6a')
    return t,f

def veron26(c,p,r,hauts,bas,nv,o=0):
    """Fleur de véronique : quatre pétales, celui du bas plus étroit."""
    for a,w,l in ((-90,.56,1),(0,.46,.95),(180,.46,.95),(90,.33,.82)):
        petale(c,p,a+o,r*l,r*w,*(bas if a==90 else hauts),'petale')
        if nv and a!=90:
            for d in (-20,-7,7,20):trait16(c,rayon16(p,a+o+d,r*.28),rayon16(p,a+o+d,r*.74),nv,1.1)
    boule(c,*p,r*.15,'#dfe88a')
    for d in (-1,1):e=rayon16(p,o-90+d*72,r*.52);trait16(c,p,e,'#ffffff',1.6);boule(c,*e,r*.09,'#6a5ab0')
@carte('veronica-serpyllifolia','ville','hiver')
def serpolet26():
    F=((180,130),(104,196),(258,188),(50,300),(312,292));Q=[]
    def t(c):
        q=liane(c,((20,512),(120,500),(240,518),(340,504)),5,'#a8a07c');[feuille(c,q[j],-90+s*50,24,10,'ovale',*KA[int(s>0)],veins=1) for j in (3,10,30,37) for s in (-1,1)]
        Q.extend(pieds(c,F,w=4.6,col='#9fb67e',k=.55))
        for i,q in enumerate(Q):
            for n,j in enumerate((4,9,14,19)):
                for s in (-1,1):L=(40-n*4)*(1 if not i else .84);feuille(c,q[j],di(q,j)+s*(68-n*4),L,L*.37,'ovale',*LUIS[(n+(s>0))%2] if i%2 else KA[(n+(s>0))%2],veins=2)
    def f(c):
        for i,q in enumerate(Q):
            k=1 if not i else .84
            for n,j in enumerate(range(23,40,3)):
                s=(-1)**n;feuille(c,q[j],di(q,j)+s*40,26*k,5*k,'spatule',*KB[n%2],veins=0);e=rayon16(q[j],di(q,j)-s*(56-n*5),17*k if n<5 else 6)
                trait16(c,q[j],e,'#9fb67e',1.8)
                if n==0:
                    for d in (-5,5):ell_(c,e[0]+d*k,e[1],5.6*k,6.4*k,'#93ad62')
                elif n==5:petale(c,e+V(0,6),-90,18*k,5*k,'#8a90dc','#d4dafa','ovale')
                else:veron26(c,e,(17.5-n*.8)*k,('#cfd6f6','#ffffff'),('#e6eafc','#ffffff'),'#5a50c0',s*8)
    return t,f
@carte('veronica-agrestis','ville','aube')
def agreste26():
    P=[((180,512),(110,500),(60,450),(30,360)),((180,512),(250,500),(300,450),(330,352)),((180,512),(140,430),(96,340),(88,226)),((180,512),(220,430),(262,340),(276,216)),((180,512),(176,400),(190,280),(180,150))];Q=[];N=[]
    def t(c):
        for p in P:Q.append(liane(c,p,4.6,'#b0907a'))
        for i,q in enumerate(Q):
            poils(c,q,30,5)
            for n,j in enumerate(range(6,40,6)):
                for s in (-1,1):feuille(c,q[j],di(q,j)+s*68,36-n*1.6,14-n*.6,'ovale',*CLAIR[(n+(s>0))%2] if i%2 else KB[(n+(s>0))%2],crn=.17,k=5,veins=3)
                if n:N.append((q[j],(-1)**(n+i),n))
    def f(c):
        for p,s,n in N:
            e=p+V(s*12,-19)
            if n==1:
                e=p+V(s*17,12);tige(c,(p,p+V(s*16,-2),e),2,1.6,'#b0b880')
                for d in range(4):petale(c,e-V(0,2),45+90*d,13,4,'#7fa452','#b8d48a','ovale')
                for d in (-4.5,4.5):ell_(c,e[0]+d,e[1],6,6.6,'#a8bc70')
                continue
            tige(c,(p,p+V(s*8,-6),e),2,1.6,'#b0b880');veron26(c,e,15.5,('#b4c8f4','#eef4ff'),('#f2f4fa','#ffffff'),'#6a86d8',s*10)
    return t,f

@carte('parietaria-officinalis','canal','aube')
def parioff26():
    F=((180,120),(92,186),(270,176));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=7,col='#b88a78',k=.75))
        for i,q in enumerate(Q):
            poils(c,q,24,4)
            for n,j in enumerate((6,11,16,21,26,31,36) if not i else (12,18,24,30,36)):s=(-1)**(n+i);L=(112-n*10) if not i else 76-n*7;p=rayon16(q[j],di(q,j)+s*50,16);feuille(c,p,di(q,j)+s*(62-n*2),L,L*.26,'ovale',*(LUIS if n%2 else KA)[i%2],veins=3,pet=q[j],pc='#b88a78')
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((11,16,21,26,31,36) if not i else (18,24,30,36)):
                for s in (-1,1):
                    p=q[j]+V(s*9,-3);noeud15(c,p,11-n*.6,9,('#b6c878','#dfe8a8','#c08a70'))
                    for a in (-120,-60,-90+s*70):e=rayon16(p,a,13);trait16(c,p,e,'#fbfae0',1);boule(c,*e,1.8,'#fffdf0')
    return t,f

def oro26(amb_f,F,larg,pas,k0,tube,lev,nerv,stig,bract,tig):
    """Orobanche : tige sans feuilles vertes, écailles, fleurs en gueule."""
    Q=[]
    def t(c):
        for x,y in F:
            q=tige(c,((180+(x-180)*.35,524),(180+(x-180)*.8,400),(x,y)),larg if x==180 else larg*.8,larg*.62,tig);Q.append(q);poils(c,q,28,5,'#fbeee0')
            for n,j in enumerate(range(3,16,3)):petale(c,q[j],di(q,j)+(-1)**n*24,36,7.5,*bract,'lance')
    def f(c):
        for i,q in enumerate(Q):
            k1=k0*(1 if not i else .8)
            for n,j in enumerate(range(15,39,pas)):
                for s in ((-1)**n,) if pas>2 else (-1,1):
                    k=k1*(1.06-.012*(j-15));p=q[j+(0 if pas>2 else (s>0))];a=di(q,j)+s*36
                    petale(c,p,a-s*14,36*k,6*k,*bract,'lance');e=p+V(s*27,-27)*k;m=p+V(s*6,-22)*k
                    tige(c,(p,m,e),9*k,17*k,tube[0]);tige(c,(p+V(s*2,0),m+V(s*1,-4)*k,e-V(0,4)*k),5*k,9*k,tube[1])
                    if nerv:
                        for d in (-5,-1,3):tige(c,(p,m+V(0,d)*k,e+V(0,d*1.2)*k),1.3,1.1,nerv)
                    for d in (-26,10):petale(c,e,-90+s*(50+d),13*k,7*k,*lev,'petale')
                    for d in (-36,0,36):petale(c,e,90-s*44+d,15*k,6*k,*lev,'petale')
                    for d in (-1.7,1.7):ell_(c,e[0]+d*k,e[1]-3*k,2.3*k,3.1*k,stig)
            petale(c,q[39]+V(0,8),-90,30*k1,9*k1,*bract,'ovale')
            for s in (-1,1):petale(c,q[39]+V(0,10),-90+s*34,24*k1,7*k1,*bract,'ovale')
    return t,f
@carte('orobanche-caryophyllacea','colline','crepuscule')
def girofle26():return oro26(0,((180,140),(82,258),(280,246)),13,4,1.5,('#d8a090','#f6d6c4'),('#e0a898','#fff0e2'),None,'#7a2a4a',('#a06258','#d89a84'),'#c48a78')
@carte('orobanche-artemisiae-campestris','colline','ete')
def armoise26():return oro26(0,((180,118),(94,214),(268,204)),11,2,.92,('#efe0cc','#fffaf0'),('#efe2d2','#fffdf6'),'#8a62b0','#7a3a5a',('#8a5f58','#c89a84'),'#b88474')

@carte('spirodela-polyrrhiza','canal','ete')
def grande26():
    F=((180,150,1.2),(78,236,.95),(276,228,1),(184,304,1.3),(72,388,.85),(286,396,.95),(168,444,.8))
    def r(c):
        for x,y,k in F:
            for m in range(8):
                d=(m-3.5)*6.4*k;tige(c,((x+d*.5,y+6),(x+d-9+m%3*7,y+50*k),(x+d+(-1)**m*10*k,y+(74+m*7%22)*k)),2,.9,'#d8b49c' if m%2 else '#f0e0c0')
    def v(c):
        for i,(x,y,k) in enumerate(F):
            p=V(x,y)
            for n,(a,L) in enumerate(((i*41-60,62),(i*41+72,52),(i*41+186,42))):
                L*=k;feuille(c,rayon16(p,a+180,2)+V(1.5,6*k),a,L,L*.47,'petale','#8a2a4e','#b04a66','#b04a66',veins=0)
                feuille(c,p,a,L,L*.46,'petale','#4f9a48','#8ccb58','#d8f4a4',veins=0)
                for d in (-30,-15,0,15,30):trait16(c,rayon16(p,a+d*.5,L*.12),rayon16(p,a+d,L*(.84-abs(d)*.006)),'#c8ec90',1.5)
            boule(c,x,y,4.2*k,'#b03a5a')
    return r,v

@carte('asparagus-densiflorus','ville','nuit')
def asperge26():
    P=[((180,516),(120,360),(70,300),(30,380)),((180,516),(240,360),(290,300),(332,372)),((180,516),(140,300),(100,180),(50,216)),((180,516),(220,300),(260,172),(312,206)),((180,516),(176,380),(184,240),(180,112))];Q=[]
    def t(c):
        for p in P:Q.append(liane(c,p,5,'#9aac78',2.6))
        for i,q in enumerate(Q):
            for n,j in enumerate(range(7,40,2)):
                for s in (-1,1):
                    for m,d in enumerate((38,62,86)):feuille(c,q[j],di(q,j)+s*d,(30-abs(n-7)*.9)*(1-.08*m),2.9,'lance',*CLAIR[(n+m)%2] if (i+n)%3 else KA[m%2],veins=0)
            petale(c,q[39],di(q,38),22,3,*CLAIR[0][:2],'lance')
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((15,22,29,35)):
                s=(-1)**(n+i);p=q[j]+V(s*15,9)
                if (n+i)%3==2:etoile26(c,p,10,6,'#f2e8ec','#ffffff',w=.24,kind='ovale');[boule(c,*rayon16(p,60*h,5.5),1.5,'#f0a040') for h in range(6)]
                else:co='#d22a34' if (n+i)%3 else '#8fb04c';boule(c,*p,9.4,co);ell_(c,p[0]-2.4,p[1]-2.8,4,3.6,mix(co,'#ffffff',.35));boule(c,p[0]-3,p[1]-3.6,1.5,'#ffffff')
    return t,f

@carte('myriophyllum-verticillatum','canal','aube')
def volant26():
    F=((180,120),(86,232),(276,222));Q=[]
    def peigne(c,p,a,L,K,n=7,w=2.6):
        e=rayon16(p,a,L);trait16(c,p,e,K[0],w+.5)
        for i in range(n):z=rayon16(p,a,L*(.18+.78*i/n));l=L*.36*(1-.6*i/n);[trait16(c,z,rayon16(z,a+s*42,l),K[1],w) for s in (-1,1)]
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#a9a27a',k=.7))
        for i,q in enumerate(Q):
            for n,j in enumerate(range(3,24,4)):
                L=(66-n*4)*(1 if not i else .74)
                for a in (-172,-8,-132,-48,-90-(-1)**n*12):peigne(c,q[j],a,L,KA[n%2] if a%8 else KC[n%2])
        for y in (292,304):c.line(s3([(x,y+4*math.sin(x/17)) for x in range(22,340,6)]),'#dff4f4',2)
    def f(c):
        for i,q in enumerate(Q):
            k=1 if not i else .8
            for n,j in enumerate(range(25,40,2)):
                for a in (-160,-20,-125,-55):peigne(c,q[j],a,(30-n*2.2)*k,CLAIR[n%2],5,2.4)
                for s in (-1,0,1):z=q[j]+V(s*7*k,-2);ell_(c,*z,3.6*k,4.4*k,'#e6c860' if n>3 else '#c88a6a');boule(c,z[0]-1,z[1]-1.4,1.3,'#fff6cc')
    return t,f

if __name__=='__main__':
    from multiprocessing import Pool
    cv2.setNumThreads(1)
    with Pool() as pool:pool.map(rendre,sys.argv[1:] or list(RECETTES),chunksize=1)
