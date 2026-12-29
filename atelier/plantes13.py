"""Douzieme lot : peu communes, le debut (262 a 297)."""
from plantes12 import *
import plantes12
JN=(('#e8a02a','#ffd04a'),); LS=np.linspace
def V(x,y): return np.array([x,y],float)
def eventail(c,q,js,L,R,kind,K,ec=60,**k): alt(c,q,js,L,R,kind,K,ec,**k)
def mouronrouge():
    Q=[]; K=(('#4a8f58','#74b874','#e2f6c8'),('#3f824e','#64a666','#d4eebc'))
    def l1(c):
        for x,y,mx,my in ((40,396,90,470),(320,390,270,470),(82,300,110,420),(278,296,250,420),(180,240,190,380),(132,250,140,390),(236,246,224,390)): Q.append(tige(c,((180,518),(mx,my),(x,y)),4.4,2.6,'#a8b86a'))
        for q in Q: paires(c,q,(8,15,22,29,36),40,14,'ovale',K,58,.05,.1,1,veins=2)
    def l2(c):
        for i,q in enumerate(Q):
            for j,s_ in ((18,1),(27,-1),(38,1)): p=q[j]; e=p+unit(r_(di(q,j)+s_*30))*30; c.line(s3([p,e]),'#a8b86a',1.8); r=15 if j!=27 else 13; [petale(c,e,-90+72*z+i*14,r,r*.44,'#de4a2a','#f88a4e','petale') for z in range(5)]; c.circ((*s3(e),),r*.24*S,'#8a2f5a'); [c.circ((*s3(e+unit(z*1.257)*r*.2),),1.1*S,'#ffe07a') for z in range(5)]
    return 'ville','braise',[l1,l2]
def maceron():
    F=((180,150,46),(92,226,36),(272,218,38),(136,300,27),(232,304,27)); Q=[]; K=(('#3f8a3f','#6cb35a','#e0f8b0'),('#357c3a','#5aa04e','#d0eea0'))
    def l1(c):
        Q.extend(pieds(c,F,w=8,col='#9ab85a',k=.42,e=28))
        for i,j,s_,L in ((0,3,-1,58),(0,6,1,60),(0,13,-1,54),(0,16,1,52),(1,20,-1,40),(2,20,1,40)):
            a=-90+s_*66; e=Q[i][j]+unit(r_(a))*L*.9; tige(c,(Q[i][j],(Q[i][j]+e)/2+[0,6],e),3.4,2.6,'#9ab85a'); folioles(c,e,a,L,L*.36,3,68,'ovale',K[j%2],.9,veins=3,crn=.16,k=7)
    def l2(c):
        for x,y,r in F[:3]: ombj(c,x,y,r,13,'#c4d04a','#eaf08e','#9ab85a',k=8,pl=.52,rr=.075)
        for x,y,r in F[3:]:
            for i in range(9): p=V(x+r*math.sqrt((i+.5)/9)*math.cos(i*2.4),y+r*.5*math.sqrt((i+.5)/9)*math.sin(i*2.4)); c.line(s3([(x,y+r*.8),p]),'#9ab85a',1.8); boule(c,p[0],p[1],4.6,'#2a2433','#b8b0cc')
    return 'canal','aube',[l1,l2]
def cerfpenche():
    F=((180,146,44),(96,214,36),(268,208,36),(58,304,26),(308,300,26)); K=(('#4f8a5c','#7fb27e','#e8f6d4'),('#447a50','#6c9f6c','#dcecc4')); Q=[]
    def l1(c):
        Q.extend(pieds(c,F,w=5.4,col='#9a5e6e',k=.42,e=26)); [poils(c,q,26,6,'#f6faea') for q in Q]
        for n,(i,j,s_,L) in enumerate(((0,3,-1,104),(0,5,1,104),(0,12,-1,84),(0,14,1,84),(1,20,-1,50),(2,20,1,50))):
            a=-90+s_*64; p=Q[i][j]; e=p+unit(r_(a))*L*.42; tige(c,(p,(p+e)/2+[0,4],e),2.8,2.2,'#9a5e6e')
            for z in (-72,72,0): feuille(c,e,a+z,L*(.62 if z==0 else .46),L*(.20 if z==0 else .15),'laiteron' if z==0 else 'lobe3',*K[(n+(z>0))%2],veins=2)
    def l2(c):
        for x,y in ((179,470),(182,430),(178,390),(181,350),(180,310),(180,260)): c.fill(s3([(x-3,y),(x+2,y-7),(x+3,y+3),(x-1,y+9)]),'#5a2440')
    def l3(c): [ombj(c,x,y,r,11,'#ffffff','#ece8f6','#a86a7a',k=5,pl=.4,rr=.075) for x,y,r in F]
    return 'canal','nuit',[l1,l2,l3]
def etoileb(c,x,y,r,o=0,ca='#3f62c8',cb='#7ea2f4'):
    [petale(c,(x,y),-54+72*i+o,r*.95,r*.10,'#7a4a6a','#a87a92','lance') for i in range(5)]; [feuille(c,(x,y),-90+72*i+o,r,r*.30,'ovale',ca,cb,'#cfdcff',veins=0) for i in range(5)]; c.circ((x*S,y*S),r*.26*S,'#ffffff'); [petale(c,(x,y),-90+72*i+o,r*.34,r*.09,'#1f1a3a','#3a3060','goutte') for i in range(5)]
def bourrache():
    b=(180,522); Q=[]; K=(('#4f9068','#80b88a','#eef8dc'),('#42825a','#6aa478','#e0f0cc'))
    def l1(c):
        for n,(a,l) in enumerate(((-172,118),(-8,118),(-146,130),(-34,130))): v=.2 if a<-90 else -.2; feuille(c,b,a,l,36,'spatule',*K[n%2],veins=5,cv=v,crn=.08,k=8)
        for P,w in (((b,(176,400),(186,230)),8),(((178,400),(116,340),(92,224)),6),(((180,390),(244,330),(272,214)),6)): q=tige(c,P,w,w*.6,'#b08a90'); Q.append(q); poils(c,q,24,8,'#ffffff',1.4)
        for i,j,s_,l in ((0,10,1,74),(0,15,-1,70),(0,24,1,52),(1,16,-1,48),(2,18,1,48)): feuille(c,Q[i][j],-90+s_*62,l,l*.32,'ovale',*K[j%2],veins=3,crn=.06,k=7,cv=s_*.15)
    F=((180,166,34),(82,190,30),(282,182,30),(236,254,25),(128,262,24))
    def l2(c):
        for i,(x,y) in ((0,(222,196)),(0,(146,206)),(1,(56,236)),(1,(120,176)),(2,(308,232)),(2,(246,168))): p=Q[i][38]; tige(c,(p,(p+V(x,y))/2-[0,18],(x,y)),2.6,2,'#a8606e'); feuille(c,(x,y),90,19,7,'goutte','#8a5a72','#b88aa0','#ecd4dc',veins=0); [c.line(s3([(x+z*5,y+8),(x+z*11,y+5)]),'#ffffff',1.2) for z in (-1,1)]
        for n,(x,y,r) in enumerate(F): p=Q[(0,1,2,2,1)[n]][38 if n<3 else 28]; tige(c,(p,(p+V(x,y))/2,(x,y)),2.8,2.2,'#a8606e'); etoileb(c,x,y,r,n*17)
    return 'ville','crepuscule',[l1,l2]
