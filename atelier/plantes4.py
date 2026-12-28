"""Troisieme lot : tres communes, du printemps a l'automne (seconde partie)."""
from plantes3 import *
def pois(c,x,y,r,a=-90,et=('#b0559f','#d489c8'),ai=('#74307e','#954a9f'),ne=None):
    p=np.array([x,y],float); u=unit(r_(a))
    for s_ in (-1,1): petale(c,p-u*r*.12,a+s_*25,r,r*.47,*et,'petale')
    if ne: [c.line(s3([p+u*r*.12,p+u*r*.12+unit(r_(a+d))*r*.62]),ne,1.5,.7) for d in (-26,-9,9,26)]
    for s_ in (-1,1): petale(c,p,a+180+s_*28,r*.70,r*.26,*ai,'ovale')
    petale(c,p,a+180,r*.52,r*.15,mix(ai[1],'#ffffff',.6),mix(ai[1],'#ffffff',.85),'ovale')
def pompon(c,x,y,r,cols,tomb=None):
    if tomb: [petale(c,(x+math.cos(r_(a))*r*.45,y+r*.28),a,r*.86,r*.13,*tomb,'goutte') for a in (158,136,112,90,68,44,22)]
    for k,(n,l) in enumerate(((26,1),(24,.88),(20,.73),(15,.57),(10,.40),(6,.22))):
        for i in range(n): a=360*i/n+k*11; e=unit(r_(a)); q=r*max(0,l-.42); petale(c,(x+e[0]*q,y+e[1]*q),a,r*.44,r*.085,cols[k%2],cols[k%2+1],'spatule')
def vrille(c,p,a,L,s_=1,col='#8fb56e',w=2.2):
    P=[np.array(p,float)]; an=r_(a)
    for i in range(70): an+=s_*.012*(1+i*.13); P.append(P[-1]+unit(an)*L/46*(1-.55*i/70))
    c.line(s3(P),col,w)
def porcelle():
    b=(180,514); F=((98,236,29),(170,172,33),(238,220,30),(284,292,24))
    def l1(c):
        for n,a in enumerate((-176,-157,-138,-118,-62,-42,-23,-4)):
            l=112-(n%2)*12; v=(.22 if a<-90 else -.22)*abs(a+90)/90; feuille(c,b,a,l,22,'pissenlit',*(G5 if n%2 else G3),k=3,veins=2,cv=v,vl=.5); [c.line(s3([rep(b,a,l,v,u,s_*w),rep(b,a,l,v,u+3,s_*(w+5))]),'#e4f4c8',1.2,.8) for u in range(20,96,9) for s_,w in ((-1,9),(1,9))]
    def l2(c):
        q=tige(c,(b,(150,420),(168,190)),4.4,4,'#7f9f66'); m=q[20]; tige(c,(m,(m+[98,250])/2+[-4,18],(98,250)),3.6,3.4,'#7f9f66'); q2=tige(c,(b,(214,420),(238,236)),4.4,4,'#7f9f66'); m2=q2[18]; tige(c,(m2,(m2+[284,304])/2+[6,14],(284,304)),3.6,3.4,'#7f9f66')
        for Q in (q,q2): [feuille(c,Q[j],di(Q,j)+s_*20,10,2.4,'lance','#4f8a5a','#74ac72','#74ac72',veins=0) for j in (12,24,30,35) for s_ in (-1,1)]
        for x,y,r in F: feuille(c,(x,y+r*1.0),-90,r*.9,r*.40,'ovale','#4f8a5a','#74ac72','#d8ecb0',veins=0)
    return 'colline','ete',[l1,l2,lambda c:[soleil(c,x,y,r,JAUNE) for x,y,r in F]]
def scariole():
    b=(180,518); K=('#3a8478','#5aa695','#eaf6e2'); D=[]
    def l1(c):
        q=tige(c,(b,(176,340),(182,150)),9,3.6,'#c4d4b0')
        for n,j in enumerate(range(3,27,3)):
            s_=1 if n%2 else -1; p=q[j]; l=104-j*2; a=-90+s_*(58-j*.7); feuille(c,p,a,l,l*.32,'laiteron',*K,veins=0,cv=-s_*.35,lw=2); [c.line(s3([rep(p,a,l,-s_*.35,u,0),rep(p,a,l,-s_*.35,u-2,s_*5)]),'#fffbe0',1.5) for u in range(14,int(l*.8),9)]
        for n,j in enumerate(range(26,40,2)):
            s_=1 if n%2 else -1; p=q[j]; L=(40-j)*4.2+20; e=p+unit(r_(-90+s_*42))*L; t=tige(c,(p,(p+e)/2+[s_*7,8],e),2.6,1.8,'#c4d4b0'); D.append((e,n)); f=t[20]; g=f+np.array([-s_*12,-22]); tige(c,(f,(f+g)/2,g),2,1.6,'#c4d4b0'); D.append((g,n+1))
        D.append((q[39],0))
    def l2(c):
        for p,n in D:
            x,y=p; feuille(c,(x,y+4),-90,17,4.4,'ovale','#4f8f7a','#79b29a','#d8f0d0',veins=0)
            if n%4==3: [c.line(s3([(x,y-10),(x+13*math.cos(r_(a)),y-10+13*math.sin(r_(a)))]),'#ffffff',1.3,.95) for a in range(-172,0,14)]
            else: soleil(c,x,y-13,11,((14,1,.13,'#efd24a','#fbe98a'),(9,.62,.13,'#f6de62','#fff4b0')))
    return 'ville','aube',[l1,l2]
