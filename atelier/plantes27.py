"""Lot 27. Dessins des cartes, sur le modele d'atelier/modele_dessin.py. Beaucoup d'herbes : voir herbe27."""
import plantes26
from plantes26 import *

RECETTES=plantes26.RECETTES
RECETTES.clear()

OR27=(('#b8893f','#e8c978'),('#c79a4c','#f2da94'));VE27=(('#6f9f58','#b4d68a'),('#86b268','#cbe6a0'));POU=(('#7a4466','#b9789a'),('#8d5276','#cf94b0'));BRU=(('#6b4530','#a8764a'),('#7d5238','#bd8c58'))
def herbe27(F,t,K=KA,w=4.2,a=.8,n=13,L=150,R=5,j=(6,14),l=96,r=5,col='#93ad66',k=.4,cv=.6,ec=34,noeuds=True,amp=70):
    """Touffe et chaumes ; remplit la liste t des tiges et rend le calque."""
    def fond(c):
        touffe(c,B0,n,L,R,K,amp=amp);t.extend(pieds(c,F,w=w,col=col,k=k))
        for i,q in enumerate(t):
            z=1 if i==0 else .76;alt(c,q,j,l*z,r*(1 if i==0 else .85),'epee',K,ec=ec,cv=cv,s0=(-1)**i,veins=0)
            if noeuds:
                for m in j:boule(c,*q[m],w*.75,'#6f7f4a')
    return fond
def etages27(c,q,j0,j1,pas,L,ang,grain,ax='#b6b98a',sous=3,fin=.25,w=1.5,pend=0):
    """Panicule ample : des rameaux en étages, eux-mêmes ramifiés, un grain au bout de chacun."""
    for m,j in enumerate(range(j0,j1,pas)):
        u=(j-j0)/max(1,j1-j0);l=L*(1-(1-fin)*u)
        for s in (-1,1):
            a=di(q,j)+s*(ang-10*u);e=rayon16(q[j],a,l);e=e+V(0,pend*l);trait16(c,q[j],e,ax,w)
            for h in range(sous):
                z=q[j]+(e-q[j])*(.38+.5*h/max(1,sous));d=a+(-1)**h*32;y=rayon16(z,d,l*.3);trait16(c,z,y,ax,w*.8);grain(c,y,d)
            grain(c,e,a)
    grain(c,q[39],di(q,39))
def epi27(c,p,a,L,R,cols,n=22,ec=30,w=.3,cv=0,ar=0,arc='#d8c68e',aw=1.1,fin=.45,kind='goutte',ava=.7):
    """Épi serré à deux rangs ou plus, avec des arêtes si ar."""
    for i in range(n)[::-1]:
        u=i/n;z=rep(p,a,L,cv,L*u,0);d=a+math.degrees(cv*u);k=(1-(1-fin)*u)*min(1,.6+2.2*u)
        for s in (-1,1):
            e=d+s*(ec-10*u)
            if ar:trait16(c,z,rayon16(z,d+s*(ec-10*u)*ava,R*k+ar*(1-.25*u)),arc,aw)
            petale(c,z,e,R*k,R*w*k,*cols[(i+(s>0))%len(cols)],kind)
        petale(c,z,d,R*k*.9,R*w*k,*cols[i%len(cols)],kind)
def cylindre27(c,p,a,L,R,cols,n=300,cv=0,soie=0,sc='#e8dcae',sw=1,g=2.6):
    """Épi en queue : petits grains serrés, et des soies."""
    rg=R0(7)
    for i in range(n):
        u=i/n;v=math.sin(i*2.4)*R*min(1,((u+.03)*5)**.6,max(.02,(1-u)*4.5)**.6);z=rep(p,a,L,cv,L*u,v);d=a+math.degrees(cv*u)
        if soie and i%2==0:trait16(c,z,rayon16(z,d+v/R*58+rg.uniform(-8,8),soie),sc,sw)
        petale(c,z,d+v/R*40,g*2.6,g,*cols[i%len(cols)],'goutte')
def ombre27(c,F,K,r=5.5,ax='#b0bb72',n=12):
    for x,y,k in F:
        b=V(x,y+42*k)
        for i in range(n):
            u=math.sqrt((i+.5)/n);p=V(x+62*k*u*math.cos(i*2.4),y+22*k*u*math.sin(i*2.4));trait16(c,b,p,ax,1.8)
            for m in range(8):z=rayon16(p,m*45,10*k);trait16(c,p,z,ax,1);boule(c,*z,r*.62*k,K[m%2])

@carte('bupleurum-fruticosum','colline','ete')
def bupleure27():
    F=((180,150,1.1),(84,236,.86),(278,226,.9));Q=[]
    def t(c):
        Q.extend(pieds(c,[(x,y+40*k) for x,y,k in F],w=8,col='#8d7a5c',k=.42))
        for i,q in enumerate(Q):alt(c,q,range(7,37,4),(86 if i==0 else 68),(16 if i==0 else 13),'spatule',(('#3d7f78','#62a596','#e6f4d6'),('#4a8c80','#78b6a2','#eef8de')),ec=50,cv=.1,dl=.03,veins=2)
    return t,lambda c:ombre27(c,F,('#e2b52e','#f7e36a'),7,'#a9b45c',16)

@carte('silaum-silaus','canal','aube')
def silaus27():
    F=((180,132,1),(92,214,.78),(272,206,.8));Q=[]
    def t(c):
        Q.extend(pieds(c,[(x,y+42*k) for x,y,k in F],w=4.6,col='#8fae6a'))
        for a in (-158,-130,-50,-22):rameau26(c,B0,a,150,5,62,KA[0],2.6,42)
        for q in Q:
            for j,s in ((12,1),(20,-1)):rameau26(c,q[j],di(q,j)+s*52,74,4,36,KA[1],2,40)
    return t,lambda c:ombre27(c,F,('#d9cf6a','#f4efae'),5,'#9fb566',11)

@carte('tanacetum-corymbosum','colline','crepuscule')
def tanaisie27():
    F=((180,136,23),(116,160,20),(246,164,20),(150,196,18),(214,200,18),(86,212,17),(276,216,17));Q=[]
    def t(c):
        q=tige(c,(B0,(178,400),(180,262)),5.4,4,'#93ab70');Q.append(q)
        for x,y,r in F:tige(c,(q[39],((x+180)/2,y+60),(x,y)),2.6,2,'#93ab70')
        for a in (-164,-134,-46,-16):rameau26(c,B0,a,138,7,40,KA[1],3,62)
        for j,s in ((9,1),(17,-1),(25,1),(33,-1)):rameau26(c,q[j],di(q,j)+s*56,104-j,7,32,KA[0],2.4,60)
    def f(c):
        for x,y,r in F:soleil(c,x,y,r,((15,1,.17,'#dfe0ee','#ffffff'),),(.36,'#d99a24','#f6d258'))
    return t,f

