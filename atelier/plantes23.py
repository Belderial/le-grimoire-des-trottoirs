"""Lot 23. Dessins des cartes, sur le modele d'atelier/modele_dessin.py."""
import plantes22
from plantes22 import *

RECETTES=plantes22.RECETTES
RECETTES.clear()

GRIS=(('#8fa594','#bccbb4','#f4f6e2'),('#7f9788','#aabda6','#e6ecd4'))
SOMBRE=(('#3f7a4a','#5f9c62','#d4ecc0'),('#35694a','#528a5e','#c4e0b4'))
def rub23(c,P,w,cols,nerv=None):
    """Feuille en ruban, le long d'une courbe (4 points)."""
    q=courbe(P);t=taper(np.array(q),w,w*.25);n=len(t)//2;c.fill(s3(t),cols[0]);c.fill(s3(np.vstack([t[:n],q[::-1]])),cols[1]);c.line(s3(q),cols[2],1.3)
def toupet23(c,p,n,L,w,cols,a0=-90,ec=150):
    for i in range(n):petale(c,p,a0-ec/2+ec*i/(n-1),L*(1-.12*(i%2)),w,*cols[i%2][:2],'lance')
def lis23(c,x,y,r,a,ca,cb,nv,an='#e9a63a',ouv=58):
    """Grande fleur à six pièces, vue de trois quarts ; a : direction de l'ouverture."""
    p=V(x,y)
    for d in (-ouv*1.5,ouv*1.5,0):petale(c,p,a+d,r*.94,r*.25,ca,cb,'ovale');c.line(s3([p,rayon16(p,a+d,r*.8)]),nv,1.6)
    for d in (-ouv*.8,ouv*.8,180):petale(c,p,a+d,r*(1 if d!=180 else .5),r*.27,cb,cb if d<0 else ca,'ovale');c.line(s3([p,rayon16(p,a+d,r*(.84 if d!=180 else .4))]),nv,1.6)
    for d in (-34,-20,-7,7,20,34):e=rayon16(p,a+d,r*.56);trait16(c,p,e,'#f4f2d0',1.7);petale(c,rayon16(e,a+d+90,-r*.05),a+d+90,r*.11,r*.035,an,an,'ovale')
def grandes_levres23(c,x,y,a,k,ca,cb,et):
    p=V(x,y);petale(c,p,a,17*k,4.4*k,ca,cb,'spatule');e=rayon16(p,a,14*k)
    petale(c,e,a-52,12*k,4.4*k,ca,cb,'petale')
    for d in (34,62,92):petale(c,e,a+d,12.5*k,4*k,cb,ca,'petale')
    if et:
        for d in (-34,-18):trait16(c,e,rayon16(e,a+d,15*k),et,1.3)
def arbrisseau23(F,K,L,R,w=6,pas=2,j0=8,ec=48,kind='lance',col=BOIS):
    Q=[]
    def t(c):
        Q.extend(rame22(c,F,w,col))
        for i,q in enumerate(Q):paires(c,q,range(j0 if not i else j0+7,40,pas),L*(1 if not i else .84),R,kind,K,ec=ec,dl=.008,pas=.6,veins=0)
    return Q,t

@carte('conium-maculatum','canal','nuit')
def cigue23():
    F=((180,150,74),(84,222,54),(280,214,56));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=11,col='#9fbd8c',k=.35,fin=.4))
        for i,q in enumerate(Q):
            for n in range(26 if not i else 14):
                j=2+n*1.35 if not i else 10+n*2;p=pt(q,j);ell_(c,p[0]+((n*.618%1)-.5)*7*(1-j/60),p[1],3.2-n*.05,2+n%3*.8,'#7a2a4e')
        for x,y,a,L,l in ((180,470,-158,118,46),(180,474,-22,118,46),(178,400,-140,96,40),(182,392,-38,96,40),(178,318,-136,66,28),(184,310,-44,66,28)):composee20(c,V(x,y),a,L,l,KA[int(x>179)],n=3,kind='senecon',ratio=.5)
    def f(c):
        for (x,y,r),q in zip(F,Q):ombelle20(c,q[38],x,y-26,r,19,.46,.17,BLANC,'#a9bf86')
    return t,f

@carte('hyoscyamus-niger','ville','braise')
def jusquiame23():
    def t(c):
        for n,a in enumerate((-176,-154,-132,-48,-26,-4)):feuille(c,(180,520),a,128,40,'laiteron',*GRIS[n%2],veins=4,cv=-(a+90)*.002)
        q=tige(c,(B0,(168,360),(186,120)),10,5,'#a3b58a')
        for n,j in enumerate((8,13,18,23,28,33,37)):s=(-1)**n;feuille(c,q[j],-90+s*62,104-n*7,31-n*2,'laiteron',*GRIS[n%2],veins=3,cv=s*.16)
        poils(c,q,34,7,'#f6f4dc',1.3)
    def f(c):
        for x,y,r in ((186,128,35),(142,176,33),(220,206,34),(152,262,31),(214,300,29)):
            fleur5(c,x,y,r,.5,'#d9c88a','#f2e6b4',o=x,co='#4a1838',cr=.3)
            for i in range(5):
                a=x+72*i
                for d in (-26,-13,0,13,26):trait16(c,rayon16((x,y),a+d*.4,r*.24),rayon16((x,y),a+d,r*(.88-abs(d)*.006)),'#7a3a5c',1.2)
                for l,d in ((.5,17),(.72,20)):c.line(s3([rayon16((x,y),a-d,r*l),rayon16((x,y),a,r*(l+.08)),rayon16((x,y),a+d,r*l)]),'#7a3a5c',1)
            boule(c,x,y,r*.13,'#2a0c24');[boule(c,*rayon16((x,y),72*i,r*.2),r*.07,'#c9a8d8') for i in range(5)]
    return t,f

