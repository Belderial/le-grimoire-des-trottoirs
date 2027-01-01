"""Lot 22. Dessins des cartes, sur le modele d'atelier/modele_dessin.py."""
import plantes21
from plantes21 import *

RECETTES=plantes21.RECETTES
RECETTES.clear()

LUIS=(('#2f7350','#4b976a','#cdeec0'),('#27654a','#408860','#bde2b4'))      # feuilles coriaces et luisantes
CLAIR=(('#6fae55','#a3d680','#f2fcd4'),('#5f9e4a','#92c870','#e6f6c4'))
OLIVE=(('#6f8f6a','#9dbb90','#f0f4da'),('#607f5e','#8caa80','#e2eaca'))
BOIS='#8a6a5a'
def rame22(c,F,w=7,col=BOIS,b=B0,k=.5,fin=.4):
    """Rameaux d'arbuste, partis du pied."""
    return [tige(c,(b,(b[0]+(x-b[0])*k,(y+b[1])/2+14),(x,y)),w,w*fin,col) for x,y,*_ in F]
def fronde22(c,b,a,L,n,r,K,cv=0,bas=.3,plein=.3,ec=74,fin=.16,dents=0,double=True,ratio=.3,kind='lance'):
    """Fronde de fougère. bas : part nue du pied ; plein : hauteur des plus longues pennes ; double : pennes redécoupées."""
    P=np.array([rep(b,a,L,cv,u,0) for u in np.linspace(0,L,40)]);c.fill(s3(taper(P,4.6,1.4)),'#8f8a55')
    for i in range(n):
        t=bas+(.97-bas)*i/(n-1);q=rep(b,a,L,cv,t*L,0);u=(t-bas)/(.97-bas)
        l=r*((.55+.45*u/plein) if u<plein else 1-(1-fin)*((u-plein)/(1-plein))**1.25);d=a+math.degrees(cv*t)
        for s in (-1,1):
            z=d+s*ec
            if not double:feuille(c,q,z,l,l*ratio,kind,*K[i%2],veins=1,cv=-s*.18,crn=dents,k=7);continue
            m=max(3,int(l/6.5));c.line(s3([q,rayon16(q,z,l*.96)]),K[i%2][1],1.8)
            for j in range(m):
                p=rayon16(q,z,l*(.1+.84*j/m));g=l*.27*(1-.62*j/m)+1.6
                for v in (-1,1):petale(c,p,z+v*62,g,g*.36,K[i%2][0] if v<0 else K[i%2][1],K[i%2][1],'petale')
            petale(c,rayon16(q,z,l*.86),z,l*.18,l*.05,*K[i%2][:2],'petale')
    petale(c,rep(b,a,L,cv,L*.95,0),a+math.degrees(cv),L*.07,3,*K[0][:2],'petale')
def etoile4(c,x,y,r,ca,cb,o=45):
    for i in range(4):petale(c,(x,y),o+90*i,r,r*.34,ca,cb,'petale')
    boule(c,x,y,r*.16,'#f3dc86')
def thyrse22(c,x,y,a,L,R,n,f,ax='#a9a06a'):
    """Grappe conique : f(c,x,y,i) dessine chaque fleur."""
    c.line(s3([(x,y),rayon16((x,y),a,L)]),ax,3)
    N=[(t,g) for i in range(n) for t,g in [((i+.5)/n,(i*.618%1)*2-1)]]
    for i,(t,g) in enumerate(N):
        p=rep((x,y),a,L,0,L*(.04+.94*t),g*R*(1-.86*t**1.3)*min(1,.5+t*4));f(c,*p,i)

@carte('syringa-vulgaris','colline','crepuscule')
def lilas22():
    F=((180,262),(88,316),(276,306));Q=[]
    def t(c):
        Q.extend(rame22(c,F,9))
        for i,q in enumerate(Q):paires(c,q,(13,21,29,36) if not i else (18,27,35),78 if not i else 60,33 if not i else 26,'coeur',KA,ec=70,dl=.1,veins=3)
    def f(c):
        for (x,y),k,a in zip(F,(1.2,.86,.9),(-90,-102,-78)):thyrse22(c,x,y+6,a,140*k,42*k,46,lambda c,u,v,i:etoile4(c,u,v,11.5*k,*(('#8f6cc4','#c3a6ee') if i%3 else ('#a982d2','#dcc6f8')),45+i*13))
    return t,f

@carte('laurus-nobilis','ville','aube')
def lauriersauce22():
    F=((180,120),(92,206),(270,196),(60,320),(304,312));Q=[]
    def t(c):
        Q.extend(rame22(c,F,8))
        for i,q in enumerate(Q):alt(c,q,(8,13,18,23,28,33,37) if not i else (16,22,28,34,38),84 if not i else 64,18.5 if not i else 14,'lance',LUIS,ec=50,dl=.04,veins=4)
        for (x,y),l in zip(F,(70,54,54,46,46)):feuille(c,(x,y+4),-90+(x-180)*.16,l,l*.22,'lance',*LUIS[0],veins=3)
    def f(c):
        for i,q in enumerate(Q):
            for j in (21,27,33) if not i else (25,32):
                for d in (-1,1):
                    p=rayon16(q[j],di(q,j)+d*58,17);trait16(c,q[j],p,'#a9b56c',1.8)
                    for k in range(4):petale(c,p,k*90+20,8.5,3.6,'#eed989','#fff6c2','petale')
                    boule(c,*p,3.1,'#e2b53e')
        for x,y in ((150,300),(214,338),(128,352)):boule(c,x,y,8.5,'#2d2740','#8f86b8')
    return t,f