@carte('lonicera-fragrantissima','ville','nuit')
def chevre27():
    K=(('#4b8a62','#7ab486','#e0f2c8'),('#5a9a6c','#8cc294','#eaf8d6'));Q=[]
    def t(c):
        for P in ((B0,(150,330),(196,112)),(B0,(90,400),(66,206)),(B0,(280,400),(296,196))):Q.append(tige(c,P,7,3,'#9a7358'))
        for i,q in enumerate(Q):paires(c,q,(8,15,22,29,36),56 if i else 62,19 if i else 21,'ovale',K,ec=64)
    def f(c):
        for i,q in enumerate(Q):
            for j in (13,20,27,34):
                for s in (-1,1):
                    p=rayon16(q[j],di(q,j)+s*96,22);trait16(c,q[j],p,'#d9c48a',3)
                    for a in (-46,-16,16,46):petale(c,p,-90+s*8+a,21,5.6,'#ecd9d8','#fffdf4','spatule')
                    petale(c,p,90-s*30,22,5,'#ecd9d8','#fffdf4','spatule')
                    for a in (62,84,106):z=rayon16(p,a+s*10,23);trait16(c,p,z,'#fff6dc',1.1);boule(c,*z,2.3,'#eec246')
    return t,f

@carte('elaeagnus-angustifolia','canal','ete')
def boheme27():
    K=(('#8fa6a0','#c8d8cc','#ffffff'),('#7f9a94','#b6cabc','#f4faf2'));Q=[]
    def t(c):
        for P in ((B0,(160,330),(190,112)),(B0,(100,400),(56,214)),(B0,(270,400),(304,202))):Q.append(tige(c,P,9,3,'#8a5a48'))
        for i,q in enumerate(Q):
            for j in (9,18):trait16(c,q[j],rayon16(q[j],di(q,j)+(-1)**j*62,20),'#a4705a',3)
            alt(c,q,range(7,39,3),80 if i==0 else 66,8.6,'lance',K,ec=52,veins=0,dl=.02)
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((14,20,26,32)):
                s=(-1)**n;p=q[j]+V(s*13,15);trait16(c,q[j],p,'#cdbb90',2)
                ell_(c,p[0],p[1]+8,7.4,11,'#c98d3e');ell_(c,p[0]-1,p[1]+6,5.4,8.4,'#edc77a');boule(c,p[0]-2,p[1]+3,2,'#fff6da')
                p=q[j]+V(-s*12,2);[petale(c,p,a,9,4,'#e0b63c','#fbe88c','ovale') for a in (0,90,180,270)]
    return t,f

def euph27(F,kind,L,R,fl,lb,rb,K,ec=42):
    Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=4.4,col='#b08a76'))
        for i,q in enumerate(Q):
            for n,j in enumerate(range(4,37,2)):s=(-1)**n;feuille(c,q[j],di(q,j)+s*(ec+(n%3)*9),L*(1-.1*i/2),R,kind,*K[n%2],veins=0)
    def f(c):
        for i,(q,(x,y,k)) in enumerate(zip(Q,F)):
            for a in range(-162,-10,36):
                z=rayon16((x,y),a,46*k);trait16(c,(x,y),z,'#a9bb70',2.6)
                for e in (z,rayon16(z,a-32,25*k),rayon16(z,a+32,25*k)):
                    trait16(c,z,e,'#a9bb70',1.8)
                    for d in (-80,80,-12):petale(c,e,a+d,lb*k,rb*k,*fl,kind)
                    boule(c,*e,4*k,'#d8c640');boule(c,e[0]+2,e[1]-2,1.9*k,'#a04c34')
    return t,f
@carte('euphorbia-falcata','colline','braise')
def faux27():return euph27(((180,196,1.1),(92,278,.84),(268,270,.86)),'spatule',42,8,(('#6f9c50','#c4dc7c')),24,10,(('#4c8a72','#7cb494','#e0f4cc'),('#5b987c','#8ec2a0','#eaf8d6')))
@carte('euphorbia-exigua','colline','nuit')
def exigu27():return euph27(((180,222,1),(106,292,.8),(256,284,.84),(70,366,.62),(298,360,.64)),'lance',40,2.8,(('#4f9468','#9ccc84')),26,4.2,(('#3f8a68','#72b48c','#dcf2cc'),('#50986f','#86c296','#e4f6d2')),30)

@carte('trifolium-subterraneum','ville','crepuscule')
def enterre27():
    F=((84,300),(150,232),(226,246),(290,314),(116,392),(252,396),(182,330));Q=[]
    def t(c):
        for x,y in ((44,486),(316,484)):tige(c,(B0,((x+180)/2,530),(x,y)),5,3,'#a5a070')
        for x,y in F:trefle(c,(x,y),-90+(x-180)*.16,46,25,KB[int(x)%2],(180+(x-180)*.55,508),coeur=True,tache='#d8ecb4')
    def f(c):
        for x,y,a in ((70,462,70),(126,452,102),(236,452,78),(294,462,110)):
            b=V(180+(x-180)*.55,512);tige(c,(b,((b[0]+x)/2,y-46),(x,y)),2.6,2,'#a5b274')
            for d in (-52,-18,18,52):
                z=rayon16((x,y),a+d,11);petale(c,(x,y),a+d,30,6.4,'#e4d2dc','#fffaf2','ovale');petale(c,(x,y),a+d,13,4.4,'#a04c6a','#c87a90','ovale')
        for x in (106,252):
            trait16(c,(x,478),(x,520),'#a5b274',2.4);noeud15(c,V(x,534),13,16,('#c0a070','#dcc494','#9a7a52'))
            for a in range(0,360,40):trait16(c,(x,534),rayon16((x,534),a,19),'#f0e2c0',1.2)
    return t,f

@carte('trigonella-monspeliaca','colline','hiver')
def trigo27():
    F=((180,262),(70,330),(292,322),(118,246),(246,250));Q=[]
    def t(c):
        for x,y in F:Q.append(tige(c,(B0,((x+180)/2,470),(x,y)),4,2.6,'#98a878'))
        for q in Q:
            for n,j in enumerate((11,20,29,38)):
                s=(-1)**n;p=rayon16(q[j],di(q,j)+s*50,30);trefle(c,p,di(q,j)+s*50,27,13,KD[n%2],q[j],crn=.12)
    def f(c):
        for q in Q:
            for n,j in enumerate((15,25,34)):
                p=q[j]
                for h in range(7):
                    a=-90+(h-3)*34;e=np.array([rep(p,a,31,.9 if h>3 else -.9,u,0) for u in np.linspace(0,31,14)]);c.line(s3(e),'#9a7c4c' if n<1 else '#8fb060',4);c.line(s3(e),'#d8c088' if n<1 else '#cfe49a',1.5)
                if n==2:
                    for h in range(6):petale(c,p,-150+h*24,15,4.6,'#dca81e','#fbe262','ovale')
    return t,f

