"""Dixieme lot : communes, fin des fleurs et plantes d'eau (202 a 234)."""
from plantes10 import *
import plantes10
EAU=('#5f97ae','#cfe6ea'); FOND=('#4a7f9c','#a9d0de')
def eau(y,ph=.4): return onde(y,5,*EAU,ph)
KE=(('#2f7a62','#4f9f7c','#cdf0d4'),('#3a8a6c','#5fb08a','#dcf8dc'))
def courbe(P,n=40): return bez3(*[np.array(p,float) for p in P],np.linspace(0,1,n))
def liane(c,P,w,col,w1=None): q=courbe(P); c.fill(s3(taper(q,w,w1 or w*.6)),col); return q
def grapp(c,p,n,r,col,hl,ax,k=1): 
    for i in range(n): a=r_(20+i*140/max(1,n-1)); e=np.asarray(p)+np.array([math.cos(a)*15*k,math.sin(a)*13*k+4]); c.line(s3([p,e]),ax,1.7); boule(c,e[0],e[1],r,col,hl)
def amarpench():
    F=((180,170,-92,78),(104,220,-112,60),(256,214,-68,60),(54,306,-128,44),(306,300,-52,44)); K=(('#5f8f5e','#8ab67c','#eef4cc'),('#507f50','#7aa66c','#dee8ba')); Q=[]
    def l1(c):
        for x,y,a,L in F: Q.append(tige(c,(B0,(180+(x-180)*.75,(y+522)/2+26),(x,y+30)),5.6,3.6,'#b8605a'))
        [Q.append(tige(c,(B0,(180+d*.6,500),(180+d,478)),4,2.4,'#b8605a')) for d in (-130,130)]
        for i,js in enumerate(((5,13,21,29),(12,21,30),(12,21,30),(14,26),(14,26),(20,36),(20,36))):
            for n,j in enumerate(js):
                for s_ in (-1,1): p=Q[i][j]; a=di(Q[i],j)+s_*62; l=42-n*5; e=p+unit(r_(a))*12; feuille(c,e,a,l,l*.36,'ovale',*K[(n+(s_>0))%2],veins=3,pet=p,pc='#c07a6a'); c.circ((*(s3(e+unit(r_(a))*l*.98)),),2.2*S,'#eef4cc')
    return 'ville','aube',[l1,lambda c:[epidense(c,(x,y+30),a,L,15 if L>70 else 12,(('#a87a52','#d0a878'),('#8f9a5a','#b8c480'),('#b86a5a','#dc9684')),n=int(L*.55),l=.62,w=.2,kind='goutte',fin=.4,ec=50) for x,y,a,L in F]]
def ache():
    K=(('#3f9458','#66b874','#e0f8c4'),('#358249','#54a262','#d0eeb4')); Q=[]; F=((230,150,24),(104,206,21),(268,250,20),(76,320,18))
    def feu(c,p,a,L,n,K,cv=0):
        P=[rep(p,a,L,cv,u,0) for u in np.linspace(0,L,20)]; c.line(s3(P),'#8fc27a',3)
        for i in range(n): u=L*(.28+.62*i/n); q=rep(p,a,L,cv,u,0); d=a+math.degrees(cv*u/L); [feuille(c,q,d+s_*70,L*.24*(1-.05*i),L*.095,'goutte',*K,crn=.12,k=7,veins=2) for s_ in (-1,1)]
        feuille(c,P[-1]-unit(r_(a+math.degrees(cv)))*4,a+math.degrees(cv),L*.27,L*.11,'goutte',*K,crn=.12,k=7,veins=2)
    def l1(c):
        q=liane(c,((120,522),(190,440),(110,300),(196,170)),7,'#7fb86a'); Q.append(q); [c.circ((*s3(q[j]),),4.6*S,'#b8dc9a') for j in (8,16,24,32)]
        for j,s_,L in ((3,1,150),(8,-1,112),(13,1,140),(19,-1,122),(25,1,104),(30,-1,96),(36,1,60),(38,-1,70)): feu(c,q[j],-90+s_*62,L,4,K[j%2],s_*.15)
    def l2(c):
        for x,y,r in F: j=int(np.argmin(np.abs(Q[0][:,1]-(y+36)))); c.line(s3([Q[0][j],((Q[0][j][0]+x)/2,y+34),(x,y+r*.8)]),'#8fc27a',2.4); ombj(c,x,y,r,8,'#dfe2f0','#ffffff','#a8c890',k=6,pl=.5,rr=.085)
    return 'canal','hiver',[l1,eau(484),l2]
def panais():
    K=(('#5a9a4e','#86c06e','#eef8c4'),('#4c8a42','#74aa5e','#deecb4')); F=((180,160,58),(82,222,42),(278,214,43),(126,304,30),(238,298,30)); Q=[]
    def l1(c):
        Q.extend(pieds(c,F,w=8,col='#a8b85e',k=.38,e=34)); [c.line(s3(q+[d,0]),'#d0dc8a',1.2) for q in Q[:3] for d in (-1.6,1.6)]
        for i,j,s_,L in ((0,1,-1,140),(0,1,1,140),(0,8,-1,112),(0,8,1,112),(1,18,-1,60),(2,18,1,60)): pinnee(c,Q[i][j],-90+s_*64,L,3,L*.27,*K[(j+(s_>0))%2],kind='ovale',cv=s_*.25,ratio=.52,tk=1.15,crn=.16,k=7)
    return 'colline','ete',[l1,lambda c:[ombj(c,x,y,r,17 if r>50 else 11,'#d8a820','#ffd84a','#a8b85e',k=8,pl=.40,rr=.058) for x,y,r in F]]
def torinoeud():
    K=(('#5a946a','#86ba8a','#ecf8d6'),('#4c845a','#74aa7a','#dcf0c6')); Q=[]; T4=(((180,522),(168,380),(196,260),(178,130)),((176,522),(120,430),(100,340),(78,214)),((184,522),(240,430),(262,330),(284,206)),((172,522),(90,490),(50,430),(38,350)),((188,522),(270,490),(312,430),(324,346)))
    def fin(c,p,a,L,K):
        c.line(s3([p,p+unit(r_(a))*L]),K[0],2)
        for u in (.3,.55,.8):
            for s_ in (-1,1): e=p+unit(r_(a))*L*u; f=e+unit(r_(a+s_*52))*L*(.36-.22*u); c.line(s3([e,f]),K[0],1.7); [feuille(c,f-unit(r_(a+s_*52))*3+0,a+s_*52+z,L*.13,L*.035,'lance',*K,veins=0) for z in (-32,0,32)]
        [feuille(c,p+unit(r_(a))*L*.94,a+z,L*.15,L*.04,'lance',*K,veins=0) for z in (-30,0,30)]
    def l1(c):
        for i,P in enumerate(T4): q=liane(c,P,4 if i<3 else 3.2,'#a08a80'); Q.append(q); [fin(c,q[j],di(q,j)+s_*58,(64 if i==0 else 52)-n*4,K[n%2]) for n,(j,s_) in enumerate(((6,1),(13,-1),(20,1),(27,-1),(34,1)) if i<3 else ((12,1),(24,-1)))]
    def l2(c):
        for i,q in enumerate(Q):
            for n,(j,s_) in enumerate(((13,1),(20,-1),(27,1),(34,-1),(39,0)) if i<3 else ((18,-1),(30,1),(39,0))):
                p=q[j]+np.array([s_*8,-2]); [bille(c,p[0]+dx,p[1]+dy,4.6,'#8f8a5a','#d8cc9a',11,.6) for dx,dy in ((-6,0),(6,1),(0,-7),(0,6))]; [petale(c,(p[0]+dx,p[1]+dy-8),72*z,3.4,1.5,'#f0d0dc','#ffffff','petale') for dx,dy in ((-5,-4),(6,-3)) for z in range(5)]
    return 'colline','aube',[l1,l2]