def lotier():
    b=(180,516); F=((92,256,1),(180,186,0),(266,248,1),(132,346,0)); T_=((60,372),(118,298),(212,268),(300,350),(230,350),(78,452),(284,452),(180,430),(130,436),(236,430)); J=(('#efa92a','#ffd04c'),('#e07a24','#f2a03c'))
    def l1(c): [tige(c,(b,(180+(x-180)*.45,(y+516)/2+30),(x,y)),3.2,2.4,'#7f9f5e') for x,y in T_]; [tige(c,(b,(180+(x-180)*.4,430),(x,y+6)),3.4,2.8,'#7f9f5e') for x,y,_ in F]; tige(c,(b,(250,430),(248,366)),3.2,2.6,'#7f9f5e')
    def l2(c): [(folioles(c,(x,y),-90+(x-180)*.16,28,13,3,62,'petale',G2,veins=1),folioles(c,(x,y+4),90,19,9,2,92,'goutte',G2,veins=0)) for x,y in T_]
    def l3(c):
        for x,y,o in F:
            for a in (-172,-8,-134,-46,-90): u=unit(r_(a)); pois(c,x+u[0]*17,y+u[1]*15,19,a,*J)
        for a in (-150,-112,-68,-30): feuille(c,(248,366),a,44,3.6,'lance','#7a4a3a','#a86a4c','#d8a070',veins=0)
        c.circ((248*S,366*S),4.5*S,'#5f8f4e')
    return 'colline','braise',[l1,l2,l3]
def luzerne():
    b=(180,516); T_=((74,300),(120,226),(236,218),(288,300),(66,400),(296,400),(118,352),(242,352),(98,470),(262,470),(180,420)); F=((104,262,21),(180,184,27),(262,254,23),(180,320,19))
    def l1(c): [tige(c,(b,(180+(x-180)*.5,(y+516)/2+26),(x,y)),3,2.2,'#a05a62' if n%2 else '#7f9f5e') for n,(x,y) in enumerate(T_)]; [tige(c,(b,(180+(x-180)*.4,420),(x,y)),3.4,2.6,'#7f9f5e') for x,y,_ in F]
    def l2(c): [folioles(c,(x,y),-90+(x-180)*.18,33,19,3,96,'petale',G2,crn=.05,k=9,veins=3) for x,y in T_]
    def l3(c):
        for x,y,r in F:
            bille(c,x,y,r,'#8a9a4a','#e6ecae',24,.36); t=np.linspace(0,6*math.pi,160); q=r*.92*(1-t/(6.6*math.pi)); c.line(s3(np.stack([x+q*np.cos(t),y+q*np.sin(t)*.92],1)),'#55672e',2.6)
        for x,y in ((140,190),(222,176),(74,232),(294,222)): [pois(c,x+dx,y+dy,10,a,('#eeb52a','#ffd95c'),('#e0982a','#f6c044')) for dx,dy,a in ((-7,4,-130),(7,4,-50),(0,-5,-90))]; tige(c,((180+(x-180)*.6,y+40),(x,y+24),(x,y+8)),2,1.8,'#7f9f5e')
    return 'ville','crepuscule',[l1,l2,l3]
def oxalis():
    b=(180,516); K=('#6e3450','#8f4c66','#e6a8b4'); K2=('#4a6a4a','#6a8c5c','#d0e8b0'); T_=((80,376,0),(140,330,1),(218,330,0),(280,376,1),(64,456,1),(296,456,0),(124,424,0),(236,424,1),(180,392,0),(104,494,0),(256,494,1),(180,470,1)); F=((110,246,25),(190,182,29),(262,240,26))
    def l1(c): [tige(c,(b,(180+(x-180)*.5,(y+516)/2+22),(x,y)),2.8,2.2,'#a85a68') for x,y,_ in T_]; [tige(c,(b,(180+(x-180)*.4,420),(x,y)),3,2.4,'#a85a68') for x,y,_ in F]
    def l2(c): [folioles(c,(x,y),-90+(x-180)*.10,31,17,3,120,cols=K if k==0 else K2,coeur=True) for x,y,k in T_]
    def l3(c):
        for x,y,a in ((146,262,-100),(228,256,-78),(68,300,-96),(300,296,-84)): tige(c,((180+(x-180)*.6,y+52),(x,y+26),(x,y)),2.4,2,'#a85a68'); feuille(c,(x,y+3),a,40,4.8,'lance','#6f8f4a','#9fb862','#e6f0b0',veins=0); [c.line(s3([(x,y),(x+dx,y-9)]),'#a85a68',1.6) for dx in (-5,5)]
        [fleur5(c,x,y,r,.40,'#f0b826','#ffdd58',co='#dfe07a',cr=.17,nerv='#e09a1e') for x,y,r in F]
    return 'ville','crepuscule',[l1,l2,l3]