@carte('datura-metel','ville','nuit')
def metel23():
    def corne(c,x,y,r,a):
        p=V(x,y);b=rayon16(p,a+180,r*2.5);o=V(-math.sin(r_(a)),math.cos(r_(a)))
        c.fill(s3([b+o*r*.13,p+o*r*.62,p-o*r*.62,b-o*r*.13]),'#8a5aa6');c.fill(s3([b,p,p-o*r*.62,b-o*r*.13]),'#b184c8')
        feuille(c,rayon16(b,a+180,r*.15),a,r*1.15,r*.24,'ovale','#6a4a7e','#8a68a0','#c8a8d4',veins=0)
        for i in range(5):petale(c,rayon16(p,a+72*i,r*.8),a+72*i,r*.56,r*.13,'#efe4f4','#ffffff','lance')
        for i in range(5):petale(c,p,a+72*i,r*1.1,r*.6,'#efe4f4','#ffffff','petale');trait16(c,p,rayon16(p,a+72*i,r*1.2),'#c9a6d8',2)
        ell_(c,x,y,r*.2,r*.2,'#a878c0');boule(c,x,y,r*.1,'#f4e6a8')
    def t(c):
        Q=[tige(c,(B0,(176,420),(182,300)),10,7,'#5a3a66'),tige(c,((182,330),(120,280),(96,206)),7,4,'#5a3a66'),tige(c,((182,330),(240,280),(262,196)),7,4,'#5a3a66'),tige(c,((180,330),(184,240),(180,160)),7,4,'#5a3a66')]
        for x,y,a,L in ((180,470,-164,112),(180,462,-16,112),(178,400,-148,110),(184,396,-32,110),(128,300,-170,92),(236,300,-10,92),(104,236,-150,74),(258,232,-30,74),(180,250,-142,76),(182,240,-38,76),(180,166,-90,54)):feuille(c,(x,y),a,L,L*.34,'ovale',*SOMBRE[int(x>181)],veins=4,crn=.05,k=3)
    def f(c):
        for x,y,r,a in ((92,176,38,-118),(266,166,40,-62),(180,232,36,-92)):corne(c,x,y,r,a)
        for x,y,r in ((132,368,21),(232,380,23)):
            trait16(c,(x,y-r),(x+(181-x)*.5,y-r-26),'#5a3a66',4);boule(c,x,y,r,'#8fae78','#d8e8b8')
            for i in range(20):petale(c,rayon16((x,y),i*137,r*math.sqrt((i+.5)/20)*.95),i*137,6.5,2.6,'#5a3a66','#8a68a0','lance')
    return t,f

@carte('nicotiana-glauca','mur','braise')
def tabac23():
    F=((180,176),(92,236),(270,226));Q=[]
    def t(c):
        Q.extend(rame22(c,F,8,'#8fa88c'))
        for i,q in enumerate(Q):
            for n,j in enumerate((7,12,17,22,27,32) if not i else (15,21,27,33)):s=(-1)**n;p=rayon16(q[j],di(q,j)+s*62,16);feuille(c,p,di(q,j)+s*66,74 if not i else 60,27 if not i else 22,'ovale',*GLAUQUE[n%2],veins=4,pet=q[j])
    def f(c):
        for (x,y),k in zip(F,(1.15,.9,.92)):
            for n,(a,l) in enumerate(((-168,36),(-12,36),(-146,54),(-34,54),(-124,64),(-56,64),(-104,72),(-76,72),(-90,46))):
                p=rayon16((x,y+6),a,l*.5*k);trait16(c,(x,y+6),p,'#a9b878',2);e=rayon16(p,a,44*k)
                petale(c,p,a,15*k,4.4*k,'#7fa86a','#b0cc84','ovale');trait16(c,rayon16(p,a,8*k),e,'#e2b526',7.5*k);trait16(c,rayon16(p,a,8*k),e,'#ffdf5e',3.2*k)
                for i in range(5):petale(c,e,a+72*i,7.4*k,3.8*k,'#f2c834','#ffec8a','petale')
                boule(c,*e,2.4*k,'#8a7a1c')
    return t,f