@carte('prunus-laurocerasus','ville','nuit')
def lauriercerise22():
    F=((180,176),(84,262),(278,252));Q=[]
    def t(c):
        Q.extend(rame22(c,F,9,'#7f8f58'))
        for i,q in enumerate(Q):alt(c,q,(8,14,20,26,32) if not i else (15,23,31),112 if not i else 84,28 if not i else 22,'ovale',LUIS,ec=56,dl=.05,veins=5,crn=.035,k=12)
        for (x,y),l in zip(F,(84,62,62)):feuille(c,(x,y+4),-90+(x-180)*.22,l,l*.25,'ovale',*LUIS[1],veins=4)
    def f(c):
        for x,y,a,k in ((168,262,-112,1),(194,246,-66,1),(104,330,-128,.8),(254,322,-50,.8),(180,190,-90,.95)):
            p=V(x,y);c.line(s3([p,rayon16(p,a,116*k)]),'#a8c27c',2.8)
            for j in range(42):
                e=rayon16(rayon16(p,a,(22+j*2.25)*k),a+90,((j*.618%1)*2-1)*12.5*(1-.55*(j/42)**2)*k)
                fleur5(c,*e,7*k,.44,'#e9e0cc','#fffef4',o=j*31,co='#f0cf62',cr=.3)
        for x,y,n in ((116,404,0),(244,400,1)):
            for j in range(5):boule(c,x+(j%3-1)*13,y+(j//3)*15+(j%2)*5,8.6,'#8f2840' if (j+n)%2 else '#2b1e38','#e59aa8')
    return t,f

@carte('rhamnus-alaternus','colline','braise')
def alaterne22():
    F=((180,120),(96,196),(266,188),(62,316),(300,308));Q=[]
    def t(c):
        Q.extend(rame22(c,F,8,'#9a5a4a'))
        for i,q in enumerate(Q):alt(c,q,range(7,39,4) if not i else range(15,39,5),58 if not i else 48,20 if not i else 17,'ovale',LUIS,ec=54,dl=.02,crn=.07,k=9,veins=3)
        for (x,y),l in zip(F,(46,38,38,34,34)):feuille(c,(x,y+3),-90+(x-180)*.2,l,l*.33,'ovale',*LUIS[1],crn=.07,k=8,veins=3)
    def f(c):
        for i,q in enumerate(Q):
            for j in range(11,37,8) if not i else range(20,38,8):
                for n in range(5):
                    a=di(q,j)+(-1)**n*(34+n*16);p=rayon16(q[j],a,15+n*1.6);trait16(c,q[j],p,'#c9a06a',1.5);boule(c,*p,6.4,('#c8303a','#e2554a','#3a1c30')[(n+j)%3],'#ffd0c0')
    return t,f

@carte('delosperma-cooperi','mur','ete')
def cooper22():
    G=((180,250,46),(98,306,38),(266,296,40),(56,398,31),(308,392,32),(180,372,36),(122,436,26),(240,440,27))
    MAG=((26,1,.062,'#c22fa0','#f064cf'),(22,.8,.062,'#d748b4','#ff8be0'),(15,.52,.07,'#ef7ad0','#ffc2f0'))
    def t(c):
        for x,y,r in G:tige(c,(B0,((180+x)/2,(y+522)/2+28),(x,y)),4.5,3,'#9fb878')
        for i in range(74):
            x=34+(i*79%293);y=520-(i*37%92)*math.cos((x-180)/132*1.1)
            for d in (-46,-12,26):feuille(c,(x,y),-90+d+(i%5-2)*6,34-i%7,4.6,'goutte',*(('#5f9f6a','#9ad08c','#effbd8') if i%2 else ('#4f8f62','#86bf82','#dff3cc')),veins=0)
        for x,y,r in G:
            for d in (-58,58):feuille(c,(x+(180-x)*.12,y+34),-90+d,32,4.4,'goutte','#5f9f6a','#9ad08c','#effbd8',veins=0)
    def f(c):
        for x,y,r in G:soleil(c,x,y,r,MAG,(.2,'#f6ecb4','#fffbe0'),'spatule')
    return t,f

@carte('araujia-sericifera','mur','nuit')
def araujia22():
    P=[((176,524),(70,430),(300,330),(176,110)),((180,470),(60,420),(30,300),(96,196)),((184,450),(310,410),(330,300),(268,196))];Q=[]
    def t(c):
        for x in (66,140,220,294):c.line(s3([(x,110),(x,500)]),'#5b6b78',2.2)
        for y in (170,290,410):c.line(s3([(42,y),(318,y)]),'#5b6b78',2.2)
        for p in P:Q.append(liane(c,p,5,'#a9bd84'))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,13,20,27,34) if not i else (12,21,30)):
                for d in (-1,1):feuille(c,rayon16(q[j],di(q,j)+d*70,9),di(q,j)+d*74,58 if not i else 50,26 if not i else 22,'fleche',*GLAUQUE[(n+(d>0))%2],veins=3,pet=q[j])
    def f(c):
        for x,y,r in ((176,128,25),(212,196,23),(92,206,22),(274,200,22),(130,268,23),(252,300,22)):
            fleur5(c,x,y,r,.4,'#f0dfe6','#ffffff',o=x,co='#e7b6c8',cr=.24,nerv='#dba8bd')
        for x,y,a in ((84,352,92),(262,392,86)):
            trait16(c,(x,y-16),(x,y),'#a9bd84',4);feuille(c,(x,y-4),a,106,31,'ovale','#7fa574','#b3d098','#eaf6cc',veins=0)
            for v in (-.5,.5):nerv(c,(x,y-4),a,106,31,0,'ovale','#d8eab4',V=(v,))
    return t,f

@carte('ligustrum-vulgare','colline','nuit')
def troene22():
    F=((180,210),(90,262),(272,254),(54,356),(310,350));Q=[]
    def t(c):
        Q.extend(rame22(c,F,7,'#8f8272'))
        for i,q in enumerate(Q):paires(c,q,(9,15,21,27,33) if not i else (16,23,30,36),60 if not i else 48,14.5 if not i else 12,'lance',KA,ec=56,dl=.05,veins=3)
    def f(c):
        for (x,y),k,a in zip(F[:3],(1.05,.8,.82),(-90,-100,-80)):thyrse22(c,x,y+5,a,94*k,27*k,28,lambda c,u,v,i:etoile4(c,u,v,8.6*k,'#e9e4d8','#fffef6',45+i*11),'#a8c07a')
        for x,y in ((54,350),(310,344)):
            for j in range(11):p=V(x+(j%3-1)*13*(1-.07*(j//3)),y-4-(j//3)*14-(j%2)*5);trait16(c,(x,y+4),p,'#a8c07a',1.5);boule(c,*p,7.4,'#221d33','#9a93c4')
    return t,f

@carte('polystichum-setiferum','mur','hiver')
def polystic22():
    def t(c):
        for a,L,v in ((-168,196,.34),(-12,196,-.34),(-146,250,.4),(-34,250,-.4)):fronde22(c,(180,520),a,L,17,46,KA,v,.1,.35,ec=78)
    def f(c):
        for a,L,v in ((-120,330,.3),(-60,330,-.3),(-90,392,.03)):fronde22(c,(180,522),a,L,24,58,CLAIR,v,.1,.36,ec=80)
        for d in range(9):petale(c,(168+d*3,520),-132+d*10,26,3.4,'#a8713c','#d8a262','lance')
    return t,f

@carte('adiantum-capillus-veneris','mur','aube')
def capillaire22():
    def f22(c,P,n,k):
        q=courbe(P);c.line(s3(q),'#3a2230',2.6)
        for i in range(n):
            j=int(9+29*i/n);s=(-1)**i;l=(46-26*i/n)*k;a=di(q,j)+s*58;e=rayon16(q[j],a,l);c.line(s3([q[j],e]),'#3a2230',1.5)
            for z,g in ((.45,-34),(.72,34),(1,0)):
                p=rayon16(q[j],a,l*z);eventail22(c,p,a+g*s+8,(19-7*i/n)*k,CLAIR[(i+int(z*10))%2])
        eventail22(c,q[39],di(q,38),15*k,CLAIR[0])
    def eventail22(c,p,a,r,K):
        t=np.linspace(-58,58,61);g=r*(1-.09*np.abs(np.sin(np.radians(t*4.6))));E=np.stack([p[0]+g*np.cos(np.radians(t+a)),p[1]+g*np.sin(np.radians(t+a))],1)
        c.fill(s3(np.vstack([[p],E])),K[0]);c.fill(s3(np.vstack([[p],E[30:]])),K[1])
        for d in (-38,-13,13,38):c.line(s3([rayon16(p,a+d,r*.2),rayon16(p,a+d,r*.84)]),K[2],1)
    def t(c):
        for P,n,k in ((((176,510),(120,470),(50,430),(36,490)),9,1),(((184,510),(240,470),(312,430),(324,492)),9,1),(((174,512),(130,400),(60,320),(38,352)),11,1.1),(((186,512),(230,400),(300,316),(322,350)),11,1.1)):f22(c,P,n,k)
    def f(c):
        for P,n,k in ((((176,514),(150,370),(104,216),(66,226)),13,1.25),(((184,514),(212,360),(262,206),(300,222)),13,1.25),(((180,516),(176,380),(172,220),(190,132)),14,1.35)):f22(c,P,n,k)
    return t,f

@carte('anthemis-arvensis','colline','aube')
def anthemis22():
    F=((180,146,44),(92,214,37),(270,202,38),(58,326,30),(304,320,30));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=4.6))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,12,18,24) if not i else (13,20,27)):[fils(c,q[j],di(q,j)+d*50,64 if not i else 46,KA[n%2][1],3.6,5,1,42) for d in (-1,1)]
    def f(c):
        for x,y,r in F:
            soleil(c,x,y,r,((14,1,.15,'#e9e6f2','#ffffff'),));ell_(c,x,y-r*.07,r*.34,r*.38,'#e0a52c');noeud15(c,(x,y-r*.1),r*.3,34,('#f2c23e','#ffe07a'))
    return t,f