def vignev():
    K=(('#a8283a','#cf4348','#f6b08a'),('#c2532e','#e07a3c','#ffd08a'),('#4f7a4a','#74a05c','#e0e8a0')); T_=((180,186,62,-90,0),(92,248,56,-104,1),(270,256,56,-76,0),(134,338,52,-96,0),(232,350,52,-84,1),(70,420,48,-110,2),(292,430,48,-70,2),(180,440,50,-90,1))
    def l1(c):
        q=tige(c,((60,520),(120,420),(214,300),(186,190)),8,4,'#6a3a3a'); q2=tige(c,((300,520),(280,430),(250,380),(270,262)),7,4,'#6a3a3a'); q3=tige(c,(q[10],(100,350),(92,254)),5,3.4,'#6a3a3a')
        for x,y,l,a,k in T_: Q=min((q,q2,q3),key=lambda Q:np.hypot(*(Q-[x,y+40]).T).min()); j=int(np.argmin(np.hypot(*(Q-[x,y+44]).T))); tige(c,(Q[j],(Q[j]+[x,y])/2+[6,4],(x,y)),3.6,3,'#c04a50')
        for p,a,s_ in ((q[24],-30,1),(q2[24],-150,-1),(q3[24],-170,-1)): vrille(c,p,a,40,s_,'#c86a5a')
    def l2(c): [folioles(c,(x,y),a,l,l*.27,5,47,'goutte',K[k],.72,crn=.14,k=8,veins=4) for x,y,l,a,k in T_]
    def l3(c):
        for x,y in ((222,300),(110,296),(236,470)):
            for dx,dy in ((-15,10),(-5,20),(8,14),(18,4),(2,3)): c.line(s3([(x,y-14),(x+dx*.5,y+dy*.3),(x+dx,y+dy)]),'#d8505e',2.2); boule(c,x+dx,y+dy,7,'#27305e','#a9b8ea')
    return 'mur','braise',[l1,l2,l3]
def raisin():
    b=(180,520); K=('#3f7a4e','#5e9c62','#f0a0b8'); M='#c23a66'
    def l1(c):
        tige(c,(b,(178,430),(180,300)),14,9,M); q=tige(c,((180,310),(176,240),(196,150)),8,4,M); [tige(c,((180,y),(180+s_*46,y-34),(180+s_*88,y-50)),7,4.6,M) for y,s_ in ((330,-1),(318,1))]
        for x,y,a,l,v in ((178,470,-168,126,.2),(182,458,-12,126,-.2),(180,400,-158,112,.1),(180,392,-22,112,-.1),(96,282,-122,84,.1),(266,270,-58,84,-.1),(186,206,-138,82,.1),(192,190,-34,84,-.1)): feuille(c,rep((x,y),a,l,0,14,0),a,l,l*.26,'lance',*K,veins=5,cv=v,pet=(x,y),pc=M)
    def l2(c): [grappe(c,p,a,L,n,r,cv,('#2b1438','#cfa8e6'),M,v) for p,a,L,n,r,cv,v in (((112,284),130,150,20,12.5,-.5,3),((250,272),50,158,21,13,.5,3),((182,300),96,138,18,11.5,.1,2))]
    def l3(c):
        q=tige(c,((196,154),(200,132),(190,104)),4,2,M)
        for i in range(16): p=q[int(2+i*2.3)]; s_=1 if i%2 else -1; e=p+np.array([s_*(15-i*.5),-3]); c.line(s3([p,e]),M,1.5); fleur5(c,e[0],e[1],6.4-i*.16,.5,'#f0d0de','#ffffff',co='#8fbf6a',cr=.42)
    return 'ville','braise',[l1,l2,l3]
def polycarpon():
    b=(180,516); D=[]; E=((52,372),(84,290),(126,222),(180,180),(234,222),(276,290),(308,372))
    def l1(c):
        for x,y in E:
            q=tige(c,(b,(180+(x-180)*.35,440),(x,y)),3.6,2.2,'#8fa85e')
            for j in (14,22,30): 
                p=q[j]; a=di(q,j); [feuille(c,p,a+d,30-j*.35,9.4-j*.1,'spatule',*(G3 if abs(d)<90 else G2),veins=1) for d in (-118,118,-52,52)]
                for s_ in (-1,1): e=p+unit(r_(a+s_*36))*34; tige(c,(p,(p+e)/2+[0,-3],e),2,1.6,'#8fa85e'); D.append((e,.8))
            D.append((q[39],1.1))
    def l2(c):
        for (x,y),k in D:
            for dx,dy in ((0,-7),(-8,1),(8,1),(-4,-14),(5,-14)): fleur5(c,x+dx*k,y+dy*k,6.2*k,.36,'#7fae62','#b9d492',kind='ovale',co='#ffffff',cr=.34)
    return 'ville','hiver',[l1,l2]
