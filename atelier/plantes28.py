"""Lot 28. Dessins des cartes, sur le modele d'atelier/modele_dessin.py. Beaucoup d'arbres : voir arbre28."""
import plantes27
from plantes27 import *

RECETTES=plantes27.RECETTES
RECETTES.clear()

ECO='#8a6a5a';VP=(('#4f9a5c','#7cba74','#e4f6cc'),('#428a54','#68aa68','#d8f0c0'));GL=(('#5d8f8a','#8ab8ac','#e8f6ea'),('#6c9c94','#9cc6b8','#f0faf0'))
def arbre28(F,f,js=(8,15,22,29,36),w=8,col=ECO,k=.45,fin=.45):
    """Rameaux de bois partis du pied ; f(c,point,angle,i,m) dessine chaque feuille, un côté puis l'autre."""
    Q=[]
    def t(c):
        Q.extend(rame22(c,F,w,col,k=k,fin=fin))
        for i,q in enumerate(Q):
            for m,j in enumerate(js if i==0 else js[1:]):
                s=(-1)**(m+i);f(c,q[j],di(q,j)+s*56,i,m)
            f(c,q[39],di(q,39),i,99)
    return Q,t
def fp28(c,p,a,L,R,kind,*K,pet=10,pc=None,**k):
    """Une feuille au bout de son pétiole."""
    z=rayon16(p,a,pet);trait16(c,p,z,pc or K[1],2.6);feuille(c,z,a,L,R,kind,*K,**k)
def plume28(c,p,a,L,n,r,K,**k):
    """folioles21 avec un axe bien visible."""
    trait16(c,p,rayon16(p,a,L),K[0],4.4);folioles21(c,p,a,L,n,r,K,**k)
def bipenne28(c,b,a,L,m,l,n,K,w=2.6):
    """Feuille deux fois en plume, aux folioles minuscules."""
    z=rayon16(b,a,L);trait16(c,b,z,K[1],w)
    for i in range(m):
        p=b+(z-b)*(.2+.8*i/(m-1))
        for s in (-1,1):
            d=a+s*(66-26*i/(m-1));g=l*(1-.25*abs(i/(m-1)-.4));y=rayon16(p,d,g);trait16(c,p,y,K[2],1.3)
            for h in range(n):
                u=p+(y-p)*(.12+.88*h/(n-1))
                for v in (-1,1):petale(c,u,d+v*64,g*.2,g*.045,K[0] if v<0 else K[1],K[1],'petale')
def pompon28(c,p,r,n,ca,cb,pt=None,a0=0,ec=360,fond=None):
    if fond:ell_(c,*p,r*.72,r*.72,fond)
    for i in range(n):
        a=a0+ec*i/n;z=rayon16(p,a,r*(1 if i%2 else .84));m=p+(z-p)*.5;trait16(c,p,m,ca,1.6);trait16(c,m,z,cb,2.4)
        if pt:boule(c,*z,1.9,pt)
def fruit28(c,x,y,r,col,cl=None,sillon=None):
    boule(c,x,y,r,col)
    if sillon:c.line(s3([(x-r*.1,y-r*.95),(x+r*.34,y),(x-r*.05,y+r*.92)]),sillon,1.8)
def piq28(c,p,a,L,R,cols,n=6,m=9,w=.22):
    """Épi de laîche : des étoiles piquantes empilées."""
    for i in range(n)[::-1]:
        z=rayon16(p,a,L*i/max(1,n-1));g=R*(1-.35*i/n)
        for h in range(m):petale(c,z,a+(h-(m-1)/2)*(210/m),g*(1 if h%2 else .82),g*w,*cols[h%len(cols)],'lance')

@carte('trachycarpus-fortunei','ville','ete')
def palmier28():
    H=V(180,258)
    def tronc(c):
        c.fill(s3([(160,524),(165,400),(166,262),(194,262),(195,400),(200,524)]),'#7a5844')
        for i in range(64):
            y=276+i*3.8;s=(-1)**i;x=180+s*(6+(i*7)%9);trait16(c,V(x,y),V(x+s*(9+(i*5)%7),y-12-(i*3)%8),('#a8815c','#5f4436','#c29a6c')[i%3],2)
    def palmes(c):
        for h,(a,l) in enumerate(((-172,84),(-8,84),(-146,104),(-34,104),(-118,112),(-62,112),(-90,96))):
            z=rayon16(H,a,l);tige(c,(H,(H+z)/2+V(0,-8),z),4,3,'#8aa867')
            for i in sorted(range(15),key=lambda i:-abs(i-7)):feuille(c,z,a+(i-7)*17,78-abs(i-7)*2.6,6.4,'epee',*(KA if h%2 else KC)[i%2],veins=0)
    def fleurs(c):
        for s in (-1,1):
            q=tige(c,(H+V(s*6,2),H+V(s*44,2),H+V(s*58,84)),4,2,'#d8c25a')
            for j in range(10,40,3):
                for v in (-1,1):
                    z=rayon16(q[j],di(q,j)+v*44,24);trait16(c,q[j],z,'#e0cb62',1.6)
                    for g in range(5):boule(c,*(q[j]+(z-q[j])*(.35+.17*g)),3,('#f2d84c','#fbeb8a')[g%2])
    return tronc,palmes,fleurs

@carte('catalpa-bignonioides','ville','nuit')
def catalpa28():
    Q,t=arbre28(((180,190),(92,262),(270,250)),lambda c,p,a,i,m:fp28(c,p,a,78 if i else 88,40 if i else 45,'coeur',*(KA,KB)[i%2][m%2],pet=12,veins=5),(9,18,27))
    def gousses(c):
        for x,y,l,s in ((120,300,150,-1),(134,296,120,1),(232,300,146,1),(246,290,112,-1)):tige(c,(V(x,y),V(x+s*8,y+l*.5),V(x-s*2,y+l)),6,3,'#a5794e')
    def f(c):
        for (x,y),k in (((180,150),1),((86,226),.8),((276,214),.8)):
            for h,(u,v) in enumerate(((0,-34),(-26,-14),(26,-14),(-42,14),(0,6),(42,14),(-20,34),(20,34))):
                z=V(x+u*k,y+v*k);fleur5(c,*z,19*k,.5,'#e4e4f2','#ffffff',o=-90+h*13);ell_(c,*(z+V(0,2)),6*k,5*k,'#f4c84e')
                for d in (60,90,120):trait16(c,rayon16(z,d,5*k),rayon16(z,d,11*k),'#8d4a8c',1.5)
    return t,gousses,f

@carte('albizia-julibrissin','ville','braise')
def albizia28():
    Q,t=arbre28(((180,170),(86,244),(276,232)),lambda c,p,a,i,m:bipenne28(c,p,a,96 if i==0 else 82,6,46 if i==0 else 40,11,(KA,KB)[i%2][m%2]),(10,19,28,36))
    def f(c):
        for x,y,r in ((180,128,40),(122,172,32),(240,166,32),(74,216,30),(290,204,30)):pompon28(c,V(x,y),r,64,'#ffe9f2','#f0488c','#ffc2dc',fond='#f7a8c8');boule(c,x,y,4,'#dcecc0')
    return t,f