@carte('tolpis-barbata','ville','crepuscule')
def tolpis22():
    F=((180,150,45),(86,222,37),(276,210,38),(58,338,29),(302,336,30))
    def t(c):
        rosette(c,(180,520),118,13,'lance',KD,(-174,-152,-130,-50,-28,-6),crn=.2,k=7,veins=3)
        for q in pieds(c,F,w=3.8):
            feuille(c,q[20],di(q,20)-34,42,4,'lance',*KD[0],veins=0)
    def f(c):
        for x,y,r in F:
            for d in range(13):petale(c,(x,y),d*27.7,r*1.16,1.8,'#7f9f5a','#b4cc84','lance')
            soleil(c,x,y,r,((15,1,.15,'#f0dc6a','#fff6b0'),(13,.72,.13,'#f5e280','#fffac8')));soleil(c,x,y,r*.42,((13,1,.2,'#6a1f3a','#9a3450'),));boule(c,x,y,r*.13,'#4a1430','#c86a80')
    return t,f

@carte('corylus-avellana','colline','hiver')
def noisetier22():
    F=((180,130),(88,210),(276,200));Q=[]
    def t(c):
        Q.extend(rame22(c,F,9))
        for i,q in enumerate(Q):
            for n,j in enumerate((9,16,23,30) if not i else (17,25,33)):
                a=di(q,j)+(-1)**n*66;p=rayon16(q[j],a,11);L=84 if not i else 66;feuille(c,p,a,L,L*.43,'coeur',*CLAIR[n%2],crn=.13,k=10,veins=5,pet=q[j])
        for (x,y),l in zip(F,(66,52,52)):feuille(c,(x,y+4),-90+(x-180)*.2,l,l*.4,'coeur',*CLAIR[0],crn=.13,k=9,veins=4)
    def f(c):
        for x,y,l in ((126,268,92),(142,262,76),(246,262,88),(232,268,70),(66,300,70),(300,292,72)):
            c.line(s3([(x,y-10),(x,y)]),BOIS,2.4);petale(c,(x,y-4),90+(x%5-2),l,7,'#d3a83c','#f0d47c','ovale')
            for j in range(int(l/6)):c.line(s3([(x-5,y+3+j*6),(x+5,y+5+j*6)]),'#b98a2c',1.2)
        for x,y in ((168,384),(208,368),(190,410)):
            for d in (-46,-22,22,46,0):petale(c,(x,y-16),90+d,36,9,'#7fae5c','#b8d98a','trident')
            ell_(c,x,y+6,14,16,'#a8713c');ell_(c,x-3,y+4,8,11,'#cf9a5c');petale(c,(x,y+17),90,10,4,'#a8713c','#cf9a5c','lance');c.line(s3([(x-10,y-4),(x+10,y-4)]),'#e8d0a0',2)
    return t,f

@carte('cyrtomium-falcatum','mur','ete')
def houx22():
    def t(c):
        for a,L,v in ((-162,196,.3),(-18,196,-.3)):fronde22(c,(180,520),a,L,7,54,LUIS,v,.2,.3,ec=62,double=False,ratio=.32,kind='ovale')
    def f(c):
        for a,L,v in ((-124,318,.3),(-56,318,-.3),(-91,388,.04)):
            fronde22(c,(180,522),a,L,11,76,LUIS,v,.2,.35,ec=60,fin=.42,double=False,ratio=.29,kind='ovale',dents=.05);feuille(c,rep((180,522),a,L,v,L*.96,0),a+math.degrees(v),34,11,'ovale',*LUIS[0],veins=2)
    return t,f

@carte('dryopteris-filix-mas','colline','nuit')
def fougeremale22():
    def t(c):
        for a,L,v in ((-160,214,.3),(-20,214,-.3),(-138,290,.36),(-42,290,-.36)):fronde22(c,(180,520),a,L,14,64,KA,v,.16,.42,ec=74)
    def f(c):
        for a,L,v in ((-112,372,.2),(-68,372,-.2)):fronde22(c,(180,522),a,L,18,78,KB,v,.16,.42,ec=76)
        for x,s in ((166,-1),(196,1)):
            tige(c,((180,522),(180+(x-180)*.5,470),(x,440)),8,6,'#a8713c');P=[V(x,440)+V(s*9*(1-t)*math.sin(t*9)+s*4,-9*(1-t)*math.cos(t*9)) for t in np.linspace(0,.94,40)];c.line(s3(P),'#9cc46c',6)
    return t,f

@carte('elaeagnus-x-ebbingei','canal','hiver')
def chalef22():
    F=((180,122),(90,204),(272,194),(58,326),(304,318));Q=[];ARG=('#b6bda8','#e4e6d2','#fffdf0')
    def t(c):
        Q.extend(rame22(c,F,8,'#b0814e'))
        for i,q in enumerate(Q):
            for n,j in enumerate((7,13,19,25,31,37) if not i else (15,22,29,36)):feuille(c,q[j],di(q,j)+(-1)**n*56,76 if not i else 60,23 if not i else 19,'ovale',*(ARG if n%3==1 else SAUGE[0] if n%2 else LUIS[0]),veins=4)
        for (x,y),l in zip(F,(56,44,44,40,40)):feuille(c,(x,y+3),-90+(x-180)*.2,l,l*.3,'ovale',*ARG,veins=3)
    def f(c):
        for i,q in enumerate(Q):
            for j in (16,23,30) if not i else (20,28):
                for d in (-1,1,0):
                    p=q[j]+V(d*5,4);z=rayon16(p,90-d*30,25);petale(c,p,90-d*30,27,5.2,'#d9ceb0','#fffbe8','ovale')
                    for a in (-62,-22,22,62):petale(c,z,90-d*30+a,11,4.2,'#e6dcc0','#fffdf0','lance')
    return t,f

