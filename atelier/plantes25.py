"""Lot 25. Dessins des cartes, sur le modele d'atelier/modele_dessin.py."""
import plantes24
from plantes24 import *

RECETTES=plantes24.RECETTES
RECETTES.clear()

def rayons25(c,x,y,r,n,w,ca,cb,kind='petale',o=-90,r0=0):
    """n pétales réguliers, à partir de r0 du centre."""
    for i in range(n):a=o+360*i/n;petale(c,rayon16((x,y),a,r0),a,r-r0,r*w,ca,cb,kind)
def coeur25(c,x,y,r,n,ca,cb):
    """Cœur de capitule en petits grains."""
    ell_(c,x,y,r,r,ca)
    for i in range(n):boule(c,*rayon16((x,y),i*137.5,r*.9*math.sqrt((i+.5)/n)),r*.17,cb)
def cigare25(c,p,a,L,R,n,f):
    """Épi : n rangs de la base au sommet ; f(c,point,cote,t)."""
    for i in range(n):
        t=i/(n-1);w=R*math.sin(math.pi*(.2+.72*t))**.7;b=rayon16(p,a,L*t)
        for s in np.linspace(-1,1,5 if i%2 else 4):f(c,rayon16(b,a+90,w*s),s,t)
def gueule25(c,p,s,k,haut,bas,t=None):
    """Petite fleur à deux lèvres, tournée vers le côté s."""
    a=-90+s*64;petale(c,p,a,17*k,5*k,*bas,'spatule');e=rayon16(p,a,13*k)
    petale(c,e,a-s*46,13*k,5.6*k,*haut,'petale')
    for d in (26,58,92):petale(c,e,a+s*d,14*k,5.4*k,*bas,'petale')
    if t:boule(c,*rayon16(e,a+s*40,5*k),1.7*k,t)
def attache25(c,Q,p,col,w=2.4,bas=36):
    """Pédoncule de p jusqu'au point de tige le plus proche, un peu plus bas."""
    z=p+V((180-p[0])*.1,bas);q=min((q[j] for q in Q for j in range(6,40)),key=lambda u:np.hypot(*(u-z)));tige(c,(q,(q+p)/2+V(0,6),p),w,w*.8,col)
def ombre25(c,p,a,L,K,n=7,ec=25):
    """Feuille de chanvre : folioles étroites et dentées, en éventail."""
    for i in sorted(range(n),key=lambda i:-abs(i-(n-1)/2)):d=i-(n-1)/2;feuille(c,p,a+d*ec,L*(1-.15*abs(d)),L*.095,'lance',*K[i%2],veins=3,crn=.16,k=9)

@carte('cannabis-sativa','colline','nuit')
def chanvre25():
    Q=[]
    def t(c):
        q=tige(c,(B0,(176,340),(180,120)),10,5,'#93b072');Q.append(q)
        for n,j in enumerate((5,11,17,23,29,34)):
            for s in (-1,1):p=q[j]+V(s*(62-n*8),-16-n*2);tige(c,(q[j],(q[j]+p)/2+V(0,-7),p),3.4,2.6,'#93b072');ombre25(c,p,-90+s*(74-n*8),90-n*8,KA if (n+(s>0))%2 else KB)
    def f(c):
        q=Q[0]
        for n,j in enumerate((20,25,30,35,39)):
            for s in (-1,0,1):
                b=q[j]+V(s*(17-n*2.4),-4)
                for d in range(9):petale(c,b+V((d-4)*1.5,14-abs(d-4)*2),-90+(d-4)*11+s*16,30-n,5,*(('#a6bf62','#d6e598') if d%2 else ('#86a852','#bcd480')),'lance')
                for d in range(7):e=b+V(0,-3);trait16(c,e,rayon16(e,-90+(d-3)*26,14),'#f0c888',1.2)
    return t,f

@carte('passiflora-edulis','ville','ete')
def maracudja25():
    P=[((180,522),(70,420),(290,290),(180,120)),((178,505),(60,450),(30,330),(78,190)),((182,505),(310,450),(330,320),(286,196))];Q=[]
    def t(c):
        for p in P:Q.append(liane(c,p,6,'#9cb070'))
        for i,q in enumerate(Q):
            for n,j in enumerate((7,14,22,31) if not i else (12,21,31)):
                s=(-1)**(n+i);a=di(q,j)+s*72;p=rayon16(q[j],a,20);trait16(c,q[j],p,'#9cb070',3)
                for d in (-44,44,0):feuille(c,p,a+d,78-n*6 if not d else 62-n*5,19 if not d else 15,'ovale',*LUIS[(n+(d>0))%2],veins=3,crn=.06,k=9)
                vrille(c,q[j],a-s*50,40,s)
    def f(c):
        for x,y,r in ((180,176,60),(92,268,45)):
            rayons25(c,x,y,r,10,.2,'#dfe6d8','#fffef6','ovale')
            for i in range(54):
                a=i*6.667;m=rayon16((x,y),a,r*.42);e=rayon16((x,y),a+(8 if i%2 else -8),r*(.86 if i%2 else .76))
                trait16(c,(x,y),m,'#5a2a80',2.2);trait16(c,m,e,'#ffffff',1.7)
            ell_(c,x,y,r*.17,r*.17,'#d9e6a0')
            for i in range(5):a=-90+72*i;e=rayon16((x,y),a,r*.34);trait16(c,(x,y),e,'#c8dc88',3);petale(c,rayon16(e,a+90,-r*.1),a+90,r*.2,r*.05,'#e8c23a','#f8e27a','ovale')
            for i in range(3):e=rayon16((x,y),30+120*i,r*.27);trait16(c,(x,y),e,'#8a5a8a',2.6);boule(c,*e,r*.065,'#b9d27a')
        for x,y,r,co in ((274,272,26,'#5a2450'),(250,366,23,'#7a3060')):
            trait16(c,(x-6,y-r-20),(x,y-r),'#9cb070',3);ell_(c,x,y,r,r*1.14,co);ell_(c,x-r*.3,y-r*.3,r*.45,r*.55,mix(co,'#ffffff',.25));ell_(c,x-r*.36,y-r*.42,r*.16,r*.2,'#f0d0e4')
    return t,f

@carte('eriobotrya-japonica','ville','ete')
def nefle25():
    F=((180,210),(84,290),(278,280));Q=[]
    def t(c):
        Q.extend(rame22(c,F,12,'#9a8468'))
        for i,q in enumerate(Q):
            p=q[39];L=126 if not i else 100
            for n,a in enumerate((-178,-2,-152,-28,-126,-54,-90)):feuille(c,p+V(0,14),a+(12 if a>-90 else -12)*(a!=-90),L*(1-.02*n),L*.2,'ovale',*(LUIS if n%2 else SOMBRE)[n%2],veins=8,crn=.06,k=10,lw=2)
            for a in (100,80):feuille(c,p+V(0,20),a+(34 if a>90 else -34),L*.72,L*.15,'ovale',*SOMBRE[0],veins=7,crn=.06,k=9)
    def f(c):
        for (x,y),k in zip(F,(1.15,.92,.94)):
            for dx,dy in ((0,-34),(-24,-20),(24,-22),(-38,4),(38,2),(-13,0),(14,2),(0,24)):
                p=V(x+dx*k,y+dy*k);trait16(c,(x,y+26*k),p,'#a88a5e',3);r=15*k;ell_(c,*p,r,r*1.1,'#e08a22');ell_(c,p[0]-r*.2,p[1]-r*.2,r*.7,r*.78,'#f6b040');boule(c,p[0]-r*.34,p[1]-r*.36,r*.26,'#ffe2a0')
                for d in range(5):petale(c,p+V(0,r*.86),72*d,r*.3,r*.1,'#6a4a2e','#8a6a42','lance')
    return t,f

@carte('olea-europaea','mur','ete')
def olivier25():
    F=((180,116),(76,190),(286,182),(44,316),(318,306));Q=[]
    def t(c):
        Q.extend(rame22(c,F,11,'#a39a86'))
        for i,q in enumerate(Q):
            for n,j in enumerate(range(10 if not i else 16,40,4)):
                for s in (-1,1):feuille(c,q[j],di(q,j)+s*(50-n),62-n*2.6,8.6,'lance',*(('#7f9a80','#b6c9ac','#eef4de') if (n+(s>0))%2 else ('#5f8068','#8fa98c','#dbe6cc'),)[0],veins=1)
            feuille(c,q[39],di(q,38),44,7.5,'lance','#7f9a80','#b6c9ac','#eef4de',veins=1)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((14,21,28,35) if not i else (20,27,34)):
                s=(-1)**(n+i);p=q[j]+V(s*15,20);trait16(c,q[j],p,'#a9b08a',2);co=('#3a2440','#8fa83e','#6a3a5a')[(n+i)%3]
                ell_(c,p[0],p[1]+10,10.5,14,co);ell_(c,p[0]-3,p[1]+6,4.6,7,mix(co,'#ffffff',.32));boule(c,p[0]-4,p[1]+3,1.9,'#ffffff')
    return t,f

@carte('forsythia-viridissima','ville','crepuscule')
def forsythia25():
    F=((180,112),(104,140),(258,136),(44,232),(318,226));Q=[]
    def t(c):
        Q.extend(rame22(c,F,8,'#a8905e'))
        for i,q in enumerate(Q):
            for n,j in enumerate((31,35,39)):
                for s in (-1,1):feuille(c,q[j],di(q,min(j,38))+s*32,30-n*3,7,'lance',*CLAIR[n%2],veins=1,crn=.05)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate(range(10 if not i else 15,38,4)):
                for s in ((-1,1) if n%2 else (1,-1)):
                    p=q[j]+V(s*13,7);trait16(c,q[j],p,'#b0a04a',2.2);a=90-s*34
                    ell_(c,*p,4.4,4.4,'#a8b04a')
                    for d in (-62,62,-21,21):petale(c,p,a+d,27,6.2,'#eab41e','#ffe04e','spatule')
                    trait16(c,p,rayon16(p,a,8),'#e08a1a',3)
    return t,f