def moineau(c,x,y,k=1,s_=1):
    f=lambda P:s3([(x+s_*u*k,y+v*k) for u,v in P]); c.fill(f(chaikin([(-30,-2),(-10,-18),(12,-20),(22,-8),(14,8),(-6,12),(-30,2)],3)),'#b98a68'); c.fill(f(chaikin([(-24,-2),(-4,-6),(14,-2),(6,10),(-10,11)],3)),'#e6cfb4'); c.circ(((x+s_*16*k)*S,(y-18*k)*S),10*k*S,'#8a5a44'); c.circ(((x+s_*19*k)*S,(y-15*k)*S),6*k*S,'#efe0cc'); c.fill(f([(25,-20),(34,-17),(25,-14)]),'#3a2a34'); c.circ(((x+s_*19*k)*S,(y-20*k)*S),1.7*k*S,'#1c1420'); c.fill(f(chaikin([(-26,-6),(-6,-17),(8,-13),(-2,-1),(-22,2)],3)),'#7a4a3a'); c.fill(f([(-28,-3),(-50,-9),(-48,1),(-28,4)]),'#7a4a3a'); [c.line(f([(u,10),(u+1,21)]),'#a86a5a',2.2) for u in (-2,7)]
def renouee():
    b=(180,508); D=[]; E=((40,420),(64,318),(116,224),(180,176),(240,232),(296,322),(322,424))
    def l1(c):
        for x,y in E:
            q=tige(c,(b,(180+(x-180)*.55,(y+508)/2+34),(x,y)),4,2,'#a8705e')
            for n,j in enumerate(range(6,40,4)): s_=1 if n%2 else -1; p=q[min(j,39)]; a=di(q,j); feuille(c,p,a+s_*42,40-j*.45,8.6-j*.08,'ovale',*(G1 if n%2 else G2),veins=2); D.append((p,a,s_))
    def l2(c):
        for p,a,s_ in D: c.circ((p[0]*S,p[1]*S),2.8*S,'#f4ecdc'); o=unit(r_(a-s_*56)); [fleur5(c,p[0]+o[0]*d+unit(r_(a))[0]*g,p[1]+o[1]*d+unit(r_(a))[1]*g,5.6,.46,'#e58aa8','#fff0f4',co='#8fbf6a',cr=.30) for d,g in ((8,-2),(9,7))]
    return 'ville','aube',[l1,l2,lambda c:moineau(c,282,486,.95,-1)]
def pourpier():
    b=(180,516); E=((58,372,1),(112,262,0),(180,188,1),(250,254,0),(304,368,1)); K=('#3f8f5e','#6fb87c','#e0f6c0'); D=[]
    def l1(c):
        for x,y,f in E:
            q=tige(c,(b,(180+(x-180)*.45,440),(x,y)),9,6,'#c0606a'); D.append((q[39],di(q,38),f))
            for j in (9,17,25): p=q[j]; a=di(q,j); [feuille(c,p,a+s_*62,44-j*.4,15-j*.1,'spatule',*K,veins=0) for s_ in (-1,1)]
            for j,s_ in ((13,-1),(21,1)): p=q[j]; e=p+unit(r_(di(q,j)+s_*48))*46; tige(c,(p,(p+e)/2,e),5.4,4.4,'#c0606a'); [feuille(c,e,di(q,j)+s_*48+d,24,9,'spatule',*K,veins=0) for d in (-100,100,-50,50,0)]
    def l2(c):
        for p,a,f in D: [feuille(c,p,a+d,l,r,'spatule',*K,veins=0) for d,l,r in ((-126,36,14),(126,36,14),(-78,42,16),(78,42,16),(-30,44,16),(30,44,16))]
    def l3(c):
        for p,a,f in D:
            if f:
                for i in range(5): [petale(c,p,a+72*i+d,25,9.4,'#f2bd2c','#ffe062','petale') for d in (-13,13)]
                [boule(c,p[0]+5*math.cos(i*.7),p[1]+5*math.sin(i*.7),1.7,'#fff3b0') for i in range(9)]
            else: [feuille(c,p,a+d,17,6.4,'goutte','#5fa35e','#a5cf7c','#f4f2a0',veins=0) for d in (-24,24)]
    return 'ville','ete',[l1,l2,l3]
