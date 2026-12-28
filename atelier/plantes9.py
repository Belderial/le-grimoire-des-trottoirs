"""Sixieme lot : communes, suite (142 a 162)."""
from plantes8 import *
import plantes8
def ailes(c,x,y,k,ca,cb,a=0):
    """papillon de papier"""
    for s_ in (-1,1): feuille(c,(x-3*k*math.sin(r_(a)),y+3*k*math.cos(r_(a))),-90+a+s_*122,17*k,8.6*k,'petale',mix(ca,'#3a1c30',.18),ca,'#fff4d8',veins=2); feuille(c,(x,y),-90+a+s_*56,25*k,11.5*k,'spatule',ca,cb,'#fff4d8',veins=3); e=np.array([x,y])+unit(r_(-90+a+s_*56))*19*k; c.circ((e[0]*S,e[1]*S),2.6*k*S,'#fff4d8',.95)
    feuille(c,(x-10*k*math.sin(r_(a)),y+10*k*math.cos(r_(a))),-90+a,21*k,2.4*k,'ovale','#3a2436','#5a3a4e','#5a3a4e',veins=0); [c.line(s3([(x+9*k*math.sin(r_(a)),y-9*k*math.cos(r_(a))),(x+18*k*math.sin(r_(a+s_*22)),y-18*k*math.cos(r_(a+s_*22)))]),'#3a2436',1.5) for s_ in (-1,1)]
PTS['trois']=[(0,0),(-.09,.20),(-.05,.48),(.10,.76),(.32,1),(.37,.62),(.47,.45),(.64,.42),(.84,.20),(1,0)]
def genet():
    Q=[]; COL=('#3f8a5a','#5aa56e','#4a9464')
    def l1(c):
        for n,(x0,mx,my,x,y) in enumerate(((172,70,330,44,236),(174,110,320,92,160),(178,150,300,140,120),(182,200,300,206,112),(186,250,320,262,150),(188,300,340,318,226),(176,130,360,70,330),(186,240,370,300,322),(180,176,330,176,190))):
            q=tige(c,((x0,524),(mx,my),(x,y)),5.4,2.6,COL[n%3]); c.line(s3(q-[1,0]),'#a4dab0',1.1); Q.append(q)
            for j,s_ in ((14,1),(22,-1)): e=q[j]+unit(r_(di(q,j)+s_*20))*46; tige(c,(q[j],(q[j]+e)/2+[s_*2,0],e),2.8,1.8,COL[(n+1)%3])
        [feuille(c,Q[i][j],di(Q[i],j)+a,20,3.4,'lance','#5aa56e','#86c892','#d8f4d0',veins=0) for i,j,a in ((0,10,40),(3,12,-40),(5,10,-40),(6,14,40),(7,16,-40),(8,14,36))]
    def l2(c):
        for n,q in enumerate(Q[:6]+Q[8:]):
            for k,j in enumerate((24,29,34,39)): s_=1 if (k+n)%2 else -1; a=di(q,j)+s_*42; e=q[j]+unit(r_(a))*12; c.line(s3([q[j],e]),'#5aa56e',1.8); pois(c,e[0],e[1],17-k*1.8,a-s_*8,('#eeb422','#ffd84e'),('#f6c838','#ffe47c'),'#d98a1a')
    def l3(c): [feuille(c,(x,y),a,34,4.6,'ovale','#4a3a34','#6a5648','#9a8470',veins=3) for x,y,a in ((66,352,74),(82,346,96),(292,344,84),(306,340,104))]
    return 'colline','braise',[l1,l2,l3]
def vierge():
    K=(('#a8283a','#cf4448','#f6b8a0'),('#8f2238','#b93844','#f0a898'),('#c05a34','#de7e48','#ffd8a8'),('#3f7a4e','#5c9a62','#cfe8b0')); Q=[]; BR='#8a5a52'
    def l1(c):
        for P,w in ((((120,524),(60,380),(150,280),(100,130)),6),(((130,520),(180,400),(230,320),(250,150)),6),(((200,524),(280,430),(300,330),(318,240)),5),(((150,330),(180,250),(170,180),(186,110)),4)): Q.append(tige(c,P,w,w*.45,BR))
        for i,j,s_ in ((0,16,-1),(0,27,1),(1,18,1),(1,28,-1),(2,16,-1),(2,28,1),(3,20,1)):
            p=Q[i][j]; a=di(Q[i],j)+s_*70
            for d in (-34,0,34): e=p+unit(r_(a+d))*26; c.line(s3([p,p+unit(r_(a))*12,e]),BR,1.8); c.circ((e[0]*S,e[1]*S),3*S,'#d8a88a')
    def l2(c):
        for n,(i,j,s_,l,k) in enumerate(((0,4,-1,58,3),(0,9,1,62,0),(0,20,-1,60,1),(0,32,1,54,0),(0,39,-1,46,2),(1,7,1,60,1),(1,14,-1,58,2),(1,23,1,58,0),(1,34,1,52,1),(1,39,1,42,3),(2,8,1,56,0),(2,20,1,56,1),(2,32,-1,50,2),(2,39,1,40,0),(3,12,1,48,1),(3,28,-1,46,0),(3,39,1,40,1))):
            p=Q[i][j]; a=di(Q[i],j)+s_*76; e=p+unit(r_(a))*16; feuille(c,e,a,l*.94,l*.60,'trois',*K[k],veins=0,lw=2,pet=p,pc='#c05a52'); [c.line(s3([e,e+unit(r_(a+d))*l*.52]),K[k][2],1.6,.85) for d in (-46,46)]
    def l3(c):
        for x,y in ((70,300),(214,420),(286,200),(152,206)): [(c.line(s3([(x,y-22),(x+dx,y+dy)]),'#c05a52',1.8),boule(c,x+dx,y+dy,7.4,'#33406f','#dfe6ff'),c.circ(((x+dx+1.4)*S,(y+dy+1)*S),5.2*S,'#8494c8',.4)) for dx,dy in ((-13,0),(1,7),(13,-1),(-6,-9),(7,-10))]
    return 'mur','nuit',[l1,l2,l3]