@carte('papaver-somniferum','colline','nuit')
def pavot23():
    F=((180,150,52),(92,216,40),(276,208,0),(304,300,0),(54,312,0));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#a3bda6'))
        for n,a in enumerate((-172,-150,-126,-54,-30,-8)):feuille(c,(180,520),a,112,31,'laiteron',*GLAUQUE[n%2],veins=3,cv=-(a+90)*.002)
        for i,q in enumerate(Q[:3]):
            for n,j in enumerate((8,15,22) if not i else (16,24)):s=(-1)**n;feuille(c,q[j],di(q,j)+s*52,76-n*10,24-n*3,'laiteron',*GLAUQUE[n%2],veins=3,cv=s*.2)
    def f(c):
        for x,y,r in F:
            if r:
                for a,l,w in ((178,1,.66),(2,1,.66),(-90,1,.74),(90,.84,.74)):
                    petale(c,(x,y),a,r*l,r*w*.84,'#a678c0' if abs(a)!=90 else '#bd94d2','#cfaee0' if abs(a)!=90 else '#e6cdf0','petale');petale(c,(x,y),a,r*.4,r*.2,'#54265e','#73407c','petale')
                for i in range(26):boule(c,*rayon16((x,y),i*138,r*(.25+.05*(i%3))),r*.045,'#f6eeb8')
                boule(c,x,y,r*.2,'#9cb88c')
                for i in range(9):trait16(c,(x,y),rayon16((x,y),40*i,r*.18),'#4f6a4e',1.5)
            else:
                ell_(c,x,y+14,18,20,'#7fa590');ell_(c,x-4,y+13,11,16,'#aecbb0')
                for v in (-9,0,9):c.line(s3(bez(V(x+v*.4,y-3),V(x+v*1.3,y+14),V(x+v*.4,y+32),T)),'#5f8874',1.3)
                for i in range(9):petale(c,(x,y-5),-90+(i-4)*22,15,3.4,'#8a7a4e','#c0ac74','petale')
                trait16(c,(x-11,y-4),(x+11,y-4),'#6a5a3a',3)
    return t,f

@carte('aristolochia-rotunda','colline','nuit')
def aristoloche23():
    F=((180,120),(86,206),(276,196));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=4.6,col='#a3b56c'))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,12,18,24,30,36) if not i else (14,20,26,32,38)):
                a=di(q,j)+(-1)**n*68;r=34-n*2.2 if not i else 28-n*1.8;p=rayon16(q[j],a,r*.72);ronde(c,*p,r,a,CLAIR[n%2],n=5,creux=.03)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((15,25,36) if not i else (24,36)):
                s=(-1)**(n+1+i);k=1.35-n*.08 if not i else 1.1;b=q[j]+V(s*12*k,-2);trait16(c,q[j],b,'#a3b56c',2.4)
                e=b+V(s*8*k,-34*k);M=bez(b,b+V(-s*2,-20*k),e,T);c.fill(s3(taper(M,6*k,11*k)),'#c9c062');c.fill(s3(taper(M+V(-s*1.6*k,0),2*k,4*k)),'#e6de90')
                boule(c,*b,7.6*k,'#b4c462','#fbfad0')
                h=e+V(-s*4*k,4*k);petale(c,h,-90+s*58,38*k,11.5*k,'#5a2430','#8a4044','ovale')
                for d in (-7,0,7):trait16(c,rayon16(h,-90+s*58+d,6*k),rayon16(h,-90+s*58+d*.7,30*k),'#c89a78',1.3)
    return t,f

@carte('ilex-aquifolium','colline','nuit')
def vraihoux23():
    PTS['houx']=[(0,0),(.05,.34),(.10,.96),(.15,.44),(.24,.42),(.29,1),(.35,.5),(.44,.46),(.50,.98),(.56,.46),(.64,.38),(.70,.82),(.75,.34),(.84,.18),(1,0)]
    F=((180,124),(84,222),(276,212),(56,340),(306,332));Q=[]
    def t(c):
        Q.extend(rame22(c,F,10,'#7f9070'))
        for i,q in enumerate(Q):alt(c,q,(7,12,17,22,27,32,37) if not i else (16,22,28,34,38),84 if not i else 68,27 if not i else 22,'houx',LUIS,ec=60,dl=.02,veins=3,lw=2)
        for (x,y),l in zip(F,(62,50,50,44,44)):feuille(c,(x,y+5),-90+(x-180)*.16,l,l*.33,'houx',*LUIS[0],veins=3,lw=2)
    def f(c):
        for i,q in enumerate(Q):
            for j in (14,23,32) if not i else (26,):
                for n in range(7):p=q[j]+V(17*math.sqrt((n+.5)/7)*math.cos(n*2.4),15*math.sqrt((n+.5)/7)*math.sin(n*2.4));boule(c,*p,8,('#c8242e','#e0483c')[n%2],'#ffd8c8');boule(c,p[0]+1,p[1]+4,1.3,'#3a1018')
    return t,f

@carte('tanacetum-vulgare','canal','braise')
def tanaisie23():
    F=((180,170),(92,222),(268,214));Q=[]
    def plume(c,p,a,L,K):
        e=rayon16(p,a,L);c.line(s3([p,e]),K[1],3)
        for i in range(9):
            t=(i+1.2)/10;q=rayon16(p,a,L*t);l=L*.34*math.sin(math.pi*min(.94,t*.8+.2))
            for s in (-1,1):feuille(c,q,a+s*64,l,l*.27,'senecon',*K,veins=0)
        feuille(c,e,a,L*.13,L*.05,'senecon',*K,veins=0)
    def t(c):
        Q.extend(pieds(c,F,w=7,col='#8d9a5e'))
        for x,y,a,L in ((180,512,-168,120),(180,512,-12,120),(180,470,-148,124),(180,466,-32,124),(178,400,-154,104),(182,394,-26,104),(180,330,-146,86),(182,322,-34,86),(120,304,-160,66),(240,298,-20,66)):plume(c,V(x,y),a,L,KA[int(x>181)])
    def f(c):
        for (x,y),k in zip(F,(1.2,.94,.96)):
            for i in range(17):
                u=math.sqrt((i+.5)/17);p=V(x+60*k*u*math.cos(i*2.4),y-14-27*k*u*math.sin(i*2.4));trait16(c,(x,y+28),p,'#9aa864',2)
            for i in range(17):
                u=math.sqrt((i+.5)/17);p=V(x+60*k*u*math.cos(i*2.4),y-14-27*k*u*math.sin(i*2.4));ell_(c,p[0],p[1]+2.4,11*k,9*k,'#9a5a18');ell_(c,*p,10.4*k,8.2*k,'#e0a024');[boule(c,p[0]+8.6*k*math.sqrt((g+.5)/18)*math.cos(g*2.4),p[1]-1+6.6*k*math.sqrt((g+.5)/18)*math.sin(g*2.4),1.9*k,('#f8cc42','#ffe27a')[g%2]) for g in range(18)]
    return t,f

