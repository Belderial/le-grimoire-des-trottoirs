"""Planches du petit livre des plantes, cinquieme partie : les neuf derniers chapitres."""
from planches4 import *
import planches4
P4=('#4f9a4a','#7cbc62','#e0f4c0')
def rameau(c,x,y,h,mode,K=G2,l=30,n=5):
    q=tige(c,((x,y),(x+3,y-h*.5),(x,y-h)),4.4,2.6,T_); J=[int(6+i*31/(n-1)) for i in range(n)]
    for i,j in enumerate(J):
        f=1-.32*i/(n-1); S_=[-1,1] if mode=='opp' else [1 if i%2 else -1]
        if mode=='vert': [feuille(c,q[j],a,l*f*(1 if abs(math.cos(r_(a)))>.6 else .8),4.6*f,'lance',*K,veins=0) for a in (-172,-150,-120,-60,-30,-8)]
        else: [feuille(c,q[j],-90+s_*62,l*f,l*.36*f,'ovale',*K,veins=3) for s_ in S_]
    if mode!='vert': feuille(c,q[39],-90,l*.55,l*.2,'ovale',*G3,veins=0)
    return q
def feuilles():
    im=ciel('ete',(180,120),104); im=terre(im,226,pas=(0,20))
    im=put(im,lambda c:[rameau(c,40,226,128,'alt'),rameau(c,112,226,128,'opp'),rameau(c,182,226,128,'vert',G3,28)],3,6,.42)
    im=put(im,lambda c:pinnee(c,(252,150),-90,92,4,25,G2[0],G2[1],G2[2],'petale',ratio=.36,tk=1.05),3,6,.42)
    def main(c): tige(c,((318,150),(318,130),(318,108)),3,2.4,T_); folioles(c,(318,108),-90,44,11,5,46,'petale',G3,petit=.72,veins=2)
    im=put(im,main,3,6,.42)
    def lo(c):
        c.fill(rect(240,150,120,100),'#dfeccb'); tige(c,((276,240),(280,200),(284,150)),15,14,'#9cc47a'); q=tige(c,((280,206),(300,196),(330,176)),6,5,'#7fae5e'); feuille(c,(318,184),-24,50,18,'ovale',*G2,veins=2)
        [feuille(c,(282,208),a,24,8,'fleche' if 0 else 'ovale',*P4,veins=1) for a in (10,58)]; feuille(c,(285,197),-66,20,8,'goutte','#d86a86','#f09aae','#ffe0e6',veins=1)
    im=fenetre(im,294,196,40,'#dfeccb',lo)
    return put(im,nums([(20,84,(38,112)),(92,84,(112,112)),(162,84,(182,112)),(226,74,(248,92)),(346,56,(330,78)),(246,164,(287,190)),(344,222,(300,212))]),2,4,.4),(112,150,124)
def cle():
    im=ciel('crepuscule',(180,60),96); L='#f3d9a2'
    def ch(c): [c.line(s3(bez(*[np.array(p,float) for p in P],np.linspace(0,1,30))),L,7) for P in (((180,60),(180,92),(104,112)),((180,60),(180,92),(256,112)),((256,130),(256,160),(188,184)),((256,130),(256,160),(308,184)))]
    im=put(im,ch,2,5,.36)
    for x,y,w,h,k in ((150,10,60,58,'#fff6e2'),(74,96,60,58,'#e4e0f2'),(226,96,60,58,'#fff6e2'),(158,176,60,62,'#e4e0f2'),(278,176,60,62,'#fff6e2')): im=panneau(im,x,y,w,h,k)
    def ic(c):
        q=tige(c,((180,62),(180,48),(180,36)),3,2.4,T_); feuille(c,(180,54),-30,18,6,'ovale',*G2,veins=0); feuille(c,(180,56),-150,18,6,'ovale',*G2,veins=0); fleur5(c,180,29,15,.40,'#a99cc4','#c9bede',co='#e8e0f4')
        c.fill(rect(92,113,24,24),'#7fae5e'); c.fill(rect(96,117,16,16),'#cfe6b4'); c.circ((256*S,125*S),13*S,'#7fae5e'); c.circ((256*S,125*S),8.6*S,'#cfe6b4')
        etoile6(c,188,206,20,0); fleur5(c,308,206,21,.40,'#e8b52a','#ffd84a',co='#fff2a8')
    im=put(im,ic,2,5,.4)
    im=put(im,lambda c:txt(c,180,33,'?',17,ENC),0,0,0) if 0 else im
    im=put(im,lambda c:[c.line(s3([(104-13*s_,125-13),(104+13*s_,125+13)]),'#c9405e',4) for s_ in (-1,1)],1,3,.3)
    def etl(c): [petale(c,(330,182),a,11,2.6,'#ffcf4a','#fff0b0','lance') for a in range(0,360,45)]
    im=put(im,etl,2,4,.36)
    def livre(c): c.fill(s3([(20,206),(62,200),(62,236),(20,242)]),'#fff6e2'); c.fill(s3([(62,200),(104,206),(104,242),(62,236)]),'#fbe8c8'); c.line(s3([(62,200),(62,236)]),'#c9a070',2); [c.line(s3([(27,213+i*6),(55,209+i*6)]),'#b79ac0',1.6) for i in range(4)]; feuille(c,(84,234),-90,26,8,'ovale',*G2,veins=2)
    im=put(im,livre,3,6,.42)
    return put(im,nums([(136,34,(152,38)),(180,120,(180,92)),(58,112,(76,122)),(344,150,(326,178)),(62,184,(62,200))]),2,4,.4),(180,130,150)