@carte('pittosporum-tobira','ville','aube')
def pitto25():
    F=((180,168),(82,244),(280,236));Q=[]
    def t(c):
        Q.extend(rame22(c,F,10,'#a09078'))
        for i,q in enumerate(Q):
            p=q[39];L=92 if not i else 76
            for n in range(11):a=-90+(n-5)*31;feuille(c,p+V(0,8),a,L*(1-.1*(n%2)),L*.2,'spatule',*LUIS[n%2],veins=0);trait16(c,p+V(0,8),rayon16(p+V(0,8),a,L*.8),'#cfe8b4',2)
            if not i:
                for s in (-1,1):feuille(c,q[16],di(q,16)+s*58,70,15,'spatule',*LUIS[int(s>0)],veins=1)
    def f(c):
        for (x,y),k in zip(F,(1.12,.9,.92)):
            for dx,dy in ((-30,-2),(30,-4),(0,-30),(-16,-20),(17,-21),(-14,10),(15,9),(0,-4)):
                p=V(x+dx*k,y+dy*k);rayons25(c,*p,17*k,5,.34,'#f2e6b0','#fffdea',o=-90+dx*2);boule(c,*p,3*k,'#c8d88a');[boule(c,*rayon16(p,72*d+dx*2-54,5.4*k),1.5*k,'#e2a83a') for d in range(5)]
    return t,f

@carte('lobelia-erinus','ville','nuit')
def lobelie25():
    F=((180,216),(110,248),(250,242),(56,318),(304,312),(146,316),(216,312),(40,410),(320,406),(96,398),(264,394),(180,386));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=3.4,col='#8fa46a'))
        for i,q in enumerate(Q):alt(c,q,(12,18,24,30,35),34,6.5,'spatule' if i%2 else 'lance',KA if i%3 else KB,ec=54,veins=0)
    def f(c):
        for n,(x,y) in enumerate(F):
            k=1.25 if n<3 else 1.05;z=-8+n*37%17;p=V(x,y)
            for d in (-24,24):petale(c,p,-90+z+d,20*k,4.4*k,'#3a3cae','#5f66d8','lance')
            for d in (-52,52,0):petale(c,p,90+z+d,29*k,11.5*k,'#4247c4','#7c86f0','petale')
            petale(c,p,90+z,13*k,5*k,'#f4f2ff','#ffffff','petale')
            for d in (-34,34):petale(c,p,90+z+d,9*k,3*k,'#f4f2ff','#ffffff','petale')
            ell_(c,x,y-3*k,3.6*k,5*k,'#2a2a7e')
        for x,y in ((146,196),(216,198),(84,292),(276,286)):petale(c,(x,y+12),-90,20,4.6,'#4a50c0','#8a92ec','ovale')
    return t,f

@carte('pontederia-lanceolata','canal','crepuscule')
def pontederie25():
    F=((172,118),(90,210),(268,196));Q=[]
    def t(c):
        for n,(x,y,a,L) in enumerate(((40,390,-112,128),(322,384,-68,128),(84,330,-102,126),(284,318,-76,128),(140,322,-94,120),(226,306,-84,118))):
            tige(c,((180+(x-180)*.35,522),((180+x)/2,y+84),(x,y)),8,5,'#8fb47c');feuille(c,(x,y),a,L,L*.175,'fleche' if n%2 else 'ovale',*(LUIS if n%2 else KB)[n%2],veins=0);nerv(c,(x,y),a,L,L*.16,0,'ovale','#d4eebc',V=(-.5,0,.5),w=1.1)
        Q.extend(pieds(c,[(x,y+74) for x,y in F],w=8,col='#9ab87c'))
    def f(c):
        for (x,y),k in zip(F,(1.1,.86,.88)):
            def fl(c,p,s,t):
                a=-90+s*74
                for d in (-50,-25,0,25,50):petale(c,p,a+d,15*k,3.6*k,*(('#6a58c0','#a294ee') if int(t*30+s*2)%2 else ('#7c68d0','#b6aaf6')),'ovale')
                boule(c,*rayon16(p,a-14,8*k),1.9*k,'#f8dc4a')
            petale(c,(x,y+92*k),-62,58*k,10*k,'#8fb878','#c4dca0','ovale');cigare25(c,(x,y+70*k),-90,96*k,16*k,11,fl)
    return t,f

@carte('tristagma-uniflorum','ville','hiver')
def ipheion25():
    F=((180,176,52),(92,246,43),(272,236,44),(50,358,34),(312,350,34))
    def t(c):
        for n in range(17):x=14+n*20.6;h=360+abs(n-8)*9+(n%3)*18;rub23(c,((180+(n-8)*3,522),(180+(n-8)*10,h+20),(x-(x-180)*.1,h-36),(x,h+34)),7.5,(GLAUQUE if n%2 else KB)[n%2])
        for x,y,r in F:tige(c,(B0,((180+x)/2+(180-x)*.14,(y+522)/2),(x,y)),4,3.4,'#a8a884')
    def f(c):
        for x,y,r in F:
            for o,ca,cb in ((-90,'#b4bfee','#e6eaff'),(-30,'#c6cff6','#f6f7ff')):
                for i in range(3):a=o+120*i;petale(c,(x,y),a,r,r*.28,ca,cb,'ovale');trait16(c,rayon16((x,y),a,r*.12),rayon16((x,y),a,r*.86),'#6a6cc0',1.8)
            ell_(c,x,y,r*.15,r*.15,'#e6f0c4')
            for i in range(6):petale(c,rayon16((x,y),60*i-90,r*.1),60*i-90,r*.16,r*.045,'#e6a42e','#f8cc58','ovale')
    return t,f

@carte('kalanchoe-delagoensis','mur','braise')
def kalan25():
    F=((180,196),(84,300),(278,290));Q=[]
    def t(c):
        for (x,y),k in zip(F,(1,.8,.8)):
            q=tige(c,((180+(x-180)*.3,522),(x,(y+522)/2),(x,y)),8*k,5*k,'#b08a80');Q.append(q)
            for n,j in enumerate(range(2,32,3)):
                for g in (-1,1,0) if n%2 else (-1,1):
                    a=-90+g*(66-n*2.6);L=(66-n*3)*k;b=q[j];petale(c,b,a,L,5.2*k,'#7a8a78','#b0b8a0','spatule')
                    for m in range(2,8):e=rayon16(b,a,L*m/8);trait16(c,e+V(-2.6*k,1),e+V(2.6*k,-1),'#6a3a48',1.8)
                    for d in (-26,0,26):petale(c,rayon16(b,a,L*.94),a+d,8*k,2.4*k,'#a86a6a','#d89a8a','ovale')
    def f(c):
        for (x,y),k in zip(F,(1.15,.88,.9)):
            for n in range(13):
                u=(n-6)/6;e=V(x+u*52*k,y-20*k-16*k*(1-u*u)*(1 if n%2 else .2));c.line(s3(bez(V(x,y+6),V(x+u*26*k,y-34*k),e,T)),'#b0706a',1.8)
                a=90-u*26;petale(c,e,a,11*k,6*k,'#8a5a5a','#b88a7a','ovale');petale(c,e+V(0,3),a,36*k,8*k,'#c83c2a','#f0744a','spatule')
                z=rayon16(e+V(0,3),a,31*k)
                for d in (-48,-16,16,48):petale(c,z,a+d,11*k,4*k,'#e05a3a','#ffa070','petale')
    return t,f

@carte('salvia-hispanica','ville','ete')
def chia25():
    F=((180,124),(84,214),(276,206));Q=[]
    def t(c):
        Q.extend(pieds(c,[(x,y+70) for x,y in F],w=8,col='#9ab47c'))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,14,22,30) if not i else (16,25,33)):
                for s in (-1,1):L=(98-n*14) if not i else 74-n*10;p=rayon16(q[j],di(q,j)+s*56,22-n*3);feuille(c,p,di(q,j)+s*78,L,L*.3,'ovale',*KB[(n+(s>0))%2],veins=5,crn=.09,k=9,pet=q[j],pc='#9ab47c')
    def f(c):
        for (x,y),k in zip(F,(1.15,.92,.94)):
            b=V(x,y+74*k);cigare25(c,b,-90,92*k,15*k,12,lambda c,p,s,t:petale(c,p,-90+s*56,14*k*(1.1-.4*t),5*k,*(('#7f9a72','#b8cc9a') if int(t*23+s*2)%2 else ('#6a8a7a','#a2bc9c')),'ovale'))
            for n,(s,t) in enumerate(((-1,.06),(1,.1),(-1,.28),(1,.34),(-1,.5),(1,.56),(0,.16),(0,.42))):gueule25(c,b+V(s*13*k,-92*k*t),s or (1 if n%2 else -1),.86*k,('#3e50c4','#6f86f0'),('#4c62d4','#90a4fa'),'#ffffff')
    return t,f

@carte('cosmos-sulphureus','ville','crepuscule')
def cosmos25():
    F=((180,164,54),(88,236,44),(274,226,45),(130,338,30));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=5,col='#a39a6a'))
        for n,(x,y,a,L) in enumerate(((52,404,-160,84),(308,396,-20,84),(104,452,-158,92),(256,446,-22,92),(226,340,-40,76),(60,320,-140,60),(312,310,-40,60))):
            b=V(180+(x-180)*.35,y+40);P=np.array([b+(V(x,y)-b)*u for u in np.linspace(0,1,40)]);c.line(s3(P),'#8fae6a',2.6);d0=math.degrees(math.atan2(y-b[1],x-b[0]))
            for m in range(5):
                for s in (-1,1):z=P[9+m*7];e=rayon16(z,d0+s*48,36-m*4);petale(c,z,d0+s*48,38-m*4,4.4,*KA[m%2][:2],'lance');[petale(c,rayon16(z,d0+s*48,15-m),d0+s*48+v,17-m,3,*KA[m%2][:2],'lance') for v in (-42,42)]
            petale(c,P[39],d0,22,4.6,*KA[0][:2],'lance')
    def f(c):
        for x,y,r in F:
            rayons25(c,x,y,r*.96,8,.27,'#d05a12','#f0842a',o=-68);rayons25(c,x,y,r,8,.26,'#ea7414','#ffa436')
            for i in range(8):
                for d in (-6,6):trait16(c,rayon16((x,y),-90+45*i+d,r*.2),rayon16((x,y),-90+45*i+d,r*.82),'#c85a10',1.2)
            coeur25(c,x,y,r*.2,22,'#c8781a','#ffd84a')
    return t,f