def ardent():
    BR='#7a5a4e'; Q=[]; K=(('#2f7a56','#4a9a6e','#cdf0c4'),('#3a8a5e','#5aa878','#d8f4cc'))
    def l1(c):
        for P,w in ((((186,524),(160,400),(200,280),(176,130)),10),(((180,420),(110,360),(80,280),(60,190)),6),(((184,380),(250,330),(280,260),(306,180)),6),(((182,300),(130,240),(120,190),(112,140)),4.6),(((184,270),(230,220),(240,170),(246,130)),4.6)):
            q=tige(c,P,w,w*.36,BR); Q.append(q); [c.fill(s3(taper(np.array([q[j],q[j]+unit(r_(di(q,j)+s_*70))*24]),3.8,.4)),BR) for j,s_ in ((9,1),(18,-1),(27,1),(35,-1))]
    def l2(c): [feuille(c,q[j],di(q,j)+s_*56,32-j*.2,9.4-j*.06,'ovale',*K[(j+i)%2],crn=.05,k=9,veins=2) for i,q in enumerate(Q) for j in range(6 if i==0 else 9,40,5) for s_ in (-1,1)]
    def l3(c):
        for i,js in ((0,(14,22,31,39)),(1,(16,26,37)),(2,(16,26,37)),(3,(20,38)),(4,(20,38))):
            for n,j in enumerate(js):
                x,y=Q[i][j]+np.array([10 if n%2 else -10,6]); r=21 if i==0 else 18
                for k in range(11): t=k*2.4; q=r*math.sqrt((k+.4)/11); boule(c,x+q*math.cos(t),y+q*.78*math.sin(t),6.4,('#e8642a','#f2843a','#d84e28')[k%3],'#fff0d8'); c.circ(((x+q*math.cos(t)+1.6)*S,(y+q*.78*math.sin(t)+3)*S),1.2*S,'#7a2a1c')
    return 'ville','nuit',[l1,l2,l3]
def grasse(c,P,w,K,l,r,n=12,fin=True):
    q=tige(c,P,w,w*.8,'#b86a5e')
    for i in range(n): j=int(3+i*35/(n-1)); [feuille(c,q[j],di(q,j)+s_*(62-i*1.6),l*(1-.03*i),r,'ovale',*K[(i+(s_>0))%len(K)],veins=0,lw=.8) for s_ in (-1,1)]
    return q
def poivre():
    K=(('#4c8a40','#6fae54','#bfe09a'),('#8cc060','#b4dc84','#e8f8b8')); Q=[]
    P_=(((60,418),(40,350),(66,286)),((112,410),(110,330),(120,236)),((180,408),(176,310),(182,190)),((246,410),(250,330),(244,232)),((302,416),(322,350),(298,290)),((90,430),(76,470),(96,508)),((270,430),(290,470),(268,508)),((180,424),(190,470),(178,506)))
    def l0(c): [grasse(c,((x,430),(x+d*.5,404),(x+d,366)),3.4,K,14,4.6,7) for x,d in ((30,-4),(84,8),(146,-6),(214,8),(278,-8),(330,4))]
    def l1(c): Q.extend(grasse(c,P,4.6,K,18,5.6,11 if P[2][1]<400 else 7) for P in P_)
    def l2(c):
        for q,k in zip(Q[:5],(.95,1.05,1.25,1.05,.95)):
            x,y=q[39]
            for dx,dy,r in ((0,-22,20),(-28,-4,17),(28,-4,17)): c.line(s3([(x,y),(x+dx*k,y+dy*k)]),'#8fc266',3); X,Y=x+dx*k,y+dy*k; [petale(c,(X,Y),-90+72*i+dx,r*k,r*k*.26,'#eeb828','#ffdc4c','lance') for i in range(5)]; [(c.line(s3([(X,Y),(X+r*k*.52*math.cos(t),Y+r*k*.52*math.sin(t))]),'#fff2a0',1.4),c.circ(((X+r*k*.55*math.cos(t))*S,(Y+r*k*.55*math.sin(t))*S),1.5*S,'#d98a1e')) for t in np.linspace(.3,5.95,10)]; [petale(c,(X,Y),-54+72*i+dx,r*k*.26,r*k*.08,'#a9c44a','#d8e88a','lance') for i in range(5)]
    return 'mur','ete',[l0,l1,l2]
def orpinblanc():
    K=(('#5f9a72','#8cc096','#e0f4d0'),('#b0605a','#d08a7c','#f8d8c4'),('#6fa67c','#9ccca2','#ecf8dc')); Q=[]
    def l0(c): [grasse(c,((x,436),(x+d*.5,410),(x+d,366)),3.6,K,20,5.4,8) for x,d in ((40,-14),(92,10),(150,-8),(212,10),(268,-6),(322,12))]
    def l1(c):
        for P,w in ((((170,420),(120,340),(96,254)),4.6),(((182,416),(178,310),(182,204)),5.2),(((196,420),(250,350),(270,262)),4.6)): Q.append(grasse(c,P,w,K,21,5.6,9))
        [grasse(c,P,3.6,K,19,5.2,9) for P in (((60,430),(40,470),(62,506)),((300,430),(322,470),(300,506)),((180,436),(170,470),(184,508)))]
    def l2(c):
        for q,R,N in zip(Q,(44,58,46),(13,19,14)):
            x,y=q[39]; E=[(x+R*math.sqrt((i+.5)/N)*math.cos(i*2.4),y-R*.45+R*.56*math.sqrt((i+.5)/N)*math.sin(i*2.4)) for i in range(N)]; [c.line(s3(bez(np.array([x,y+6.]),np.array([(x+a)/2,y-4]),np.array([a,b]),np.linspace(0,1,10))),'#c98a80',1.8) for a,b in E]
            for n,(a,b) in enumerate(sorted(E,key=lambda e:e[1])): fleur5(c,a,b,12.4,.27,'#e9e6f4','#ffffff',-90+n*31,'lance','#f4d8c8',.22); [c.circ(((a+7*math.cos(t))*S,(b+7*math.sin(t))*S),1.1*S,'#a84a5a') for t in np.linspace(.3,5.9,8)]
    return 'mur','hiver',[l0,l1,l2]