def viperinec():
    F=((180,130,1.15),(102,204,.92),(262,196,.95),(54,300,.72),(312,294,.72)); Q=[]; K=(('#5a8f6e','#88b892','#f0f8e0'),('#4c8060','#76a682','#e2f0d2'))
    def l1(c):
        for n,(a,l) in enumerate(((-174,104),(-6,104),(-152,112),(-28,112))): feuille(c,B0,a,l,12,'lance',*K[n%2],veins=0,cv=.25 if a<-90 else -.25)
        Q.extend(pieds(c,F,w=6.5,col='#8f8a72',k=.4)); [poils(c,q,30,7,'#fff6e8',1.4) for q in Q]
        for i,j in ((0,8),(0,13),(1,18),(2,18)): paires(c,Q[i],(j,),46,6,'lance',K,48,veins=0)
    def l2(c):
        for i,(x,y,k) in enumerate(F):
            q=Q[i]
            for n,j in enumerate(range(17 if i==0 else 21,40,2)):
                for s_ in (-1,1):
                    w=k*(1.12-.028*(j-17)); a=di(q,j)+s_*62; p=q[j]; e=p+unit(r_(a))*12*w; petale(c,p,a,15*w,4*w,'#7f9f72','#a8c494','lance')
                    ca,cb=(('#3a4fb8','#7088ec'),('#5a4fc0','#9a88f0'),('#c05a9a','#f09ac8'))[(n+(s_>0))%3 if j<32 else 2]; petale(c,e,a+s_*4,17*w,8*w,ca,cb,'petale'); [c.line(s3([e+unit(r_(a))*8*w,e+unit(r_(a+z))*25*w]),'#f4a8c0',1.3) for z in (-14,4,20)]
    return 'colline','nuit',[l1,l2]
def lierreterre():
    Q=[]; K=(('#3f8a5a','#6cb27c','#dcf6cc'),('#4a7a52','#7aa878','#e4f4d0'),('#6a5a5e','#9a8488','#ecd8d4'))
    def l1(c):
        for P in (((40,494),(180,520),(326,488)),((180,512),(120,400),(98,236)),((200,512),(196,380),(188,170)),((220,510),(260,400),(272,226))): Q.append(tige(c,P,5,3.2,'#a07478'))
        for x in (76,130,236,290): [c.line(s3([(x,498+abs(180-x)*-.04),(x+d,520)]),'#c8a890',1.4) for d in (-6,1,7)]
    def l2(c):
        for i,js in ((0,(3,11,29,37)),(1,(8,16,24,32,39)),(2,(8,15,22,29,36,39)),(3,(8,16,24,32,39))):
            for n,j in enumerate(js):
                for s_ in (-1,1): p=Q[i][j]; a=(-90+s_*62) if i else -90+s_*40; r=(27-n*2.2) if i else 24; e=p+unit(r_(a))*(r*.95); ronde(c,e[0],e[1],r,a,K[(n+(s_>0))%3 if n%3 else 0],pet=p,n=7,creux=.18,pc='#a07478')
    def l3(c):
        for i,js in ((1,(12,20,28,36)),(2,(11,18,25,32,38)),(3,(12,20,28,36))):
            for n,j in enumerate(js): [levres(c,Q[i][j][0],Q[i][j][1],s_,1.5-n*.09,'#6a55b8','#a898ec','#3a2470') for s_ in (-1,1)]
    return 'canal','crepuscule',[l1,l2,l3]
def melisse():
    ST=((96,522,78,262,.8),(266,522,284,254,.8),(136,522,126,190,.92),(226,522,238,184,.92),(180,522,180,140,1.1)); K=(('#4f9a4e','#84c86c','#ecfcc0'),('#458c48','#72b860','#e0f4b0'))
    def fl(c,x,y,w,i): [levres(c,x,y+4,s_,.95*w,'#e8e4f0','#ffffff','#d8c86a') for s_ in (-1,1)]; [petale(c,(x,y+4),-90+s_*30,9*w,3*w,'#a8c47e','#cfe4a4','goutte') for s_ in (-1,0,1)]
    return 'ville','ete',verti(ST,K,fl,2,58,25,66,'coeur','#9ab86a',N=6,top=35,crn=.16,k=10,veins=4)
def lamiertache():
    ST=((92,522,76,270,.8),(270,522,288,262,.8),(180,522,180,150,1.14)); K=(('#357c56','#58a274','#e8fae0'),('#2f7050','#4e946a','#dcf2d4'))
    def fl(c,x,y,w,i): [flam(c,x,y+2,s_,.92*w) for s_ in (-1,1)]; petale(c,(x,y),-90,24*w,6*w,'#c05aa0','#e898cc','spatule')
    base=verti(ST,K,fl,2,60,32,64,'coeur','#a07080',N=6,top=35,crn=.15,k=9,veins=0)
    def taches(st):
        x0,y0,x,y,g=st
        def f(c):
            q=bez(V(x0,y0),V((x0+x)/2+4,(y0+y)/2),V(x,y),LS(0,1,40))
            for i,j in enumerate([int(3+i*(35-3)/5) for i in range(3)]):
                w=(1-.085*i)*g
                for s_ in (-1,1): a=di(q,j)+s_*(64-i*1.2); feuille(c,rep(q[j],a,60*w,s_*.12,8*w,0),a+s_*1,40*w,5.4*w,'ovale','#eef6e8','#ffffff','#ffffff',veins=0)
        return f
    return 'canal','aube',[x for a,s in zip(base,ST) for x in (a,taches(s))]
def ortiepetite():
    ST=((84,522,66,300,.86),(276,522,294,292,.86),(180,522,180,196,1.18)); K=(('#3a8a4c','#62b064','#dcf8bc'),('#307c44','#529c56','#ccecac'))
    def fl(c,x,y,w,i):
        for s_ in (-1,1):
            for z in (0,1): e=V(x+s_*(13+z*7)*w,y+(3+z*9)*w); c.line(s3([(x,y),e]),'#a8b86a',2); [c.circ((*s3(e+unit(m*2.4)*3.4*w*math.sqrt(m/7)),),2.1*w*S,'#c4d67e' if m%2 else '#eaf4b4') for m in range(8)]
    L=verti(ST,K,fl,1,50,24,66,'ovale','#9ab86a',N=6,top=35,crn=.34,k=8,veins=3)
    def piq(st):
        x0,y0,x,y,g=st; return lambda c:poils(c,bez(V(x0,y0),V((x0+x)/2+4,(y0+y)/2),V(x,y),LS(0,1,40)),24,9*g,'#fffbe0',1.7)
    return 'ville','crepuscule',[x for a,s in zip(L,ST) for x in (a,piq(s))]
def marguerite():
    F=((180,158,50),(84,222,42),(278,212,43),(134,318,32),(238,316,33)); Q=[]; K=(('#3f8a52','#68b070','#dcf6c4'),('#357c48','#569c60','#ccecb4'))
    def l1(c):
        rosette(c,B0,92,15,'spatule',K,(-172,-150,-126,-54,-30,-8),.1,veins=2,crn=.22,k=7); Q.extend(pieds(c,F,w=5,col='#7fa860',k=.46)); [alt(c,Q[i],js,40,6,'lance',K,38,veins=0,crn=.24,k=6) for i,js in ((0,(8,14,20,27)),(1,(14,22)),(2,(14,22)),(3,(18,)),(4,(18,)))]
    def l2(c):
        for n,(x,y,r) in enumerate(F): soleil(c,x,y,r,((22,1,.105,'#dfe2f2','#ffffff'),)); c.circ((x*S,y*S),r*.36*S,'#d8901e'); [boule(c,x+r*.32*math.sqrt(m/60)*math.cos(m*2.4),y+r*.32*math.sqrt(m/60)*math.sin(m*2.4),r*.045,'#ffce3e' if m%2 else '#f5b52e','#fff4b0') for m in range(60)]
    return 'colline','ete',[l1,l2]
