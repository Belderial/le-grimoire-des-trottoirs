"""Lot 20. Dessins des cartes, sur le modele d'atelier/modele_dessin.py."""
import plantes19
from plantes19 import *

RECETTES=plantes19.RECETTES
RECETTES.clear()

BLANC=('#f4ecf2','#fffef8','#fff3cc')
SAUGE=(('#7fa396','#b2ccb8','#f2f9e6'),('#90b0a0','#c3d8c4','#fbfdee'))
GLAUQUE=(('#5f9c94','#93c6b6','#ecfaf0'),('#4f8b85','#80b5a8','#dcf0e6'))

def ombelle20(c,b,x,y,r,n=21,plat=.4,rr=.17,cols=BLANC,ax='#afc47c',pend=0):
    """Rayons depuis b, une ombellule au bout de chacun. pend : longues bractéoles pendantes."""
    for i in range(n):
        u=math.sqrt((i+.5)/n);p=V(x+r*u*math.cos(i*2.4),y+r*plat*u*math.sin(i*2.4))
        trait16(c,b,p,ax,1.7)
        if pend:
            for d in (-13,0,13):petale(c,p,90+d,pend,2.2,'#6fa457','#b4d67e','lance')
        noeud15(c,p,r*rr,11,cols)

def composee20(c,b,a,L,l,K,n=3,kind='ovale',ratio=.46,**k):
    """Feuille deux fois divisée : un axe, et des plumes dessus."""
    z=rayon16(b,a,L);trait16(c,b,z,K[1],3)
    for i in range(n):
        p=b+(z-b)*(.34+.58*i/n)
        for d in (-1,1):pinnee(c,p,a+d*58,l*(1-.2*i),2,l*.32,*K,kind=kind,ratio=ratio,**k)
    pinnee(c,z,a,l*.8,2,l*.34,*K,kind=kind,ratio=ratio,**k)

@carte('fallopia-aubertii','mur','ete')
def aubert20():
    Q=[]
    def t(c):
        for P in ((B0,(20,410),(330,300),(150,104)),((214,522),(350,420),(200,330),(290,196)),((140,522),(10,440),(120,360),(62,240))):
            Q.append(tige(c,P,6,3,'#b0785f'))
        for i,q in enumerate(Q):
            for n,j in enumerate(range(4,36,5)):
                a=-90+(-1)**(n+i)*72;z=rayon16(q[j],a,15)
                feuille(c,z,a,64-n*3,24-n,'coeur',*KA[n%2],pet=q[j],veins=3)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((15,25,33,39)):
                p=q[j];a=(-60 if (n+i)%2 else -120)
                for d in (-34,0,30):
                    L=78-8*n;z=rayon16(p,a+d,L);trait16(c,p,z,'#d4dfae',1.8)
                    for h in range(9):
                        u=rayon16(p,a+d,L*(.25+h*.09))+V((-1)**h*6,3)
                        for w in (20,92,160):petale(c,u,w+h*31,9.5,3.8,'#eef0dc','#fffef6','petale')
    return t,f

@carte('allium-longispathum','canal','aube')
def spathe20():
    F=((186,196,1),(92,276,.72),(276,284,.7))
    def t(c):
        for d,a,l in ((-8,-122,210),(9,-60,214),(-4,-106,250),(6,-74,236)):feuille(c,(180+d,522),a,l,3.6,'epee',*KC[d%2],veins=0,cv=(a+90)*.013)
        for x,y,k in F:tige(c,(B0,(180+(x-180)*.3,400),(x,y)),5,4,'#86ad7c')
    def f(c):
        for x,y,k in F:
            p=V(x,y)
            petale(c,p,-119,150*k,9*k,'#a7bd78','#e1e8ad','goutte',cv=.25);petale(c,p,-52,104*k,9*k,'#9db572','#d6e0a0','goutte',cv=-.3)
            for i in range(30):
                a=-90+(i-14.5)*9.6;far=abs(a+90)>62
                L=(58+(i*7)%15)*k;z=rayon16(p,a,L)
                if far:z=z+V(0,26*k)
                tige(c,(p,rayon16(p,a,L*.75),z),1.5,1.2,'#b4b67e')
                b=90 if far else a
                for d in (-22,0,22):petale(c,z,b+d,17*k,4.6*k,'#c9a08c','#f4e6cf','petale')
                trait16(c,z,rayon16(z,b,20*k),'#f8e39a',1.4)
    return t,f

@carte('gnaphalium-coarctatum','ville','hiver')
def cotonniere20():
    F=((180,150),(104,262),(258,250));Q=[]
    def t(c):
        for i,a in enumerate((-168,-12,-150,-30,-131,-49)):
            feuille(c,B0,a,116,17,'spatule','#dfe7dc','#fbfcf4','#ffffff',veins=0,cv=(a+90)*-.004)
            feuille(c,rayon16(B0,a-4,3),a+(5 if a<-90 else -5),110,15,'spatule',*KA[i%2],veins=0,cv=(a+90)*-.004)
        Q.extend(pieds(c,F,w=7,col='#dfe5d4'))
        for i,q in enumerate(Q):alt(c,q,(4,9,14,19,24),74 if not i else 50,11,'spatule',KA,ec=50,veins=0)
    def f(c):
        for i,q in enumerate(Q):
            for j in range(20,40):
                p=q[j]+V((-1)**j*(13-(j-20)*.4),0);a=-90+(-1)**j*28
                if j%5==0:petale(c,q[j],-90+(-1)**j*58,42,6,'#5b9358','#9ac27c','spatule')
                for d in (-16,0,16):petale(c,p,a+d,18,5,'#8b6446','#c9a06d','ovale')
                noeud15(c,rayon16(p,a,15),4,5,('#f3d9a6','#a8576a'))
                ell_(c,p[0],p[1]+2,5,4,'#f5f5ea')
    return t,f

@carte('panicum-virgatum','ville','crepuscule')
def panic20():
    Q=[]
    def t(c):
        touffe(c,B0,17,236,6,(KC[0],KC[1]),amp=66)
        for x,y in ((182,122),(98,206),(268,190)):Q.append(chaume(c,[B0,(180+(x-180)*.4,330),(x,y)],5,noeuds=(.28,.5),R=6,L=130,cols=H2))
    def f(c):
        def grain(c,p,a):
            trait16(c,p,rayon16(p,a,9),'#d4bd98',1.1);petale(c,rayon16(p,a,7),a,10,3.1,'#9c5d78','#e0a2a8','ovale')
        for i,q in enumerate(Q):panicule(c,q,20,39,2,94-20*bool(i),54,grain,'#cdb78e',n=(1,.82,.64,.46,.3))
    return t,f