def buglosse():
    F=((180,150,1.15),(96,212,.95),(266,204,.95),(52,304,.8),(310,298,.8)); K=(('#4f8a72','#78b094','#eaf6e4'),('#427a62','#689f82','#daeed2')); Q=[]
    def l1(c):
        Q.extend(pieds(c,F,w=6,col='#8a9a6a',k=.5,e=16)); [poils(c,q,24,9,'#f8fbec') for q in Q]
        for i,js in enumerate(((2,8,14,20,27),(14,22,30),(14,22,30),(20,30),(20,30))):
            for n,j in enumerate(js):
                s_=1 if (i+n)%2 else -1; l=(104-n*13) if i==0 else 50-n*5; [feuille(c,Q[i][j],-90+z*(60-n*3),l,l*.17,'lance',*K[(n+(z>0))%2],veins=0,crn=.32,k=6,cv=z*.2) or [c.line(s3([rep(Q[i][j],-90+z*(60-n*3),l,z*.2,l*u,v*l*.12),rep(Q[i][j],-90+z*(60-n*3),l,z*.2,l*u+5,v*l*.24)]),'#fbfdf2',1.2) for u in (.25,.45,.65,.8) for v in (-1,1)] for z in ((-1,1) if i==0 else (s_,))]
    def l2(c):
        for x,y,k in F:
            for n,(dx,dy) in enumerate(((0,-20),(-20,-8),(20,-8),(-31,10),(31,10),(0,2))): X,Y=x+dx*k,y+dy*k; feuille(c,(X,Y+12*k),-90+dx*.8,17*k,5*k,'lance',*K[n%2],veins=0); (fleur5(c,X,Y,11.5*k,.46,'#3f62c8','#86a4f4',-90+n*21,'petale','#ffffff',.26) if n!=5 else boule(c,X,Y,5*k,'#b87ac0','#f4dcf8'))
    return 'colline','crepuscule',[l1,l2]
def myo(F,K,scene,amb,kf,crosse):
    Q=[]
    def l1(c):
        rosette(c,B0,72,13,'spatule',K,(-176,-150,-122,-58,-30,-4),.1,veins=1); Q.extend(pieds(c,F,w=3.6,col='#8fa872',k=.5)); [poils(c,q,24,6,'#f6faea') for q in Q]
        for i,q in enumerate(Q): alt(c,q,(7,13,19),34 if i else 40,6,'spatule',K,46,s0=1 if i%2 else -1,veins=0)
    def l2(c):
        for i,q in enumerate(Q):
            k=kf*(1.1 if i==0 else .95)
            for n,j in enumerate(range(17,40,3)): s_=1 if n%2 else -1; p=q[j]; e=p+np.array([s_*7*k,-4*k]); c.line(s3([p,e]),'#8fa872',1.6); (fleur5(c,e[0],e[1],7.6*k*(.8+.03*n),.46,'#6a94dc','#b4d0fc',-90+n*25,'petale','#ffe98a',.28) if n>3 else boule(c,e[0],e[1],4*k,'#8fa872','#eef6d4'))
            if crosse:
                x,y=q[39]; s_=1 if i%2 else -1; P=[(x,y)]; 
                for t in np.linspace(0,1,34): an=r_(-90+s_*(20+t*t*340)); P.append((P[-1][0]+(2.3-1.6*t)*k*math.cos(an),P[-1][1]+(2.3-1.6*t)*k*math.sin(an)))
                c.line(s3(P),'#8fa872',2.2); [boule(c,*P[g],(3.4-g*.06)*k,'#c890b4','#fbe4f0') for g in range(8,34,5)]; fleur5(c,P[4][0]-s_*5,P[4][1]-4,8.4*k,.46,'#6a94dc','#b4d0fc',0,'petale','#ffe98a',.28)
            else: fleur5(c,q[39][0],q[39][1]-3,8*k,.46,'#6a94dc','#b4d0fc',0,'petale','#ffe98a',.28)
    return scene,amb,[l1,l2]
def myoraide(): return myo(((180,170),(132,206),(228,200),(88,254),(272,248),(156,250),(206,246)),(('#6a9a68','#96c08a','#f2fae0'),('#5a8a58','#84ae78','#e2eed0')),'ville','hiver',.95,False)
def myorameux(): return myo(((180,150),(96,196),(264,190),(52,280),(308,272),(136,264),(226,258)),(('#5a9470','#86ba92','#eefae0'),('#4c8460','#74a880','#deeed0')),'colline','ete',1.12,True)
def cabomba():
    Q=[]
    def ev(c,p,a,r,K):
        c.line(s3([p,p+unit(r_(a))*r*.4]),K[0],2); o=p+unit(r_(a))*r*.35
        for d in range(-75,76,15): e=o+unit(r_(a+d))*r*.62; c.line(s3([o,e]),K[1],1.6); [c.line(s3([o+(e-o)*.55,e+unit(r_(a+d+z))*r*.06+(unit(r_(a+d+z))*r*.10)]),K[2],1.3) for z in (-24,24)]
    def l1(c):
        for i,P in enumerate((((180,530),(150,440),(210,320),(180,214)),((120,530),(60,450),(110,340),(84,244)),((240,530),(300,450),(250,340),(280,240)))):
            q=liane(c,P,4,'#7a9a5e'); Q.append(q); [ev(c,q[j],di(q,j)+s_*78,46 if i==0 else 38,('#7cc070','#b0e498','#e8fcd0') if n%2 else ('#6ab888','#9cdcb0','#dcfae0')) for n,j in enumerate(range(4,37,5)) for s_ in (-1,1)]
    def l2(c):
        for i,q in enumerate(Q): x,y=q[39]; c.line(s3([(x,y+4),(x+3,y-20),(x,y-34)]),'#a8b87a',2.6); etoile6(c,x,y-42,21 if i==0 else 17,i*20,'#eceefb','#ffffff',None,('#f4e08a','#f2c43a'),.44); [feuille(c,(x+s_*20,y-6),0 if s_>0 else 180,24,3.6,'ovale','#5f9a5e','#8cc080','#e4f6cc',veins=0) for s_ in (-1,1)]
    return 'canal','ete',[onde(206,5,*FOND,.2),l1,l2]