@carte('lemna-gibba','canal','aube')
def ventrue27():
    F=((180,176,1.35),(82,262,.95),(276,266,1.05),(172,338,1.15),(64,404,.8),(286,418,.9))
    def t(c):
        for x,y,k in F:
            for d in (-14,16):tige(c,[(x+d*k,y+10),(x+d*k-9,y+62*k),(x+d*k+10,y+104*k)],2.2,1,'#dfe6ba')
    def f(c):
        for x,y,k in F:
            for d,s in ((-27,1),(29,.84)):
                r=33*k*s;X=x+d*k
                T=np.linspace(0,math.pi,40);c.fill(s3(np.stack([X+r*np.cos(T),y+r*1.02*np.sin(T)],1)),'#cfe0b0')
                for i in range(15):u=math.sqrt((i+.5)/15);a=.25+(i*2.4)%2.64;ell_(c,X+r*.84*u*math.cos(a),y+4+r*.8*u*math.sin(a),r*.13,r*.12,'#f2f8dc')
                ell_(c,X,y,r,r*.3,'#4f9448');ell_(c,X,y-2,r*.93,r*.23,'#8ccc5c');ell_(c,X-r*.3,y-4,r*.34,r*.07,'#d4f09c')
    return t,f

@carte('tulipa-gesneriana-cultivar','ville','braise')
def tulipe27():
    F=((180,196,1.2),(84,272,.86),(276,262,.9));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=7.5,col='#8fb28a',fin=.9))
        for a,L,R,cv in ((-138,190,25,.5),(-42,196,25,-.5),(-112,232,24,-.2),(-66,222,23,.25)):feuille(c,B0,a,L,R,'lance',*GLAUQUE[a%2],veins=5,cv=cv)
    def f(c):
        for x,y,k in F:
            p=V(x,y)
            for a,K in ((-118,0),(-62,0),(-90,0)):petale(c,p,a,78*k,20*k,'#a42f3e','#c94a4e','ovale')
            for a,s in ((-106,1),(-74,-1)):feuille(c,p+V(-s*9*k,3),a,80*k,25*k,'ovale','#c83a44','#ee6a5c','#ffc49a',veins=3,cv=s*.35)
            petale(c,p+V(0,5),-90,66*k,19*k,'#dc4f4c','#fb8a70','ovale')
            petale(c,p+V(0,6),-90,20*k,10*k,'#f0b23c','#ffe08a','ovale')
    return t,f

def mauve27(F,r,ca,cb,nv,L,lobes,fruit,w=.36,kt='lobe'):
    Q=[]
    K=(('#4c8f62','#78b682','#e2f4cc'),('#5b9c6c','#8ac492','#ecf8d8'))
    def rond(c,p,a,R,K0):
        for i in range(lobes):d=(i-(lobes-1)/2)*(230/lobes);petale(c,p,a+d,R,R*.36,K0[0],K0[1],'petale');
        for i in range(lobes):d=(i-(lobes-1)/2)*(230/lobes);trait16(c,p,rayon16(p,a+d,R*.8),K0[2],1.4)
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#93a86e'))
        for i,q in enumerate(Q):
            for n,j in enumerate((8,16,24,32)):
                s=(-1)**(n+i);z=rayon16(q[j],di(q,j)+s*56,(58-6*n)*(1 if i==0 else .8));trait16(c,q[j],z,'#93a86e',2.6);rond(c,z,di(q,j)+s*50,(L-5*n)*(1 if i==0 else .8),K[n%2])
    def f(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((12,20,28,35,39)):
                s=(-1)**(n+i+1);p=q[j]+V(s*(15 if j<39 else 0),-7)
                if fruit and n%2==0 and j<39:
                    for a in range(0,360,40):petale(c,p+V(0,8),a,11,4.6,'#b0b86a','#e0e4a0','ovale')
                    boule(c,p[0],p[1]+8,3,'#8a8a50')
                for a in range(5):
                    d=-90+72*a
                    for h in (-1,1):petale(c,p,d+h*11,r,r*w*.72,ca,cb,'spatule')
                    if nv:[trait16(c,rayon16(p,d+h,r*.22),rayon16(p,d+h,r*.8),nv,1.5) for h in (-14,0,14)]
                boule(c,*p,max(2.6,r*.15),'#fff0d8')
    return t,f
@carte('malva-parviflora','ville','hiver')
def petitesfl27():return mauve27(((180,190),(80,292),(284,284)),11,'#d8c8e0','#fffaff',None,48,7,True)
@carte('malva-mauritiana','colline','crepuscule')
def maurit27():return mauve27(((180,132),(92,232),(272,222)),33,'#7a2f7e','#b65aae','#451a52',50,5,False,.42)

@carte('plantago-arenaria','canal','ete')
def sables27():
    F=((180,190),(104,262),(254,254));Q=[];E=[]
    def t(c):
        Q.extend(pieds(c,F,w=4,col='#a3a870'))
        for i,q in enumerate(Q):
            for n,j in enumerate((7,14,21,28,35)):
                for s in (-1,1):feuille(c,q[j],di(q,j)+s*58,(86-6*n)*(1 if i==0 else .8),3.6,'epee',*KC[n%2],veins=0,cv=-s*.5)
                if j>15:
                    for s in (-1,1):e=rayon16(q[j],di(q,j)+s*32,(66-4*n)*(1 if i==0 else .8));trait16(c,q[j],e,'#a3a870',2);E.append((e,di(q,j)+s*26))
            E.append((q[39],di(q,39)))
    def f(c):
        for p,a in E:
            epidense(c,p,a,30,11,(('#8c7446','#cdb47c'),('#a68c58','#e4cf9c')),n=16,w=.44)
            for d in range(-70,71,28):z=rayon16(rayon16(p,a,13),a+d,17);trait16(c,rayon16(p,a,13),z,'#fff4d4',1);boule(c,*z,1.9,'#f0cf68')
    return t,f

@carte('fagopyrum-tataricum','ville','aube')
def tatar27():
    F=((180,142),(88,240),(274,230));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6,col='#a9b070'))
        for i,q in enumerate(Q):
            for n,j in enumerate((7,14,21,28)):
                s=(-1)**(n+i);k=(1-.13*n)*(1 if i==0 else .8);z=rayon16(q[j],di(q,j)+s*52,40*k);feuille(c,z,di(q,j)+s*62,74*k,42*k,'fleche',*KB[n%2],veins=3,pet=q[j])
    def f(c):
        for i,q in enumerate(Q):
            for j in (17,24,31,39):
                s=(-1)**(j+i);e=rayon16(q[j],di(q,j)+(s*36 if j<39 else 0),54 if i==0 else 42);o=.3 if j<39 else .02
                trait16(c,q[j],e,'#b9c07c',2)
                for h in range(6):
                    p=q[j]+(e-q[j])*(o+.14*h)+V((-1)**h*6,0)
                    if h%2:
                        for a in range(5):petale(c,p,a*72,7,3.4,'#c9d692','#fbfbe4','ovale')
                    else:
                        for a in (-90,30,150):petale(c,p,a,9.5,6,'#7c6440','#b89a64','ovale')
                        boule(c,*p,2.2,'#dcc48c')
    return t,f