def fumeterre():
    b=(180,522); K=(('#6fa594','#9cc8b2','#e4f4e0'),('#5f9684','#8ab8a2','#d8eed6')); Q=[]
    def fine(c,p,a,L,K,cv=0):
        q=[rep(p,a,L,cv,u,0) for u in np.linspace(0,L,20)]; c.line(s3(q),K[0],2.2)
        for u in (.30,.55,.80,1):
            for s_ in ((-1,1) if u<1 else (0,)):
                e0=rep(p,a,L,cv,L*u,0); a1=a+math.degrees(cv*u)+s_*56; l=L*(.40-.16*u) if s_ else L*.20; e=e0+unit(r_(a1))*l; c.line(s3([e0,e]),K[0],1.7)
                for d in (-58,0,58): [feuille(c,e,a1+d+z,l*.46,l*.12,'spatule',*K,veins=0,lw=.7) for z in (-20,20)]
    F=((180,150,1.15),(92,216,.95),(268,206,.95),(56,300,.8),(306,296,.8))
    def l1(c):
        for n,(x,y,k) in enumerate(F): Q.append(tige(c,(b,(180+(x-180)*.55,(y+522)/2+10),(x,y+20)),4.6,2.4,'#b08a8a'))
        for n,(i,j,s_,l) in enumerate(((0,5,-1,96),(0,9,1,96),(1,10,-1,78),(2,10,1,78),(0,18,-1,70),(0,22,1,66),(1,20,-1,58),(2,20,1,58),(3,16,1,58),(4,16,-1,58),(3,26,-1,44),(4,26,1,44))): fine(c,Q[i][j],-90+s_*66,l,K[n%2],s_*.2)
    def l2(c):
        for x,y,k in F:
            c.line(s3([(x,y+24),(x,y-44*k)]),'#b08a8a',2.2)
            for i in range(11)[::-1]:
                s_=1 if i%2 else -1; yy=y+18*k-i*6.2*k; a=-90+s_*(74-i*4); L=(25-i*.9)*k; p=np.array([x,yy]); feuille(c,p,a,L,L*.22,'ovale','#c46a9c','#e79cc4','#f8d0e4',veins=0); e=p+unit(r_(a))*L*.78; feuille(c,e,a,L*.32,L*.17,'petale','#5a1f4e','#7a3068','#7a3068',veins=0); c.circ(((p[0]-s_*1.4)*S,p[1]*S),2.6*k*S,'#e79cc4')
    return 'colline','crepuscule',[l1,l2]
def papillons():
    Q=[]; K=(('#3f7f6c','#5fa088','#e4f0e0'),('#4a8c78','#6cae94','#ecf6e6')); BR='#9a8478'; V=(('#7a4fa8','#a87ed0'),('#8c5cb8','#b890dc'),('#6a429a','#9668c4'))
    PA=((((170,524),(120,400),(100,300),(92,262)),5.6,-100,104,20),(((180,524),(180,360),(178,270),(180,226)),7,-90,126,25),(((190,524),(250,400),(262,300),(270,258)),5.6,-80,104,20),(((172,440),(110,410),(74,390),(56,366)),4.4,-112,62,14),(((188,430),(250,410),(290,390),(306,360)),4.4,-68,62,14))
    def l1(c):
        for P,w,a,L,R in PA: q=tige(c,P,w,w*.6,BR); Q.append(q)
        for i,q in enumerate(Q):
            for n,j in enumerate((8,16,24,33) if i<3 else (20,33)): [feuille(c,q[j],di(q,j)+s_*(58-n*3),80-n*10 if i<3 else 46,11-n*1.0,'lance',*K[(n+(s_>0))%2],veins=5,cv=s_*.35) for s_ in (-1,1)]
    def l2(c):
        for q,(P,w,a,L,R) in zip(Q,PA):
            p=q[39]; N=int(L*R*.040); E=[]
            for i in range(N): t=(i+.5)/N; z=math.sin(i*2.39996*1.7); f=R*(1-t**1.5*.80)*min(1,.62+t*3); E.append((abs(z),rep(p,a,L,0,L*t,z*f),i))
            for z,e,i in sorted(E,key=lambda v:-v[0]): ca,cb=V[i%3]; g=(8.6 if R>15 else 7)*(1-.25*z); [petale(c,e,45+90*m+i*23,g,g*.44,ca,cb,'petale') for m in range(4)]; c.circ((e[0]*S,e[1]*S),1.7*S,'#f2a03c')
            [petale(c,rep(p,a,L,0,L*(1+.02*m),(m%3-1)*2.4),a+(m%3-1)*16,8,2.4,*V[m%3],'goutte') for m in range(4)]
    def l3(c): ailes(c,226,196,1.15,'#d9772f','#f0a04c',28); ailes(c,136,316,.85,'#e8b23a','#ffd870',-24)
    return 'ville','crepuscule',[l1,l2,l3]