def potamot():
    N=((108,428,178),(118,442,3),(250,427,177),(252,441,3)); F=((112,238),(188,196),(262,250)); K=('#3a8a62','#5fae78','#d8f2b8')
    def l1(c):
        for x,y,a in N: tige(c,((180+(x-180)*.3,526),(180+(x-180)*.8,480),(x,y)),2.8,2.2,'#a89a6a')
        for x,y in F: q=tige(c,((180+(x-180)*.4,526),(180+(x-180)*.9,430),(x,y+60)),4.4,4,'#a89a6a')
        for x,y,a,l in ((150,520,-128,92),(204,520,-58,96),(180,524,-92,86),(118,520,-116,70),(240,520,-64,72)): feuille(c,(x,y),a,l,7,'lance','#2f6f66','#46897a','#a8d8c0',veins=0,cv=.3 if a<-90 else -.3)
    def l2(c):
        for x,y in F:
            feuille(c,(x,y+64),-90,70,9,'ovale','#6a7a4a','#8a9a5c','#8a9a5c',veins=0)
            for i in range(11):
                w=8.5*math.sin(math.pi*(i+1.1)/13)**.4; [boule(c,x+d*w*.62,y+56-i*5.6+(2.6 if e%2 else 0),4,('#a9b46a','#8f7a52','#c4cc86')[(i+e)%3],'#f4f2c8') for e,d in enumerate((-1.6,-.6,.6,1.6))]
    def l3(c): [feuille(c,(x+math.cos(r_(a))*8,y),a,82,19,'ovale',*K,veins=0,cv=.10 if a>90 else -.10) for x,y,a in N]
    return 'canal','ete',[l1,onde(474,5,'#5f97ae','#cfe6ea',.4),l2,l3]
def potentille():
    b=(180,514); T_=((78,410),(282,410),(128,362),(234,362),(62,482),(298,482),(180,420),(124,474),(238,474)); F=((104,246,32),(188,182,37),(262,256,32),(146,316,22))
    def l1(c): tige(c,(b,(80,512),(34,500)),3,2.2,'#c0605e'); tige(c,(b,(280,512),(326,500)),3,2.2,'#c0605e'); [tige(c,(b,(180+(x-180)*.5,(y+514)/2+20),(x,y)),2.8,2.2,'#a8605e') for x,y in T_]; [tige(c,(b,(180+(x-180)*.4,420),(x,y)),3,2.4,'#a8605e') for x,y,_ in F]
    def l2(c): [folioles(c,(x,y),-90+(x-180)*.12,36,12.5,5,58,'petale',G1 if n%2 else G2,.86,crn=.16,k=7,veins=2) for n,(x,y) in enumerate(T_)]
    def l3(c):
        for x,y,r in F:
            [feuille(c,(x,y),-54+72*i,r*.82,r*.15,'goutte','#4f9460','#74b87a','#74b87a',veins=0) for i in range(5)]
            for i in range(5): a=-90+72*i; e=unit(r_(a)); feuille(c,(x+e[0]*r*.96,y+e[1]*r*.96),a+180,r*.92,r*.45,'coeur','#f2bd2c','#ffe062','#f2bd2c',veins=0)
            c.circ((x*S,y*S),r*.17*S,'#dfe07a'); [boule(c,x+r*.24*math.cos(i*.42),y+r*.24*math.sin(i*.42),r*.05,'#fff0a0') for i in range(15)]
    return 'ville','crepuscule',[l1,l2,l3]
def bulbeuse():
    b=(180,508); F=((106,238,34),(190,178,40),(266,250,33),(150,322,24)); K=('#2c7a5c','#459a74','#c8f0b4')
    def l1(c): feuille(c,(180,526),-90,40,24,'goutte','#c9b48a','#e8d6ae','#fff4d6',veins=0); [folioles(c,(x,y),a,l,l*.42,3,70,'lobe3',K,.9,veins=2) for x,y,a,l in ((84,424,-140,46),(276,424,-40,46),(132,392,-110,42),(230,392,-70,42),(96,488,-172,44),(264,488,-8,44),(180,430,-90,44))]
    def l0(c): [tige(c,(b,(180+(x-180)*.5,(y+508)/2+18),(x,y)),3.4,2.6,'#7fa866') for x,y in ((84,424),(276,424),(132,392),(230,392),(96,488),(264,488),(180,430))]; [tige(c,(b,(180+(x-180)*.4,410),(x,y)),4,3,'#8fb56e') for x,y,_ in F]
    def l2(c):
        for x,y,r in F:
            [feuille(c,(x,y+r*.30),a,r*1.02,r*.17,'goutte','#b9c65a','#dbe486','#dbe486',veins=0) for a in (58,82,98,122)]; fleur5(c,x,y,r,.60,'#f2b81e','#ffdb48',co='#e8b020',cr=.20); [c.line(s3([(x+r*.42*math.cos(r_(-90+72*i+16)),y+r*.42*math.sin(r_(-90+72*i+16))),(x+r*.80*math.cos(r_(-90+72*i+12)),y+r*.80*math.sin(r_(-90+72*i+12)))]),'#fff6c8',3,.8) for i in range(5)]
            [boule(c,x+r*q*math.cos(i*2.4),y+r*q*math.sin(i*2.4),r*.05,'#fff0a0') for i in range(22) for q in (.12+.17*(i%3)/2,)]
    return 'colline','nuit',[l0,l1,l2]