@carte('asclepias-syriaca','canal','nuit')
def asclepiade23():
    def t(c):
        q=tige(c,(B0,(176,330),(180,120)),11,6,'#a3b88c')
        for n,j in enumerate((6,13,20,27,34,38)):
            for s in (-1,1):feuille(c,q[j],-90+s*(66-n*4),132-n*14,35-n*3.4,'ovale',*KB[(n+(s>0))%2],veins=6,cv=s*.14)
    def f(c):
        for x,y,k in ((180,136,1.15),(132,220,.95),(232,212,.95),(140,302,.72)):
            trait16(c,(180,y+40),(x,y),'#a3b88c',3)
            for i in range(23):
                u=math.sqrt((i+.5)/23);p=V(x+40*k*u*math.cos(i*2.4),y+38*k*u*math.sin(i*2.4))
                for d in range(5):petale(c,p,90+72*d,9*k,3.8*k,'#a85a7c','#cf86a0','petale')
                for d in range(5):boule(c,*rayon16(p,-90+72*d,4*k),2.9*k,'#f0c6d2','#ffffff')
        for x,y,a in ((252,330,-58),(108,388,-128)):
            p=V(x,y);trait16(c,(180,y+18),p,'#a3b88c',3.4);feuille(c,p,a,76,17,'goutte','#8fac84','#bdd0a4','#f0f4dc',veins=0)
            for i in range(14):e=rayon16(p,a+((i*.618%1)*2-1)*9,16+i*3.6);petale(c,e,a+((i%2)*2-1)*60,6,1.8,'#dfe8c4','#f4f8dc','lance')
    return t,f

@carte('allium-triquetrum','mur','aube')
def triquetre23():
    F=((180,140,1),(96,206,.84),(268,196,.86))
    def t(c):
        for P in (((170,522),(110,420),(50,330),(24,440)),((190,522),(250,420),(312,330),(338,440)),((174,522),(140,400),(84,280),(44,330)),((186,522),(222,400),(282,280),(318,330)),((178,522),(160,420),(126,300),(104,330)),((184,522),(204,420),(238,300),(262,330))):rub23(c,P,15,KA[int(P[0][0]>180)])
        for x,y,k in F:
            q=tige(c,(B0,((180+x)/2,(y+522)/2+20),(x,y)),9*k,6*k,'#8fbc78');c.line(s3(q),'#dcf2c0',2.4);c.line(s3(np.array(q)+V(2.6,0)),'#5f9458',1.4)
    def f(c):
        for x,y,k in F:
            for d in (-1,1):petale(c,(x,y),-90+d*36,26*k,5*k,'#d8cfae','#f6f0d8','lance')
            for dx,dy,a in ((-40,22,102),(40,24,78),(-20,38,94),(21,40,86),(-2,54,90),(-54,4,112),(54,6,68)):
                p=V(x+dx*k,y+dy*k);c.line(s3(bez(V(x,y),V(x+dx*k*.9,y-8*k),p,T)),'#8fbc78',2)
                for d in (-20,20,-9,9,0):petale(c,p,a+d,42*k,8*k,'#e4e6f2','#ffffff','petale')
                for d in (-20,-9,0,9,20):trait16(c,rayon16(p,a+d,5*k),rayon16(p,a+d,34*k),'#6fae62',1.7)
                boule(c,*p,3.4*k,'#8fbc78')
    return t,f

@carte('allium-tuberosum','ville','crepuscule')
def ciboule23():
    F=((180,150,54),(90,214,42),(272,204,44),(132,290,0))
    def t(c):
        for i in range(17):
            x=40+i*17.5;h=300+abs(i-8)*13+(i*37%40);rub23(c,((180+(i-8)*2.4,522),(180+(i-8)*7,430),(x+(x-180)*.1,h),(x+(x-180)*.34,h+46)),7,KA[i%2])
        for x,y,r in F:tige(c,(B0,((180+x)/2,(y+522)/2),(x,y)),5,3.6,'#93b878')
    def f(c):
        for x,y,r in F:
            if not r:petale(c,(x,y+6),-90,34,8,'#e0d8ba','#faf4de','ovale');continue
            E=[V(x+r*math.sqrt((i+.5)/20)*math.cos(i*2.4),y-r*.5+r*.72*math.sqrt((i+.5)/20)*math.sin(i*2.4)) for i in range(20)]
            for p in E:trait16(c,(x,y),p,'#a9c484',1.6)
            for i,p in enumerate(E):
                for d in range(6):petale(c,p,60*d+i*17,r*.25,r*.095,'#e8e6f2','#ffffff','petale');trait16(c,p,rayon16(p,60*d+i*17,r*.2),'#a9b878',1)
                boule(c,*p,r*.055,'#a8c468')
    return t,f