@carte('cercis-siliquastrum','colline','crepuscule')
def judee28():
    Q,t=arbre28(((180,128),(76,216),(286,204)),lambda c,p,a,i,m:fp28(c,p,a,54,29,'coeur',*(KA,KB)[i%2][m%2],pet=9,veins=5) if m>1 else None,(8,16,24,32),w=11)
    def gou(c):
        for x,y in ((128,318),(142,326),(226,312),(212,324)):petale(c,V(x,y),90+(x-180)*.1,62,8,'#8f5a4a','#b47e62','petale')
    def f(c):
        for i,q in enumerate(Q):
            for h,j in enumerate(range(7,35,4)):
                for s in (-1,1):
                    for v in range(3):z=rayon16(q[j],di(q,j)+s*(58+v*30),13+v*7);trait16(c,q[j],z,'#b04f7f',1.5);pois(c,*z,11.5,-90+s*(30+v*18),('#d0589a','#f09ac4'),('#a83a7c','#c95a98'))
    return t,gou,f

@carte('gleditsia-triacanthos','canal','crepuscule')
def fevier28():
    Q,t=arbre28(((180,180),(94,244),(270,234)),lambda c,p,a,i,m:pinnee(c,p,a,98 if i==0 and m<99 else 84,8,24,*(KA,KB)[i%2][m%2],ratio=.36,tk=.9),(13,22,31),w=10)
    def epines(c):
        for i,q in enumerate(Q):
            for h,j in enumerate((6,12,18,26)):
                for s in ((-1)**h,):
                    for d,l in ((0,46),(-34,24),(34,24)):petale(c,q[j],di(q,j)+s*64+d,l,2.6,'#6b2e28','#a5503e','lance')
    def f(c):
        for x,y,s,l in ((118,262,-1,150),(242,256,1,158),(196,228,1,128)):
            P=[V(x+s*15*math.sin(u*6.2),y+l*u) for u in np.linspace(0,1,40)];W=[9*(.35+.65*abs(math.cos(u*6.2)))*min(1,8*(1-u)+.25,8*u+.25) for u in np.linspace(0,1,40)]
            c.fill(s3([p-V(w,0) for p,w in zip(P,W)]+[p+V(w,0) for p,w in list(zip(P,W))[::-1]]),'#5f3328');c.line(s3([p+V(w*.5,0) for p,w in zip(P,W)]),'#a8684a',2.2)
            for h in range(4,38,5):ell_(c,*P[h],W[h]*.42,4,'#87503a')
    return t,epines,f

@carte('triticum-compactum','colline','ete')
def ble28():
    F=((180,212),(104,268),(262,256));Q=[]
    def f(c):
        for i,q in enumerate(Q):k=1 if i==0 else .84;epi27(c,q[39],di(q,38),80*k,40*k,OR27,n=10,ec=38,w=.3,ar=58*k,fin=.78,ava=.6,arc='#a87c34',aw=1.5)
    return herbe27(F,Q,w=5,col='#c8b060'),f

@carte('brachypodium-distachyon','mur','aube')
def distachyon28():
    F=((180,234),(106,290),(256,280),(144,340),(222,346));Q=[]
    def f(c):
        for i,q in enumerate(Q):
            k=1 if i==0 else .8
            for s,j in ((-1,31),(1,34),(0,39)):epi27(c,q[j],di(q,j)+s*19,76*k,11*k,VE27,n=9,ec=20,w=.34,ar=34*k,fin=.6,arc='#e6dba0')
    return herbe27(F,Q,K=KB,w=3.2,n=17,L=120,R=4),f

@carte('brachypodium-pinnatum','canal','hiver')
def penne28():
    F=((180,128),(98,208),(264,196));Q=[]
    def f(c):
        for i,q in enumerate(Q):
            k=1 if i==0 else .84
            for h,j in enumerate(range(19,39,3)):epi27(c,q[j],di(q,j)+(-1)**h*25,60*k*(1-.04*h),8.5*k,VE27,n=10,ec=18,w=.36,ar=9,fin=.5)
            epi27(c,q[39],di(q,38),54*k,8*k,VE27,n=10,ec=18,w=.36,ar=9,fin=.5)
    return herbe27(F,Q,K=KB,w=4,R=7),f

@carte('festuca-arundinacea','canal','nuit')
def fetuque28():
    F=((180,122),(88,196),(272,184));Q=[]
    def f(c):
        for i,q in enumerate(Q):k=1 if i==0 else .8;etages27(c,q,20,38,4,92*k,40,lambda c,e,a:epi27(c,e,a,21*k,7*k,(('#a8a060','#dcd694'),('#8f9a62','#c4d098')),n=5,ec=22,w=.34,fin=.6),sous=3,pend=.16)
    return herbe27(F,Q,w=4.8,n=19,L=190,R=8,l=120,r=8),f

@carte('carex-divisa','canal','crepuscule')
def divisa28():
    X=(64,104,146,188,232,276,304);Y=(300,232,262,190,246,218,312);Q=[]
    def t(c):
        tige(c,(V(36,508),V(180,520),V(326,506)),7,5,'#8a6248')
        for i,(x,y) in enumerate(zip(X,Y)):
            b=V(x,512)
            for s in (-1,1):feuille(c,b,-90+s*(17+(i*5)%9),118+(i*17)%40,4,'epee',*KB[i%2],veins=0,cv=s*.35)
            Q.append(tige(c,(b,V(x+(-1)**i*5,(y+512)/2),V(x+(-1)**i*12,y)),3.2,2.2,'#93ad66'))
    def f(c):
        for q in Q:
            p=q[39];trait16(c,p,p+V(10,-36),'#8fae66',1.8)
            for h in range(4)[::-1]:epi27(c,rayon16(p,di(q,38),h*8),di(q,38)+(-1)**h*26,25,10,(('#4a2f2a','#8a5a42'),('#3c2624','#70473a')),n=6,ec=30,w=.38,fin=.5)
    return t,f

@carte('carex-cuprina','canal','ete')
def cuprina28():
    F=((180,196),(94,262),(268,250),(140,334));Q=[]
    def f(c):
        for q,k in zip(Q,(1.1,.92,.94,.74)):trait16(c,q[39],q[39]+V(28,-44)*k,'#8fae66',2.2);piq28(c,q[39],di(q,38),74*k,25*k,(('#9a4f28','#e08a4c'),('#b5652e','#f4b06a'),('#80401f','#c87440')),7)
    return herbe27(F,Q,K=KB,w=5,n=17,L=190,R=8,noeuds=False),f

@carte('carex-muricata','mur','hiver')
def muriquee28():
    F=((180,190),(102,246),(258,236),(142,310),(222,318));Q=[]
    def f(c):
        for q,k in zip(Q,(1,.86,.88,.74,.74)):
            for h in range(5)[::-1]:piq28(c,rayon16(q[39],di(q,38),h*12*k),di(q,38),1,17*k,(('#5f8a44','#b4d27c'),('#7a9a48','#d4e49a')),1,11,.2)
    return herbe27(F,Q,w=2.8,n=21,L=170,R=4,noeuds=False),f

@carte('poa-infirma','ville','aube')
def infirma28():
    F=((180,262),(112,312),(250,304),(76,366),(286,362),(150,352),(214,358));Q=[]
    def f(c):
        for i,q in enumerate(Q):k=1 if i==0 else .78;etages27(c,q,20,38,4,44*k,24,lambda c,e,a:epi27(c,e,a,13*k,6*k,(('#a5b85a','#e2ec9c'),('#b9c86a','#f2f6b8')),n=4,ec=24,w=.4,fin=.6),sous=2,ax='#c4cf86')
    return herbe27(F,Q,K=(('#86ae58','#b4d27a','#f2f8cc'),('#76a04c','#a2c46a','#e8f2bc')),w=3,n=23,L=120,R=5,l=70),f