@carte('pteris-vittata','mur','ete')
def rubane27():
    def t(c):
        for n,(a,L,cv) in enumerate(((-148,176,-.5),(-32,176,.5),(-118,268,-.5),(-62,268,.5))):fronde(c,a,L,cv,n)
    def fronde(c,a,L,cv,n,m=13):
        P=np.array([rep(B0,a,L,cv,u,0) for u in np.linspace(0,L,40)]);c.fill(s3(taper(P,4.4,2)),'#b5a268')
        for i in range(m):
            j=6+i*32//m;l=(26+30*math.sin(math.pi*min(1,(i+2)/(m*.9))))*(L/250)
            for s in (-1,1):feuille(c,P[j],di(P,j)+s*66,l*(.8 if n<6 else 1),5.4,'epee',*(KB if n%2 else CLAIR)[int(s>0)],veins=0,cv=-s*.18)
        feuille(c,P[39],di(P,38),L*.2,5,'epee',*KB[n%2],veins=0)
    return t,lambda c:fronde(c,-90,372,.14,6,19)

@carte('rubus-laciniatus','mur','crepuscule')
def laciniee27():
    Q=[]
    def t(c):
        for P in ((B0,(60,360),(206,120)),(B0,(40,470),(54,250)),(B0,(300,440),(302,206))):Q.append(tige(c,P,8,4,'#8e5a66'))
        for q in Q:
            for j in range(4,38,3):trait16(c,q[j],rayon16(q[j],di(q,j)+(-1)**j*110,10),'#d8949a',2.4)
            for n,j in enumerate((9,18,27,36)):
                s=(-1)**n;b=rayon16(q[j],di(q,j)+s*62,24);a=di(q,j)+s*62;trait16(c,q[j],b,'#8e8a60',2.6)
                for d in (-84,-42,42,84,0):
                    l=44 if d else 56
                    for u,r in ((.3,.42),(.55,.34),(.76,.22)):
                        for v in (-1,1):petale(c,rayon16(b,a+d,l*u),a+d+v*36,l*r,l*.07,*KA[n%2][:2],'lance')
                    feuille(c,b,a+d,l,l*.12,'lance',*KA[n%2],veins=0)
    def f(c):
        for q,J in zip(Q,((22,31,39),(24,39),(24,39))):
            for n,j in enumerate(J):
                p=q[j]+V((-1)**n*18 if j<39 else 0,-12)
                if n==len(J)-1:
                    for a in range(5):petale(c,p,a*72-90,22,9,'#e6bccc','#fff2f6','spatule')
                    for a in range(0,360,24):z=rayon16(p,a,10);trait16(c,p,z,'#f6efc0',1);boule(c,*z,1.7,'#e8cf7c')
                else:
                    for a in range(0,360,72):petale(c,p+V(0,4),a,19,4,'#8fae76','#b9d09a','lance')
                    for i in range(16):u=math.sqrt((i+.5)/16);boule(c,p[0]+14*u*math.cos(i*2.4),p[1]+4+15*u*math.sin(i*2.4),5,('#3b2448','#54305e','#6e3a62')[i%3])
    return t,f

@carte('petunia-grandiflora','ville','hiver')
def petunia27():
    F=((180,182,1.2),(90,262,.95),(272,256,1),(132,352,.8),(236,356,.82));Q=[]
    def t(c):
        for x,y,k in F:Q.append(tige(c,(B0,((x+180)/2,(y+522)/2+30),(x,y)),5.4,4,'#8fb276'))
        for q in Q:alt(c,q,(6,12,18,24,30),62,18,'ovale',KB,ec=60);poils(c,q,26,5,'#f2f8dc')
    def f(c):
        for x,y,k in F:
            for a in (40,90,140):petale(c,(x,y+18*k),a,28*k,4*k,*KB[0][:2],'lance')
            for a in range(5):petale(c,(x,y),a*72-90,47*k,25*k,'#a868b4','#dca6dc','spatule')
            for a in range(5):trait16(c,(x,y),rayon16((x,y),a*72-90,38*k),'#8a489a',1.8);trait16(c,(x,y),rayon16((x,y),a*72-54,26*k),'#f0d0f0',1.3)
            ell_(c,x,y,9*k,8*k,'#f0e4a8');ell_(c,x,y+1,5*k,4.6*k,'#6a3a72');boule(c,x,y-1,2.4*k,'#f4dc74')
    return t,f

@carte('cotinus-coggygria','colline','aube')
def perruque27():
    F=((180,166,1.1),(76,250,.85),(286,240,.88));Q=[]
    def t(c):
        Q.extend(pieds(c,[(x,y+44*k) for x,y,k in F],w=9,col='#8c6454'))
        for i,q in enumerate(Q):
            for n,j in enumerate((7,13,19,25,31)):
                s=(-1)**(n+i);z=rayon16(q[j],di(q,j)+s*58,20);feuille(c,z,di(q,j)+s*58,(56-2*n)*(1 if i==0 else .84),(25-n)*(1 if i==0 else .84),'ovale',*((('#4d8f78','#7cb898','#eef4b8'),('#5a9a74','#90c492','#f6f4c0'))[n%2]),veins=5,pet=q[j],pc='#c0837a')
    def f(c):
        rg=R0(5)
        for x,y,k in F:
            for i in range(64):
                u=math.sqrt((i+.5)/64);p=V(x+62*k*u*math.cos(i*2.4),y+54*k*u*math.sin(i*2.4))
                trait16(c,(x+(p[0]-x)*.3,y+44*k+(p[1]-y-44*k)*.3),p,'#b9707e',1.2)
                for h in range(7):trait16(c,p,rayon16(p,h*51+i*17,14*k),('#cf7c8c','#eeb0b0','#b96480')[i%3],1.9)
            for i in range(9):a=i*2.4;boule(c,x+40*k*math.sqrt(i/9)*math.cos(a),y+36*k*math.sqrt(i/9)*math.sin(a),2.8,'#a8b060')
    return t,f

# --- les herbes ---
@carte('phalaris-canariensis','ville','ete')
def canaries27():
    Q=[]
    def f(c):
        for q,k in zip(Q,(1.15,.9,.92)):
            p=q[39];a=di(q,38)
            for i in range(12)[::-1]:
                for s in (-1.2,1.2,-.6,.6,0) if i%2 else (-.9,.9,-.3,.3):
                    u=i/11;z=rayon16(p,a,62*k*u)+V(s*19*k*math.sin(math.pi*(.2+.74*u))**.8,0);feuille(c,z,a+s*(30-16*u),18*k,6.4*k,'ovale','#d3dfba','#fbfdea','#4f9450',veins=0,lw=2)
    return herbe27(((180,186),(88,258),(272,246)),Q,KC,r=8,l=110),f