@carte('asparagus-acutifolius','mur','hiver')
def asperge23():
    P=[((180,522),(90,420),(250,260),(176,112)),((180,522),(70,440),(40,330),(74,214)),((180,522),(280,450),(326,330),(284,206))];Q=[]
    def t(c):
        for n,p in enumerate(P):Q.append(liane(c,p,5.4,'#8f9a78'))
        for i,q in enumerate(Q):
            for n,j in enumerate(range(6,40,3) if not i else range(10,40,3)):
                s=(-1)**n;a=di(q,j)+s*64;l=(70-n*3.2) if not i else 48-n*2;z=rayon16(q[j],a,l);c.line(s3([q[j],z]),'#8f9a78',2)
                for u in (.34,.67,1):toupet23(c,rayon16(q[j],a,l*u),9,15-u*2,2,(KA[0],KB[0]),a,230)
            toupet23(c,q[39],9,16,2.1,(KA[0],KB[0]),di(q,38),200)
    def f(c):
        for x,y,h in ((136,520,118),(226,520,132),(252,522,84)):
            q=tige(c,((x,y),(x+4,y-h*.5),(x,y-h)),9,6,'#8a7f9c');petale(c,(x,y-h+12),-90,34,6.4,'#6a5a86','#a394b8','ovale')
            for n,j in enumerate((8,16,24,31)):petale(c,q[j],-90+(-1)**n*12,15,3.6,'#c4b8cc','#ece4ee','lance')
        for i,q in enumerate(Q):
            for j in (16,25,33):
                for d in (-1,1):p=rayon16(q[j],di(q,j)+d*74,11);etoile18(c,p,6.5,6,('#e0d67c','#fbf5b4'),co='#c8a83a',w=.34)
    return t,f

@carte('rosmarinus-officinalis','ville','hiver')
def romarin23():
    F=((180,110),(112,160),(250,152),(56,250),(306,242));K=(('#3f7a62','#6fa488','#dcead0'),('#8fac98','#bccfb8','#f2f4e2'))
    Q,t=arbrisseau23(F,K,36,3.6,8)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((18,23,28,33) if not i else (26,31,36)):
                for d in (-1,1):grandes_levres23(c,*rayon16(q[j],di(q,j)+d*50,7),di(q,j)+d*52,1.02 if not i else .9,'#8f9ee0','#cdd6fb','#6a72c0')
    return t,f

@carte('thymus-vulgaris','mur','crepuscule')
def thym23():
    F=((180,216),(122,246),(238,240),(70,308),(292,300),(150,330),(214,326));K=(('#7f9a86','#a9bfa4','#eef2de'),('#6a8a78','#94ae94','#dfe8d0'))
    Q,t=arbrisseau23(F,K,17,4.2,7,j0=9,kind='ovale')
    def f(c):
        for i,(q,(x,y)) in enumerate(zip(Q,F)):
            k=1.25 if i<3 else 1.05
            for n in range(13):
                a=n*2.4;u=math.sqrt((n+.5)/13);p=V(x+19*k*u*math.cos(a),y-8-17*k*u*math.sin(a))
                petale(c,p,-90,8*k,4*k,'#d996c8','#f4c4e4','petale')
                for d in (28,90,152):petale(c,p,d,8.4*k,3.4*k,'#e2a6d2','#fbd8ee','petale')
                boule(c,*p,1.7*k,'#a85a98')
    return t,f