@carte('eragrostis-minor','ville','ete')
def minor28():
    F=((180,214),(82,282),(280,272),(52,370),(306,362));Q=[]
    def t(c):
        touffe(c,B0,15,110,6,KA,amp=84)
        for x,y in F:
            g=V(180+(x-180)*.72,448);Q.append(tige(c,(B0,g,g+(V(x,y)-g)*.5,V(x,y)),3.6,2,'#a3a868'))
        for i,q in enumerate(Q):
            alt(c,q,(9,18),80 if i==0 else 62,5,'epee',KA,ec=44,cv=.5,veins=0)
            for j in (9,18):
                boule(c,*q[j],3,'#7c8a50')
                for d in (-50,-25,0,25,50):trait16(c,q[j],rayon16(q[j],di(q,j)+d,11),'#fbfbe4',1)
    def f(c):
        for i,q in enumerate(Q):k=1 if i==0 else .78;etages27(c,q,22,38,4,62*k,48,lambda c,e,a:epi27(c,e,a,30*k,7*k,(('#6f6a80','#aaa6b8'),('#8a8296','#cac4d2')),n=8,ec=42,w=.42,fin=.6),sous=2)
    return t,f

@carte('juglans-regia','colline','ete')
def noyer28():
    Q,t=arbre28(((180,216),(96,276),(266,266)),lambda c,p,a,i,m:plume28(c,p,a,100 if i or m==99 else 122,3,46 if i==0 else 38,(KB,VP)[i%2][m%2],ratio=.34),(13,26),w=10)
    def f(c):
        for x,y,r in ((166,264,20),(200,272,20),(104,318,17),(260,306,18),(232,316,16)):trait16(c,V(x,y-r),V(x+(180-x)*.12,y-r-22),'#7c9a52',3);fruit28(c,x,y,r,'#82ac4c');[boule(c,x+u,y+v,1.3,'#d4e8a0') for u,v in ((-7,3),(4,8),(8,-4),(-2,-9))]
        x,y=180,420;ell_(c,x,y,19,22,'#b8885a');c.line(s3([(x,y-21),(x+2,y),(x,y+21)]),'#7c5334',2.4)
        for s in (-1,1):
            for h in range(3):c.line(s3([(x+s*3,y-13+h*12),(x+s*10,y-16+h*12),(x+s*14,y-7+h*11)]),'#8b6240',1.7)
    return t,f

@carte('broussonetia-papyrifera','ville','crepuscule')
def papier28():
    def fe(c,p,a,i,m):
        k=.84 if i else 1;K=(KA,KB)[i%2][m%2]
        if (m+i)%3==0:fp28(c,p,a,84*k,37*k,'coeur',*K,crn=.05,pet=12,veins=5)
        elif (m+i)%3==1:main26(c,rayon16(p,a,12),a,86*k,K,5,44,.2,crn=.05);trait16(c,p,rayon16(p,a,14),K[1],3)
        else:
            for d,l in ((-38,60),(40,66),(0,86)):feuille(c,rayon16(p,a,12),a+d,l*k,23*k,'ovale',*K,crn=.05,veins=3)
            trait16(c,p,rayon16(p,a,14),K[1],3)
    Q,t=arbre28(((180,178),(84,248),(278,238)),fe,(10,19,28))
    def f(c):
        for x,y,r in ((150,250,18),(214,256,18),(104,322,15),(262,312,16)):pompon28(c,V(x,y),r+6,40,'#ec9a3c','#f7c46a');noeud15(c,V(x,y),r*.86,26,('#e8742e','#f29a44','#d85f24'))
    return t,f

@carte('prunus-dulcis','colline','nuit')
def amandier28():
    Q,t=arbre28(((180,124),(74,212),(288,200)),lambda c,p,a,i,m:feuille(c,p,a,64,11,'lance',*(KB,VP)[i%2][m%2],crn=.04,veins=3) if m in(0,99) else None,(8,20,30),w=10,col='#6f5048')
    def f(c):
        for i,q in enumerate(Q):
            for h,j in enumerate(range(13,39,5)):
                z=rayon16(q[j],di(q,j)+(-1)**h*78,20);fleur5(c,*z,25 if i==0 else 21,.5,'#f3c9d8','#ffffff',o=-90+h*17,co='#d8708c')
                for v in range(8):y=rayon16(z,v*45,8.5);trait16(c,z,y,'#e87ea0',1.1);boule(c,*y,1.5,'#f7e08a')
        for x,y,a in ((136,362,70),(226,356,104),(182,402,92)):petale(c,V(x,y),a,44,14,'#8fae76','#bcd2a0','goutte');c.line(s3([V(x,y),rayon16(V(x,y),a,40)]),'#dcebc2',1.6)
    return t,f

@carte('prunus-avium','canal','ete')
def merisier28():
    Q,t=arbre28(((180,142),(82,222),(280,212)),lambda c,p,a,i,m:fp28(c,p,a,68,21,'ovale',*(KA,KB)[i%2][m%2],crn=.06,pet=13,pc='#c4584e',veins=5),(10,18,26,34),w=10,col='#84666a')
    def f(c):
        for i,q in enumerate(Q):
            for h,j in enumerate((20,31)):
                p=q[j];s=(-1)**h
                for v in range(4):z=p+V(s*(12+v*15),30+(v%2)*13);tige(c,(p,p+V(s*(8+v*7),2),z),1.8,1.5,'#9cb86a');fleur5(c,*z,14,.5,'#e2e4f2','#ffffff',o=-90+v*20,co='#f0dc80')
        for x,y in ((150,368),(168,386),(206,372),(224,390),(188,404)):tige(c,(V(186,326),V((x+186)/2,338),V(x,y-9)),2,1.6,'#94ac5c');boule(c,x,y,10.5,'#c62f3e')
    return t,f

@carte('prunus-cerasifera','ville','aube')
def myrobolan28():
    Q,t=arbre28(((180,128),(76,214),(286,202)),lambda c,p,a,i,m:fp28(c,p,a,46,17,'ovale',*(VP,KB)[i%2][m%2],crn=.05,pet=6,veins=3),(9,17,25,33),w=8,col='#77804f')
    def f(c):
        for i,q in enumerate(Q):
            for h,j in enumerate(range(13,39,4)):z=rayon16(q[j],di(q,j)-(-1)**h*80,19);trait16(c,q[j],z,'#8fa658',1.8);fleur5(c,*z,15,.48,'#e6e6f4','#ffffff',o=-90+h*23,co='#e8c65a');[boule(c,*rayon16(z,v*60,7),1.3,'#e9a23c') for v in range(6)]
        for x,y,k in ((118,356,0),(146,388,1),(214,382,0),(246,350,1),(182,416,0)):trait16(c,V(x,y-13),V(x+(180-x)*.16,y-36),'#8fa658',2.2);fruit28(c,x,y,14.5,('#eeb13c','#c93f4c')[k],sillon=('#c98424','#8f2436')[k])
    return t,f