def ovaire():
    im=ciel('hiver',(94,110),100)
    def fl(c,x,inf):
        y=150; rc=('#5fae5a','#8fd07a'); oy=y+22 if inf else y-14
        tige(c,((x,232),(x,200),(x,y+(34 if inf else 6))),7,6.4,T_)
        for s_ in (-1,1):
            feuille(c,(x+s_*8,y),-90+s_*76,40,10,'ovale',*G3,veins=0); feuille(c,(x+s_*8,y-3),-90+s_*42,60,17,'petale','#c85a9a','#e88ac0','#ffd8ec',veins=2)
            tige(c,((x+s_*9,y-3),(x+s_*13,y-30),(x+s_*15,y-52)),2.4,2,'#fff0d0'); ell(c,x+s_*15,y-56,6.4,4.2,'#e8a52a')
        ell(c,x,oy,15,20,rc[0]); ell(c,x,oy,10,14.5,'#dff2c0'); [boule(c,x+dx,oy+dy,3.4,'#ffffff') for dx,dy in ((-3.6,-6),(3.6,-1),(-3.6,4),(3.4,8.6))]
        tige(c,((x,oy-18),(x,oy-34 if not inf else y-20),(x,y-62)),4.6,3.6,rc[0]); ell(c,x,y-64,7.4,4.4,rc[1])
        if inf: [c.line(s3([(x+s_*14,oy-8),(x+s_*9,y-1)]),'#5fae5a',6) for s_ in (-1,1)]
    im=put(im,lambda c:[fl(c,54,0),fl(c,156,1)],3,7,.42)
    def dia(c):
        x,y=286,112; ell(c,x,y,64,64,'#fff6e2')
        def arc(r,a,o,w,k): t=np.radians(np.linspace(a-o,a+o,24)); c.line(s3(np.stack([x+r*np.cos(t),y+r*np.sin(t)],1)),k,w)
        [arc(54,-54+72*i,26,6,'#3f8a50') for i in range(5)]; [arc(42,-90+72*i,28,8,'#d86aa8') for i in range(5)]
        for i in range(10): a=r_(-90+36*i); r=30 if i%2 else 25; [c.circ(((x+r*math.cos(a)+d*3*-math.sin(a))*S,(y+r*math.sin(a)+d*3*math.cos(a))*S),3.4*S,'#e8a52a') for d in (-1,1)]
        c.circ((x*S,y*S),14*S,'#5fae5a'); [ (ell(c,x+7*math.cos(r_(-90+120*i)),y+7*math.sin(r_(-90+120*i)),4.6,4.6,'#dff2c0'),c.circ(((x+7*math.cos(r_(-90+120*i)))*S,(y+7*math.sin(r_(-90+120*i)))*S),1.9*S,'#ffffff')) for i in range(3)]
    im=put(im,dia,4,8,.42); im=put(im,lambda c:txt(c,290,212,'K5 C5 A10 G3',20,ENC),1,2,.0)
    return put(im,nums([(20,190,(42,138)),(196,206,(168,174)),(232,46,(252,72)),(346,60,(322,90)),(346,158,(308,132)),(228,172,(279,118))]),2,4,.4),(150,130,130)