def camvraie():
    F=((180,160,30),(100,206,27),(262,196,27),(56,286,23),(308,278,23),(142,292,23),(224,288,23)); s,a,L=camomille(); Q=[]
    def fil(c,p,a,L_): fils(c,p,a,L_,'#6aa85e',1.8,5,1,44)
    def l1(c):
        Q.extend(pieds(c,F,w=4,col='#8fae62',k=.5))
        for i,js in enumerate(((4,10,16,23),(12,22),(12,22),(18,),(18,),(22,),(22,))): [fil(c,Q[i][j],-90+s_*54,(64-j) if i==0 else 36) for j in js for s_ in (-1,1)]
    def l2(c):
        for n,(x,y,r) in enumerate(F):
            for i in range(14): t=-10+200*i/13; petale(c,(x+math.cos(r_(t))*r*.24,y+r*.12),t if n%2 else t*.8+18,r*.98,r*.155,'#dfe2f2','#ffffff','spatule')
            feuille(c,(x,y+r*.42),-90,r*1.10,r*.40,'ovale','#d8941e','#f5bd36','#f5bd36',veins=0); [boule(c,x+r*.30*math.cos(m*2.4)*math.sqrt((m%9+1)/9),y+r*.24-r*.74*m/34,r*.055,'#ffd34a','#fff6c0') for m in range(34) if abs(math.cos(m*2.4)*math.sqrt((m%9+1)/9))<1.15-.8*m/34]
    return 'colline','aube',[l1,l2]
def jacobee():
    F=((180,150,46),(96,214,36),(268,206,38)); Q=[]; K=(('#3f7a56','#649c74','#dcf0cc'),('#356c4a','#548a62','#cce4bc'))
    def l1(c):
        Q.extend(pieds(c,F,w=7.5,col='#a0707a',k=.3,e=40)); [feuille(c,Q[i][j],-90+s_*62,L_,L_*.27,'senecon',*K[(i+j)%2],k=6,cv=s_*.2,veins=0) for i,j,s_,L_ in ((0,2,-1,104),(0,4,1,104),(0,10,-1,86),(0,12,1,84),(0,19,-1,64),(0,21,1,60),(1,24,-1,44),(2,24,1,44))]
    def l2(c):
        for x,y,R in F:
            N=9 if R>40 else 7; E=[(x+R*math.sqrt((i+.4)/N)*math.cos(i*2.4),y+R*.5*math.sqrt((i+.4)/N)*math.sin(i*2.4)) for i in range(N)]; [tige(c,((x,y+44),((x+a)/2,y+26),(a,b_)),2.4,1.8,'#a0707a') for a,b_ in E]
            for a,b_ in sorted(E,key=lambda e:e[1]): soleil(c,a,b_,18,((13,1,.12,'#e8b022','#ffdc4e'),)); c.circ((a*S,b_*S),6*S,'#c07a1a'); [boule(c,a+5*math.sqrt(m/16)*math.cos(m*2.4),b_+5*math.sqrt(m/16)*math.sin(m*2.4),1.3,'#f2a82e') for m in range(16)]
    return 'canal','braise',[l1,l2]
def souci():
    F=((180,176,40),(84,236,34),(276,226,35),(130,324,28),(240,322,28)); Q=[]; K=(('#5a9a5c','#8cc480','#f0fad0'),('#4e8c52','#7ab072','#e2f2c0'))
    def l1(c):
        Q.extend(pieds(c,F,w=5.5,col='#93b46c',k=.5)); [poils(c,q,18,5,'#f6fae0',1.1) for q in Q]
        for i,js in enumerate(((4,9,14,19,25),(12,18,25),(12,18,25),(18,),(18,))): alt(c,Q[i],js,62 if i==0 else 46,11,'lance',K,50,s0=1 if i%2 else -1,veins=2)
    def l2(c):
        for x,y,r in F: soleil(c,x,y,r,((18,1,.12,'#e0701e','#ff9e3a'),(14,.72,.12,'#ee8a2a','#ffb858'))); c.circ((x*S,y*S),r*.26*S,'#b8541a'); [boule(c,x+r*.23*math.sqrt(m/26)*math.cos(m*2.4),y+r*.23*math.sqrt(m/26)*math.sin(m*2.4),r*.05,'#ffb23e') for m in range(26)]
        for x,y in ((186,404),(66,352)):
            for i in range(8): a=45*i; P=[V(x,y)+unit(r_(a+g*70))*(4+g*13) for g in LS(0,1,10)]; c.line(s3(P),'#a8804a' if i%2 else '#c8a468',4); c.line(s3(P[4:]),'#e8cc94',1.4)
    return 'ville','ete',[l1,l2]
def laitrude():
    F=((180,146,23),(120,196,20),(242,188,20),(84,264,18),(286,256,18)); Q=[]; K=(('#2f7a5a','#4f9e74','#e0f4cc'),('#286c50','#428a62','#d0e8bc'))
    def l1(c):
        q=tige(c,(B0,(176,380),(182,250)),10,6,'#8f9a7a'); Q.append(q)
        for x,y,r in F: Q.append(tige(c,((182,262),((182+x)/2+(x-182)*.2,(262+y)/2+16),(x,y+r*.6)),4,3,'#8f9a7a'))
        for n,(j,s_,l) in enumerate(((1,-1,118),(2,1,118),(8,-1,112),(11,1,108),(18,-1,96),(21,1,92),(28,-1,70),(31,1,66),(36,-1,50))): p=q[j]; [petale(c,p,-90+s_*z,20,11,K[0][0],K[0][1],'ovale') for z in (120,150)]; piquante(c,p,-90+s_*(64-j*.4),l,l*.24,K[n%2],s_*.22,'cirse','#fff6cc',5)
    def l2(c):
        for x,y,r in F: feuille(c,(x,y+r*1.0),-90,r*.95,r*.42,'ovale','#3f7a56','#5f9a72','#cfe8b8',veins=0); soleil(c,x,y,r,JAUNE)
        for x,y in ((206,226),(150,240)): feuille(c,(x,y),-90,20,8,'goutte','#3f7a56','#6aa87c','#d8f0c4',veins=0); aigrette(c,x,y-20,11)
    return 'ville','hiver',[l1,l2]
def moutardec():
    F=((180,136),(94,206),(268,198)); Q=[]; K=(('#4a9054','#78b872','#e6f8c4'),('#3f8249','#66a462','#d8eeb4'))
    def l1(c):
        Q.extend(pieds(c,F,w=7,col='#94ac5c',k=.4)); [poils(c,q,18,6,'#f6faea',1.2) for q in Q]
        for i,j,s_,l in ((0,2,-1,124),(0,4,1,122),(0,11,-1,96),(0,13,1,92),(1,20,-1,58),(2,20,1,58),(0,22,-1,52)): feuille(c,Q[i][j],-90+s_*66,l,l*.34,'laiteron',*K[j%2],veins=3,cv=-s_*.2,crn=0)
    def l2(c):
        for i,q in enumerate(Q):
            for n,j in enumerate(range(20 if i==0 else 25,34,3)): s_=1 if n%2 else -1; silique(c,q[j],di(q,j)+s_*34,46 if i==0 else 38,3.4,('#6a9a4a','#9cc46c','#e4f4b4'),4,.34,False)
            x,y=q[39]; N=12 if i==0 else 9; R=30 if i==0 else 25
            for m in range(N): a=x+R*math.sqrt((m+.5)/N)*math.cos(m*2.4); b_=y+R*.7*math.sqrt((m+.5)/N)*math.sin(m*2.4); c.line(s3([(x,y+10),(a,b_)]),'#94ac5c',1.7); moutarde(c,a,b_,11.5 if m>3 else 7,m*20)
    return 'colline','aube',[l1,l2]
def saponaire():
    F=((180,140,1.15),(98,210,.95),(264,202,.95)); Q=[]; K=(('#4a8f68','#78b68a','#e6f8d8'),('#3f805a','#66a276','#d8eec8'))
    def l1(c): 
        Q.extend(pieds(c,F,w=7,col='#a0808a',k=.4,e=14)); paires(c,Q[0],(3,9,15,21,27),74,17,'ovale',K,60,.09,.14,2,veins=0); [paires(c,Q[i],(16,24),52,12,'ovale',K,56,veins=0) for i in (1,2)]
        [nerv(c,Q[0][j],di(Q[0],j)+s_*(60-n*2),74*(1-.09*n),15*(1-.09*n),s_*.14,'ovale','#e0f4cc',(-.45,.45),1.2) for n,j in enumerate((3,9,15,21,27)) for s_ in (-1,1)]
    def l2(c):
        for x,y,k in F:
            E=[(x+40*k*math.sqrt((i+.4)/9)*math.cos(i*2.4),y+28*k*math.sqrt((i+.4)/9)*math.sin(i*2.4)) for i in range(9)]
            for a,b_ in E: feuille(c,(a+(x-a)*.5,b_+26*k),math.degrees(math.atan2(b_-(b_+26*k),(a-x)*.5)),25*k,4.4*k,'ovale','#8a9a6a','#b8c48e','#eef4d0',veins=0)
            for n,(a,b_) in enumerate(sorted(E,key=lambda e:e[1])): fleur5(c,a,b_,17*k,.36,'#e8a8c8','#fde0ee',n*25,co='#d880ac',cr=.13)
    return 'ville','nuit',[l1,l2]