def cornouiller():
    Q=[]; BR='#a83a48'; K=(('#3f8a5c','#62ad72','#dcf4c0'),('#4a9464','#74ba7e','#e6f8cc'),('#7a2f52','#a04a6e','#e8b0c4'),('#9a3a4e','#c05a64','#f4c0b8'))
    def l1(c):
        for P,w in ((((186,524),(170,400),(190,300),(182,190)),8),(((178,430),(120,380),(96,320),(84,250)),5.6),(((184,400),(250,350),(270,300),(276,250)),5.6),(((180,470),(100,450),(70,420),(56,372)),5),(((186,460),(270,440),(300,410),(312,366)),5)): q=tige(c,P,w,w*.5,BR); c.line(s3(q-[1.4,0]),'#d8707a',1.4); Q.append(q)
        for n,(i,j,l,k) in enumerate(((0,10,70,0),(0,19,66,1),(0,29,58,0),(1,14,54,2),(1,26,50,3),(2,14,54,1),(2,26,50,0),(3,18,50,3),(3,34,44,2),(4,18,50,2),(4,34,44,1))):
            p=Q[i][j]
            for s_ in (-1,1): a=di(Q[i],j)+s_*62; feuille(c,p,a,l,l*.30,'goutte',*K[k if s_<0 or n%3 else (k+2)%4],veins=0,cv=s_*.1); [c.line(s3([rep(p,a,l,s_*.1,l*u,0),rep(p,a,l,s_*.1,l*(u+.16),z*l*.15),rep(p,a,l,s_*.1,l*(u+.34),z*l*.17)]),'#eef8d8',1.4,.8) for u in (.14,.30,.46) for z in (-1,1)]
    def l2(c):
        for i,R in ((0,44),(1,34)):
            x,y=Q[i][39]; N=15 if i==0 else 11; E=[(x+R*math.sqrt((k+.5)/N)*math.cos(k*2.4),y-R*.34+R*.44*math.sqrt((k+.5)/N)*math.sin(k*2.4)) for k in range(N)]; [c.line(s3([(x,y+4),(a,b_)]),'#c98a80',1.8) for a,b_ in E]
            for n,(a,b_) in enumerate(sorted(E,key=lambda e:e[1])): [petale(c,(a,b_),45+90*z+n*20,12,3.6,'#eceaf0','#ffffff','lance') for z in range(4)]; [c.line(s3([(a,b_),(a+9*math.cos(z*1.57+n),b_+9*math.sin(z*1.57+n))]),'#f8f0c0',1.3) for z in range(4)]; c.circ((a*S,b_*S),2.4*S,'#d8d880')
        for i,R in ((2,32),(3,24),(4,26)):
            x,y=Q[i][39]; N=11 if i==2 else 8
            for k in range(N): a=x+R*math.sqrt((k+.5)/N)*math.cos(k*2.4); b_=y-R*.3+R*.55*math.sqrt((k+.5)/N)*math.sin(k*2.4); c.line(s3([(x,y+4),(a,b_)]),BR,1.8); boule(c,a,b_,6.6,'#1f1a30','#c8c0e0'); c.circ(((a+2)*S,(b_-3)*S),.8*S,'#f0e8d8')
    return 'canal','hiver',[l1,l2]
def compagnon():
    b=(180,522); F=((180,166,34),(92,220,30),(270,212,30),(134,306,25),(236,304,25)); K=(('#5a9a7c','#86bd9c','#eaf8e4'),('#4c8a6c','#74ac8c','#def2d8')); Q=[]
    def l1(c):
        for x,y,r in F: q=tige(c,(b,(180+(x-180)*.4,(y+522)/2),(x,y+r*.7)),5 if r>30 else 4,3,'#8aa878'); Q.append(q); poils(c,q,16,6,'#f0f8e8')
        for n,(i,j,l) in enumerate(((0,4,92),(0,12,84),(0,21,66),(1,22,48),(2,22,48),(3,24,38),(4,24,38))): p=Q[i][j]; [feuille(c,p,-90+s_*(62-n*2),l,l*.20,'lance',*K[(n+(s_>0))%2],veins=0,cv=s_*.15) for s_ in (-1,1)]; [nerv(c,p,-90+s_*(62-n*2),l,l*.18,s_*.15,'lance','#eef8e4',(-.5,.5),1.2) for s_ in (-1,1)]
    def l2(c):
        for n,(x,y,r) in enumerate(F):
            feuille(c,(x,y+r*1.10),-90,r*1.25,r*.36,'ovale','#8fae8a','#b8d0ac','#f0f8e4',veins=0); [c.line(s3(bez(np.array([x+d*r*.04,y+r*1.06]),np.array([x+d*r*.36,y+r*.55]),np.array([x+d*r*.12,y+r*.05]),np.linspace(0,1,12))),'#7a4a5a',1.5) for d in (-1,-.4,.4,1)]
    def l3(c):
        for n,(x,y,r) in enumerate(F):
            for i in range(5):
                a=-90+72*i+n*13; [petale(c,np.array([x,y])+unit(r_(a))*r*.12,a+d,r*.95,r*.25,'#e6e8f6','#ffffff','petale') for d in (-13,13)]; [petale(c,np.array([x,y])+unit(r_(a+d))*r*.10,a+d,r*.24,r*.07,'#ffffff','#f4f2fb','petale') for d in (-14,14)]
            c.circ((x*S,y*S),r*.12*S,'#dfe6b8'); [c.line(s3([(x,y),(x+r*.24*math.cos(t),y+r*.24*math.sin(t))]),'#fffbe0',1.6) for t in (.4,1.7,2.9,4.2,5.4)]
    return 'colline','hiver',[l1,l2,l3]
def verveine():
    b=(180,522); K=(('#3f8a64','#64ad82','#dcf4cc'),('#357c58','#549c74','#cceabc')); Q=[]
    def l1(c):
        for P,w in (((b,(178,350),(182,110)),5),(((178,360),(130,300),(112,140)),3.6),(((181,360),(232,300),(250,136)),3.6),(((177,410),(96,350),(62,206)),3.6),(((182,410),(262,350),(300,200)),3.6),(((148,330),(150,260),(146,176)),2.8),(((214,326),(214,250),(216,170)),2.8)): Q.append(tige(c,P,w,1.6,'#6f9a6a'))
        for n,(j,l) in enumerate(((3,88),(9,84),(15,68),(21,48))): p=Q[0][j]; [feuille(c,p,-90+s_*66,l,l*.30,'cirse',*K[n%2],veins=2,cv=s_*.15) for s_ in (-1,1)]
        [feuille(c,Q[i][j],di(Q[i],j)+s_*44,28,4.6,'lance',*K[0],veins=0) for i in (1,2,3,4) for j,s_ in ((12,1),(12,-1))]
    def l2(c):
        for i,q in enumerate(Q):
            j0=22 if i==0 else (18 if i<5 else 10)
            for j in range(j0,40): p=q[j]; a=di(q,j); [petale(c,p,a+s_*34,5.6,1.9,'#5f8a62','#8ab484','goutte') for s_ in (-1,1)]
            for n,j in enumerate(range(j0,min(j0+11,39),2)): p=q[j]; s_=1 if n%2 else -1; e=p+unit(r_(di(q,j)+s_*62))*8; fleur5(c,e[0],e[1],7.2,.42,'#b9a4e4','#e0d4fa',co='#f6eec0',cr=.24,o=-90+j*7)
    return 'ville','aube',[l1,l2]