@carte('aethusa-cynapium','ville','nuit')
def petitecigue20():
    F=((180,140,66),(92,236,45),(272,222,46));Q=[]
    def t(c):
        Q.extend(pieds(c,[(x,y+r*.62) for x,y,r in F],w=6,col='#7fa57a'))
        for i,j,d,L in ((0,5,-1,82),(0,10,1,82),(0,18,-1,64),(0,25,1,54),(1,24,-1,40),(2,24,1,40)):
            composee20(c,Q[i][j],-90+d*60,L,L*.62,KE[i%2],3,'lance',.3,crn=.3,k=3)
    def f(c):
        for x,y,r in F:ombelle20(c,V(x,y+r*.62),x,y,r,15,.34,.17,pend=34*r/60)
    return t,f

@carte('heracleum-sphondylium','canal','braise')
def berce20():
    F=((182,136,92),(84,258,54),(284,246,52));Q=[]
    def t(c):
        Q.extend(pieds(c,[(x,y+r*.55) for x,y,r in F],w=12,col='#8fae74'))
        for q in Q:poils(c,q,34,7,'#f0f3cf',1.4)
        for b,a,L in ((Q[0][5],-152,112),(Q[0][9],-26,112),(Q[0][20],-140,70),(Q[0][23],-42,68)):
            z=rayon16(b,a,L*.62);trait16(c,b,z,'#8fae74',5)
            for m,t_ in ((0,.5),(1,1)):
                p=b+(z-b)*t_
                for d in (-1,1):feuille(c,p,a+d*66,L*(.62-.06*m),L*.25,'obier',*KA[m],crn=.16,k=6,veins=4)
            feuille(c,z,a,L*.72,L*.37,'obier',*KA[0],crn=.16,k=6,veins=5)
    def f(c):
        for x,y,r in F:
            b=V(x,y+r*.55);ombelle20(c,b,x,y,r,19,.34,.17)
            for i in range(12):                     # les fleurs du bord ont de grands pétales inégaux
                a=i*30;p=V(x+r*1.0*math.cos(r_(a)),y+r*.36*math.sin(r_(a)))
                for d in (-20,20):petale(c,p,a+d,r*.17,r*.055,'#f2e6ee','#fffdf8','petale')
    return t,f

@carte('angelica-sylvestris','canal','crepuscule')
def angelique20():
    F=((180,146,74),(84,232,50),(278,222,52));Q=[]
    def t(c):
        Q.extend(pieds(c,[(x,y+r*.86) for x,y,r in F],w=12,col='#9a6c86'))
        for j,d in ((8,-1),(14,1),(23,-1),(27,1)):
            p=Q[0][j];a=-90+d*54
            composee20(c,rayon16(p,a,12),a,112-j*1.7,68-j,KA[j%2],3,'ovale',.5,crn=.11,k=8)
            petale(c,p+V(0,14),-90+d*26,50,15,'#8fa86c','#cbb7a0','ovale')
    def f(c):
        for x,y,r in F:
            b=V(x,y+r*.86)
            for i in range(29):
                a=-90+(i-14)*6.1;u=r*(1.24-.08*(i%3));p=rayon16(b,a,u);trait16(c,b,p,'#b9a58c',1.8)
                noeud15(c,p,r*.125,10,('#f0d3dc','#fff7f2','#e8b9c8'))
            for i in range(17):
                a=-90+(i-8)*8;[noeud15(c,rayon16(b,a*.95-4.5,r*w),r*.115,9,('#f6dfe4','#fffaf4')) for w in (.66,.84,1.0)]
    return t,f

@carte('scandix-pecten-veneris','colline','aube')
def peigne20():
    F=((180,262),(92,318),(266,306),(140,214),(226,210));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=4.6,col='#8db06c'))
        for i,q in enumerate(Q):
            for j,d in ((7,-1),(14,1),(22,-1),(29,1)):
                if i>2 and j<20:continue
                composee20(c,q[j],-90+d*62,66-j*.6,40-j*.3,KV[(i+j)%2],4,'lance',.2)
    def f(c):
        for i,q in enumerate(Q):
            p=q[39]
            if i in (0,3,4):
                for n,d in enumerate((-25,-15,-5,5,15,25)):
                    a=-90+d;z=rayon16(p,a,26);L=92+(n%3)*9
                    petale(c,z,a,L,3,'#6f9a4a','#c6d987','epee');petale(c,z,a,25,5,'#5e8b46','#a7c76d','lance')
                    trait16(c,p,z,'#9dba72',2)
            else:
                for d in (-46,-16,16,46):
                    z=rayon16(p,-90+d,30);trait16(c,p,z,'#9dba72',2)
                    for h in (0,62,132,205,286):petale(c,z,h-90,13 if h<140 else 9,4.6,'#ece8f0','#fffefa','petale')
                    boule(c,*z,3,'#e6e9a0')
    return t,f

@carte('nerium-oleander','ville','nuit')
def oleandre20():
    F=((180,178),(98,268),(262,254));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=8,col='#9c8a72'))
        for i,q in enumerate(Q):
            for n,j in enumerate((5,12,19,26,33)):
                for d in (-58,58,-20 if n%2 else 20):
                    feuille(c,q[j],-90+d,(118-n*7)*(1 if not i else .78),11,'lance',*KE[(n+(d>0))%2],veins=0)
    def f(c):
        for i,(x,y) in enumerate(F):
            for dx,dy,r in ((-33,-10,25),(33,-12,25),(0,-42,27),(0,6,30)):
                k=1 if not i else .78;p=V(x+dx*k,y+dy*k)
                fleur5(c,*p,r*k,.5,'#e0568e','#ffa5c3',o=-90+dx,kind='tronque',co='#b92f6c',cr=.2)
                for a in range(0,360,45):trait16(c,p,rayon16(p,a,r*k*.38),'#ffe3ea',2)
            for d in (-62,-120):petale(c,(x,y-50*(1 if not i else .78)),d,27,4.5,'#c6386f','#f287ad','goutte')
    return t,f