@carte('tragus-racemosus','ville','crepuscule')
def bardanette27():
    Q=[]
    def f(c):
        for q in Q:
            for n,j in enumerate(range(15,40)):
                s=(-1)**n;p=q[j];k=1-.4*(j-16)/24;z=rayon16(p,di(q,j)+s*66,5*k)
                petale(c,z-V(0,0),di(q,j)+s*38,18*k,6.4*k,*POU[n%2],'ovale')
                for h in range(4):
                    y=rayon16(z,di(q,j)+s*38,4+h*3.6*k);trait16(c,y,rayon16(y,di(q,j)+s*104,8*k),'#f0c8d4',1.3)
    return herbe27(((180,176),(74,262),(284,254),(120,308),(246,312)),Q,CLAIR,a=.6,n=15,L=96,R=6.4,j=(5,),l=54,r=6,col='#a7976c',amp=82),f
@carte('cynosurus-cristatus','colline','ete')
def cretelle27():
    Q=[]
    def f(c):
        for q,k in zip(Q,(1,.84,.82,.66)):
            p=q[39];a=di(q,38)
            for i in range(17)[::-1]:
                z=rayon16(p,a,(4+110*i/17)*k);s=(-1)**i;w=1-.3*i/17
                for h in range(6):petale(c,rayon16(z,a+s*50,(h-.6)*2.2*k),a+s*(66-h*12),17*k*w,2.6,*VE27[h%2],'lance')
                if i%3==0:trait16(c,z,rayon16(z,a+s*88,17*k),'#c790a8',1);boule(c,*rayon16(z,a+s*88,17*k),2.2,'#b46a90')
    return herbe27(((180,206),(104,276),(258,268),(128,350)),Q,KA,w=3.2,R=3.4,r=3.4),f
@carte('aegilops-ovata','colline','hiver')
def egilope27():
    Q=[]
    def f(c):
        for q,k in zip(Q,(1.2,.9,.94,.72)):
            p=q[39];a=di(q,38)
            for z,l,n in ((16,92,7),(32,76,7),(46,58,5)):
                y=rayon16(p,a,z*k)
                for h in range(n):d=(h-(n-1)/2)*15;trait16(c,y,rayon16(y,a+d,(l+22)*k),'#d9b777' if h%2 else '#8fa35c',2.8)
            for z,l,r in ((38,26,8),(18,34,12),(-2,36,13)):feuille(c,rayon16(p,a,z*k),a,l*k,r*k,'ovale','#7ea062','#b9d08a','#eef4c8',veins=0);[trait16(c,rayon16(p,a,(z+3)*k)+V(d*k,0),rayon16(p,a,(z+l*.8)*k)+V(d*.7*k,0),'#e2ecb4',1.2) for d in (-4,4)]
    return herbe27(((180,286),(88,338),(276,330),(130,404)),Q,KB,w=3.4,L=100,l=64,r=4.6,amp=84,col='#a8ac74'),f
@carte('eragrostis-pilosa','ville','aube')
def eragro27():
    Q=[]
    def g(c,p,a):
        for h in range(5):petale(c,rayon16(p,a,h*3.3),a+(-1)**h*20,6.4,2,*(POU[0] if h%2 else VE27[0]),'ovale')
    def f(c):
        for q,k in zip(Q,(1,.8,.82,.64)):etages27(c,q,14,38,4,84*k,42,g,'#b49a94',4,.2,1.2)
    return herbe27(((180,128),(76,232),(286,222),(128,322)),Q,KA,w=3,L=124,R=3.4,j=(5,11),l=78,r=3.6,amp=82),f
@carte('melica-ciliata','mur','crepuscule')
def melique27():
    Q=[]
    def f(c):
        for q,k in zip(Q,(1,.82,.84,.66,.68)):cylindre27(c,q[22],di(q,30),165*k,11*k,(('#d8c48c','#fff4d0'),('#c4ac74','#f2e2b4')),150,(.12 if q[39][0]>180 else -.12),17*k,'#fffcee',1.3,2.8)
    return herbe27(((186,152),(92,226),(276,216),(48,312),(316,304)),Q,KC,w=3,n=19,L=150,R=2.8,j=(5,),r=2.8),f
@carte('panicum-capillare','ville','hiver')
def capillaire27():
    Q=[]
    def g(c,p,a):petale(c,p,a,8,2.8,'#8c5070','#d49ab0','ovale')
    def f(c):
        for q,k in zip(Q,(1.1,.8,.82)):
            for j in range(13,39,3):
                for s in (-1,1):
                    e=rayon16(q[j],di(q,j)+s*(58-j*.5),(128-j*1.9)*k);trait16(c,q[j],e,'#c99aa8',1.1)
                    for u in (.35,.5,.65,.8):
                        for d in (-30,30):z=q[j]+(e-q[j])*u;y=rayon16(z,di(q,j)+s*50+d,26*k);trait16(c,z,y,'#c99aa8',.9);g(c,y,di(q,j)+s*50+d)
                    g(c,e,di(q,j)+s*50)
    t=herbe27(((180,136),(84,262),(278,256)),Q,CLAIR,w=6,n=9,L=140,R=10,j=(4,9),l=118,r=10.5,col='#a2b27a')
    def fond(c):t(c);[poils(c,q,22,7,'#fbfbe8') for q in Q]
    return fond,f
@carte('poa-bulbosa','mur','aube')
def bulbeux27():
    Q=[]
    t=herbe27(((180,206),(94,278),(264,270),(134,338)),Q,KA,w=3.2,L=92,R=3.2,j=(9,17),l=52,r=3.2,amp=64)
    def fond(c):
        t(c)
        for x in (150,166,181,197,212):
            ell_(c,x,520,8.5,12,'#a4647a');ell_(c,x-1,518,6,9,'#dca0aa');petale(c,(x,514),-90,18,4,'#c48896','#eec0bc','goutte')
    def g(c,p,a):
        for d,l in ((-16,20),(4,26),(20,17)):petale(c,p,a+d*.9,l,2.6,'#5f9a58','#a8d47c','epee')
        for d in (-20,0,20):petale(c,p,a+d,10,4,*POU[0],'ovale')
    def f(c):
        for q,k in zip(Q,(1,.84,.84,.7)):etages27(c,q,23,38,4,44*k,44,g,'#a9a078',2,.35,1.4)
    return fond,f
@carte('polypogon-monspeliensis','canal','ete')
def polypogon27():
    Q=[]
    def f(c):
        for q,k in zip(Q,(1.1,.9,.92,.7)):cylindre27(c,q[39]-V(0,-6),di(q,38),112*k,13*k,(('#b6a868','#e6dca4'),('#a2b070','#d8e2a6')),230,.15 if q[39][0]>180 else -.1,21*k,'#fbf3d2',1.7,2.7)
    return herbe27(((180,236),(98,286),(264,278),(136,376)),Q,KB,w=4,R=7,r=7,l=90),f