def valeriane():
    b=(180,522); K=(('#3f8a64','#64ad82','#dcf4cc'),('#357c58','#549c74','#cceabc')); Q=[]; F=((182,172,60),(92,254,38),(272,246,40))
    def l1(c):
        for P,w in (((b,(178,360),(182,216)),8),(((179,350),(120,320),(92,284)),4.4),(((181,340),(246,310),(272,278)),4.4)): q=tige(c,P,w,w*.6,'#93ab6c'); Q.append(q); c.line(s3(q),'#cfe0a8',1.4)
        for n,(j,l) in enumerate(((3,132),(12,118),(22,92))): p=Q[0][j]; [pinnee(c,p,-90+s_*(66-n*3),l,4,l*.26,*K[(n+(s_>0))%2],kind='lance',cv=s_*.25,ratio=.34,tk=1.1,crn=.12,k=6) for s_ in (-1,1)]
        [pinnee(c,Q[i][14],di(Q[i],14)+s_*60,38,2,13,*K[0],kind='lance',cv=0,ratio=.34) for i in (1,2) for s_ in (-1,1)]
    return 'canal','aube',[l1,lambda c:[plateau(c,x,y,r,34 if r>50 else 18,'#f6dce8','#fff4f8','#e8a8c4','#b0a080',.44) for x,y,r in F]]
def bugle():
    ST=((98,512,98,300,.80),(264,512,266,290,.82),(180,512,182,214,1.14)); K=(('#2f7a5c','#4c9a74','#c8eccc'),('#3a6a5a','#5a8c74','#c4e0c4')); B=(('#5a4a72','#7e6c98','#c8b8d8'),('#4a5a6a','#6c8090','#c4d4d8'))
    def l0(c):
        for P in (((180,516),(90,500),(30,520)),((180,516),(270,500),(332,520))): q=tige(c,P,4,3,'#8a5a72'); [feuille(c,q[j],-90+a,30,10,'spatule',*K[0],veins=1) for j in (22,34) for a in (-32,32)]
        rosette(c,(180,512),76,18,'spatule',K,(-176,-150,-124,-56,-30,-4),.1,veins=2)
        rosette(c,(98,514),44,11,'spatule',K,(-170,-140,-40,-10),.1,veins=1); rosette(c,(264,514),44,11,'spatule',K,(-170,-140,-40,-10),.1,veins=1)
    def mk(st):
        x0,y0,x,y,k=st
        def f(c):
            q=tige(c,((x0,y0),((x0+x)/2+4,(y0+y)/2),(x,y)),6*k,4.6*k,'#8a6a8a'); n=8
            for i in range(n):
                j=int(9+i*30/(n-1)); p=q[j]; w=(1-.075*i)*k
                [feuille(c,p,-90+s_*(74-i*3),38*w,13*w,'ovale',*B[i%2],veins=2) for s_ in (-1,1)]
                for d in (-1,-.4,.4,1): e=p+np.array([d*19*w,-5*w-abs(d)*-4*w]); petale(c,p+np.array([d*8*w,-2]),-90+d*62,17*w,3.4*w,'#4a62c0','#7f98e6','spatule'); [petale(c,e,90+z-d*34,l*w,3.6*w,'#5f7ad4','#a4b8f6','petale') for z,l in ((-46,9),(46,9),(0,13))]; c.circ((e[0]*S,e[1]*S),1.3*S,'#f4f6ff')
        return f
    return 'colline','aube',[l0]+[mk(s) for s in ST]
