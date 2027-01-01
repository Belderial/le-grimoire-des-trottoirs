"""Lot 24. Dessins des cartes, sur le modele d'atelier/modele_dessin.py."""
import plantes23
from plantes23 import *

RECETTES=plantes23.RECETTES
RECETTES.clear()

def echancre24(c,x,y,r,l,ca,cb,o=-90,e=9):
    """Cinq pétales larges, à peine échancrés au bout."""
    for i in range(5):
        for s in (-1,1):petale(c,(x,y),o+72*i+s*e,r,r*l,ca if s<0 else cb,ca if s<0 else cb,'petale')
def grappe24(c,p,a,n,r,f,ax='#a9b86c'):
    """Petits rayons autour de p ; f(c,point,angle,i) dessine chaque fleur."""
    for i in range(n):b=a+(i-(n-1)/2)*(210/n);e=rayon16(p,b,r*(1 if i%2 else .72));trait16(c,p,e,ax,2);f(c,e,b,i)
def main24(c,p,a,L,K,n=7,ec=42,fente=3,w=.10):
    """Feuille ronde découpée jusqu'au pétiole, lobes fendus au bout."""
    for i in range(n):
        b=a+(i-(n-1)/2)*ec;m=rayon16(p,b,L*.5);petale(c,p,b,L*.66,L*w,*K[:2],'petale')
        for d in range(fente):petale(c,m,b+(d-(fente-1)/2)*30,L*.5*(1 if d==fente//2 else .82),L*w*.62,*K[:2],'petale')
        trait16(c,p,rayon16(p,b,L*.8),K[2],1)

@carte('campsis-radicans','mur','braise')
def bignone24():
    P=[((180,522),(110,420),(240,300),(180,120)),((180,500),(50,440),(40,300),(92,190)),((182,500),(310,440),(326,300),(272,186))];Q=[]
    def t(c):
        for i,p in enumerate(P):Q.append(liane(c,p,8 if not i else 6,'#a8805c'))
        for i,q in enumerate(Q):
            for n,j in enumerate((8,16,24,31) if not i else (14,24,33)):
                for d in (-1,1):pinnee(c,q[j],di(q,j)+d*72,66-n*5 if not i else 54-n*5,3,23-n*1.6,*KA[(n+(d>0))%2],kind='ovale',ratio=.42,crn=.1,cv=d*.3)
            for j in range(5,24,4):
                for d in (-50,-25,0,25,50):trait16(c,q[j],rayon16(q[j],di(q,j)+90+d,7),'#c8a078',1.2)
    def f(c):
        for x,y,A in ((180,130,(-150,-118,-62,-30,-90)),(94,206,(-170,-130,-90)),(268,200,(-10,-50,-90))):
            for n,a in enumerate(A):
                p=V(x,y+14);e=rayon16(p,a,56);o=V(-math.sin(r_(a)),math.cos(r_(a)))
                petale(c,p,a,18,6,'#a8502a','#d07a44','ovale');c.fill(s3([rayon16(p,a,10)+o*3.4,e+o*12,e-o*12,rayon16(p,a,10)-o*3.4]),'#d8541e');c.fill(s3([rayon16(p,a,10),e,e-o*12,rayon16(p,a,10)-o*3.4]),'#f07a34')
                for i in range(5):petale(c,e,a+72*i,18,10,'#c8301e','#e8553a','petale')
                ell_(c,*e,7,7,'#8a1c1c');[boule(c,*rayon16(e,a+90*i+40,3.4),1.5,'#f8d878') for i in range(4)]
    return t,f

@carte('tradescantia-fluminensis','ville','nuit')
def misere24():
    P=[((180,522),(130,440),(60,360),(40,250)),((180,522),(150,400),(110,280),(112,170)),((180,522),(184,400),(176,260),(184,126)),((180,522),(214,400),(250,280),(250,166)),((180,522),(240,440),(300,360),(320,246))];Q=[]
    def t(c):
        for p in P:Q.append(liane(c,p,6,'#9fb878',4))
        for i,q in enumerate(Q):
            for n,j in enumerate((7,13,19,25,31,37)):s=(-1)**n;feuille(c,q[j],di(q,j)+s*56,62-n*3.4,17.5-n*.8,'ovale',*LUIS[n%2],veins=0,cv=s*.3);[nerv(c,q[j],di(q,j)+s*56,62-n*3.4,17.5-n*.8,s*.3,'ovale','#8fc89a',V=(-.5,.5),w=1.1)]
    def f(c):
        for i,q in enumerate(Q):
            for dx,dy,r in ((0,-6,27),) if i!=2 else ((0,-8,31),(-40,46,25),(38,62,25)):
                x,y=q[39]+V(dx,dy)
                for d in range(3):petale(c,(x,y),-90+120*d,r,r*.5,'#e2e4f2','#ffffff','ovale')
                for d in range(26):trait16(c,(x,y),rayon16((x,y),d*137,r*(.3+.2*(d%3)/2)),'#ffffff',1.1)
                for d in range(6):e=rayon16((x,y),60*d+30,r*.52);trait16(c,(x,y),e,'#dfe8ec',1.6);ell_(c,*e,3.4,2.3,'#f0b832')
                boule(c,x,y,r*.1,'#cfe0a8')
        for x,y in ((228,210),(132,222)):
            for d in (-30,0,30):petale(c,(x,y),90+d,16,4.6,'#a3c48a','#d4e8b4','ovale')
    return t,f

@carte('tradescantia-virginiana','ville','nuit')
def ephemere24():
    F=((180,176),(104,230),(260,222));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#8fb472'))
        for i,(x,h) in enumerate(((22,356),(66,290),(112,330),(248,330),(294,290),(338,356))):rub23(c,((180,520),(180+(x-180)*.4,420),(x-(x-180)*.24,h-70),(x,h+20)),14,KA[i%2])
        for i,q in enumerate(Q):
            for n,j in enumerate((14,22,30)):s=(-1)**(n+i);z=q[j];rub23(c,(z,z+V(s*18,-44),z+V(s*60,-62),z+V(s*94,-14)),12-n,KB[n%2])
    def f(c):
        for (x,y),k in zip(F,(1.15,.95,.95)):
            for d in (-1,1):rub23(c,((x,y+6),(x+d*20,y-22),(x+d*52*k,y-28),(x+d*78*k,y+12)),11*k,KA[int(d>0)])
            for dx,dy,r in ((-24,-34,27),(25,-32,27),(0,-72,30)):
                p=V(x+dx*k,y+dy*k);r*=k;trait16(c,(x,y),p,'#a08ab0',2.4)
                for d in range(3):petale(c,p,-90+120*d,r,r*.6,'#5a42b0','#8b70de','petale');trait16(c,p,rayon16(p,-90+120*d,r*.8),'#b8a4f0',1.3)
                for d in range(22):trait16(c,p,rayon16(p,d*137,r*.34),'#7a5ad0',1.1)
                for d in range(6):e=rayon16(p,60*d+30,r*.42);trait16(c,p,e,'#c0aef4',1.5);ell_(c,*e,3,2.2,'#ffd84e')
            for d in (-20,0,18):petale(c,(x,y),90+d*1.6,23,6,'#7a9a6a','#b0c896','ovale')
    return t,f

@carte('sempervivum-tectorum','mur','ete')
def joubarbe24():
    K=(('#4f8a62','#7ab488','#e4f4d4'),('#427a56','#6aa478','#d4e8c4'))
    def ros(c,x,y,r):
        for n,(m,l) in enumerate(((16,1),(14,.82),(12,.64),(9,.47),(7,.31),(5,.18))):
            for i in range(m):
                a=360*(i+n*.5)/m;petale(c,(x,y),a,r*l,r*(.165 if n<4 else .1),*K[(i+n)%2][:2],'spatule');e=rayon16((x,y),a,r*l*.84);petale(c,e,a,r*.17*(.5+l*.5),r*.06,'#8a3450','#b85a70','goutte')
    def t(c):
        q=tige(c,(B0,(176,380),(180,176)),17,12,'#c0705e')
        for n in range(17):
            j=9+n*1.75;s=(-1)**n;feuille(c,pt(q,j)+V(s*3,0),-90+s*42,37-n*.9,8.6,'goutte','#a85a54','#d08a74','#f0c4a4',veins=0)
        for s,x,y in ((-1,104,172),(1,256,166),(-1,128,226),(1,236,222)):tige(c,((180,250),((180+x)/2,y+30),(x,y)),7,5,'#c0705e')
        for x,y,r in ((70,470,42),(292,468,43),(128,490,34),(236,492,34),(182,478,48),(40,508,26),(324,508,25)):ros(c,x,y,r)
    def f(c):
        for x,y,r in ((180,142,32),(132,154,27),(228,150,27),(92,176,25),(268,170,25),(122,218,24),(238,214,24),(180,196,24)):
            for i in range(13):petale(c,(x,y),i*27.7,r,r*.12,'#c05a78','#eea0ae','lance')
            for i in range(13):e=rayon16((x,y),i*27.7+14,r*.5);trait16(c,(x,y),e,'#a83a5c',1.4);boule(c,*e,1.7,'#f2d08a')
            for i in range(7):petale(c,(x,y),i*51,r*.26,r*.08,'#8fae62','#c8dc94','petale')
    return t,f

@carte('geranium-sanguineum','colline','ete')
def sanguin24():
    F=((180,166,48),(92,236,39),(268,226,40),(132,336,34),(244,330,34));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=4.4,col='#b0605a'))
        for q in Q:poils(c,q,18,6,'#f6ece0')
        for n,(x,y,a,L) in enumerate(((58,420,-170,52),(302,414,-10,52),(108,462,-150,46),(252,464,-30,46),(180,404,-90,50),(42,330,-150,42),(318,322,-30,42),(150,268,-110,38),(222,262,-70,38))):
            tige(c,((180,512),((180+x)/2,y+36),(x,y)),2.8,2.2,'#b0605a');main24(c,V(x,y),a,L,KA[n%2] if n%3 else KB[0],7,42,3,.105)
    def f(c):
        for x,y,r in F:
            for d in range(5):
                a=-90+72*d
                if not d:echancre24(c,x,y,r,.37,'#b8289f','#dc4cc4',e=8)
                for g in (-15,0,15):trait16(c,rayon16((x,y),a+g,r*.14),rayon16((x,y),a+g,r*.8),'#7a106a',1.3)
            boule(c,x,y,r*.13,'#f8d8ee');[(trait16(c,(x,y),rayon16((x,y),36*i,r*.26),'#f4c8ea',1.2),boule(c,*rayon16((x,y),36*i,r*.28),1.9,'#5a3a8a')) for i in range(10)]
    return t,f