def silenf():
    F=((180,150,30,0),(96,206,27,-12),(262,196,27,12),(56,296,22,-14),(306,288,22,14),(138,300,22,-6),(226,296,22,8)); Q=[]; K=(('#5a9a8c','#88c0ac','#eafaf0'),('#4e8c7c','#76ac98','#dcf0e4'))
    def l1(c):
        for x,y,r,o in F: Q.append(tige(c,(B0,(180+(x-180)*.5,(y+522)/2-10),(x,y-r*.9)),4.6,2.4,'#84b0a0'))
        [paires(c,Q[i],js,l,l*.24,'lance',K,56,veins=0) for i,js,l in ((0,(3,9,15,21),70),(1,(16,24),46),(2,(16,24),46),(5,(20,),36),(6,(20,),36))]
    def l2(c):
        for n,(x,y,r,o) in enumerate(F):
            a=90-o; p=V(x,y-r*.95)
            for i in range(5): z=(i-2)*30; e=rep(p,a,r*2.1,0,r*1.6,(i-2)*r*.20); [petale(c,e,a-z*1.15+d,r*1.25,r*.24,'#e4e6f4','#ffffff','petale') for d in (-11,11)]
            feuille(c,p,a,r*1.95,r*.74,'ovale','#b88a9e','#dcb8c4','#f8e4e8',veins=0,lw=1); [c.line(s3([rep(p,a,r*1.95,0,u*r*1.95,v*r*.72*math.sin(math.pi*u)**.7) for u in LS(.06,.92,14)]),'#8a4a66',1.4,.8) for v in (-.72,-.36,0,.36,.72)]; [c.line(s3([rep(p,a,r,0,r*u,-r*.5),rep(p,a,r,0,r*(u+.14),0),rep(p,a,r,0,r*u,r*.5)]),'#8a4a66',1,.5) for u in (.7,1.1)]
            [c.line(s3([rep(p,a,r,0,r*1.8,0),rep(p,a,r,0,r*2.5,v*r)]),'#ffffff',1.4) for v in (-.2,0,.2)]
    return 'colline','crepuscule',[l1,l2]
def pervenche():
    Q=[]; K=(('#2a6a4c','#4a9068','#c8ecc0'),('#235c42','#3c7c58','#b8dcb0'))
    def l1(c):
        for P in (((180,520),(60,500),(34,370)),((180,520),(300,500),(328,364)),((176,520),(110,400),(96,220)),((184,520),(256,400),(270,214)),((180,520),(176,380),(184,160))): Q.append(tige(c,P,5,3.2,'#8fae6a'))
        for i,q in enumerate(Q): paires(c,q,(6,13,20,27,34,39) if i>1 else (14,22,30,38),52,19,'ovale',K,56,.05,.12,1,veins=4)
    def l2(c):
        for x,y,r,o,i,j in ((184,190,34,0,4,30),(110,254,31,20,2,28),(262,246,31,-16,3,28),(64,380,26,10,0,28),(300,372,26,30,1,28),(186,330,29,40,4,16)):
            for z in range(5): a=-90+72*z+o; feuille(c,(x,y),a,r,r*.44,'tronque','#5a55b8','#8c86ec','#c8c4ff',veins=0); feuille(c,rep((x,y),a,r,0,r*.55,0),a+38,r*.62,r*.30,'petale','#6a64c8','#9a94f4','#c8c4ff',veins=0)
            c.fill(s3([V(x,y)+unit(r_(-54+72*z+o))*r*.24 for z in range(5)]),'#ffffff'); c.circ((x*S,y*S),r*.10*S,'#4a3a8a')
    return 'canal','nuit',[l1,l2]
def muscari():
    F=((180,150,1.15),(98,220,.9),(264,212,.92)); K=(('#4a8f62','#76b684','#e4f8cc'),('#3f8054','#62a26e','#d4ecbc'))
    def l1(c):
        for n,(a,l,v) in enumerate(((-162,190,.6),(-18,190,-.6),(-138,210,.5),(-42,210,-.5),(-116,180,.2),(-64,180,-.2))): feuille(c,B0,a,l,8.5,'epee',*K[n%2],veins=0,cv=v)
    def l2(c):
        for x,y,k in F:
            q=tige(c,(B0,(180+(x-180)*.4,(y+522)/2),(x,y)),6*k,4.4*k,'#8a7a8a')
            for n,j in enumerate(range(17,34,2)):
                for s_ in (-1,1): p=q[j]+[0,(2 if s_>0 else -3)*k]; e=p+V(s_*(24-n*1.0)*k,-2*k); c.line(s3([p,e]),'#7a5a9a',1.8); feuille(c,p+(e-p)*.75,20 if s_>0 else 160,15*k,5.4*k,'spatule','#7a6240','#a88c5a','#e4d4a4',veins=0); c.circ((*s3(p+(e-p)*.75+unit(r_(20 if s_>0 else 160))*14*k),),2.2*k*S,'#f0ecc0')
            for m in range(20): a=-90+((m*37)%130-65); p=q[int(33+m%7)]; L=(22+(m*13)%18)*k; e=p+unit(r_(a))*L; c.line(s3([p,e]),'#5a3ab8',2); petale(c,e-unit(r_(a))*3,a,10*k,4*k,'#5a48d0','#9a86ff','goutte')
    return 'colline','crepuscule',[l1,l2]
def melilot():
    F=((180,120,1.1),(104,170,.95),(258,162,.95),(60,250,.8),(304,242,.8)); Q=[]; K=(('#4f9468','#80bc8c','#eefad8'),('#438258','#6ca678','#e0f0c8'))
    def l1(c):
        Q.extend(pieds(c,F,w=6,col='#8faf6e',k=.42))
        for i,j,s_,l in ((0,4,-1,30),(0,9,1,30),(0,14,-1,28),(0,19,1,26),(1,16,-1,24),(2,16,1,24),(1,22,1,20),(2,22,-1,20),(3,22,-1,20),(4,22,1,20)): p=Q[i][j]; e=p+unit(r_(-90+s_*58))*l; trefle(c,e,-90+s_*50,l,l*.32,K[j%2],p,ec=78,kind='ovale',crn=.14,k=7,veins=2)
    def l2(c):
        for i,(x,y,k) in enumerate(F):
            q=Q[i]
            for n,j in enumerate(range(24,40)):
                for s_ in (-1,1): p=q[j]; w=k*(1.08-.03*n); e=p+V(s_*7*w,3*w); pois(c,e[0],e[1],9.6*w,(28 if s_>0 else 152)+n*s_*-2,('#e8b428','#ffdc56'),('#f4c83e','#ffec90'))
        for x0,j0,s_ in ((0,20,1),(0,17,-1)):
            p=Q[0][j0]; e=p+V(s_*58,-62); q=tige(c,(p,(p+e)/2+[s_*10,10],e),2.6,2,'#8faf6e'); [pois(c,*(q[j]+[z*6,2]),8,30 if z>0 else 150,('#e8b428','#ffdc56'),('#f4c83e','#ffec90')) for j in range(16,40,3) for z in (-1,1)]
    return 'canal','braise',[l1,l2]