def linaire():
    ST=((92,522,88,322,.86),(270,522,274,308,.88),(180,522,182,232,1.16)); K=(('#5f9a84','#8cc0a4','#e4f6e0'),('#528c76','#7aae94','#d8eed4'))
    def gl(c,x,y,s_,k):
        a=-90+s_*70; u=unit(r_(a)); o=np.array([x,y]); p=o+u*13*k; c.line(s3([o,p]),'#8fae72',2); c.fill(s3(taper(bez(p,p+np.array([s_*5*k,15*k]),p+np.array([s_*1*k,31*k]),T),5.2*k,.8)),'#dfae38')
        petale(c,p,a-s_*50,15*k,5*k,'#e8c04a','#f8e088','petale'); petale(c,p,a-s_*22,16*k,5*k,'#f0d060','#fdf0b0','petale'); [petale(c,p+u*3*k,a+s_*d,l*k,4.6*k,'#ecc850','#fbe89a','petale') for d,l in ((34,13),(64,11))]; e=p+u*8*k; c.circ((e[0]*S,e[1]*S),4.2*k*S,'#e87a1e'); c.circ(((e[0]-1.2*k)*S,(e[1]-1.2*k)*S),2.2*k*S,'#ffb04c')
    def mk(st):
        x0,y0,x,y,k=st
        def f(c):
            q=tige(c,((x0,y0),((x0+x)/2-5,(y0+y)/2),(x,y)),4.6*k,3.6*k,'#8fae72'); [feuille(c,q[j+(2 if s_>0 else 0)],di(q,j)+s_*(38+(j*7)%19),(56-j*.5+(j*5)%9)*k,3.9*k,'lance',*K[(j//4+(s_>0))%2],veins=0,cv=s_*.18) for j in range(2,34,4) for s_ in (-1,1)]
            n=5; c.fill(s3([(x-2*k,y+4),(x+2*k,y+4),(x+1,y-104*k),(x-1,y-104*k)]),'#8fae72')
            for i in range(n)[::-1]: yy=y-2*k-i*23*k; w=(1.16-.11*i)*k; [gl(c,x,yy+(11*k if s_>0 else 0),s_,w) for s_ in (-1,1)]
            [feuille(c,(x+d*4*k,y-103*k),-90+d*24,13*k,3.6*k,'ovale','#a9b86a','#d8dc94','#eef4c4',veins=0) for d in (-1,0,1)]
        return f
    return 'ville','crepuscule',[mk(s) for s in ST]
def sinuee():
    b=(180,522); K=(('#7f9a72','#a8c094','#eef4dc'),('#8ca67e','#b6cca2','#f4f8e4')); Q=[]
    def l1(c):
        for n,(a,l) in enumerate(((-176,146),(-4,146),(-156,152),(-24,152),(-134,146),(-46,146),(-112,128),(-68,128))): v=(.2 if a<-90 else -.2)*abs(a+90)/90; feuille(c,b,a,l,30,'laiteron' if n%4>1 else 'spatule',*K[n%2],crn=.30,k=7,veins=0,cv=v,lw=2.8); nerv(c,b,a,l,24,v,'spatule','#eef4dc',(-.4,.4),1.4)
    def l2(c):
        for P,w in (((b,(178,340),(182,104)),8),(((179,370),(130,310),(108,140)),5),(((181,360),(234,300),(254,136)),5),(((178,410),(100,350),(56,206)),5),(((182,404),(262,350),(306,200)),5)): Q.append(tige(c,P,w,2.6,'#a08a72'))
    def l3(c):
        for i,q in enumerate(Q):
            for n,j in enumerate(range(15 if i==0 else 14,40,4)):
                p=q[j]; k=1-.09*n
                for z in range(4): t=z*1.57+n; boule(c,p[0]+8*k*math.cos(t),p[1]+6*k*math.sin(t),4.2*k,'#9aae84','#e4ecd0')
                for s_ in ((-1,1) if n%2 else (1,)): e=p+np.array([s_*9*k,-2]); fleur5(c,e[0],e[1],12.6*k,.42,'#efb92e','#ffe066',co='#a8486a',cr=.18,o=-90+n*20); [c.circ(((e[0]+4.4*k*math.cos(t))*S,(e[1]+4.4*k*math.sin(t))*S),1.3*S,'#e0632a') for t in (0,1.26,2.5,3.77,5.03)]
    return 'ville','ete',[l1,l2,l3]
def myosotis():
    b=(180,522); K=(('#4a9470','#72b48e','#e4f6d8'),('#3f8862','#64a880','#d8f0cc')); F=((180,170,1.15,1),(96,226,1,-1),(262,214,1,1),(58,312,.8,-1),(306,300,.8,1)); Q=[]
    def l1(c):
        for x,y,k,s_ in F: q=tige(c,(b,(180+(x-180)*.45,(y+522)/2+6),(x,y+10)),4.4,3,'#8fae72'); Q.append(q); poils(c,q,18,6,'#f0f8dc')
        for n,(i,j,s_,l) in enumerate(((0,2,-1,98),(0,2,1,98),(0,8,-1,82),(0,11,1,78),(1,14,-1,52),(2,14,1,52),(0,20,-1,56),(0,24,1,52),(3,20,-1,38),(4,20,1,38))): p=Q[i][j]; a=-90+s_*62; feuille(c,p,a,l,l*.17,'spatule',*K[n%2],veins=2,cv=s_*.2)
    def l2(c):
        for q,(x,y,k,s_) in zip(Q,F):
            P=[]; x0,y0=x,y+10
            for i in range(46): t=i/45; an=math.radians(-90+s_*(16+t*t*330)); L=(3.1-2.1*t)*k; x0+=L*math.cos(an); y0+=L*math.sin(an); P.append((x0,y0))
            c.line(s3([(x,y+10)]+P),'#8fae72',2.6)
            for n,i in enumerate(range(3,44,4)): px,py=P[i]; t=i/45; [boule(c,px+2,py+2,(3.6-2*t)*k,'#c78ab8' if t>.7 else '#8fae72','#ffffff')]; r=(11.5-9*t)*k; (fleur5(c,px-s_*5*k*(1-t),py-6*k*(1-t),r,.46,'#6f9fe0','#a4c8fa',co='#fff0a0',cr=.24,o=-90+n*25,kind='petale') if t<.62 else None)
            for n,(dx,dy) in enumerate(((-16,14),(14,24),(-10,34))): e=(x+dx*k,y+dy*k+6); c.line(s3([(x,y+dy*k+12),e]),'#8fae72',1.8); fleur5(c,e[0],e[1]-3,11.6*k,.46,'#6f9fe0','#a4c8fa',co='#fff0a0',cr=.24,o=-90+n*31)
    return 'colline','aube',[l1,l2]
def knautie():
    b=(180,522); F=((180,172,42),(94,240,34),(272,230,35)); K=(('#5a9472','#80b48e','#e8f6dc'),('#4c8a66','#70a884','#dff2d2'))
    def l1(c):
        rosette(c,b,118,17,'lance',K,(-174,-152,-128,-52,-28,-6),.1,veins=0,crn=.10,k=6)
        for x,y,r in F: q=tige(c,(b,(180+(x-180)*.4,(y+522)/2),(x,y+r*.4)),4.6,3.4,'#93ab6c'); poils(c,q,20,7,'#f0f8dc'); [feuille(c,q[14],-90+s_*58,52,13,'cirse',*K[0],veins=1,cv=s_*.1) for s_ in (-1,1)]
    def l2(c):
        for x,y,r in F:
            [petale(c,(x,y),30*i,r*.72,r*.13,'#5a9472','#80b48e','lance') for i in range(12)]
            for i in range(13): a=360*i/13; e=np.array([x,y])+unit(r_(a))*r*.42; [petale(c,e,a+d,r*l,r*.16,'#a88ad0','#d4bcf0','petale') for d,l in ((-32,.46),(32,.46),(0,.60))]
            for i in range(26): q=r*.50*math.sqrt((i+.5)/26); t=i*2.4; X,Y=x+q*math.cos(t),y+q*math.sin(t); [petale(c,(X,Y),90*z+i*20,r*.13,r*.05,'#b294d8','#e0ccf6','petale') for z in range(4)]; c.circ((X*S,Y*S),r*.03*S,'#f8f0ff')
            for i in range(16): t=i*2.4; q=r*(.20+.42*((i*5)%7)/7); X,Y=x+q*math.cos(t),y+q*math.sin(t); c.line(s3([(X,Y),(X+r*.09*math.cos(t),Y+r*.09*math.sin(t))]),'#ffffff',1.2); c.circ(((X+r*.10*math.cos(t))*S,(Y+r*.10*math.sin(t))*S),1.5*S,'#7a4a9c')
    return 'colline','crepuscule',[l1,l2]
def onagre():
    b=(180,522); K=(('#4a9470','#72b48e','#f6e0dc'),('#3f8862','#64a880','#f0d4d0')); Q=[]; F=((180,166,42),(120,222,36),(236,236,37),(150,292,30))
    def fl(c,x,y,r,o): [feuille(c,np.array([x,y])+unit(r_(45+90*i+o))*r,225+90*i+o,r,r*.58,'coeur','#f6cf3e','#ffe97c','#e8b830',veins=0) for i in range(4)]; [c.line(s3([(x+r*.2*math.cos(r_(45+90*i+o+d)),y+r*.2*math.sin(r_(45+90*i+o+d))),(x+r*.8*math.cos(r_(45+90*i+o+d*.8)),y+r*.8*math.sin(r_(45+90*i+o+d*.8)))]),'#e8b830',1.2,.8) for i in range(4) for d in (-22,-8,8,22)]; [(c.line(s3([(x,y),(x+r*.42*math.cos(t),y+r*.42*math.sin(t))]),'#fff6c0',1.6),c.circ(((x+r*.44*math.cos(t))*S,(y+r*.44*math.sin(t))*S),2*S,'#e0a030')) for t in np.linspace(.3,5.8,8)]; [c.line(s3([(x,y),(x+r*.34*math.cos(r_(90*i+o)),y+r*.34*math.sin(r_(90*i+o)))]),'#d8f0a8',2.6) for i in range(4)]
    def l1(c):
        q=tige(c,(b,(174,370),(182,116)),10,4,'#a86a62'); Q.append(q); poils(c,q,26,6,'#f8dcd0')
        for n,(j,s_,l) in enumerate(((2,-1,118),(2,1,118),(6,-1,112),(8,1,110),(12,-1,96),(14,1,94),(18,-1,78),(20,1,76),(25,1,56),(27,-1,54),(32,1,42),(34,-1,38))): feuille(c,q[j],-90+s_*(66-j*.6),l,l*.19,'lance',*K[n%2],veins=4,cv=s_*.15,lw=2)
    def l2(c):
        q=Q[0]
        for x,y,r in F[1:]+F[:1]: j=int(np.argmin(np.abs(q[:,1]-(y+r*1.0)))); tige(c,(q[j],((q[j][0]+x)/2,(q[j][1]+y)/2+4),(x,y)),4,3,'#c8a86a')
        for j,s_ in ((36,-1),(37,1),(39,-1),(39,1),(39,0)): feuille(c,q[j],-90+s_*30,34,6,'ovale','#b8544a','#dc8a62','#f8d8b0',veins=0)
        for j,s_ in ((21,1),(24,-1)): feuille(c,q[j],-90+s_*28,32,5,'lance','#8f9a5a','#b8c07c','#e8ecc0',veins=0)
    def l3(c): [fl(c,x,y,r,n*13) for n,(x,y,r) in enumerate(F)]; ailes(c,262,166,1,'#8a7aa8','#c4b4d8',30)
    return 'canal','crepuscule',[l1,l2,l3]
def serapias():
    ST=((96,520,92,312,.80),(266,520,270,300,.82),(180,520,182,250,1.18))
    def fl(c,x,y,s_,k):
        p=np.array([x+s_*12*k,y]); a=-90+s_*34; feuille(c,p,a+s_*18,40*k,9*k,'goutte','#a88aa8','#cdb0c8','#8a5a80',veins=0); [c.line(s3([p+unit(r_(a+s_*18+d))*6*k,p+unit(r_(a+s_*18+d*.6))*34*k]),'#8a5a80',1.2,.8) for d in (-9,0,9)]
        feuille(c,p,a+s_*4,34*k,9*k,'goutte','#c0a0bc','#e0c8dc','#8a5a80',veins=2); e=p+unit(r_(a+s_*10))*7*k; [petale(c,e,a+s_*66+d,14*k,6*k,'#5a1f34','#7a2f44','petale') for d in (-26,26)]; feuille(c,e+np.array([s_*8*k,4*k]),90-s_*22,36*k,8.6*k,'goutte','#8a2f3a','#b04e4a','#e09a7a',veins=2); [c.line(s3([e+np.array([s_*8*k,4*k])+unit(r_(90-s_*22+d))*7*k,e+np.array([s_*8*k,4*k])+unit(r_(90-s_*22+d*1.6))*12*k]),'#f0c0a0',1.1) for d in (-26,-10,10,26)]
    def mk(st):
        x0,y0,x,y,k=st
        def f(c):
            [feuille(c,(x0,y0),a,l*k,9*k,'epee',*K,veins=0,cv=v) for a,l,v,K in ((-158,110,.5,G4),(-22,110,-.5,G4),(-132,132,.35,G2),(-48,132,-.35,G2),(-108,140,.15,G4),(-72,140,-.15,G4))]; q=tige(c,((x0,y0),((x0+x)/2+3,(y0+y)/2),(x,y-60*k)),6*k,4*k,'#a87a7a')
            for i,(dy,s_) in reversed(list(enumerate(((14,-1),(-6,1),(-28,-1),(-50,1),(-70,-1))))): feuille(c,(x-s_*3*k,y+dy*k+6*k),-90-s_*8,46*k*(1-.06*i),9*k,'goutte','#9a6a88','#bc90a8','#e8c8d8',veins=2); fl(c,x,y+dy*k,s_,k*(1-.07*i))
            feuille(c,(x,y-78*k),-90,34*k,8*k,'goutte','#9a6a88','#bc90a8','#e8c8d8',veins=2)
        return f
    return 'colline','hiver',[mk(s) for s in ST]
def prele():
    ST=((84,524,70,250,.8,1),(278,524,290,236,.82,1),(134,524,122,180,.95,0),(230,524,240,166,.95,0),(182,524,180,120,1.15,0))
    def mk(st):
        x0,y0,x,y,k,z=st
        def f(c):
            q=tige(c,((x0,y0),((x0+x)/2+(4 if x>180 else -4),(y0+y)/2),(x,y)),8.6*k,4.4*k,'#5f9a7c'); [c.line(s3(q+[d*k,0]),'#a4d0ac',1.1) for d in (-1.8,1.2)]
            N=8
            for i in range(N):
                j=int(4+i*34/(N-1)); p=q[j]; a=di(q,j); w=(5.6-i*.32)*k
                for m in range(4 if i<6 else 2):
                    for s_ in (-1,1):
                        b_=a+s_*(56-m*11); L=(64-i*6.4-m*8)*k; e=p+unit(r_(b_))*L; m_=(p+e)/2+unit(r_(a))*8*k; P=bez(p,m_,e,np.linspace(0,1,16)); c.fill(s3(taper(P,2.6*k,1.2)),'#6fab88' if m%2 else '#548e70'); [c.line(s3([P[g]-unit(r_(b_))*1.6,P[g]+unit(r_(b_))*1.6]),'#2a3a34',2.2) for g in (5,10)]
                n_=unit(r_(a+90)); u=unit(r_(a)); c.fill(s3([p-n_*w,p+n_*w,p+n_*w*1.15+u*9*k,p-n_*w*1.15+u*9*k]),'#d8e0c0'); c.fill(s3([p-n_*w,p+n_*w,p+n_*w*1.05+u*3*k,p-n_*w*1.05+u*3*k]),'#33403a'); [c.fill(s3([p+n_*w*g+u*8*k-n_*1.3*k,p+n_*w*g+u*8*k+n_*1.3*k,p+n_*w*g*1.1+u*14*k]),'#33403a') for g in (-1,-.4,.3,.95)]
            if not z:
                p=q[39]; feuille(c,p,di(q,39),34*k,8.4*k,'ovale','#6a5a3a','#9a865a','#c8b888',veins=0)
                for r in range(6): [c.circ((*s3(rep(p,di(q,39),34*k,0,(6+r*4.4)*k,(g-1)*(5.6-abs(r-2)*1.0)*k)),),1.9*k*S,'#d8c48a' if (r+g)%2 else '#b8a06a') for g in range(3)]
        return f
    return 'canal','aube',[mk(s) for s in ST]
def karvinski():
    F=((180,166,30,0),(108,206,26,1),(252,196,27,0),(62,270,23,2),(304,262,24,1),(146,268,22,0),(222,276,22,2),(92,346,20,0),(276,342,20,1)); K=(('#5a9a72','#82bc92','#e4f6d8'),('#4c8c64','#70ac80','#d8f0cc')); Q=[]
    def l1(c):
        for x,y,r,m in F:
            x0=180+(x-180)*.62; q=tige(c,((x0,430),((x0+x)/2+(6 if x<180 else -6),(y+430)/2),(x,y)),3,2,'#a88070'); Q.append(q); [feuille(c,q[j],di(q,j)+s_*42,30-j*.5,5,'lance',*K[(j//6)%2],veins=0) for j,s_ in ((4,1),(9,-1),(15,1),(21,-1))]
    def l2(c): [feuille(c,(x+(n*13)%11-5,438-(n*29)%26),a+(n*37)%41-20,28+(n*17)%17,9.4,'trident',*K[n%2],veins=1) for n,(x,a) in enumerate((x,a) for x in range(58,316,25) for a in (-122,-58,-92,(142 if x<180 else 38)))]; [feuille(c,(x,440),90+d,46,10,'trident',*K[1],veins=1) for x,d in ((70,14),(110,-10),(180,8),(236,-12),(290,10))]
    def l3(c):
        for x,y,r,m in F: ca,cb=(('#e9e6f4','#ffffff'),('#f0a8c4','#fcd4e2'),('#d8779c','#f0a4be'))[m]; soleil(c,x,y,r,((26,1,.075,ca,cb),(26,.90,.07,ca,cb)),(.34,'#d9952a','#ffd45a'))
    return 'mur','aube',[l1,l2,l3]
def jacee():
    b=(180,522); F=((180,170,34),(94,236,28),(270,226,29),(136,308,22),(238,310,22)); K=(('#4a8c6c','#70ac88','#e0f2d8'),('#3f8060','#64a07c','#d4eccc'))
    def l1(c):
        rosette(c,b,112,16,'lance',K,(-172,-148,-124,-56,-32,-8),.1,veins=0)
        for x,y,r in F: q=tige(c,(b,(180+(x-180)*.45,(y+522)/2),(x,y+r*1.2)),5 if r>30 else 4,3.4,'#9a8a6a'); [feuille(c,q[j],di(q,j)+s_*48,44-j*.6,6.6,'lance',*K[0],veins=0) for j,s_ in ((12,-1),(20,1),(29,-1))]
    def l2(c):
        for x,y,r in F:
            for i in range(15): a=-90+(i-7)*21; p=np.array([x,y]); petale(c,p,a,r*1.10,r*.07,'#a8488c','#d480b8','spatule'); e=p+unit(r_(a))*r*.94; [petale(c,e,a+d,r*.40,r*.075,'#c868a8','#eaa4d0','lance') for d in (-40,-14,14,40)]
            [petale(c,(x,y-r*.05),-90+(i-6)*12,r*.76,r*.06,'#8a3678','#bc62a4','spatule') for i in range(13)]; [c.line(s3([(x+r*.5*math.cos(t),y-r*.1+r*.5*math.sin(t)),(x+r*.66*math.cos(t),y-r*.1+r*.66*math.sin(t))]),'#f8e0f0',1.4) for t in np.linspace(-2.7,-.4,9)]
            feuille(c,(x,y+r*1.24),-90,r*1.44,r*.62,'ovale','#7a5234','#a87a4c','#d8b07a',veins=0)
            for yy,w,n in ((1.02,.30,3),(.80,.46,4),(.56,.56,5),(.32,.58,5)): [(petale(c,(x+(i-(n-1)/2)*r*w*2/n,y+r*yy),90,r*.24,r*.12,'#8a5e3a','#c89a64','petale')) for i in range(n)]
    return 'colline','ete',[l1,l2]
RECETTES=plantes8.RECETTES; th_=RECETTES; RECETTES.clear(); RECETTES.update({'spartium-junceum':genet,'parthenocissus-tricuspidata':vierge,'pyracantha-coccinea':ardent,'sedum-acre':poivre,'sedum-album':orpinblanc,'fumaria-officinalis':fumeterre,'buddleja-davidii':papillons,'cornus-sanguinea':cornouiller,'silene-latifolia':compagnon,'verbena-officinalis':verveine,'valeriana-officinalis':valeriane,'ajuga-reptans':bugle,'linaria-vulgaris':linaire,'verbascum-sinuatum':sinuee,'myosotis-arvensis':myosotis,'knautia-arvensis':knautie,'oenothera-glazioviana':onagre,'serapias-vomeracea':serapias,'equisetum-ramosissimum':prele,'erigeron-karvinskianus':karvinski,'centaurea-jacea':jacee})
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p: print(p.map(rendre,sys.argv[1:] or list(RECETTES)))