def cornifle():
    ST=(((180,530),(210,420),(150,280),(184,130),1.15),((110,530),(60,430),(110,320),(80,216),.9),((250,530),(300,430),(250,320),(282,206),.9))
    def mk(P):
        *P,k=P
        def f(c):
            q=liane(c,P,4.6*k,'#6a8f52',3*k)
            for n,j in enumerate(range(2,40,3)):
                w=(1-.012*j)*k; w=w*(.72 if j>33 else 1); C=(('#6fbc62','#a4e08a','#e0fcc0'),('#5aa856','#8cd07a','#d0f4b0'))[n%2]
                for a in (-168,-140,-112,-68,-40,-12):
                    d=di(q,j)+90+a; e=q[j]+unit(r_(d))*15*w; c.line(s3([q[j],e]),C[0],3.6*w)
                    for z in (-24,24): m=e+unit(r_(d+z))*11*w; c.line(s3([e,m]),C[1],3*w); [c.line(s3([m,m+unit(r_(d+z+y))*9*w]),C[1],2.2*w) for y in (-16,16)]
            boule(c,*q[39],7*k,'#8cc86a','#f0fcc8')
        return f
    return 'canal','aube',[onde(120,5,*FOND,.8)]+[mk(P) for P in ST[1:]+ST[:1]]+[lambda c:[c.circ((x*S,y*S),r*S,'#ffffff',.45) for x,y,r in ((132,190,4),(140,172,3),(236,250,4),(228,232,2.6),(60,170,3),(306,170,3.4))]]
def orpincourt():
    K=(('#6f9aa0','#a4c8c4','#eefafa'),('#a87a92','#cfa4b4','#fbe8f0'),('#5f8a94','#94b8b6','#e0f2f2')); Q=[]
    def bl(c,P,w,k):
        q=tige(c,P,w,w*.7,'#a8707a')
        for n,j in enumerate(range(2,40,3)):
            for s_ in (-1,1): p=q[j]+unit(r_(di(q,j)+s_*80))*5.4*k; ca=K[(n+(s_>0))%3]; c.circ((*s3(p),),5*k*S,ca[0]); c.circ((*s3(p+np.array([-1.2,-1.4])*k),),3.2*k*S,ca[1]); c.circ((*s3(p+np.array([-1.8,-2.2])*k),),1.1*k*S,ca[2])
        return q
    def l0(c): [bl(c,((x,440),(x+d*.4,410),(x+d,h)),3,.95) for x,d,h in ((44,-14,372),(76,-6,354),(108,6,342),(140,-8,330),(172,4,322),(204,8,330),(236,-4,342),(268,8,350),(302,12,370))]
    def l1(c): [bl(c,((x,430),(x+d*.4,466),(x+d,h)),3,.9) for x,d,h in ((60,-14,492),(100,-6,504),(140,8,496),(180,-4,508),(222,8,498),(264,4,504),(302,14,490))]; Q.extend(bl(c,((x0,420),((x0+x)/2,(y+420)/2),(x,y+16)),3.2,.86) for x0,x,y in ((170,180,196),(130,104,238),(220,258,232),(96,60,292),(264,304,286)))
    def l2(c):
        for i,q in enumerate(Q):
            x,y=q[39]; R=36 if i==0 else 28; E=[(x+R*math.sqrt((m+.5)/9)*math.cos(m*2.4),y-R*.4+R*.55*math.sqrt((m+.5)/9)*math.sin(m*2.4)) for m in range(9)]; [c.line(s3([(x,y),(a,b)]),'#c08a92',1.7) for a,b in E]; [fleur5(c,a,b,11,.36,'#e6e4f2','#ffffff',-90+n*31,'petale','#e8c8d4',.24) for n,(a,b) in enumerate(sorted(E,key=lambda e:e[1]))]
    return 'mur','crepuscule',[l0,l1,l2]
def rosep(c,x,y,r,K,o=0):
    for m,(n,l) in enumerate(((9,1),(8,.76),(6,.5),(4,.28))): [feuille(c,(x,y),360*i/n+m*21+o,r*l,r*l*.30,'spatule',*K[m%len(K)],veins=0) for i in range(n)]
def orpalmer():
    K=(('#7a9e96','#a8c8bc','#f0faf0'),('#6a8e86','#98b8ac','#e2f0e2'),('#8aae9e','#b8d4c4','#f8fdf4')); F=((180,166,1.15),(88,214,.95),(274,206,.95),(136,266,.8),(232,260,.8)); R_=((64,404,32),(128,392,38),(196,386,40),(262,396,37),(312,414,28),(94,452,34),(170,452,38),(246,456,34),(136,500,26),(214,502,26))
    def l1(c): [tige(c,((180+(x-180)*.7,410),(180+(x-180)*.9,(y+410)/2),(x,y+18)),4,3,'#a8867a') for x,y,k in F]; [feuille(c,(180+(x-180)*.84,(y+410)/2+dy),-90+s_*50,20,6,'spatule',*K[0],veins=0) for x,y,k in F for dy,s_ in ((-26,1),(0,-1),(26,1))]
    def l2(c): [rosep(c,x,y,r,K,n*17) for n,(x,y,r) in enumerate(R_)]
    def l3(c):
        for x,y,k in F:
            for n,(dx,dy) in enumerate(((0,-26),(-26,-12),(26,-12),(-14,8),(14,8),(-38,8),(38,8),(0,-8))): X,Y=x+dx*k,y+dy*k; c.line(s3([(x,y+20*k),(X,Y)]),'#c8a07a',1.8); [petale(c,(X,Y),-90+72*i+n*23,15*k,3.9*k,'#e09a1e','#ffcb42','lance') for i in range(5)]; [c.circ(((X+7.6*k*math.cos(t))*S,(Y+7.6*k*math.sin(t))*S),1.4*S,'#c8602a') for t in np.linspace(.3,5.9,8)]; c.circ((X*S,Y*S),2.6*k*S,'#fff0a0')
    return 'mur','hiver',[l1,l2,l3]
def orpineleve():
    K=(('#6f9a86','#a0c4aa','#f0fae6'),('#5f8a76','#90b49a','#e0f0d6')); F=((180,150,52),(88,216,40),(270,208,42)); Q=[]
    def l1(c):
        [grasse(c,P,5,K,24,6.4,11) for P in (((70,440),(50,400),(58,352)),((120,440),(110,396),(124,340)),((180,440),(176,392),(184,330)),((240,440),(250,396),(236,340)),((292,440),(312,400),(302,350)))]
        for x,y,r in F: q=grasse(c,((180+(x-180)*.8,430),(180+(x-180)*.95,(y+430)/2),(x,y+r*.6)),6,K,21,5.4,13); Q.append(q)
        [grasse(c,P,4.6,K,21,5.8,8) for P in (((90,440),(70,476),(94,510)),((160,440),(150,480),(164,512)),((214,440),(228,480),(210,512)),((280,440),(300,476),(276,508)))]
    def l2(c):
        for x,y,r in F:
            N=int(r*.62); E=sorted([(x+r*math.sqrt((m+.5)/N)*math.cos(m*2.4),y+r*.42*math.sqrt((m+.5)/N)*math.sin(m*2.4)) for m in range(N)],key=lambda e:e[1]); [c.line(s3(bez(np.array([x,y+r*.6]),np.array([(x+a)/2,y+r*.4]),np.array([a,b]),np.linspace(0,1,10))),'#a0b87a',2) for a,b in E]
            for n,(a,b) in enumerate(E): [petale(c,(a,b),-90+60*i+n*17,8.4,2.4,'#d8dca0','#fbfbd8','lance') for i in range(6)]; [c.line(s3([(a,b),(a+6*math.cos(t),b+6*math.sin(t))]),'#fffff0',1) for t in np.linspace(0,5.4,6)]; c.circ((a*S,b*S),1.8*S,'#a8c06a')
    return 'mur','ete',[l1,l2]