@carte('tagetes-patula','ville','nuit')
def oeillet25():
    F=((180,196,46),(88,268,38),(274,258,39),(138,356,28),(238,350,28));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#a08a5e'))
        for n,(x,y,a,L) in enumerate(((170,460,-172,120),(190,460,-8,120),(172,410,-152,118),(188,410,-28,118),(176,350,-142,84),(184,350,-38,84),(178,300,-118,60),(182,300,-62,60))):pinnee(c,(x,y),a,L,6,27-n*1.4,*SOMBRE[n%2],kind='lance',ratio=.2,crn=.12)
    def f(c):
        for x,y,r in F:
            petale(c,(x,y+r*.95),-90,r*.9,r*.34,'#8fa85e','#bccd86','ovale')
            for n,(m,l,w,ca,cb) in enumerate(((11,1,.26,'#8a2414','#c04a1c'),(10,.8,.24,'#a8341a','#e07024'),(9,.58,.2,'#c8581a','#f49a2e'),(7,.36,.15,'#e88a1e','#ffc84a'))):
                for i in range(m):
                    a=360*i/m+n*17;petale(c,(x,y),a,r*l,r*w,'#f0a02a','#f8b83a','petale');petale(c,(x,y),a,r*l*.9,r*w*.8,ca,cb,'petale')
            coeur25(c,x,y,r*.12,9,'#e8941e','#ffe06a')
    return t,f

@carte('senecio-maritima','mur','nuit')
def cineraire25():
    F=((180,140),(104,186),(260,178));Q=[];A=(('#b4c6be','#e2ebe2'),('#94aca6','#cad8d0'))
    def lob(c,b,a,L,K):
        P=[rep(b,a,L,0,u,0) for u in np.linspace(0,L,12)];c.line(s3(P),K[1],L*.07)
        for m in range(1,5):
            for s in (-1,1):z=rayon16(b,a,L*(.16+.17*m));l=L*(.3+.03*m)*(1 if m<4 else .7);petale(c,z,a+s*54,l,L*.085,*K,'spatule');[petale(c,rayon16(z,a+s*54,l*.6),a+s*54+v,l*.5,L*.055,*K,'petale') for v in (-36,36)]
        petale(c,rayon16(b,a,L*.7),a,L*.32,L*.1,*K,'petale')
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#c8d4c4'))
        for n,(x,y,a,L) in enumerate(((176,500,-170,140),(184,500,-10,140),(176,490,-148,150),(184,490,-32,150),(178,470,-124,140),(182,470,-56,140),(180,440,-96,120),(164,370,-150,84),(196,370,-30,84),(180,330,-112,76),(180,330,-68,76))):lob(c,(x,y),a,L,A[n%2])
    def f(c):
        for i,(x,y) in enumerate(F):
            for n,(dx,dy) in enumerate(((0,-14),(-28,0),(28,-2),(-13,18),(15,17))):
                p=V(x+dx,y+dy);trait16(c,(x,y+44),p,'#c8d4c4',2.6);petale(c,p+V(0,15),-90,15,7,'#a9bcb2','#dfe8de','ovale');rayons25(c,*p,15,11,.17,'#eab220','#ffe04e');coeur25(c,*p,5.4,12,'#d8901c','#ffd05a')
    return t,f

@carte('petasites-pyrenaicus','colline','nuit')
def petasite25():
    F=((180,168),(78,280),(284,270))
    def t(c):
        for n,(x,y,r) in enumerate(((52,440,50),(308,434,50),(116,396,46),(246,390,47),(180,452,56),(40,360,36),(322,354,36),(110,490,40),(254,488,40))):ronde(c,x,y,r,-90,(KB if n%2 else KA)[n%2],(180+(x-180)*.4,520),n=9,creux=.05)
        for x,y in F:
            q=tige(c,((180+(x-180)*.5,522),(x,(y+522)/2),(x,y+40)),9,6,'#b09a86')
            for n,j in enumerate((9,18,27,34)):petale(c,q[j],-90+(-1)**n*26,40,8,'#8fa872','#c8d4a0','ovale')
    def f(c):
        for (x,y),k in zip(F,(1.2,.92,.94)):
            for dx,dy in ((-25,34),(25,30),(-32,4),(32,0),(-15,-16),(16,-19),(0,12),(0,-36)):
                p=V(x+dx*k,y+dy*k);trait16(c,(x,y+50*k),p,'#b09a86',3);petale(c,p+V(0,17*k),-90,20*k,8*k,'#7a4a64','#b08a92','ovale')
                for d in range(11):a=-90+(d-5)*17;e=rayon16(p,a,15*k);petale(c,p,a,16*k,3.4*k,'#d8a0bc','#fbe6f0','spatule');boule(c,*e,2*k,'#b0508a' if d%2 else '#ffffff')
    return t,f

@carte('achillea-filipendulina','ville','ete')
def achillee25():
    F=((180,140,68),(84,226,48),(278,216,50));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=7,col='#a8b48a'))
        for n,(x,y,a,L) in enumerate(((174,490,-166,140),(186,490,-14,140),(176,440,-148,138),(184,440,-32,138),(176,370,-144,98),(184,370,-36,98),(178,300,-128,70),(182,300,-52,70))):
            P=[rayon16((x,y),a,u) for u in np.linspace(0,L,40)];c.line(s3(P),'#b0bf94',2.6)
            for m in range(11):
                z=P[4+m*3];l=L*.2*(1-.06*m)+4
                for s in (-1,1):petale(c,z,a+s*62,l,3,*SAUGE[m%2][:2],'lance');[petale(c,rayon16(z,a+s*62,l*.5),a+s*62+v,l*.42,2.2,*SAUGE[m%2][:2],'lance') for v in (-40,40)]
    def f(c):
        for x,y,r in F:
            for i in range(9):trait16(c,(x,y+r*.72),(x+(i-4)*r*.2,y+r*.12),'#a8b48a',2)
            N=int(r*1.5)
            for i in sorted(range(N),key=lambda i:math.sin(i*2.4)*math.sqrt(i)):
                u=math.sqrt((i+.5)/N);p=V(x+r*u*math.cos(i*2.4),y+r*.36*u*math.sin(i*2.4)-r*.12*(1-u*u));boule(c,*p,r*.085,('#e0a01a','#f0b826','#d8921a')[i%3],'#fff0a0')
                for d in range(5):petale(c,p,72*d+i*9,r*.07,r*.03,'#f4c22e','#ffe466','petale')
    return t,f

@carte('carthamus-lanatus','colline','crepuscule')
def carthame25():
    F=((180,176,36),(84,258,29),(278,248,30));Q=[];K=(('#6f9a72','#a6c69a'),('#5f8a66','#92b48a'))
    def pq(c,b,a,L,K,w=.15):
        petale(c,b,a,L,L*w,*K,'lance')
        for m in range(4):
            for s in (-1,1):z=rayon16(b,a,L*(.16+.17*m));petale(c,z,a+s*50,L*.26,L*.055,*K,'lance');trait16(c,rayon16(z,a+s*50,L*.2),rayon16(z,a+s*50,L*.34),'#f8eeb4',1.5)
        trait16(c,b,rayon16(b,a,L*1.1),'#eef2c8',1.7)
    def t(c):
        Q.extend(pieds(c,F,w=7,col='#c4c89c'))
        for i,q in enumerate(Q):
            poils(c,q,24,8,'#f8f4e4')
            for n,j in enumerate((4,10,16,22,28) if not i else (17,24,31)):
                for s in ((-1,1) if not i else ((-1)**n,)):pq(c,q[j],di(q,j)+s*(60-n*2),(92-n*9) if not i else 62-n*6,K[(n+(s>0))%2])
    def f(c):
        for x,y,r in F:
            b=V(x,y+r*1.2)
            for a in (-168,-12,-146,-34,-196,16):pq(c,b,a,r*1.5,K[int(a>-90)],.13)
            petale(c,b,-90,r*1.35,r*.62,'#8fa878','#c8d4a0','ovale')
            for m in range(9):petale(c,b+V(0,-r*.1),-90+(m-4)*17,r*1.15,r*.1,*K[m%2],'lance')
            for m in range(21):a=-90+(m-10)*6.4;e=rayon16(b,a,r*(1.98 if m%2 else 1.74));petale(c,rayon16(b,a,r*.85),a,r*(1.16 if m%2 else .92),r*.085,'#f0b414' if m%2 else '#f8cc28','#ffe24a','spatule');[trait16(c,e,rayon16(e,a+v,r*.2),'#ffec7a',1.7) for v in (-24,0,24)]
    return t,f

@carte('ajuga-chamaepytis','colline','aube')
def petitcypres25():
    F=((180,232),(108,276),(254,270),(58,358),(304,352),(146,368),(218,364));Q=[]
    def t(c):
        for x,y in F:
            q=tige(c,(B0,((180+x)/2,(y+540)/2),(x,y)),6,4.6,'#b07a72');Q.append(q);poils(c,q,18,6,'#f6eee0')
        for i,q in enumerate(Q):
            for n,j in enumerate(range(13,40,4)):
                for s in (-1,1):
                    b=q[j];a=di(q,min(j,38))+s*(72-n*5);L=(46-n*2.4)*(1 if i<3 else .86);h=rayon16(b,a,L*.34);petale(c,b,a,L*.5,2.6,*KB[n%2][:2],'lance')
                    for v in (-24,0,24):petale(c,h,a+v,L*(.74 if not v else .62),3,*(('#6fa06a','#a8cc92'),('#5f9266','#94bc86'))[(n+(s>0))%2],'lance')
            for d in (-36,-12,12,36):petale(c,q[39],-90+d,26,3,'#88b478','#c0dca0','lance')
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((20,27,34)):
                s=(-1)**(n+i);p=q[j]+V(s*6,-1);petale(c,p,-90+s*58,14,4,'#e0a81e','#ffd848','ovale');e=rayon16(p,-90+s*58,11)
                for v in (28,62,96):petale(c,e,-90+s*(58+v*.9),14,5.4,'#f0c01e','#ffe85a','petale')
                for v in (50,70):boule(c,*rayon16(e,-90+s*(58+v*.8),5),1.2,'#b0481e')
    return t,f