@carte('euphorbia-segetalis','canal','braise')
def moissons22():
    F=((180,196,1.05),(108,286,.72),(254,276,.74));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#c0806a'))
        for i,q in enumerate(Q):
            for j in range(3,37,2):
                for d in (-1,1):feuille(c,q[j],di(q,j)+d*(48+(j%4)*3),46 if not i else 32,4.2,'lance',*GLAUQUE[j//2%2],veins=0)
    def f(c):
        def coupe(p,r):
            for d in (-1,1):feuille(c,p,-90+d*90,r,r*.62,'petale','#a5bf3e','#dbe878','#f6fbc0',veins=0)
            noeud15(c,p,r*.26,5,('#e0b83e','#fff09a'))
        for x,y,k in F:
            p=V(x,y)
            for a in (-158,-124,-90,-56,-22):
                e=rayon16(p,a,62*k);trait16(c,p,e,'#b5c46a',2.6)
                for d in (-34,34):
                    z=rayon16(e,a+d,27*k);trait16(c,e,z,'#b5c46a',2);coupe(z,14.5*k)
                coupe(e,16*k)
            coupe(p,15*k)
    return t,f

@carte('vicia-faba','colline','ete')
def feve22():
    F=((180,130),(104,230),(262,222));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=12,col='#8fb585'))
        for i,q in enumerate(Q):
            for n,j in enumerate((5,11,17,23,29,35) if not i else (16,24,32)):
                d=(-1)**n;a=di(q,j)+d*58;z=rayon16(q[j],a,62 if not i else 46);trait16(c,q[j],z,'#8fb585',3)
                for u,v in ((.4,-64),(.56,64),(.98,-34),(1,30)):feuille(c,q[j]+(z-q[j])*u,a+v,48 if not i else 36,16 if not i else 12,'ovale',*GLAUQUE[n%2],veins=3)
        for (x,y),l in zip(F,(40,32,32)):
            for d in (-34,0,34):feuille(c,(x,y+4),-90+d,l,l*.3,'ovale',*GLAUQUE[0],veins=2)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((13,20,27,33) if not i else (20,28)):
                for d in (-1,1):
                    p=q[j]+V(d*15,-6);r=23-n*1.6 if not i else 18
                    for v in (-16,16):petale(c,p,-90+d*26+v,r*1.12,r*.44,'#e6e0ea','#ffffff','petale')
                    for v in (-9,9):trait16(c,rayon16(p,-90+d*26+v,r*.3),rayon16(p,-90+d*26+v,r*.95),'#a98aa8',1.2)
                    petale(c,p,90-d*34,r*.72,r*.34,'#eee8f0','#ffffff','ovale');ell_(c,*rayon16(p,90-d*34,r*.38),r*.17,r*.2,'#2a2130')
        for x,y,a in ((118,416,-70),(246,412,-112)):feuille(c,(x,y+22),a,92,11,'ovale','#6fae5a','#a8d884','#f0fcd0',veins=0)
    return t,f

@carte('lathyrus-nissolia','colline','aube')
def nissole22():
    F=((180,150),(110,206),(252,196),(66,282),(298,276))
    def t(c):
        for q in pieds(c,F,w=3.6,k=.7):
            for n,j in enumerate((5,12,19,26,33)):feuille(c,q[j],di(q,j)+(-1)**n*15,116-n*8,4.2,'epee',*KV[n%2],veins=0,cv=(-1)**n*.16)
        for a,l in ((-132,180),(-114,220),(-66,220),(-48,180)):feuille(c,B0,a,l,4.4,'epee',*KV[0],veins=0,cv=-(a+90)*.008)
    def f(c):
        for n,(x,y) in enumerate(F):
            d=-1 if x<180 else 1;e=V(x+d*26,y-36);tige(c,((x,y),(x+d*4,y-32),e),2.2,1.5,'#8fb072');pois(c,*e,25 if n<3 else 21,-90+d*14,('#c42a62','#f26a94'),('#a81f58','#e2507e'),'#8a1848')
        for x,y,a in ((148,330,70),(226,322,112)):feuille(c,(x,y),a,54,5,'ovale','#a89a5a','#d4c884','#f6f0c0',veins=0)
    return t,f

@carte('erodium-malacoides','ville','crepuscule')
def erodium22():
    F=((180,172),(84,246),(276,236));Q=[]
    def t(c):
        for x,y,a,L in ((86,470,-164,62),(274,470,-16,62),(118,414,-132,70),(244,410,-48,70),(180,420,-90,76)):feuille(c,(x,y),a,L,L*.46,'coeur',*OLIVE[int(L)%2],crn=.13,k=8,veins=4,pet=B0)
        Q.extend(pieds(c,F,w=4.6,col='#a8836e'))
        for q in Q:
            poils(c,q,18,5)
            for d in (-1,1):feuille(c,q[24],di(q,24)+d*66,42,18,'coeur',*OLIVE[0],crn=.13,k=7,veins=3)
    def f(c):
        for i,(x,y) in enumerate(F):
            k=1 if not i else .82
            for dx,dy in ((-46,-20),(0,-46),(46,-18)):p=V(x+dx*k,y+dy*k);trait16(c,(x,y),p,'#a8836e',2.2);fleur5(c,*p,21*k,.36,'#a05ac4','#d9a0ee',o=-90,co='#f0dca0',cr=.18,nerv='#7a3aa0')
            for d in (-1,1):
                b=V(x+(180-x)*.1,y+66);p=b+V(d*34*k,-4);trait16(c,b,p,'#a8836e',2)
                bec(c,*p,-90+d*24,60*k)
    return t,f

@carte('stachys-annua','colline','crepuscule')
def annuelle22():
    F=((180,136),(96,212),(266,204),(60,326),(302,320));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=5))
        for i,q in enumerate(Q):paires(c,q,(6,12,18) if not i else (14,20),60 if not i else 44,15 if not i else 11,'ovale',KB,ec=58,crn=.11,k=8,veins=3)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((22,27,32,37) if not i else (26,31,36)):
                for d in (-1,1):feuille(c,q[j],di(q,j)+d*58,26-n*3,6,'lance',*KB[0],veins=0)
                for d in (-1,1):levres15(c,q[j]+V(d*3,-2),d,(23-n*1.5) if not i else 18,('#f0e6b4','#fffce2'),'#e0c05a')
                if n%2==0:levres15(c,q[j]+V(0,-4),-.15,17,('#f0e6b4','#fffce2'),'#e0c05a')
    return t,f

@carte('galeopsis-tetrahit','colline','braise')
def galeopsis22():
    F=((180,140),(94,240),(268,230));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=8,col='#b58a72'))
        for i,q in enumerate(Q):
            poils(c,q,26,8,'#f4e4c8',1.4)
            for j in (11,20,29,36) if not i else (20,30,37):ell_(c,*q[j],6.5,8.5,'#c49a80')
            paires(c,q,(11,20,29,36) if not i else (20,30,37),86 if not i else 58,27 if not i else 18,'ovale',KA,ec=70,crn=.11,k=9,veins=5,dl=.13)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((20,29,37) if not i else (30,38)):
                p=q[j]+V(0,-6);r=27-n*3 if not i else 20
                for a in range(-80,81,20):feuille(c,p,-90+a,r*.95,r*.13,'lance','#7f9f5a','#b9cf86','#f0f8cc',veins=0)
                for d in (-1,1):
                    levres15(c,p+V(d*5,-4),d,r,('#d890c0','#f8d2ea'),'#8f3a7a')
                levres15(c,p+V(0,-9),.12,r*.8,('#d890c0','#f8d2ea'),'#8f3a7a')
    return t,f