@carte('asparagus-officinalis','colline','ete')
def asperge20():
    Q=[]
    def t(c):
        q=tige(c,(B0,(150,330),(192,92)),7,2.4,'#7fa970');Q.append(q)
        for n,j in enumerate(range(7,38,3)):
            a=-90+(-1)**n*(66-j*.5);L=150-j*2.9;z=rayon16(q[j],a,L);r=tige(c,(q[j],rayon16(q[j],a-(-1)**n*16,L*.55),z),2.6,1.2,'#86b178');Q.append(r)
            petale(c,q[j],a,9,3,'#c9b98a','#f1e6bd','goutte')
            for h in range(4,40,4):
                for d in (-46,-14,18,50):trait16(c,r[h],rayon16(r[h],a+d,19-h*.14),('#5fa071','#8cc48a','#4b8a62','#a9d79a')[(h//4+d)%4],1.7)
        for x,h in ((112,70),(248,84)):                # deux turions, comme au printemps
            p=V(x,520);petale(c,p+V(0,4),-90,h,9,'#7a9c62','#b9cf8d','ovale')
            for m in range(4):petale(c,p+V((-1)**m*3,-h*(.2+.18*m)),-90+(-1)**m*12,17,5,'#8b6a8c','#c2a0b4','goutte')
    def f(c):
        for n,r in enumerate(Q[1:]):
            for j in (13,27):
                p=r[j]+V(0,15);trait16(c,r[j],p,'#9dbb7a',1.5)
                boule(c,*p,7.4 if n%3 else 6,'#d8342c' if (n+j)%3 else '#ef6a3a')
    return t,f

@carte('calendula-officinalis','ville','aube')
def soucijardin20():
    F=((180,166,52),(88,262,40),(272,250,42))
    Q,t=tiges15(F,KV,7,'#98b474','spatule',100,19,(4,10,16,23,30),ec=56,veins=2)
    def f(c):
        for x,y,r in F:
            for a in range(0,360,24):petale(c,(x,y),a,r*.62,r*.07,'#5f9250','#a5c673','lance')
            soleil(c,x,y,r,((26,1,.105,'#ef7d16','#ffae3a'),(22,.78,.1,'#f79226','#ffc457'),(16,.55,.09,'#ffa63a','#ffd983')),(.27,'#a8541c','#f0a03a'),'tronque')
    return t,f

@carte('helianthus-tuberosus','canal','ete')
def topinambour20():
    F=((180,134,48),(84,212,38),(276,204,39))
    Q,t=tiges15(F,KA,8,'#a1876a','ovale',98,27,(5,12,19,26),True,crn=.07,k=10,ec=66)
    def bas(c):
        t(c)
        for dx,dy,r in ((-44,-22,13),(38,-20,15),(66,-16,10),(-70,-15,9)):       # les tubercules, au pied
            ell_(c,180+dx,520+dy,r*1.25,r*.8,'#b9808a');ell_(c,177+dx,517+dy,r*.8,r*.4,'#dba6a6')
            boule(c,180+dx+r,514+dy,r*.33,'#c98f93')
    def f(c):
        for x,y,r in F:
            soleil(c,x,y,r,((13,1,.155,'#f2b41c','#ffe04e'),))
            noeud15(c,(x,y),r*.27,26,('#c8861e','#f2b937','#8e6a24'))
    return bas,f

@carte('helianthus-annuus','colline','ete')
def tournesol20():
    def t(c):
        q=tige(c,(B0,(172,360),(184,196)),13,10,'#8faa64');poils(c,q,40,6)
        for n,j in enumerate((6,13,20,27,34)):
            for d in ((-1,1) if n<2 else ((-1)**n,)):
                a=-90+d*(74-n*4);z=rayon16(q[j],a,38-n*3);feuille(c,z,a+d*14,112-n*13,48-n*6,'coeur',*KA[(n+(d>0))%2],pet=q[j],crn=.05,k=9,veins=5)
    def f(c):
        x,y=184,182
        for a in range(0,360,20):petale(c,(x,y),a,66,13,'#5f9250','#9cc06c','lance')
        soleil(c,x,y,98,((21,1,.13,'#eba414','#ffd23e'),(21,.88,.12,'#f6b820','#ffe468')))
        c.circ((x*S,y*S),47*S,'#5a3320')
        for i in range(130):
            r=45*math.sqrt((i+.5)/130);p=V(x+r*math.cos(i*2.39996),y+r*math.sin(i*2.39996));boule(c,*p,3.2,('#8c5426','#6c3c20','#b87932')[i%3] if r<35 else '#efb03a')
    return t,f

@carte('cynoglossum-creticum','colline','braise')
def cynoglosse20():
    Q,t=tiges15(((176,196),(92,282),(266,270)),SAUGE,7,'#a8b898','lance',104,19,(3,8,14,20,27),ec=52,veins=2)
    def f(c):
        for i,q in enumerate(Q):
            poils(c,q,44,6,'#fbfdee',1.3);d=-1 if i==1 else 1;k=1 if not i else .8;p=q[39]
            for s_ in (-d,d):
                z=p
                for j in range(9):
                    e=p+V(s_*(10+j*10.5)*k,(-52*math.sin(j*.36)+(9 if s_==d else 22))*k);trait16(c,z,e,'#9fb08c',4);z=e
                    if s_==d:
                        fleur5(c,e[0],e[1],13*k,.5,'#8fa0dd','#cfd9fb',o=j*20,co='#a9446f',cr=.24,nerv='#5660b4')
                    elif j%2:
                        for h in ((-6,2),(6,2),(0,-6),(0,8)):
                            g=e+V(*h)*k;boule(c,*g,7*k,'#a5bd72')
                            for a in range(0,360,60):trait16(c,rayon16(g,a,5*k),rayon16(g,a,10*k),'#e7edb5',1.3)
    return t,f

@carte('barbarea-vulgaris','canal','hiver')
def barbaree20():
    F=((180,132),(96,214),(266,206),(62,300),(304,296));Q=[]
    def t(c):
        for i,a in enumerate((-160,-20,-140,-40)):
            z=rayon16(B0,a,66);trait16(c,B0,z,'#7ea566',5);feuille(c,z,a,58,29,'ovale',*KE[i%2],veins=4)
            for m in (.42,.72):
                for d in (-1,1):feuille(c,B0+(z-B0)*m,a+d*68,18,6.5,'ovale',*KE[i%2],veins=1)
        Q.extend(pieds(c,F,w=6))
        for i,q in enumerate(Q):alt(c,q,(7,13,19,25) if i<3 else (21,27),62 if i<3 else 42,22 if i<3 else 15,'spatule',KE,ec=54,crn=.17,k=5,veins=3)
    def f(c):
        for i,q in enumerate(Q):
            for j in range(26,34):
                a=-90+(-1)**j*38;petale(c,q[j],a,31,2.7,'#8cab4b','#ccd97d','lance')
            for m in range(20):
                w=math.sqrt((m+.5)/20);p=q[39]+V(26*w*math.cos(m*2.4),22*w*math.sin(m*2.4))*(1 if i<3 else .76)
                if w>.3:croix(c,*p,8.6,*OR15,o=m*17)
                else:boule(c,*p,5,'#cfd34f')
    return t,f

@carte('brassica-nigra','ville','ete')
def moutardenoire20():
    F=((184,110),(104,178),(262,168),(56,262),(310,254));Q=[]
    def t(c):
        for i,a in enumerate((-158,-22,-136,-44)):feuille(c,rayon16(B0,a,16),a,128,33,'senecon',*KA[i%2],pet=B0,crn=.1,k=7,veins=4)
        Q.extend(pieds(c,F,w=6,col='#8fa96f'))
        for i,q in enumerate(Q):alt(c,q,(7,12,17) if i<3 else (20,),76 if i<3 else 50,13,'lance',KA,ec=58,crn=.1,veins=2)
    def f(c):
        for i,q in enumerate(Q):
            for j in range(18,35):
                d=(-1)**j;p=q[j]+V(d*5,0);trait16(c,q[j],p,'#a8b565',2);petale(c,p,di(q,j)+d*3,23,3.2,'#7f9a45','#c9d47c','lance')
            for m in range(14):
                w=math.sqrt((m+.5)/14);p=q[39]+V(22*w*math.cos(m*2.4),20*w*math.sin(m*2.4));croix(c,*p,10,*OR15,o=m*23)
            noeud15(c,q[39],7,7,('#cddb62','#a9bf4c'))
    return t,f

@carte('isatis-tinctoria','colline','crepuscule')
def pastel20():
    Q=[]
    def t(c):
        for i,a in enumerate((-164,-16,-146,-34)):feuille(c,B0,a,116,15,'lance',*GLAUQUE[i%2],veins=2)
        Q.append(tige(c,(B0,(180,330),(180,132)),9,4,'#9bb98d'));q=Q[0]
        for n,j in enumerate((4,8,12,16,20)):
            d=(-1)**n;feuille(c,q[j],-90+d*46,90-n*6,15,'fleche',*GLAUQUE[n%2],veins=2)
        for x,y,j in ((84,196,22),(276,190,23),(122,138,28),(238,134,29),(60,272,18),(302,264,19)):Q.append(tige(c,(q[j],(q[j]+V(x,y))/2+V(0,16),(x,y)),4,2.4,'#9bb98d'))
    def f(c):
        for i,q in enumerate(Q):
            bas=i>4
            for j in range(12 if i else 32,40,2):
                for d in (-1,1):
                    z=q[j]+V(d*(21-j*.3),-5 if not bas else 7);trait16(c,q[j],z,'#a9bd75',1.5)
                    if bas or j<20:petale(c,z,90+d*9,26,6,'#6e4a56','#a87a72','spatule')
                    else:
                        for h in (-7,0,7):croix(c,z[0]+d*h,z[1]-abs(h),6.6,*OR15,o=j*19)
            if not bas:
                for m in range(13):w=17*math.sqrt(m/13);croix(c,q[39][0]+w*math.cos(m*2.4),q[39][1]+w*math.sin(m*2.4),6.6,*OR15,o=m*29)
    return t,f

@carte('legousia-speculum-veneris','colline','hiver')
def miroir20():
    F=((180,196,34),(108,262,28),(252,254,29),(70,350,24),(292,342,24),(196,312,26))
    Q,t=tiges15(F,KV,4.4,'#9aa873','lance',52,10,(6,12,18,24,31),ec=58,veins=1,crn=.06)
    def f(c):
        for i,(x,y,r) in enumerate(F):
            for a in range(-90,270,72):petale(c,(x,y),a+36,r*1.22,2.9,'#5b9053','#a9cb7b','lance')
            fleur5(c,x,y,r,.62,'#6a2fa6','#a866dc',o=-90+i*9,co='#fbf7ff',cr=.25,nerv='#4b1f85')
            trait16(c,(x,y),(x,y-r*.3),'#f3e6a4',3)
    return t,f

@carte('lonicera-japonica','mur','nuit')
def japon20():
    Q=[]
    def t(c):
        for P in ((B0,(30,400),(310,300),(184,112)),((220,522),(350,410),(190,330),(286,206)),((130,522),(10,430),(130,340),(70,226))):Q.append(tige(c,P,6,3,'#a86f58'))
        for i,q in enumerate(Q):
            poils(c,q,30,4,'#f0e0c0',1.1)
            paires(c,q,range(3,37,6),62,22,'ovale',KA,ec=72,dl=.03,veins=3)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((15,27,38)):
                p=q[j]
                for d,cols in ((-1,('#f3eee4','#fffef6')),(1,('#e9b548','#ffe391'))):
                    a=-90+d*36;k=1-.07*n;z=rayon16(p,a,44*k);tige(c,(p,rayon16(p,a+d*9,24*k),z),3,5.5,cols[1])
                    petale(c,z,a-d*50,31*k,10*k,*cols,'petale');petale(c,z,a+d*72,29*k,4.4*k,*cols,'lance')
                    for h in (-26,-9,8,25):
                        e=rayon16(z,a+h,31*k);trait16(c,z,e,cols[1],1.5);boule(c,*e,2.4,'#d99a3a')
                if n==0:boule(c,p[0]+13,p[1]+11,7,'#2d2536');boule(c,p[0]-11,p[1]+12,7,'#3b3048')
    return t,f

@carte('lychnis-coronaria','ville','crepuscule')
def coquelourde20():
    F=((180,136,33),(100,206,28),(262,198,29),(66,300,23),(300,292,23));Q=[]
    def t(c):
        for i,a in enumerate((-166,-14,-148,-32,-128,-52)):feuille(c,B0,a,126,21,'spatule',*SAUGE[i%2],veins=2)
        Q.extend(pieds(c,F,w=6,col='#c6d3be'))
        for i,q in enumerate(Q):paires(c,q,(9,17,25) if i<3 else (26,),54 if i<3 else 36,11,'lance',SAUGE,ec=46,veins=1)
    def f(c):
        for i,(x,y,r) in enumerate(F):
            petale(c,(x,y+r*.9),-90,r*.9,r*.24,'#9db5a0','#dfe9d6','ovale')
            fleur5(c,x,y,r,.58,'#b3135f','#ec3f8f',o=-90+i*13,kind='petale',co='#ffd7e6',cr=.13)
            for a in range(0,360,36):petale(c,(x,y),a,r*.27,r*.05,'#f27fb0','#ffc4dc','lance')
        petale(c,Q[0][27],-62,30,7,'#9db5a0','#dfe9d6','ovale')
    return t,f

@carte('euphorbia-characias','mur','braise')
def garrigues20():
    F=((180,142),(98,214),(264,204));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=11,col='#b06f62'))
        for i,q in enumerate(Q):
            for n,j in enumerate(range(5,24,2)):
                for d in (-1,1):feuille(c,q[j],-90+d*(88-n*3)+(n%3)*5,76-n*1.6-16*bool(i),7.5,'lance',*GLAUQUE[(n+(d>0))%2],veins=0,cv=d*.2)
    def f(c):
        for i,q in enumerate(Q):
            R=42 if not i else 33;L=118 if not i else 92
            for rang in range(9):                  # une colonne serrée, plus étroite en haut
                w=R*(1-.07*rang);n=4 if rang<6 else 3
                for m in range(n):
                    p=q[39]+V(w*(m-(n-1)/2)*.62+(rang%2)*6-3,L*(1-rang/8)*.85-14)
                    ell_(c,p[0],p[1],11.5,9,'#9db548');ell_(c,p[0],p[1]-1,9,6.6,'#dbe680')
                    for d in (-4,0,4):boule(c,p[0]+d,p[1]-1-abs(d)*.3,2.1,'#6b2436','#b96b74')
    return t,f

@carte('euphorbia-cyparissias','colline','nuit')
def cypres20():
    F=((180,214),(112,262),(248,254),(66,330),(300,322));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=5,col='#a8b072'))
        for i,q in enumerate(Q):
            for n,j in enumerate(range(6,36)):
                d=(-1)**n;petale(c,q[j],-90+d*(66-(n%3)*13),34-n*.25,2.3,*(('#3f8a5c','#86c080') if n%3 else ('#5fa060','#b4d888')),'lance')
    def f(c):
        for i,q in enumerate(Q):
            p=q[39];k=1 if not i else .84
            for a in range(-162,-10,24):
                z=rayon16(p,a,38*k);trait16(c,p,z,'#b6bf6c',2)
                for e in (z,rayon16(z,a-34,19*k),rayon16(z,a+34,19*k)):
                    trait16(c,z,e,'#b6bf6c',1.5)
                    for d in (-52,52):petale(c,e,a+d,11*k,6.5*k,'#d5c52e','#f7ee78','ovale')
                    for d in (-3,3):boule(c,e[0]+d,e[1],2.3,'#e6962e')
    return t,f