@carte('campanula-pyramidalis','mur','aube')
def pyramide25():
    F=((180,112),(104,190),(258,182));Q=[]
    def t(c):
        for n,(x,y,a,L) in enumerate(((66,484,-170,54),(294,484,-10,54),(96,446,-150,58),(264,446,-30,58),(136,498,-160,50),(224,498,-20,50),(144,430,-120,50),(216,430,-60,50))):feuille(c,(x,y),a,L,L*.42,'coeur',*KB[n%2],veins=4,crn=.06,k=8,pet=(180,518),pc='#a3ba84')
        for x,y in F:Q.append(tige(c,(B0,(x,(y+522)/2),(x,y)),7,3,'#a3ba84'))
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate(range(13 if not i else 18,40,3)):
                for s in ((-1,1) if n%2 else (0,)):
                    k=(1.05 if not i else .86)*(1-.045*n);p=q[j]+V(s*25*k,-6);trait16(c,q[j],p,'#a3ba84',2);r=22*k
                    if n>7:petale(c,p+V(0,6),-90,17*k,5*k,'#5f6cc8','#98a4f0','ovale');continue
                    rayons25(c,*p,r,5,.33,'#6674d4','#a4b0fa',o=-90+s*9,kind='ovale')
                    for d in range(5):trait16(c,p,rayon16(p,-90+s*9+72*d,r*.78),'#4450b0',1.2)
                    boule(c,*p,2.6*k,'#f4f2d8');[trait16(c,p,rayon16(p,d*120-90,r*.34),'#f6f4ff',2) for d in range(3)]
    return t,f

@carte('dichondra-micrantha','ville','hiver')
def dichondra25():
    R=sorted(((26+(i*.7548777%1)*308,262+(i*.5698403%1)*240) for i in range(64)),key=lambda p:p[1]);R=[(x,y) for x,y in R if y>262+((x-180)/15)**2*.55]
    def t(c):
        for n,(x,y) in enumerate(R):
            r=17+(y-262)*.05;a=90+((n*37)%70-35);trait16(c,(x,min(522,y+30)),(x,y),'#b6b27c',2.6)
            K=(LUIS,KA,KB)[n%3][n%2];P=[]
            for d in np.linspace(-150,150,60):z=r*(1+.16*abs(math.sin(r_(d)))-.10*(abs(d)/150)**6);P.append((x+z*math.cos(r_(a+180+d)),y+z*math.sin(r_(a+180+d))))
            P.append((x+r*.3*math.cos(r_(a+180)),y+r*.3*math.sin(r_(a+180))));c.fill(s3(P),K[0]);c.fill(s3([(x,y)]+P[30:]),K[1])
            for d in (-100,-50,0,50,100):trait16(c,(x,y),rayon16((x,y),a+180+d,r*.84),K[2],1.2)
    def f(c):
        for x,y in ((180,268),(112,300),(250,292),(70,362),(304,354),(168,360),(226,410),(118,430)):
            trait16(c,(x,y+18),(x,y),'#c4cc90',2.2);rayons25(c,x,y,10,5,.34,'#dfe6a8','#fdfee0');boule(c,x,y,2.6,'#a8c070');[boule(c,*rayon16((x,y),72*i-54,5),1.3,'#c87a5a') for i in range(5)]
    return t,f

@carte('pteris-cretica','mur','aube')
def pteris25():
    def t(c):
        for n,(a,L) in enumerate(((-160,170),(-20,170),(-134,215),(-46,215))):
            P=np.array([rep(B0,a,L,(-.5 if a<-90 else .5)*.9,u,0) for u in np.linspace(0,L,40)]);c.fill(s3(taper(P,4,2)),'#a8955e');d0=di(P,37)
            for j,s_,l in ((20,1,.42),(29,1,.44)):
                for s in (-1,1):feuille(c,P[j],di(P,j)+s*52,L*l,6.6,'lance',*KB[(n+(s>0))%2],veins=0,cv=s*.3);trait16(c,P[j],rayon16(P[j],di(P,j)+s*52,L*l*.5),'#e6f4c8',1.3)
            feuille(c,P[39],d0,L*.46,7,'lance',*KB[n%2],veins=0)
    def f(c):
        for a,L,cv in ((-90,250,0),(-106,210,-.35),(-72,214,.35)):
            P=np.array([rep(B0,a,L,cv,u,0) for u in np.linspace(0,L,40)]);c.fill(s3(taper(P,5,2.4)),'#b8a468')
            for m,j in enumerate((20,30)):
                for s in (-1,1):
                    b=P[j];d=di(P,j)+s*50
                    for v in ((0,14) if not m else (0,)):feuille(c,b,d+s*v*2.4,(112 if not v else 70)-m*12,8.4 if not v else 6,'lance',*(CLAIR if m else KA)[int(s>0)],veins=9,crn=.03,k=12,cv=s*.34)
            feuille(c,P[39],di(P,38),128,9.6,'lance',*CLAIR[0],veins=11,crn=.03,k=14)
    return t,f

@carte('cyrtomium-fortunei','mur','crepuscule')
def cyrto25():
    def fr(c,a,L,cv,K,r):
        P=np.array([rep(B0,a,L,cv,u,0) for u in np.linspace(0,L,40)]);c.fill(s3(taper(P,6,2)),'#a08a56')
        for m in range(12):
            j=7+int(m*2.55);l=r*(1 if m<7 else 1-.11*(m-6))
            for s in (-1,1):feuille(c,P[j],di(P,j)+s*68,l,l*.18,'ovale',*K[(m+(s>0))%2],veins=4,cv=-s*.5,crn=.02)
        for d in (-34,34,0):feuille(c,P[38],di(P,37)+d,r*(.42 if d else .7),r*.14,'ovale',*K[0],veins=2)
    def t(c):
        for a,L,cv in ((-168,190,.5),(-12,190,-.5),(-150,240,.42),(-30,240,-.42)):fr(c,a,L,cv,SOMBRE,54)
    def f(c):
        for a,L,cv,r in ((-118,320,.18,62),(-62,316,-.18,62),(-91,372,.04,74)):fr(c,a,L,cv,KA if a>-100 and a<-80 else LUIS,r)
    return t,f

@carte('caragana-arborescens','ville','aube')
def caragana25():
    F=((180,120),(80,186),(282,178),(44,300),(318,292));Q=[]
    def t(c):
        Q.extend(rame22(c,F,9,'#a0966e'))
        for i,q in enumerate(Q):
            for n,j in enumerate((10,18,26,34,39) if not i else (17,25,33,39)):
                for s in (-1,1):pinnee(c,q[j],di(q,min(j,38))+s*(58-n*5),56-n*2,4,19-n,*CLAIR[(n+(s>0))%2],kind='ovale',ratio=.42,tk=.9)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((12,20,28,36) if not i else (20,28,36)):
                for s in (-1,1):p=q[j]+V(s*(15+n*2),25);trait16(c,q[j],p,'#b0b470',1.9);petale(c,p+V(0,-7),90,12,5,'#9aa860','#c8d48a','ovale');pois(c,*p,18,92-s*24,('#eab41e','#ffe04c'),('#d89a18','#f8c834'))
        for x,y in ((120,330),(240,322)):
            for d in (-10,10):petale(c,(x+d,y),90+d,46,4.4,'#a8a45a','#d4d08a','lance')
    return t,f

@carte('astragalus-glycyphyllos','colline','hiver')
def reglisse25():
    P=[((180,522),(110,440),(250,330),(176,140)),((176,510),(60,500),(30,390),(60,250)),((184,510),(300,500),(330,390),(304,240))];Q=[]
    def t(c):
        for p in P:Q.append(liane(c,p,6.5,'#a8ac74',4))
        for i,q in enumerate(Q):
            for n,j in enumerate((8,16,24,32,39) if not i else (11,20,29,38)):s=(-1)**(n+(i==2));pinnee(c,q[j],di(q,min(j,38))+s*(60-n*4),112-n*8,4,25-n*1.4,*KB[n%2],kind='ovale',ratio=.5,tk=1)
    def f(c):
        for x,y,j,i in ((116,214,26,0),(248,222,22,0),(64,330,18,1),(304,318,18,2),(190,346,12,0)):
            b=V(x,y+46);trait16(c,Q[i][j],b,'#a8ac74',3)
            for m in range(4):
                for s in (-1,1):p=b+V(s*(20-m*3.4),-4-m*15-(s>0)*7);pois(c,*p,18-m*1.6,-90+s*52,('#c6cc7a','#f0f2b8'),('#a8b45c','#dce29a'))
            petale(c,b+V(0,-58),-90,15,5,'#b8c46c','#e4eaa8','ovale')
        for s,x,y in ((-1,126,420),(1,238,418)):
            for d in range(4):feuille(c,(x,y),-90+s*(d*22-10),52,5.4,'ovale','#a88a4e','#d8b878','#fff0c4',veins=0,cv=-s*1.1)
    return t,f

@carte('persicaria-capitata','mur','crepuscule')
def capitata25():
    P=[((180,520),(110,470),(40,480),(30,380)),((180,520),(250,470),(320,480),(330,372)),((180,518),(120,430),(90,380),(86,290)),((180,518),(240,430),(270,370),(272,280)),((180,518),(170,430),(190,340),(180,240))];Q=[]
    def fe(c,b,a,L,n):
        K=(('#5f9160','#96bc80','#e4f0c4'),('#8a5a50','#b88a6c','#f0d8b4'))[int(n%3==2)];feuille(c,b,a,L,L*.36,'ovale',*K,veins=3)
        m=rayon16(b,a,L*.66)
        for s in (-1,1):trait16(c,m,rayon16(m,a+180-s*40,L*.3),'#6a2a3c',L*.085)
    def t(c):
        for p in P:Q.append(liane(c,p,5,'#b0584e',3.4))
        for i,q in enumerate(Q):
            for n,j in enumerate(range(5,38,6)):
                for s in ((-1)**(n+i),) if n%2 else (-1,1):fe(c,q[j],di(q,j)+s*64,50-n*1.6,n+i)
    def f(c):
        for x,y,r,i,j in ((180,196,25,4,39),(86,246,22,2,39),(272,236,22,3,39),(132,300,18,2,26),(226,292,19,3,27),(34,338,18,0,39),(326,330,18,1,39),(180,368,17,4,16)):
            tige(c,(Q[i][j],(x+4,y+r+14),(x,y)),2.8,2.2,'#b0584e');globe(c,x,y,r,'#d8789c','#fac8d8','#fff0f4',60)
    return t,f