@carte('mentha-x-piperita','ville','ete')
def poivree22():
    F=((180,150),(96,222),(266,212),(58,324),(306,316));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#a0607a'))
        for i,q in enumerate(Q):paires(c,q,(6,12,18,24,29) if not i else (14,21,28),66 if not i else 48,19 if not i else 14,'ovale',KE,ec=62,crn=.1,k=9,veins=4)
    def f(c):
        for (x,y),q,k in zip(F,Q,(1.1,.85,.85,.72,.72)):
            for n in range(5):
                p=rep(q[31] if x!=180 else (x,y+46*k),di(q,37),80*k,0,n*19*k,0);R=(21-n*2.6)*k
                noeud15(c,p,R*.72,16,('#8a4a7a','#a86a98'))
                for i in range(15):
                    z=p+V(R*math.cos(i*2.4)*math.sqrt((i+.5)/15),R*.62*math.sin(i*2.4)*math.sqrt((i+.5)/15));etoile4(c,*z,5.6*k,'#b48ad8','#ecd8fa',i*27)
            for d in (-1,1):feuille(c,q[31] if x!=180 else (x,y+50*k),di(q,37)+d*84,24*k,6*k,'lance',*KE[0],veins=1)
    return t,f

@carte('sternbergia-lutea','canal','nuit')
def vendangeuse22():
    F=((180,232,1.25,-90),(98,306,1,-100),(268,296,1.02,-80),(140,400,.72,-96),(226,404,.72,-84))
    def t(c):
        for a,l,v in ((-164,150,.5),(-146,190,.4),(-128,214,.28),(-112,196,.14),(-68,196,-.14),(-52,214,-.28),(-34,190,-.4),(-16,150,-.5)):feuille(c,B0,a,l,8.5,'epee',*LUIS[int(l)%4//2],veins=0,cv=v)
        for x,y,k,a in F:tige(c,(B0,(180+(x-180)*.5,430),(x,y+30*k)),8*k,6*k,'#b9cf86')
    def f(c):
        for x,y,k,a in F:
            b=V(x,y+36*k);feuille(c,b+V(0,10*k),a,44*k,8*k,'ovale','#a9a878','#d6d3a6','#f4f0cc',veins=0)
            for d in (-34,34,0):petale(c,b,a+d,88*k,19*k,'#d99a1c','#f2bd34','petale')
            for d in (-3,3,):trait16(c,b,rayon16(b,a+d*3,62*k),'#fff0a8',2);boule(c,*rayon16(b,a+d*3,64*k),4*k,'#fff2b0')
            for d in (-19,19):petale(c,b,a+d,84*k,17*k,'#f2bb2c','#ffe06a','petale')
    return t,f

@carte('lythrum-hyssopifolia','canal','nuit')
def hyssope22():
    F=((180,130),(104,206),(258,198),(56,300),(304,292),(140,300),(222,296));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=4,col='#b0736a'))
        for i,q in enumerate(Q):
            for n,j in enumerate(range(4,39,2)):feuille(c,q[j],di(q,j)+(-1)**n*38,(36 if not i else 28)-n*.5,4.4,'lance',*GLAUQUE[n%2],veins=1)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate(range(14,38,3)):
                p=rayon16(q[j],di(q,j)+(-1)**n*64,13);petale(c,q[j],di(q,j)+(-1)**n*64,13,3,'#8f5a5a','#c08a7a','ovale')
                for a in range(6):petale(c,p,a*60+n*11,10.5,4,'#b65cc0','#eeb2f2','petale')
                boule(c,*p,2.5,'#fff0b4')
    return t,f

def mauve22(c,x,y,r,ca,cb,ne,o=0,fond=None):
    fleur5(c,x,y,r,.5,ca,cb,o=o,nerv=ne,cr=.1)
    if fond:
        for i in range(5):petale(c,(x,y),o+72*i,r*.46,r*.22,fond,fond,'petale')
    boule(c,x,y,r*.17,'#f4e6ee');noeud15(c,(x,y),r*.14,9,('#ffffff','#e6c8dc'))
@carte('malva-veneta','ville','crepuscule')
def arborescente22():
    F=((180,150,42),(150,232,34),(212,236,34),(90,262,34),(274,252,34),(110,346,28),(254,340,28));Q=[]
    def t(c):
        Q.append(tige(c,(B0,(178,360),(180,150)),15,5,'#a8917a'))
        for x,y in ((90,262),(274,252)):Q.append(tige(c,((180,420),((180+x)/2,(y+400)/2+10),(x,y)),8,4,'#a3a078'))
        for x,y,r,a in ((106,452,46,170),(258,448,46,10),(72,372,40,190),(292,366,40,-10),(140,388,38,200),(224,384,38,-20),(132,178,32,215),(232,172,32,-35),(54,300,30,200),(312,292,30,-20)):ronde(c,x,y,r,a,LAINE[int(y)%2],pet=(180,min(500,y+40)) if 120<x<240 or y>400 else (180+(x-180)*.5,y+34),n=5,creux=.2)
    def f(c):
        for i,(x,y,r) in enumerate(F):mauve22(c,x,y,r,'#b0408e','#e07cc0','#6a1a5a',-90+i*17,'#6a1a50')
    return t,f

@carte('malva-nicaeensis','ville','aube')
def nice22():
    F=((180,166),(88,244),(274,234),(54,350),(308,342));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#9fb27c'))
        for i,q in enumerate(Q):
            poils(c,q,20,6)
            for n,j in enumerate((8,16,24,32) if not i else (17,28)):
                p=rayon16(q[j],di(q,j)+(-1)**n*64,58 if not i else 40);ronde(c,*p,31-n*2 if not i else 24,di(q,j)+(-1)**n*50,KB[n%2],pet=q[j],n=5,creux=.2)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((20,29,38) if not i else (24,37)):
                d=(-1)**(n+i);p=q[j]+V(-d*15,-12)
                feuille(c,p+V(0,12),-90,24,13,'ovale','#6fa061','#9fc884','#eef8cc',veins=0);mauve22(c,*p,21 if not i else 17,'#d9b8e2','#f8ecfc','#a878bc',-90+n*25)
        for x,y in ((196,402),(160,340),(216,300)):
            for a in range(9):boule(c,x+7*math.cos(a*.698),y+5*math.sin(a*.698),3.6,'#a9b86a','#e6eeb4')
            boule(c,x,y,3,'#d8dc9a')
    return t,f

@carte('passiflora-coerulea','mur','nuit')
def passion22():
    P=[((176,524),(60,440),(250,330),(180,170)),((180,470),(50,420),(40,320),(92,230)),((184,450),(320,420),(326,320),(270,220))];Q=[];F=((180,196,62),(88,300,46),(276,292,47))
    def t(c):
        for p in P:Q.append(liane(c,p,5,'#8fae6a'))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,14,22,31) if not i else (12,24,36)):
                a=di(q,j)+(-1)**n*72;p=rayon16(q[j],a,17);trait16(c,q[j],p,'#8fae6a',2.6)
                for d in (-82,82,-42,42,0):feuille(c,p,a+d,50-abs(d)*.18 if not i else 41-abs(d)*.14,8,'petale',*KE[n%2],veins=2)
                vrille(c,q[j],di(q,j)-(-1)**n*60,40,(-1)**n)
    def f(c):
        for x,y,r in F:
            for k in range(10):petale(c,(x,y),k*36-90,r,r*.24,'#e4e6ee' if k%2 else '#d6e0d2','#ffffff','petale')
            for k in range(54):
                u=rayon16((x,y),k*6.67,r*.24);m=rayon16((x,y),k*6.67,r*.42);e=rayon16((x,y),k*6.67,r*.72);trait16(c,u,m,'#5a1f5a',2);trait16(c,m,rayon16((x,y),k*6.67,r*.54),'#ffffff',2);trait16(c,rayon16((x,y),k*6.67,r*.54),e,'#4a5ac8',2.1)
            boule(c,x,y,r*.22,'#dfe8a8')
            for k in range(5):
                e=rayon16((x,y),k*72-90,r*.36);trait16(c,(x,y),e,'#b9cf7a',3);ell_(c,*e,r*.11,r*.065,'#e8b83a')
            for k in range(3):e=rayon16((x,y),k*120-30,r*.25);trait16(c,(x,y),e,'#6a2a5a',3);boule(c,*e,r*.065,'#6a2a5a')
        for x,y in ((128,420),(244,412)):trait16(c,(x,y-34),(x,y-10),'#8fae6a',2.4);ell_(c,x,y+6,15,20,'#d9822a');ell_(c,x-4,y+2,8,13,'#f2a648')
    return t,f