@carte('koelreutereria-paniculata','ville','crepuscule')
def savonnier28():
    Q,t=arbre28(((180,214),(94,274),(268,264)),lambda c,p,a,i,m:plume28(c,p,a,100 if i or m==99 else 122,4,36 if i==0 else 30,(KA,KB)[i%2][m%2],ratio=.33,crn=.16,k=4),(13,26),w=9)
    def f(c):
        q=tige(c,(V(180,214),V(180,170),V(180,104)),3.4,2,'#b9a954')
        etages27(c,q,3,38,5,62,58,lambda c,e,a:fleur4(c,*e,6.5,.4,'#f0b428','#fbe36c',o=a,co='#d8642e'),ax='#cdbb5e',sous=3,fin=.2)
        for x,y,k in ((110,316,1),(144,346,.9),(216,342,.92),(250,310,1),(180,378,1)):
            p=V(x,y);trait16(c,p,p+V((180-x)*.1,-22),'#a08a4c',2);petale(c,p,90,52*k,19*k,'#c9603a','#e6945a','ovale');petale(c,p,90,50*k,8*k,'#eeb07a','#f8d09a','ovale')
            for s in (-1,1):c.line(s3([p+V(0,6),p+V(s*12*k,24*k),p+V(0,50*k)]),'#9a4428',1.1)
    return t,f

@carte('tilia-platiphyllos','canal','aube')
def tilleul28():
    Q,t=arbre28(((180,150),(82,226),(280,216)),lambda c,p,a,i,m:fp28(c,p,a,76 if i==0 else 66,36 if i==0 else 31,'coeur',*(VP,KA)[i%2][m%2],crn=.05,pet=14,veins=6),(8,16,24,32),w=10,col='#7c6658')
    def f(c):
        for x,y,a in ((140,232,104),(226,238,78),(90,300,100),(276,292,82),(182,306,92)):
            p=V(x,y);petale(c,p,a-12,62,9,'#d9dc98','#f4f4c8','petale');z=rayon16(p,a-4,40);trait16(c,p,z,'#b9bf70',2)
            for v in range(4):
                e=rayon16(z,a+(v-1.5)*36,25);trait16(c,z,e,'#b9bf70',1.5);rayons25(c,*e,9.5,5,.3,'#f0e2a0','#fffbe0');[boule(c,*rayon16(e,g*45,8),1.3,'#eeb840') for g in range(8)]
    return t,f

@carte('betula-pubescens','mur','hiver')
def bouleau28():
    Q,t=arbre28(((180,138),(82,218),(280,208)),lambda c,p,a,i,m:fp28(c,p,a,56 if i==0 else 48,24 if i==0 else 20,'ovale',*(VP,KA)[i%2][m%2],crn=.08,pet=12,veins=5),(8,15,22,29,36),w=11,col='#d9cdb8',fin=.3)
    def f(c):
        for q in Q[:1]:
            for j in range(2,26,4):trait16(c,q[j]-V(4,0),q[j]+V((-1)**j*2,1),'#7a6a60',2)
        for x,y,l in ((120,262,58),(132,266,50),(234,256,58),(246,262,48),(170,316,46)):
            trait16(c,V(x,y-10),V(x,y+4),'#8a7a54',1.8);cylindre27(c,V(x,y),90,l,7.5,(('#a8863c','#e6cc78'),('#8f9a4c','#ccd88c')),n=130)
    return t,f

@carte('equisetum-x-moorei','canal','aube')
def moorei28():
    X=(74,112,150,186,226,262,294);Y=(262,196,234,138,206,170,286);Q=[]
    def t(c):
        for i,(x,y) in enumerate(zip(X,Y)):
            q=tige(c,(V(180+(x-180)*.55,520),V(180+(x-180)*.8,380),V(x,y)),9,7,('#5f9a6a','#74ae7a')[i%2]);Q.append(q)
            for v in (-2,0,2):c.line(s3([z+V(v,0) for z in q]),'#a6d0a0',.9)
            for j in range(4,39,7):
                a=di(q,j);u=unit(r_(a));n=V(-u[1],u[0])
                for d,w,col in ((0,5.4,'#2c2a36'),(6,5.2,'#efe9cc'),(11,5.6,'#2c2a36')):c.line(s3([q[j]+u*d-n*w,q[j]+u*d+n*w]),col,4)
    def f(c):
        for q in Q:
            p=q[39];trait16(c,p,p-V(0,5),'#2c2a36',9);petale(c,p,-90,34,9,'#8a5f3c','#b98a58','ovale')
            for h in range(6):
                for v in (-1,0,1):boule(c,p[0]+v*4.6*(1-.1*h),p[1]-6-h*4.4,2.1,('#e0c27c','#4b3a30')[(h+v)%2])
            petale(c,p-V(0,30),-90,9,2.2,'#2c2a36','#4b3a30','lance')
    return t,f

@carte('aira-multiculmis','ville','crepuscule')
def aira28():
    F=((180,186),(146,214),(216,210),(112,246),(250,240),(82,290),(282,284),(130,300),(232,296));Q=[]
    def f(c):
        for i,q in enumerate(Q):etages27(c,q,23,38,5,44 if i<5 else 34,40,lambda c,e,a:petale(c,e,a,9,2.9,*(('#a07a8c','#e6ccd6'),('#b9a86a','#f0e6b4'))[i%2],'goutte'),sous=3,ax='#cfc0a8',w=1)
    return herbe27(F,Q,w=2,n=19,L=88,R=3,l=46,r=3,noeuds=False),f

@carte('carex-paniculata','canal','ete')
def paniculee28():
    F=((180,166),(112,196),(248,190),(62,262),(300,254),(148,262),(216,258));Q=[]
    def f(c):
        for i,q in enumerate(Q):
            k=1 if i<3 else .78
            for h,j in enumerate((26,29,32,35)):epi27(c,q[j],di(q,j)+(-1)**h*30,30*k,10*k,BRU,n=7,ec=30,w=.4,fin=.6)
            epi27(c,q[38],di(q,38),34*k,11*k,BRU,n=8,ec=30,w=.4,fin=.5)
    b=herbe27(F,Q,w=3.6,n=27,L=235,R=6,noeuds=False,amp=84,l=120)
    def socle(c):
        ell_(c,180,508,58,22,'#6b4a3c')
        for i in range(26):trait16(c,V(128+i*4,502),V(124+i*4.3,524+(i%3)*3),('#8a6248','#a5805c')[i%2],2)
    return socle,b,f

@carte('setaria-parviflora','ville','hiver')
def parviflora28():
    F=((180,182),(108,232),(252,222),(74,312),(290,304),(146,306));Q=[]
    def f(c):
        for i,q in enumerate(Q):k=1 if i==0 else .84;cylindre27(c,q[39],di(q,38),86*k,7.5*k,VE27,n=150,soie=13*k,sc='#d9a13c',sw=1.3,g=2.4)
    return herbe27(F,Q,w=3.2,n=15,L=150,R=4.4),f

@carte('cyperus-flavescens','canal','crepuscule')
def flavescens28():
    F=((180,262),(104,312),(256,304),(72,386),(288,380));Q=[]
    def t(c):
        touffe(c,B0,19,128,4.6,KB,amp=80);Q.extend(pieds(c,F,w=3.6,col='#8fae66'))
        for i,q in enumerate(Q):
            k=1 if i==0 else .78
            for a,l in ((-162,104),(-24,92),(-98,70)):feuille(c,q[39],a,l*k,4.6*k,'epee',*KB[i%2],veins=0,cv=.35 if a>-90 else -.35)
    def f(c):
        for i,q in enumerate(Q):
            k=1 if i==0 else .78
            for a in (-178,-2,-154,-26,-128,-52,-104,-76):epi27(c,rayon16(q[39],a,5),a,44*k,9*k,(('#c79a34','#f6dc78'),('#d9b04a','#fbeaa0')),n=9,ec=28,w=.44,fin=.45)
    return t,f