@carte('ononis-spinosa','colline','ete')
def bugrane20():
    F=((180,166),(94,246),(266,236));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#a5695a'))
        for i,q in enumerate(Q):
            poils(c,q,40,4)
            for n,j in enumerate(range(4,37,4)):
                d=(-1)**n;p=q[j];a=-90+d*62
                trefle(c,rayon16(p,a,12),a,31-n,8,KA[n%2],p,ec=50,kind='lance',crn=.05,k=9,veins=2)
                e=rayon16(p,-90-d*64,30);tige(c,(p,(p+e)/2,e),3.4,.7,'#d9c08a')
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((17,23,29,34,39)):
                p=q[j]+V((-1)**n*(19-n*3.5),-4);pois(c,*p,25-4*bool(i)-n,-90+(-1)**n*24,('#d0588f','#f7a5c6'),('#f2dbe4','#fffafa'),'#a43567')
    return t,f

@carte('colutea-arborescens','colline','braise')
def baguenaudier20():
    Q=[]
    def t(c):
        for P in ((B0,(160,350),(186,110)),((188,470),(70,380),(74,206)),((184,450),(300,360),(288,186))):Q.append(tige(c,P,9,4,'#a08468'))
        for i,q in enumerate(Q):
            for n,j in enumerate((8,16,24,32,38)):
                if i and n<1:continue
                pinnee(c,q[j],-90+(-1)**(n+i)*60,82-n*5,5,21,*KE[n%2],kind='spatule',ratio=.5,tk=1)
    def f(c):
        for i,q in enumerate(Q):
            for j,d in ((14,1),(27,-1)):
                p=q[j];z=p+V(d*26,24);tige(c,(p,p+V(d*20,2),z),2.4,1.8,'#c3a077')
                k=1 if not i else .84
                feuille(c,z,90-d*22,76*k,22*k,'ovale','#b9655c','#e9a88a','#f8dcb9',veins=0,cv=d*.5);petale(c,z+V(d*3,8),90-d*12,38*k,5,'#f0c4a4','#fbe5c8','ovale',cv=d*.3)
            p=q[36]
            for d in (-1,0,1):
                e=p+V(d*25,-18-10*(d==0));trait16(c,p,e,'#aeb771',2);pois(c,*e,18,-90+d*26,('#eda91c','#ffe058'),('#e5921c','#ffc53e'),'#b4552a')
    return t,f