def fruits():
    im=ciel('aube',(180,126),110); C_=[(50,66),(136,66),(222,66),(308,66),(74,186),(170,186),(274,186)]
    for x,y in C_: im=put(im,lambda c,x=x,y=y:c.circ((x*S,y*S),39*S,'#fff8ea'),3,7,.34)
    def f(c):
        x,y=C_[0]; tige(c,((x,y+22),(x,y+6),(x,y-8)),1.8,1.6,'#c9b48a'); feuille(c,(x,y+30),-90,20,5,'goutte','#7a5a3a','#a07a4e','#e0c69a',veins=1); [c.line(s3([(x,y-8),(x+22*math.cos(r_(a)),y-8+20*math.sin(r_(a)))]),'#b9c4d8',1.5) for a in range(-172,0,14)]
        x,y=C_[1]; [feuille(c,(x+s_*4,y-10),90-s_*58,38,11,'spatule','#c79a5a','#e3c084','#fbeccb',veins=3) for s_ in (-1,1)]; [ell(c,x+s_*7,y-8,6.4,5.4,'#8a6238') for s_ in (-1,1)]; tige(c,((x,y-12),(x,y-22),(x+2,y-30)),2.2,2,'#8a6238')
        x,y=C_[2]; a=-38; p=np.array([x-28,y+20.]); feuille(c,p,a,70,12,'petale','#4f9a4a','#7cbc62','#d8f0b8',veins=0); [boule(c,*(p+unit(r_(a))*(16+i*9.6)),4.6,'#b4dc84','#f4fbd8') for i in range(5)]; tige(c,(p,p+[-4,3],p+[-8,2]),3,2,'#4f9a4a')
        x,y=C_[3]; [feuille(c,(x-3+s_*7,y+24),-90+s_*13,56,5,'petale','#a08a4a','#c9b46a','#f0e4b0',veins=0) for s_ in (-1,1)]; c.line(s3([(x-3,y+26),(x-3,y-24)]),'#e8dcae',4.4); [boule(c,x-3+(2.6 if i%2 else -2.6),y+17-i*7,2.7,'#8a4a2a','#ffd8b0') for i in range(6)]
        x,y=C_[4]; ell(c,x,y+2,18,21,'#8a9a6a'); [c.line(s3([(x+d*.5,y-16),(x+d,y+2),(x+d*.5,y+20)]),'#a9b88a',1.8) for d in (-12,-5,5,12)]; c.fill(s3([(x-20,y-18),(x-12,y-26),(x+12,y-26),(x+20,y-18)]),'#6a7a4e'); [c.circ(((x+d)*S,(y-14.5)*S),2.2*S,'#33234f') for d in (-12,-6,0,6,12)]; tige(c,((x,y+22),(x,y+28),(x,y+34)),3.6,3.4,'#8a9a6a')
        x,y=C_[5]; c.circ((x*S,(y+2)*S),27*S,'#c93a34'); c.circ((x*S,(y+2)*S),23*S,'#ef7a5a'); [ (ell(c,x+12*math.cos(r_(a)),y+2+12*math.sin(r_(a)),7.6,7.6,'#f7b27a'),[feuille(c,(x+(12+d)*math.cos(r_(a+e)),y+2+(12+d)*math.sin(r_(a+e))),a,5,1.9,'goutte','#fff0c0','#fff8dc',veins=0) for d,e in ((-4,0),(1,-14),(1,14))]) for a in (-90,30,150)]; [feuille(c,(x,y-24),a,14,3.4,'lance',*G2,veins=0) for a in (-160,-125,-90,-55,-20)]
        x,y=C_[6]; c.circ((x*S,(y+3)*S),26*S,'#3f3a78'); c.circ((x*S,(y+3)*S),22.4*S,'#a9c06a'); feuille(c,(x,y+20),-90,34,12,'ovale','#8a5a34','#b07a48','#e8c79a',veins=0); feuille(c,(x,y+13),-90,20,6.4,'ovale','#fff0d0','#fffaf0',veins=0); tige(c,((x,y-23),(x+3,y-30),(x+9,y-34)),2.6,2.2,'#7a5a3a')
    im=put(im,f,2,5,.42)
    return put(im,nums([(20,30),(106,30),(192,30),(338,30),(40,150),(136,150),(308,150)]),2,4,.4),(196,120,150)