@carte('bartsia-trixago','colline','crepuscule')
def bellardie25():
    F=((180,120),(90,214),(270,204));Q=[]
    def t(c):
        Q.extend(pieds(c,[(x,y+60) for x,y in F],w=8,col='#a3a872'))
        for i,q in enumerate(Q):
            poils(c,q,18,5,'#f4f2da')
            for n,j in enumerate(range(5,34,5) if not i else range(14,36,6)):
                for s in (-1,1):feuille(c,q[j],di(q,j)+s*52,(70-n*4) if not i else 50-n*4,8 if not i else 6.4,'lance',*KB[(n+(s>0))%2],veins=2,crn=.14,k=6)
    def f(c):
        for (x,y),k in zip(F,(1.2,.9,.92)):
            b=V(x,y+98*k)
            for r in range(9):
                for s in (-1,1,0):petale(c,b+V(s*7*k,-r*13*k),-90+s*58,(25-r*1.3)*k,8*k,*(('#7f9a62','#bccd90') if r%2 else ('#6a8a58','#a6bf80')),'ovale')
            for r in range(5):
                for s in ((-1,1) if r%2 else (-.7,.7)):
                    p=b+V(s*13*k,-r*18*k-4);z=k*(1.16-.09*r);d=1 if s>0 else -1
                    petale(c,p,-90+d*54,20*z,8*z,'#c87aa0','#f0b8d0','petale');e=p+V(d*10*z,2*z)
                    for v in (-40,40,0):petale(c,e,90-d*26+v,21*z,8.6*z,'#f2e8ee','#ffffff','petale')
                    for v in (-12,12):boule(c,*rayon16(e,90-d*26+v,8*z),2.5*z,'#fbf0c0')
    return t,f

@carte('heliotropium-amplexicaule','ville','braise')
def heliotrope25():
    F=((180,178),(82,262),(280,252));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6.5,col='#a8a478'))
        for i,q in enumerate(Q):
            poils(c,q,24,6,'#f6f0dc')
            for n,j in enumerate((5,11,17,23,29,35) if not i else (14,21,28,35)):s=(-1)**(n+i);[feuille(c,q[j],di(q,j)+z*58,(84-n*7) if not i else 62-n*5,(15-n) if not i else 11,'lance',*(OLIVE if n%2 else KB)[int(z>0)],veins=5,crn=.07,k=6) for z in ((s,-s) if not i and n<4 else (s,))]
    def f(c):
        for (x,y),k in zip(F,(1.15,.92,.94)):
            for s in (-1,1):
                w=bez(V(x,y+26*k),V(x+s*26*k,y-44*k),V(x+s*58*k,y+2*k),T);c.line(s3(w),'#9a8a84',3)
                for n in range(8):
                    u=w[int(len(w)*(.16+.1*n))];e=u+V(0,-9*k if n%2 else 5*k);r=(14-n*.8)*k;rayons25(c,*e,r,5,.42,'#8450c0','#c09af0',o=n*23);boule(c,*e,r*.2,'#f8dc6a')
            rayons25(c,x,y-4*k,15*k,5,.42,'#8450c0','#cba6f6');boule(c,x,y-4*k,3*k,'#f8dc6a')
    return t,f

def croix25(c,x,y,r,ca,cb,o=45,co='#dce08a'):
    for i in range(4):petale(c,(x,y),o+90*i,r,r*.37,ca,cb,'petale')
    for i in range(6):boule(c,*rayon16((x,y),60*i+12,r*.2),r*.07,'#f0d23a')
    boule(c,x,y,r*.1,co)

@carte('diplotaxis-erucoides','ville','ete')
def roquette25():
    F=((180,140),(88,222),(272,212));Q=[]
    def t(c):
        rosette(c,B0,126,24,'laiteron',KA,(-172,-148,-124,-56,-32,-8),.1,veins=4,crn=.05)
        Q.extend(pieds(c,F,w=5.4,col='#a9b884'))
        for i,q in enumerate(Q):alt(c,q,(11,18,25) if not i else (19,27),62 if not i else 46,13 if not i else 10,'laiteron',KB,ec=50,veins=3)
    def f(c):
        for i,((x,y),k) in enumerate(zip(F,(1.15,.92,.94))):
            for dx,dy in ((0,-24),(-27,-10),(27,-12),(-17,13),(18,12),(0,-2)):p=V(x+dx*k,y+dy*k);trait16(c,(x,y+32*k),p,'#a9b884',1.8);croix25(c,*p,18*k,'#ddd8ec','#ffffff',45+dx)
            q=Q[i]
            for n,j in enumerate((26,29,32,35) if not i else (29,33)):s=(-1)**n;e=rayon16(q[j],-90+s*56,17);trait16(c,q[j],e,'#a9b884',1.8);petale(c,e,-90+s*26,30,2.8,'#8fa060','#c4cc8c','lance')
    return t,f

@carte('nothoscordum-borbonicum','ville','hiver')
def faux_ail25():
    F=((180,150,1.15),(84,240,.9),(278,230,.92))
    def t(c):
        for n,(x,h) in enumerate(((16,400),(60,340),(112,376),(150,320),(214,316),(250,372),(304,334),(344,396))):rub23(c,((180,522),(180+(x-180)*.34,h+20),(x-(x-180)*.14,h-40),(x,h+30)),10,KB[n%2])
        for x,y,k in F:tige(c,(B0,((180+x)/2+(180-x)*.1,(y+522)/2),(x,y+34*k)),5.4,4,'#a8bc84')
    def f(c):
        for x,y,k in F:
            b=V(x,y+36*k)
            for s in (-1,1):petale(c,b,-90+s*84,24*k,4*k,'#c8b48c','#f0e4c4','lance')
            for n,(a,L,o) in enumerate(((-162,50,1),(-18,50,1),(-136,60,0),(-44,60,1),(-112,66,1),(-68,66,0),(-90,74,1),(-90,34,0))):
                e=rayon16(b,a,L*k);trait16(c,b,e,'#b0bc88',2.4)
                if o:
                    for i in range(6):petale(c,e,-90+60*i,20*k,6*k,'#dfe2d4','#fffff8','ovale');trait16(c,e,rayon16(e,-90+60*i,16*k),'#8a7a6a',1.5)
                    for i in range(6):trait16(c,e,rayon16(e,-60+60*i,8*k),'#f4f4e0',1.6);boule(c,*rayon16(e,-60+60*i,9*k),1.8*k,'#e0b848')
                    boule(c,*e,3.2*k,'#a9c478')
                else:petale(c,e,a,24*k,6.4*k,'#c8a89a','#f4ece0','ovale');trait16(c,e,rayon16(e,a,20*k),'#8a5a52',1.6)
    return t,f

@carte('oenanthe-pimpinelloides','colline','braise')
def oenanthe25():
    F=((180,140,1.15),(80,226,.86),(280,216,.88));Q=[]
    def t(c):
        for n,(a,L) in enumerate(((-168,120),(-12,120),(-146,130),(-34,130))):
            for m in range(4):
                z=rayon16(B0,a,L*(.4+.2*m))
                for s in (-1,1):petale(c,z,a+s*46,L*.3*(1-.13*m),5.6,*KB[m%2][:2],'spatule')
            trait16(c,B0,rayon16(B0,a,L),'#8fae72',3);petale(c,rayon16(B0,a,L),a,18,5.6,*KB[0][:2],'spatule')
        Q.extend(pieds(c,[(x,y+48*k) for x,y,k in F],w=7,col='#a0b480'))
        for i,q in enumerate(Q):
            for n,j in enumerate((14,22,30) if not i else (22,30)):
                s=(-1)**(n+i);a=di(q,j)+s*44;L=82-n*10;trait16(c,q[j],rayon16(q[j],a,L),'#8fae72',2.4)
                for m in range(3):
                    for v in (-1,1):petale(c,rayon16(q[j],a,L*(.3+.22*m)),a+v*30,L*.42,2.8,*KA[m%2][:2],'lance')
                petale(c,rayon16(q[j],a,L*.8),a,L*.4,2.8,*KA[0][:2],'lance')
    def f(c):
        for x,y,k in F:
            b=V(x,y+48*k)
            for d in range(7):petale(c,b,90+(d-3)*26,15*k,1.9*k,'#8fa86a','#bccc8c','lance')
            for n,(dx,dy) in enumerate(((-52,10),(52,8),(-30,-6),(30,-8),(0,-14),(-40,24),(40,22),(-14,8),(15,7),(0,26))):
                e=V(x+dx*k,y+dy*k);trait16(c,b,e,'#b0bc88',2.6)
                for i in range(20):u=math.sqrt((i+.5)/20);p=e+V(15*k*u*math.cos(i*2.4),10*k*u*math.sin(i*2.4));[petale(c,p,72*d+i*11,4.6*k,2*k,'#e6e0ec','#ffffff','petale') for d in range(5)];boule(c,*p,1*k,'#d89aa8')
    return t,f

@carte('centaurea-aspera','colline','aube')
def rude25():
    F=((180,166,1.2),(84,246,.94),(276,236,.96),(50,352,.74),(312,344,.74));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=5,col='#a8b088'))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,11,16,21,26,31,35) if not i else (16,22,28,34)):s=(-1)**(n+i);feuille(c,q[j],di(q,j)+s*52,(60-n*4) if not i else 42-n*3,7.4 if not i else 5.6,'lance',*SAUGE[n%2],veins=1,crn=.2,k=3)
    def f(c):
        for x,y,k in F:
            b=V(x,y+38*k)
            for n,(m,l,w,ca,cb) in enumerate(((17,62,3.4,'#a84aa8','#e08ae0'),(13,48,3.4,'#c060c0','#f0a8ee'),(9,36,3,'#d48ad4','#fbd6f8'))):
                for i in range(m):a=-90+(i-(m-1)/2)*(118/m);petale(c,b,a,l*k*(1 if i%2 else .92),w*k,ca,cb,'spatule')
            ell_(c,x,y+34*k,12.5*k,17*k,'#8fa070');ell_(c,x-3*k,y+32*k,7*k,12*k,'#b8c490')
            for r in range(4):
                for s in (-1,-.33,.33,1):
                    p=V(x+s*(10.5-abs(r-1.5)*1.6)*k,y+(24+r*7)*k)
                    for d in (-48,0,48):trait16(c,p,rayon16(p,-90+s*50+d,6.4*k),'#c87a3a',1.5)
    return t,f