@carte('securigera-varia','canal','nuit')
def coronille20():
    F=((180,176),(88,258),(270,246),(208,330));Q=[]
    def t(c):
        for i,(x,y) in enumerate(F):Q.append(tige(c,(B0,(180+(x-180)*1.1,440),(x,y+20)),4.6,3,'#8fb078'))
        for i,q in enumerate(Q):
            for n,j in enumerate((7,15,23)):
                if i==3 and n<2:continue
                pinnee(c,q[j],-90+(-1)**(n+i)*66,98-n*8,8,15,*KA[n%2],kind='ovale',ratio=.38,tk=1)
    def f(c):
        for i,(x,y) in enumerate(F):
            k=1 if not i else .8
            for n in range(11):
                a=-90+(n-5)*29;p=rayon16((x,y),a,19*k);petale(c,p,a-7,29*k,8*k,'#d879ad','#f7bcd8','petale');petale(c,p,a+9,27*k,6*k,'#f2e3f0','#fffcff','petale');petale(c,p,a+2,20*k,3.4*k,'#7b3a80','#b070b4','lance')
            noeud15(c,(x,y),13*k,8,('#a8c176','#d5df9c'))
        p=V(268,330)
        for a in (-118,-94,-70):petale(c,p,a,52,2.6,'#8ba552','#d0da8c','epee')
        trait16(c,Q[2][20],p,'#8fb078',2.4)
    return t,f