@carte('hibiscus-trionum','ville','crepuscule')
def trionum24():
    F=((180,168,54),(96,250,42),(266,240,43));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#a3a070'))
        for q in Q:poils(c,q,20,5,'#f6f0dc')
        for n,(x,y,a,L) in enumerate(((84,456,-164,66),(276,452,-16,66),(60,366,-150,58),(300,358,-30,58),(140,392,-124,54),(226,386,-56,54),(146,290,-140,44),(222,284,-40,44))):
            tige(c,((180,min(516,y+74)),((180+x)/2,y+40),(x,y)),3.4,2.6,'#a3a070')
            for d in (-62,62,0):feuille(c,(x,y),a+d,L*(1 if not d else .74),L*(.25 if not d else .21),'senecon' if 0 else 'laiteron',*KA[(n+(d>0))%2],veins=2)
    def f(c):
        for x,y,r in F:
            for d in range(5):petale(c,(x,y),-90+72*d,r,r*.54,'#f0e6c0','#fffae2','petale')
            for d in range(5):
                a=-90+72*d
                for g in (-14,-5,5,14):trait16(c,rayon16((x,y),a+g,r*.3),rayon16((x,y),a+g,r*.84),'#e2d8ac',1.1)
                petale(c,(x,y),a,r*.40,r*.25,'#4a1030','#701c40','petale')
            for i in range(16):boule(c,*rayon16((x,y),i*137,r*(.1+.1*(i%3)/2)),r*.042,'#f4a636')
            boule(c,x,y,r*.07,'#b82c4a')
        for x,y in ((64,316),(302,304),(190,318)):
            trait16(c,(x+(180-x)*.3,y+46),(x,y+16),'#a3a070',3);ell_(c,x,y,16,19,'#c8c48c');ell_(c,x-4,y,9,15,'#ecebc0')
            for v in (-11,-5,0,5,11):c.line(s3(bez(V(x+v*.3,y+19),V(x+v*1.6,y),V(x+v*.3,y-19),T)),'#7a3a5a',1.4)
            for d in range(7):petale(c,(x,y+16),90+(d-3)*26,13,1.6,'#7fa05a','#a8c47c','lance')
    return t,f