@carte('alopecurus-geniculatus','canal','aube')
def geniculatus28():
    G=((-1,128,236),(1,132,222),(-1,78,300),(1,80,290),(-1,40,372));Q=[]
    def t(c):
        touffe(c,B0,11,92,5,KA,amp=80)
        for i,(s,d,y) in enumerate(G):
            g=V(180+s*d*.86,486-i*9);a=tige(c,(B0,V(180+s*d*.4,520),g),5,4.4,'#8d9a62');q=tige(c,(g,g+V(s*12,-50),V(180+s*d*.94,y)),4.2,2.6,'#9ab06a');Q.append(q);boule(c,*g,5,'#6d6a48')
            for v in (-1,0,1):trait16(c,g,g+V(v*6,15),'#d8c8a8',1.4)
            feuille(c,g,-90-s*48,88-i*7,6.5,'epee',*KA[i%2],veins=0,cv=-s*.4);feuille(c,q[18],-90+s*38,80-i*6,6.5,'epee',*KA[(i+1)%2],veins=0,cv=s*.5)
    def f(c):
        for i,q in enumerate(Q):k=1-.07*i;cylindre27(c,q[39],di(q,38),80*k,8.5*k,(('#7f9a66','#bcd29c'),('#7c6a8e','#b9a6c6')),n=170,soie=10,sc='#f0e9d0',sw=1);[boule(c,*(rayon16(q[39],di(q,38),(10+h*9)*k)+V((-1)**h*8*k,0)),2.3,('#e8883c','#f4c466')[h%2]) for h in range(8)]
    return t,f

@carte('cotoneaster-spp','mur','nuit')
def cotoneaster28():
    F=((180,140),(70,216),(290,206),(42,330),(318,322));Q=[]
    def t(c):
        Q.extend(rame22(c,F,8,ECO,k=.3))
        for i,q in enumerate(Q):
            for m,j in enumerate(range(8,39,6)):
                for s in (-1,1):
                    l=(66 if i==0 else 54)*(1-.5*j/40)+12;e=rayon16(q[j],di(q,j)+s*52,l);trait16(c,q[j],e,ECO,2.4)
                    for h in range(2):
                        z=q[j]+(e-q[j])*(.38+.38*h)
                        for v in (-1,1):feuille(c,z,di(q,j)+s*52+v*66,15,7,'ovale',*KA[(h+m)%2],veins=1)
                    feuille(c,e,di(q,j)+s*52,17,7.6,'ovale',*KA[m%2],veins=1)
    def f(c):
        for i,q in enumerate(Q):
            for m,j in enumerate(range(8,39,6)):
                s=(-1)**m;z=rayon16(q[j],di(q,j)+s*50,22 if i==0 else 18)
                for v in ((0,),(0,1))[m%2]:y=z+V(v*12,-v*6);boule(c,*y,7.4,'#d8323c');[trait16(c,y+V(0,5.5),y+V(w,8),'#6d1a24',1.1) for w in (-2,2)]
        for x,y in ((140,330),(222,324),(118,270),(246,262)):fleur5(c,x,y,8.5,.46,'#f3c6d4','#fff3f6',co='#c65a7c')
    return t,f

@carte('prunus-persica','canal','aube')
def pecher28():
    Q,t=arbre28(((180,128),(76,214),(286,202)),lambda c,p,a,i,m:feuille(c,p,a,84 if i==0 else 70,11.5,'lance',*(KA,VP)[i%2][m%2],crn=.07,veins=5,cv=.25*(-1)**m),(7,15,23,31,37),w=9,col='#8a5a4e')
    def f(c):
        for i,q in enumerate(Q):
            for h,j in enumerate((20,28,36)):
                z=rayon16(q[j],di(q,j)+(-1)**h*84,15);fleur5(c,*z,22 if i==0 else 19,.47,'#e8689c','#f9b2cc',o=-90+h*21,co='#b02f62')
                for v in range(8):y=rayon16(z,v*45,9);trait16(c,z,y,'#a82a5c',1);boule(c,*y,1.5,'#f6d27a')
        for x,y,r in ((126,344,23),(232,338,24),(176,384,25)):fruit28(c,x,y,r,'#f0a052');ell_(c,x+r*.36,y+r*.1,r*.5,r*.68,'#e46a4c');fruit28(c,x-r*.28,y-r*.1,r*.3,'#f8c888',None);c.line(s3([(x-r*.1,y-r*.95),(x+r*.3,y),(x,y+r*.94)]),'#b8482e',1.9)
    return t,f

def epines28(c,p,n,l,col='#f6ecd0',a0=0):
    for h in range(n):trait16(c,p,rayon16(p,a0+360*h/n,l*(1 if h%2 else .7)),col,1.3)
@carte('cylindropuntia-sp','colline','hiver')
def cholla28():
    S_=(((180,522),-90,112,21),((180,418),-90,104,19),((180,322),-92,96,17),((180,404),-150,96,17),((180,404),-34,98,17),((100,352),-96,92,16),((258,346),-82,96,16),((180,240),-128,66,14),((180,240),-52,66,14),((90,264),-118,52,13),((270,256),-62,52,13))
    def t(c):
        for n,(b,a,l,r) in enumerate(S_):
            b=V(*b);P=[rayon16(b,a,l*u) for u in np.linspace(0,1,24)];n_=unit(r_(a+90));W=[r*min(1,(u*(1-u)*9+.12))**.5 for u in np.linspace(0,1,24)]
            K=(('#4d8a68','#7ab48a'),('#5a9676','#88c096'))[n%2];c.fill(s3([p-n_*w for p,w in zip(P,W)]+[p+n_*w for p,w in list(zip(P,W))[::-1]]),K[0])
            for h in range(int(l/15)):
                for v in (-1,0,1):
                    z=rayon16(b,a,10+h*15+(v%2)*7)+n_*v*r*.62
                    if 10+h*15+(v%2)*7<l-3:petale(c,z-unit(r_(a))*8,a,18,r*.3,*K,'ovale');epines28(c,z,7,9.5,a0=h*20)
    def f(c):
        for x,y,k in ((144,188,1),(216,188,1),(64,216,.82),(296,210,.82),(176,222,.8)):
            soleil(c,x,y,27*k,((11,1,.24,'#b8267c','#ec5cae'),(8,.72,.22,'#d23c92','#f585c6')),(.3,'#d9a83c','#fbe79a'))
        for x,y in ((106,258),(250,252)):ell_(c,x,y,9,12,'#e6c84c');epines28(c,V(x,y-10),5,6,'#fff8d8')
    return t,f