@carte('lathyrus-sylvestris','canal','braise')
def gessebois20():
    Q=[]
    def t(c):
        for P in ((B0,(110,410),(240,290),(172,150)),(B0,(50,450),(120,340),(80,236)),(B0,(310,450),(240,350),(288,226))):
            q=bez3(*[np.array(p,float) for p in P],np.linspace(0,1,40));c.fill(s3(taper(q,13,7)),'#77ab7c');c.fill(s3(taper(q,4,2)),'#3f7a55');Q.append(q)
        for i,q in enumerate(Q):
            for n,j in enumerate((6,14,22,30) if not i else (13,22,31)):
                d=(-1)**(n+i);p=q[j];a=di(q,j)+d*58;e=rayon16(p,a,15);c.fill(s3(taper(np.array([p,(p+e)/2,e]),5,4)),'#77ab7c');vrille(c,e,a,42,d,'#b4cf8a',2)
                for h in (-17,17):feuille(c,e,a+h,94-n*6,6.5,'lance',*KE[(n+(h>0))%2],veins=0)
    def f(c):
        for i,(x,y,k) in enumerate(((172,134,1),(74,224,.85),(292,214,.85))):
            trait16(c,Q[i][36],(x,y+20),'#8fb078',3)
            for dx,dy,a in ((-25,18,-145),(25,18,-35),(-20,-8,-118),(20,-8,-62),(0,-26,-90)):
                pois(c,x+dx*k,y+dy*k,20*k,a,('#cf7f96','#f0bcbd'),('#a8437f','#d678a8'),'#96506a')
    return t,f

@carte('anthyllis-vulneraria','colline','aube')
def vulneraire20():
    F=((180,212,1),(90,290,.82),(270,280,.84));Q=[]
    def t(c):
        for i,a in enumerate((-166,-14,-146,-34)):feuille(c,rayon16(B0,a,30),a,70,15,'ovale',*KC[i%2],pet=B0,veins=2)
        Q.extend(pieds(c,F,w=6,col='#a8b48a'))
        for i,q in enumerate(Q):
            poils(c,q,30,5,'#fffdf0',1.3)
            for n,j in enumerate((11,20,28)):pinnee(c,q[j],-90+(-1)**(n+i)*60,64-n*4,3,24,*KC[n%2],kind='lance',ratio=.3,tk=1.7)
    def f(c):
        for x,y,k in F:
            for a in range(-170,0,20):petale(c,(x,y+16*k),a,54*k,6*k,'#5b9070','#a3c99a','lance')
            for rr,n in ((36,11),(20,7)):
                for m in range(n):
                    a=-90+(m-(n-1)/2)*(178/n);p=rayon16((x,y+14*k),a,rr*k*.55)
                    petale(c,p,a,rr*k*.72,9*k,'#dcdcc4','#fdfcef','ovale');e=rayon16(p,a,rr*k*.55);petale(c,e,a+5,20*k,6.4*k,'#eda91e','#ffe15c','petale');petale(c,e,a-14,14*k,3.6*k,'#dd7a2c','#f7b04a','petale')
    return t,f

@carte('geranium-lucidum','mur','crepuscule')
def luisant20():
    F=((180,216),(104,266),(256,258),(70,352),(294,344));Q=[]
    def palme(c,z,r,K,p):
        trait16(c,p,z,'#c9485a',3)
        ell_(c,z[0],z[1],r*.62,r*.6,K[0])
        for d in (-124,-62,0,62,124):
            for h in (-17,17,0):petale(c,z,-90+d+h,r*(1 if not h else .9),r*.26,*K[:2],'petale')
            trait16(c,z,rayon16(z,-90+d,r*.8),K[2],1.3)
        ell_(c,z[0],z[1],r*.2,r*.2,K[1]);petale(c,z+V(-r*.2,-r*.2),-112,r*.46,r*.09,'#eafad8','#fbfff2','ovale')
    def t(c):
        Q.extend(pieds(c,F,w=5,col='#cf4f5e'))
        for i,(x,y,r) in enumerate(((54,446,36),(306,440,36),(112,486,31),(250,484,31),(106,396,34),(256,388,34),(180,440,37),(182,330,32),(60,300,20),(304,292,20))):palme(c,V(x,y),r,KE[i%2],V(180+(x-180)*.35,min(510,y+62)))
    def f(c):
        for i,(x,y) in enumerate(F):
            for d in (-1,1):
                z=V(x+d*17,y-22);trait16(c,(x,y),z,'#cf4f5e',2)
                petale(c,z+V(0,12),-90,16,6.4,'#8fae5e','#cddc8e','ovale')
                fleur5(c,*z,14,.33,'#d84e92','#ff9cc6',o=-90+d*9,kind='spatule',co='#ffe9a8',cr=.16)
            p=V(x,y-4);petale(c,p,-90,40,3,'#b9515c','#e79a86','goutte')
    return t,f

@carte('iris-germanica','colline','nuit')
def irisjardin20():
    F=((180,178,1.22),(88,272,.9),(276,262,.92))
    def t(c):
        for n,(d,a,l,v) in enumerate(((-46,-116,216,.1),(46,-64,216,-.1),(-27,-104,262,.05),(27,-76,262,-.05),(-9,-95,236,0),(11,-85,240,0),(-58,-132,150,.16),(58,-48,150,-.16))):feuille(c,(180+d,524),a,l,14,'epee',*GLAUQUE[n%2],veins=0,cv=v)
        for x,y,k in F:tige(c,(B0,(180+(x-180)*.4,(y+522)/2),(x,y+10)),8*k,6*k,'#8cb08c')
    def f(c):
        for x,y,k in F:
            petale(c,(x,y+50*k),-90,48*k,9*k,'#9a8b76','#d8cba8','ovale')
            for a,cv in ((-118,.5),(-62,-.5),(-90,0)):feuille(c,(x,y),a,66*k,25*k,'petale','#7e5fc8','#b59cf0','#e0d2ff',veins=3,cv=cv)
            for a,cv in ((162,-.95),(18,.95),(90,0)):
                feuille(c,(x,y),a,72*k,27*k,'petale','#43208c','#6b3cc0','#b294ee',veins=4,cv=cv)
                for m in range(9):
                    u=5+m*3.6;th=math.radians(a)+cv*u/72;p=V(x+u*k*math.cos(th),y+u*k*math.sin(th));boule(c,*p,3.3*k,'#f8b62e' if m%2 else '#ffe07a')
    return t,f

@carte('stachys-sylvatica','canal','crepuscule')
def epiairebois20():
    F=((180,108),(90,212),(272,202));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=7,col='#9c7a72'));[poils(c,q,40,5) for q in Q]
        for i,q in enumerate(Q):
            for n,j in enumerate((5,12,19) if not i else (17,)):
                for d in (-1,1):
                    a=-90+d*68;z=rayon16(q[j],a,27);feuille(c,z,a+d*8,(84 if not i else 52)-n*9,(34 if not i else 21)-n*3,'coeur',*KA[(n+(d>0))%2],pet=q[j],crn=.11,k=9,veins=4)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((23,27,31,34,37)):
                k=(1 if not i else .78)*(1-.08*n);p=q[j]
                for d in (-1,1):
                    petale(c,p,-90+d*55,15*k,5*k,'#7c5468','#b58694','lance');levres15(c,p+V(0,-3),d,23*k,('#8c1f4c','#c54a76'),'#f6d3dc')
                    for h in (-7,7):trait16(c,rayon16(p,-90+d*57,21*k),rayon16(rayon16(p,-90+d*57,21*k),90+h*3,9*k),'#ffe6ec',1.5)
            petale(c,q[39],-90,13,6,'#7c5468','#b58694','goutte')
    return t,f