def neige(c,x,y,r,k='#ffffff'): [c.line(s3([(x-r*math.cos(r_(a)),y-r*math.sin(r_(a))),(x+r*math.cos(r_(a)),y+r*math.sin(r_(a)))]),k,2.2) for a in (0,60,120)]; [c.line(s3([(x+r*.62*math.cos(r_(a)),y+r*.62*math.sin(r_(a))),(x+r*.9*math.cos(r_(a+d)),y+r*.9*math.sin(r_(a+d)))]),k,1.6) for a in range(0,360,60) for d in (-22,22)]
def gr(c,x,y,r,a=-40,k=('#8a5a34','#b07a48','#f0d8b0')): feuille(c,(x-r*math.cos(r_(a)),y-r*math.sin(r_(a))),a,r*2,r*.72,'ovale',*k,veins=1)
def dormance():
    im=ciel('nuit',(120,52),44); im=terre(im,96,pas=(0,48,104))
    im=put(im,lambda c:soleilp(c,300,40,16),3,7,.3); im=put(im,lambda c:[neige(c,x,y,r) for x,y,r in ((160,38,10),(192,62,7),(206,28,6),(146,72,6))],1,3,.3)
    def g_(c):
        ell(c,52,128,27,18,'#5a4038'); ell(c,52,128,22,13.6,'#d9b07a'); gr(c,52,128,15,-20); gr(c,176,132,17,-30,('#6a4a7a','#8f6aa0','#e8d4f0')); gr(c,290,110,12,-20,('#a08a3a','#c9b45a','#fbf0b8'))
        rg=R0(4); [gr(c,x,y,rg.uniform(3.4,6.2),rg.uniform(-90,90),k) for (x,y),k in zip([(150+rg.uniform(0,196),168+rg.uniform(0,66)) for _ in range(34)],[(('#8a5a34','#b07a48','#f0d8b0'),('#5a4a3a','#7a6a52','#d8ccb0'),('#a08a3a','#c9b45a','#fbf0b8'),('#6a3a4a','#8f5466','#f0c8d0'))[i%4] for i in range(34)])]
        q=tige(c,((318,100),(320,82),(316,68)),3,2.6,'#8cc06a'); [feuille(c,q[39],-90+s_*58,15,5,'ovale',*G3,veins=0) for s_ in (-1,1)]
    im=put(im,g_,2,5,.42); im=put(im,lambda c:fleche(c,((300,62),(297,78),(293,96)),'#f7d968',5),1,3,.3)
    def bt(c):
        c.fill(s3(chaikin([(34,182),(34,168),(48,168),(48,182),(60,192),(60,240),(22,240),(22,192),(34,182)],2)),'#a9d8d0',.92); c.fill(s3(chaikin([(26,206),(56,206),(56,236),(26,236),(26,206)],1)),'#c9a070'); c.fill(rect(34,162,14,9),'#8a5a34'); [gr(c,x,y,3.6,a) for x,y,a in ((34,214,20),(46,218,-40),(38,227,60),(50,230,10),(31,230,-20))]; c.line(s3([(29,196),(29,228)]),'#ffffff',2.4,.7)
    im=put(im,bt,3,6,.42)
    return put(im,nums([(22,106,(38,122)),(206,112,(186,126)),(262,126,(282,112)),(214,206,(232,196)),(78,204,(60,210))]),2,4,.4),(120,110,140)