@carte('thymus-pulegioides','colline','ete')
def serpolet23():
    F=((180,260),(112,296),(248,290),(60,370),(302,364),(146,378),(216,374));Q=[]
    def t(c):
        for i,x0,x1 in ((0,178,26),(1,182,334),(2,176,70),(3,186,292)):
            q=tige(c,((180,518),((x0+x1)/2,500-i*9),(x1,500-i*10)),4,2.6,'#a8646a')
            for j in range(5,40,4):
                for d in (-1,1):feuille(c,q[j],di(q,j)+d*58,23,8.5,'ovale',*KA[(j//4)%2],veins=2)
        Q.extend(pieds(c,F,w=3.8,col='#a8646a'))
        for i,q in enumerate(Q):paires(c,q,(8,15,22,29,35),25,9.4,'ovale',KA if i%2 else CLAIR,ec=62,veins=2)
    def f(c):
        for i,(x,y) in enumerate(F):
            k=1.2 if i<3 else .95
            for n in range(19):
                u=math.sqrt((n+.5)/19);p=V(x+27*k*u*math.cos(n*2.4),y-4-22*k*u*math.sin(n*2.4));petale(c,p,-90,8.6*k,4*k,'#a05ab8','#cf94e0','petale')
                for d in (24,90,156):petale(c,p,d,9*k,3.5*k,'#b46ccb','#e2b0f0','petale')
                boule(c,*p,1.8*k,'#6a2a80')
    return t,f

@carte('lavandula-stoechas','mur','aube')
def papillon23():
    F=((180,150,1.15),(104,204,.95),(256,196,.98),(52,290,.8),(308,284,.8));K=(('#7f9f94','#aec4b0','#f2f6e4'),('#6f8f86','#9cb6a2','#e4ecd6'));Q=[]
    def t(c):
        Q.extend(rame22(c,[(x,y+40*k) for x,y,k in F],6,'#8f9a78'))
        for i,q in enumerate(Q):paires(c,q,range(6 if not i else 12,37,3),40 if not i else 33,4,'lance',K,ec=38,dl=.01,pas=.5,veins=0)
    def f(c):
        for x,y,k in F:
            for d,l in ((-34,48),(34,48),(-12,56),(12,56)):petale(c,(x,y-10*k),-90+d,l*k,11*k,'#a85ac4','#e0a2f0','spatule');trait16(c,(x,y-10*k),rayon16((x,y-10*k),-90+d,l*k*.84),'#7a3496',1.3)
            ell_(c,x,y+20*k,17*k,34*k,'#5a3a72')
            for r in range(7):
                for s in (-1,0,1):petale(c,(x+s*9.5*k,y+(48-r*9.6)*k),-90+s*26,14*k,6.2*k,'#6a4a86','#9a7ab4','petale')
            for r in range(5):
                for s in (-1,1):boule(c,x+s*(5+5*(r%2))*k,y+(40-r*12)*k,2.9*k,'#2f1448','#c088e0')
    return t,f

@carte('marrubium-vulgare','colline','hiver')
def marrube23():
    F=((180,140),(88,208),(274,200));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=8,col='#c6cfb4'))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,12,18,24,30,36) if not i else (14,21,28,35)):
                for s in (-1,1):L=62-n*6 if not i else 46-n*4;p=rayon16(q[j],di(q,j)+s*70,11);feuille(c,p,di(q,j)+s*76,L,L*.42,'ovale',*GRIS[(n+(s>0))%2],crn=.12,k=8,veins=5,pet=q[j],cv=s*.2)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((12,18,24,30,36) if not i else (21,28,35)):
                x,y=q[j];k=1-n*.05 if not i else .8;ell_(c,x,y,22*k,12*k,'#a9b698')
                for d in range(11):petale(c,(x+(d-5)*4*k,y+2),-90+(d-5)*17,15*k,2.2*k,'#c4ccae','#eef0dc','lance')
                for d in range(7):p=V(x+(d-3)*7*k,y-3*k-abs(3-d)*-2*k);petale(c,p,-90+(d-3)*13,11*k,2.8*k,'#f0eef6','#ffffff','petale');petale(c,p,90+(d-3)*-10,7*k,4*k,'#e6e4f0','#ffffff','petale')
    return t,f

@carte('fragaria-vesca','colline','aube')
def fraise23():
    G=((180,210,-90,54),(96,262,-112,48),(264,256,-68,48),(54,372,-150,42),(306,366,-30,42))
    def t(c):
        for s in (-1,1):
            c.line(s3(bez(V(180,518),V(180+s*80,486),V(180+s*138,508),T)),'#c25a5a',2.6);trefle(c,(180+s*138,504),-90+s*10,20,10,CLAIR[0],crn=.14,kind='ovale',ec=68)
        for n,(x,y,a,l) in enumerate(G):
            tige(c,(B0,((180+x)/2,(y+522)/2+10),(x,y)),4,3,'#a8b46c')
            for d in (-66,66,0):feuille(c,(x,y),a+d,l,l*.40,'ovale',*CLAIR[(n+(d>0))%2],crn=.16,k=8,veins=6)
    def f(c):
        for x,y,r in ((132,306,24),(226,298,25),(180,346,22)):
            tige(c,(B0,((180+x)/2,430),(x,y)),2.8,2.2,'#a8b46c');fleur5(c,x,y,r,.48,'#ece8f4','#ffffff',o=x,co='#f0cf4a',cr=.26);[boule(c,*rayon16((x,y),i*36,r*.33),1.7,'#e0a82c') for i in range(10)]
        for x,y,r in ((112,420,15),(250,418,17),(206,446,14)):
            tige(c,(B0,((180+x)/2,y-50),(x,y-r)),2.8,2.2,'#a8b46c');ell_(c,x,y,r*.84,r*1.08,'#c8202e');ell_(c,x-r*.2,y-r*.1,r*.5,r*.78,'#e8484a')
            for i in range(13):boule(c,x+r*.7*math.sqrt((i+.5)/13)*math.cos(i*2.4),y+r*.9*math.sqrt((i+.5)/13)*math.sin(i*2.4),1.5,'#ffe08a')
            for d in range(5):petale(c,(x,y-r),-170+40*d,r*.8,r*.2,'#6fae55','#a3d680','lance')
    return t,f

@carte('potentilla-sterilis','mur','ete')
def faux_fraisier23():
    K=(('#5f958c','#8cbab0','#e4f4e8'),('#528680','#7caca2','#d6eade'));G=((180,256,-90,48),(104,300,-114,44),(258,294,-66,44),(58,392,-150,40),(304,386,-30,40),(140,388,-120,34),(222,384,-60,34))
    def t(c):
        for n,(x,y,a,l) in enumerate(G):
            q=tige(c,(B0,((180+x)/2,(y+522)/2+10),(x,y)),4,3,'#a3b890');poils(c,q,16,5,'#f4f6e4')
            for d in (-68,68,0):
                feuille(c,(x,y),a+d,l,l*.44,'spatule',*K[(n+(d>0))%2],crn=.12,k=6,veins=5);z=rayon16((x,y),a+d,l*.97);petale(c,rayon16((x,y),a+d,l*.86),a+d,l*.075,l*.06,*K[0][:2],'petale')
    def f(c):
        for x,y,r in ((146,338,25),(216,330,26),(182,404,24),(92,442,20),(268,436,21)):
            tige(c,(B0,((180+x)/2,470),(x,y)),2.6,2,'#a3b890')
            for d in range(5):petale(c,(x,y),-54+72*d,r*.92,r*.2,'#6f9f86','#a3c8a8','lance')
            for d in range(5):feuille(c,rayon16((x,y),-90+72*d,r),90+72*d,r*.94,r*.40,'coeur','#f0eef6','#ffffff','#dcd8ea',veins=0)
            boule(c,x,y,r*.24,'#e8a23c');[boule(c,*rayon16((x,y),i*36,r*.31),1.7,'#f6dc78') for i in range(10)]
    return t,f