@carte('abutilon-theophrasti','canal','hiver')
def abutilon24():
    Q=[]
    def t(c):
        q=tige(c,(B0,(184,340),(180,116)),10,5,'#a9bc84');Q.append(q);poils(c,q,26,5,'#f4f6dc')
        for n,j in enumerate((6,12,18,24,30,35)):
            s=(-1)**n;L=112-n*13;p=q[j]+V(s*(44-n*4),-22+n);tige(c,(q[j],(q[j]+p)/2+V(0,-8),p),4,3,'#a9bc84');feuille(c,p,(34 if s>0 else 146)-s*n*9,L,L*.58,'coeur',*CLAIR[n%2] if 0 else KB[n%2],veins=5,crn=.03,k=12)
        feuille(c,q[38],-90,40,18,'coeur',*CLAIR[0],veins=3)
    def f(c):
        q=Q[0]
        for n,(j,s) in enumerate(((16,1),(22,-1),(28,1),(33,-1),(37,1))):
            p=q[j]+V(s*36,-30);trait16(c,q[j],p,'#a9bc84',2.6);r=23-n*.6
            if n%2==0:
                fleur5(c,*p,r,.5,'#eca828','#ffd65a',o=-90+n*9,co='#f6e088',cr=.16);[boule(c,*rayon16(p,i*45,r*.2),1.6,'#c8821c') for i in range(8)]
            else:
                x,y=p;ell_(c,x,y+4,19,13,'#5a4a3a')
                for i in range(11):petale(c,(x+(i-5)*3.6,y+11),-90+(i-5)*9,26,4.4,'#6a5842','#a08a62','ovale')
                for i in range(11):b=rayon16((x+(i-5)*3.6,y+11),-90+(i-5)*9,24);trait16(c,b,rayon16(b,-90+(i-5)*17,6),'#4a3a2c',1.3)
        for s,y in ((1,158),(-1,210)):
            p=V(180+s*58,y);trait16(c,(180,y+26),p,'#a9bc84',2.4)
            for i in range(9):petale(c,(p[0]+(i-4)*3.2,p[1]+9),-90+(i-4)*10,19,3.8,'#7fa85a','#b8d88a','ovale')
    return t,f

@carte('catananche-coerulea','colline','aube')
def catananche24():
    F=((180,150,52),(90,214,42),(272,204,44),(54,318,0),(306,308,0))
    def t(c):
        for i in range(13):x=36+i*24;rub23(c,((180+(i-6)*2,522),(180+(i-6)*9,450),(x-(x-180)*.14,390+abs(i-6)*9),(x,420+abs(i-6)*12)),8,(SAUGE if i%2 else GLAUQUE)[i%2])
        for x,y,_ in F:tige(c,(B0,((180+x)/2+(180-x)*.1,(y+522)/2),(x,y)),3.8,3,'#a3b894')
    def f(c):
        for x,y,r in F:
            if not r:
                for d in range(9):petale(c,(x+(d%3-1)*6,y+14-(d//3)*9),-90+(d%3-1)*16,22,7.6,'#c0b890','#efe9cc','ovale');trait16(c,(x+(d%3-1)*6,y+14-(d//3)*9),rayon16((x+(d%3-1)*6,y+14-(d//3)*9),-90+(d%3-1)*16,18),'#8a7a52',1.1)
                continue
            for n,l,w,ca,cb,o in ((13,1,.15,'#5a6cd0','#93a6f4',0),(9,.66,.14,'#6a7cdc','#a9b8f8',12)):
                for i in range(n):
                    a=o+360*i/n;petale(c,(x,y),a,r*l,r*w,ca,cb,'spatule')
                    for g in (-5,0,5):petale(c,rayon16((x,y),a+g,r*l*.93),a+g,r*.1,r*.026,ca,cb,'lance')
                    trait16(c,(x,y),rayon16((x,y),a,r*l*.8),'#3f4aa8',1.1)
            for i in range(11):petale(c,(x,y),33*i,r*.34,r*.085,'#3a1e6a','#5a3492','petale')
            [boule(c,*rayon16((x,y),40*i,r*.17),2,'#f4dc7a') for i in range(9)]
    return t,f

@carte('fagopyrum-esculentum','ville','aube')
def sarrasin24():
    F=((180,140),(86,214),(274,204));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=7,col='#c05a5e'))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,13,20,27,34) if not i else (16,24,32)):s=(-1)**n;L=86-n*9 if not i else 62-n*6;p=rayon16(q[j],di(q,j)+s*58,28-n*3);feuille(c,p,di(q,j)+s*82,L,L*.43,'fleche',*CLAIR[n%2] if n%2 else KB[0],veins=4,pet=q[j],pc='#d07a74')
    def f(c):
        for (x,y),k in zip(F,(1.2,.95,.97)):
            for dx,dy in ((0,-12),(-32,14),(32,12),(-16,-2),(17,-3)):
                b=V(x,y+28);e=V(x+dx*k,y+dy*k);trait16(c,b,e,'#c87a70',2)
                for i in range(7):
                    u=14*k*math.sqrt((i+.5)/7);p=e+V(u*math.cos(i*2.4),u*math.sin(i*2.4)*.9);[petale(c,p,-90+72*d+i*20,7.6*k,3.7*k,'#f2d4dc','#fffafa','petale') for d in range(5)]
                    boule(c,*p,1.7*k,'#e8bc4a');[boule(c,*rayon16(p,72*d+i*20-54,4.4*k),.9*k,'#c83a5c') for d in range(5)]
        for x,y in ((126,300),(236,294),(146,360)):
            trait16(c,(180,y+24),(x,y),'#c87a70',2)
            for dx,dy in ((-9,0),(9,2),(0,13)):c.fill(s3([(x+dx,y+dy-10),(x+dx+7.5,y+dy+5),(x+dx-7.5,y+dy+5)]),'#4a3432');c.fill(s3([(x+dx,y+dy-10),(x+dx,y+dy+5),(x+dx-7.5,y+dy+5)]),'#7a5a50')
    return t,f