@carte('mentha-pulegium','canal','nuit')
def pouliot20():
    F=((180,196),(116,246),(246,238),(66,320),(300,312));Q=[]
    def t(c):
        for x in (54,310):
            q=tige(c,(B0,(180+(x-180)*.5,506),(x,478)),4,2.5,'#a5796a');paires(c,q,range(8,38,7),22,10,'ovale',KA,ec=66,veins=2)
        Q.extend(pieds(c,F,w=5,col='#a98076'))
        for i,q in enumerate(Q):
            for n,j in enumerate(range(7,37,5)):
                for d in (-1,1):feuille(c,q[j],-90+d*88,30-n*2,10-n*.5,'ovale',*KA[(n+(d>0))%2],veins=2,cv=d*.4)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((17,22,27,32,37)):
                r=17-n*1.6
                for m in range(22):
                    a=m*2.4;u=math.sqrt((m+.5)/22);p=q[j]+V(r*1.25*u*math.cos(a),r*.72*u*math.sin(a)-5)
                    for w in (-60,0,60):petale(c,p,-90+w+m*9,6.6,2.5,*(('#9a6cc8','#d3b2f2') if m%2 else ('#b286d8','#e8d2fb')),'petale')
    return t,f

@carte('althaea-cannabina','canal','aube')
def chanvre20():
    F=((182,112,29),(96,188,26),(266,176,27),(64,292,23),(302,280,23),(214,246,22));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=5,col='#9bab80'))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,13,20,28) if not i else (22,30)):
                d=(-1)**(n+i);a=-90+d*64;z=rayon16(q[j],a,25);trait16(c,q[j],z,'#9bab80',2.5)
                for h in (-82,-41,0,41,82):feuille(c,z,a+h,(64-n*6)*(1-abs(h)*.0045)*(1 if not i else .68),6,'lance',*KC[n%2],crn=.24,k=5,veins=0)
    def f(c):
        for i,(x,y,r) in enumerate(F):
            fleur5(c,x,y,r,.52,'#dd7fa8','#ffc9dd',o=-90+i*17,kind='petale',co='#a22a5c',cr=.2,nerv='#c2537f')
            trait16(c,(x,y),(x+2,y-r*.3),'#ffe5ec',4);noeud15(c,(x+2,y-r*.32),r*.15,9,('#9c3f66','#d685a5'))
    return t,f

def onagre20(F,K,c1,c2,nerv,R,large):
    Q,t=tiges15([f[:2] for f in F],K,5,'#a87568','lance',78 if large else 56,11,(5,10,15,21,27),ec=58,veins=1,crn=.1,k=5)
    def f(c):
        for i,(x,y,k) in enumerate(F):
            r=R*k
            for o in range(4):
                a=-45+o*90+i*11;feuille(c,(x,y),a,r,r*.55,'petale',c1,c2,mix(c2,'#ffffff',.6),veins=0)
                for d in (-22,-8,8,22):trait16(c,rayon16((x,y),a+d,r*.2),rayon16((x,y),a+d,r*.8),nerv,1.3)
            ell_(c,x,y,r*.2,r*.2,'#e9e46e' if large else '#fbe7ef')
            for a in range(0,360,45):
                e=rayon16((x,y),a+9,r*.42);trait16(c,(x,y),e,'#fbf7c9',1.5);petale(c,e,a+80,r*.13,r*.035,'#f2c53c','#ffe98a','ovale')
            for a in (0,90,180,270):trait16(c,(x,y),rayon16((x,y),a-70,r*.3),'#ffffff',2.6)
        for i,q in enumerate(Q):
            p=q[30];z=p+V((-1)**i*15,-25);tige(c,(p,p+V((-1)**i*12,-5),z),2,2,'#a87568');petale(c,z,-90+(-1)**i*12,23,5.5,'#a85a68','#e3a2a4','ovale')
    return t,f

@carte('oenothera-speciosa','canal','ete')
def onagreblanche20():
    return onagre20(((180,178,1),(90,270,.8),(270,262,.82)),KA,'#f0c6da','#fff4f8','#dc94b8',62,True)

@carte('oenothera-rosea','ville','aube')
def onagrerose20():
    return onagre20(((180,186,1),(104,252,.86),(256,244,.9),(72,344,.8),(292,336,.8)),KV,'#d3488a','#f592bd','#a82868',27,False)

@carte('oxalis-pes-caprae','ville','ete')
def chevre20():
    F=((180,168),(102,218),(264,210))
    def t(c):
        for n,(x,y) in enumerate(((60,392),(302,388),(112,346),(250,342),(180,372),(74,464),(290,462),(132,436),(232,434),(180,478))):
            trefle(c,(x,y),-90,30,20,KV[n%2],B0,coeur=True,ec=120)
            for d in (-120,0,120):
                for m in range(3):boule(c,*rayon16((x,y),-90+d+(m-1)*17,15+m*3),1.7,'#8a4a5a','#8a4a5a')
        for x,y in F:tige(c,(B0,(180+(x-180)*.5,350),(x,y)),4.4,3.4,'#a5bd76')
    def f(c):
        for i,(x,y) in enumerate(F):
            for n,(dx,dy,a) in enumerate(((-40,22,118),(38,24,62),(-18,-16,-122),(20,-18,-58),(0,34,92))):
                p=V(x,y);z=p+V(dx,dy)*(1 if not i else .8);tige(c,(p,p+V(dx*.7,dy*.5-15),z),2,2,'#a5bd76')
                k=(1 if not i else .82)
                for d in (-30,30,-15,15,0):petale(c,z,a+d,45*k,13*k,'#f0d21c','#fff37a','petale')
                for d in (-20,20):petale(c,z,a+d,12*k,3.4*k,'#7da24a','#b9d071','lance')
    return t,f