@carte('opuntia-sp','colline','ete')
def oponce28():
    R_=((180,524,-90,122,44),(168,416,-118,112,40),(196,418,-58,114,41),(128,332,-100,100,36),(112,326,-152,84,30),(246,336,-84,104,37),(256,338,-26,80,29),(180,412,-90,122,43))
    def raq(c,i,b,a,l,r):
        K=(('#4b8a5c','#6cab74'),('#5a9a68','#80bc84'))[i%2];b=V(b[0],b[1]);feuille(c,b,a,l,r,'spatule' if 0 else 'petale',K[0],K[1],K[1],veins=0)
        n_=unit(r_(a+90))
        for h in range(5):
            w=r*(.35,.68,.82,.72,.4)[h]
            for v in ((-.55,.55) if h%2 else (-.8,0,.8)):z=rayon16(b,a,l*(.18+.17*h))+n_*v*w*.8;boule(c,*z,1.8,'#e8d8a0');epines28(c,z,3,7.5,a0=-90+h*15)
    def bas(c):[raq(c,i,(x,y),a,l,r) for i,(x,y,a,l,r) in enumerate(R_[:1]+R_[7:])]
    def haut(c):[raq(c,i,(x,y),a,l,r) for i,(x,y,a,l,r) in enumerate(R_[1:3])]
    def cime(c):[raq(c,i,(x,y),a,l,r) for i,(x,y,a,l,r) in enumerate(R_[3:7])]
    def f(c):
        for x,y,a,k in ((180,290,-90,1),(118,234,-100,.9),(252,234,-84,.9)):
            p=V(x,y);petale(c,p+V(0,8),a,30*k,10*k,'#6f9a5c','#93ba78','spatule');z=rayon16(p,a,24*k)
            soleil(c,*z,27*k,((10,1,.27,'#eab01e','#fbe05c'),(7,.7,.25,'#f4c634','#fdee94')),(.28,'#e09a2c','#fff4b0'))
        for x,y,a,g in ((96,240,-112,0),(142,236,-80,1),(226,238,-104,1),(278,242,-66,0),(326,304,-40,0),(40,288,-150,0),(148,316,-110,0)):
            p=V(x,y);petale(c,p+V(0,5),a,31,10.5,*(('#c42f4c','#e8607a'),('#dd7a34','#f4ac62'))[g],'ovale')
            for h in range(4):boule(c,*rayon16(p,a+(-1)**h*12,8+h*5),1.3,'#f8e4b0')
    return bas,haut,cime,f

@carte('sophora-japonica','ville','nuit')
def sophora28():
    Q,t=arbre28(((180,200),(92,262),(270,252)),lambda c,p,a,i,m:plume28(c,p,a,92 if i or m==99 else 116,5,27 if i==0 else 23,(KA,KC)[i%2][m%2],ratio=.36),(12,22,31),w=9,col='#6f8a58')
    def f(c):
        for x,y,k in ((180,200,1),(92,264,.74),(270,254,.74)):
            q=tige(c,(V(x,y),V(x,y-40*k),V(x,y-88*k)),3,2,'#c4c98a')
            etages27(c,q,3,38,5,56*k,56,lambda c,e,a:pois(c,*e,8.5*k,a,('#e9e4b4','#fffde6'),('#d8d290','#f4f0c4')),ax='#c4c98a',sous=2,fin=.25)
        for x,y,n in ((122,318,5),(148,338,4),(214,334,5),(242,312,4),(182,362,4)):
            trait16(c,V(x,y-24),V(x,y),'#8aa05a',2)
            for h in range(n):z=V(x+math.sin(h*1.2)*5,y+h*15);trait16(c,z,z+V(0,13),'#7ea24c',4);ell_(c,*z,6.6,8,'#93b85c');ell_(c,z[0]-2,z[1]-2.5,2,2.6,'#d2e6a0')
    return t,f

@carte('brachypodium-phoenicoides','canal','crepuscule')
def phenicie28():
    F=((180,130),(104,190),(256,180),(62,276),(300,268));Q=[]
    def f(c):
        for i,q in enumerate(Q):
            k=1 if i==0 else .8
            for h,j in enumerate(range(20,40,4)):s=(-1)**h;epi27(c,q[j],di(q,j)+s*16,74*k*(1-.05*h),9*k,(('#b08c48','#e6cc8a'),('#a59a54','#d8d08e')),n=11,ec=18,w=.38,cv=s*.75,fin=.5)
    return herbe27(F,Q,K=(('#6f9a86','#98bca4','#eaf6e6'),('#9a9a5c','#c4c080','#f6f0cc')),w=3.6,n=27,L=185,R=4.2,l=110,r=4),f

@carte('catabrosa-aquatica','canal','hiver')
def catabrosa28():
    F=((180,150),(92,232),(270,222));Q=[]
    def t(c):
        for s in (-1,1):
            z=V(180+s*122,508);q=tige(c,(B0,V(180+s*60,530),z),5,4,'#9a9a68')
            for j in (12,24,36):[trait16(c,q[j],q[j]+V(v*5,13),'#e4d8b8',1.3) for v in (-1,0,1)];feuille(c,q[j],-90+s*36,62,10,'petale',*KA[j%2],veins=0,cv=s*.3)
        Q.extend(pieds(c,F,w=6,col='#8fb076'))
        for i,q in enumerate(Q):
            k=1 if i==0 else .78
            for m,j in enumerate((5,11,18)):s=(-1)**(m+i);feuille(c,q[j],di(q,j)+s*46,112*k,11.5*k,'petale',*(KA,KB)[i%2][m%2],veins=0,cv=s*.35);boule(c,*q[j],4,'#6f8a58')
    def f(c):
        for i,q in enumerate(Q):
            k=1 if i==0 else .8
            for m,j in enumerate(range(21,39,4)):
                s=(-1)**m
                for v,l in ((48,62),(74,48),(100,34)):
                    e=rayon16(q[j],di(q,j)+s*v,l*k*(1-.13*m));trait16(c,q[j],e,'#c0b8c4',1.3)
                    for g in range(4):y=q[j]+(e-q[j])*(.4+.2*g);petale(c,y,di(q,j)+s*v+(-1)**g*34,10.5*k,3.8*k,*(('#7e5a8c','#c6a4d0'),('#8f9a6c','#d4dcae'))[g%2],'petale')
            petale(c,q[39],di(q,38),12,4,'#7e5a8c','#c6a4d0','petale')
    return t,f

@carte('festuca-ovina','colline','aube')
def ovine28():
    F=((180,210),(132,236),(228,230),(92,282),(268,276),(158,290),(206,286));Q=[]
    def f(c):
        for i,q in enumerate(Q):etages27(c,q,26,38,4,30,26,lambda c,e,a:epi27(c,e,a,15,5,(('#8a9a7c','#cdd8b8'),('#9a8a8c','#d8c8c8')),n=4,ec=20,w=.38,ar=4,fin=.6),sous=1)
    def herisson(c):
        rg=R0(5)
        for i in range(74):a=-90+(i*47%74-36.5)*2.25;trait16(c,B0,rayon16(B0,a,rg.uniform(112,158)*(1-.1*abs(a+90)/90)),('#6f9a92','#8fb8aa','#5a867c','#a8ccba')[i%4],2.5)
    b=herbe27(F,Q,w=2.2,n=3,L=70,R=2.4,l=30,r=2.4,noeuds=False)
    return b,herisson,f

@carte('polypogon-viridis','mur','ete')
def viridis28():
    F=((180,172),(96,236),(266,226),(56,330),(304,322));Q=[]
    def f(c):
        for i,q in enumerate(Q):
            k=1 if i==0 else .8;K=(('#8fae5a','#d2e69a'),('#9a8a6c','#dcc8a4')) if i%2==0 else (('#9a6a7c','#d8a8b4'),('#9aae62','#d8e4a0'))
            for m,j in enumerate(range(24,39,3)):
                for s in (-1,1):cylindre27(c,q[j],di(q,j)+s*44,(42-6*m)*k,9*k*(1-.07*m),K,n=46,g=2.7)
            cylindre27(c,q[38],di(q,38),32*k,8*k,K,n=56,g=2.7)
    return herbe27(F,Q,K=KB,w=3.8,n=13,L=130,R=7,l=100,r=7),f