@carte('coriandrum-sativum','ville','ete')
def coriandre23():
    F=((180,150,46),(92,206,38),(270,198,40),(58,306,0),(304,300,0));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=5.4,col='#9cc06a'))
        for x,y,a in ((118,452,-160),(242,450,-20),(92,408,-140),(268,404,-40)):
            tige(c,((180,510),((180+x)/2,y+30),(x,y)),3,2.4,'#9cc06a')
            for d in (-76,0,76):
                p=rayon16((x,y),a+d,10)
                for g in (-38,0,38):feuille(c,p,a+d+g,31,11,'trident',*CLAIR[int(d>0)],veins=1)
        for i,q in enumerate(Q[:3]):
            for n,j in enumerate((14,20,26,32) if not i else (20,27,33)):fils(c,q[j],di(q,j)+(-1)**n*48,58-n*7,'#4f9448' if n%2 else '#5fa550',2.6,4,1,38)
    def f(c):
        for (x,y,r),q in zip(F,Q):
            n=7 if r else 5;r_0=r or 28
            for i in range(n):
                a=-90+(i-(n-1)/2)*(150/n);e=rayon16((x,y+18),a,r_0*(.98-.06*(i%2)));trait16(c,(x,y+18),e,'#9cc06a',2)
                for g in range(5):
                    p=rayon16(e,a+(g-2)*52,r_0*.19)
                    if not r:trait16(c,e,p,'#9cc06a',1.4);boule(c,*p,5.2,'#b8a04e' if g%2 else '#a3b45a','#fbf0c0');continue
                    for d,l in ((-34,1.5),(0,1.6),(34,1.5),(140,.7),(220,.7)):petale(c,p,a+(g-2)*52+d,r_0*.12*l,r_0*.055*l,'#f0dcec','#ffffff','petale')
    return t,f

@carte('apium-graveolens','canal','hiver')
def celeri23():
    F=((180,138),(94,196),(270,188),(62,290),(302,284));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=8,col='#93bc6e',fin=.5));c.line(s3(Q[0][:34]),'#d4ecac',1.6)
        for x,y,a in ((180,514,-166),(180,514,-14),(180,484,-144),(180,480,-36)):
            e=rayon16((x,y),a,112);tige(c,((x,y),(x+(e[0]-x)*.5,y+(e[1]-y)*.5-8),e),5,3,'#93bc6e')
            for u in (.5,.78):
                for d in (-1,1):feuille(c,rayon16((x,y),a,112*u),a+d*66,42,23,'trident',*LUIS[int(d>0)],veins=2,crn=.1)
            feuille(c,e,a,46,26,'trident',*LUIS[0],veins=2)
        for i,q in enumerate(Q):
            for n,j in enumerate((13,20,27,34) if not i else (22,30)):
                for d in (-1,0,1):feuille(c,q[j],di(q,j)+(-1)**n*58+d*34,38-n*3,11,'trident',*LUIS[n%2],veins=1)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((20,27,34,39) if not i else (30,39)):
                s=(-1)**n if j<39 else 0;b=q[j];e=rayon16(b,-90+s*46,10);ombelle20(c,b,e[0]+s*16,e[1]-20,30 if j==39 else 23,10,.5,.2,('#dfe6c4','#fbfdec','#b8cc8c'),'#a3c47c')
    return t,f

@carte('tribulus-terrestris','ville','ete')
def herse23():
    P=[((180,500),(120,470),(70,400),(30,320)),((180,500),(150,430),(110,330),(104,216)),((180,500),(186,420),(190,300),(182,160)),((180,500),(220,430),(250,330),(262,210)),((180,500),(246,470),(292,400),(332,314))];Q=[]
    def t(c):
        for p in P:Q.append(liane(c,p,4.4,'#b9725c'))
        for i,q in enumerate(Q):
            for n,j in enumerate((9,15,21,27,33,38)):
                for d in (-1,1):
                    L=(50,38)[(n+(d>0))%2]*(1-n*.05);a=di(q,j)+d*72;z=rayon16(q[j],a,L);c.line(s3([q[j],z]),'#a8b884',1.8)
                    for m in range(6):
                        u=rayon16(q[j],a,L*(.16+.155*m))
                        for s in (-1,1):feuille(c,u,a+s*66,12.5,3.9,'ovale',*KC[int(s>0)],veins=0)
            poils(c,q,22,5,'#f6efe0')
    def f(c):
        for i,(q,J) in enumerate(zip(Q,((20,32),(18,30),(16,28,37),(20,32),(24,35)))):
            for n,j in enumerate(J):p=rayon16(q[j],di(q,j)+(-1)**n*60,17);fleur5(c,*p,15.5,.44,'#ecc22c','#ffe96e',o=j*7,co='#c8a024',cr=.22)
        for x,y,r in ((128,452,17),(226,448,18),(176,372,14)):
            for k in range(5):
                a=72*k-90;petale(c,(x,y),a,r,r*.44,'#a8a45c','#d8d28a','petale')
                for d in (-24,24):e=rayon16((x,y),a+d,r*.7);petale(c,e,a+d*1.4,r*.86,r*.1,'#8a6a3a','#c8a86a','lance')
            boule(c,x,y,r*.2,'#8a864a')
    return t,f