@carte('triticum-aestivum','colline','ete')
def ble27():
    Q=[]
    def f(c):
        for q,k in zip(Q,(1.15,.95,.97)):
            p=q[39];a=di(q,38)
            for i in range(10)[::-1]:
                z=rayon16(p,a,104*k*i/10);s=(-1)**i
                for v in (-1,1):
                    trait16(c,z,rayon16(z,a+v*17,(46 if i>6 else 32)*k),'#b88f42',1.7)
                    petale(c,z+V(v*3*k,0),a+v*(26-i),25*k,7.4*k,*OR27[(i+(v>0))%2],'ovale')
                petale(c,z,a,(30 if i==9 else 24)*k,7*k,*OR27[i%2],'ovale')
    return herbe27(((180,214),(84,266),(276,256)),Q,KC,w=6,n=9,R=8.5,r=9.5,l=116,col='#c0b070'),f
@carte('avena-sativa','colline','aube')
def avoine27():
    Q=[]
    def f(c):
        for q,k in zip(Q,(1.1,.86,.88)):
            for m,j in enumerate(range(17,40,4)):
                for s in (-1,1):
                    a=di(q,j)+s*56;l=(80-m*11)*k;e=rayon16(q[j],a,l);z=e+V(s*5,18*k);tige(c,(q[j],rayon16(e,-90,9),z),1.8,1.2,'#b5bb76')
                    for d in (-15,15):petale(c,z,90+d,31*k,7*k,*(VE27[0] if d<0 else OR27[1]),'lance')
                    petale(c,z+V(0,4),90,21*k,4.4*k,'#dfe8b4','#fbf8d8','lance')
    return herbe27(((180,122),(84,226),(278,216)),Q,KC,w=5.4,n=9,R=8,j=(4,10),r=9,l=112),f
@carte('panicum-miliaceum','ville','crepuscule')
def millet27():
    Q=[]
    def f(c):
        for q,k,s in zip(Q,(1.1,.86,.88),(1,-1,1)):
            p=q[39]
            for i in range(15):
                e=p+V(s*(12+i*5.4)*k,(2+abs(i-4)*4+i*6.4)*k);m=p+V(s*(16+i*3)*k,-(40-i*1.5)*k)
                R_=tige(c,(p,m,e),1.5,1,'#a9b070')
                for j in range(14,40,5):boule(c,*(R_[j]+V((-1)**j*2.4,1)),4.1*k,('#d9b04c','#eed080','#b9b85e')[(i+j)%3])
    t=herbe27(((140,176),(108,274),(238,256)),Q,CLAIR,w=7.5,n=7,L=140,R=12,j=(5,12,20),l=120,r=13,col='#9cb474')
    return t,f
@carte('setaria-italica','ville','ete')
def oiseaux27():
    Q=[]
    def f(c):
        for q,k,s in zip(Q,(1.15,.9,.92),(1,-1,1)):cylindre27(c,q[39],di(q,38)+s*12,(150 if k>1 else 118)*k,14*k,(('#c08a3a','#efc974'),('#a8782e','#dcae58'),('#cfa04c','#f8dc94')),260,s*2.9,17*k,'#a8646a',1.6,3.5)
    return herbe27(((132,196),(122,300),(224,292)),Q,KB,w=7,n=7,L=140,R=11,j=(6,14,22),l=116,r=11.5),f
@carte('setaria-pumila','ville','aube')
def pumila27():
    Q=[]
    def f(c):
        for q,k in zip(Q,(1.1,.9,.92,.76)):cylindre27(c,q[39],di(q,38),88*k,8.5*k,(('#7fa04e','#c6da88'),('#92b05c','#d8e69c')),130,0,19*k,'#e8a53e',1.7,3.4)
    return herbe27(((180,214),(94,272),(266,264),(136,350)),Q,KA,w=4,R=6,r=6.4,l=100,amp=76),f
def brize27(grand):
    Q=[]
    F=((180,140),(92,238),(276,230)) if grand else ((180,128),(86,232),(282,222),(130,318))
    def bijou(c,p,k,a=90):
        n=7 if grand else 4
        for i in range(n)[::-1]:
            u=i/(n-1);z=rayon16(p,a,(33 if grand else 9)*k*u);r=(1-.62*u)*k
            for s in (-1,1):feuille(c,z,a+s*(50-16*u),(21 if grand else 11)*r,(9.4 if grand else 5.4)*r,'ovale',*(('#c0a860','#f0e4ae','#fff8dc') if i%2 else ('#a8b06a','#e4eab0','#fffbe0')),veins=0)
            if grand and i<2:petale(c,z,a,9*r,7*r,'#8a4c5c','#b87880','ovale')
    def f(c):
        for q,k in zip(Q,(1.1,.86,.88,.74)):
            if grand:
                for j,s,l in ((27,1,46),(31,-1,42),(35,1,32),(39,-1,24),(39,1,15)):
                    e=q[j]+V(s*l*k,(10 if j<39 else 20)*k);tige(c,(q[j],q[j]+V(s*l*.75*k,-30*k),e),1.5,1.1,'#b3a868');bijou(c,e,k)
            else:
                for j in range(14,40,4):
                    for s in (-1,1):
                        e=rayon16(q[j],di(q,j)+s*40,(92-j*1.9)*k);trait16(c,q[j],e,'#b3b47c',1.2)
                        for u in (.5,.75,1):z=q[j]+(e-q[j])*u;y=z+V(s*9*k,11*k);trait16(c,z,y,'#b3b47c',1);bijou(c,y,k)
    return herbe27(F,Q,KA,w=3.4,L=120,R=5 if grand else 6,r=5.4,l=84),f
@carte('briza-maxima','colline','crepuscule')
def grandeb27():return brize27(True)
@carte('briza-minor','colline','aube')
def petiteb27():return brize27(False)
@carte('deschampsia-coespitosa','canal','hiver')
def canche27():
    Q=[]
    def g(c,p,a):
        for d in (-12,12):petale(c,p,a+d,9,2.8,'#b49a86' if d<0 else '#a888a4','#f6ecd8','lance')
    def f(c):
        for q,k in zip(Q,(1,.86,.88,.7,.7)):etages27(c,q,20,38,3,68*k,58,g,'#cbb89a',3,.2,1.1)
    return herbe27(((180,106),(96,176),(266,168),(44,276),(318,268)),Q,KA,w=3.2,n=27,L=196,R=3.8,j=(6,),r=3.4,amp=84),f
@carte('bromus-madritensis','mur','hiver')
def madrid27():
    Q=[]
    def f(c):
        for q,k in zip(Q,(1.1,.9,.92,.74)):
            for n,j in enumerate((24,28,32,35,38,39)):
                for s in (-1,1):
                    a=di(q,j)+s*(27-n*4);b=rayon16(q[j],a,(28-n*4)*k);trait16(c,q[j],b,'#a9868e',1.6)
                    for h in range(6)[::-1]:
                        z=rayon16(b,a,h*8*k);v=(-1)**h;trait16(c,z,rayon16(z,a+v*11,46*k),'#a0607c',1.9);petale(c,z,a+v*11,20*k,3.4*k,*(POU[0] if h%2 else VE27[0]),'lance')
    return herbe27(((180,222),(100,280),(260,272),(132,382)),Q,KB,w=3.4,L=104,R=4.4,r=4.6,l=72),f