@carte('setaria-viridis-ssp-pycnocoma','ville','crepuscule')
def pycnocoma28():
    F=((166,182),(122,262),(226,248));Q=[]
    def f(c):
        for i,q in enumerate(Q):
            k=1 if i==0 else .8;s=(1,-1,1)[i];a=di(q,38)
            for h in range(7):cylindre27(c,rep(q[39],a,130*k,s*1.5,8+h*11,0),a+(-1)**h*58,15*k,5*k,VE27,n=18,soie=15*k,sc='#d8e0a0',sw=1.1)
            cylindre27(c,q[39],a,130*k,12.5*k,(('#6f9a4c','#b8d484'),('#86ae58','#d2e6a0')),n=300,cv=s*1.5,soie=23*k,sc='#eef0b8',sw=1.2)
    return herbe27(F,Q,w=6.4,n=9,L=140,R=10,l=150,r=12),f

@carte('stipa-caudata','canal','aube')
def stipe28():
    F=((180,134),(110,178),(248,170),(64,252),(298,244));Q=[]
    def f(c):
        for i,q in enumerate(Q):
            k=1 if i==0 else .82
            def grain(c,e,a):
                petale(c,e,a,21*k,3.7*k,'#7a3f30','#b8714e','lance');z=rayon16(e,a,21*k);m=rayon16(z,a,13*k);trait16(c,z,m,'#8f5a40',1.3);trait16(c,m,rayon16(m,a+(34 if a>-90 else -34),19*k),'#c49a6c',1.2)
            etages27(c,q,17,38,5,54*k,26,grain,sous=1,ax='#c6c08c',pend=.05)
    return herbe27(F,Q,w=3.6,n=33,L=220,R=3.6,l=130,r=3.6,amp=66,cv=.35),f

@carte('juglans-nigra','canal','crepuscule')
def noir28():
    Q,t=arbre28(((180,216),(98,278),(264,268)),lambda c,p,a,i,m:plume28(c,p,a,108 if i or m==99 else 140,7,34 if i==0 else 28,(VP,KA)[i%2][m%2],kind='lance',ratio=.25,crn=.06),(14,27),w=11,col='#5f4a48')
    def f(c):
        for x,y,r in ((152,276,21),(186,290,22),(218,270,20),(112,344,17)):
            trait16(c,V(x,y-r),V(x+(180-x)*.14,y-r-20),'#8f9a4c',3);fruit28(c,x,y,r,'#b4bc4c');rg=R0(x)
            for v in range(26):u=rg.uniform(0,6.28);d=r*.84*rg.uniform(0,1)**.5;boule(c,x+d*math.cos(u),y+d*math.sin(u),1.4,('#8a9434','#dce08a')[v%2])
        x,y=180,424;ell_(c,x,y,22,20,'#4a342c')
        for h in range(-4,5):c.line(s3([(x+h*3,y-19+abs(h)*1.5),(x+h*5,y),(x+h*3,y+19-abs(h)*1.5)]),'#8a6450',1.6)
    return t,f

@carte('lamium-purpureum-f-blanche','mur','ete')
def lamier28():
    F=((180,176),(98,262),(264,252));Q=[];K=(('#6fae62','#9ccc84','#eefad8'),('#82bc70','#b2da98','#f6fce4'))
    def t(c):
        Q.extend(pieds(c,F,w=8,col='#9cc07c',k=.4))
        for i,q in enumerate(Q):
            c.line(s3(q),'#d8ecb8',1.6);k=1 if i==0 else .78
            for m,j in enumerate((7,13)):
                for s in (-1,1):fp28(c,q[j],di(q,j)+s*64,50*k,25*k,'coeur',*K[m%2],crn=.08,pet=20*k,veins=4)
            for m,j in enumerate((26,31,36,39)):
                for s in (-1,1):fp28(c,q[j],di(q,j)+s*(96-m*18),(62-m*9)*k,(29-m*4)*k,'coeur',*K[m%2],crn=.08,pet=4,veins=4)
    def f(c):
        for i,q in enumerate(Q):
            k=1 if i==0 else .78
            for m,j in enumerate((28,33,38)):
                for s in (-1,1):
                    for v in (0,1):
                        p=q[j]+V(s*(9+v*17)*k,3+v*6);levres15(c,p,s,(33-3*m-v*4)*k,('#d9dcec','#ffffff'),'#e6eac0')
    return t,f

@carte('lavandula-sp','ville','hiver')
def lavande28():
    F=[(180+d*28,180+abs(d)**1.5*17) for d in range(-4,5)];Q=[]
    G=(('#7f988c','#acc2b0','#f2f8ec'),('#90a89a','#bccebe','#f8fcf0'))
    def t(c):
        for i in range(34):a=-90+(i-16.5)*4.9;feuille(c,B0-V(0,6),a,106+(i*37)%44,5,'lance',*G[i%2],veins=1)
        Q.extend(pieds(c,F,w=3.6,col='#9fb59a',k=.55))
    def f(c):
        for i,q in enumerate(Q):
            a=di(q,38);k=1-.05*abs(i-4);p=q[39]
            for h,d in enumerate((-26,0,11,22,33,44,55)):
                z=rayon16(p,a,d*k);r=(13 if h else 9)*k*(1-.05*h)
                for v in (-2,2,-1,1,0):petale(c,z,a+v*34,r*1.15,r*.36,*(('#5f4aa0','#9a84d8'),('#7460b4','#b8a4ec'))[(h+v)%2],'goutte')
                for v in (-1,1):boule(c,*rayon16(z,a+v*52,r*1.05),2.3*k,'#dcd0fa')
    return t,f

@carte('eucalyptus-sp','ville','braise')
def eucalyptus28():
    Q=[]
    def t(c):
        Q.extend(rame22(c,((180,128),(84,214),(280,202)),9,'#a8786a'))
        for i,q in enumerate(Q):
            for m,j in enumerate((5,10,15,20)):
                for s in (-1,1):feuille(c,q[j],di(q,j)+s*78,(42 if i==0 else 34)*(1-.06*m),(20 if i==0 else 16)*(1-.06*m),'ovale',*GL[(m+(s>0))%2],veins=2)
            for m,j in enumerate((25,29,33,37,39)):
                s=(-1)**m;feuille(c,q[j],90-s*(30+m*9),104 if i==0 else 84,10.5,'lance',*(KC,GL)[m%2][i%2],veins=3,cv=s*.55)
    def f(c):
        for x,y,r in ((180,178,30),(120,226,25),(242,218,25)):
            pompon28(c,V(x,y),r,56,'#fffbe6','#fff6d2','#f4d274',fond='#efe6c4');ell_(c,x,y,7,7,'#b8c89c');boule(c,x,y,3,'#7c9a74')
        for x,y in ((150,262),(162,274),(214,266),(202,278)):petale(c,V(x,y),-90,22,7,'#7ea08c','#aac6ac','petale');petale(c,V(x,y-15),-90,13,6,'#c9b486','#eadcae','goutte')
    return t,f

@carte('plantago-maritima-ssp-serpentina','ville','aube')
def serpentin28():
    F=((180,216),(118,246),(244,238),(70,308),(292,300),(150,300),(212,296));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=3.6,col='#9ab08a',k=.5))
        for i in sorted(range(27),key=lambda i:-abs(i-13)):a=-90+(i-13)*6.6;feuille(c,B0,a,128+(i*29)%50,5.6,'epee',*GL[i%2],veins=0,cv=(.55 if a>-90 else -.55)*abs(a+90)/88)
    def f(c):
        for i,q in enumerate(Q):
            k=1 if i==0 else .84;a=di(q,38);cylindre27(c,q[39],a,88*k,6*k,(('#7f8a5c','#bcc892'),('#94865c','#d0c498')),n=130,g=2.3)
            for h in range(13):
                u=.12+h*.055;z=rayon16(q[39],a,88*k*u);s=(-1)**h;e=rayon16(z,a+s*68,15*k);trait16(c,z,e,'#f6f0cc',1);boule(c,*e,2.4*k,'#f4cc3c')
    return t,f