@carte('rosa-rugosa','ville','crepuscule')
def rugueux22():
    F=((180,166,52),(90,256,42),(274,246,43));Q=[]
    def t(c):
        Q.extend(rame22(c,F,9,'#8a6a52'))
        for i,q in enumerate(Q):
            for j in range(3,38):
                for d in (-1,1):trait16(c,q[j],rayon16(q[j],di(q,j)+d*92,8),'#e0cfa4',1.4)
            for n,j in enumerate((8,16,24,31) if not i else (16,26,35)):folioles21(c,q[j],di(q,j)+(-1)**n*60,92 if not i else 72,3,29 if not i else 23,LUIS[n%2],'ovale',.5,.1,6)
    def f(c):
        for x,y,r in F:
            for d in range(5):petale(c,(x,y),-54+72*d,r*1.02,r*.1,'#6fa061','#a3cc84','lance')
            fleur5(c,x,y,r,.5,'#c8348a','#f07cba',cr=.2,co='#f6e29a',nerv='#a81f6e');noeud15(c,(x,y),r*.27,30,('#f0c23e','#ffe68a'))
        for x,y,r in ((128,404,16),(236,398,17),(184,350,15)):
            ell_(c,x,y,r*1.15,r,'#c42a2a');ell_(c,x-r*.3,y-r*.2,r*.55,r*.5,'#ee5c48')
            for d in (-44,-22,0,22,44):petale(c,(x,y+r*.8),90+d,r*1.1,2.6,'#6fa061','#a3cc84','lance')
    return t,f

@carte('verbascum-phlomoides','colline','hiver')
def phlomis22():
    def t(c):
        for n,a in enumerate((-176,-158,-138,-42,-22,-4)):feuille(c,(180,520),a,136,31,'ovale',*LAINE[n%2],veins=5,crn=.05,k=10,cv=-(a+90)*.002)
        q=tige(c,(B0,(178,360),(180,112)),13,6,'#a9bd94')
        for n,j in enumerate((7,12,17,21)):
            for d in (-1,1):feuille(c,q[j],-90+d*(66-n*4),92-n*15,25-n*4,'ovale',*LAINE[(n+(d>0))%2],veins=4,crn=.05,k=8)
    def f(c):
        q=bez(V(180,522),V(178,360),V(180,112),T)
        for n in range(26):
            p=q[21]+(V(180,104)-q[21])*(n/25);r=8*(1-.5*n/26)
            for d in (-1,1):feuille(c,p+V(d*6,0),-90+d*36,20-n*.35,r*.7,'goutte',*LAINE[n%2],veins=0)
        for x,y,r in ((168,300,27),(200,272,27),(158,246,26),(196,220,25),(166,192,23),(194,170,21),(150,278,23),(214,246,22),(178,146,17)):
            fleur5(c,x,y,r,.52,'#eeb82a','#ffe272',o=x*3,co='#f0a83a',cr=.13)
            for a in (-130,-90,-50,40,140):e=rayon16((x,y),a,r*.36);trait16(c,(x,y),e,'#fff3b0',1.6);boule(c,*e,r*.085,'#d9702a')
    return t,f

@carte('veronica-polita','mur','hiver')
def polita22():
    P=[((180,516),(130,470),(70,430),(44,330)),((180,516),(226,470),(290,430),(316,324)),((180,516),(150,430),(112,330),(104,214)),((180,516),(210,430),(246,330),(262,206)),((180,516),(176,400),(186,290),(180,158))];Q=[]
    def t(c):
        for p in P:Q.append(liane(c,p,4,'#a58a72'))
        for i,q in enumerate(Q):
            poils(c,q,20,4)
            for n,j in enumerate(range(7,40,6)):
                for d in (-1,1):feuille(c,q[j],di(q,j)+d*70,35-n*1.6,17-n*.8,'coeur',*KA[(n+(d>0))%2],crn=.14,k=5,veins=2)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((22,31,39)):
                d=(-1)**(n+i);p=rayon16(q[j],di(q,j)+d*24,26 if n<2 else 14);trait16(c,q[j],p,'#a5b582',1.8);r=18 if i>1 else 15
                for k in range(4):
                    petale(c,p,45+90*k,r,r*(.5 if k!=1 else .32),'#2f55c4','#6f9af6','petale')
                    for v in (-12,0,12):trait16(c,rayon16(p,45+90*k+v,r*.3),rayon16(p,45+90*k+v,r*.8),'#1f3a94',1)
                boule(c,*p,r*.2,'#ffffff')
                for v in (-16,16):trait16(c,p,rayon16(p,-90+v*2,r*.5),'#ffffff',1.6)
    return t,f

@carte('solanum-chacoense','ville','nuit')
def chaco22():
    F=((180,176),(88,262),(274,252));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=7,col='#8fae76'))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,13,20,27,34) if not i else (15,24,33)):folioles21(c,q[j],di(q,j)+(-1)**n*62,100 if not i else 74,3,31 if not i else 24,KA[n%2],'ovale',.4)
    def f(c):
        for (x,y),k in zip(F,(1,.84,.84)):
            for dx,dy in ((-46,-26),(2,-54),(46,-22),(0,-4)):
                p=V(x+dx*k,y+dy*k);trait16(c,(x,y+16),p,'#a8c07a',2.2);r=27*k
                for a in range(5):petale(c,p,a*72-90,r,r*.34,'#e2e4f0','#ffffff','lance')
                for a in range(5):petale(c,p,a*72-54,r*.5,r*.24,'#eef0f8','#ffffff','petale')
                petale(c,p+V(0,-5*k),78,r*.62,r*.17,'#e09a24','#ffce4a','ovale')
        for x,y in ((140,430),(226,424)):boule(c,x,y,10,'#8fae5c','#dcecaa');trait16(c,(x,y-24),(x,y-9),'#a8c07a',2)
    return t,f