def pimprenelle():
    b=(180,514); F=((102,240,23),(182,176,29),(258,232,25),(300,312,18)); K=('#3a8264','#5aa680','#d4f2cc')
    def l1(c): [pinnee(c,b,a,l,6,18,*K,kind='ovale',cv=v,ratio=.78,tk=1.1,crn=.22,k=4) for a,l,v in ((-174,140,.4),(-154,156,.28),(-132,158,.14),(-108,140,.05),(-6,140,-.4),(-26,156,-.28),(-48,158,-.14),(-72,140,-.05))]
    def l2(c): [tige(c,(b,(180+(x-180)*.35,410),(x,y+8)),4,3,'#b0605e') for x,y,_ in F]
    def l3(c):
        for x,y,r in F:
            for i in range(60)[::-1]: q=r*math.sqrt((i+.5)/60); t=i*2.4; px,py=x+q*math.cos(t),y+q*math.sin(t)*1.06; boule(c,px,py,r*.15,('#7fae6a','#a5c47a','#b07a6a')[i%3],'#f4f6d0')
            for a in range(-168,0,14): e=np.array([x,y])+unit(r_(a))*r*.92; [c.line(s3([e,e+unit(r_(a+d))*r*.36]),'#d23a5e' if d else '#e86a84',1.9) for d in (-22,0,22)]
            for a in range(24,170,20): e=np.array([x,y])+unit(r_(a))*r*.9; g=e+np.array([0,r*.42]); c.line(s3([e,g]),'#f4ecd0',1.3); boule(c,*g,r*.06,'#f0c84a')
    return 'colline','aube',[l1,l2,l3]
def saxifrage():
    b=(180,516); E=((92,262),(138,206),(186,164),(238,212),(278,270)); R='#b8444e'; K=('#a03a48','#c85a5a','#f6b0a0'); K2=('#5a7a48','#82a05c','#e0ecb0')
    def l1(c): [feuille(c,b,a,l,24,'trident',*(K if n%2 else K2),veins=1) for n,(a,l) in enumerate(((-174,82),(-152,90),(-130,88),(-108,78),(-72,78),(-50,88),(-28,90),(-6,82)))]
    def l2(c):
        q=tige(c,(b,(180,440),(182,330)),7,5,R)
        for x,y in E: t=tige(c,(pt(q,39-abs(x-186)*.12),((x+182)/2,(y+330)/2+18),(x,y)),3.8,2.8,R); [c.circ(((p[0]+s_*5)*S,p[1]*S),1.3*S,'#ffd8d0') for p in t[3:38:3] for s_ in (-1,1)]
        [c.circ(((p[0]+s_*6.4)*S,p[1]*S),1.4*S,'#ffd8d0') for p in q[2:38:3] for s_ in (-1,1)]
        for x,y,a,l in ((180,440,-140,44),(180,424,-40,44),(181,372,-134,38),(182,360,-46,38)): feuille(c,(x,y),a,l,16,'trident',*K,veins=0)
    def l3(c):
        for x,y in E: feuille(c,(x,y+9),-90,20,9,'goutte',*K,veins=0); fleur5(c,x,y-14,21,.42,'#ece8f8','#ffffff',co='#dfe49a',cr=.24,nerv='#cfc6e6'); [boule(c,x+7.5*math.cos(i*.785),y-14+7.5*math.sin(i*.785),1.5,'#f0c84a') for i in range(8)]
    return 'mur','crepuscule',[l1,l2,l3]