def rampeuph(K,ax,L,R,kind,N,fl,scene,amb,tache=False,crn=0):
    b=np.array([180,446.]); Q=[]
    def l1(c):
        for i in range(N): a=-180+i*360/N+5; u=unit(r_(a)); l=152*(1-.15*(i%2)); e=b+u*[l,l*.44]; o=np.array([-u[1],u[0]])*10*(1 if i%2 else -1); Q.append(tige(c,(b,b+u*[l*.5,l*.22]+o,e),3,1.5,ax))
        for a,l in ((-116,150),(-90,196),(-64,150),(-140,120),(-40,120)): Q.append(tige(c,(b,b+unit(r_(a))*l*.5+[6,0],b+unit(r_(a))*l),3,1.5,ax))
    def l2(c):
        for n,q in enumerate(Q):
            for j in range(7,40,5):
                for s_ in (-1,1): feuille(c,q[j],di(q,j)+s_*60,L,R,kind,*K[(n+(s_>0))%2],veins=0,lw=.9,crn=crn,k=5); 
                if j%2: e=q[j]+np.array([2,-3]); c.circ((*s3(e),),2.6*S,fl[0]); c.circ((*s3(e-np.array([.8,.8])),),1.2*S,fl[1])
    return scene,amb,[l1,l2]
def euphfiguier(): return rampeuph((('#5f9a78','#8cc09a','#ecf8e0'),('#8a7a6a','#b8a48a','#f4ecd4')),'#c87a6a',12.6,5.8,'ovale',15,('#e0a0a8','#fff0f0'),'ville','braise')
def euphprostree(): return rampeuph((('#4a7a62','#6f9f80','#d8ecc8'),('#7a4a52','#a06a70','#ecc8c4')),'#b03a52',10.4,4,'ovale',19,('#c85a6a','#ffe0e0'),'ville','nuit')
def euphverru():
    F=((180,166,1.1),(92,214,.92),(268,206,.92),(136,276,.82),(228,270,.82)); K=(('#4f945a','#7aba78','#e4f8c4'),('#42824c','#68a266','#d4ecb4')); Q=[]; J=(('#c8b82e','#ecdc62','#fbf8b8'),('#d4c63c','#f4e878','#fffcc8'))
    def l1(c): Q.extend(pieds(c,F,w=5,col='#a8885e',k=.42,e=26)); [alt(c,q,range(3,36,4),34,7,'ovale',K,54,.02,.1,s0=1 if i%2 else -1,veins=0) for i,q in enumerate(Q)]
    def l2(c):
        for x,y,k in F:
            [feuille(c,(x,y+26*k),a,24*k,8*k,'ovale',*K[n%2],veins=1) for n,a in enumerate((-172,-140,-40,-8))]
            for dx,dy in ((-32,-6),(-13,-22),(13,-22),(32,-6),(0,2)):
                X,Y=x+dx*k,y+dy*k; c.line(s3([(x,y+26*k),(X,Y)]),'#b0b04e',2.2); a0=math.degrees(math.atan2(Y-y-26*k,X-x)); [feuille(c,(X,Y),a0+d,15*k,8*k,'ovale',*J[d%2],veins=0) for d in (-120,121,0)]
                boule(c,X+2*k,Y-3*k,5.4*k,'#8a9a4a','#e8f0b0'); [c.circ(((X+2*k+3.6*k*math.cos(t))*S,(Y-3*k+3.6*k*math.sin(t))*S),1.3*k*S,'#c8783a') for t in (0,1.05,2.1,3.14,4.2,5.2)]
    return 'colline','nuit',[l1,l2]
def chlore():
    F=((180,140,30),(106,206,25),(256,198,25),(70,286,21),(296,280,21)); K=(('#6fa89a','#a0ccb8','#f0fcee'),('#5f988a','#90bca8','#e2f4e0')); Q=[]
    def l1(c):
        q=tige(c,(B0,(178,340),(180,160)),6,4,'#8fb8a0'); Q.append(q)
        for x,y,r in F[1:]: j=int(np.argmin(np.abs(q[:,1]-(y+86)))); Q.append(tige(c,(q[j],((q[j][0]+x)/2+(x-180)*.16,y+56),(x,y+r*.4)),4,3,'#8fb8a0'))
        for n,j in enumerate((3,10,17,24,31)): l=66-n*8; [feuille(c,q[j]+np.array([-s_*5,2]),(-20 if s_>0 else -160),l,l*.36,'ovale',*K[(n+(s_>0))%2],veins=0) for s_ in (-1,1)]; ell_(c,q[j][0],q[j][1]+1,11-n,7,'#a0ccb8')
        for t in Q[1:]: [feuille(c,t[20]+np.array([-s_*3,1]),(-26 if s_>0 else -154),26,9,'ovale',*K[(s_>0)*1],veins=0) for s_ in (-1,1)]
    def l2(c):
        for n,(x,y,r) in enumerate(F): [petale(c,(x,y),45*i+22+n*9,r,r*.24,'#ecba2a','#ffdf5a','petale') for i in range(8)]; [(c.line(s3([(x,y),(x+r*.36*math.cos(t),y+r*.36*math.sin(t))]),'#f8f0a0',1.6),c.circ(((x+r*.40*math.cos(t))*S,(y+r*.40*math.sin(t))*S),1.9*S,'#e8902a')) for t in np.linspace(.2,5.7,8)]; c.circ((x*S,y*S),r*.15*S,'#c8d86a')
    return 'colline','ete',[l1,l2]
def verteau(ST,scene,amb,y0,couronne,fleur,ax,ph=.3,pas=2,j1=40):
    def mk(st):
        *P,k=st
        def f(c):
            q=liane(c,P,4.4*k,ax,3*k)
            for n,j in enumerate(range(2,j1,pas)): couronne(c,q[j],di(q,j),k*(1 if j<33 else .74),n)
            fleur and fleur(c,q,k)
        return f
    return scene,amb,[onde(y0,5,*FOND,ph)]+[mk(s) for s in ST]