@carte('soleirolia-soleirolii','mur','hiver')
def larmes22():
    def nappe(c,y0,dens,K,r0,seed):
        for i in range(dens):
            x=22+(i*61.8+seed*17)%316;h=(i*37.7+seed*29)%100/100;dome=132*math.cos((x-180)/170*1.25);y=524-y0*dome*h-4;r=r0*(1-.25*h)
            ronde(c,x,y,r,(i*71)%360,K[i%2],None,1,0,nv=K[i%2][2])
    def t(c):
        for x,y,z in ((60,250,40),(112,196,20),(180,160,-10),(244,204,-26),(300,262,-46)):
            q=courbe(((180+(x-180)*.6,470),(x-20,400),(x+z,320),(x,y)));c.line(s3(q),'#c88a8a',2.2)
            for j in range(4,40,2):
                a=di(q,j)+(-1)**(j//2)*76;p=rayon16(q[j],a,8);ronde(c,*p,10.5-j*.08,a,CLAIR[j//2%2],q[j],1,0,pc='#c88a8a',nv='#f2fcd4')
        nappe(c,2.1,230,KA,10.5,1);nappe(c,1.6,190,CLAIR,11,3)
    def f(c):
        for x,y in ((96,420),(150,372),(214,386),(262,430),(178,430),(124,466),(236,470),(180,292),(112,246),(250,256)):
            for k in range(4):petale(c,(x,y),k*90+20,6,2.6,'#e8dcd8','#fff6f2','petale');e=rayon16((x,y),k*90+65,8);trait16(c,(x,y),e,'#fff6f2',1.3);boule(c,*e,2.2,'#ffffff')
    return t,f

@carte('viola-suavis','ville','hiver')
def suave22():
    G=((180,234,1.3),(100,292,1.06),(262,284,1.08),(62,372,.82),(302,366,.84))
    def t(c):
        for x,y,r,a in ((84,466,44,200),(276,462,44,-20),(134,424,42,230),(228,420,42,-50),(180,456,46,-90),(46,496,28,190),(316,494,28,-10)):
            tige(c,(B0,((180+x)/2,(y+500)/2),(x,y)),3.4,2.4,'#9fb878');b=rayon16((x,y),a,-r*.7);feuille(c,b,a,r*1.75,r*.82,'coeur',*CLAIR[int(x)%2],crn=.06,k=12,veins=4)
        for x,y,k in G:tige(c,(B0,(180+(x-180)*.7,400),(x+6,y-30*k),(x,y-4)),3.6,2.6,'#a8b582')
    def f(c):
        for x,y,k in G:
            r=34*k;p=V(x,y);tige(c,(p,p+V(8,-10)*k,p+V(20,-16)*k),8*k,4*k,'#8a78c8')
            for a in (-122,-58):petale(c,p,a,r,r*.44,'#7a6ad0','#aea0f2','petale')
            for a in (-2,182):petale(c,p,a+(8 if a<0 else -8),r*.95,r*.36,'#8474d8','#bcaef6','petale')
            petale(c,p,90,r*1.06,r*.46,'#8474d8','#b4a6f4','petale');petale(c,p,90,r*.5,r*.3,'#f2eefc','#ffffff','petale')
            for d in (-18,0,18):trait16(c,rayon16(p,90+d,r*.15),rayon16(p,90+d,r*.66),'#4a3a94',1.3)
            for d in (-1,1):
                for v in range(3):trait16(c,rayon16(p,90-d*80,r*.1+v*3),rayon16(p,90-d*(66-v*8),r*.28+v*2),'#ffffff',1.5)
            boule(c,*p,r*.1,'#f0a83a')
    return t,f

@carte('vitis-vinifera','mur','ete')
def vigne22():
    P=[((172,524),(120,420),(220,300),(176,120)),((178,440),(90,400),(50,310),(80,210)),((188,410),(270,390),(316,300),(284,196))];Q=[]
    def pampre(c,p,a,r,K,pet):
        tige(c,(pet,(V(*pet)+p)/2+V(0,6),p),3,2.4,'#b58a6a')
        for d,l,w in ((-118,.66,.34),(118,.66,.34),(-58,.9,.4),(58,.9,.4),(0,1.08,.44)):feuille(c,p,a+d,r*l,r*w,'ovale',*K,crn=.17,k=5,veins=3)
    def t(c):
        for p,w in zip(P,(11,6,6)):Q.append(liane(c,p,w,'#9a7354',3))
        for i,q in enumerate(Q):
            for n,j in enumerate((10,18,26,35) if not i else (12,22,33)):
                a=di(q,j)+(-1)**n*74;pampre(c,rayon16(q[j],a,26),a+(90-a)*.16,52 if not i else 43,CLAIR[n%2] if i else KA[n%2],q[j]);vrille(c,q[j],di(q,j)-(-1)**n*58,46,(-1)**n,'#b5c46a')
    def f(c):
        for x,y,k in ((120,330,1),(240,318,1.05),(184,430,.8)):
            trait16(c,(x,y-30),(x,y),'#b58a6a',3)
            for row,m in enumerate((3,4,5,4,3,2,1)):
                for i in range(m):boule(c,x+(i-(m-1)/2)*13.5*k,y+row*11.5*k,8.2*k,('#4a2a66','#5f3a80','#3a2054')[(i+row)%3],'#b9a0dc')
    return t,f

@carte('asphodelus-fistulosus','ville','aube')
def asphodele22():
    F=((180,124),(108,196),(250,188),(66,282),(296,274));Q=[]
    def t(c):
        for n,a in enumerate(range(-166,-10,12)):feuille(c,B0,a,150+((n*37)%50),3.6,'epee',*GLAUQUE[n%2],veins=0,cv=-(a+90)*.007)
        Q.extend(pieds(c,F,w=4.4,k=.55))
    def f(c):
        for i,q in enumerate(Q):
            k=1 if not i else .82
            for n,j in enumerate(range(20,40,3)):
                d=(-1)**n;p=rayon16(q[j],di(q,j)+d*58,17*k);trait16(c,q[j],p,'#b0a684',1.8)
                if n<2:boule(c,*p,5.4*k,'#9fae6a','#e2eab0')
                elif n<5:etoile6(c,*p,20*k,n*17,'#eadfe2','#ffffff','#b0685a',('#e9e2b0','#e09a3a'),.3)
                else:petale(c,q[j],di(q,j)+d*22,20*k,4.6*k,'#d0a090','#f6e0d8','ovale')
            petale(c,q[38],di(q,38),20*k,4.6*k,'#d0a090','#f6e0d8','ovale')
    return t,f

@carte('calepina-irregularis','canal','crepuscule')
def calepine22():
    F=((180,140),(100,214),(260,204),(62,312),(302,304));Q=[]
    def t(c):
        rosette(c,(180,520),118,24,'senecon',KV,(-172,-148,-126,-54,-32,-8),veins=3)
        Q.extend(pieds(c,F,w=5))
        for i,q in enumerate(Q):alt(c,q,(8,14,20,26) if not i else (15,23),56 if not i else 42,15 if not i else 11,'fleche',KV,ec=40,veins=2)
    def f(c):
        for i,(q,(x,y)) in enumerate(zip(Q,F)):
            k=1 if not i else .82
            for n,j in enumerate(range(27,37,2)):
                p=rayon16(q[j],di(q,j)+(-1)**n*54,22*k);trait16(c,q[j],p,'#a8c07a',1.7);ell_(c,*p,4.4*k,5.6*k,'#8fae5c');petale(c,p,di(q,j),9*k,1.8,'#8fae5c','#cfe09a','lance')
            for n in range(9):
                p=V(x,y)+V(25*math.sqrt((n+.3)/9)*math.cos(n*2.4),-8+17*math.sqrt((n+.3)/9)*math.sin(n*2.4))*k;trait16(c,(x,y+8),p,'#a8c07a',1.5)
                for a,l in ((45,1.15),(135,1.15),(225,.82),(315,.82)):petale(c,p,a,11.5*k*l,5*k*l,'#e6e4ee','#ffffff','petale')
                boule(c,*p,2.6*k,'#e0cf62')
    return t,f

@carte('lepidium-virginicum','ville','ete')
def virginie22():
    F=((180,128),(118,176),(244,170),(70,238),(292,230),(52,326),(310,320));Q=[]
    def t(c):
        Q.append(tige(c,(B0,(180,340),(180,128)),7,3,'#8fae72'))
        for x,y in F[1:]:Q.append(tige(c,((180,300+(y-170)*.9),(180+(x-180)*.5,y+70),(x,y)),4,2.4,'#8fae72'))
        alt(c,Q[0],(4,8,12,16),62,8,'lance',KV,ec=58,crn=.2,k=5,veins=2)
        for q in Q[1:]:alt(c,q,(10,18),28,3.6,'lance',KV,ec=44,veins=0)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate(range(14 if i else 21,38)):
                for d in (-1,1):
                    a=di(q,j)+d*(66-n*.6);p=rayon16(q[j],a,(11,17,14)[n%3]-n*.25);trait16(c,q[j],p,'#a8c07a',1.3);r=5.4-n*.07
                    ell_(c,*p,r,r*.94,'#a5bf5e');ell_(c,p[0]-r*.3,p[1]-r*.1,r*.5,r*.62,'#d6e496')
            p=q[39]
            for n in range(7):z=V(*p)+V(9*math.sqrt(n/7)*math.cos(n*2.4),-3+7*math.sqrt(n/7)*math.sin(n*2.4));etoile4(c,*z,5,'#eceaf2','#ffffff',n*23)
    return t,f

@carte('symphytum-bulbosum','canal','nuit')
def bulbeuse22():
    F=((180,178),(92,256),(268,246));Q=[]
    def t(c):
        for a,l in ((-170,104),(-146,128),(-34,128),(-10,104)):feuille(c,(180,520),a,l,27,'ovale',*KD[l%3%2],veins=5)
        Q.extend(pieds(c,F,w=7,col='#a3b582'))
        for i,q in enumerate(Q):
            poils(c,q,24,6);alt(c,q,(9,16,23,30) if not i else (18,27),86 if not i else 62,26 if not i else 19,'ovale',KD,ec=58,veins=5)
    def f(c):
        for i,(x,y) in enumerate(F):
            k=1 if not i else .84;d=-1 if i==1 else 1
            arc=courbe(((x,y),(x+d*8,y-44*k),(x+d*46*k,y-50*k),(x+d*62*k,y-14*k)));c.line(s3(arc),'#a3b582',3)
            for j in (4,11,18,25,32,39):
                p=arc[j];b=p+V(0,9*k);petale(c,p,90,17*k,7*k,'#6fa061','#a3cc84','ovale')
                c.fill(s3([b+V(-5.4,0)*k,b+V(5.4,0)*k,b+V(6.6,27)*k,b+V(-6.6,27)*k]),'#e6d07a');c.fill(s3([b+V(0,0),b+V(5.4,0)*k,b+V(6.6,27)*k,b+V(0,27)*k]),'#f8ecae')
                for v in (-4.4,0,4.4):petale(c,b+V(v,25)*k,90,8*k,2.6*k,'#e6d07a','#fff6cc','lance')
                trait16(c,b+V(0,30)*k,b+V(0,41)*k,'#fffbe0',1.8)
                for v in (-2.6,2.6):trait16(c,b+V(v,29)*k,b+V(v,37)*k,'#f2e6a8',1.5)
    return t,f

@carte('anredera-cordifolia','mur','ete')
def madere22():
    P=[((176,524),(60,450),(290,330),(176,128)),((180,480),(40,440),(36,310),(86,186)),((184,460),(330,430),(330,310),(280,180))];Q=[]
    def t(c):
        for p in P:Q.append(liane(c,p,6,'#b56a62',3))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,13,20,27,34,38) if not i else (10,19,28,37)):
                a=di(q,j)+(-1)**n*72;p=rayon16(q[j],a,10);L=(62 if not i else 54)-n*3;feuille(c,p,a+(90-a)*.12,L,L*.43,'coeur',*CLAIR[n%2],veins=3,pet=q[j])
    def f(c):
        for x,y,a,L in ((150,196,100,112),(214,214,84,104),(74,236,98,116),(296,226,84,118),(118,330,94,96),(250,330,88,100),(184,318,92,92)):
            q=[rep((x,y),a,L,.1,u,0) for u in np.linspace(0,L,30)];c.line(s3(q),'#c8a87a',2.4)
            for m in range(52):
                n=m/2;p=q[3+int(n)];d=(m*.618%1)*2-1;z=rayon16(p,a+90,d*8*(1-.5*n/26))
                for k in range(5):petale(c,z,k*72+n*20,6.2*(1-.4*n/26),2.4,'#ece2c6','#fffdf0','petale')
                boule(c,*z,1.8,'#d8c48a')
    return t,f