@carte('butomus-umbellatus','canal','aube')
def butome23():
    F=((180,170,62),(92,246,44),(274,236,46))
    def t(c):
        for i,(x,y) in enumerate(((24,300),(66,214),(118,150),(144,240),(222,234),(246,146),(298,210),(338,296))):rub23(c,((180+(x-180)*.16,516),(180+(x-180)*.3,400),(x-(x-180)*.1,y+90),(x,y)),8,KA[i%2])
        for x,y,r in F:tige(c,((180+(x-180)*.1,516),((180+x)/2,(y+522)/2),(x,y)),5.4,4.4,'#8fac62')
    def f(c):
        for x,y,r in F:
            n=13 if r>50 else 9
            for d in (-50,50,130):petale(c,(x,y),d,18,4,'#a8785a','#d0a080','lance')
            for i in range(n):
                a=-90+((i*.618%1)*2-1)*100;l=r*(.66+.42*((i*.382)%1));e=rayon16((x,y),a,l);c.line(s3([(x,y),e]),'#9a7a5e',2)
                if i%5==3:petale(c,e,a,13,5.4,'#b0486e','#d8789a','ovale');continue
                s=r*.27
                for k in (0,1):
                    for d in range(3):petale(c,e,i*23+120*d+60*k,s*(.86 if not k else 1),s*(.30 if not k else .42),'#c87a98' if not k else '#f0bccc','#e8a4ba' if not k else '#fde4ea','petale')
                for d in range(6):boule(c,*rayon16(e,60*d+10,s*.3),s*.085,'#a82c4e')
                boule(c,*e,s*.15,'#d8547a')
        for y,a in ((500,0),(512,1)):c.line(s3([(x,y+2.4*math.sin(x*.09+a)) for x in range(44,318,4)]),'#d8ecec',2)
    return t,f

@carte('lilium-candidum','colline','crepuscule')
def lis_blanc23():
    def t(c):
        rosette(c,(180,520),124,19,'spatule',KB,(-174,-154,-132,-112,-68,-48,-26,-6),veins=3)
        q=tige(c,(B0,(184,350),(180,130)),9,5,'#93bc78')
        for n,j in enumerate(range(5,38,2)):s=(-1)**n;feuille(c,q[j],-90+s*(40-n*.7),66-n*2.6,8.4-n*.25,'lance',*KB[n%2],veins=1,cv=s*.1)
    def f(c):
        for x,y,r,a in ((106,250,56,-158),(254,238,56,-22),(118,168,54,-142),(242,156,54,-38),(180,136,52,-90)):trait16(c,(180,y+44),(x,y),'#93bc78',4);lis23(c,x,y,r,a,'#e6e4f2','#ffffff','#d8dcc0')
        for a in (-116,-64):p=rayon16((180,152),a,30);petale(c,p,a,32,7,'#dfe6cc','#fafcec','ovale')
    return t,f

@carte('hemerocallis-fulva','canal','ete')
def hemerocalle23():
    def t(c):
        for i,x in enumerate((20,56,92,126,236,270,306,340)):h=330+abs(x-180)*.34+(i%2)*26;rub23(c,((180+(x-180)*.14,522),(180+(x-180)*.34,390),(x-(x-180)*.16,h-64),(x,h+34)),13,CLAIR[i%2])
        for x,y in ((180,160),(104,220),(262,208)):tige(c,(B0,((180+x)/2,(y+522)/2),(x,y)),6,4,'#8fb468')
    def f(c):
        for x,y,r,a in ((180,160,64,-90),(98,226,56,-140),(266,212,57,-40)):
            for d in (-30,26):p=rayon16((x,y+14),-90+d*2.2,14);petale(c,p,-90+d*2.2,40,6.5,'#d8953c','#f4c46a','ovale')
            p=V(x,y)
            for k in (0,1):
                for d in range(3):
                    b=a+120*d+60*k;petale(c,p,b,r,r*(.2 if not k else .29),'#d86a26' if not k else '#e27c2e','#f09a4e' if not k else '#f8ac62','ovale');petale(c,p,b,r*.5,r*.14,'#a8381e','#c0502a','petale');trait16(c,rayon16(p,b,r*.12),rayon16(p,b,r*.86),'#fbd08a',2)
            ell_(c,x,y,r*.16,r*.16,'#f8cf4a')
            for d in (-30,-18,-6,6,18,30):e=rayon16(p,a+d,r*.5);trait16(c,p,e,'#fbe2a0',1.7);boule(c,*e,2.5,'#4a2418')
    return t,f

if __name__=='__main__':
    from multiprocessing import Pool
    cv2.setNumThreads(1)
    with Pool() as pool:pool.map(rendre,sys.argv[1:] or list(RECETTES),chunksize=1)