SW3=(((112,530),(60,440),(116,330),(84,232),.88),((250,530),(306,440),(244,330),(280,224),.88),((182,530),(214,420),(146,300),(182,196),1.12))
def myriophylle():
    def co(c,p,d,k,n):
        for a in (-150,-100,-80,-30,30,150):
            u=unit(r_(d+90+a)); L=(30 if a in(-150,-30) else 24)*k; e=p+u*L; c.line(s3([p,e]),'#5f8f5e',1.8); [c.line(s3([p+u*L*t,p+u*L*t+unit(r_(d+90+a+s_*48))*L*(.42-.26*t)]),'#c8ecaa' if n%2 else '#a8dc9c',1.6) for t in (.25,.42,.6,.78) for s_ in (-1,1)]
    def fl(c,q,k):
        x,y=q[39]; c.line(s3([(x,y),(x+2,y-62*k)]),'#c07a6a',3); [[boule(c,x+1+d*5*k,y-(8+i*9)*k,3.6*k,'#d8605a' if i>2 else '#e8b86a','#ffe8d8') for d in (-1,1,0)] for i in range(7)]
    return verteau(SW3,'canal','crepuscule',210,co,fl,'#b0706a',pas=4)
def f3(c,x,y,r,co='#ffd23a'): [petale(c,(x,y),-90+120*i,r,r*.52,'#e8eaf6','#ffffff','petale') for i in range(3)]; [boule(c,x+r*.2*math.cos(t),y+r*.2*math.sin(t),r*.11,co,'#fff4b0') for t in np.linspace(0,5.5,7)]
def egerie():
    K=(('#2f7f52','#4fa66e','#c8f0c0'),('#3a8f5e','#62b87c','#d8f8cc'))
    def co(c,p,d,k,n): [feuille(c,p,d+90+a+(n%2)*14,(29 if abs(math.cos(r_(a)))>.6 else 22)*k,3.9*k,'lance',*K[(n+m)%2],veins=0) for m,a in enumerate((-172,-140,-104,-76,-40,-8))]
    def fl(c,q,k): x,y=q[39]; c.line(s3([(x,y),(x+4,y-20),(x,y-36*k)]),'#a8c890',2.4); f3(c,x,y-44*k,19*k)
    return verteau(SW3,'canal','hiver',206,co,fl,'#5f9a5e',pas=2)
def elodee():
    K=(('#3f8a4a','#66b066','#dcf6b8'),('#4a9a54','#78c274','#e8fcc4'))
    def co(c,p,d,k,n): [feuille(c,p,d+90+a,19*k,5*k,'ovale',*K[(n+m)%2],veins=0) for m,a in enumerate((-164,-90,-16) if n%2 else (-130,-50,170,10))]
    def fl(c,q,k):
        for j,h in ((39,46),(30,0)):
            if h: x,y=q[39]; P=bez(np.array([x,y]),np.array([x+12,y-24]),np.array([x-4,y-h*k]),np.linspace(0,1,20)); c.line(s3(P),'#c8b8c8',1.6); f3(c,P[-1][0],P[-1][1]-5,11*k,'#d88ab0')
    ST=SW3+(((60,530),(20,470),(50,410),(36,330),.7),((310,530),(340,470),(312,410),(326,326),.7))
    return verteau(ST,'canal','ete',200,co,fl,'#6fa85e',ph=.9,pas=3)
def vallisneria():
    K=(('#2f7a5a','#4f9f78','#c8f0d0'),('#3a8a68','#60b088','#d8f8dc'))
    def l1(c): [feuille(c,(x+d,530),-90+a,l,6.4,'epee',*K[n%2],veins=1,cv=v) for x in (88,180,272) for n,(d,a,l,v) in enumerate(((-12,-10,250,-.35),(-6,-4,286,.3),(0,2,304,-.25),(6,6,276,.35),(12,12,236,.45),(-16,-18,190,-.5)))]
    def l2(c):
        for x,X,k in ((180,196,1.1),(90,72,.9),(270,292,.9)):
            t=np.linspace(0,1,150); y=510-(510-216)*t; P=np.stack([x+(X-x)*t+7*np.sin(t*60)*(1-t*.5),y+3*np.cos(t*60)],1); c.line(s3(P),'#d8e8b0',2); e=P[-1]; feuille(c,(e[0],e[1]+8),-90,20*k,4*k,'ovale','#8fae72','#bcd494','#f4fbd8',veins=0); f3(c,e[0],e[1]-14*k,10*k,'#e8a0b0')
    def l3(c): [c.circ((x*S,y*S),r*S,'#ffffff',.9) for x,y,r in ((150,206,2.4),(160,210,2),(226,204,2.4),(236,209,2),(112,208,2.2),(250,206,2),(134,203,2),(210,210,2.2))]
    return 'canal','aube',[onde(214,5,*FOND,.5),l1,l2,l3]
def jussieg():
    F=((180,150,40),(92,212,34),(272,204,35),(60,306,27),(306,300,27)); K=(('#3f8a5a','#66b07a','#e4f8cc'),('#357a4c','#549a68','#d4eebc')); Q=[]
    def l1(c):
        Q.extend(pieds(c,F,b=(180,528),w=6,col='#b8605a',k=.5,e=20))
        for i,js in enumerate(((4,9,14,19,24,29),(12,18,24,31),(12,18,24,31),(18,28),(18,28))): alt(c,Q[i],js,72 if i==0 else 50,10.6 if i==0 else 8,'lance',K,54,.05,.1,s0=1 if i%2 else -1,veins=3)
        [feuille(c,(x,482),a,34,10,'spatule',*K[n%2],veins=1) for n,(x,a) in enumerate(((40,-160),(84,-140),(276,-40),(322,-20),(130,-150),(230,-30)))]
    def l2(c):
        for n,(x,y,r) in enumerate(F): [petale(c,(x,y),-54+72*i+n*14,r*.72,r*.13,'#5f9a5e','#8cc07c','lance') for i in range(5)]; [petale(c,(x,y),-90+72*i+n*14,r,r*.46,'#ecb42a','#ffdc56','coeur' if 0 else 'petale') for i in range(5)]; [c.line(s3([(x+r*.25*math.cos(r_(-90+72*i+n*14+d)),y+r*.25*math.sin(r_(-90+72*i+n*14+d))),(x+r*.85*math.cos(r_(-90+72*i+n*14+d)),y+r*.85*math.sin(r_(-90+72*i+n*14+d)))]),'#d0921a',1.2,.7) for i in range(5) for d in (-9,0,9)]; c.circ((x*S,y*S),r*.2*S,'#d8b03a'); [boule(c,x+r*.27*math.cos(t),y+r*.27*math.sin(t),r*.06,'#fff0a0') for t in np.linspace(0,5.65,10)]
    return 'canal','crepuscule',[l1,eau(486),l2]