@carte('cynosurus-echinatus','colline','crepuscule')
def herisse27():
    Q=[]
    def f(c):
        for q,k in zip(Q,(1.15,.9,.92,.74)):
            p=q[39];a=di(q,38);b=rayon16(p,a+8,10*k)
            for i in range(90):
                u=i/90;s=math.sin(i*2.4);z=rayon16(p,a,52*k*u)+V(s*15*k*math.sin(math.pi*(.2+.7*u)),0);d=a+s*62
                trait16(c,z,rayon16(z,d,35*k),'#f2e8fb' if i%3 else '#96769e',1.8);petale(c,z,d,13*k,3*k,*VE27[i%2],'lance')
    return herbe27(((180,214),(90,272),(270,264),(132,346)),Q,KA,w=3.6,R=6,r=6.6,l=92),f
@carte('alopecurus-pratense','colline','hiver')
def pres27():
    Q=[]
    def f(c):
        for q,k in zip(Q,(1.15,.95,.97,.78)):
            cylindre27(c,q[39],di(q,38),98*k,10.5*k,(('#6f8f78','#b8cfae'),('#86a286','#d4e2c0')),220,.06,11*k,'#eef4de',1,3)
            for i in range(16):z=rayon16(q[39],di(q,38),90*k*(i+1)/17);y=rayon16(z,di(q,38)+(-1)**i*82,(13+i*5%7)*k);trait16(c,z,y,'#e8e0f0',.9);petale(c,y-V(0,3),90,7,2,'#c77a3c','#eeb46c','ovale')
    return herbe27(((180,176),(92,236),(268,228),(130,338)),Q,KA,w=4.4,R=6.6,r=7,l=104),f
@carte('aira-caryophyllea','colline','ete')
def aira27():
    Q=[]
    def g(c,p,a):
        for d in (-20,20):petale(c,p,a+d,11,3.4,'#b9a6a0' if d<0 else '#a8849a','#fdf6ea','lance');trait16(c,p,rayon16(p,a+d*.4,17),'#a8705c',.9)
    def f(c):
        for q,k in zip(Q,(1,.84,.86,.66,.68)):
            for j in (21,27,33,39):
                for s in (-1,1):
                    a=di(q,j)+s*(42 if j<39 else 20);e=rayon16(q[j],a,(66-j*.7)*k);trait16(c,q[j],e,'#c9a89a',1.1)
                    for d in (-36,0,36):y=rayon16(e,a+d,24*k);trait16(c,e,y,'#c9a89a',.9);g(c,y,a+d)
    return herbe27(((180,158),(100,232),(262,224),(50,322),(312,314)),Q,KD,w=2.4,n=11,L=62,R=2.4,j=(5,12),l=34,r=2.2,col='#b79a82',amp=76),f
@carte('gaudinia-fragilis','colline','aube')
def gaudinie27():
    Q=[]
    def f(c):
        for n,(q,k) in enumerate(zip(Q,(1.1,.9,.92,.76))):
            p=q[39];a=di(q,38);m=13 if n!=1 else 7
            for i in range(m)[::-1]:
                z=rayon16(p,a,12.5*k*i);s=(-1)**i;trait16(c,z,rayon16(z,a,13*k),'#b4bb78',3)
                for h in range(3):y=rayon16(z,a+s*17,h*7*k);trait16(c,y,rayon16(y,a+s*(30+h*10),27*k),'#b07f40',1.8);petale(c,y,a+s*(17-h*4),22*k,4*k,*VE27[h%2],'lance')
            if n==1:
                z=V(p[0]-26,p[1]-62)
                for i in range(5):y=rayon16(z,-158,i*12);petale(c,y,-158+(-1)**i*17,19,3.8,*VE27[i%2],'lance');trait16(c,y,rayon16(y,-158+(-1)**i*30,26),'#c39a5c',1.2)
    return herbe27(((180,246),(104,292),(258,284),(60,372)),Q,KB,w=3.2,R=4,r=4.4,l=82),f
@carte('eleusine-tristachya','ville','hiver')
def tristachya27():
    Q=[]
    def f(c):
        for q,k,N in zip(Q,(1.25,1,1.02,.84,.86),((-34,4,40),(-30,30),(-32,2,34),(-28,28),(-30,30))):
            for d in N:
                p=q[39];a=di(q,38)+d
                for i in range(11)[::-1]:
                    z=rayon16(p,a,58*k*i/11);w=min(1,.62+.1*i)*(1-.03*i)
                    for s in (-1,1):petale(c,z,a+s*50,18*k*w,4.6*k,*(VE27[i%2] if s<0 else ('#5c8258','#a2c07c')),'ovale')
                petale(c,rayon16(p,a,54*k),a,15*k,4*k,*VE27[1],'ovale')
    return herbe27(((180,292),(92,336),(272,330),(84,416),(284,410)),Q,KC,w=3.8,n=17,L=128,R=5,j=(6,),l=60,r=5,amp=86),f

# --- les laîches, souchets et scirpes ---
@carte('scirpoides-holoschoenus','canal','crepuscule')
def holo27():
    F=((180,92),(112,128),(250,120),(62,198),(306,190),(148,186),(222,196),(30,300),(334,296));Q=[]
    def t(c):
        for x,y in F:Q.append(tige(c,(B0,(180+(x-180)*.45,330),(x,y)),4.2,1.6,'#5f9474' if x%4 else '#78aa82'))
    def f(c):
        for n,q in enumerate(Q[:7]):
            j=30;p=q[j];s=1 if n%2 else -1;k=1 if n<3 else .78
            for dx,dy,r in ((10,4,11),(25,-15,9.5),(21,22,9),(40,4,8)):
                z=p+V(s*dx,dy)*k;trait16(c,p,z,'#9a8a58',2);noeud15(c,z,r*k,26,('#7c5236','#a87848','#c89c64','#8e6440'))
    return t,f
@carte('schoenoplectus-lacustris','canal','aube')
def tonnelier27():
    F=((180,104),(106,148),(252,138),(56,228),(304,220),(144,252),(220,262));Q=[]
    def t(c):
        for x,y in F:Q.append(tige(c,(B0,(180+(x-180)*.7,340),(x,y)),8.6,3.6,'#3f7f6c' if x%4 else '#559478'))
        for q in Q:c.line(s3(q-V(1.6,0)),'#a4d0aa',1.3)
    def f(c):
        for n,q in enumerate(Q):
            p=q[36];s=1 if n%2 else -1;k=1 if n<3 else .8
            for a,l in ((-150,24),(-30,30),(10,40),(60,34),(150,22),(100,46)):
                z=rayon16(p,a if s>0 else 180-a,l*k);trait16(c,p,z,'#9a9460',1.7)
                for d in (-34,0,34):epidense(c,z,(90 if a>0 else a)+d,20*k,6.4*k,BRU,n=10,w=.46)
    return t,f