@carte('azolla-filiculoides','canal','crepuscule')
def azolla22():
    R22=(('#b0485a','#d87a7c','#f8cfc0'),('#8f9a52','#bcc878','#f2f6c6'),('#5f9a62','#93c684','#e6f6c8'))
    def brin(c,x,y,a,L,g):
        p=V(x,y)
        def ecailles(b,a,L,n,w,g):
            z=rayon16(b,a,L);trait16(c,b,z,R22[g][0],2.4)
            for i in range(n+1):
                q=b+(z-b)*i/n
                for d in (-1,1):feuille(c,q,a+d*36,w*(1-.4*i/n),w*.44*(1-.4*i/n),'goutte',*R22[(g+(i>n*.6))%3],veins=0)
        for i,(t,d) in enumerate(((.2,-1),(.3,1),(.46,-1),(.56,1),(.72,-1),(.8,1))):ecailles(rayon16(p,a,L*t),a+d*52,L*(.56-.34*t),6,L*.13,g)
        ecailles(p,a,L,11,L*.15,g)
    G=((96,464,-150,70,1),(262,462,-30,70,0),(180,482,-90,84,2),(70,404,-120,76,2),(292,400,-56,76,1),(150,400,-112,86,0),(214,392,-64,86,1))
    def t(c):
        for y,ph in ((300,.2),(350,.9),(402,.5),(456,1.3),(504,.1)):c.line(s3([(30+i*5,y+4*math.sin(i*.34+ph*5)) for i in range(61)]),'#cfe6ea',2.2,.7)
        for x,y,a,L,g in G:
            for d in (-10,0,11):c.line(s3(bez(V(x+d,y),V(x+d*1.4+6,y+24),V(x+d*1.7,y+46),np.linspace(0,1,14))),'#8a5a4a',1.6)
        for g in G:brin(c,*g)
    def f(c):
        brin(c,180,352,-90,190,2);brin(c,96,330,-118,112,1);brin(c,266,326,-62,112,0)
    return t,f

if __name__=='__main__':
    from multiprocessing import Pool
    cv2.setNumThreads(1)
    with Pool() as pool:pool.map(rendre,sys.argv[1:] or list(RECETTES),chunksize=1)