@carte('jacobaea-erucifolia','canal','nuit')
def senecon25():
    F=((180,150),(88,216),(270,206));Q=[]
    def dec(c,b,a,L,K):
        trait16(c,b,rayon16(b,a,L*.9),K[1],3)
        for m in range(5):
            for s in (-1,1):z=rayon16(b,a,L*(.14+.16*m));l=L*(.3-.035*m);petale(c,z,a+s*46,l,l*.13,*K[:2],'lance');petale(c,rayon16(z,a+s*46,l*.45),a+s*82,l*.4,l*.09,*K[:2],'lance')
        petale(c,rayon16(b,a,L*.76),a,L*.26,L*.045,*K[:2],'lance')
    def t(c):
        Q.extend(pieds(c,F,w=7,col='#a8a47a'))
        for i,q in enumerate(Q):
            for n,j in enumerate((3,8,13,18,23,28) if not i else (20,28)):
                for s in (-1,1) if not i else ((-1)**n,):dec(c,q[j],di(q,j)+s*(62-n*2),(104-n*10) if not i else 54,(KA if n%2 else KC)[int(s>0)])
    def f(c):
        for (x,y),k in zip(F,(1.15,.95,.97)):
            for dx,dy in ((0,-30),(-36,-10),(36,-12),(-17,10),(18,8),(-44,20),(44,18)):
                p=V(x+dx*k,y+dy*k);trait16(c,(x,y+48*k),p,'#a8a47a',2.2);rayons25(c,*p,20*k,13,.12,'#e8ac1a','#ffdf45','ovale',o=-90+dx);coeur25(c,*p,6.4*k,16,'#c8801a','#f6b83a')
    return t,f

@carte('erigeron-annuus','colline','crepuscule')
def vergerette25():
    F=((180,136,34),(112,178,29),(250,170,30),(58,246,26),(304,238,26),(148,250,24),(216,246,24));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=4.4,col='#a0b47a',k=.3))
        q=tige(c,(B0,(178,420),(180,300)),8,5,'#a0b47a');poils(c,q,22,6,'#f4f6de')
        for n,j in enumerate((3,9,15,21,27,33,38)):s=(-1)**n;[feuille(c,q[j],-90+z*(68-n*3),(104-n*9)*(1 if z==s else .84),17-n*1.6,'ovale' if n<3 else 'lance',*KB[(n+(z>0))%2],veins=3,crn=.09,k=4) for z in (s,-s)]
    def f(c):
        for n,(x,y,r) in enumerate(F):
            for m,l,ca,cb in ((40,1,'#d8d4ec','#ffffff'),(34,.84,'#ece8f6','#ffffff')):rayons25(c,x,y,r*l,m,.034,ca,cb,'spatule',o=m,r0=r*.2)
            coeur25(c,x,y,r*.38,34,'#d8981e','#ffd84a')
        for x,y in ((82,300),(282,294),(180,212)):trait16(c,(180+(x-180)*.7,y+40),(x,y),'#a0b47a',2);petale(c,(x,y+8),-90,15,8,'#8fa86a','#c0d098','ovale');[trait16(c,(x+d,y-4),(x+d*1.5,y-11),'#f4e8f4',2) for d in (-4,0,4)]
    return t,f

@carte('impatiens-parviflora','canal','hiver')
def balsamine25():
    Q=[]
    def t(c):
        q=tige(c,(B0,(176,340),(180,160)),12,7,'#b9cc94');Q.append(q)
        for n,j in enumerate((8,15,22,29,35)):
            for s in (-1,1):L=118-n*12;jj=j+(s>0)*3;p=rayon16(q[min(jj,39)],-90+s*60,24-n*2);feuille(c,p,-90+s*(76-n*6),L,L*.28,'ovale',*KA[(n+(s>0))%2],veins=7,crn=.07,k=13,pet=q[min(jj,39)],pc='#c0d09c')
        for a in (-128,-52,-90):feuille(c,q[39],a,74,20,'ovale',*KB[int(a>-90)],veins=5,crn=.07,k=11)
    def f(c):
        for s,x,y,j,k in ((-1,112,166,36,1.05),(1,252,158,37,1.1),(-1,92,266,28,.95),(1,272,256,29,1),(1,188,112,39,.95)):
            tige(c,(Q[0][j],((180+x)/2,y-10),(x,y-16)),2.2,1.8,'#b9cc94');p=V(x,y)
            petale(c,p,-90-s*36,26*k,3.4*k,'#d8c858','#f4ec9c','lance');petale(c,p,-90,17*k,9*k,'#eee08a','#fff8c0','petale')
            for d in (-30,30):petale(c,p,90+d,26*k,10*k,'#f0dc6a','#fff6ac','petale')
            ell_(c,x,y+1,4*k,3.4*k,'#e8a02a');[boule(c,x+d,y+6*k,1.2*k,'#c04a22') for d in (-3,0,3)]
        for x,y in ((136,214),(226,206)):petale(c,(x,y),-90,30,3.6,'#8fae5e','#c8d88e','ovale')
    return t,f

@carte('bunias-erucago','ville','aube')
def bunias25():
    F=((180,136),(86,216),(276,206));Q=[]
    def t(c):
        rosette(c,B0,136,21,'pissenlit',KB,(-174,-152,-130,-50,-28,-6),.1,veins=3)
        Q.extend(pieds(c,F,w=5.4,col='#a8b27a'))
        for q in Q:poils(c,q,12,3.6,'#c87a5a')
        for i,q in enumerate(Q):alt(c,q,(12,19) if not i else (20,),56,10,'lance',KA,ec=46,veins=2,crn=.1)
    def f(c):
        for i,((x,y),k) in enumerate(zip(F,(1.15,.94,.96))):
            for dx,dy in ((0,-22),(-27,-8),(27,-10),(-16,14),(17,13)):p=V(x+dx*k,y+dy*k);trait16(c,(x,y+34*k),p,'#a8b27a',1.8);croix25(c,*p,19*k,'#ecb81e','#ffe650',45+dx)
            q=Q[i]
            for n,j in enumerate((21,25,29,33) if not i else (26,31)):
                s=(-1)**n;e=rayon16(q[j],-90+s*62,24);trait16(c,q[j],e,'#a8b27a',2);z=-90+s*40
                for v in (-64,64,-116,116):petale(c,rayon16(e,z,8),z+v,13,5,'#7f9a4e','#bccc7c','lance')
                petale(c,e,z,19,7.4,'#8fa85a','#ccd890','ovale');trait16(c,rayon16(e,z,16),rayon16(e,z,26),'#a8b86a',2.2)
    return t,f

@carte('cucubalus-baccifer','canal','hiver')
def coulichon25():
    P=[((180,522),(80,430),(280,290),(178,124)),((178,508),(50,470),(30,330),(70,206)),((182,508),(310,470),(330,330),(290,196))];Q=[]
    def t(c):
        for p in P:Q.append(liane(c,p,5.5,'#a8b07c',3.4))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,13,20,27,34) if not i else (12,21,30)):
                for s in (-1,1):feuille(c,q[j],di(q,j)+s*66,66-n*4,17-n,'ovale',*KB[(n+(s>0))%2],veins=3)
    def f(c):
        for n,(x,y,i,j) in enumerate(((128,186,0,31),(238,190,0,28),(52,258,1,30),(308,250,2,30),(180,146,0,38),(120,330,0,20),(244,336,0,14))):
            trait16(c,Q[i][j],(x,y),'#a8b07c',2.4)
            if n%2==0:
                for d in range(5):petale(c,(x,y),90+72*d,27,10.5,'#8fae62','#cadc94','ovale')
                ell_(c,x,y-1,13,13,'#1e1a2e');ell_(c,x-3,y-4,6,6,'#4a466a');boule(c,x-4.4,y-5.4,2.4,'#ffffff')
            else:
                petale(c,(x,y-4),90,25,14,'#9ab46a','#d2e0a0','petale')
                for d in (-64,-32,0,32,64):b=V(x,y+12);a=90+d;e=rayon16(b,a,17);petale(c,b,a,19,2.6,'#dfe4cc','#fdfdf0','lance');[petale(c,e,a+v,13,3,'#e6ead6','#ffffff','petale') for v in (-24,24)]
    return t,f

def fendu25(c,x,y,r,w,ca,cb,o=-90,ec=14,bas=.42):
    """Cinq pétales fendus en deux lanières."""
    for i in range(5):
        a=o+72*i;m=rayon16((x,y),a,r*bas);petale(c,(x,y),a,r*(bas+.12),r*w*.8,ca,cb,'petale')
        for s in (-1,1):petale(c,m,a+s*ec,r*(1-bas),r*w,ca,cb,'petale')

@carte('silene-italica','colline','aube')
def italie25():
    F=((180,140,36),(106,186,31),(254,176,32),(62,276,28),(300,266,28));Q=[]
    def t(c):
        rosette(c,B0,92,14,'spatule',KB,(-170,-146,-120,-60,-34,-10),.1,veins=2)
        Q.extend(pieds(c,F,w=4.6,col='#a89a7c'))
        for i,q in enumerate(Q[:3]):paires(c,q,(13,21,29),46,6,'lance',KA,ec=46,veins=1)
    def f(c):
        for n,(x,y,r) in enumerate(F):
            d=(x-180)*.1;c.fill(s3([(x-4,y+4),(x+4,y+4),(x-d+7,y+44),(x-d,y+52),(x-d-7,y+44)]),'#b8a890')
            for v in (-4,0,4):trait16(c,(x+v*.7,y+5),(x-d+v,y+48),'#8a4a4e',1.5)
            fendu25(c,x,y,r,.15,'#e0dcec','#ffffff',-90+n*13);ell_(c,x,y,r*.13,r*.13,'#e6ecc0')
            for i in range(7):a=-90+i*51;e=rayon16((x,y),a,r*.42);trait16(c,(x,y),e,'#f8f6e6',1.5);boule(c,*e,1.7,'#c8a07a')
        for x,y,a in ((146,262,-112),(218,256,-66),(150,330,-120)):trait16(c,(180,y+46),(x,y+12),'#a89a7c',2);petale(c,(x,y+14),a,36,5,'#9a6a62','#d0b098','ovale')
    return t,f