def raunkiaer():
    im=ciel('hiver',(180,96),92); im=terre(im,170,pas=(0,40)); im=put(im,lambda c:[neige(c,x,y,r) for x,y,r in ((104,30,6),(178,44,7),(250,26,6),(322,52,7),(214,86,5))],1,3,.25)
    B='#7a5444'; R_='#e0486a'
    def p(c):
        q=tige(c,((42,174),(40,120),(44,72)),11,6,B); Q=[tige(c,(q[j],q[j]+[s_*l*.5,-l*.5],q[j]+[s_*l*.72,-l]),4.4,2,B) for j,s_,l in ((16,-1,44),(22,1,46),(30,-1,34),(34,1,36))]; [boule(c,*t[39],5,R_,'#ffd8e0') for t in (*Q,q)]; racines(c,42,172,52,n=6,w=7,sd=2)
        for a in (-128,-108,-90,-72,-52): t=tige(c,((116,172),(116+18*math.cos(r_(a)),172+18*math.sin(r_(a))),(116+36*math.cos(r_(a)),172+34*math.sin(r_(a)))),3.4,2,'#8a7a5a'); [feuille(c,t[j],a+s_*50,9,2.6,'lance','#7f9a86','#a4b89e','#e6f0dc',veins=0) for j in (14,24,33) for s_ in (-1,1)]; boule(c,*t[39],4,R_,'#ffd8e0')
        racines(c,116,172,40,n=5,w=5,sd=3)
        [feuille(c,(190,170),a,36,8,'spatule',*G2,veins=1) for a in (-172,-156,-24,-8)]; [feuille(c,(190,170),a,24,7,'spatule',*G3,veins=1) for a in (-140,-40)]; boule(c,190,167,5.4,R_,'#ffd8e0'); racines(c,190,172,50,n=6,w=8,sd=5)
        ell(c,262,212,13,16,'#c79a5a'); ell(c,262,214,9,11.5,'#f0d8b0'); boule(c,262,199,5.4,R_,'#ffd8e0'); [c.line(s3([(262+d,226),(262+d*1.8,240)]),'#f4e2c4',1.6) for d in (-6,-2,2,6)]; tige(c,((262,196),(263,184),(262,174)),2,1.4,'#c9b48a')
        [gr(c,x,y,6.4,a) for x,y,a in ((318,190,-30),(336,204,20),(322,220,60))]; [boule(c,x,y,2.6,R_,'#ffd8e0') for x,y in ((321,188),(337,205),(321,219))]
        t=tige(c,((328,172),(330,150),(322,130)),2.4,1.8,'#b09a72'); [feuille(c,t[j],-90+s_*110,14,4,'ovale','#b09a72','#c9b48a','#e8dcb8',veins=0) for j,s_ in ((14,1),(24,-1),(33,1))]
    im=put(im,p,3,6,.42)
    return put(im,nums([(20,60,(40,70)),(116,112,(116,136)),(190,120,(190,160)),(292,196,(268,199)),(346,166,(338,200))]),2,4,.4),(90,120,140)
def strategies():
    im=ciel('ete',(180,130),112); A=((180,34),(44,218),(316,218))
    im=put(im,lambda c:c.fill(s3(A),'#fff4d8'),4,9,.4); im=put(im,lambda c:c.fill(s3([(180,60),(68,206),(292,206)]),'#f3e2b4'),1,3,.2)
    def ortie_(c):
        q=tige(c,((180,112),(180,70),(180,22)),5,3,T_); [feuille(c,q[j],-90+s_*84,l,l*.34,'ovale',*G2,crn=.16,k=9,veins=3) for j,l in ((6,40),(17,36),(27,28),(35,18)) for s_ in (-1,1)]; feuille(c,q[39],-90,12,4.6,'ovale',*G3,veins=0)
    im=put(im,ortie_,3,7,.42)
    def st(c):
        c.fill(s3(chaikin([(10,232),(14,206),(40,198),(74,204),(92,232),(10,232)],2)),'#a89aae'); c.fill(s3(chaikin([(24,226),(30,212),(50,208),(66,216),(70,230),(24,226)],2)),'#c0b4c4')
        for x,y in ((34,198),(50,194),(66,198),(42,190),(58,189)): [feuille(c,(x,y),a,11,3.8,'ovale','#7fae6a','#a8cc84','#e8f4c8',veins=0) for a in (-150,-120,-90,-60,-30)]
        [etoile6(c,x,y,6.4,o,'#ffd84a','#ffe88a') for x,y,o in ((44,178,0),(58,176,20))]
    im=put(im,st,3,6,.42)
    def ru(c):
        for a,l in ((-140,34),(-112,46),(-90,52),(-66,44),(-38,34)): t=tige(c,((316,226),(316+l*.5*math.cos(r_(a)),226+l*.6*math.sin(r_(a))),(316+l*math.cos(r_(a)),226+l*math.sin(r_(a)))),2.6,1.8,T_); [feuille(c,t[j],a+s_*56,11,4.6,'ovale',*G3,veins=0) for j in (12,24) for s_ in (-1,1)]; etoile6(c,*t[39],6,a)
        rg=R0(3); [gr(c,x,y,2.6,rg.uniform(-90,90)) for x,y in ((280,236),(292,241),(342,238),(352,230),(272,228),(330,243))]
    im=put(im,ru,3,6,.42)
    def mid(c): [feuille(c,(180,196),a,22,6.4,'spatule',*G2,veins=1) for a in (-176,-152,-28,-4,-120,-60)]; tige(c,((180,196),(180,180),(181,168)),2.4,2,T_); soleil(c,181,164,13,((15,1,.14,'#f0ecf6','#ffffff'),),(.36,'#e09a22','#ffcf4a'))
    im=put(im,mid,3,6,.42)
    im=put(im,lambda c:[fleche(c,P,k,5) for P,k in ((((116,150),(94,170),(80,186)),'#7a8ab0'),(((244,150),(266,170),(280,186)),'#d87a4a'))],2,4,.34)
    return put(im,nums([(234,50,(206,60)),(22,170,(36,190)),(338,166,(322,184)),(214,150,(190,164))]),2,4,.4),(180,110,140)