def prelechamp():
    ST=((82,524,72,262,.8),(276,524,290,254,.82),(180,524,180,150,1.15))
    def mk(st):
        x0,y0,x,y,k=st
        def f(c):
            q=tige(c,((x0,y0),((x0+x)/2+3,(y0+y)/2),(x,y)),6*k,3*k,'#6aa86a')
            for i in range(11):
                j=int(6+i*3.2); j=min(j,39); p=q[j]; L=(76-i*6.2)*k
                for m,z in enumerate((-78,-62,-46,-30,30,46,62,78)): a=di(q,j)+z; e=p+unit(r_(a))*L*(1 if abs(z)>40 else .8); P=bez(p,(p+e)/2+V(0,8*k),e,LS(0,1,12)); c.fill(s3(taper(P,2.5,1)),'#5a9e62' if m%2 else '#86c47e'); [c.circ((*s3(P[g]),),1.2*S,'#cfe8b0') for g in (4,8)]
                n_=unit(r_(di(q,j)+90)); c.line(s3([p-n_*4*k,p+n_*4*k]),'#3a4a34',3)
        return f
    def fert(c):
        for x,y in ((126,372),(232,380)):
            q=tige(c,((x,522),(x+2,450),(x,y)),7,6,'#dcb48e')
            for j in (8,18,28): p=q[j]; [c.fill(s3([p+[z*2.4-1.6,0],p+[z*2.4+1.6,0],p+[z*3.6,-13]]),'#6a4030') for z in (-1.6,-.5,.5,1.6)]
            feuille(c,(x,y+3),-90,42,9.5,'ovale','#a8764a','#d0a070','#f0d4a8',veins=0); [c.circ((*s3((x+(g-1)*(6-abs(r-3))+ (r%2)*1.5,y-3-r*5.4)),),1.9*S,'#f0d8ae' if (r+g)%2 else '#8a5a38') for r in range(7) for g in range(3)]
    return 'canal','hiver',[mk(ST[0]),mk(ST[1]),mk(ST[2]),fert]
def scolopendre():
    b=V(180,452); K=(('#2f8a52','#5cb46c','#d8f8bc'),('#287a48','#4a9e5c','#c8ecac'))
    def fr(c,a,L,R,cv,n,sor=False):
        P=[rep(b,a,L,cv,u,0) for u in LS(0,L*.16,8)]; c.line(s3(P),'#7a4a3a',4); p=rep(b,a,L,cv,L*.13,0); a2=a+math.degrees(cv*.13); feuille(c,p,a2,L*.87,R,'lance',*K[n%2],veins=0,cv=cv*.87,crn=.09,k=9,lw=2.6)
        if sor: [c.line(s3([rep(p,a2,L*.87,cv*.87,L*.87*u,v*R*.22),rep(p,a2,L*.87,cv*.87,L*.87*(u+.035),v*R*.68*math.sin(math.pi*min(1,u+.12)))]),'#a8682e',3) for u in LS(.18,.78,15) for v in (-1,1)]
    def l0(c): c.fill(s3(chaikin([(120,450),(150,440),(182,444),(218,439),(242,449),(212,460),(180,456),(148,462)],2)),'#5a3448')
    def l1(c): [fr(c,*v,n) for n,v in enumerate(((-178,170,17,-.7),(-2,170,17,.7),(-140,226,20,-.6),(-40,226,20,.6),(150,96,12,-.3),(30,96,12,.3)))]
    def l2(c): [fr(c,*v,n,n<2) for n,v in enumerate(((-160,216,20,-.75),(-20,216,20,.75),(-118,290,22,-.55),(-62,290,22,.55),(-91,322,23,.12)))]
    return 'mur','crepuscule',[l0,l1,l2]