@carte('stellaria-graminea','colline','crepuscule')
def graminee25():
    F=((180,146,30),(110,196,27),(254,188,28),(54,262,24),(310,254,24),(150,282,23),(220,276,23),(92,338,21),(278,332,21));Q=[]
    def t(c):
        for i in range(11):x=30+i*30;rub23(c,(B0,(180+(x-180)*.4,450),(x-(x-180)*.1,390),(x,420)),4.4,KB[i%2])
        Q.extend(pieds(c,F,w=3,col='#a0b47a'))
        for i,q in enumerate(Q):paires(c,q,(8,15,22,29),42,3.6,'lance',KA if i%2 else KC,ec=40,veins=0)
    def f(c):
        for n,(x,y,r) in enumerate(F):
            rayons25(c,x,y,r*1.02,5,.14,'#86a862','#bcd28e','lance',o=-54+n*11);fendu25(c,x,y,r,.115,'#e2e2f2','#ffffff',-90+n*11,13,.16)
            for i in range(10):e=rayon16((x,y),36*i+n*11,r*.38);trait16(c,(x,y),e,'#f2f2e0',1.1);boule(c,*e,1.7,'#b0523a')
            boule(c,x,y,r*.13,'#c8dc88')
    return t,f

@carte('cuscuta-campestris','canal','hiver')
def cuscute25():
    H=((180,120),(92,186),(270,178));Q=[]
    def t(c):
        Q.extend(pieds(c,H,w=6,col='#86a070'))
        for i,q in enumerate(Q):
            for n,j in enumerate((8,15,22,29,36) if not i else (16,24,32,38)):s=(-1)**(n+i);feuille(c,q[j],di(q,min(j,38))+s*62,76-n*7,20-n*1.6,'ovale',*KC[n%2],veins=4)
    def f(c):
        for i,q in enumerate(Q):
            for g,(am,fr,ph) in enumerate(((15,1.05,0),(20,.8,1.7),(11,1.35,3))):
                W=[q[j]+V(am*math.sin(j*fr*.62+ph+i),0) for j in range(6,40)];c.line(s3(np.array(W)),('#e0922a','#f4b648','#d07e22')[g],4.4)
        R=R0(25)
        for n in range(24):a=V(60+R.uniform(0,240),200+R.uniform(0,290));b=a+V(R.uniform(-110,110),R.uniform(-60,60));m=(a+b)/2+V(R.uniform(-60,60),R.uniform(-60,60));b[0]=min(330,max(30,b[0]));c.line(s3(bez(a,m,b,T)),('#eca43a','#d98a28')[n%2],3.4)
        for n,(i,j) in enumerate(((0,12),(0,20),(0,28),(0,35),(1,20),(1,28),(1,36),(2,19),(2,27),(2,35))):
            p=Q[i][j]+V((-1)**n*9,0)
            for d in range(9):
                e=rayon16(p,d*137,15*math.sqrt((d+.5)/9));rayons25(c,*e,7.4,5,.36,'#e2dcc0','#fffdf0',o=d*20);boule(c,*e,2.1,'#d4d078')
    return t,f

@carte('coronilla-scorpioides','colline','nuit')
def scorpion25():
    F=((180,170),(92,236),(272,226));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=5.4,col='#9ab49c'))
        for i,q in enumerate(Q):
            for n,j in enumerate((5,11,17,23,29,35) if not i else (16,24,32)):
                s=(-1)**(n+i);a=di(q,j)+s*62;L=(84-n*7) if not i else 62-n*5
                for d in (-58,58):feuille(c,q[j],a+d,L*.34,L*.15,'petale',*GLAUQUE[1],veins=0)
                feuille(c,q[j],a,L,L*.33,'ovale',*GLAUQUE[n%2],veins=4)
    def f(c):
        for (x,y),k in zip(F,(1.15,.95,.97)):
            for s,a in ((-1,-90-52),(0,-90),(1,-90+52)):p=rayon16((x,y+10),a,25*k);trait16(c,(x,y+26*k),p,'#9ab49c',2.2);pois(c,*p,20*k,a,('#eab61e','#ffe34e'),('#d89c16','#f8cc3a'),'#b8701a')
        for s,x,y in ((-1,116,330),(1,246,322),(1,196,266)):
            P=[rep((180,y+20),-90+s*58,120,s*3.1,u,0) for u in np.linspace(0,104,40)];c.line(s3(P),'#b09a5e',6);c.line(s3(P),'#d8c488',2.6)
            for j in range(6,40,7):boule(c,*P[j],3.7,'#a88a4e')
    return t,f

def gesse25(c,q,js,K,L,w):
    """Tige ailée, paire de folioles en ruban, vrille."""
    for s in (-1,1):c.line(s3(np.array([q[j]+V(s*3.6,0) for j in range(3,39)])),K[0][1],2.4)
    for n,j in enumerate(js):
        s=(-1)**n;a=di(q,min(j,38))+s*50;p=rayon16(q[j],a,20);trait16(c,q[j],p,K[0][1],4)
        for d in (-20,20):feuille(c,p,a+d,L-n*6,w,'lance',*K[int(d>0)],veins=0,cv=s*.2);trait16(c,p,rayon16(p,a+d,(L-n*6)*.5),'#e6f4cc',1.2)
        vrille(c,p,a,42,s);feuille(c,q[j],di(q,min(j,38))-s*34,20,3.6,'lance',*K[0],veins=0)

@carte('lathyrus-annuus','colline','aube')
def annuelle25():
    F=((180,150),(86,228),(280,218));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=5,col='#93b47a'))
        for i,q in enumerate(Q):gesse25(c,q,(8,17,26,34,38) if not i else (19,29,37),KB if i else KA,92 if not i else 68,6.4)
    def f(c):
        for x,y,z,k in ((136,154,-18,1.15),(230,146,18,1.15),(66,216,-14,.95),(108,262,12,.9),(262,204,-10,.95),(306,250,14,.9)):
            attache25(c,Q,V(x,y+8),'#a8b87c');pois(c,x,y,28*k,-90+z,('#e29a2c','#ffd060'),('#e8b82a','#ffe87a'),'#b0501e')
        petale(c,(206,300),-70,62,7,'#9aa860','#d0d898','ovale');petale(c,(150,330),-118,56,6.6,'#9aa860','#d0d898','ovale')
    return t,f

@carte('lathyrus-cicera','colline','braise')
def cicera25():
    F=((180,146),(92,216),(274,206));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=5,col='#93b47a'))
        for i,q in enumerate(Q):gesse25(c,q,(7,14,21,28,35) if not i else (17,25,33,38),KC if i else KB,72 if not i else 58,5.6)
    def f(c):
        for x,y,z,k in ((134,190,-22,1.05),(232,180,20,1.1),(56,262,-18,.9),(304,250,18,.92),(182,128,0,1.05)):
            attache25(c,Q,V(x,y+8),'#a8b87c');[petale(c,(x,y+9),-90+z+d,17*k,3*k,'#86a468','#bcd094','lance') for d in (-80,-40,40,80)]
            pois(c,x,y,28*k,-90+z,('#b8282a','#ec6450'),('#8a1c2e','#c8404a'),'#7a1420')
        for x,y,a in ((140,320,-124),(226,312,-58)):petale(c,(x,y),a,50,7.4,'#a8a05a','#d8d094','ovale')
    return t,f

@carte('trifolium-angustifolium','colline','aube')
def etroit25():
    F=((180,120,1.15),(90,196,.92),(272,188,.94),(40,310,.7),(322,302,.7));Q=[]
    def t(c):
        Q.extend(pieds(c,[(x,y+96*k) for x,y,k in F],w=4.6,col='#a8b284'))
        for i,q in enumerate(Q):
            for n,j in enumerate((8,16,24,33) if not i else (18,27,35)):
                s=(-1)**(n+i);p=rayon16(q[j],di(q,j)+s*40,18);trait16(c,q[j],p,'#a8b284',2.6)
                for d in (-34,0,34):feuille(c,p,di(q,j)+s*46+d,58-n*4,4.4,'lance',*KB[(n+(d>0))%2],veins=0)
    def f(c):
        for x,y,k in F:
            b=V(x,y+98*k)
            def fl(c,p,s,t):
                petale(c,p,-90+s*48,15*k,3.4*k,'#a89a72','#e0d0a4','lance');petale(c,p,-90+s*44,10*k,2.6*k,'#d880a8','#fac4da','ovale')
                for d in (-22,0,22):trait16(c,p,rayon16(p,-90+s*52+d,16*k),'#fbeee0',1.1)
            cigare25(c,b,-90,100*k,15*k,15,fl)
    return t,f

@carte('vicia-lutea','colline','hiver')
def vescejaune25():
    F=((180,136),(84,214),(280,204));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=5,col='#a0b080'))
        for i,q in enumerate(Q):
            for n,j in enumerate((6,13,20,27,34,39) if not i else (16,24,32,39)):
                s=(-1)**(n+i);a=di(q,min(j,38))+s*(58 if j<39 else 8);L=(104-n*9) if not i else 74-n*6
                for m in range(6):
                    z=rayon16(q[j],a,L*(.14+.14*m))
                    for v in (-1,1):feuille(c,z,a+v*58,25-m,4.4,'ovale',*KB[m%2],veins=0)
                trait16(c,q[j],rayon16(q[j],a,L),'#a0b080',2);vrille(c,rayon16(q[j],a,L),a,26,s)
    def f(c):
        for x,y,z,k in ((140,160,-34,1.05),(224,150,34,1.1),(56,232,-34,.92),(114,222,30,.92),(252,212,-30,.92),(308,222,34,.92),(146,262,-36,.9),(218,256,36,.9)):
            attache25(c,Q,V(*rayon16((x,y),90+z,24*k)),'#a8b878',2.2,8);petale(c,rayon16((x,y),90+z,24*k),-90+z,24*k,6*k,'#a8b878','#d4dca4','ovale');pois(c,x,y,25*k,-90+z,('#e6d66e','#fff8be'),('#d8c458','#f8ec98'),'#a8884a')
        for x,y,a in ((130,350,120),(236,344,62)):
            petale(c,(x,y),a,54,9,'#7f8a56','#b4bc80','ovale');[trait16(c,rayon16((x,y),a,8+d*5),rayon16(rayon16((x,y),a,8+d*5),a+(88 if d%2 else -88),14),'#fbf6e0',1.1) for d in range(9)]
    return t,f

