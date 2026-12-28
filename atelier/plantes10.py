"""Neuvieme lot : communes, suite (162 a 201)."""
from plantes9 import *
import plantes9
B0=(180,522)
KA=(('#3f8a5a','#5fa872','#d4f2c0'),('#357c50','#52966a','#c8ecb8')); KB=(('#5a9a6e','#84ba8a','#ecf8d8'),('#4c8a62','#74aa7c','#def2cc')); KC=(('#4a8f78','#74b498','#e0f4e4'),('#3f8069','#629f85','#d0ecd8')); KD=(('#7a9a78','#a4be9a','#f0f6e0'),('#8aa886','#b4caa6','#f6fae8'))
def ell_(c,x,y,rx,ry,col): t=np.linspace(0,6.283,50); c.fill(s3(np.stack([x+rx*np.cos(t),y+ry*np.sin(t)],1)),col)
def pieds(c,F,b=B0,col='#8fb072',w=4.6,k=.45,e=0,fin=.65):
    Q=[]
    for f in F: x,y=f[0],f[1]; Q.append(tige(c,(b,(b[0]+(x-b[0])*k,(y+b[1])/2),(x,y+e)),w,w*fin,col))
    return Q
def paires(c,q,js,L,R,kind='ovale',K=KA,ec=62,dl=.06,cv=.12,pas=2,**k):
    for n,j in enumerate(js):
        for s_ in (-1,1): feuille(c,q[j],di(q,j)+s_*(ec-n*pas),L*(1-dl*n),R*(1-dl*n),kind,*K[(n+(s_>0))%2],cv=s_*cv,**k)
def alt(c,q,js,L,R,kind='lance',K=KA,ec=52,dl=.05,cv=.12,s0=1,**k):
    for n,j in enumerate(js): s_=s0*(1 if n%2 else -1); feuille(c,q[j],di(q,j)+s_*ec,L*(1-dl*n),R*(1-dl*n),kind,*K[n%2],cv=s_*cv,**k)
def fendue(c,x,y,r,ca='#e6e8f6',cb='#ffffff',o=0,ec=13,w=.2,co='#dfe6a8',et='#e8c84a',n=5,sep=None):
    if sep: [petale(c,(x,y),o-54+72*i,r*sep,r*.16,'#5a9a62','#86bc80','lance') for i in range(n)]
    for i in range(n): [petale(c,np.array([x,y])+unit(r_(o-90+360/n*i))*r*.10,o-90+360/n*i+d,r*.94,r*w,ca,cb,'petale') for d in (-ec,ec)]
    c.circ((x*S,y*S),r*.13*S,co); [c.circ(((x+r*.32*math.cos(t))*S,(y+r*.32*math.sin(t))*S),max(1.1,r*.045)*S,et) for t in np.linspace(.3,5.9,8)]
def trefle(c,p,a,L,R,K,pet=None,coeur=False,tache=None,pc='#8fb072',ec=100,kind='petale',**k):
    if pet is not None: tige(c,(pet,((pet[0]+p[0])/2,(pet[1]+p[1])/2+6),p),3,2.2,pc)
    folioles(c,p,a,L,R,3,ec,kind,K,coeur=coeur,**k)
    if tache: [feuille(c,rep(p,a+d,L,0,L*.36,0),a+d,L*.40,R*.42,'goutte',tache,tache,tache,veins=0) for d in (-ec,0,ec)]
def holostee():
    F=((180,150,38),(92,206,33),(268,198,33),(134,290,27),(232,286,27)); K=(('#3f8a66','#62ad80','#e0f6d0'),('#357a58','#509a6e','#d0f0c4')); Q=[]
    def l1(c):
        [feuille(c,(x,522),a,l,5,'lance',*K[n%2],veins=0,cv=v) for n,(x,a,l,v) in enumerate(((40,-100,90,.1),(70,-80,110,-.1),(300,-98,104,.1),(324,-78,86,-.1),(120,-104,80,.1),(248,-76,84,-.1)))]
        Q.extend(pieds(c,F,w=4.2,e=8,col='#7fb07a')); paires(c,Q[0],(6,14,22,30),92,7.4,'lance',K,58,.12,.18,2,veins=0); [paires(c,Q[i],(20,30) if i<3 else (22,),58,5.6,'lance',K,56,.1,.18,2,veins=0) for i in (1,2,3,4)]
    return 'canal','hiver',[l1,lambda c:[fendue(c,x,y,r,o=n*17,ec=12,w=.22,sep=.62) for n,(x,y,r) in enumerate(F)]]
def ceraiste():
    F=((180,166,1.15),(92,226,.95),(268,218,.95),(50,320,.75),(312,314,.75)); K=(('#7aa45a','#a4c878','#f2f8d0'),('#6a944e','#92b86a','#e6f0c0')); Q=[]
    def l1(c): Q.extend(pieds(c,F,w=5,col='#a8c07a',e=14)); [poils(c,q,20,8,'#f6fbe0') for q in Q]; paires(c,Q[0],(4,12,20,28),62,20,'ovale',K,64,.12,.1,2,veins=2); [paires(c,Q[i],(18,28),44,14,'ovale',K,60,.14,.1,2,veins=1) for i in (1,2,3,4)]
    def l2(c):
        for x,y,k in F:
            for n,(dx,dy) in enumerate(((0,-24),(-25,-12),(25,-12),(-15,8),(15,8),(0,-4),(-34,8),(34,8))): X,Y=x+dx*k,y+dy*k; [petale(c,(X,Y),-90+72*i+n*20,15*k,3.6*k,'#7aa45a','#b0d082','lance') for i in range(5)]; fendue(c,X,Y,12.5*k,o=36+n*20,ec=11,w=.20,co='#e6e8a0')
    return 'ville','aube',[l1,l2]