@carte('trifolium-incarnatum','colline','crepuscule')
def incarnat24():
    F=((180,140,1.15),(96,206,.94),(266,198,.96),(44,312,.74),(318,306,.74));Q=[]
    def t(c):
        Q.extend(pieds(c,[(x,y+54*k) for x,y,k in F],w=5,col='#9fb884'))
        for i,q in enumerate(Q):
            poils(c,q,18,6,'#f6f6e0')
            for n,j in enumerate((10,19,28) if not i else (18,28)):s=(-1)**(n+i);p=rayon16(q[j],di(q,j)+s*54,34);trefle(c,p,di(q,j)+s*60,31 if i<3 else 25,15 if i<3 else 12,KA[n%2],q[j],coeur=False,kind='spatule',ec=92)
    def f(c):
        for x,y,k in F:
            b=V(x,y+52*k)
            for n in range(15):
                t=n/14;w=18*k*math.sin(math.pi*(.18+.72*(1-t))**.9)+5*k
                for s in np.linspace(-1,1,5):
                    s=s+(.25 if n%2 else -.25);p=V(x+s*w*.9,y+(46-t*96)*k);petale(c,p,-90+s*46,15*k,3.7*k,*(('#b01f34','#de4450') if (n+int(s*2))%2 else ('#c42a3e','#ee6a68')),'petale')
            for s in (-1,0,1):petale(c,(x+s*3*k,y-48*k),-90+s*22,13*k,3.2*k,'#f0a0a0','#ffd0c8','petale')
            for s in range(-3,4):petale(c,b,-90+s*26,13*k,2,'#8fa870','#c0d09a','lance')
    return t,f

@carte('lathyrus-tuberosus','colline','hiver')
def macusson24():
    P=[((180,522),(70,430),(290,280),(176,130)),((178,500),(60,460),(30,330),(70,216)),((182,500),(300,460),(330,330),(290,206))];Q=[]
    def t(c):
        for p in P:Q.append(liane(c,p,5,'#8fb47c'))
        for i,q in enumerate(Q):
            for n,j in enumerate((8,15,22,29,36) if not i else (14,23,32)):
                s=(-1)**(n+(i==2));a=di(q,j)+s*66;p=rayon16(q[j],a,18);trait16(c,q[j],p,'#8fb47c',2.4)
                for d in (-34,34):feuille(c,p,a+d,52-n*2,13,'ovale',*KC[int(d>0)],veins=2)
                for d in (-1,1):feuille(c,q[j],di(q,j)+d*38,17,4,'lance',*KC[0],veins=0)
                vrille(c,p,a,34,s)
        for x,y,r in ((120,506,13),(236,508,15),(180,514,12)):trait16(c,(180,492),(x,y),'#8a6a4a',2.4);ell_(c,x,y,r*1.2,r*.8,'#5a3a2e');ell_(c,x-2,y-2,r*.8,r*.5,'#8a5e48')
    def f(c):
        for i,(x,y,n) in enumerate(((176,136,5),(72,228,4),(288,216,4),(232,278,4))):
            b=V(x,y+46);trait16(c,Q[(0,1,2,0)[i]][(34,32,32,18)[i]],b,'#a3b87c',2.6);trait16(c,b,(x,y-22),'#a3b87c',2.6)
            for m in range(n):
                s=(-1)**m;p=V(x+s*(21-m*2.4),y+30-m*17);trait16(c,(x,p[1]+10),p,'#a3b87c',1.8);pois(c,*p,20-m*1.4,-90+s*26,('#cc2f74','#f06aa0'),('#a8205c','#d84a84'),'#a0185a')
    return t,f