def meristeme():
    im=ciel('nuit',(96,96),92); im=terre(im,206,pas=(0,24))
    def pl(c): racines(c,58,206,38,n=5,w=5,sd=3); q=tige(c,((58,208),(60,170),(58,128)),6,4,T_); [feuille(c,q[j],-90+s_*58,l,l*.34,'ovale',*G2,veins=3) for j,s_,l in ((8,-1,36),(16,1,36),(24,-1,30),(31,1,26))]; feuille(c,q[39],-90,14,5,'ovale',*G3,veins=0)
    im=put(im,pl,3,6,.42)
    def dome(c):
        c.fill(rect(80,0,140,140),'#d8ecc4'); c.fill(s3(chaikin([(106,140),(108,92),(122,74),(138,66),(154,74),(168,92),(170,140)],2)),'#9fcf84'); c.fill(s3(chaikin([(120,82),(127,68),(138,62),(149,68),(156,82),(138,88),(120,82)],2)),'#f2a03c')
        for i in range(9): t=i/8*math.pi; c.circ(((138+15*math.cos(t))*S,(84-16*math.sin(t))*S),2.8*S,'#fff0c8',.9)
        [c.circ((x*S,y*S),2.8*S,'#fff0c8',.9) for x,y in ((131,77),(138,72),(145,77),(138,81))]
        feuille(c,(118,92),-112,28,8,'ovale',*G3,veins=0); feuille(c,(160,96),-62,40,10,'ovale',*G2,veins=1); feuille(c,(108,122),-118,58,13,'ovale',*G2,veins=1); feuille(c,(114,113),-76,11,5,'goutte','#d86a86','#f09aae','#ffe0e6',veins=0)
    im=fenetre(im,138,80,52,'#d8ecc4',dome)
    def ros(c):
        x,y=276,82
        for i in range(12,0,-1): a=r_(-90+137.5*i); l=17+i*3.3; k=G2 if i%2 else G3; feuille(c,(x+3*math.cos(a),y+3*math.sin(a)),math.degrees(a),l,l*.30,'ovale',*k,veins=1)
        c.circ((x*S,y*S),6*S,'#f2a03c')
    im=put(im,ros,3,7,.42)
    def an(c): t=np.radians(np.linspace(-90+137.5,-90+275,40)); c.line(s3(np.stack([276+27*np.cos(t),82+27*np.sin(t)],1)),'#ffe08a',3.4); [c.line(s3([(276,82),(276+30*math.cos(t[k]),82+30*math.sin(t[k]))]),'#ffe08a',2.4) for k in (0,-1)]
    im=put(im,an,1,3,.3)
    def bout(c):
        c.fill(rect(160,150,120,100),'#6f4656'); c.fill(s3(chaikin([(196,140),(196,190),(202,214),(216,226),(230,214),(236,190),(236,140)],2)),'#f4e2c4'); c.fill(s3(chaikin([(202,206),(208,196),(216,193),(224,196),(230,206),(222,214),(210,214),(202,206)],2)),'#f2a03c'); [c.circ((x*S,y*S),2.6*S,'#fff0c8',.9) for x,y in ((210,204),(216,200),(222,204),(216,208))]
        P=[(198,200),(202,216),(216,229),(230,216),(234,200)]; c.line(s3(chaikin(P,2)),'#b07a48',6); [c.line(s3([(196+40*(s_>0),y),(196+40*(s_>0)+s_*15,y+3)]),'#f4e2c4',1.8) for y in (160,167,174) for s_ in (-1,1)]
    im=fenetre(im,216,196,44,'#6f4656',bout)
    return put(im,nums([(98,26,(136,68)),(188,30,(174,66)),(84,132,(113,106)),(340,128,(262,106)),(276,196,(222,204)),(276,232,(228,219))]),2,4,.4),(138,84,120)