@carte('bolboschoenus-maritimus','canal','hiver')
def maritime27():
    Q=[]
    def f(c):
        for q,k in zip(Q,(1.1,.88,.9)):
            p=q[39]
            for a,l,cv in ((-96,150,.1),(-160,104,-.5),(-22,118,.5)):feuille(c,p,a,l*k,5,'epee',*KB[0],veins=0,cv=cv)
            for a,d in ((-140,10),(-112,16),(-88,18),(-62,16),(-34,10),(180,4),(8,4)):epidense(c,rayon16(p,a,d*k),a,40*k,12*k,BRU,n=18,w=.44,fin=.5)
            for a in (-150,-124,-76,-48,-10):z=rayon16(p,a,36*k);trait16(c,z,rayon16(z,a-20,9),'#fff3c8',1.3);trait16(c,z,rayon16(z,a+20,9),'#fff3c8',1.3)
    return herbe27(((180,252),(88,316),(274,306)),Q,KA,w=6.4,n=9,L=170,R=7,j=(6,14,22),l=150,r=7,ec=26,noeuds=False),f
@carte('cyperus-fuscus','canal','crepuscule')
def brun27():
    Q=[]
    def f(c):
        for q,k in zip(Q,(1.15,.9,.92,.74,.76)):
            p=q[39]
            for a,l in ((-166,84),(-18,96),(-118,62)):feuille(c,p,a,l*k,4.4,'epee',*KB[0],veins=0,cv=(a+90)*.006)
            for i in range(17):
                a=-176+i*10.7;b=rayon16(p,a,(6+(i*7)%15)*k)
                for h in range(7)[::-1]:z=rayon16(b,a,h*3.1*k);petale(c,z,a+(-1)**h*34,7.5*k,2.9*k,*(('#3c2636','#7a4a54') if h%2 else ('#54303e','#a06a5c')),'ovale')
    return herbe27(((180,272),(94,322),(266,316),(76,404),(290,400)),Q,CLAIR,w=4,n=17,L=116,R=5,j=(),amp=82,noeuds=False),f
@carte('cyperus-alternifolius','canal','ete')
def ombrelle27():
    F=((180,168,1.1),(76,252,.82),(286,242,.85),(126,350,.62),(238,354,.62));Q=[]
    def t(c):
        Q.extend(pieds(c,F,w=6.4,col='#6fa478',k=.4))
        for x,y,k in F:
            for i in range(17):a=i*360/17+7;L=(112 if i%2 else 98)*k*(1-.24*max(0,-math.sin(r_(a))));feuille(c,(x,y),a,L,5.4*k,'epee',*(KA if i%2 else KB)[i%2],veins=0,cv=.24*math.cos(r_(a)))
    def f(c):
        for x,y,k in F:
            for i in range(13):
                a=i*27.7;e=rayon16((x,y),a,37*k)*V(1,1);trait16(c,(x,y),e,'#c8c088',1.4)
                for d in (-34,0,34):epidense(c,e,a+d,15*k,4.6*k,(('#b0985a','#ead8a0'),('#9aa860','#dce4a4')),n=8,w=.5)
    return t,f
def laiche27(mode):
    Q=[]
    F={'souchet':((180,176),(98,246),(266,238)),'otrubae':((180,212),(96,272),(266,264),(138,350)),'bois':((180,148),(88,226),(276,218))}[mode]
    def f(c):
        for q,k in zip(Q,(1.1,.88,.9,.72)):
            s=1 if q[39][0]>=180 else -1;p=q[39]
            if mode=='souchet':
                for h,(j,l) in enumerate(((39,150),(34,120),(28,130))):feuille(c,q[j],di(q,j)+(-s if h%2 else s)*(24+h*8),l*k,5.4,'epee',*KB[h%2],veins=0,cv=(-s if h%2 else s)*.9)
                epidense(c,p,di(q,38),56*k,7*k,OR27,n=18,w=.5)
                for h,j in enumerate((38,35,32,28)):
                    d=s*(-1)**h;z=q[j]+V(d*(20+h*6),15+h*5)*k;tige(c,(q[j],q[j]+V(d*(18+h*5),-12)*k,z),1.8,1.4,'#a8b66a')
                    for i in range(15)[::-1]:
                        y=z+V(0,i*4*k)
                        for v in (-1,0,1):trait16(c,y,rayon16(y,90-v*62,14*k),'#eef4b8',1.1);petale(c,y,90-v*50,10*k,3.4*k,*VE27[(i+v)%2],'goutte')
            elif mode=='otrubae':
                for i in range(7)[::-1]:
                    for v in (-1,1,0):
                        z=rayon16(p,di(q,38),12.5*k*i+(i%3)*2)+V(v*8*(1-.13*i)*k,abs(v)*3);m=1-.06*i
                        for h in range(7):a=-90+v*40*(1-.1*i)+(h-3)*23*(1-.07*i);petale(c,z,a,17*k*m,4*k*m,*((('#8c7a34','#d8c46c'),('#b07c34','#eebc64'),('#7d9648','#c4d484'))[h%3]),'lance')
                trait16(c,p,p+V(s*34,-46)*k,'#8fae66',2.2)
            else:
                epidense(c,p,di(q,38),58*k,6*k,OR27,n=18,w=.5)
                for h,j in enumerate((36,30,24,18)):
                    d=s*(-1)**h;z=q[j]+V(d*(38+h*5),20+h*3)*k;tige(c,(q[j],q[j]+V(d*36,-16)*k,z),1.3,1.1,'#a8b66a');feuille(c,q[j],di(q,j)-d*22,(44+h*13)*k,3.6,'epee',*KB[h%2],veins=0,cv=-d*.4)
                    for i in range(11)[::-1]:y=z+V(d*i*1.2,i*5)*k;petale(c,y,90-(-1)**i*36,9.5*k,3.1*k,*VE27[i%2],'goutte')
    return herbe27(F,Q,CLAIR if mode!='otrubae' else KA,w=4.6,n=13,L=176,R=6.6 if mode!='bois' else 6,j=(5,12),l=130,r=6,ec=28,noeuds=False,col='#8eae68'),f
@carte('carex-pseudocyperus','canal','ete')
def faux_souchet27():return laiche27('souchet')
@carte('carex-otrubae','canal','aube')
def otrubae27():return laiche27('otrubae')
@carte('carex-sylvatica','colline','hiver')
def bois27():return laiche27('bois')

if __name__=='__main__':
    from multiprocessing import Pool
    cv2.setNumThreads(1)
    with Pool() as pool:pool.map(rendre,sys.argv[1:] or list(RECETTES),chunksize=1)