@carte('stachys-recta','colline','crepuscule')
def epiaire25():
    F=((180,120),(92,206),(270,196));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#a8b084'))
        for i,q in enumerate(Q):
            poils(c,q,18,4.6,'#f4f4de')
            for n,j in enumerate((4,9,14,19) if not i else (14,20)):
                for s in (-1,1):feuille(c,q[j],di(q,j)+s*64,(82-n*9) if not i else 52,(13-n) if not i else 9,'ovale',*KB[(n+(s>0))%2],veins=4,crn=.06,k=9)
    def f(c):
        for i,q in enumerate(Q):
            k=1.08 if not i else .9
            for n,j in enumerate((23,27,31,35,38) if not i else (25,30,34,38)):
                p=q[j];z=k*(1-.07*n)
                for d in (-1,1):feuille(c,p,-90+d*82,27*z,7*z,'lance',*KA[int(d>0)],veins=1)
                for d in range(7):petale(c,p+V((d-3)*3.4*z,3),-90+(d-3)*19,15*z,2.8*z,'#7f9a58','#b8cc88','lance')
                for s in (-1,1):gueule25(c,p+V(s*9*z,-3),s,1.02*z,('#e6dca6','#fffbe0'),('#ece2ae','#fffdea'),'#8a3a5a')
                if n%2==0:petale(c,p,-90,20*z,6.4*z,'#eee4b0','#fffdea','petale');[boule(c,p[0]+v,p[1]-9*z,1.3,'#8a3a5a') for v in (-3,3)]
    return t,f

@carte('linum-strictum','colline','aube')
def raide25():
    F=((180,140),(112,178),(250,170),(68,236),(296,228));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=4.6,col='#a3b07c',k=.25))
        for i,q in enumerate(Q):
            for n,j in enumerate(range(4,37,3) if not i else range(19,37,4)):s=(-1)**n;feuille(c,q[j],di(q,j)+s*22,(46-n*1.4) if not i else 30,4,'lance',*GLAUQUE[n%2],veins=0)
    def f(c):
        for i,((x,y),k) in enumerate(zip(F,(1.15,1,1,.88,.88))):
            for d in range(9):petale(c,(x,y+28*k),-90+(d-4)*21,38*k,3.2*k,'#7f9a66','#b4c890','lance')
            for m,(dx,dy) in enumerate(((0,-6),(-25,10),(25,8))):
                p=V(x+dx*k,y+dy*k)
                if m==(i%2)+1:petale(c,p+V(0,12*k),-90+dx,19*k,4.6*k,'#d8a81e','#ffe05a','ovale');continue
                rayons25(c,*p,18*k,5,.38,'#ecb420','#ffe65c',o=-90+dx*2);[trait16(c,p,rayon16(p,-90+dx*2+72*v,11*k),'#c8861a',1.1) for v in range(5)];boule(c,*p,2.6*k,'#f8f0a0')
    return t,f

@carte('althaea-hirsuta','colline','hiver')
def herissee25():
    F=((180,176,40),(88,252,33),(274,242,34),(140,344,27),(232,338,27));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=5.4,col='#b09a74'))
        for q in Q:poils(c,q,34,10,'#fbf4e4',1.5)
        for n,(x,y,a,L) in enumerate(((60,430,-166,52),(300,424,-14,52),(104,474,-156,48),(256,472,-24,48),(54,338,-150,42),(308,330,-30,42),(180,410,-90,48))):
            tige(c,((180,514),((180+x)/2,y+34),(x,y)),3.4,2.6,'#b09a74')
            for d in (-76,76,-38,38,0):feuille(c,(x,y),a+d,L*(1 if not d else .84),L*.2,'petale',*KB[(n+(d>0))%2],veins=1,crn=.12,k=4)
    def f(c):
        for x,y,r in F:
            for d in range(7):a=-90+(d-3)*36;petale(c,(x,y+r*.3),a,r*1.25,r*.13,'#86a064','#bccc90','lance')
            for d in range(15):a=10+d*11.5;trait16(c,rayon16((x,y+r*.3),a,r*.3),rayon16((x,y+r*.3),a,r*.95),'#fbf4e4',1.4)
            petale(c,(x,y+r*.95),-90,r*.8,r*.36,'#86a064','#bccc90','ovale')
            rayons25(c,x,y,r,5,.45,'#e4a8d0','#fbe2f4')
            for i in range(5):
                for g in (-15,0,15):trait16(c,rayon16((x,y),-90+72*i+g,r*.2),rayon16((x,y),-90+72*i+g,r*.8),'#c070a8',1.1)
            for i in range(14):boule(c,*rayon16((x,y),i*137,r*.15*math.sqrt(i/14+.1)),r*.05,'#ffffff')
    return t,f

@carte('samolus-valerandii','canal','hiver')
def samole25():
    F=((180,128),(100,200),(264,190));Q=[]
    def t(c):
        rosette(c,B0,116,22,'spatule',LUIS,(-176,-156,-136,-44,-24,-4),.06,veins=2);rosette(c,B0,92,20,'spatule',KB,(-116,-64,-90),.06,veins=2)
        Q.extend(pieds(c,F,w=5,col='#a3b880'))
        for i,q in enumerate(Q):alt(c,q,(12,18,24) if not i else (20,),44,12,'spatule',KA,ec=46,veins=1)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate(range(20 if not i else 23,40,2)):
                s=(-1)**n;k=1.1-.045*n;m=q[j]+V(s*19*k,2);e=q[j]+V(s*34*k,-9);c.line(s3([q[j],m,e]),'#a3b880',1.9);petale(c,m,-90+s*30,7,1.6,'#8fae62','#bcd28a','lance')
                if n<4:ell_(c,*e,6.2,6.2,'#a88a5a');ell_(c,e[0]-1.5,e[1]-1.5,3.4,3.4,'#d4bc84');[petale(c,e,-90+72*d,8,2,'#8a6a42','#a88a5a','lance') for d in (-1,0,1)]
                else:rayons25(c,*e,12.5*k,5,.38,'#dfe2f0','#ffffff',o=-90+n*15);boule(c,*e,2.5,'#e8dc6a')
            rayons25(c,*q[39],12,5,.38,'#dfe2f0','#ffffff');boule(c,*q[39],2.4,'#e8dc6a')
    return t,f

@carte('osyris-alba','colline','hiver')
def rouvet25():
    F=((180,112),(124,128),(238,124),(74,184),(290,176),(40,272),(324,264));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#7f9f58',k=.3,fin=.4))
        for i,q in enumerate(Q):
            for n,j in enumerate(range(9,39,3)):
                s=(-1)**n;feuille(c,q[j],di(q,j)+s*36,30-n*.9,3.6,'lance',*(OLIVE if i%2 else KB)[n%2],veins=0)
                if n%3==1 and n<8:
                    e=rayon16(q[j],di(q,j)+s*30,62-n*4);trait16(c,q[j],e,'#8fae62',3);[feuille(c,q[j]+(e-q[j])*u,di(q,j)+s*(30+v),20,3,'lance',*KB[0],veins=0) for u,v in ((.4,34),(.65,-34),(1,0))]
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((17,24,31) if i<3 else (20,29)):
                s=(-1)**(n+i);p=q[j]+V(s*13,3);trait16(c,q[j],p,'#8fae62',2);ell_(c,*p,9.6,9.6,'#c02c22');ell_(c,p[0]-2,p[1]-2,6,6,'#ec5a3c');boule(c,p[0]-3,p[1]-4,2.1,'#ffe0c8');boule(c,p[0],p[1]+8,1.9,'#5a2018')
            for n,j in enumerate((21,28,35,38)):
                s=(-1)**(n+i);p=q[j]+V(s*-9,-2);rayons25(c,*p,7.4,3,.42,'#d8c83e','#fbf18a','ovale');boule(c,*p,1.6,'#a8b04a')
    return t,f

@carte('veronica-anagallis-aquatica','canal','crepuscule')
def mouron_eau25():
    Q=[]
    def t(c):
        q=tige(c,(B0,(178,330),(180,130)),12,6,'#a8bc84');Q.append(q)
        for n,j in enumerate((5,12,19,26,33)):
            for s in (-1,1):feuille(c,q[j],-90+s*(66-n*4),112-n*13,19-n*2,'ovale',*KB[(n+(s>0))%2],veins=4,crn=.03,k=8)
        for s in (-1,1):feuille(c,q[39],-90+s*26,38,7,'lance',*KA[int(s>0)],veins=1)
    def f(c):
        q=Q[0]
        for n,j in enumerate((14,21,28,35)):
            for s in (-1,1):
                L=122-n*12;b=q[j];a=-90+s*(44-n*3);P=[rep(b,a,L,-s*.3,u,0) for u in np.linspace(0,L,40)];c.line(s3(P),'#a8bc84',2.6)
                for m in range(11):
                    z=P[9+m*3 if 9+m*3<40 else 39];v=(-1)**m;e=z+V(v*(13-m*.7),-4);trait16(c,z,e,'#a8bc84',1.5)
                    if m<3:ell_(c,*e,4.6,4.8,'#8fa85e');ell_(c,e[0]-1,e[1]-1,2.4,2.6,'#c4d48c')
                    elif m<9:
                        r=10.6-m*.3;[petale(c,e,45+90*d,r,r*.44,'#a496de','#dcd4fa','petale') for d in range(4)];[trait16(c,e,rayon16(e,45+90*d,r*.7),'#6a52b8',1) for d in range(4)];boule(c,*e,1.7,'#f8f8e8')
                    else:boule(c,*e,2.6,'#8fae62')
    return t,f

if __name__=='__main__':
    from multiprocessing import Pool
    cv2.setNumThreads(1)
    with Pool() as pool:pool.map(rendre,sys.argv[1:] or list(RECETTES),chunksize=1)