@carte('glaucium-flavum','ville','braise')
def pavotcornu20():
    F=((180,168,46),(88,262,37),(270,250,39));Q=[]
    def t(c):
        for i,a in enumerate((-166,-14,-146,-34,-124,-56)):feuille(c,B0,a,138,27,'senecon',*GLAUQUE[i%2],crn=.12,k=6,veins=3)
        Q.extend(pieds(c,F,w=7,col='#9fc0ae'))
        for i,q in enumerate(Q):
            for n,j in enumerate((11,19,27)):feuille(c,q[j],-90+(-1)**(n+i)*58,66-n*6,19,'senecon',*GLAUQUE[n%2],veins=2)
    def f(c):
        for (x0,y0),(x1,y1),(x2,y2) in (((130,372),(70,330),(50,196)),((226,372),(310,330),(318,190))):tige(c,((x0,y0),(x1,y1),(x2,y2)),5,3.4,'#8fb37a');boule(c,x2,y2,4,'#c9d38c')
        for i,(x,y,r) in enumerate(F):
            for a in (0,180,-90,90):feuille(c,(x,y),a+i*12,r,r*.66,'petale','#f0a512','#ffd83e','#fff0a0',veins=3)
            noeud15(c,(x,y),r*.34,22,('#f7b52a','#ffe98a','#e28a1a'));petale(c,(x,y+r*.1),-90,r*.4,r*.1,'#8fae4e','#cbd97c','ovale')
    return t,f

@carte('plantago-media','colline','crepuscule')
def moyen20():
    F=((180,140,92),(100,214,72),(262,206,74))
    def t(c):
        for i,a in enumerate((-176,-4,-158,-22,-138,-42,-116,-64)):feuille(c,B0,a,122 if i<6 else 108,30,'ovale',*KC[i%2],veins=5,cv=(a+90)*-.003)
        for x,y,l in F:q=tige(c,(B0,(180+(x-180)*.45,350),(x,y+l)),5,4,'#aebd94');poils(c,q,26,4,'#fbfdee',1.1)
    def f(c):
        for x,y,l in F:
            for m in range(34):
                p=V(x,y+l*(1-m/34));d=(-1)**m
                for h in (20,48,76):
                    e=rayon16(p,-90+d*h,26*(1-.35*m/34));trait16(c,p,e,'#e7b6d6',1.5);boule(c,*e,2.3,'#fbf1f8' if h-48 else '#c98ac0')
            epidense(c,(x,y+l),-90,l+5,9,(('#b9b39a','#efe9d6'),('#a79f88','#ddd3c0')),n=30)
    return t,f

@carte('cyclamen-hederifolium','canal','nuit')
def cyclamen20():
    F=((180,212,1),(104,262,.86),(258,252,.88),(66,346,.74),(298,338,.74))
    def t(c):
        for x,y,k in F:tige(c,(B0,(180+(x-180)*.35,(y+500)/2),(x,y-14*k)),4.4,3.4,'#b5746e')
        for n,(x,y,r,a) in enumerate(((62,452,44,-120),(300,450,44,-60),(118,424,42,-104),(246,420,42,-76),(180,452,47,-90),(108,498,34,-140),(254,498,34,-40))):
            z=V(x,y)+V(0,r*.5);feuille(c,z,a,r*1.75,r,'lierre',*KE[n%2],pet=B0,veins=3)
            for d in (-52,-26,26,52):p=rayon16(z,a+d,r*.72);petale(c,p,a+d*.5,r*.42,r*.11,'#b4d5bc','#dcefdc','ovale')
    def f(c):
        for x,y,k in F:
            p=V(x,y)
            for d in (-58,-29,29,58,0):petale(c,p,-90+d,54*k,14*k,'#d564a2','#ffb5d6','ovale',cv=d*.008)
            for d in (-34,-12,12,34):petale(c,p+V(d*.4*k,5*k),-90+d,12*k,4.4*k,'#8c1d5c','#b83f80','goutte')
            ell_(c,x,y+4*k,13*k,8*k,'#e48ab8');ell_(c,x,y+6*k,7*k,3.6*k,'#741a4c')
    return t,f

@carte('reseda-luteola','ville','hiver')
def gaude20():
    F=((180,98),(118,176),(244,168),(72,262),(292,254));Q=[]
    def t(c):
        for i,a in enumerate((-168,-12,-150,-30,-130,-50)):feuille(c,B0,a,124,10,'lance',*KA[i%2],veins=0,cv=(a+90)*-.003)
        Q.extend(pieds(c,F,w=6,col='#a5b96a'))
        for i,q in enumerate(Q):alt(c,q,range(6,20,3) if i<3 else (18,),74 if i<3 else 48,7,'lance',KA,ec=40,veins=0,dl=.03)
    def f(c):
        for i,q in enumerate(Q):
            for j in range(18 if not i else 22,40):
                for d in (-1,1):
                    w=(12-(j-20)*.34);p=q[j]+V(d*w*.72,(j%2)*3)
                    for h in (-50,0,50,100):petale(c,p,-90+d*(58+h*.6),8.6,2.3,'#d9cf55','#fbf3a2','petale')
                    boule(c,*p,3.3,'#c7d06a')
            petale(c,q[39],-90,16,5,'#b4c45a','#dfe58e','goutte')
    return t,f

@carte('filipendula-ulmaria','canal','ete')
def reine20():
    F=((180,140,58),(92,214,42),(272,204,43));Q=[]
    def t(c):
        Q.extend(pieds(c,[(x,y+r*.75) for x,y,r in F],w=7,col='#b0705f'))
        for i,j,d,L in ((0,5,-1,112),(0,10,1,112),(0,18,-1,84),(0,23,1,76),(1,26,-1,46),(2,26,1,46)):
            a=-90+d*60;pinnee(c,Q[i][j],a,L,3,L*.36,*KA[(j+i)%2],kind='ovale',ratio=.44,tk=1.35,crn=.13,k=8);pinnee(c,Q[i][j],a,L*.86,4,L*.1,*KV[i%2],kind='ovale',ratio=.5,tk=.1)
    def f(c):
        for x,y,r in F:
            b=V(x,y+r*.75)
            for m in range(30):
                u=math.sqrt((m+.5)/30);p=V(x+r*u*math.cos(m*2.4),y+r*.72*u*math.sin(m*2.4)-(r*.3 if m%7==0 else 0));trait16(c,b,p,'#c6c18a',1.5)
                for h in range(5):
                    e=rayon16(p,h*72+m*17,r*.1)
                    trait16(c,e,rayon16(e,h*72+m*17,r*.09),'#fffbe0',1.3);boule(c,*e,r*.062,'#fff3cf' if h%2 else '#fffdf2')
    return t,f

if __name__=='__main__':
    from multiprocessing import Pool
    cv2.setNumThreads(1)
    with Pool() as pool:pool.map(rendre,sys.argv[1:] or list(RECETTES),chunksize=1)