def silenef():
    F=((180,128),(96,196),(266,188),(48,300),(314,294)); K=(('#5a9a5e','#86be7e','#ecf8d0'),('#4c8a52','#74ae70','#def0c0')); Q=[]
    def l1(c): Q.extend(pieds(c,F,w=4.4,col='#a0a872')); [poils(c,q,24,8,'#f4fae0') for q in Q]; paires(c,Q[0],(3,10,17),84,15,'spatule',K,60,.16,.12,2,veins=1); [paires(c,Q[i],(14,),44,8,'spatule',K,56,.1,.1,2,veins=0) for i in (1,2,3,4)]
    def l2(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((20,25,30,35,39) if i<3 else (25,32,39)):
                s_=1 if (i%2==0) else -1; s_=s_ if n%2 else -s_; p=q[j]; k=(1.12 if i==0 else .95)*(1-.05*n); a=di(q,j)+s_*48; e=p+unit(r_(a))*21*k; feuille(c,p,a,24*k,7*k,'ovale','#7a9a5a','#a8c07a','#f4ecd0',veins=0); [c.line(s3([p+unit(r_(a+d))*4*k,p+unit(r_(a+d*.7))*20*k]),'#7a3a4a',1.2) for d in (-14,0,14)]; fleur5(c,e[0],e[1],12*k,.38,'#eab4cc','#ffe8f2',co='#d87aa0',cr=.2,o=a)
    return 'colline','crepuscule',[l1,l2]
def oeillet():
    F=((180,142,1.2),(98,196,1),(262,190,1),(140,268,.86),(226,262,.86),(54,290,.8),(308,284,.8)); K=(('#6a9a78','#94bc98','#eef8e0'),('#5a8a68','#82ac88','#def0d0')); Q=[]
    def l1(c): Q.extend(pieds(c,F,w=3.6,col='#8fae8a',e=16)); [paires(c,q,(6,14,22,30),46,4,'lance',K,34,.12,.1,2,veins=0) for q in Q]
    def l2(c):
        for n,(x,y,k) in enumerate(F):
            fleur5(c,x+(4 if n%2 else -4),y-26*k,14*k,.40,'#d8629c','#f8b4d4',co='#fff0f6',cr=.16,o=-90+n*15); feuille(c,(x,y+20*k),-90,44*k,14*k,'ovale','#a8784a','#cca06a','#f4dcb0',veins=0)
            [feuille(c,(x+d*3*k,y+20*k),-90+d*13,l*k,9*k,'ovale',ca,cb,'#fbe8c4',veins=2) for d,l,ca,cb in ((-1,38,'#b88a54','#dcb47c'),(1,38,'#b88a54','#dcb47c'),(0,28,'#c89a62','#eccb94'))]
    return 'colline','ete',[l1,l2]
def sabline():
    K=(('#5a9a6a','#8cc08a','#eef8d4'),('#4a8a5a','#76ae78','#e0f0c4')); Q=[]; F=((180,170,20),(108,206,17),(250,200,18),(54,270,16),(306,264,16),(150,262,16),(216,258,16),(92,330,14),(270,326,14))
    def l1(c):
        b=(180,440); Q.extend(pieds(c,F,b,w=3.2,col='#a88a72',k=.6)); [paires(c,q,(8,14,20,26,32,37),17,7.4,'ovale',K,64,.04,.05,0,veins=1) for q in Q]
        for x,d in ((60,-70),(110,-30),(250,34),(300,72),(180,6)): q=tige(c,((180,440),(180+(x-180)*.6,470),(x,506-abs(d)*.3)),3,2,'#a88a72'); paires(c,q,(10,18,26,34),16,7,'ovale',K,64,.04,.05,0,veins=1)
    def l2(c):
        for n,(x,y,r) in enumerate(F): [petale(c,(x,y),-90+72*i+n*20,r,r*.24,'#5f9a5a','#a4cc84','lance') for i in range(5)]; fleur5(c,x,y,r*.74,.34,'#e8eaf6','#ffffff',-54+n*20,co='#e4ecb0',cr=.2); [c.circ(((x+r*.36*math.cos(t))*S,(y+r*.36*math.sin(t))*S),1.2*S,'#c9a83a') for t in np.linspace(0,5.6,8)]
    return 'mur','aube',[l1,l2]
def sagine():
    Q=[]; F=((180,150),(120,180),(242,176),(74,226),(292,222),(150,236),(214,232),(44,300),(318,296),(106,290),(256,286),(180,300)); K=(('#4a9a5a','#74c07a','#dcf8c0'),('#3f8a50','#62ae6a','#ccf0b4'))
    def l0(c): [feuille(c,(180+d*.5,500),-90+a,l,3,'lance',*K[n%2],veins=0,cv=a*.004) for n,(d,a,l) in enumerate((x*14,x*12,120-abs(x)*7) for x in range(-7,8))]
    def l1(c): Q.extend(pieds(c,F,(180,506),w=2.4,col='#9ab06a',k=.7)); [paires(c,q,(8,16,24,31),32,2.4,'lance',K,34,.08,.1,0,veins=0) for q in Q]
    def l2(c):
        for n,(x,y) in enumerate(F): r=17 if y<240 else 14; [petale(c,(x,y),45+90*i+n*14,r,r*.34,'#4a9a5a','#8ccf86','ovale') for i in range(4)]; boule(c,x,y,r*.36,'#d8c870','#fff8d0'); [c.circ(((x+r*.46*math.cos(t))*S,(y+r*.46*math.sin(t))*S),1.3*S,'#fff4c0') for t in (0.1,1.67,3.24,4.8)]
    return 'ville','hiver',[l0,l1,l2]
def ger(ronde_,F,K,fl,tig='#b06a6a',scene='ville',amb='aube',becs=(),n=7,creux=.16):
    L=((70,430,30,-150),(290,430,30,-30),(112,372,30,-130),(248,372,30,-50),(180,420,34,-90),(50,340,25,-150),(310,336,25,-30),(120,486,28,170),(240,486,28,10)); Q=[]
    def l1(c): Q.extend(pieds(c,F,w=4,col=tig,k=.5)); [poils(c,q,20,6,'#f8f0e0') for q in Q]
    def l2(c): [ronde_(c,x,y,r,a,K[i%2]) for i,(x,y,r,a) in enumerate(L)]
    def l3(c):
        for x,y,a,l in becs: tige(c,((x,y+34),(x+4,y+16),(x,y)),2.4,1.8,tig); bec(c,x,y,a,l,'#6a9a5a','#94bc78')
        [fl(c,x,y,r,i) for i,(x,y,r) in enumerate(F)]
    return scene,amb,[l1,l2,l3]
def georond():
    def f(c,x,y,r,i): [petale(c,(x,y),-54+72*k+i*14,r*.80,r*.13,'#7aa06a','#a8c88c','lance') for k in range(5)]; fleur5(c,x,y,r,.34,'#e08aac','#fbc4d8',-90+i*14,'spatule','#fff4c8',.18)
    R=lambda c,x,y,r,a,K: ronde(c,x,y,r,a,K,(180+(x-180)*.35,516 if y>400 else 470),7,.10,'#b08a7a')
    return ger(R,((180,160,25),(98,212,22),(264,206,22),(142,258,20),(224,252,20),(60,280,18),(304,276,18)),(('#5a9a5e','#86bc7c','#ecf6cc'),('#4c8a52','#74aa6c','#dcecbc')),f,becs=((116,176,-104,44),(246,170,-78,44)))
def geodec():
    def f(c,x,y,r,i): fleur5(c,x,y,r,.44,'#c43a78','#ee7aac',-90+i*14,'petale','#ffe8c0',.2); [c.line(s3([(x+r*.25*math.cos(t),y+r*.25*math.sin(t)),(x+r*.8*math.cos(t),y+r*.8*math.sin(t))]),'#8a1f50',1.1,.6) for t in np.radians([-90+i*14+72*k for k in range(5)])]
    def R(c,x,y,r,a,K):
        p=np.array([x,y]); tige(c,((180+(x-180)*.35,510 if y>400 else 460),((180+x)/2,(y+500)/2),(x,y)),3,2,'#b07a6a')
        for d in (-150,-96,-48,0,48,96,150): e=p+unit(r_(a+d))*r*.45; c.line(s3([p,e]),K[1],3); [feuille(c,e if z else p,a+d+z,r*(.72 if z else 1.18),r*.10,'spatule',*K,veins=0) for z in (-28,28,0)]
    return ger(R,((180,164,21),(110,204,19),(256,198,19),(150,246,17),(214,242,17),(64,270,17),(300,266,17)),(('#3f8a5a','#62ae74','#d8f4c4'),('#357c50','#52966a','#c8ecb4')),f,'#a8606a','colline','crepuscule',((86,176,-112,54),(276,168,-68,54),(202,196,-84,46)))
def geomou():
    def f(c,x,y,r,i): [feuille(c,np.array([x,y])+unit(r_(-90+72*k+i*14))*r,90+72*k+i*14,r*.96,r*.40,'coeur','#b87ac8','#e6b8ee','#9a5aae',veins=2) for k in range(5)]; c.circ((x*S,y*S),r*.2*S,'#fdf0ff'); [c.circ(((x+r*.24*math.cos(t))*S,(y+r*.24*math.sin(t))*S),1.4*S,'#6a5ac0') for t in np.linspace(0,5.6,8)]
    R=lambda c,x,y,r,a,K: ([c.line(s3([(x+r*.9*math.cos(t),y+r*.9*math.sin(t)),(x+r*1.14*math.cos(t),y+r*1.14*math.sin(t))]),'#f0f8e0',1.1,.9) for t in np.linspace(0,6.2,34)],ronde(c,x,y,r,a,K,(180+(x-180)*.35,516 if y>400 else 470),7,.24,'#a8b08a'))
    return ger(R,((180,166,26),(100,214,23),(262,208,23),(144,262,20),(222,256,20),(56,286,19),(306,282,19)),(('#7aa06a','#a8c690','#f8fce4'),('#6a9060','#98b680','#eef4d4')),f,'#a8a07a','mur','hiver',((226,174,-76,38),(122,182,-102,38)))
def tredor():
    F=((180,166,30),(96,222,25),(266,214,26),(146,286,21),(226,282,22),(56,318,19),(308,312,19)); K=(('#5a9a4a','#84be68','#ecf8c4'),('#4c8a40','#70aa58','#dcf0b0')); Q=[]
    def tete(c,x,y,r):
        for ro in range(6): t=ro/5; w=r*math.sqrt(max(0,1-(t*1.7-.8)**2)); yy=y+r*.85-t*r*1.65; m=max(3,int(w/r*7)); [feuille(c,(x-w*.92+1.84*w*i/(m-1),yy),90+(i/(m-1)-.5)*-70,r*.46,r*.17,'petale',*(('#e8b92e','#ffdf5a') if ro>1 else ('#c9983a','#ecc868')),'#fff4b0',veins=1) for i in range(m)]
    def l1(c):
        Q.extend(pieds(c,F,w=3.8,col='#a89a5a',k=.5)); Q[0:0]
        for i,js in enumerate(((6,14,22),(14,24),(14,24),(18,),(18,),(20,),(20,))):
            for n,j in enumerate(js): s_=1 if (i+n)%2 else -1; p=Q[i][j]; trefle(c,p+unit(r_(-90+s_*62))*22,-90+s_*50,25,10,K[n%2],p,ec=74,kind='spatule')
        [trefle(c,(x,y),a,26,10,K[n%2],(180,518),ec=76,kind='spatule') for n,(x,y,a) in enumerate(((94,470,-140),(266,470,-40),(134,492,-120),(226,492,-60)))]
    return 'colline','ete',[l1,lambda c:[tete(c,*f) for f in F]]
def minette():
    F=((180,150),(98,196),(264,190),(56,276),(306,270)); K=(('#4a9460','#74b880','#e2f6cc'),('#3f8454','#62a470','#d2ecbc')); Q=[]
    def l1(c):
        Q.extend(pieds(c,F,w=3.6,col='#8fae6a',k=.55))
        for i,js in enumerate(((7,15,23,31),(14,24,33),(14,24,33),(20,31),(20,31))):
            for n,j in enumerate(js): s_=1 if (i+n)%2 else -1; p=Q[i][j]; e=p+unit(r_(-90+s_*64))*26; trefle(c,e,-90+s_*56,24,10.4,K[n%2],p,ec=84); [c.line(s3([rep(e,-90+s_*56+d,24,0,24,0),rep(e,-90+s_*56+d,24,0,28,0)]),'#e2f6cc',1.6) for d in (-84,0,84)]
        [trefle(c,(x,y),a,27,12,K[n%2],(180,518),ec=84) for n,(x,y,a) in enumerate(((84,460,-150),(276,460,-30),(130,494,-130),(230,494,-50)))]
    def l2(c):
        for i,q in enumerate(Q):
            x,y=q[39]; k=1.1 if i==0 else .92
            ell_(c,x,y-12*k,10*k,18*k,'#dba528')
            for m in range(26): t=m*2.4; z=m/26; r=13*k*math.sqrt(1-(1-2*z)**2); X=x+r*math.cos(t); Y=y-30*k+z*36*k; petale(c,(X,Y),90-60*math.cos(t),8*k,2.8*k,'#e8b52a','#ffdf58','petale')
            j=30 if i<3 else 27; p=q[j]; s_=-1 if i%2==0 else 1; e=p+np.array([s_*30*k,-10]); tige(c,(p,(p+e)/2+[0,6],e),2.4,2,'#8fae6a')
            for m in range(11): t=m*2.4; r=10*k*math.sqrt(m/11); X,Y=e[0]+r*math.cos(t),e[1]-6+r*1.3*math.sin(t); c.circ((X*S,Y*S),4.6*k*S,'#2a2230'); c.line(s3([(X+2.8*k*math.cos(u),Y+2.8*k*math.sin(u)) for u in np.linspace(0,4.2,10)]),'#7a6a7c',1.1)
    return 'ville','ete',[l1,l2]
def luzarabe():
    K=(('#3f8f52','#66b46e','#dcf6be'),('#357f46','#54a05c','#ccecac')); L=((180,300,38,-90),(104,320,34,-120),(256,316,34,-60),(60,392,33,-150),(300,388,33,-30),(134,396,35,-110),(226,392,35,-70),(180,452,36,-90),(94,466,32,-150),(266,466,32,-30))
    F=((180,168),(100,208),(262,202)); Q=[]
    def l1(c): Q.extend(pieds(c,F,w=3.6,col='#b08a72',k=.6)); [trefle(c,(x,y),a,r,r*.62,K[n%2],(180+(x-180)*.4,516),coeur=True,tache='#5a2a3e',ec=98) for n,(x,y,r,a) in enumerate(L)]
    def l2(c):
        for i,(x,y) in enumerate(F):
            k=1.2 if i==0 else 1; [pois(c,x+dx*k,y+dy*k,13*k,a,('#e8b02a','#ffd650'),('#f0c440','#ffe480')) for dx,dy,a in ((-14,-2,-124),(14,-2,-56),(0,-8,-90))]
        for x,y,r in ((142,238,17),(220,232,17),(62,262,15),(302,256,15)):
            tige(c,((180+(x-180)*.6,360),(180+(x-180)*.8,300),(x,y)),2.6,2,'#b08a72'); [c.line(s3([(x+r*math.cos(t),y+r*math.sin(t)),(x+r*1.4*math.cos(t+.2),y+r*1.4*math.sin(t+.2))]),'#7a9a4a',1.7) for t in np.linspace(0,6.1,18)]; c.circ((x*S,y*S),r*S,'#7a9a4a'); c.line(s3([(x+r*.9*(1-u/14)*math.cos(u),y+r*.9*(1-u/14)*math.sin(u)) for u in np.linspace(0,13,60)]),'#d8e8a0',1.7)
    return 'colline','aube',[l1,l2]
def luzcult():
    F=((180,160,1.2),(100,204,1),(262,198,1),(50,280,.84),(312,274,.84)); K=(('#4a9470','#72b88e','#e0f6d4'),('#3f8462','#60a47c','#d0ecc4')); Q=[]
    def l1(c):
        Q.extend(pieds(c,F,w=5,col='#7fae74',k=.55))
        for i,js in enumerate(((4,11,18,25,32),(12,20,28,35),(12,20,28,35),(18,28),(18,28))):
            for n,j in enumerate(js): s_=1 if (i+n)%2 else -1; p=Q[i][j]; trefle(c,p+unit(r_(-90+s_*60))*18,-90+s_*52,31-n,7.4,K[n%2],p,ec=46,kind='spatule')
    def l2(c):
        for i,(x,y,k) in enumerate(F):
            for m in range(17)[::-1]: t=m*2.4; z=m/17; r=(20-9*z)*k; X=x+r*.75*math.cos(t); Y=y+12*k-z*52*k; pois(c,X,Y,11.5*k*(1-.25*z),-90+58*math.cos(t),(('#7a4fb8','#a886e0'),('#6a5ac8','#9a90ea'),('#8a4aa8','#bc7cd4'))[m%3],('#4a2f86','#6a4aa8'))
    return 'colline','crepuscule',[l1,l2]
def gesse():
    b=(180,522); K=(('#4a9468','#74ba86','#e2f8cc'),('#3f845a','#60a474','#d2eebc')); Q=[]; G=((182,168,1.12),(92,238,.95),(276,230,.95))
    def l1(c):
        for P in ((b,(150,400),(196,280),(182,176)),(b,(80,430),(90,330),(92,246)),(b,(280,430),(266,330),(276,238))): q=bez3(*[np.array(p,float) for p in P],np.linspace(0,1,40)); c.fill(s3(taper(q,4.4,2.8)),'#7fae74'); Q.append(q)
        for i,js in enumerate(((5,12,19,26,33),(10,18,26,34),(10,18,26,34))):
            for n,j in enumerate(js):
                s_=1 if (i+n)%2 else -1; p=Q[i][j]; a=di(Q[i],j)+s_*58; e=p+unit(r_(a))*12; c.line(s3([p,e]),'#7fae74',2.4); [feuille(c,e,a+d,46-n*2,8,'lance',*K[(n+(d>0))%2],veins=3) for d in (-26,26)]; vrille(c,e,a,40,s_,'#9ac47e',2); [feuille(c,p,a+180-s_*40+d,14,4,'fleche',*K[1],veins=0) for d in (0,)]
    def l2(c):
        for (x,y,k) in G: [pois(c,x+dx*k,y+dy*k,18*k,a,('#eeb42a','#ffd95a'),('#f6c840','#ffe88a'),'#c98a1a') for dx,dy,a in ((-24,10,-140),(24,10,-40),(-20,-12,-122),(20,-12,-58),(0,-24,-90),(0,2,-90))]
    return 'canal','ete',[l1,l2]
def psoralier():
    F=((180,150,33),(84,208,27),(276,200,28),(130,292,23),(238,286,23)); K=(('#3f7a5e','#5fa07c','#d4eed0'),('#356c52','#508c6a','#c4e4c0')); Q=[]
    def l1(c):
        Q.extend(pieds(c,F,w=4.4,col='#8a7a72',k=.5,e=20))
        for i,js in enumerate(((4,12,20),(10,20),(10,20),(18,),(18,))):
            for n,j in enumerate(js): s_=1 if (i+n)%2 else -1; p=Q[i][j]; trefle(c,p+unit(r_(-90+s_*62))*30,-90+s_*50,46-n*3,8.6,K[n%2],p,ec=40,kind='lance',pc='#8a7a72')
        [trefle(c,(x,y),a,44,9,K[n%2],(180,518),ec=42,kind='lance',pc='#8a7a72') for n,(x,y,a) in enumerate(((78,452,-140),(282,452,-40)))]
    def l2(c):
        for x,y,r in F:
            [petale(c,(x,y+r*.4),a,r*.9,r*.16,'#4a5a4a','#7a8a6e','goutte') for a in (160,130,100,80,50,20)]
            for m in range(24): q=r*.86*math.sqrt((m+.5)/24); t=m*2.4; X,Y=x+q*math.cos(t),y+q*.86*math.sin(t); a=math.degrees(math.atan2(Y-y-r*.7,X-x)); pois(c,X,Y,r*.40,a,('#8a72c4','#beaaea'),('#5a3f96','#7a5cb8'))
    return 'colline','braise',[l1,l2]
def cardaire():
    F=((180,176,62),(94,250,42),(268,242,44)); K=(('#7a9e88','#a4c0a6','#f0f8e6'),('#6a8e78','#94b096','#e4f0d8')); Q=[]
    def l1(c): Q.extend(pieds(c,F,w=6.4,col='#9ab48a',k=.35,e=34)); [feuille(c,Q[0][j],-90+s_*(56-n),92-n*8,24-n*2,'oreille',*K[n%2],veins=3,crn=.05,k=8,cv=s_*.1) for n,(j,s_) in enumerate(((3,-1),(6,1),(11,-1),(14,1),(20,-1),(23,1)))]; [feuille(c,Q[i][j],-90+s_*54,48,12,'oreille',*K[0],veins=2) for i,j,s_ in ((1,22,-1),(1,28,1),(2,22,1),(2,28,-1))]
    def l2(c):
        for x,y,R in F:
            N=int(R*.72); E=sorted([(x+R*math.sqrt((m+.5)/N)*math.cos(m*2.4),y+R*.46*math.sqrt((m+.5)/N)*math.sin(m*2.4)) for m in range(N)],key=lambda e:e[1]); [c.line(s3([(x,y+R*.7),((x+X)/2,Y+R*.32),(X,Y)]),'#9ab48a',1.8) for X,Y in E]; [croix(c,X,Y,9.6,'#e6e8f6','#ffffff','#dfe08a',n*23) for n,(X,Y) in enumerate(E)]
    return 'ville','hiver',[l1,l2]
def aile(c,q,j0,j1,w,ca='#6a9a72',ep='#f6ecb0',pas=3):
    for j in range(j0,j1,pas):
        for s_ in (-1,1): e=unit(r_(di(q,j)+s_*62)); feuille(c,q[j],di(q,j)+s_*62,w,w*.42,'cirse',ca,mix(ca,'#ffffff',.2),ep,veins=0); c.line(s3([q[j]+e*w*.8,q[j]+e*(w+6)]),ep,1.5)
def chardonsoie():
    F=((180,138,1.05),(110,188,.95),(252,180,.95),(66,272,.84),(300,264,.84)); K=(('#5f8f72','#90b896','#f0f4d4'),('#50805f','#7ca482','#e0e8c4')); Q=[]
    def l1(c):
        Q.extend(pieds(c,F,w=5.4,col='#8aa888',k=.5,e=20)); [aile(c,q,5,34,13) for q in Q]
        [piquante(c,Q[0][j],-90+s_*62,l,24,K[n%2],s_*.15) for n,(j,s_,l) in enumerate(((1,-1,130),(1,1,130),(6,-1,112),(6,1,112),(13,-1,82),(13,1,82)))]; [piquante(c,Q[i][16],-90+s_*58,50,12,K[0],0) for i,s_ in ((1,-1),(2,1),(3,-1),(4,1))]
    def l2(c):
        for x,y,k in F:
            for dx,dy,r in ((-17,6,12),(17,4,12),(0,-8,14)):
                X,Y=x+dx*k,y+dy*k; r*=k; [petale(c,(X,Y-r*.4),-90+(i-6)*7,r*2.1,r*.12,'#c2589c','#eca0cc','spatule') for i in range(13)]; feuille(c,(X,Y+r*1.4),-90,r*2.5,r*.62,'ovale','#7a9a80','#a8c0a4','#f0f6e0',veins=0); [c.line(s3([(X+s_*r*w,Y+r*yy),(X+s_*r*(w+.30),Y+r*(yy-.26))]),'#f2ecc0',1.5) for s_ in (-1,1) for yy,w in ((.9,.36),(.45,.54),(0,.56))]; [c.line(s3([(X-r*.4,Y+r*yy),(X+r*.4,Y+r*(yy-.2))]),'#f8faf0',1,.8) for yy in (.8,.4,.1)]
    return 'ville','crepuscule',[l1,l2]
def galinsoga():
    F=((180,146,17),(118,184,15),(244,178,15),(80,246,14),(284,240,14),(152,232,14),(212,226,14)); K=(('#4a9a5a','#74be78','#e2f8c4'),('#3f8a4e','#60aa66','#d2eeb4')); Q=[]
    def l1(c): Q.extend(pieds(c,F,w=4.4,col='#8fb572',k=.5)); [poils(c,q,20,7,'#f4fbe0') for q in Q]; paires(c,Q[0],(2,11,20),100,31,'ovale',K,66,.20,-.12,2,veins=3,crn=.10,k=8); [alt(c,Q[i],(26,),38,13,'ovale',K,44,s0=1 if i%2 else -1,veins=2,crn=.1,k=6) for i in (1,2,3,4)]
    def l2(c):
        for n,(x,y,r) in enumerate(F):
            for i in range(5):
                a=-90+72*i+n*17; p=np.array([x,y])+unit(r_(a))*r*.75; [petale(c,p,a+d,r*l,r*.26,'#e6e8f6','#ffffff','petale') for d,l in ((-26,.66),(26,.66),(0,.74))]
            c.circ((x*S,y*S),r*.82*S,'#d99a22'); [boule(c,x+r*.70*math.sqrt(m/22)*math.cos(m*2.4),y+r*.70*math.sqrt(m/22)*math.sin(m*2.4),r*.15,'#ffd040','#fff4c0') for m in range(22)]
    return 'ville','aube',[l1,l2]
def bardanep():
    F=((180,150,22),(128,196,18),(236,190,18),(86,254,16),(276,246,16),(150,282,15),(214,276,15)); K=(('#4f9a4e','#78bc68','#e4f8c4'),('#428a44','#66a85a','#d4eeb4')); Q=[]
    def l1(c):
        [feuille(c,(180+d,520),a,l,w,'coeur',*K[n%2],veins=4,crn=.04,k=9,pet=(180,524),pc='#a86a6a') for n,(d,a,l,w) in enumerate(((-52,-164,96,52),(52,-16,96,52),(-34,-128,112,54),(34,-52,112,54)))]
        q=tige(c,(B0,(178,340),(180,160)),9,5,'#a0705e'); Q.append(q); c.line(s3(q-[1.6,0]),'#d0a088',1.4)
        for x,y,r in F[1:]: j=int(np.argmin(np.abs(q[:,1]-(y+46)))); tige(c,(q[j],((q[j][0]+x)/2,y+34),(x,y+4)),4,3,'#a0705e')
        [feuille(c,q[j],-90+s_*60,l,l*.42,'coeur',*K[0],veins=2) for j,s_,l in ((16,-1,46),(19,1,44),(24,-1,34))]
    def l2(c):
        for x,y,r in F:
            [petale(c,(x,y-r*.5),-90+(i-5)*11,r*1.0,r*.09,'#a8489a','#d884c8','spatule') for i in range(11)]; bille(c,x,y,r*.92,'#6a8f4a','#b8cc8a',26,.34); [c.line(s3([(x+r*1.22*math.cos(t),y+r*1.22*math.sin(t)),(x+r*1.30*math.cos(t+.16),y+r*1.30*math.sin(t+.16))]),'#e4d8a8',1.8) for t in np.linspace(0,2*np.pi,26,endpoint=False)]
    return 'canal','crepuscule',[l1,l2]
def picride():
    F=((180,146,27),(96,190,23),(262,184,24),(52,268,20),(308,262,20),(140,254,20),(224,250,20)); K=(('#5a8f52','#84b272','#eef8cc'),('#4c8046','#729f62','#deecbc')); Q=[]
    def l1(c): rosette(c,B0,112,15,'lance',K,(-174,-150,-126,-54,-30,-6),.1,veins=2,crn=.14,k=6); Q.extend(pieds(c,F,w=4.6,col='#a08a5e',k=.5)); [poils(c,q,24,6,'#f6f4d8') for q in Q]; alt(c,Q[0],(9,14,19,25,30),70,9,'lance',K,50,.12,.15,veins=1,crn=.1,k=5); [alt(c,Q[i],(22,),34,6,'lance',K,46,s0=1 if i%2 else -1,veins=0) for i in range(1,5)]
    def l2(c):
        for x,y,r in F: [petale(c,(x,y+r*.1),180*i/8+(-0),r*.62,r*.09,'#4a6a3a','#6f8a52','lance') for i in range(9)]; soleil(c,x,y,r,JAUNE)
    return 'ville','ete',[l1,l2]
def piloselle():
    F=((180,166,34,520),(76,268,25,512),(288,256,26,512)); K=(('#5f9a5c','#8cbc7e','#f4fae0'),('#4f8a4e','#78aa6c','#e4f0d0'))
    def l0(c):
        for x in (76,288): tige(c,((180,518),((180+x)/2,498),(x,514)),3.4,2.6,'#a8806a')
        for x,k in ((76,.62),(288,.62),(180,1)): rosette(c,(x,514),92*k,19*k,'spatule',K,(-176,-154,-130,-108,-72,-50,-26,-4),.12,veins=1); [c.line(s3([rep((x,514),a,92*k,0,92*k*u,s_*15*k*math.sin(math.pi*min(1,u*.9))),rep((x,514),a,92*k,0,92*k*u+4,s_*(15*k*math.sin(math.pi*min(1,u*.9))+9))]),'#fbfdf0',1.1) for a in (-176,-130,-50,-4,-108,-72) for u in (.45,.65,.85) for s_ in (-1,1)]
    def l1(c):
        for x,y,r,yb in F: q=tige(c,((x,yb),(x+7,(y+yb)/2),(x,y)),4,3.4,'#a8a07a'); poils(c,q,20,7,'#fbfdf0')
    def l2(c):
        for x,y,r,_ in F:
            [petale(c,(x,y),360*i/18+10,r*1.06,r*.10,'#d8644a','#f0906a','spatule') for i in range(18)]; soleil(c,x,y,r,((18,1,.115,'#f2dc6a','#fff2a4'),(14,.74,.11,'#f6e27c','#fff8c0'),(9,.46,.10,'#fbe98e','#fffbd8')))
    return 'colline','aube',[l0,l1,l2]
def camomille():
    F=((180,146,33),(94,196,29),(268,188,29),(136,272,25),(232,266,25),(52,296,22),(312,290,22)); V='#4f9a5e'; Q=[]
    def fil(c,p,a,L,cv):
        P=[rep(p,a,L,cv,u,0) for u in np.linspace(0,L,16)]; c.line(s3(P),V,2.2)
        for n,u in enumerate((.28,.44,.60,.76,.9)):
            for s_ in (-1,1): e=rep(p,a,L,cv,L*u,0); d=a+math.degrees(cv*u)+s_*48; f=e+unit(r_(d))*L*(.30-.18*u); c.line(s3([e,f]),V,1.8); [c.line(s3([e+(f-e)*.5,e+(f-e)*.5+unit(r_(d+z))*L*.10]),'#7cc07e',1.5) for z in (-40,40)]
    def l1(c):
        Q.extend(pieds(c,F,w=4,col='#7fae6a',k=.5))
        for i,js in enumerate(((3,8,13,19,25),(12,20),(12,20),(16,),(16,),(20,),(20,))): [fil(c,Q[i][j],-90+s_*60,(86-j*1.2) if i==0 else 48,s_*.2) for j in js for s_ in (-1,1)]
    def l2(c):
        for n,(x,y,r) in enumerate(F): soleil(c,x,y,r,((17,1,.125,'#e4e6f4','#ffffff'),)); ell_(c,x,y,r*.38,r*.34,'#d8921e'); [boule(c,x+r*.34*math.sqrt(m/30)*math.cos(m*2.4),y-r*.04+r*.30*math.sqrt(m/30)*math.sin(m*2.4),r*.062,'#ffcf3e','#fff4b0') for m in range(30)]
    return 'colline','ete',[l1,l2]
def andryale():
    F=((180,140,23),(136,170,20),(226,168,20),(84,216,19),(274,210,19),(158,222,18),(206,218,18),(110,266,17),(250,262,17)); K=(('#9aae8c','#c4d0b0','#fbfcec'),('#8c9f7e','#b4c2a0','#f4f8e0')); Q=[]
    def l1(c): Q.extend(pieds(c,F,w=4.6,col='#c8ceb0',k=.42)); [poils(c,q,24,5,'#ffffff',1) for q in Q]; paires(c,Q[0],(2,),112,15,'lance',K,60,.1,.2,veins=2); alt(c,Q[0],(5,8,11,14,18,22),86,13,'lance',K,58,.09,.2,veins=2)
    def l2(c):
        for x,y,r in F: petale(c,(x,y+r*1.1),-90,r*1.1,r*.42,'#c0c89c','#e4e8c8','ovale'); soleil(c,x,y,r,((20,1,.105,'#ecc83e','#ffe67a'),(15,.72,.10,'#f4d65a','#fff09c'),(8,.44,.095,'#ffe682','#fff8c8'))); c.circ((x*S,y*S),r*.18*S,'#e0a83a')
    return 'colline','crepuscule',[l1,l2]
def laitsaule():
    K=(('#5a9a84','#86bea2','#f0faec'),('#4c8a74','#74aa8e','#e0f0dc')); Q=[]
    def l1(c):
        for P,w in ((((180,522),(174,340),(182,96)),6),(((178,420),(110,330),(104,150)),4.4),(((182,410),(250,320),(262,142)),4.4),(((176,470),(70,400),(50,236)),4),(((184,466),(290,400),(312,228)),4)): Q.append(tige(c,P,w,2.2,'#a8b88a'))
        for i,js in enumerate(((3,8,13,18,23,28),(10,17,24),(10,17,24),(12,20),(12,20))):
            for n,j in enumerate(js): s_=1 if (i+n)%2 else -1; feuille(c,Q[i][j],di(Q[i],j)+s_*(30-n),(116-j*1.8)*(1 if i==0 else .72),6.4,'lance',*K[n%2],veins=0,cv=-s_*.16); [feuille(c,Q[i][j],di(Q[i],j)+s_*150+d,13,3,'lance',*K[1],veins=0) for d in (-22,22)]
    def l2(c):
        for i,q in enumerate(Q):
            for n,j in enumerate(range(19 if i==0 else 22,40,4)): s_=1 if n%2 else -1; p=q[j]; a=di(q,j)+s_*30; k=1.05 if i==0 else .9; feuille(c,p,a,19*k,4*k,'ovale','#6f9a72','#a0c08c','#e8f4d0',veins=0); e=p+unit(r_(a))*18*k; [petale(c,e,a+d,11*k,2.8*k,'#ecca4e','#fff0a0','spatule') for d in (-64,-38,-13,13,38,64)]
    return 'ville','aube',[l1,l2]
def verti(ST,K,fl,feu,L,R,ec=68,kind='ovale',tig='#a87a7a',N=7,top=36,b0=3,mode=2,**k):
    """tiges dressees a feuilles opposees, une couronne de fleurs a chaque noeud ; un calque par tige"""
    def mk(st):
        x0,y0,x,y,g=st
        def f(c):
            q=tige(c,((x0,y0),((x0+x)/2+4,(y0+y)/2),(x,y)),6*g,4*g,tig); J=[int(b0+i*(top-b0)/(N-1)) for i in range(N)]; poils(c,q,26,4*g,'#f8f0e0',1)
            for i,j in enumerate(J):
                w=(1-.085*i)*g; p=q[j]
                for s_ in (-1,1): feuille(c,p,di(q,j)+s_*(ec-i*1.2),L*w,R*w,kind,*K[(i+(s_>0))%2],cv=s_*.12,**k)
                if i>=feu: fl(c,p[0],p[1]-5*g,w,i)
            feuille(c,q[39],di(q,39)-24,L*.32*g,R*.34*g,'ovale',*K[1],veins=0); feuille(c,q[39],di(q,39)+24,L*.32*g,R*.34*g,'ovale',*K[0],veins=0)
        return f
    return [mk(s) for s in ST]
ST3=((86,522,80,262,.80),(272,522,280,248,.82),(180,522,182,128,1.14))
def ballote():
    K=(('#5a7f5a','#84a578','#e8f2d0'),('#4c6f4e','#74956a','#dae6c2'))
    def fl(c,x,y,w,i):
        for s_ in (-1,1):
            for d,l in ((0,1),(26,.94),(-24,.9)): a=-90+s_*(62+d); feuille(c,(x,y),a,13*w,4.6*w,'petale','#6f7a5a','#98a47c','#e0dcc0',veins=0); e=np.array([x,y])+unit(r_(a))*14*w*l; petale(c,e,a-s_*36,13*w,5*w,'#a85a9c','#d48cc8','petale'); [petale(c,e,a+s_*g,11*w,4.4*w,'#b86aac','#eab0dc','petale') for g in (24,62)]; c.circ(((e[0]+s_*3*w)*S,(e[1]+2*w)*S),1.5*w*S,'#ffffff')
    return 'ville','crepuscule',verti(ST3,K,fl,2,52,27,66,'coeur','#7a4a5e',7,37,2,veins=3,crn=.12,k=9)
def lycope():
    K=(('#4a9464','#74b882','#e2f6cc'),('#3f8456','#62a472','#d2ecbc'))
    def fl(c,x,y,w,i):
        for m in range(13): t=m*math.pi/12; X,Y=x-19*w*math.cos(t),y+4*w-9*w*math.sin(t); c.circ((X*S,Y*S),3.4*w*S,'#8fb06e')
        for m in range(8): t=(m+.5)*math.pi/8; X,Y=x-18*w*math.cos(t),y+1*w-10*w*math.sin(t); [petale(c,(X,Y),90*z+m*20,5.4*w,2*w,'#e4e6f4','#ffffff','petale') for z in range(4)]; c.circ((X*S,Y*S),1.4*w*S,'#b04a6a')
    return 'canal','aube',verti(ST3,K,fl,2,84,20,62,'cirse','#8fae72',7,36,2,veins=3)
def sauge():
    K=(('#4f8f62','#7ab684','#e6f6cc'),('#42804f','#689f70','#d6ecbc')); Q=[]; F=((180,116),(104,190),(262,180))
    def l1(c): rosette(c,B0,136,30,'spatule',K,(-172,-150,-126,-54,-30,-8),.10,veins=6,crn=.22,k=6,lw=2); Q.extend(pieds(c,F,w=5.4,col='#8a6a8a',k=.5)); [poils(c,q,22,6,'#f4ecf8') for q in Q]; paires(c,Q[0],(9,16),54,18,'ovale',K,64,.2,.1,2,veins=2,crn=.14,k=6)
    def l2(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((21,25,29,33,37) if i==0 else (22,27,32,37)):
                p=q[j]; w=(1.25 if i==0 else 1.05)*(1-.07*n)
                [feuille(c,p,-90+s_*78,16*w,6*w,'ovale','#7a5a8a','#9f80ac','#e0d0e8',veins=0) for s_ in (-1,1)]
                for s_,d in ((-1,56),(1,56),(-1,24),(1,24)): a=-90+s_*d; feuille(c,p,a,12*w,4*w,'petale','#6a4a6a','#8a6a8a','#d8c0d8',veins=0); e=p+unit(r_(a))*12*w; petale(c,e,a-s_*30,14*w,4.4*w,'#4a50b8','#8088e4','petale'); [petale(c,e,a+s_*g,11*w,4*w,'#5f66cc','#a4acf4','petale') for g in (30,66)]
            petale(c,q[39],-90,14,5,'#6a4a8a','#9070ac','goutte')
    return 'colline','hiver',[l1,l2]
def scutellaire():
    K=(('#4a9478','#74b898','#e0f6dc'),('#3f8468','#62a486','#d0ecca'))
    def fl(c,x,y,w,i):
        for s_ in (-1,1): a=-90+s_*34; p=np.array([x+s_*2*w,y]); feuille(c,p,a+s_*12,9*w,4*w,'ovale','#5a7a6a','#8aa890','#d8e8d0',veins=0); c.fill(s3(taper(bez(p+unit(r_(a))*5*w,p+unit(r_(a))*20*w,p+unit(r_(a+s_*20))*31*w,T)[::-1],7*w,2.4*w)),'#4a62c4'); e=p+unit(r_(a+s_*20))*30*w; petale(c,e-unit(r_(a+s_*20))*4*w,a+s_*2,12*w,5.4*w,'#4458b8','#7488e0','petale'); [petale(c,e,a+s_*g,11*w,5*w,'#6a84e0','#b0c0fa','petale') for g in (48,84)]; c.circ(((e[0]+s_*3*w)*S,(e[1]+3*w)*S),1.7*w*S,'#ffffff')
    return 'canal','hiver',verti(ST3,K,fl,2,58,13,70,'oreille','#7f9a72',7,36,2,veins=2,crn=.05,k=6)
def epilobe():
    F=((180,120),(104,176),(262,168),(56,254),(310,246)); K=(('#4a9474','#74b890','#e0f6d8'),('#3f8464','#62a480','#d0ecc8')); Q=[]
    def l1(c):
        Q.extend(pieds(c,F,w=5,col='#a8806a',k=.5)); paires(c,Q[0],(3,9,15,21),78,8,'lance',K,44,.10,.1,2,veins=2); [paires(c,Q[i],(16,),44,6,'lance',K,40,veins=0) for i in (1,2,3,4)]
        for i,q in enumerate(Q):
            for n,j in enumerate((26,31,36) if i==0 else (25,32)):
                for s_ in (-1,1): a=di(q,j)+s_*(26-n*4); e=q[j]+unit(r_(a))*(46-n*5); tige(c,(q[j],(q[j]+e)/2+[s_*2,0],e),3.4,3,'#b0606a'); fl(c,e,a,(11 if i==0 else 9.6)-n*.6)
            fl(c,q[39],-90,11)
    def fl(c,e,a,r): x,y=e+unit(r_(a))*r*.5; [feuille(c,np.array([x,y])+unit(r_(45+90*z+a))*r,225+90*z+a,r,r*.5,'coeur','#c8609c','#f2a8cc','#a03a78',veins=1) for z in range(4)]; c.circ((x*S,y*S),r*.24*S,'#fff4e0')
    def l2(c):
        for x,y in ((226,300),(132,306)):
            tige(c,((180,360),((180+x)/2,340),(x,y)),2.6,2.2,'#b0606a')
            for d in (-34,0,34): P=bez(np.array([x,y],float),np.array([x+d*.5,y-18.]),np.array([x+d,y-30.]),np.linspace(0,1,10)); c.line(s3(P),'#c8a07a',2); [c.line(s3([P[5],P[5]+unit(r_(-90+d+z))*20]),'#ffffff',1,.85) for z in (-24,-8,8,24)]
    return 'ville','hiver',[l1,l2]
def oxarticule():
    F=((180,150,1.15),(92,206,.95),(268,198,.95),(136,268,.82),(232,262,.82)); K=(('#4f9f5a','#7cc278','#e6fac8'),('#42904e','#6ab068','#d6f0b8')); L=((60,380,28,-140),(300,376,28,-40),(110,352,28,-116),(252,350,28,-64),(180,376,31,-90),(76,452,30,-160),(284,452,30,-20),(136,440,31,-110),(226,440,31,-70),(180,482,30,-90),(110,498,26,-160),(250,498,26,-20))
    def l1(c): pieds(c,F,w=3.4,col='#c08a7a',k=.5,e=22); [trefle(c,(x,y),a,r,r*.60,K[n%2],(180+(x-180)*.3,520),coeur=True,pc='#b8907a',ec=112) for n,(x,y,r,a) in enumerate(L)]
    def l2(c):
        for x,y,k in F:
            for n,(dx,dy,r) in enumerate(((-27,-6,15),(27,-6,15),(-13,-25,15),(14,-25,15),(0,-2,17))): X,Y=x+dx*k,y+dy*k; c.line(s3([(x,y+24*k),(X,Y)]),'#c08a7a',1.8); fleur5(c,X,Y,r*k,.44,'#d85a96','#f8a0c8',-90+n*22,'petale','#8ab05a',.2,'#a8326e')
    return 'ville','aube',[l1,l2]
def fumgrimp():
    K=(('#5a9a78','#88be96','#ecf8dc'),('#4c8a68','#76aa82','#dceecc')); Q=[]; F=((150,140,1,-1.05),(256,200,1,-.95),(84,262,1,-.86))
    def l1(c):
        for P in (((180,522),(70,400),(240,290),(150,176)),((184,522),(290,420),(200,320),(252,236)),((176,522),(110,470),(60,400),(88,296))): q=bez3(*[np.array(p,float) for p in P],np.linspace(0,1,40)); c.fill(s3(taper(q,4.6,3)),'#b08a8a'); Q.append(q)
        for i,js in enumerate(((5,11,17,23,29,35),(9,16,23,31),(12,21,30))):
            for n,j in enumerate(js):
                s_=1 if (i+n)%2 else -1; p=Q[i][j]; a=di(Q[i],j)+s_*66; L=52-n*2; c.line(s3([p,p+unit(r_(a))*L]),K[0][0],2.2)
                for u,z in ((.45,-1),(.45,1),(1,0)): e=p+unit(r_(a))*L*u; d=a+z*62; f=e+unit(r_(d))*L*.20; c.line(s3([e,f]),K[0][0],1.8); [feuille(c,f,d+g,17,6,'spatule',*K[(n+(g>0))%2],veins=0) for g in (-52,0,52)]
    def l2(c):
        for (x,y,s_,k) in F:
            k=abs(k); c.line(s3([(x,y+38),(x,y-34*k)]),'#b08a8a',2.4)
            for i in range(10)[::-1]: z=1 if i%2 else -1; yy=y+20*k-i*6.4*k; a=(20 if z>0 else 160)-z*(i*5-14); L=(31-i*1.0)*k; p=np.array([x,yy]); feuille(c,p,a,L,L*.20,'ovale','#e0c8d0','#fff6f2','#e8b8c8',veins=0); e=p+unit(r_(a))*L*.76; feuille(c,e,a,L*.32,L*.17,'petale','#5a1f3e','#84345c','#84345c',veins=0); c.circ((p[0]*S,p[1]*S),2.6*k*S,'#f4d8dc')
    return 'mur','crepuscule',[l1,l2]
def patience():
    K=(('#3f8a56','#64ae70','#e8f4c8'),('#357c4a','#56985e','#d8e8b8')); Q=[]
    def l1(c):
        [feuille(c,(180+d,520),a,l,w,'coeur' if n<4 else 'ovale',*K[n%2],veins=6,crn=.05,k=11,pet=(180,524),pc='#b0605a',lw=2,cv=v) for n,(d,a,l,w,v) in enumerate(((-24,-162,142,42,.3),(24,-18,142,42,-.3),(-16,-130,150,42,.15),(16,-50,150,42,-.15)))]
        for P,w in ((((180,522),(176,330),(182,96)),8),(((179,330),(120,280),(108,150)),4.6),(((181,320),(236,270),(256,146)),4.6),(((178,370),(90,320),(68,220)),4.4),(((182,362),(270,310),(298,212)),4.4)): Q.append(tige(c,P,w,2.6,'#a8584e'))
        [feuille(c,Q[0][j],-90+s_*58,58,13,'lance',*K[0],veins=2) for j,s_ in ((14,-1),(18,1))]
    def l2(c):
        for i,q in enumerate(Q):
            for n,j in enumerate(range(23 if i==0 else 13,40,3)):
                p=q[j]; k=(1.05 if i==0 else .85)*(1-.03*n)
                for m in range(8): a=di(q,j)+(m-3.5)*38; e=p+unit(r_(a))*9*k; feuille(c,p,a,18*k,5.6*k,'coeur',*((('#b8604a','#d88a64','#f8dcb8'),('#a04a44','#c8705a','#f0c8a8'),('#8a9a5a','#b0bc7c','#eef0c8'))[(m+n)%3]),veins=0); c.circ((e[0]*S,e[1]*S),1.8*k*S,'#f4e0b8')
    return 'colline','aube',[l1,l2]
def persicaire():
    F=((180,146,-90,66),(100,196,-100,52),(262,188,-80,52),(52,284,-104,42),(312,278,-76,42)); K=(('#4a9464','#74b882','#e0f4cc'),('#3f8456','#62a472','#d0eabc')); Q=[]
    def l1(c):
        Q.extend(pieds(c,F,w=6,col='#c0525a',k=.5))
        for q in Q: [ell_(c,*q[j],4.8,3.4,'#e08a80') for j in (8,16,24,32)]
        for i,js in enumerate(((3,8,16,24),(16,24),(16,24),(16,28),(16,28))):
            for n,j in enumerate(js):
                for s_ in ((-1,1) if i==0 else ((-1,) if (i+n)%2 else (1,))): p=Q[i][j]; a=-90+s_*(62-n*2); L=(112-n*14) if i==0 else 58-n*8; R=L*.17; feuille(c,p,a,L,R,'lance',*K[(n+(s_>0))%2],veins=4,cv=s_*.16); c.line(s3([rep(p,a,L,s_*.16,L*.40,-R*.66),rep(p,a,L,s_*.16,L*.56,0),rep(p,a,L,s_*.16,L*.40,R*.66)]),'#4a2a3a',4.4,.72)
    return 'canal','crepuscule',[l1,lambda c:[epidense(c,(x,y+26),a,L,20 if L>50 else 15,(('#cc5a88','#f090b4'),('#dc7aa0','#ffc0d8'),('#b8447a','#e07aa4')),n=34,l=.62,w=.24,kind='ovale',fin=.55,ec=58) for x,y,a,L in F]]
def sherarde():
    F=((180,150,1.15),(98,200,.95),(264,194,.95),(52,284,.82),(310,278,.82),(150,268,.8),(214,262,.8)); K=(('#4a9468','#74b886','#e4f8cc'),('#3f845a','#62a476','#d4eebc')); Q=[]
    def l1(c):
        Q.extend(pieds(c,F,w=3.6,col='#8fae6e',k=.55))
        for i,js in enumerate(((5,13,21,29),(16,26),(16,26),(20,),(20,),(22,),(22,))):
            for n,j in enumerate(js): p=Q[i][j]; L=(34-n*2) if i==0 else 25; [feuille(c,p,a+di(Q[i],j)+90,L*(1 if abs(math.cos(r_(a)))>.6 else .82),L*.19,'lance',*K[m%2],veins=0) for m,a in enumerate((-176,-140,-112,-68,-40,-4,20,160))]
    def l2(c):
        for x,y,k in F:
            [feuille(c,(x,y+4),45*i+12,26*k,6*k,'lance',*K[i%2],veins=0) for i in range(8)]
            for n in range(7): t=n*.898; q=11*k if n<6 else 0; X,Y=x+q*math.cos(t*1.166),y+q*math.sin(t*1.166); [petale(c,(X,Y),45+90*z+n*20,9*k,3*k,'#a07ac8','#d8bcf0','petale') for z in range(4)]; c.circ((X*S,Y*S),1.6*k*S,'#fff4ff')
    return 'colline','hiver',[l1,l2]
def blattaire():
    K=(('#4a8f56','#74b472','#e4f6c4'),('#3f7f4a','#62a062','#d4ecb4')); Q=[]
    def l1(c):
        rosette(c,B0,132,22,'spatule',K,(-174,-152,-130,-50,-28,-6),.1,veins=4,crn=.18,k=8)
        for P,w in (((B0,(176,330),(182,84)),7),(((180,430),(90,360),(86,190)),4.6),(((182,430),(270,360),(278,184)),4.6)): Q.append(tige(c,P,w,2.6,'#8f9a62'))
        alt(c,Q[0],(5,9,13,17),62,16,'ovale',K,60,.16,.1,veins=2,crn=.14,k=6); [alt(c,Q[i],(8,13),36,9,'ovale',K,56,veins=1) for i in (1,2)]
    def l2(c):
        for i,q in enumerate(Q):
            js=(18,22,26,30) if i==0 else (17,22,27)
            for n,j in enumerate(js):
                s_=1 if (n+i)%2 else -1; p=q[j]; r=(21-n*1.4) if i==0 else 16-n; e=p+np.array([s_*(r+3),-4]); c.line(s3([p,e]),'#8f9a62',2.4); fleur5(c,e[0],e[1],r,.46,'#eebc34','#ffe47a',-90+n*20,'petale','#8a3f7a',.16); [(c.line(s3([(e[0],e[1]),(e[0]+r*.42*math.cos(t),e[1]+r*.42*math.sin(t))]),'#9a4f94',3),c.circ(((e[0]+r*.46*math.cos(t))*S,(e[1]+r*.46*math.sin(t))*S),1.7*S,'#f08a2e')) for t in (.2,1.4,2.7,3.9,5.2)]
            for n,j in enumerate(range(js[-1]+3,40,2)): s_=1 if n%2 else -1; p=q[j]; e=p+np.array([s_*7,-3]); c.line(s3([p,e]),'#8f9a62',1.8); boule(c,e[0],e[1],4.6-n*.3,'#b8863a' if n<2 else '#8f9a52','#fff0c0')
            for n,j in enumerate((14,) if i else (15,)): s_=-1; p=q[j]; e=p+np.array([12,-4]); c.line(s3([p,e]),'#8f9a62',2); boule(c,e[0],e[1],6,'#a8864a','#f4e0b0')
    return 'ville','ete',[l1,l2]
def verochamps():
    F=((180,122),(112,176),(250,168),(62,250),(302,242)); K=(('#5a9a5e','#8cc080','#eefad0'),('#4c8a50','#78ac6c','#def0c0')); Q=[]
    def l1(c): Q.extend(pieds(c,F,w=4.6,col='#a08a6e',k=.55)); [poils(c,q,26,7,'#f6fae4') for q in Q]; paires(c,Q[0],(3,8,13,18),36,15,'ovale',K,66,.05,.05,0,veins=3,crn=.12,k=6); [paires(c,Q[i],(12,18),26,11,'ovale',K,64,.05,.05,0,veins=2,crn=.1,k=5) for i in range(1,5)]
    def l2(c):
        for i,q in enumerate(Q):
            for n,j in enumerate(range(22,40,3)):
                p=q[j]; w=(1.1 if i==0 else .92)*(1-.05*n); [feuille(c,p,di(q,j)+s_*(56-n*2),27*w,5*w,'lance',*K[(n+(s_>0))%2],veins=0) for s_ in (-1,1)]
                if n<3: s_=1 if n%2 else -1; e=p+np.array([s_*12*w,-9*w]); [feuille(c,e,90,11*w,6*w,'coeur','#a8b070','#ccd49a','#f0f4d0',veins=0)]
                else:
                    s_=1 if n%2 else -1; e=p+np.array([s_*9*w,-8*w]); [petale(c,e,a,l*w,g*w,'#2f58b8','#6f98f0','petale') for a,l,g in ((-90,9.6,5),(0,9,4.4),(180,9,4.4),(90,7.6,3.2))]; c.circ((e[0]*S,e[1]*S),1.9*w*S,'#ffffff')
    return 'mur','hiver',[l1,l2]
def violbois():
    F=((180,170,31),(98,216,26),(266,208,26),(140,290,23),(228,284,23)); K=(('#3f8a58','#66b072','#dcf6c0'),('#357c4c','#569a60','#cceab0')); L=((62,372,40,-140),(300,368,40,-40),(112,412,42,-124),(248,410,42,-56),(180,392,42,-90),(70,466,40,-165),(290,466,40,-15),(140,472,40,-110),(222,472,40,-70))
    def l1(c):
        for x,y,r in F: tige(c,((180+(x-180)*.3,500),(180+(x-180)*.8,(y+480)/2),(x+3,y+20),),3.4,2.8,'#a07a6a'); tige(c,((x+3,y+24),(x+6,y-r*.4),(x,y-r*.2)),3,2.6,'#a07a6a')
        [feuille(c,(x,y),a,r,r*.62,'coeur',*K[n%2],veins=4,crn=.07,k=9,pet=(180+(x-180)*.25,512),pc='#8fae72') for n,(x,y,r,a) in enumerate(L)]
    def l2(c):
        for n,(x,y,r) in enumerate(F):
            petale(c,(x+r*.1,y-r*.1),-58,r*.86,r*.17,'#4a2f7a','#6a4a9c','spatule'); [petale(c,(x,y),a,r*l,r*w,ca,cb,'petale') for a,l,w,ca,cb in ((-122,1,.30,'#8a74cc','#b8a6ee'),(-52,1,.30,'#8a74cc','#b8a6ee'),(160,.96,.28,'#9680d6','#c6b6f6'),(20,.96,.28,'#9680d6','#c6b6f6'),(90,1.08,.40,'#a08ade','#d4c6fc'))]; c.circ((x*S,(y+r*.1)*S),r*.17*S,'#ffffff'); [c.line(s3([(x+r*.1*math.cos(r_(90+d)),y+r*.3),(x+r*.55*math.sin(r_(-d)),y+r*(.86-abs(d)*.006))]),'#4a2a86',1.6) for d in (-30,-15,0,15,30)]
    return 'colline','aube',[l1,l2]
def doradille():
    b=np.array([180,446.]); K=(('#2f7a4e','#4c9a62','#d4f2bc'),('#3f8c5a','#66b074','#e4fccc'))
    def fr(c,a,L,cv,W):
        P=np.array([rep(b,a,L,cv,u,0) for u in np.linspace(0,L,41)]); c.fill(s3(taper(P,4.6,1.8)),'#2a1626')
        for i in range(14,41,4):
            t=(i-14)/26; w=W*(1-t)**.9+5; d=math.degrees(r_(a)+cv*i/40)
            for s_ in (-1,1):
                g=d+s_*(64-t*14); p=P[i]; c.line(s3([p,p+unit(r_(g))*w*.9]),K[0][0],2.2); m=max(2,int(w/9))
                for z in range(m): e=p+unit(r_(g))*w*(z+.8)/(m+.3); [feuille(c,e,g+y*52,w*.30*(1-z/m*.55)+4,(w*.13*(1-z/m*.5)+2),'cerf' if w>26 else 'ovale',*K[(z+(s_>0))%2],veins=0,lw=.8) for y in (-1,1)]
                feuille(c,p+unit(r_(g))*w*.8,g,w*.34+4,w*.11+2,'cerf' if w>26 else 'ovale',*K[(s_>0)*1],veins=0)
        feuille(c,P[38],math.degrees(r_(a)+cv),17,4.6,'cerf',*K[1],veins=0)
    def l0(c): c.fill(s3(chaikin([(132,442),(152,433),(180,437),(212,432),(232,441),(208,450),(180,447),(150,452)],2)),'#5a3448')
    return 'mur','hiver',[l0,lambda c:[fr(c,*v) for v in ((-166,146,-.5,42),(-14,146,.5,42),(146,84,.5,24),(34,84,-.5,24))],lambda c:[fr(c,*v) for v in ((-124,236,-.3,56),(-56,236,.3,56))],lambda c:[fr(c,-90,322,.08,72)]]
def ombl(F,K,ca,cb,ax,feu,scene,amb,tig='#8fae72',fruit=None,n=9,kf=5,pl=.40,poil=False):
    Q=[]
    def l1(c):
        Q.extend(pieds(c,F,w=5,col=tig,k=.42,e=26)); poil and [poils(c,q,26,6,'#f6faea') for q in Q]
        for i,j,s_,L in feu: p=Q[i][j]; [pinnee(c,p,-90+s_*(62-z*0),L,4,L*.27,*K[(i+j)%2],kind='cerf',cv=s_*.2,ratio=.42,tk=1.1) for z in (0,)]
    def l2(c):
        for x,y,r in F: ombj(c,x,y,r,n,ca,cb,ax,k=kf,pl=pl,rr=.075)
        if fruit: fruit(c)
    return scene,amb,[l1,l2]
def cerfeuil():
    def fr(c):
        for x,y in ((66,318),(298,312)):
            for d in (-26,0,26): e=np.array([x+d*.8,y-20+abs(d)*.2]); c.line(s3([(x,y+10),e]),'#8fae72',1.8); feuille(c,e,-90+d*.6,19,6,'ovale','#6a7a4a','#90a068','#e0e8c0',veins=0); [c.line(s3([rep(e,-90+d*.6,19,0,u,s_*4),rep(e,-90+d*.6,19,0,u+2,s_*8.6)]),'#c8d0a0',1.3) for u in (4,8,12,15) for s_ in (-1,1)]
    return ombl(((180,170,38),(100,222,31),(262,214,31),(142,290,26),(222,284,26)),(('#5a9f5e','#8cc480','#ecfacc'),('#4c9052','#78b06e','#dcf0bc')),'#dfe2f0','#ffffff','#9ab87e',((0,2,-1,104),(0,2,1,104),(0,8,-1,94),(0,8,1,94),(0,15,-1,70),(0,15,1,70),(1,24,-1,44),(2,24,1,44)),'ville','aube',fruit=fr,n=7,kf=5,tig='#a0a870')
def torilis():
    def fr(c):
        for x,y in ((60,300),(304,294)):
            for m in range(7): t=m*2.4; q=17*math.sqrt(m/7); e=(x+q*math.cos(t),y+q*.7*math.sin(t)); c.line(s3([(x,y+30),e]),'#a88a72',1.6); bille(c,e[0],e[1],5.4,'#8a7a4a','#d8c890',12,.7)
    return ombl(((180,150,42),(94,204,33),(268,196,34),(136,276,28),(228,270,28)),(('#4f8f6a','#7ab48a','#e6f6d4'),('#427f5a','#68a078','#d6ecc4')),'#f0c8d8','#ffffff','#a88a9a',((0,2,-1,110),(0,2,1,110),(0,9,-1,88),(0,9,1,88),(1,20,-1,50),(2,20,1,50)),'colline','hiver',fruit=fr,n=9,kf=6,tig='#a08a8a',poil=True)
RECETTES=plantes9.RECETTES; RECETTES.clear(); RECETTES.update({'stellaria-holostea':holostee,'cerastium-glomeratum':ceraiste,'silene-gallica':silenef,'petrorhagia-prolifera':oeillet,'arenaria-serpyllifolia':sabline,'sagina-apetala':sagine,'geranium-rotundifolium':georond,'geranium-dissectum':geodec,'geranium-molle':geomou,'trifolium-campestre':tredor,'medicago-lupulina':minette,'medicago-arabica':luzarabe,'medicago-sativa':luzcult,'lathyrus-pratensis':gesse,'psoralea-bituminosa':psoralier,'cardaria-draba':cardaire,'carduus-pycnocephalus':chardonsoie,'galinsoga-quadriradiata':galinsoga,'arctium-minus':bardanep,'picris-hieracioides':picride,'hieracium-pilosella':piloselle,'tripleurospermum-perforatum':camomille,'andryala-integrifolia':andryale,'lactuca-saligna':laitsaule,'ballota-nigra':ballote,'lycopus-europaeus':lycope,'salvia-verbenaca':sauge,'scutellaria-galericulata':scutellaire,'epilobium-tetragonum':epilobe,'oxalis-articulata':oxarticule,'fumaria-capreolata':fumgrimp,'rumex-obtusifolius':patience,'persicaria-maculosa':persicaire,'sherardia-arvensis':sherarde,'verbascum-blattaria':blattaire,'veronica-arvensis':verochamps,'viola-reichenbachiana':violbois,'asplenium-adiantum-nigrum':doradille,'anthriscus-caucalis':cerfeuil,'torilis-arvensis':torilis})
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p: print(p.map(rendre,sys.argv[1:] or list(RECETTES),chunksize=1))