def jussiep():
    K=(('#4f9f52','#7ec872','#ecfcc8'),('#448f48','#6cb462','#dcf4b8')); Q=[]; F=((184,214,30),(86,262,25),(290,254,26),(138,330,23),(248,326,24))
    def l1(c):
        for P in (((-10,470),(90,400),(200,470),(360,420)),((370,510),(250,440),(140,520),(-10,440)),((40,530),(120,470),(230,500),(330,470))): q=liane(c,P,6,'#c0705e',5); Q.append(q); [feuille(c,q[j],-90+s_*(34+(j*7)%20),33,14,'spatule',*K[(j+(s_>0))%2],veins=2,pet=None) for j in range(3,39,5) for s_ in (-1,1)]
        for x,y,r in F: b_=np.array([x+(180-x)*.12,440]); q=tige(c,(b_,((b_[0]+x)/2+6,(440+y)/2),(x,y+r*.6)),5,3.4,'#c0705e'); [feuille(c,q[j],-90+s_*50,30,12,'spatule',*K[(j+(s_>0))%2],veins=2) for j,s_ in ((9,-1),(16,1),(23,-1),(30,1))]
    def l2(c):
        for n,(x,y,r) in enumerate(F): [petale(c,(x,y),-54+72*i+n*14,r*.6,r*.14,'#5f9a5e','#8cc07c','lance') for i in range(5)]; fleur5(c,x,y,r,.44,'#f0b82a','#ffe060',-90+n*14,'petale','#d8a83a',.18); [boule(c,x+r*.26*math.cos(t),y+r*.26*math.sin(t),r*.065,'#fff0a0') for t in np.linspace(0,5.65,10)]
    return 'canal','ete',[onde(420,5,*FOND,.3),l1,l2]
def patagg():
    K=(('#4a8f58','#72b474','#ecf8cc'),('#3f8049','#62a062','#dcecbc')); Q=[]
    def l1(c):
        rosette(c,B0,138,24,'goutte',K,(-170,-146,-120,-60,-34,-10),.08,veins=5)
        for P,w in ((((180,522),(182,330),(176,104)),7),(((180,360),(130,310),(106,170)),4.4),(((180,340),(236,290),(262,160)),4.4),(((180,410),(90,370),(58,246)),4),(((180,396),(272,350),(306,236)),4)): Q.append(tige(c,P,w,2.6,'#b8706a'))
    def l2(c):
        for i,q in enumerate(Q):
            for n,j in enumerate(range(17 if i==0 else 12,40,4 if i==0 else 5)):
                p=q[j]; k=(1.05 if i==0 else .86)*(1-.03*n); s_=1 if n%2 else -1; feuille(c,p,-90+s_*64,30*k*(1-.05*n),6*k,'lance',*K[n%2],veins=0)
                for m in range(9): t=m*.7; e=p+np.array([9*k*math.cos(t),5.4*k*math.sin(t)]); feuille(c,e,90,9*k,3.4*k,'ovale','#a8584a' if m%3 else '#8a9a52','#d0846a' if m%3 else '#b8c87a','#f8e0c0',veins=0); c.circ((e[0]*S,(e[1]+4*k)*S),1.7*k*S,'#fbe8c4')
    return 'canal','ete',[l1,l2]
PTS['violon']=[(0,.02),(.02,.40),(.12,.66),(.24,.70),(.34,.44),(.42,.38),(.54,.60),(.70,.68),(.86,.46),(1,0)]
def patbelle():
    K=(('#3f8a60','#66b080','#e4f6d0'),('#357a50','#549a6c','#d4eabf')); Q=[]
    def l1(c):
        [feuille(c,B0,a,l,36,'violon',*K[n%2],veins=4,cv=v,lw=2,crn=.05,k=9) for n,(a,l,v) in enumerate(((-172,128,.25),(-8,128,-.25),(-146,138,.15),(-34,138,-.15),(-118,120,.05),(-62,120,-.05)))]
        q=tige(c,(B0,(180,330),(180,110)),8,3,'#a85a5e'); Q.append(q)
        for j,s_,l in ((14,-1,130),(17,1,130),(22,-1,104),(25,1,104),(30,-1,72),(33,1,72)): p=q[j]; Q.append(tige(c,(p,p+np.array([s_*l*.6,-l*.12]),p+np.array([s_*l*.95,-l*.52])),4,2.4,'#a85a5e'))
    def l2(c):
        for i,q in enumerate(Q):
            for n,j in enumerate(range(26 if i==0 else 9,40,5 if i==0 else 6)):
                p=q[j]; k=.95 if i else 1.05
                for m in range(7): a=di(q,j)+m*51; e=p+unit(r_(a))*8*k; feuille(c,p,a,15*k,5.4*k,'coeur',*((('#8a9a4e','#b8c878','#f4f4c8'),('#b0604e','#d8886a','#fbe0c0'))[(m+n)%2]),veins=0); [c.line(s3([e,e+unit(r_(a+z))*7*k]),'#fbe8c8',1.1) for z in (-50,50)]; c.circ((*s3(e),),1.6*k*S,'#fff0d0')
    return 'ville','crepuscule',[l1,l2]
def potapeigne():
    Q=[]; K=(('#3f7f58','#64a878','#cdeec4'),('#4f8f5e','#7ab884','#dcf8cc'))
    def l1(c):
        for P in (((180,530),(150,440),(200,340),(176,200)),((110,530),(70,450),(110,350),(76,236)),((250,530),(300,450),(250,350),(288,230))):
            q=liane(c,P,3.6,'#a8a06a'); Q.append(q)
            for n,j in enumerate(range(3,37,4)):
                s_=1 if n%2 else -1; b=q[j]; m=b+unit(r_(di(q,j)+s_*30))*34; c.line(s3([b,m]),'#8fae6e',2); [feuille(c,m,di(q,j)+s_*30+z,46-abs(z)*.5,1.9,'epee',*K[(n+(z>0))%2],veins=0,cv=-s_*.3) for z in (-26,-12,2,16,30)]
    def l2(c):
        for q in Q:
            x,y=q[39]; c.line(s3([(x,y),(x+2,y-66)]),'#c8a87a',2.4)
            for i,g in enumerate((16,28,40,50,58)): [boule(c,x+1+d*5.4,y-g,4,'#a87a5a' if i%2 else '#8f9a5e','#f4ecc8') for d in (-1,1)]
    return 'canal','aube',[onde(192,5,*FOND,.7),l1,l2]