def seve():
    im=ciel('aube',(110,80),92); im=terre(im,184,pas=(0,34))
    im=put(im,lambda c:soleilp(c,30,30,15),3,7,.3)
    def pl(c):
        q=tige(c,((108,186),(110,110),(106,26)),9,4.4,T_); [feuille(c,q[j],-90+s_*62,l,l*.36,'ovale',*G2,veins=4) for j,s_,l in ((17,-1,72),(7,1,46))]; [feuille(c,q[j],-90+s_*50,l,l*.34,'ovale','#8cc06a','#b4dc84','#eef8c8',veins=1) for j,s_,l in ((35,-1,22),(37,1,20))]
        t=tige(c,(q[29],q[29]+[18,-12],q[29]+[34,2]),2.6,2,T_); c.circ((t[39][0]*S,(t[39][1]+11)*S),13*S,'#d8433c'); c.circ(((t[39][0]-4)*S,(t[39][1]+7)*S),3*S,'#ffd8c8',.8); [feuille(c,t[39],a,8,2.4,'lance',*G2,veins=0) for a in (20,90,160)]
        feuille(c,(108,182),90,60,17,'ovale','#d8743a','#ee9a56','#ffd8a8',veins=0); [c.line(s3([(108-9+i*2,200+i*8),(108+4-i,201+i*8)]),'#b85a2a',1.5) for i in range(4)]
    im=put(im,pl,3,7,.42)
    im=put(im,lambda c:[fleche(c,P,'#ffd45a',5) for P in (((70,112),(94,124),(109,152)),((110,162),(110,180),(108,206)),((134,136),(120,122),(111,84)),((112,68),(128,48),(142,54)))],1,3,.34)
    def tube(c):
        c.fill(rect(200,20,160,230),'#e8f0c8')
        for x,w,k in ((232,44,'#fbeeb8'),(282,22,'#b8dca0')): c.fill(rect(x,20,w,230),k); [c.line(s3([(x+e,20),(x+e,250)]),'#8fae72',4) for e in (0,w)]
        for y in (92,166): c.line(s3([(234,y),(274,y)]),'#8a9a4e',6); [c.circ((x*S,y*S),2.8*S,'#fbeeb8') for x in (241,248,255,262,268)]
        [c.line(s3([(284,y),(302,y)]),'#8fae72',3) for y in (92,166)]; [ell(c,293,y,5.4,7,'#7a6ab0') for y in (128,)]; rg=R0(5); [c.fill(s3([(x+4.6*math.cos(k*math.pi/3),y+4.6*math.sin(k*math.pi/3)) for k in range(6)]),'#f2b43c') for x,y in ((244,72),(260,80),(252,112),(264,124),(243,134),(256,148),(248,182),(262,190))]; [c.line(s3([(274,y),(284,y)]),'#fbeeb8',3) for y in (112,120,136,144)]
    im=fenetre(im,268,130,72,'#e8f0c8',tube)
    def puc(c): ell(c,190,54,11,8,'#7a9a3a'); ell(c,200,50,6,5,'#8fae4a'); [c.line(s3([(186+i*7,60),(183+i*8,70)]),'#5a7a2a',1.8) for i in range(3)]; c.line(s3([(203,54),(222,74),(236,86)]),'#5a3a2a',2.2); [c.line(s3([(182-1*i,49+i*3),(175-i,44+i*3)]),'#5a7a2a',1.6) for i in range(2)]; goutte(c,174,62,3.4,'#f2c45a')
    im=put(im,puc,3,5,.42)
    return put(im,nums([(24,82,(54,104)),(158,34,(143,79)),(66,214,(100,214)),(338,70,(262,92)),(338,180,(294,130)),(176,84,(190,62))]),2,4,.4),(110,110,140)
RECETTES=planches4.RECETTES; RECETTES.clear(); RECETTES.update({'feuilles':feuilles,'cle':cle,'ovaire':ovaire,'fruits':fruits,'dormance':dormance,'raunkiaer':raunkiaer,'strategies':strategies,'meristeme':meristeme,'seve':seve})
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p: print(p.map(rendre_p,sys.argv[1:] or list(RECETTES),chunksize=1))