def seneconcap():
    b=(180,518); F=((70,300,20),(108,232,22),(158,182,24),(212,170,25),(262,226,23),(298,302,20),(136,288,19),(188,244,21),(236,296,19),(178,330,17))
    def l1(c):
        for n,(x,y,r) in enumerate(F):
            q=tige(c,(b,(180+(x-180)*.55,(y+518)/2+10),(x,y)),4.2,2.8,'#8f7a52' if n%2 else '#7f9f5e')
            for j in range(5,35,3): s_=1 if (j//3)%2 else -1; feuille(c,q[j],di(q,j)+s_*46,46-j*.5,3,'epee',*(G3 if j%2 else G2),veins=0)
    def l2(c): [soleil(c,x,y,r,((13,1,.15,'#f0b422','#ffd84c'),),(.34,'#d98a1e','#ffcf4a'),'spatule') for x,y,r in F]
    return 'ville','braise',[l1,l2]
def morelle():
    b=(180,520); K=('#2f6f5a','#47907a','#c0e8c4')
    def l1(c):
        q=tige(c,(b,(176,400),(182,230)),9,5,'#6a7a5a'); [tige(c,(pt(q,j),pt(q,j)+np.array([s_*40,-26]),pt(q,j)+np.array([s_*88,-46])),5.4,3.6,'#6a7a5a') for j,s_ in ((14,-1),(18,1))]
        for x,y,a,l,v in ((180,482,-164,104,.2),(180,476,-16,104,-.2),(130,382,-126,86,.1),(232,366,-54,86,-.1),(178,400,-170,88,.1),(181,392,-10,88,-.1),(92,356,-152,68,.1),(270,340,-28,68,-.1),(181,270,-132,84,.1),(182,262,-48,84,-.1),(182,236,-90,74,0)): feuille(c,rep((x,y),a,l,0,12,0),a,l,l*.36,'goutte',*K,crn=.10,k=4,veins=4,cv=v,pet=(x,y),pc='#6a7a5a')
    def l2(c):
        for x,y,s_ in ((108,300,-1),(262,290,1),(150,440,-1)):
            tige(c,((x-s_*30,y-34),(x-s_*8,y-30),(x,y-16)),3,2.4,'#8fae6a')
            for i,(dx,dy) in enumerate(((-17,8),(-7,18),(6,16),(17,6),(0,2))): c.line(s3([(x,y-16),(x+dx,y+dy-8)]),'#8fae6a',2); boule(c,x+dx,y+dy,8.6,'#241a38' if i!=3 else '#7fa352','#b8a8e0' if i!=3 else '#eaf4c0')
        for x,y,s_ in ((112,212,-1),(246,204,1),(236,420,1)):
            for dx,dy in ((-19,6),(3,-8),(20,12)):
                c.line(s3([(x-s_*4,y-24),(x+dx,y+dy)]),'#8fae6a',1.8); fleur5(c,x+dx,y+dy,13.5,.27,'#e9e6f4','#ffffff',kind='lance',co='#f2c22e',cr=.24,o=-90+dx); feuille(c,(x+dx,y+dy-2),90,9,2.8,'ovale','#e8a81e','#ffd84c','#ffd84c',veins=0)
    return 'ville','nuit',[l1,l2]
def trefle(blanc):
    b=(180,516); K=G2 if not blanc else G3; F=((98,250,31),(186,186,42),(268,244,33)) if not blanc else ((94,238,31),(182,176,36),(268,232,32),(140,316,24))
    T_=((70,372,0),(290,372,0),(132,346,0),(234,346,0),(84,450,0),(276,450,0),(180,392,0),(134,474,0),(232,474,0)); d4=6 if blanc else -1
    def l1(c): [tige(c,(b,(180+(x-180)*.5,(y+516)/2+20),(x,y)),2.8,2.2,'#7fa866') for x,y,_ in T_]; [tige(c,(b,(180+(x-180)*.4,410),(x,y)),4,3.2,'#8fb56e') for x,y,_ in F]
    def l2(c):
        for n,(x,y,_) in enumerate(T_): folioles(c,(x,y),-90+(x-180)*.14 if n!=d4 else -45,38 if not blanc else 33,20 if not blanc else 21,4 if n==d4 else 3,90 if n==d4 else 112,'ovale' if not blanc else 'petale',K,veins=2,chev='#e8f6d8')
        if not blanc: [folioles(c,(x,y+r*.92),-90+s_*98,40,17,1,0,'ovale',K,veins=2,chev='#e8f6d8') for x,y,r in F for s_ in (-1,1)]
    def l3(c): [pompon(c,x,y,r,('#b0488a','#d678b0','#f4bedb')) if not blanc else pompon(c,x,y,r,('#ddd8ea','#f6f2fa','#ffffff'),('#c98a78','#e6b8a4')) for x,y,r in F]
    return 'colline','crepuscule' if not blanc else 'ete',[l1,l2,l3]
def urosperme():
    b=(180,514); F=((112,238,45),(236,186,52)); K=(('#d98a5a','#f0c08a'),)
    def l1(c):
        for n,a in enumerate((-176,-157,-138,-118,-62,-42,-23,-4)):
            l=118-(n%2)*14; v=(.22 if a<-90 else -.22)*abs(a+90)/90; feuille(c,b,a,l,27,'pissenlit',*(G5 if n%2 else G1),k=4,veins=2,cv=v,vl=.5); [c.line(s3([rep(b,a,l,v,u,s_*8),rep(b,a,l,v,u+3,s_*14)]),'#e4f4d8',1.2,.8) for u in range(20,96,9) for s_ in (-1,1)]
    def l2(c):
        for x,y,r in F:
            q=tige(c,(b,(180+(x-180)*.35,400),(x,y+r*.6)),6.4,5,'#8fa87a'); [c.line(s3([p,p+[s_*6,1]]),'#eef6dc',1.1,.8) for p in q[4:38:2] for s_ in (-1,1)]
        q=tige(c,(b,(262,430),(292,352)),4.6,4,'#8fa87a'); feuille(c,(292,362),-90,44,15,'goutte','#4f8a6a','#78ae88','#dcecc0',veins=2); [petale(c,(292,326),a,17,4,'#e2a878','#f8eeb0') for a in (-108,-90,-72)]
    def l3(c):
        for x,y,r in F:
            soleil(c,x,y,r,((20,1.02,.10,'#d88a6a','#e8b08a'),(20,.98,.10,'#efe08a','#fbf3b8'),(16,.74,.10,'#f4e79a','#fff8cc'),(11,.48,.095,'#f8eeaa','#fffbe0')))
            for i in range(15): e=unit(i*.42); q=r*(.10+.13*(i%2)); c.line(s3([(x+e[0]*q,y+e[1]*q),(x+e[0]*(q+r*.12),y+e[1]*(q+r*.12))]),'#3a2438',3.4)
    return 'colline','hiver',[l1,l2,l3]
def vesceh():
    b=(180,518); D=[]
    def l1(c):
        for x,y in ((70,250),(128,186),(206,150),(280,206),(312,320)):
            q=tige(c,(b,(180+(x-180)*.5,420),(x,y)),3.2,2,'#8fae6a')
            for n,j in enumerate(range(9,40,8)): s_=1 if (n+int(x))%2 else -1; p=q[j]; a=di(q,j)+s_*58; l=62-j*.5; pinnee(c,p,a,l,6,15,*(G2 if n%2 else G1),kind='ovale',ratio=.18,tk=.4,cv=s_*.2); e=p+unit(r_(a+s_*5))*l; vrille(c,e,a,22,s_); vrille(c,e,a-s_*30,17,-s_); D.append((pt(q,j+4),di(q,j)-s_*46))
    def l2(c):
        for n,(p,a) in enumerate(D):
            e=p+unit(r_(a))*27; c.line(s3([p,e]),'#8fae6a',1.8)
            if n%4==2: [feuille(c,e,a+d,20,6,'ovale','#7a8a4a','#a5b468','#e8eec0',veins=0) for d in (-24,24)]
            else: [pois(c,e[0]+dx,e[1]+dy,8.4,a+d,('#b9c0ec','#e6e9fc'),('#8a94d8','#b4bcf0')) for dx,dy,d in ((0,-6,0),(-7,2,-50),(7,2,50))]
    return 'colline','aube',[l1,l2]
def vescec():
    b=(180,518); D=[]; X=[]; F=((112,262,25,-110),(204,196,29,-78),(262,318,24,-60),(98,392,20,-120))
    def l1(c):
        for x,y in ((84,210),(214,138),(292,266)):
            q=tige(c,(b,(180+(x-180)*.4,410),(x,y)),4.4,2.8,'#7fa85e'); X.append(q)
            for n,j in enumerate(range(6,40,7)): s_=1 if n%2 else -1; p=q[j]; a=di(q,j)+s_*62; l=78-j*.6; pinnee(c,p,a,l,5,21,*(G3 if n%2 else G2),kind='petale',ratio=.34,tk=.3,cv=s_*.15); e=p+unit(r_(a+s_*4))*l; vrille(c,e,a,30,s_); vrille(c,e,a-s_*34,22,-s_)
    def l2(c):
        for x,y,r,a in F: e=np.array([x,y])-unit(r_(a))*r*.2; c.line(s3([e,e-unit(r_(a))*r*.9]),'#7fa85e',3); pois(c,x,y,r,a,('#a8408e','#d678bc'),('#7c1f5e','#a83a80'),'#7c1f5e')
        for i,j,a in ((0,24,-34),(1,30,-24),(2,22,-150)): x,y=X[i][j]; feuille(c,(x,y),a,54,6,'lance','#6f8f4a','#9fb862','#e6f0b0',veins=0); [c.circ(((x+math.cos(r_(a))*u)*S,(y+math.sin(r_(a))*u)*S),3*S,'#c4d68a',.8) for u in (14,23,32,40)]
    return 'ville','crepuscule',[l1,l2]
RECETTES.clear(); RECETTES.update({'hypochaeris-radicata':porcelle,'lactuca-serriola':scariole,'lotus-corniculatus':lotier,'medicago-polymorpha':luzerne,'oxalis-corniculata':oxalis,'parthenocissus-quinquefolia':vignev,'phytolacca-americana':raisin,'polycarpon-tetraphyllum':polycarpon,'polygonum-aviculare':renouee,'portulaca-oleracea':pourpier,'potamogeton-nodosus':potamot,'potentilla-reptans':potentille,'ranunculus-bulbosus':bulbeuse,'sanguisorba-minor':pimprenelle,'saxifraga-tridactylites':saxifrage,'senecio-inaequidens':seneconcap,'solanum-nigrum':morelle,'trifolium-pratense':lambda:trefle(False),'trifolium-repens':lambda:trefle(True),'urospermum-dalechampii':urosperme,'vicia-hirsuta':vesceh,'vicia-sativa':vescec})
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p: print(p.map(rendre,sys.argv[1:] or list(RECETTES)))