def ceterach():
    b=V(180,446); K=(('#4a8a5e','#74b27e','#e4f6cc'),('#3f7c52','#629e6c','#d4e8bc')); D=(('#a8662e','#d09450','#f4d09a'),('#94562a','#bc8040','#e8c088'))
    def fr(c,a,L,R,cv,n,dos=False):
        C_=D if dos else K; P=[rep(b,a,L,cv,u,0) for u in LS(0,L,40)]
        for m in range(19):
            u=.10+.86*m/18; s_=1 if m%2 else -1; w=math.sin(math.pi*(.14+.80*u))**.7; p=rep(b,a,L,cv,L*u,0); d=a+math.degrees(cv*u)
            feuille(c,p-unit(r_(d+s_*78))*3,d+s_*78,R*w,R*.52*w,'spatule',*C_[(m//2+n)%2],veins=0)
            if dos: [c.circ((*s3(rep(p,d+s_*78,R,0,R*w*g,h*R*.2)),),1.4*S,'#f0d0a0') for g in (.35,.6,.8) for h in (-1,1)]
        c.fill(s3(taper(np.array(P),5,2.4)),C_[0][0])
    def l0(c): c.fill(s3(chaikin([(120,446),(150,436),(182,440),(218,435),(242,445),(212,456),(180,452),(148,458)],2)),'#5a3448')
    def l1(c): [fr(c,*v,n,n in(1,)) for n,v in enumerate(((-176,150,26,-.6),(-4,150,26,.6),(-146,196,30,-.6),(-34,196,30,.6)))]
    def l2(c): [fr(c,*v,n,n==4) for n,v in enumerate(((160,110,22,-.5),(20,110,22,.5),(-122,236,32,-.5),(-58,236,32,.5),(-94,262,34,.1)))]
    return 'mur','aube',[l0,l1,l2]
def fragon():
    Q=[]; K=(('#1f6048','#3a8866','#b8e4c0'),('#1a543e','#2f7454','#a8d4b0'))
    def l1(c):
        for P,w in ((((180,524),(176,400),(184,130)),8),(((178,470),(120,400),(84,210)),6),(((182,460),(240,390),(280,200)),6),(((180,400),(140,320),(126,180)),5),(((182,390),(224,310),(232,176)),5),(((178,500),(90,470),(44,330)),5),(((182,500),(270,470),(318,322)),5)): Q.append(tige(c,P,w,w*.5,'#3f7a56'))
    def l2(c):
        for i,q in enumerate(Q):
            for n,j in enumerate(range(12 if i else 14,40,4)): s_=1 if n%2 else -1; a=di(q,j)+s_*44; feuille(c,q[j],a,36,12.6,'ovale',*K[(n+i)%2],veins=2); e=q[j]+unit(r_(a))*35; c.line(s3([e,e+unit(r_(a))*6]),'#e8f0c0',1.8)
            feuille(c,q[39],di(q,39),34,11,'ovale',*K[1],veins=2)
    def l3(c):
        for i,js in ((0,(18,26,34)),(1,(16,28)),(2,(20,32)),(3,(28,)),(4,(20,36)),(5,(20,32)),(6,(16,28))):
            for j in js: n=(j-(14 if i==0 else 12))//4; p=Q[i][j]+unit(r_(di(Q[i],j)+(34 if j%8 else -34)))*22; boule(c,p[0],p[1],9.6,'#d02a2e','#ffd8d0'); c.circ((*s3(p+[2,5]),),1.3*S,'#5a1418')
    return 'canal','braise',[l1,l2,l3]
def aubepine():
    Q=[]; BR='#7a6058'; K=(('#3f8a50','#68b268','#dcf6bc'),('#357c46','#569e58','#ccecac'))
    def l1(c):
        for P,w in ((((186,524),(160,400),(196,300),(180,140)),11),(((178,440),(110,380),(84,300),(66,210)),7),(((184,410),(250,350),(276,280),(300,196)),7),(((184,320),(136,270),(126,220),(118,150)),5.4),(((188,300),(230,250),(240,200),(244,140)),5.4)): q=tige(c,P,w,w*.4,BR); Q.append(q); [c.fill(s3(taper(np.array([q[j],q[j]+unit(r_(di(q,j)+s_*78))*20]),4,.4)),BR) for j,s_ in ((8,1),(17,-1),(28,1))]
    def l2(c): [feuille(c,q[j]+unit(r_(di(q,j)+s_*60))*8,di(q,j)+s_*60,36,21,'lobe3',*K[(i+j)%2],veins=2,pet=q[j],pc='#93b06c') for i,q in enumerate(Q) for j in range(10 if i else 8,40,7) for s_ in (-1,1)]
    def l3(c):
        for x,y,r in ((180,150,30),(66,214,26),(300,200,26)): plateau(c,x,y,r,11,'#ffffff','#f4eef6','#e88a9a','#9ab87a',.7)
        for i,js in ((1,(20,)),(2,(20,)),(3,(37,)),(4,(37,)),(0,(20,))):
            for j in js:
                p=Q[i][j]
                for z in range(5): a=20+z*35; e=p+unit(r_(a))*(22+z%2*7); c.line(s3([p,e]),'#a8605a',1.8); boule(c,e[0],e[1],7.6,'#c42a34' if z%2 else '#dc4a40','#ffe0d8'); c.circ((*s3(e+[0,6]),),1.7*S,'#5a1c20')
    return 'colline','aube',[l1,l2,l3]
def eglantier():
    Q=[]; K=(('#4a9054','#78b872','#e6f8c4'),('#3f8249','#66a462','#d8eeb4')); T_='#a06a58'
    def l1(c):
        for P,w in (((( 190,524),(120,400),(60,300),(70,170)),7),(((184,524),(200,380),(170,260),(196,120)),7.6),(((190,500),(260,420),(320,330),(300,190)),6.6),(((176,470),(100,460),(50,430),(36,372)),5)): q=tige(c,P,w,w*.5,T_); Q.append(q); [c.fill(s3([q[j]+unit(r_(di(q,j)))*4,q[j]-unit(r_(di(q,j)))*4,q[j]+unit(r_(di(q,j)+s_*100))*11]),'#c8785a') for j,s_ in ((5,1),(12,-1),(19,1),(26,-1),(33,1))]
        for i,j,s_ in ((0,9,-1),(0,17,1),(0,25,-1),(0,33,1),(1,8,1),(1,16,-1),(1,24,1),(1,32,-1),(2,12,-1),(2,20,1),(2,29,-1),(3,22,-1),(3,36,-1)): pinnee(c,Q[i][j],di(Q[i],j)+s_*58,56,3,17,*K[j%2],kind='ovale',cv=s_*.2,ratio=.56,tk=1.2,crn=.14,k=7)
    def l2(c):
        for x,y,r,o in ((196,128,36,0),(74,186,33,20),(298,204,33,-14),(172,270,30,30)):
            for z in range(5): feuille(c,V(x,y)+unit(r_(-90+72*z+o))*r,90+72*z+o,r,r*.64,'coeur','#f6b8cc','#ffd6e2','#f2a8c0',veins=0)
            c.circ((x*S,y*S),r*.30*S,'#fffbe4'); [(c.line(s3([(x,y),(x+r*.42*math.cos(t),y+r*.42*math.sin(t))]),'#fff0b0',1.2),c.circ(((x+r*.42*math.cos(t))*S,(y+r*.42*math.sin(t))*S),1.9*S,'#e8ac2e')) for t in LS(0,6.28,17)[:-1]]; c.circ((x*S,y*S),r*.11*S,'#c8d06a')
        for x,y,a in ((252,330,80),(280,356,100),(104,372,96),(126,392,80),(228,214,70)): c.line(s3([(x,y-14),(x,y)]),T_,2.4); feuille(c,(x,y-3),a,28,8.6,'goutte','#cc3a26','#ee6a3e','#ffb89a',veins=0); [c.line(s3([V(x,y)+unit(r_(a))*24,V(x,y)+unit(r_(a+z))*34]),'#5a3a2a',1.8) for z in (-22,0,22)]
    return 'colline','crepuscule',[l1,l2]
def fusain():
    Q=[]; BR='#5f8a5a'; K=(('#3f8a5c','#6cb478','#dcf6c4'),('#a04a4e','#cc7a66','#f8d0b0'),('#4a945e','#7cbc7e','#e4f8cc'))
    def l1(c):
        for P,w in ((((184,524),(170,400),(190,280),(180,140)),8.6),(((178,440),(110,390),(88,310),(72,220)),6),(((184,420),(250,370),(274,290),(294,206)),6)): q=tige(c,P,w,w*.42,BR); c.line(s3(q-[1.4,0]),'#a8d094',1.4); Q.append(q)
        for i,js in ((0,(6,14,22,30,38)),(1,(12,21,30,38)),(2,(12,21,30,38))): [feuille(c,Q[i][j],di(Q[i],j)+s_*58,60-n*4,18-n,'ovale',*K[(n+i+(s_>0))%3],veins=3,crn=.05,k=9) for n,j in enumerate(js) for s_ in (-1,1)]
    def fr(c,x,y,r):
        for z in range(4): a=45+90*z; feuille(c,(x,y),a,r,r*.56,'tronque','#c43a7a','#f07ab0','#ffc0dc',veins=0)
        for z in range(4): a=90*z+90; p=V(x,y)+unit(r_(a))*r*.62; boule(c,p[0],p[1],r*.27,'#ee7a1e','#ffe4c0')
        c.circ((x*S,y*S),r*.16*S,'#a02a62')
    def l2(c):
        for i,j,D_ in ((0,18,((-34,48),(-2,62),(34,46))),(0,34,((-28,42),(26,46))),(1,24,((-26,44),(12,56))),(1,38,((-14,40),)),(2,24,((-14,54),(26,44))),(2,38,((12,40),))):
            for dx,dy in D_: p=Q[i][j]; e=p+V(dx,dy); tige(c,(p,(p+e)/2+V(dx*.2,-6),e),2.2,1.8,'#a8b86a'); fr(c,e[0],e[1],17)
    return 'colline','nuit',[l1,l2]
def chevrefeuille():
    Q=[]; K=(('#3f8a62','#6cb284','#dcf6d0'),('#357c56','#569e70','#ccecc0'))
    def l1(c):
        Q.append(tige(c,((70,524),(20,360),(270,330),(176,170)),6,3.4,'#a07a5e')); Q.append(tige(c,((290,524),(350,400),(110,350),(90,226)),5.4,3,'#b08a6a')); Q.append(tige(c,((214,350),(290,320),(300,270),(280,230)),4,2.8,'#a07a5e'))
        for i,js in ((0,(5,12,19,26,33)),(1,(6,13,20,27,34)),(2,(18,30))): [feuille(c,Q[i][j],di(Q[i],j)+s_*60,46,17,'ovale',*K[(n+(s_>0))%2],veins=3) for n,j in enumerate(js) for s_ in (-1,1)]
    def tete(c,x,y,k,n0=0):
        [feuille(c,(x,y+8*k),90-s_*70,34*k,15*k,'ovale',*K[0],veins=2) for s_ in (-1,1)]
        for n,a in enumerate((-178,-2,-156,-24,-134,-46)):
            s_=1 if a>-90 else -1; L=46*k; P=[rep((x,y),a,L,s_*.35,u,0) for u in LS(0,L,14)]; c.fill(s3(taper(np.array(P),4*k,8*k)),'#f0d48a' if n%2 else '#fbe8b8'); e=P[-1]; d=a+math.degrees(s_*.35); petale(c,e-unit(r_(d))*4,d-s_*40,22*k,8*k,'#f0d08a','#fff0c8','petale'); petale(c,e-unit(r_(d))*4,d+s_*62,20*k,3.6*k,'#e8bc6a','#fbdc9a','spatule'); [c.line(s3([e,e+unit(r_(d+s_*z))*24*k]),'#fffbe0',1.4) for z in (-8,8,24)]; [c.circ((*s3(e+unit(r_(d+s_*z))*24*k),),1.8*S,'#d8943a') for z in (-8,8,24)]
        for a in (-118,-104,-90,-76,-62): petale(c,(x,y),a,36*k,5.4*k,'#c0506e','#ec90a0','spatule')
    def l2(c): tete(c,176,176,1.15); tete(c,92,234,.92); tete(c,280,236,.92)
    def l3(c):
        for x,y in ((226,408),(116,424)): [boule(c,x+12*math.cos(z*2.4)*math.sqrt(z/6),y+9*math.sin(z*2.4)*math.sqrt(z/6),6.6,'#c82a30' if z%2 else '#e04a3e','#ffe0d8') for z in range(7)]
    return 'canal','nuit',[l1,l2,l3]
def oseille():
    E=((180,116,1.1),(108,176,.9),(254,168,.9)); Q=[]; K=(('#3f9048','#70bc62','#e4fab8'),('#35823f','#5ca652','#d4eea8'))
    def l1(c):
        for n,(x,y,a,l) in enumerate(((70,430,-150,96),(290,430,-30,96),(108,380,-124,104),(252,380,-56,104),(150,400,-104,110),(214,400,-76,110))): feuille(c,(x,y),a,l,l*.30,'fleche',*K[n%2],veins=3,pet=(180+(x-180)*.2,520),pc='#b88a62')
    def l2(c):
        for x,y,k in E:
            q=tige(c,(B0,(180+(x-180)*.4,(y+522)/2),(x,y)),5.6*k,2.6*k,'#b06a5a'); Q.append(q); feuille(c,q[13],di(q,13)+(34 if x<=180 else -34),52*k,12*k,'fleche',*K[0],veins=0)
            for n,j in enumerate(range(19,39,2)):
                s_=1 if n%2 else -1; e=q[j]+unit(r_(di(q,j)+s_*30))*(46-n*3.4)*k; c.line(s3([q[j],e]),'#b06a5a',1.8)
                for m,u in enumerate(LS(.3,1.05,8)): p=q[j]+(e-q[j])*u+unit(m*2.4)*3.6*k; petale(c,p,30*m,6.4*k,4*k,('#d8605a','#f0a080')[m%2],('#f4a898','#ffd4b4')[m%2],'coeur')
    return 'colline','ete',[l1,l2]
def benoite():
    F=((180,150,23),(98,208,21),(262,200,21),(62,300,18),(304,292,18)); Q=[]; K=(('#3f8a54','#68b072','#dcf6c8'),('#357c4a','#569c62','#ccecb8'))
    def feu(c,p,a,L,k):
        e=p+unit(r_(a))*L; tige(c,(p,(p+e)/2+[0,5],e),3,2.4,'#8faa66'); [feuille(c,p+(e-p)*u,a+s_*70,L*.22,L*.10,'ovale',*K[k],veins=0,crn=.2,k=4) for u in (.35,.6) for s_ in (-1,1)]; folioles(c,e,a,L*.62,L*.26,3,72,'ovale',K[k],.9,veins=2,crn=.24,k=6)
    def l1(c):
        Q.extend(pieds(c,F,w=5,col='#9a9a66',k=.46)); [feu(c,V(180,520),a,l,n%2) for n,(a,l) in enumerate(((-168,86),(-12,86),(-138,92),(-42,92)))]; [folioles(c,Q[i][j],-90+s_*52,40,12,3,56,'ovale',K[j%2],.9,veins=1,crn=.2,k=5) for i,j,s_ in ((0,12,-1),(0,20,1),(1,20,-1),(2,20,1),(3,24,-1),(4,24,1))]
    def l2(c):
        for x,y,r in F[:3]: [petale(c,(x,y),-54+72*z,r*1.15,r*.30,'#5f9a5a','#90c07a','lance') for z in range(5)]; fleur5(c,x,y,r,.50,'#e8b428','#ffe05a',co='#c8d06a',cr=.24); [c.circ(((x+r*.38*math.cos(t))*S,(y+r*.38*math.sin(t))*S),1.6*S,'#c8881e') for t in LS(0,6.28,15)]
        for x,y,r in F[3:]+((206,270,17),):
            if y==270: tige(c,(Q[0][20],(200,320),(206,280)),2.6,2,'#9a9a66')
            for i in range(26): a=i*137.5; L=r*(1.2+.3*(i%2)); e=V(x,y)+unit(r_(a))*L; c.line(s3([(x,y),e,e+unit(r_(a+100))*4]),'#a84a4a' if i%2 else '#d07a62',1.6)
            boule(c,x,y,r*.62,'#8a4a3e','#e8b49a')
    return 'canal','hiver',[l1,l2]
def gui():
    Q=[]; K=(('#6a9a3e','#a4cc62','#f4fcc0'),('#5c8a36','#8eb654','#e6f0ac'))
    def l0(c): q=tige(c,((-10,470),(150,440),(372,486)),30,22,'#7a5e58'); [c.line(s3([q[j]+[0,-9+z],q[min(39,j+5)]+[0,-7+z]]),'#a08478',1.8) for j in range(2,36,5) for z in (0,8)]; tige(c,((60,462),(30,380),(6,330)),12,6,'#7a5e58')
    def br(c,p,a,L,n):
        e=p+unit(r_(a))*L; tige(c,(p,(p+e)/2,e),2.4+n*1.0,2+n*.8,'#94ac4a'); c.circ((*s3(e),),(1.6+n*.7)*S,'#a8c060')
        if n: [br(c,e,a+d,L*.78,n-1) for d in (-34,32)]
        else: Q.append((e,a))
    def l1(c): [br(c,V(182,440),a,84,3) for a in (-140,-114,-90,-66,-40)]
    def l2(c):
        for i,(e,a) in enumerate(Q): [feuille(c,e,a+d,36,6.4,'spatule',*K[i%2],veins=0,cv=.2 if d>0 else -.2) for d in (-30,30)]
    def l3(c): [boule(c,e[0]+z,e[1]+(2 if z else -5),6,'#f2f0dc','#ffffff') for i,(e,a) in enumerate(Q) if i%3==0 for z in (-5.4,5.4,0)]
    return 'colline','nuit',[l0,l1,l2,l3]
def jonquille():
    F=((180,156,46,0),(86,226,38,-14),(276,216,39,14)); K=(('#4a9468','#7cbe90','#ecfcdc'),('#3f845a','#68a87a','#dcf0cc'))
    def l1(c): [feuille(c,(180+d*3,524),a,l,8.5,'epee',*K[n%2],veins=0,cv=v) for n,(d,a,l,v) in enumerate(((-14,-122,250,.16),(14,-58,250,-.16),(-9,-108,300,.1),(9,-72,300,-.1),(-4,-98,250,0),(4,-82,250,0),(-12,-140,180,.3),(12,-40,180,-.3)))]
    def l2(c): [tige(c,((180+(x-180)*.12,522),(180+(x-180)*.4,(y+522)/2),(x,y+8)),6,5,'#84b476') for x,y,*_ in F]
    def l3(c):
        for x,y,r,o in F:
            [feuille(c,(x,y),-90+60*z+o,r,r*.30,'ovale','#f0d060' if z%2 else '#e8c44e','#fff09a','#fff8c8',veins=1) for z in range(6)]; t=LS(0,2*math.pi,121); q=r*.46*(1+.09*np.abs(np.sin(t*6))); c.fill(s3(np.stack([x+q*np.cos(t),y+q*np.sin(t)],1)),'#e89a1e'); q2=q*.88; c.fill(s3(np.stack([x+q2*np.cos(t),y+q2*np.sin(t)],1)),'#ffbe34'); c.circ((x*S,y*S),r*.27*S,'#c87a14'); [c.line(s3([(x,y),(x+r*.17*math.cos(z*1.05),y+r*.17*math.sin(z*1.05))]),'#ffe684',2.4) for z in range(6)]
    return 'canal','braise',[l1,l2,l3]
def perceneige():
    F=((104,262,.86,-1),(180,190,1.12,1),(262,250,.9,1),(60,344,.68,-1),(304,336,.7,1),(146,338,.72,-1),(224,344,.72,1)); K=(('#4f9484','#84c0ac','#ecfcf4'),('#438472','#70aa96','#dcf0e6'))
    def l1(c): [feuille(c,(180+d,524),a,l,7,'epee',*K[n%2],veins=0,cv=v) for n,(d,a,l,v) in enumerate(((-50,-108,170,0),(50,-72,170,0),(-24,-100,220,0),(24,-80,220,0),(-70,-120,140,.2),(70,-60,140,-.2),(-6,-94,190,0),(8,-86,190,0),(-38,-88,150,0),(40,-94,150,0)))]
    def l2(c):
        for x,y,k,s_ in F:
            x0=180+(x-180)*.62; q=bez3(V(x0,522),V(x0,y+60),V(x-s_*22*k,y-62*k),V(x,y-26*k),LS(0,1,40)); c.fill(s3(taper(q,4*k,2.4*k)),'#74b48a'); feuille(c,q[31],di(q,31)-s_*30,34*k,4*k,'lance','#8fc49a','#c0e4bc','#eefae4',veins=0); boule(c,x,y-20*k,5.6*k,'#4f9a62','#d8f4c8')
            for a,w in ((90,8),(104,7),(76,7)): feuille(c,(x,y-16*k),a,26*k,w*k,'spatule','#e4ecf0','#ffffff','#ffffff',veins=0); c.circ((*s3((x+(90-a)*.3*k,y+6*k)),),2.4*k*S,'#5aae62')
            for a in (58,122): feuille(c,(x,y-17*k),a,46*k,10.5*k,'spatule','#e2e6f6','#ffffff','#d4daf0',veins=0)
            feuille(c,(x,y-17*k),90,46*k,11*k,'spatule','#eceffa','#ffffff','#d8def2',veins=2)
    return 'canal','nuit',[l1,l2]
def irisjaune():
    F=((180,166,1.1),(98,240,.88),(268,232,.9)); K=(('#3f8a68','#6cb48a','#dcf8d8'),('#357a5a','#569c74','#ccecc8'))
    def l1(c): [feuille(c,(180+d,524),a,l,9.5,'epee',*K[n%2],veins=0,cv=v) for n,(d,a,l,v) in enumerate(((-44,-112,280,.06),(44,-68,280,-.06),(-26,-104,340,.04),(26,-76,340,-.04),(-8,-96,300,0),(10,-86,310,0),(-54,-124,200,.12),(54,-56,200,-.12)))]
    def l2(c): [tige(c,((180+(x-180)*.2,522),(180+(x-180)*.4,(y+522)/2),(x,y+10)),6*k,5*k,'#7fae76') for x,y,k in F]
    def l3(c):
        for x,y,k in F:
            feuille(c,(x,y+44*k),-90,40*k,8*k,'ovale','#5a9a6a','#8cc48c','#e0f4cc',veins=0); [feuille(c,(x,y+4),a,34*k,5.6*k,'spatule','#f0c23a','#ffe680','#fff4b0',veins=0) for a in (-108,-72,-90)]
            for a,s_ in ((168,-1),(12,1),(90,0)): feuille(c,(x,y),a,52*k,24*k,'spatule','#edb622','#ffde4e','#fff2a0',veins=3,cv=s_*.5); p=rep((x,y),a,52*k,s_*.5,27*k,0); [c.line(s3([p,p+unit(r_(a+math.degrees(s_*.3)+z))*10*k]),'#a8562a',1.6) for z in (-60,-30,0,30,60)]
            for a in (150,30,90): feuille(c,(x,y-2),a,26*k,6.4*k,'petale','#ffe884','#fff6c0','#fffbe0',veins=0)
        x,y=(142,330); feuille(c,(x,y),-90,44,8,'ovale','#5a9a6a','#8cc48c','#e0f4cc',veins=0); feuille(c,(x,y-26),-90,34,6,'goutte','#edb622','#ffde4e','#fff2a0',veins=0)
    return 'canal','nuit',[l1,l2,l3]
def salicaire():
    F=((180,116,1.15),(108,180,.95),(254,172,.95),(62,264,.78),(302,256,.78)); Q=[]; K=(('#4a8a5e','#7ab280','#e8f8d0'),('#3f7a50','#66a06c','#d8ecc0'))
    def l1(c): Q.extend(pieds(c,F,w=6,col='#a06a72',k=.42)); paires(c,Q[0],(3,8,13,18),66,10,'lance',K,56,.07,.1,2,veins=2); [paires(c,Q[i],js,44,7,'lance',K,50,veins=0) for i,js in ((1,(14,20)),(2,(14,20)),(3,(20,)),(4,(20,)))]
    def l2(c):
        for i,(x,y,k) in enumerate(F):
            for n,j in enumerate(range(21 if i==0 else 24,40)):
                w=k*(1.05-.035*n)
                for s_ in (-1,0,1):
                    p=Q[i][j]+V(s_*11*w,(n%2)*2); [petale(c,p,60*z+n*23,10.5*w,3*w,('#b83a94','#c84aa4')[n%2],'#f08cd0','petale') for z in range(6)]; c.circ((*s3(p),),1.9*w*S,'#ffe28a')
            petale(c,Q[i][39],-90,20*k,4*k,'#8a3a6a','#b86a94','lance')
    return 'canal','crepuscule',[l1,l2]
def raiponce():
    F=((180,120,1.12),(100,186,.95),(260,178,.95)); Q=[]; K=(('#4f9462','#80bc86','#ecfad4'),('#438252','#6ca672','#dcf0c4'))
    def l1(c): rosette(c,B0,82,13,'spatule',K,(-170,-146,-34,-10),.05,veins=0,crn=.05); Q.extend(pieds(c,F,w=4.6,col='#8fac72',k=.4)); [alt(c,Q[i],js,38,5,'lance',K,36,veins=0) for i,js in ((0,(6,11,16)),(1,(14,)),(2,(14,)))]
    def cl(c,p,a,r,n):
        e=p+unit(r_(a))*r*.5; [petale(c,p,a+z,r*.95,r*.07,'#6a9a5a','#9ac47e','lance') for z in (-70,70)]
        [feuille(c,e,-90+72*z+n*17,r,r*.30,'ovale','#8a7ad0','#c8bcf8','#eae4ff',veins=0) for z in range(5)]; c.circ((*s3(e),),r*.24*S,'#f4f0ff'); [c.line(s3([e,e+unit(r_(-90+120*z+n*30))*r*.34]),'#fff8d0',2) for z in range(3)]
    def l2(c):
        for i,(x,y,k) in enumerate(F):
            for n,j in enumerate(range(19 if i==0 else 23,39,4)): s_=1 if n%2 else -1; p=Q[i][j]; e=p+unit(r_(-90+s_*50))*(22-n)*k; c.line(s3([p,e]),'#8fac72',2.2); cl(c,e,-90+s_*40,(23-n*1.4)*k,n)
            cl(c,Q[i][39],-90,20*k,i)
    return 'colline','aube',[l1,l2]
RECETTES=plantes12.RECETTES; RECETTES.clear(); RECETTES.update({'anagallis-arvensis':mouronrouge,'smyrnium-olusatrum':maceron,'chaerophyllum-temulum':cerfpenche,'borrago-officinalis':bourrache,'echium-vulgare':viperinec,'glechoma-hederacea':lierreterre,'melissa-officinalis':melisse,'lamium-maculatum':lamiertache,'urtica-urens':ortiepetite,'leucanthemum-vulgare':marguerite,'matricaria-recutita':camvraie,'jacobaea-vulgaris':jacobee,'calendula-arvensis':souci,'sonchus-asper':laitrude,'sinapis-arvensis':moutardec,'saponaria-officinalis':saponaire,'silene-vulgaris':silenf,'vinca-major':pervenche,'muscari-comosum':muscari,'melilotus-officinalis':melilot,'equisetum-arvense':prelechamp,'asplenium-scolopendrium':scolopendre,'asplenium-ceterach':ceterach,'ruscus-aculeatus':fragon,'crataegus-monogyna':aubepine,'rosa-canina':eglantier,'euonymus-europaeus':fusain,'lonicera-periclymenum':chevrefeuille,'rumex-acetosa':oseille,'geum-urbanum':benoite,'viscum-album':gui,'narcissus-pseudonarcissus':jonquille,'galanthus-nivalis':perceneige,'iris-pseudacorus':irisjaune,'lythrum-salicaria':salicaire,'campanula-rapunculus':raiponce})
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p: print(p.map(rendre,sys.argv[1:] or list(RECETTES),chunksize=1))