@carte('aquilegia-sp','ville','nuit')
def ancolie28():
    Q=[]
    def fe(c,b,a,l,K):
        z=rayon16(b,a,l);trait16(c,b,z,K[1],3)
        for d in (-62,62,0):
            p=rayon16(z,a+d,l*.36);trait16(c,z,p,K[1],2)
            for e in (-46,46,0):
                for g in (-16,16,0):petale(c,p,a+d+e+g,l*(.31 if g==0 else .28),l*.095,*K[:2],'spatule')
                trait16(c,p,rayon16(p,a+d+e,l*.21),K[2],1)
    def t(c):
        for s in (-1,1):fe(c,B0,-90+s*62,100,KB[s>0]);fe(c,B0,-90+s*27,132,KA[s>0])
        q=tige(c,(B0,V(174,380),V(184,210)),5.4,3.6,'#8a8a6a');Q.append(q)
        for p,m,e in ((q[39],V(190,120),V(214,164)),(q[24],V(112,250),V(96,262)),(q[28],V(262,212),V(282,252))):Q.append(tige(c,(p,m,e),3.2,2.2,'#8a8a6a'))
        fe(c,q[16],-148,58,KA[0]);fe(c,q[18],-30,58,KB[0])
    def f(c):
        for (x,y),k,(ca,cb) in (((214,164),1.08,('#4a4cae','#8a94e6')),((96,262),.94,('#7a3f94','#b884cc')),((282,252),.94,('#4a4cae','#8a94e6'))):
            p=V(x,y)
            for d in (-2,-1,0,1,2):
                b=p+V(d*9*k,14*k);h=p+V(d*13*k,-24*k-(2-abs(d))*3);q=tige(c,(b,p+V(d*14*k,-10*k),h),9*k,3.4*k,cb if d%2 else ca);s=1 if d>=0 else -1;tige(c,(h,h+V(0,-9*k),h+V(-s*8*k,-7*k)),3.4*k,2.6*k,cb if d%2 else ca)
            for d in (-2,2,-1,1,0):petale(c,p+V(0,4*k),90-d*36,44*k,12*k,ca,cb,'ovale')
            for d in (-1.5,1.5,-.5,.5):petale(c,p+V(d*11*k,10*k),90-d*9,25*k,9*k,'#dfe2f8','#ffffff','petale')
            for v in range(9):z=p+V((v-4)*3*k,(44+(v%3)*5)*k);trait16(c,p+V(0,26*k),z,'#f0e0a0',1.2);boule(c,*z,2.2,'#f4c43c')
    return t,f

@carte('prunus-armeniaca','canal','ete')
def abricotier28():
    Q,t=arbre28(((180,132),(78,214),(284,204)),lambda c,p,a,i,m:fp28(c,p,a,50 if i==0 else 44,27 if i==0 else 23,'coeur',*(KA,VP)[i%2][m%2],crn=.05,pet=17,pc='#cc4a44',veins=5),(7,15,23,31,38),w=10,col='#7c4c44')
    def f(c):
        for i,q in enumerate(Q):
            for h,j in enumerate((19,27,35)):
                z=rayon16(q[j],di(q,j)-(-1)**h*74,16);fleur5(c,*z,18,.52,'#f0cad8','#ffffff',o=-90+h*20,co='#d05a78')
                for v in range(7):y=rayon16(z,v*51,8);trait16(c,z,y,'#e89ab0',1);boule(c,*y,1.4,'#f4d070')
        for x,y,r in ((130,344,18),(166,368,19),(210,362,19),(240,334,18),(186,402,18)):fruit28(c,x,y,r,'#f0922c');ell_(c,x+r*.4,y+r*.12,r*.4,r*.58,'#e26a34');c.line(s3([(x-r*.1,y-r*.95),(x+r*.28,y),(x,y+r*.94)]),'#b8561c',1.8)
    return t,f

@carte('citrus-sp','ville','hiver')
def agrume28():
    Q,t=arbre28(((180,136),(84,218),(276,208)),lambda c,p,a,i,m:fp28(c,p,a,68 if i==0 else 56,23 if i==0 else 19,'ovale',*(KA,VP)[i%2][m%2],pet=12,veins=4),(6,12,18,24,30,36),w=10,col='#6f7a54')
    def f(c):
        for x,y in ((180,166),(114,234),(250,226),(142,196),(218,190)):
            rayons25(c,x,y,21,5,.27,'#e4e4ee','#ffffff','petale',o=-90+x);[trait16(c,V(x,y),rayon16(V(x,y),v*40,8),'#fff6d0',2) for v in range(9)];[boule(c,*rayon16(V(x,y),v*40,8.5),1.8,'#f0b83c') for v in range(9)];boule(c,x,y,3,'#b4cc74')
        for x,y,r in ((124,322,23),(232,318,24)):fruit28(c,x,y,r,'#f08a24');rg=R0(x);[boule(c,x+r*.8*math.cos(v*2.4)*math.sqrt(v/22),y+r*.8*math.sin(v*2.4)*math.sqrt(v/22),1.1,'#f8b868') for v in range(22)];petale(c,V(x,y-r+1),-60,13,4.5,*KA[0][:2],'ovale')
        for x,y,a in ((178,338,90),(196,392,80)):p=V(x,y);petale(c,p,a,54,18,'#e8c02c','#f8e06c','ovale');petale(c,rayon16(p,a,46),a,13,5,'#e8c02c','#f8e06c','goutte')
    return t,f

@carte('taxus-baccata','canal','braise')
def if28():
    F=((180,112),(104,176),(256,168),(56,272),(304,264));Q=[]
    def t(c):
        Q.extend(rame22(c,F,11,'#8a4c3c',k=.34,fin=.3))
        def rang(q,a,b,l,n):
            for h,u in enumerate(np.linspace(a,b,n)):
                j=int(u);p=q[j]+(q[min(39,j+1)]-q[j])*(u-j);d=di(q,j);g=l*(1-.45*h/n)
                for s in (-1,1):petale(c,p,d+s*62,g,2.9,('#1f5a48','#2c6c52')[h%2],('#3f8a62','#57a070')[h%2],'lance')
            petale(c,q[39],di(q,39),l*.6,2.9,'#3f8a62','#6cb47c','lance')
        for i,q in enumerate(Q):
            for m,j in enumerate((9,17,25) if i<3 else (14,25)):
                for s in (-1,1):e=rayon16(q[j],di(q,j)+s*48,70-m*12);z=tige(c,(q[j],rayon16(q[j],di(q,j)+s*36,36),e),3.4,1.8,'#8a4c3c');rang(z,6,38,19,15)
            rang(q,8,39,24,26)
    def f(c):
        for x,y in ((146,236),(212,228),(112,262),(250,254),(166,312),(204,322),(84,324),(284,316),(180,182),(236,346),(128,350)):
            boule(c,x,y,9.5,'#e0333c');ell_(c,x,y+3.4,5,4.4,'#8a1c28');ell_(c,x,y+3.8,3.2,3,'#3c4a30')
    return t,f

if __name__=='__main__':
    from multiprocessing import Pool
    cv2.setNumThreads(1)
    with Pool() as pool:pool.map(rendre,sys.argv[1:] or list(RECETTES),chunksize=1)