@carte('helianthemum-nummularium','mur','aube')
def helian24():
    F=((180,200,42),(108,252,36),(256,244,37),(54,330,31),(308,322,31),(150,336,30),(224,330,30));Q=[]
    def t(c):
        for s in (-1,1):
            q=tige(c,((180,518),(180+s*80,504),(180+s*150,500)),4,2.6,'#a87a5c')
            for j in range(8,40,6):
                for d in (-1,1):feuille(c,q[j],di(q,j)+d*56,28,6.6,'ovale',*KA[(j//6)%2],veins=1)
        Q.extend(pieds(c,F,w=4,col='#a8845c'))
        for i,q in enumerate(Q):paires(c,q,(7,13,19,25,31),33 if i<3 else 27,7.6 if i<3 else 6.4,'ovale',KA if i%2 else SAUGE,ec=56,veins=1)
    def f(c):
        for x,y,r in F:
            fleur5(c,x,y,r,.53,'#f0c022','#ffe458',o=-90+x%40)
            for d in range(5):petale(c,(x,y),-90+x%40+72*d,r*.34,r*.15,'#eaa01c','#f4b838','petale')
            for i in range(26):boule(c,*rayon16((x,y),i*137,r*.27*math.sqrt((i+.5)/26)),1.9,'#f8a820' if i%3 else '#fff0a0')
        for x,y in ((142,286),(222,282)):
            tige(c,((x,y+22),(x+2,y-4),(x+12,y+2)),2.2,1.8,'#a8845c');petale(c,(x+11,y),78,20,7,'#a8804e','#d8b47c','ovale')
    return t,f

@carte('phlomis-fruticosa','mur','ete')
def jerusalem24():
    F=((180,150),(88,216),(274,208));Q=[]
    def t(c):
        Q.extend(rame22(c,F,9,'#b0a888'))
        for i,q in enumerate(Q):
            for n,j in enumerate((8,15,22,29,36) if not i else (17,25,33)):
                for s in (-1,1):feuille(c,q[j],di(q,j)+s*(62-n*3),(80-n*7) if not i else 64-n*6,(22-n*1.4) if not i else 18-n,'ovale',*GRIS[(n+(s>0))%2],veins=4,cv=s*.2)
    def f(c):
        for i,((x,y),k) in enumerate(zip(F,(1.15,.92,.94))):
            for yy,kk in ((y,k),(y+104*k,k*.86)) if not i else ((y,k),):
                for s in (-1,1):feuille(c,(x,yy+12*kk),-90+s*92,48*kk,15*kk,'ovale',*GRIS[int(s>0)],veins=3)
                for d in range(13):
                    a=-180+d*15;b=rayon16((x,yy),a,14*kk);e=rayon16(b,a,30*kk);petale(c,b,a,36*kk,6.6*kk,'#e2a81e','#ffd848','goutte');petale(c,e,a+(40 if a>-90 else -40),14*kk,7*kk,'#eab42a','#ffe470','petale')
                for n in range(15):petale(c,(x,yy+6*kk),-180+n*12.8,19*kk,3*kk,'#8fa47e','#c4d0a4','lance')
                ell_(c,x,yy+5*kk,12*kk,8*kk,'#7f9468')
    return t,f

@carte('filipendula-vulgaris','colline','hiver')
def filipendule24():
    F=((180,146),(104,222),(262,214));Q=[]
    def t(c):
        for n,(a,L) in enumerate(((-172,150),(-8,150),(-152,160),(-28,160),(-130,150),(-50,150))):
            e=rayon16(B0,a,L);P=[rep((180,518),a,L,-(a+90)*-.004,u,0) for u in np.linspace(0,L,40)];c.line(s3(P),'#a3bc7c',2.6)
            for i in range(13):
                p=P[6+int(i*2.5)];l=(20 if i%2 else 11)*(1.1-.03*i);b=di(np.array(P),min(37,6+int(i*2.5)))
                for s in (-1,1):feuille(c,p,b+s*72,l,l*.34,'senecon',*KA[(n+i)%2],veins=0)
        Q.extend(pieds(c,F,w=5,col='#b08a6a'))
    def f(c):
        for (x,y),k in zip(F,(1.2,.92,.94)):
            b=V(x,y+48*k);E=[]
            for i in range(30):
                u=math.sqrt((i+.5)/30);p=V(x+62*k*u*math.cos(i*2.4),y-2-36*k*u*math.sin(i*2.4)-12*k*abs(math.cos(i*2.4))*u);E.append(p);trait16(c,b,p,'#b89a78',1.5)
            for i,p in enumerate(E):
                if i%4==3:boule(c,*p,5*k,'#d88a8a','#ffe8e0');continue
                for d in range(6):petale(c,p,60*d+i*13,10.4*k,4*k,'#ece6e2','#fffdf6','petale')
                for d in range(9):trait16(c,p,rayon16(p,40*d,7.4*k),'#f8f0d0',1);
                boule(c,*p,2.3*k,'#e8c860')
    return t,f

@carte('hypericum-androsaemum','colline','crepuscule')
def androseme24():
    F=((180,150),(90,214),(272,206));Q=[]
    def t(c):
        Q.extend(rame22(c,F,8,'#b0705a'))
        for i,q in enumerate(Q):
            for n,j in enumerate((8,16,24,32) if not i else (18,27,35)):
                for s in (-1,1):feuille(c,q[j],di(q,j)+s*(72-n*3),(94-n*10) if not i else 70-n*7,(35-n*3.4) if not i else 26-n*2.4,'ovale',*KB[(n+(s>0))%2],veins=5)
    def f(c):
        for i,((x,y),k) in enumerate(zip(F,(1.1,.92,.94))):
            for dx,dy,m in ((0,-20,0),(-32,-2,1),(32,-4,1),(-16,18,2),(18,18,3)):
                p=V(x+dx*k,y+dy*k);trait16(c,(x,y+34*k),p,'#b0805a',2.4)
                if not m or (i and m==1):
                    fleur5(c,*p,22*k,.44,'#f0bc26','#ffe05a',o=-90+dx,co='#a8c05c',cr=.2)
                    for d in range(24):e=rayon16(p,15*d,19*k*(1 if d%2 else .8));trait16(c,p,e,'#f8d84a',1.1);boule(c,*e,1.4,'#e08a1c')
                    boule(c,*p,4*k,'#9ab85a')
                else:
                    for d in range(5):petale(c,p,90+72*d,17*k,7*k,'#7fae62','#b4d88a','ovale')
                    col=('#c8403c','#3a2430','#e0705a')[(m+i)%3];ell_(c,p[0],p[1]-1,10*k,11*k,col);boule(c,p[0]-2,p[1]-3,4.4*k,mix(col,'#ffffff',.3))
    return t,f

@carte('geranium-columbinum','ville','hiver')
def colombin24():
    F=((180,150,31),(96,206,27),(266,196,27),(52,296,24),(310,286,24),(140,290,25),(226,282,25));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=3,col='#b0686a'))
        for n,(x,y,a,L) in enumerate(((56,436,-166,58),(304,432,-14,58),(112,470,-146,50),(250,472,-34,50),(180,420,-90,54),(90,366,-130,46),(272,360,-50,46))):
            tige(c,((180,514),((180+x)/2,y+32),(x,y)),2.6,2,'#b0686a');main24(c,V(x,y),a,L,KA[n%2],7,38,3,.062)
    def f(c):
        for x,y,r in F:
            for d in range(5):petale(c,(x,y),-90+72*d+36,r*1.02,r*.17,'#7fa86a','#b4d08c','lance')
            for d in range(5):
                a=-90+72*d;petale(c,(x,y),a,r*.96,r*.38,'#c86ac0','#f0a4e2','petale')
                for g in (-10,0,10):trait16(c,(x,y),rayon16((x,y),a+g,r*.72),'#a03a98',1.1)
            boule(c,x,y,r*.13,'#fbe4f4');[boule(c,*rayon16((x,y),36*i,r*.22),1.3,'#6a4aa8') for i in range(10)]
        for x,y in ((118,258),(246,252),(184,246)):bec(c,x,y,-90,46,'#a8524e','#d0806a')
    return t,f

@carte('orchis-anthropophora','colline','ete')
def pendu24():
    F=((180,116,1),(96,212,.8),(266,202,.82));Q=[]
    def t(c):
        rosette(c,B0,124,20,'lance',KA,(-166,-140,-116,-64,-40,-14),.15,veins=0)
        Q.extend(pieds(c,F,w=7,col='#a3bc6e',fin=.5))
    def f(c):
        for (x,y,k),q in zip(F,Q):
            N=11 if k==1 else 8;j0=17
            for n in range(N):
                t=n/(N-1);p=pt(q,j0+t*22);s=(-1)**n;h=V(p[0]+s*(21-8*t)*k,p[1]);z=(1-.35*t)*k*1.16
                trait16(c,p,h,'#b4c47c',3)
                L='#d8b84a';M='#f2dc7e'
                petale(c,h+V(0,1),90,25*z,4.2*z,L,M,'spatule')
                for d in (-1,1):petale(c,h+V(0,5*z),90+d*44,17*z,2*z,L,M,'petale');petale(c,h+V(d*1.2,21*z),90+d*19,17*z,2.2*z,L,M,'petale')
                petale(c,h+V(0,5*z),-90,19*z,10.5*z,'#8fae52','#c4d886','petale')
                for d in (-20,0,20):trait16(c,h,rayon16(h+V(0,3*z),-90+d,11*z),'#8a3a34',1.2)
            petale(c,(x,y+4),-90,16*k,6*k,'#8fae52','#c4d886','petale')
    return t,f

@carte('himantoglossum-robertianum','ville','hiver')
def barlie24():
    def t(c):
        for n,(a,L,R) in enumerate(((-172,138,35),(-8,138,35),(-148,142,35),(-32,142,35),(-120,136,31),(-60,136,31))):feuille(c,(180,520),a,L,R,'ovale',*LUIS[n%2],veins=0);nerv(c,(180,520),a,L,R,0,'ovale','#8fc8a0',V=(-.6,-.3,.3,.6),w=1)
        tige(c,(B0,(178,360),(180,116)),16,9,'#a3b47c')
        for n,(y,s) in enumerate(((402,-1),(376,1),(350,-1))):feuille(c,(180,y),-90+s*28,72,12,'lance',*KB[n%2],veins=0)
    def f(c):
        for r in range(9):
            y=326-r*25;w=42-r*2.6;z=1.24-r*.06
            for s in ((-1,1,0) if r%2 else (-.62,.62)):
                p=V(180+s*w,y);petale(c,(180+s*w*.3,y+4),-90+s*52,40*z,5*z,'#7a8a5a','#b0b87e','lance')
                for a in (-90,-132,-48):petale(c,p,a,21*z,8.6*z,'#6a3a62','#a06a92','ovale')
                petale(c,p+V(0,-2),90,24*z,8.6*z,'#c07ab8','#eebce4','spatule')
                for d in (-1,1):petale(c,p+V(0,4*z),90+d*48,19*z,4*z,'#b468ac','#dc9cd0','petale');petale(c,p+V(d*2.4*z,16*z),90+d*17,15*z,4.4*z,'#b468ac','#e0a4d6','petale')
                for d in (-3,0,3):boule(c,p[0]+d*z,p[1]+(7+abs(d))*z,1.4*z,'#8a1a6a','#c05aa0')
                boule(c,p[0],p[1]-1,3.4*z,'#f4e6f0')
        for a in (-110,-90,-70):petale(c,(180,116),a,24,7.6,'#6a3a62','#a06a92','ovale')
    return t,f

@carte('serapias-lingua','colline','aube')
def langue24():
    F=((180,150,1.12),(92,224,.86),(270,214,.88));Q=[]
    def t(c):
        for n,(a,l) in enumerate(((-164,134),(-16,134),(-140,150),(-40,150),(-116,150),(-64,150))):feuille(c,B0,a,l,9,'epee',*KB[n%2],veins=0,cv=-(a+90)*.006)
        Q.extend(pieds(c,F,w=6,col='#b08a7a'))
    def f(c):
        for (x,y,k),q in zip(F,Q):
            for n,(dy,s) in enumerate(((116,-1),(76,1),(36,-1),(0,1)) if k>1 else ((76,-1),(38,1),(0,-1))):
                p=V(x,y+dy*k)+V(s*9*k,0);z=k*(1-.0*n)
                petale(c,(x,y+(dy+10)*k),-90-s*12,54*z,9*z,'#8a5a78','#b88aa4','ovale')
                h=p+V(s*6*z,-6*z);petale(c,h+V(-s*8*z,6*z),-90+s*50,44*z,10.5*z,'#a8708e','#d8a8c0','ovale')
                for d in (-9,0,9):trait16(c,rayon16(h,-90+s*50+d,4*z),rayon16(h,-90+s*50+d*.5,30*z),'#7a3a5e',1.1)
                for d in (-1,1):petale(c,h,90-s*18+d*58,13*z,6*z,'#4a1426','#70243a','petale')
                petale(c,h+V(0,2*z),90-s*22,45*z,10.5*z,'#c04a58','#ee9088','ovale')
                for d in (-5,0,5):trait16(c,rayon16(h,90-s*22+d,10*z),rayon16(h,90-s*22+d,35*z),'#f8c4b0',1.1)
                ell_(c,h[0],h[1]+4*z,4*z,3.4*z,'#1e0a14')
    return t,f

@carte('cornus-mas','colline','hiver')
def cornouiller24():
    F=((180,120),(92,186),(270,178),(50,296),(312,288));Q=[]
    def t(c):
        Q.extend(rame22(c,F,9,'#9a7a5e'))
        for i,q in enumerate(Q):
            for n,j in enumerate((8,15) if not i else (19,)):
                for s in (-1,1):feuille(c,q[j],di(q,j)+s*64,76 if not i else 58,23 if not i else 18,'ovale',*CLAIR[(n+(s>0))%2],veins=0,cv=s*.1);nerv(c,q[j],di(q,j)+s*64,76 if not i else 58,23 if not i else 18,s*.1,'ovale','#f2fcd4',V=(-.62,-.32,.32,.62),w=1.2)
            for j in (23,29,35):
                for s in (-1,1):trait16(c,q[j],rayon16(q[j],di(q,j)+s*48,22),'#9a7a5e',2.6)
    def f(c):
        for i,q in enumerate(Q):
            P=[q[39]]+[rayon16(q[j],di(q,j)+s*48,22) for j in (23,29,35) for s in (-1,1)]
            for m,p in enumerate(P):
                for d in (45,135,225,315):petale(c,p,d,9,4.4,'#a8944a','#d8c87a','petale')
                for d in range(11):
                    e=rayon16(p,d*137,14.5*math.sqrt((d+.7)/11));trait16(c,p,e,'#c8b43c',1.3);[petale(c,e,90*g+45+d*20,5.4,1.9,'#e8be22','#ffe862','lance') for g in range(4)]
        for x,y in ((116,418),(250,414),(140,440),(228,442)):trait16(c,(x,y-22),(x,y-10),'#9a7a5e',2);ell_(c,x,y,8.4,12.4,'#b01c30');ell_(c,x-2.6,y-2,4,8,'#e0505a')
    return t,f

@carte('hyacinthus-orientalis','ville','nuit')
def jacinthe24():
    F=((180,128,1),(92,232,.74),(272,224,.76))
    def t(c):
        for i,(x,y) in enumerate(((52,330),(96,286),(138,330),(222,330),(266,286),(310,330))):rub23(c,((180+(x-180)*.1,522),(180+(x-180)*.55,450),(x-(x-180)*.1,y+70),(x,y)),19,LUIS[i%2])
        for x,y,k in F:tige(c,(B0,((180+x)/2,(y+522)/2),(x,y)),11*k,7*k,'#8fae78')
    def f(c):
        for x,y,k in F:
            E=[(r,s) for r in range(7) for s in ((-1,1,0) if r%2 else (-.56,.56))]
            for r,s in E:
                p=V(x+s*30*k*(1-.03*r),y+(168-r*26)*k);a=-90+s*74 if s else 90;b=rayon16(p,a+180,13*k);trait16(c,b,p,'#5a5ac0',10*k);trait16(c,b,p,'#8a8ae4',4*k)
                for d in range(6):petale(c,p,a+60*d,19*k,4.8*k,'#6a6ad2','#a8acf6','petale');trait16(c,p,rayon16(p,a+60*d,14*k),'#4a48ac',1.1)
                boule(c,*p,2.6*k,'#3a388a')
            for d in (-26,0,26):petale(c,(x,y+4),-90+d,17*k,5*k,'#6a8ab0','#a8c0d8','ovale')
    return t,f

@carte('berberis-vulgaris','colline','braise')
def vinette24():
    F=((180,120),(90,190),(272,182),(50,308),(312,300));Q=[]
    def t(c):
        Q.extend(rame22(c,F,8,'#b0a070'))
        for i,q in enumerate(Q):
            for n,j in enumerate((8,14,20,26,32,38) if not i else (17,24,31,38)):
                for d in (-28,0,28):trait16(c,q[j],rayon16(q[j],di(q,j)+(-1)**(n+1)*70+d,15),'#f2e2a8',2)
                a=di(q,j)+(-1)**n*62
                for d in (-40,0,40):feuille(c,q[j],a+d,44 if not d else 34,12.5 if not d else 10,'spatule',*KA[(n+(d>0))%2],veins=2,crn=.06,k=8)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((11,20,29,37) if not i else (20,30,38)):
                s=(-1)**(n+1);b=q[j];e=b+V(s*20,50);c.line(s3(bez(b,b+V(s*18,6),e,T)),'#b0a05a',2);fr=(n+i)%2
                for m in range(8):
                    p=bez(b,b+V(s*18,6),e,np.array([.3+.1*m]))[0];z=(-1)**m
                    if fr:
                        k=p+V(z*7,9);trait16(c,p,k,'#b0a05a',1.2);ell_(c,*k,4.4,8,'#b8202c');ell_(c,k[0]-1.3,k[1]-1,2,5,'#f07a6a')
                    else:
                        k=p+V(z*8,2);[petale(c,k,60*d,6.6,3.5,'#e8b41e','#ffe45c','petale') for d in range(6)];boule(c,*k,1.9,'#8fae3c')
    return t,f

@carte('sparganium-erectum','canal','crepuscule')
def rubanier24():
    def t(c):
        for i,(x,y) in enumerate(((30,250),(72,170),(116,236),(146,130),(226,136),(252,240),(296,176),(334,260))):rub23(c,((180+(x-180)*.14,518),(180+(x-180)*.34,400),(x-(x-180)*.12,y+110),(x,y)),14,KA[i%2])
        tige(c,(B0,(182,360),(180,130)),8,5,'#9fbc6c')
        for s,y,x,z in ((-1,330,106,214),(1,290,258,196)):tige(c,((180,y+40),((180+x)/2,y+16),(x,z)),5,3.4,'#9fbc6c');rub23(c,((180,y+44),(180+s*36,y+6),(180+s*76,y-30),(180+s*104,y-86)),10,CLAIR[0])
    def f(c):
        def fem(x,y,r):
            for i in range(30):a=i*12;petale(c,rayon16((x,y),a,r*.55),a,r*.62,r*.11,'#6f9a48','#a8cc70','lance')
            noeud15(c,(x,y),r*.82,34,('#8fb45a','#c0d888','#7aa04a'))
            for i in range(14):e=rayon16((x,y),i*26,r*1.14);trait16(c,rayon16((x,y),i*26,r*.7),e,'#f4f6dc',1.2)
        def mal(x,y,r):
            for i in range(26):e=rayon16((x,y),i*13.8,r*(1 if i%2 else .78));trait16(c,(x,y),e,'#f6f2da',1.2);boule(c,*e,1.5,'#fffbe8')
            noeud15(c,(x,y),r*.6,16,('#e8dca0','#faf4cc'))
        for x,y,r in ((180,300,23),(180,250,21),(128,272,20),(238,256,20)):fem(x,y,r)
        for x,y,r in ((180,206,14),(180,176,13),(180,149,12),(180,125,10),(112,232,12),(106,208,11),(252,220,12),(258,194,11)):mal(x,y,r)
        for y,a in ((500,0),(511,1)):c.line(s3([(x,y+2.4*math.sin(x*.09+a)) for x in range(44,318,4)]),'#d8d8ec',2)
    return t,f

@carte('potentilla-recta','canal','aube')
def recta24():
    F=((180,140,41),(98,196,36),(262,188,37),(140,248,31),(222,244,31));Q=[]
    def t(c):
        q=tige(c,(B0,(178,400),(180,268)),9,6,'#a8aa72');poils(c,q,24,7,'#f6f2dc')
        for x,y,_ in F:z=tige(c,((180,300),((180+x)/2,y+70),(x,y)),4.4,3,'#a8aa72');poils(c,z,10,5,'#f6f2dc')
        for n,(y,s,L) in enumerate(((470,-1,80),(458,1,80),(410,-1,70),(398,1,70),(346,-1,56),(338,1,56))):
            p=V(180+s*(52-n*4),y-26);tige(c,((180,y+12),(180+s*24,y-2),p),3.4,2.6,'#a8aa72');a=-90+s*56
            for d in (-76,76,-38,38,0):feuille(c,p,a+d,L*(1-abs(d)*.004),L*.155,'spatule',*KA[(n//2+(d>0))%2],veins=3,crn=.16,k=8)
    def f(c):
        for x,y,r in F:
            for d in range(5):petale(c,(x,y),-54+72*d,r*.94,r*.16,'#8fa870','#bccc94','lance')
            echancre24(c,x,y,r,.38,'#efe488','#fff9b8',e=8)
            for d in range(5):petale(c,(x,y),-90+72*d,r*.3,r*.12,'#eec23e','#f6d45c','petale')
            boule(c,x,y,r*.14,'#e8b02e');[boule(c,*rayon16((x,y),i*24,r*.25),1.5,'#e89a1c') for i in range(15)]
    return t,f

@carte('athyrium-filix-foemina','mur','nuit')
def femelle24():
    def dent(c,b,a,L,n,r,K,cv):
        P=np.array([rep(b,a,L,cv,u,0) for u in np.linspace(0,L,40)]);c.fill(s3(taper(P,4.4,1.3)),'#a87a5a')
        for i in range(n):
            t=.12+.85*i/(n-1);q=rep(b,a,L,cv,t*L,0);u=i/(n-1);l=r*(math.sin(math.pi*min(1,.18+u*.5))**.9 if u<.4 else (1-((u-.4)/.6)**1.3)*.98+.03);d=a+math.degrees(cv*t)
            for s in (-1,1):
                z=d+s*72;m=max(3,int(l/5.6));c.line(s3([q,rayon16(q,z,l*.97)]),K[i%2][1],1.4)
                for j in range(m):
                    p=rayon16(q,z,l*(.08+.88*j/m));g=l*.26*(1-.66*j/m)+1.4
                    for v in (-1,1):petale(c,p,z+v*58,g,g*.24,*K[i%2][:2][::v],'laiteron')
                petale(c,rayon16(q,z,l*.84),z,l*.2,l*.035,*K[i%2][:2],'lance')
        petale(c,rep(b,a,L,cv,L*.95,0),a+math.degrees(cv),L*.08,2.6,*K[0][:2],'lance')
    def t(c):
        for a,L,v in ((-164,206,.42),(-16,206,-.42),(-140,276,.46),(-40,276,-.46)):dent(c,(180,520),a,L,17,56,KB,v)
    def f(c):
        for a,L,v in ((-114,352,.34),(-66,352,-.34),(-90,400,.05)):dent(c,(180,522),a,L,24,66,CLAIR,v)
        for d in range(9):petale(c,(168+d*3,520),-132+d*10,24,3,'#6a4438','#a07258','lance')
    return t,f

if __name__=='__main__':
    from multiprocessing import Pool
    cv2.setNumThreads(1)
    with Pool() as pool:pool.map(rendre,sys.argv[1:] or list(RECETTES),chunksize=1)