def renpetite():
    F=((180,176),(110,216),(250,210),(72,276),(290,270),(144,270),(218,266)); K=(('#5a9a52','#88c078','#f0fad0'),('#4c8a46','#76ac68','#e0eec0')); Q=[]; L=((72,410,34,-150),(290,410,34,-30),(126,384,34,-120),(238,384,34,-60),(180,408,38,-90),(98,470,34,-165),(266,470,34,-15),(152,480,32,-110),(212,480,32,-70))
    def l1(c): Q.extend(pieds(c,F,w=3.4,col='#8fae6a',k=.5)); [poils(c,q,20,7,'#fafdec') for q in Q]; [([c.line(s3([(x+r*.9*math.cos(t),y+r*.9*math.sin(t)),(x+r*1.16*math.cos(t),y+r*1.16*math.sin(t))]),'#fafdec',1.1,.9) for t in np.linspace(0,6.2,30)],ronde(c,x,y,r,a,K[n%2],(180+(x-180)*.3,518),5,.34)) for n,(x,y,r,a) in enumerate(L)]
    def l2(c):
        for n,(x,y) in enumerate(F): r=15 if n else 17; [petale(c,(x,y),-54+72*i+n*20,r*1.05,r*.26,'#8fae5e','#bcd48a','ovale') for i in range(5)]; [petale(c,(x,y),-90+72*i+n*20,r*(1 if (i+n)%3 else .7),r*.30,'#e8b42a','#ffe060','petale') for i in range(5)]; boule(c,x,y,r*.38,'#8fae4a','#f0f8b8')
        for x,y in ((206,328),(152,334)): c.line(s3([(180,440),(180+(x-180)*.6,390),(x,y)]),'#8fae6a',2.2); [petale(c,(x,y),i*45,11,5,'#8a7a3e','#b8a45e','ovale') for i in range(8)]; [c.circ(((x+6*math.cos(t))*S,(y+6*math.sin(t))*S),1.1*S,'#f4e8b0') for t in np.linspace(0,5.6,9)]
    return 'colline','nuit',[l1,l2]
def grenouillette():
    F=((180,186,30),(92,226,26),(268,220,27),(138,270,22),(230,268,22),(48,290,20),(314,286,20)); K=(('#3f8f5e','#66b47e','#def6cc'),('#357f50','#549f6a','#ceeabc')); L=((60,346,27),(116,356,29),(180,344,31),(244,356,29),(302,346,27))
    def l1(c):
        for x in (70,125,180,236,292):
            q=liane(c,((x+(180-x)*.3,530),(x-14,470),(x+16,420),(x,360)),3,'#8fae72')
            for n,j in enumerate(range(3,34,5)):
                for s_ in (-1,1): a=di(q,j)+s_*62; p=q[j]; [c.line(s3([p,p+unit(r_(a+z))*16,p+unit(r_(a+z))*16+unit(r_(a+z*1.8+y))*15]),'#5fa878' if n%2 else '#86c890',1.6) for z in (-26,0,26) for y in (-14,14)]
    def l2(c): [ronde(c,x,y,r,-90,K[n%2],None,5,.40) for n,(x,y,r) in enumerate(L)]; [tige(c,((x+(180-x)*.12,344),(x+(180-x)*.06,(y+344)/2),(x,y)),3.2,2.6,'#8fae72') for x,y,r in F]
    def l3(c):
        for n,(x,y,r) in enumerate(F): [petale(c,(x,y),-90+72*i+n*17,r,r*.40,'#e6e8f6','#ffffff','petale') for i in range(5)]; [petale(c,(x,y),-90+72*i+n*17,r*.42,r*.20,'#f0be2e','#ffe27a','petale') for i in range(5)]; [boule(c,x+r*.22*math.cos(t),y+r*.22*math.sin(t),r*.06,'#f4c43a','#fff4c0') for t in np.linspace(0,5.7,11)]; c.circ((x*S,y*S),r*.12*S,'#a8c05a')
    return 'canal','nuit',[onde(338,5,*FOND,.6),l1,l2,l3]
def aphanes():
    K=(('#5a9a6e','#8cc494','#f0fae2'),('#4c8a5e','#7ab082','#e2f0d2')); Q=[]; T5=(((180,520),(170,400),(196,290),(178,186)),((176,520),(120,440),(120,340),(88,236)),((184,520),(240,440),(244,330),(276,228)),((170,520),(90,500),(56,440),(42,360)),((190,520),(270,500),(306,440),(320,354)))
    def ev(c,p,a,r,k):
        for d in (-50,0,50): [feuille(c,p,a+d+z,r*(1 if z==0 else .88),r*.13,'spatule',*K[(k+(d==0))%2],veins=0) for z in (-15,15,0)]
    def l1(c):
        for i,P in enumerate(T5): q=liane(c,P,3.4,'#a89a72'); Q.append(q); poils(c,q,18,5,'#fafdf0'); [ev(c,q[j]+unit(r_(di(q,j)+(1 if n%2 else -1)*56))*7,di(q,j)+(1 if n%2 else -1)*56,(34 if i<3 else 28)-n*.8,n) for n,j in enumerate(range(5,38,5))]; ev(c,q[39],di(q,39),26,0)
    def l2(c):
        for q in Q:
            for n,j in enumerate(range(8,38,5)): p=q[j]; s_=-1 if n%2 else 1; [(petale(c,p+np.array([s_*(6+dx),dy]),45+90*m,3.8,1.7,'#a8b85e','#dce89a','petale')) for dx,dy in ((0,0),(6,-4),(2,-8)) for m in range(4)]
    return 'ville','aube',[l1,l2]
def gparis():
    K=(('#5a9470','#86bc92','#ecf8dc'),('#4c8460','#74aa80','#dceecc')); Q=[]; T6=(((180,440),(172,340),(200,240),(180,120)),((176,440),(120,360),(118,270),(84,180)),((184,440),(240,360),(244,260),(278,172)),((172,440),(90,400),(60,330),(40,270)),((188,440),(270,400),(304,330),(322,262)),((180,440),(130,480),(110,500),(92,512)),((184,440),(230,480),(250,500),(268,512)))
    def l1(c):
        for i,P in enumerate(T6):
            q=liane(c,P,3,'#a88a72',1.8); Q.append(q)
            for n,j in enumerate(range(5,(34 if i<5 else 39),6)): L=20-n*.7; [feuille(c,q[j],di(q,j)+90+a,L*(1 if abs(math.cos(r_(a)))>.6 else .8),L*.12,'lance',*K[m%2],veins=0) for m,a in enumerate((-170,-135,-100,-80,-45,-10,150))]
    def l2(c):
        for i,q in enumerate(Q[:5]):
            for n,j in enumerate(range(17,40,4)):
                for s_ in (-1,1):
                    a=di(q,j)+s_*52; e=q[j]+unit(r_(a))*(24-n*1.6); c.line(s3([q[j],e]),'#a88a72',1.3)
                    for z in (-34,0,34): f=e+unit(r_(a+z))*9; c.line(s3([e,f]),'#a88a72',1); [petale(c,f,45+90*m,3.6,1.5,'#d8b8b0','#fbece4','petale') for m in range(4)]
    return 'mur','hiver',[l1,l2]
def kick(K,feu,ca,cb,ha,hb,scene,amb,T7):
    Q=[]
    def l1(c):
        for i,P in enumerate(T7): q=liane(c,P,3.8,'#a8a07a'); Q.append(q); poils(c,q,24,6,'#fafcec'); [feu(c,q[j],di(q,j)+s_*66,(34 if i<3 else 28)-n*1.2,K[(n+i)%2]) for n,(j,s_) in enumerate((j,1 if m%2 else -1) for m,j in enumerate(range(3,38,5)))]
    def l2(c):
        for i,q in enumerate(Q):
            for n,j in enumerate(range(8,38,8)):
                s_=-1 if ((j-3)//5)%2 else 1; p=q[j]; a=di(q,j)+s_*56; e=p+unit(r_(a))*30; c.line(s3([p,e]),'#a8a07a',1.6); k=1.15 if i<3 else .95; x,y=e
                c.fill(s3(taper(bez(e,e+np.array([-s_*4,12])*k,e+np.array([s_*2,24])*k,T),4*k,.8)),mix(ca,'#8a6a3a',.2)); [petale(c,e,-90+z,13*k,5*k,ha,hb,'petale') for z in (-24,24)]; [petale(c,e,90+z,14*k,5.4*k,ca,cb,'petale') for z in (-46,46,0)]; c.circ((x*S,(y+2)*S),3.6*k*S,cb)
    return scene,amb,[l1,l2]
T7=(((180,522),(160,400),(210,290),(180,140)),((176,522),(110,440),(110,330),(82,204)),((184,522),(250,440),(250,330),(280,196)),((170,522),(90,500),(50,430),(38,340)),((190,522),(270,500),(310,430),(324,334)))
def kbatarde(): return kick((('#5f9a62','#8ec48a','#f0fad8'),('#528a54','#7cb076','#e0eec8')),lambda c,p,a,l,K:feuille(c,p,a,l,l*.42,'ovale',*K,veins=2),'#ecc23e','#ffe988','#4a2050','#6f3a78','colline','crepuscule',T7)
def kelatine(): return kick((('#4f9470','#7cba94','#e8f8dc'),('#428460','#6aa680','#d8eccc')),lambda c,p,a,l,K:feuille(c,p,a,l*1.05,l*.44,'fleche',*K,veins=2),'#f0de90','#fff8d0','#8a72b4','#b8a4dc','colline','aube',T7)
def bouillon():
    K=(('#7f9f76','#aac49a','#f4fae6'),('#8caa84','#b8cea8','#f8fcee')); Q=[]
    def l1(c):
        for n,(a,l) in enumerate(((-174,136),(-6,136),(-154,146),(-26,146),(-132,140),(-48,140))): v=(.2 if a<-90 else -.2)*abs(a+90)/90; feuille(c,B0,a,l,29,'ovale',*K[n%2],crn=.06,k=11,veins=5,cv=v,lw=2.6)
        q=tige(c,(B0,(178,330),(182,96)),13,7,'#a8b890'); Q.append(q); [feuille(c,q[j],-90+s_*(48-j*.4),88-j*1.9,20-j*.4,'ovale',*K[n%2],veins=3,crn=.05,k=9) for n,(j,s_) in enumerate(((5,-1),(8,1),(12,-1),(15,1),(18,-1),(20,1)))]
    def l2(c):
        q=Q[0]
        for n,j in enumerate(np.linspace(19,39,17)):
            p=pt(q,j); k=1-.03*n; [boule(c,p[0]+d*k,p[1]+2,5*k,'#9aae7a','#eef4d4') for d in (-15,-5,5,15)]
        for n,j in enumerate(np.linspace(20,36,11)):
            p=pt(q,j); s_=1 if n%2 else -1; k=1-.035*n; [ (fleur5(c,p[0]+s_*dx*k,p[1]+dy,r*k,.44,'#ecb62c','#ffe070',-90+n*23+dx,'petale','#f8e8a0',.18),[c.circ(((p[0]+s_*dx*k+5*k*math.cos(t))*S,(p[1]+dy+5*k*math.sin(t))*S),1.4*S,'#e0702a') for t in (0,1.26,2.5,3.77,5.03)]) for dx,dy,r in ((20,0,18),(-3,-4,16))]
        [boule(c,182+d,92+g,4.4,'#a8b87a','#f4f8d8') for d,g in ((-5,6),(5,6),(0,-2),(0,-9))]
    return 'colline','ete',[l1,l2]
def morellegrele():
    F=((104,190,1),(262,182,1),(180,150,1.1),(60,290,.85),(306,284,.85)); K=(('#5f8a6a','#8ab08a','#e8f4d8'),('#527a5a','#7aa07a','#d8e8c8')); Q=[]
    def l1(c):
        Q.extend(pieds(c,F,w=6,col='#8a8a62',k=.5))
        for i,js in enumerate(((8,15,22,29,36),(8,15,22,29,36),(6,12,19,26,33),(18,28,37),(18,28,37))): alt(c,Q[i],js,56 if i<3 else 44,15 if i<3 else 12,'goutte',K,58,.05,.12,s0=1 if i%2 else -1,veins=3)
    def l2(c):
        for i,(x,y,k) in enumerate(F):
            for n,(dx,dy) in enumerate(((-16,-8),(6,-18),(20,-4))): X,Y=x+dx*k,y+dy*k; c.line(s3([(x,y+4),(X,Y)]),'#8a8a62',1.8); [petale(c,(X,Y),-90+72*z+n*19,14*k,4.6*k,'#e6e4f4','#ffffff','lance') for z in range(5)]; feuille(c,(X,Y+1),90,11*k,2.8*k,'goutte','#e8a42a','#ffd24a','#fff0a0',veins=0)
            for j,s_ in (((20,1),(31,-1)) if i<3 else ((26,1),)): p=Q[i][j]; e=p+np.array([s_*20,2]); c.line(s3([p,p+np.array([s_*12,-4]),e]),'#8a8a62',2); grapp(c,e,4,6.4,'#2a2140','#c8bce8','#8a8a62',.95)
    return 'ville','nuit',[l1,l2]
RECETTES=plantes10.RECETTES; RECETTES.clear(); RECETTES.update({'amaranthus-deflexus':amarpench,'helosciadium-nodiflorum':ache,'pastinaca-sativa':panais,'torilis-nodosa':torinoeud,'anchusa-arvensis':buglosse,'myosotis-stricta':myoraide,'myosotis-ramosissima':myorameux,'cabomba-caroliniana':cabomba,'ceratophyllum-demersum':cornifle,'sedum-brevifolium':orpincourt,'sedum-palmeri':orpalmer,'sedum-sediforme':orpineleve,'euphorbia-chamaesyce':euphfiguier,'euphorbia-prostrata':euphprostree,'euphorbia-flavicoma':euphverru,'blackstonia-perfoliata':chlore,'myriophyllum-spicatum':myriophylle,'egeria-densa':egerie,'egeria-canadensis':elodee,'vallisneria-spiralis':vallisneria,'ludwigia-grandiflora':jussieg,'ludwigia-peploides':jussiep,'rumex-conglomeratus':patagg,'rumex-pulcher':patbelle,'potamogeton-pectinatus':potapeigne,'ranunculus-parviflorus':renpetite,'ranunculus-aquatilis':grenouillette,'aphanes-arvensis':aphanes,'galium-parisiense':gparis,'kickxia-spuria':kbatarde,'kickxia-elatine':kelatine,'verbascum-densiflorum':bouillon,'solanum-chenopodioides':morellegrele})
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p: print(p.map(rendre,sys.argv[1:] or list(RECETTES),chunksize=1))
