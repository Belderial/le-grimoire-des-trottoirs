"""Cinquieme lot : communes, seconde partie."""
from plantes6 import *
def hieble():
    ST=(((112,524),(100,400),(104,296),6,46,.8),((254,524),(268,400),(258,280),6,46,.8),((180,524),(176,360),(180,220),8,62,1)); K=('#2a6a60','#3f8a78','#b8e4c4')
    def mk(st):
        b,m,t,w,r,k=st
        def f(c):
            q=tige(c,(b,m,t),w,w*.6,'#6f8f6a'); c.line(s3(q),'#a9c48a',1.4)
            for n,(j,l) in enumerate(((5,104*k),(15,92*k),(25,74*k))): [pinnee(c,q[j],-90+s_*66,l,3,l*.42,*K,kind='lance',cv=s_*.35,ratio=.36,tk=1.1,crn=.05,k=10) for s_ in (-1,1)]
            x,y=t; baies(c,x,y+4,r*1.1,26 if k==1 else 17,-90,'#a8407a','#17121f',.115)
        return f
    return 'colline','nuit',[mk(s) for s in ST]
def bryone():
    Q=[]; K=(('#3f8a5c','#62ad72','#dcf4c0'),('#4a9460','#74ba7a','#e6f8cc'))
    def l1(c):
        Q.append(tige(c,((60,524),(40,340),(250,330),(214,120)),5,2.6,'#a9bf6a')); Q.append(tige(c,((300,524),(330,400),(210,330),(120,250),),4.4,2.4,'#a9bf6a')); [vrille(c,Q[i][j],di(Q[i],j)+a,l,s_,'#d8e08a',2.6) for i,j,a,l,s_ in ((0,12,-60,84,1),(0,24,70,78,-1),(0,38,-20,60,1),(1,16,60,80,-1),(1,38,20,64,1))]
    def l2(c):
        for n,(i,j,s_,l) in enumerate(((0,5,-1,58),(0,11,1,60),(0,20,-1,56),(0,28,1,54),(0,35,-1,42),(1,6,1,58),(1,14,-1,56),(1,24,1,52),(1,33,-1,46))): p=Q[i][j]; a=di(Q[i],j)+s_*66; e=p+unit(r_(a))*24; feuille(c,e,a,l,l*.80,'lierre',*K[n%2],veins=3,pet=p,pc='#a9bf6a')
    def l3(c):
        for x,y,T_ in ((232,250,'rrro'),(108,342,'rrvo'),(262,396,'rrr'),(150,206,'vor'),(186,300,'rr')):
            for i,t in enumerate(T_): e=np.array([x+(i-(len(T_)-1)/2)*17,y+(12 if i%2 else 0)]); c.line(s3([(x,y-22),e]),'#a9bf6a',1.8); boule(c,e[0],e[1],8.6,{'r':'#d8352f','o':'#ee8a3a','v':'#8fae52'}[t],'#fff0e0')
        for x,y in ((84,250),(292,320),(196,150)): fleur5(c,x,y,12,.42,'#dfe8b8','#f4f8dc',co='#e8d870',cr=.2,nerv='#7f9f5a')
    return 'colline','braise',[l1,l2,l3]
def plume_(c,x,y,r,n=17):
    for i in range(n):
        a=2*math.pi*i/n; P=bez(np.array([x,y],float),np.array([x,y])+unit(a)*r*.62,np.array([x,y])+unit(a+.62)*r,np.linspace(0,1,14)); c.line(s3(P),'#f4f2fa',2.6)
        for j in range(4,14): d=math.atan2(*(P[min(j+1,13)]-P[j-1])[::-1]); [c.line(s3([P[j],P[j]+unit(d+s_*.75)*r*.18]),'#ffffff',1.7,.95) for s_ in (-1,1)]
    [petale(c,(x,y),i*36,r*.24,r*.075,'#8a5a4a','#b07a62','goutte') for i in range(10)]
def clematite():
    Q=[]; BR='#8a6a62'
    def l1(c):
        for P,w in ((((40,520),(70,330),(250,300),(320,150)),7),(((320,524),(250,420),(150,330),(60,190)),5.4),(((150,400),(170,300),(150,210),(190,130)),4)): Q.append(tige(c,P,w,w*.45,BR))
        for n,(i,j,s_) in enumerate(((0,8,1),(0,18,-1),(0,28,1),(1,8,1),(1,18,-1),(1,30,1),(2,14,1),(2,28,-1))):
            p=Q[i][j]; a=di(Q[i],j)+s_*64; e=p+unit(r_(a))*56; tige(c,(p,(p+e)/2+[0,5],e),2.4,1.8,'#7f9f6a'); K=('#2f7a62','#4a987a','#c2ecc4') if n%2 else ('#3a8468','#58a582','#cdeec0')
            for u,d in ((.45,-70),(.45,70),(.85,-64),(.85,64),(1,0)): feuille(c,p+(e-p)*u,a+d,29,13,'coeur',*K,veins=2,crn=.05,k=6)
    def l2(c): [plume_(c,x,y,r) for x,y,r in ((186,146,38),(72,204,33),(300,176,34),(126,286,30),(250,268,32),(196,352,28),(68,356,27))]
    def l3(c):
        for x,y in ((262,392),(120,424),(222,214)): [petale(c,(x,y),45+90*i,17,5.6,'#efe9d2','#fffbea','ovale') for i in range(4)]; [c.line(s3([(x,y),(x+13*math.cos(t),y+13*math.sin(t))]),'#fffde8',1.4) for t in np.linspace(0,6,22)]; c.circ((x*S,y*S),3.4*S,'#c9d08a')
    return 'mur','nuit',[l1,l2,l3]
def douce():
    Q=[]; K=(('#2f7a5a','#4a9a72','#d0f0c4'),G2)
    def l1(c):
        for P,w in ((((70,524),(60,360),(230,330),(200,130)),6),(((296,524),(320,400),(230,330),(270,220)),4.8)): Q.append(tige(c,P,w,w*.5,'#8a6a5a'))
        for n,(i,j,s_,l) in enumerate(((0,6,-1,58),(0,12,1,56),(0,20,-1,54),(0,27,1,48),(0,35,-1,40),(1,7,1,54),(1,16,-1,48),(1,27,1,44),(1,36,-1,34))): p=Q[i][j]; a=di(Q[i],j)+s_*62; e=p+unit(r_(a))*14; [feuille(c,e,a+d,l*.42,l*.13,'ovale',*K[n%2],veins=0) for d in (-62,62)]; feuille(c,e+unit(r_(a))*5,a,l,l*.36,'goutte',*K[n%2],veins=3,pet=p,pc='#8a6a5a')
    def fl(c,x,y,r):
        [petale(c,(x,y),-90+d,r*l,r*.24,'#5f3a9c','#8a62c8','lance') for d,l in ((-104,.92),(104,.92),(-52,1),(52,1),(0,1))]; [c.circ(((x+r*.2*math.cos(r_(-90+d)))*S,(y+r*.2*math.sin(r_(-90+d)))*S),r*.05*S,'#8fd08a') for d in (-104,-52,0,52,104)]; feuille(c,(x,y-r*.12),90,r*.92,r*.20,'goutte','#eeb42a','#ffdc66','#fff0b0',veins=0)
    def l2(c):
        for x,y,p in ((128,206,(200,190)),(152,244,(206,216)),(100,252,(200,190)),(244,146,(204,150)),(280,300,(262,280)),(306,262,(268,240))): tige(c,(p,((p[0]+x)/2,min(p[1],y)-14),(x,y)),2,1.6,'#7a5a8a'); fl(c,x,y,22)
        for x,y,cs in ((112,360,'rrov'),(236,408,'rorr'),(74,424,'vo')):
            for i,t in enumerate(cs): e=np.array([x+(i-(len(cs)-1)/2)*16,y+(10 if i%2 else 0)]); c.line(s3([(x,y-26),(x,y-16),e-[0,8]]),'#7a5a8a',1.8); feuille(c,e-[0,10],90,21,7,'ovale',*{'r':('#c92a2c','#e8544a'),'o':('#e0803a','#f4aa5c'),'v':('#6f9a4a','#97ba66')}[t],'#ffd8c8',veins=0); c.circ(((e[0]-2.4)*S,(e[1]-3)*S),1.8*S,'#ffffff',.8)
    return 'canal','braise',[l1,l2]
def mercuriale():
    ST=(((98,524),(84,420),(92,318),4.4,4,30,'f'),((262,524),(278,420),(268,306),4.4,4,30,'m'),((180,524),(176,350),(182,196),6,6,40,'m')); K=(('#2f7f56','#4fa06c','#cdf0c0'),('#3a8a5c','#5fae74','#daf6cc'))
    def mk(st):
        b,m,t,w,n,r0,sx=st
        def f(c):
            q=tige(c,(b,m,t),w,w*.6,'#8fb872'); L_=[(int(37-i*(32/n)),r0+i*r0*.16) for i in range(n)]
            for i,(j,l) in reversed(list(enumerate(L_))):
                p=q[j]
                for s_ in (-1,1):
                    feuille(c,p+np.array([s_*8,0]),90-s_*(100-i*5),l*1.1,l*.30,'ovale',*K[i%2],crn=.10,k=9,veins=3,pet=p,pc='#8fb872')
                    if sx=='m' and i<n-1:
                        e=p+np.array([s_*(26+i*3),-42-i*3]); u=tige(c,(p,p+np.array([s_*16,-14]),e),1.9,1.4,'#b9cc7a'); [boule(c,*(u[z]+unit(z)*2.4),2.9,'#d2de8a' if z%2 else '#eaf0b6') for z in range(16,40,2)]
                    elif sx=='f' and i<n-1: e=p+np.array([s_*15,-9]); c.line(s3([p,e]),'#b9cc7a',2); [boule(c,e[0]+d*4.2,e[1],5.4,'#8fae5a','#dff0b8') for d in (-1,1)]; [c.line(s3([(e[0]+9*math.cos(z),e[1]+6.5*math.sin(z)),(e[0]+12.5*math.cos(z),e[1]+9.5*math.sin(z))]),'#e4f4c0',1.1) for z in np.linspace(0,6,11)]
            [feuille(c,q[39],-90+s_*20,r0*.6,r0*.18,'ovale',*K[1],veins=1) for s_ in (-1,1)]
        return f
    return 'ville','nuit',[mk(s) for s in ST]
def epurge():
    K=('#1f6a62','#3a8a7c','#d6f4e4'); b=(180,526)
    def l1(c):
        q=tige(c,(b,(181,400),(180,268)),9,6,'#8fae7a'); N=9
        for i in range(N): j=int(2+i*(35/N)); l=(108-i*5.4); [feuille(c,q[j]+np.array([s_*3,0]),-90+s_*(92-i*2.4),l*(1 if i%2 else .60),(11 if i%2 else 13),'lance',*(K if i%2 else ('#2a7a6e','#4a9c8a','#e0f8ea')),veins=0,lw=2.2) for s_ in (-1,1)]
        for x,y,k in ((78,212,.85),(136,166,1),(224,166,1),(282,212,.85)): tige(c,((180,268),(180+(x-180)*.7,y+62),(x,y+20)),4,3,'#8fae7a')
    def l2(c):
        for x,y,k in ((78,212,.85),(136,166,1),(224,166,1),(282,212,.85),(180,240,.9)):
            for s_ in (-1,1): feuille(c,(x,y+18*k),-90+s_*50,50*k,17*k,'goutte','#4f9a6a','#7fbd7e','#e8f8c4',veins=2); tige(c,((x,y+14*k),(x+s_*8*k,y),(x+s_*17*k,y-14*k)),2.4,1.8,'#8fae7a'); feuille(c,(x+s_*17*k,y-10*k),-90+s_*30,24*k,8*k,'goutte','#6aae6a','#9acb84','#f0fbd0',veins=0)
            for px,py,r in ((x,y,12.5*k),(x-17*k,y-18*k,7*k),(x+17*k,y-18*k,7*k)): [boule(c,px+d*r*.46,py+abs(d)*-r*.10,r*.62,'#7fae4e' if d else '#9ac45e','#eefac8') for d in (-1,1,0)]
    return 'colline','nuit',[l1,l2]
def maculee():
    b=np.array([180,452.]); Q=[]; K=(('#3a7f5c','#58a074','#d0f0c0'),('#468a62','#67ad7c','#dcf6cc'))
    def tache(c,p,a,l): feuille(c,p+unit(r_(a))*l*.26,a,l*.46,l*.10,'ovale','#6a1f38','#8a3048','#8a3048',veins=0,lw=.8)
    def l1(c):
        for i in range(17):
            a=-180+i*360/17+4; u=unit(r_(a)); L=150*(1-.12*(i%2)); e=b+u*[L,L*.40]; o=np.array([-u[1],u[0]])*9*(1 if i%2 else -1); Q.append(tige(c,(b,b+u*[L*.5,L*.20]+o,e),3.4,1.6,'#c8485c'))
    def l2(c):
        for n,q in enumerate(Q):
            for j in range(9,40,6):
                for s_ in (-1,1): a=di(q,j)+s_*58; feuille(c,q[j],a,15.5,5.8,'ovale',*K[n%2],veins=0,lw=.9); tache(c,q[j],a,15.5)
            feuille(c,q[39],di(q,39),12,4.6,'ovale',*K[n%2],veins=0)
        c.circ((*s3(b),),6*S,'#a83a4c')
    def l3(c):
        q=tige(c,((112,318),(150,220),(262,132)),7,3.6,'#c8485c'); [c.line(s3([q[j],q[j]+unit(r_(di(q,j)+s_*78))*9]),'#f4c8cc',1.4) for j in range(2,39,2) for s_ in (-1,1)]
        for n,j in enumerate((8,17,26,34)):
            for s_ in (-1,1): a=di(q,j)+s_*60; l=66-n*7; feuille(c,q[j],a,l,l*.34,'ovale',*K[n%2],veins=3,lw=2.2,crn=.03,k=9); tache(c,q[j],a,l)
            [petale(c,(q[j][0]+4,q[j][1]-3),z,6,2.4,'#f4c6d2','#ffe9ee','petale') for z in range(0,360,72)]
        feuille(c,q[39],di(q,39)-24,30,10,'ovale',*K[0],veins=2); feuille(c,q[39],di(q,39)+24,30,10,'ovale',*K[1],veins=2); larme(c,107,338,11,'#ffffff')
    return 'ville','braise',[l1,l2,l3]
def concombre():
    K=(('#5a9478','#86b89a','#eef8e4'),('#4a866c','#74a88a','#e4f4dc')); G=((66,436,-160,70),(294,436,-20,70),(96,360,-146,60),(270,356,-32,58),(180,462,-90,58),(126,486,-172,56),(236,488,-8,56))
    def l1(c): [tige(c,((180,518),(180+(x-180)*.5,(y+518)/2+14),(x,y)),5,4,'#a9bf8a') for x,y,_,_ in G]; [poils(c,tige(c,P,4.6,3.6,'#a9bf8a'),16,6) for P in (((180,500),(130,330),(112,246)),((180,500),(176,350),(190,268)),((180,500),(240,360),(270,250)))]
    def l2(c): [(feuille(c,(x,y),a,l,l*.62,'coeur',*K[n%2],crn=.07,k=7,veins=4,lw=2)) for n,(x,y,a,l) in enumerate(G)]
    def fruit(c,x,y,a,l):
        u=unit(r_(a)); o=np.array([-u[1],u[0]]); 
        for i in range(13):
            for s_ in (-1,1): p=np.array([x,y])+u*l*(i+.5)/13+o*s_*l*.27*math.sin(math.pi*(i+.8)/14); c.line(s3([p,p+(o*s_+u*.3)*7]),'#eef6d0',1.5)
        feuille(c,(x,y),a,l,l*.27,'ovale','#7f9f5a','#a5c078','#eef8d0',veins=0); [c.circ(((x+u[0]*l*t+o[0]*l*d)*S,(y+u[1]*l*t+o[1]*l*d)*S),1.5*S,'#f4fae0',.9) for t in (.2,.35,.5,.65,.8) for d in (-.12,0,.12)]
    def l3(c):
        fruit(c,276,250,70,72); fruit(c,104,250,112,60)
        tige(c,((190,268),(188,256),(184,250)),4,3,'#a9bf8a'); fruit(c,192,238,-62,86); p=np.array([188,240.])
        for i in range(54): t=i/54; a=r_(-158+((i*37)%30-15)*1.1); q=p+unit(a)*(10+t*128)+[0,t*t*62]; c.circ((q[0]*S,q[1]*S),(4.2-2.2*t)*S,'#e6f8f4',.95); (i%6==2) and feuille(c,q,math.degrees(a)+t*60,13,4.6,'ovale','#4a2f2a','#7a5244','#a87a60',veins=0)
        for x,y in ((262,186),(62,214),(312,320)): tige(c,((180+(x-180)*.6,y+70),(x,y+36),(x,y+6)),2.6,2,'#a9bf8a'); fleur5(c,x,y,21,.42,'#f2d04a','#fff0a0',co='#d8b23a',cr=.16,nerv='#a8a03a')
    return 'ville','braise',[l1,l2,l3]
def rampante():
    b=(180,506); F=((94,250,31),(188,184,37),(276,262,32),(142,330,23)); K=('#2c7a5c','#459a74','#c8f0b4')
    def f3(c,x,y,a,l):
        folioles(c,(x,y),a,l,l*.46,3,74,'lobe3',K,.92,veins=2); u=unit(r_(a)); [c.circ(((x+l*.42*math.cos(r_(a+d)))*S,(y+l*.42*math.sin(r_(a+d)))*S),l*.085*S,'#cfeac0',.75) for d in (-74,0,74)]
    def l1(c):
        for P in (((180,506),(110,470),(42,492)),((180,506),(256,470),(322,494))): q=tige(c,P,4,3,'#a87a5a'); [c.line(s3([q[38],q[38]+[d,14]]),'#d8b890',1.6) for d in (-5,0,5)]; [f3(c,q[38][0]+d*9,q[38][1]-8,-90+d*44,25) for d in (-1,0,1)]
        for x,y in ((92,410),(268,410),(140,382),(224,386),(180,432)): tige(c,(b,(180+(x-180)*.5,(y+506)/2+16),(x,y)),3.4,2.6,'#8fae72')
        for x,y,_ in F: tige(c,(b,(180+(x-180)*.4,410),(x,y)),4,3,'#8fb56e')
    def l2(c): [f3(c,x,y,a,l) for x,y,a,l in ((92,410,-150,48),(268,410,-30,48),(140,382,-114,44),(224,386,-66,44),(180,432,-90,46))]
    def l3(c):
        for x,y,r in F:
            fleur5(c,x,y,r,.60,'#f2b81e','#ffdb48',co='#d8c04a',cr=.17); [c.line(s3([(x+r*.42*math.cos(r_(-90+72*i+16)),y+r*.42*math.sin(r_(-90+72*i+16))),(x+r*.80*math.cos(r_(-90+72*i+12)),y+r*.80*math.sin(r_(-90+72*i+12)))]),'#fff6c8',3,.8) for i in range(5)]; [boule(c,x+r*(.20+.14*(i%3)/2)*math.cos(i*2.4),y+r*(.20+.14*(i%3)/2)*math.sin(i*2.4),r*.05,'#fff0a0') for i in range(26)]
    return 'canal','nuit',[l1,l2,l3]
def vireuse():
    b=(180,522); K=('#2f6a6e','#4a8a88','#d8f4e6'); D=[]
    def l1(c):
        q=tige(c,(b,(176,350),(182,150)),11,4.4,'#a9a88a'); rg=R0(6); [c.circ(((q[int(j)][0]+rg.uniform(-3.4,3.4))*S,q[int(j)][1]*S),rg.uniform(1,2.1)*S,'#7a2f5a') for j in np.linspace(1,34,40)]
        for n,j in enumerate(range(2,25,3)):
            s_=1 if n%2 else -1; p=q[j]; l=126-j*2.8; a=-90+s_*(78-j*.8); feuille(c,p,a,l,l*.24,'spatule',*K,veins=4,cv=-s_*.22,crn=.05,k=12,lw=2.2); [c.line(s3([rep(p,a,l,-s_*.22,u,0),rep(p,a,l,-s_*.22,u-2,s_*5.5)]),'#fff6d0',1.7) for u in range(16,int(l*.86),9)]; feuille(c,p,-90+s_*40,20,6,'goutte',*K,veins=0)
        for n,j in enumerate(range(25,40,2)):
            s_=1 if n%2 else -1; p=q[j]; L=(40-j)*4.6+24; e=p+unit(r_(-90+s_*46))*L; t=tige(c,(p,(p+e)/2+[s_*8,8],e),2.6,1.8,'#a9a88a'); D.append((e,n)); [D.append((t[z]+np.array([d*13,-20]),n+z)) or c.line(s3([t[z],t[z]+[d*13,-18]]),'#a9a88a',1.8) for z,d in ((18,-s_),(28,s_))]
        D.append((q[39],0))
    def l2(c):
        for p,n in D:
            x,y=p; feuille(c,(x,y+4),-90,17,4.6,'ovale','#4a7a6a','#74a086','#d8f0d0',veins=0)
            if n%3==2: [c.line(s3([(x,y-10),(x+13*math.cos(r_(a)),y-10+13*math.sin(r_(a)))]),'#ffffff',1.3,.95) for a in range(-172,0,14)]
            else: soleil(c,x,y-13,11,((13,1,.14,'#efd24a','#fbe98a'),(8,.62,.14,'#f6de62','#fff4b0')))
    return 'canal','nuit',[l1,l2]
def lisehaies():
    F=((110,214,42,-130),(246,176,46,-50),(266,330,38,-20),(92,372,36,-150)); Q=[]
    def l0(c): [c.fill(s3(taper(np.array([(x,524),(x+d,300),(x+d*2,90)]),7,4)),k) for x,d,k in ((166,2,'#5f8a72'),(196,-2,'#4a7462'))]; [feuille(c,(x,y),a,120,7,'epee','#4a7f68','#6fa386','#c8e8cc',veins=0,cv=v) for x,y,a,v in ((168,210,-150,-.7),(194,170,-30,.7),(168,130,-128,-.7),(194,110,-56,.6))]
    def l1(c):
        for ph,w in ((0,4.4),(math.pi,3.8)): t=np.linspace(0,1,40); q=np.stack([181+25*np.sin(t*4.2*math.pi+ph),520-392*t],1); c.fill(s3(taper(q,w,2.2)),'#9ac07a'); Q.append(q)
        for n,(x,y,L) in enumerate(((64,468,54),(300,440,54),(62,296,50),(300,256,48),(146,300,40),(214,412,44),(150,128,38))): p=Q[n%2][int(np.clip((520-y-20)/10,1,38))]; feuille(c,(x+(180-x)*.34,y),-90+(-1 if x<180 else 1)*70,L*1.2,L*.80,'fleche',*(G2 if n%2 else G1),veins=3,pet=p,pc='#9ac07a')
    def l2(c):
        for x,y,r,a in F: p=np.array([x,y])-unit(r_(a))*r*.3; tige(c,((180,y+30),((180+x)/2,y+34),p),2.6,2.2,'#9ac07a')
        trompette(c,F[2][0],F[2][1],F[2][2],F[2][3]); trompette(c,F[3][0],F[3][1],F[3][2],F[3][3])
        for x,y,r,a in F[:2]: [feuille(c,(x,y+r*.2),d,r*.9,r*.34,'goutte','#5a9660','#7cb676','#cfe8a8',veins=0) for d in (62,118)]; entonnoir(c,x,y,r,'#e2e2f2','#ffffff','#f6f2ff')
    return 'canal','nuit',[l0,l1,l2]
def pommier():
    BR='#8a6a52'; Q=[]; K=(('#2a7458','#43946e','#c8f0c0'),G2)
    def l1(c):
        for P,w in ((((180,524),(176,420),(182,330)),11),(((180,420),(130,350),(84,270)),6),(((181,410),(230,350),(278,262)),6),(((182,336),(160,260),(140,190)),5),(((182,336),(210,260),(222,180)),5)): Q.append(tige(c,P,w,w*.5,BR))
        for n,(i,j,s_) in enumerate([(i,j,s_) for i in (1,2,3,4) for j,s_ in ((8,1),(14,-1),(20,1),(26,-1),(32,1),(37,-1),(39,1))]+[(0,16,1),(0,24,-1)]): feuille(c,Q[i][j],di(Q[i],j)+s_*54,50-j*.4,11.5,'lance',*K[n%2],veins=3,crn=.07,k=5)
    def l2(c):
        for i,j,x,y in ((1,30,72,306),(2,26,276,316),(3,30,118,232),(4,34,248,214)):
            p=Q[i][j]; c.line(s3([p,(x,y)]),BR,2); [petale(c,(x,y),-90+72*k,14,5.6,'#eae8f6','#ffffff','petale') for k in range(5)]; [petale(c,(x,y),90+d,9,2.6,'#ee9a2a','#ffc45a','goutte') for d in (-14,0,14)]
        for i,j,x,y,r,k in ((1,18,118,352,15,0),(1,36,58,264,14,1),(2,14,238,372,15,0),(2,34,304,262,15,0),(3,18,176,258,14,2),(3,38,128,166,14,0),(4,20,232,284,15,0),(4,39,232,158,15,1),(0,20,196,452,14,0),(0,12,156,474,13,2)):
            p=Q[i][j]; c.line(s3([p,(x,y-r)]),BR,2.2); boule(c,x,y,r,('#e2502a','#f08a2e','#9fb052')[k],'#fff0dc'); [feuille(c,(x,y-r*.92),a,r*.62,r*.18,'lance','#4a8a56','#74ac72','#74ac72',veins=0) for a in (-20,20,60,120,160,200)]
    return 'ville','braise',[l1,l2]
def ornithogale():
    b=(180,518); C0=(180,300); F=((180,172,33),(104,220,31),(254,216,31),(140,272,27),(222,280,27),(66,296,25),(296,298,25))
    def l1(c):
        for a,l,v in ((-172,150,.6),(-154,196,.6),(-136,214,.45),(-116,188,.25),(-8,150,-.6),(-26,196,-.6),(-44,214,-.45),(-64,188,-.25)): feuille(c,b,a,l,6.4,'epee','#2f7a58','#4a9a70','#f4fbf0',veins=0,cv=v,lw=2.6)
        tige(c,(b,(182,410),C0),5,4,'#8fb872'); [tige(c,(C0,(180+(x-180)*.8,(y+300)/2+24),(x,y)),2.8,2.2,'#8fb872') for x,y,_ in F]; feuille(c,(180,534),-90,34,18,'goutte','#d9c9b0','#f4ead6','#ffffff',veins=0)
    def l2(c):
        for n,(x,y,r) in enumerate(F): [petale(c,(x,y),60*i+n*13+30,r*1.02,r*.20,'#6aa06a','#8fbc86','lance') for i in range(6)]; etoile6(c,x,y,r,n*13,'#e8ecf6','#ffffff',None,('#cfe09a','#f4d868'),.27)
    return 'colline','nuit',[l1,l2]
def galega():
    ST=((84,524,72,300,.80),(280,524,292,292,.82),(180,524,182,216,1.05)); K=(('#2f7f62','#4fa07c','#d0f2c8'),G2)
    def mk(st):
        x0,y0,x,y,k=st
        def f(c):
            q=tige(c,((x0,y0),((x0+x)/2,(y0+y)/2),(x,y)),6*k,4*k,'#8fae72')
            for n,(j,s_) in enumerate(((5,-1),(10,1),(16,-1),(22,1),(28,-1),(33,1))): pinnee(c,q[j],di(q,j)+s_*60,(96-j*1.1)*k,6,(19-j*.12)*k,*K[n%2],kind='ovale',cv=s_*.4,ratio=.40,tk=1.05)
            N=9; h=112*k; tige(c,((x,y),(x+2,y-h*.6),(x,y-h)),3,1.6,'#8fae72')
            for i in range(N):
                w=1-.075*i; yy=y-4-i*h/N; [pois(c,x+s_*17*k*w,yy+(6 if s_>0 else 0),19*k*w,-90+s_*62,('#a88ad8','#d2bcf0'),('#efe8fa','#ffffff'),'#8a68c0') for s_ in (-1,1)]
        return f
    return 'colline','braise',[mk(s) for s in ST]
def capillaire():
    b=np.array([180,440.])
    def fr(c,a,L,cv):
        P=[b.copy()]
        for i in range(1,41): P.append(P[-1]+unit(r_(a)+cv*(i/40)**1.4)*L/40)
        P=np.array(P)
        for i in range(6,41,2):
            w=min(1,.55+i/26)*(1-max(0,(i-22)/19)**2*.72); d=math.degrees(r_(a)+cv*(i/40)**1.4); o=unit(r_(d+90))
            for s_ in (-1,1): feuille(c,P[i]+o*s_*1.6,d+s_*80,13.5*w,6.6*w,'ovale',*(('#2f7f5a','#4a9a6e') if s_<0 else ('#4a9a6e','#74be8a')),'#e4f8d0',veins=0,lw=1,crn=.08,k=5)
        c.fill(s3(taper(P,4,1.6)),'#241624')
    def l0(c): c.fill(s3(chaikin([(128,438),(150,430),(180,434),(214,429),(236,438),(210,447),(180,444),(150,449)],2)),'#5a3448')
    def l1(c): [fr(c,*v) for v in ((160,92,-.5),(20,92,.5),(122,80,.3),(58,80,-.3),(-176,150,-.9),(-4,150,.9))]
    def l2(c): [fr(c,*v) for v in ((-160,206,-1.0),(-20,206,1.0),(-138,262,-1.0),(-42,262,1.0),(-118,300,-.75),(-62,300,.75),(-100,316,-.35),(-80,316,.35))]
    return 'mur','hiver',[l0,l1,l2]
def polypode():
    def fr(c,p,a,L,R,cv,K,sor=False):
        n=13; p=np.array(p,float); tige(c,(p,rep(p,a,L,cv,L*.09,0),rep(p,a,L,cv,L*.18,0)),4,3,'#a9a06a')
        for i in range(n)[::-1]:
            u=L*(.18+.76*i/n); r=R*math.sin(math.pi*(.20+.78*(1-i/n)*.62+.0))*(1-.25*(i/n)**3) if i else R*.72; r=max(r*(1-(i/n)**4*.7),4)
            for s_ in (-1,1):
                q=rep(p,a,L,cv,u,0); d=math.degrees(r_(a)+cv*u/L)+s_*76; feuille(c,q,d,r,L*.040,'petale',K[0] if s_<0 else K[1],K[1],K[2],veins=0,lw=1)
                if sor: [c.circ((*(s3(q+unit(r_(d))*r*t+unit(r_(d+90))*z)),),1.7*S,'#d8862e') for t in (.3,.5,.7) for z in (-2.4,2.4)]
        q=rep(p,a,L,cv,L*.90,0); feuille(c,q,math.degrees(r_(a)+cv*.9),L*.16,L*.032,'lance',*K,veins=0); c.line(s3([rep(p,a,L,cv,u,0) for u in np.linspace(L*.14,L*1.0,20)]),K[2],2.2)
    K1=('#2f7a56','#4f9f6e','#dcf4c0'); K2=('#3f8f5e','#6ab87e','#ecfad0')
    def l0(c): [c.circ((x*S,y*S),r*S,k) for x,y,r,k in ((60,388,20,'#5a8f52'),(92,392,16,'#6fa35e'),(300,388,20,'#5a8f52'),(268,392,16,'#6fa35e'),(180,392,24,'#5a8f52'),(140,394,18,'#6fa35e'),(222,394,18,'#6fa35e'))]
    def l1(c): [fr(c,*v) for v in (((92,390),-124,170,31,-.35,K1),((268,390),-56,170,31,.35,K1),((150,390),-108,232,38,-.22,K2),((212,390),-72,232,38,.22,K2))]
    def l2(c): fr(c,(180,392),-90,262,43,.02,K1,True); [fr(c,*v) for v in (((66,392),-158,96,19,-.7,K2),((294,392),-22,96,19,.7,K2))]
    return 'mur','aube',[l0,l1,l2]
def orobanche():
    ST=((104,516,100,276,.82),(262,516,266,262,.86),(182,516,180,182,1.12))
    def l0(c): [feuille(c,(x,y),a,l,l*.92,'lierre','#24604f','#2f7a62','#b8dca8',veins=3,pet=(180+(x-180)*.5,520),pc='#6b4a3a') for x,y,a,l in ((60,470,-150,56),(134,480,-110,50),(222,482,-70,50),(302,470,-30,56),(40,510,-172,44),(322,508,-8,44))]
    def mk(st):
        x0,y0,x,y,k=st
        def f(c):
            q=tige(c,((x0,y0),((x0+x)/2,(y0+y)/2),(x,y)),12*k,6*k,'#b98a7a'); [feuille(c,q[j],di(q,j)+s_*16,26*k,6*k,'goutte','#9a6a5c','#c9a08a','#ecd0bc',veins=0) for j,s_ in ((3,-1),(6,1),(9,-1),(12,1),(15,-1))]
            for i in range(11):
                j=int(16+i*2.2); p=pt(q,j); w=(1-.045*i)*k
                for s_ in (-1,1):
                    a=-90+s_*(54-i*2.4); feuille(c,p,a+s_*14,30*w,4*w,'lance','#8a5a5c','#b07f7a','#d8b0a4',veins=0); petale(c,p,a,31*w,8*w,'#e6d3b4','#f8ecd2','spatule'); e=p+unit(r_(a))*28*w; [petale(c,e,a+d,10*w,4*w,'#d9b3c4','#f2dbe4','petale') for d in (-58,58,104)]; c.line(s3([p,p+unit(r_(a))*26*w]),'#b88aa8',1.4,.8)
            feuille(c,q[39],-90,20*k,7*k,'goutte','#b98a7a','#dcb8a4','#f0dccc',veins=0)
        return f
    return 'colline','crepuscule',[mk(ST[0]),mk(ST[1]),mk(ST[2]),l0]
def oiseau(c,x,y,k=1,s_=1):
    f=lambda P:s3([(x+s_*u*k,y+v*k) for u,v in P]); c.fill(f([(-24,-4),(-46,6),(-42,13),(-22,6)]),'#2a2230'); c.fill(f(chaikin([(-28,0),(-10,-18),(10,-22),(20,-10),(14,8),(-6,14),(-26,8)],3)),'#b98a62'); c.fill(f(chaikin([(-16,4),(4,-6),(15,-4),(8,10),(-8,13)],3)),'#f2e6d2'); c.fill(f(chaikin([(-30,2),(-8,-14),(6,-10),(-2,2),(-24,9)],3)),'#241c2a'); c.fill(f([(-20,1),(-4,-9),(0,-5),(-16,6)]),'#f2c22e')
    c.circ(((x+s_*15*k)*S,(y-19*k)*S),10*k*S,'#241c2a'); c.circ(((x+s_*18*k)*S,(y-16*k)*S),7.4*k*S,'#f4ece0'); c.fill(f(chaikin([(16,-27),(26,-24),(26,-14),(18,-13)],2)),'#c92a2c'); c.fill(f([(25,-21),(37,-18),(25,-15)]),'#e8d8c4'); c.circ(((x+s_*19*k)*S,(y-20*k)*S),1.6*k*S,'#140e18'); [c.line(f([(u,12),(u+2,21)]),'#a87a62',2.2) for u in (-2,6)]
def cardere():
    b=(180,522); F=((180,186,31),(90,266,24),(272,254,25)); BR='#a8825e'
    def l1(c):
        q=tige(c,(b,(180,400),(180,230)),7,5,BR); t=tige(c,(q[19],(110,372),(90,304)),4.6,4,BR); u=tige(c,(q[19],(254,364),(272,294)),4.6,4,BR); [c.line(s3([p:=pt(Q,j),p+unit(r_(di(Q,j)+s_*80))*7]),'#d8b890',2) for Q in (q,t,u) for j in range(2,38,3) for s_ in (-1,1)]
        [feuille(c,q[j],-90+s_*a,l,l*.17,'lance','#5f8f72','#86b090','#eaf6dc',veins=3,cv=s_*-.5,crn=.05,k=9) for j,a,l in ((7,74,132),(19,62,98)) for s_ in (-1,1)]; c.fill(s3([(166,366),(194,366),(188,376),(172,376)]),'#a8d4ee',.9)
    def tete(c,x,y,r):
        for s_ in (-1,1): [c.line(s3(bez(np.array([x,y+r*1.35]),np.array([x+s_*r*g,y+r*(1.5-h*.4)]),np.array([x+s_*r*g*.92,y-r*h]),np.linspace(0,1,20))),k,3) for g,h,k in ((1.75,.9,'#c9a47c'),(1.35,.2,BR),(1.9,-.2,BR))]
        t=np.linspace(0,2*np.pi,121); E=lambda f:s3(np.stack([x+r*.80*f*np.cos(t),y+r*1.22*f*np.sin(t)],1))
        for yy in np.linspace(-1.08,1.08,14):
            w=r*.80*math.sqrt(max(0,1-(yy/1.22)**2)); [c.line(s3([(x+s_*w,y+r*yy),(x+s_*(w+r*.24),y+r*(yy-.16))]),'#e2c49c',2) for s_ in (-1,1)]
        c.fill(E(1),'#b08a62'); [c.line(s3([(x+u*r*.72*math.sqrt(max(0,1-(yy/1.22)**2)),y+r*yy),(x+u*r*.74*math.sqrt(max(0,1-(yy/1.22)**2)),y+r*(yy-.15))]),'#e8d0a8' if i%2 else '#8a6442',2.2) for i,yy in enumerate(np.linspace(-1.0,1.08,15)) for u in np.linspace(-1,1,8)+(.12 if i%2 else 0)]
        [petale(c,(x+u*r*.80,y-r*.16+abs(u)*-2),-90+u*34,r*.30,r*.075,'#9a6fc0','#c8a4e4','spatule') for u in np.linspace(-1,1,15)]; [petale(c,(x+u*r*.80,y+r*.06),-90+u*34,r*.26,r*.07,'#a87fcc','#d4b4ec','spatule') for u in np.linspace(-.98,.98,14)]
        [c.line(s3([(x+d*r*.16,y-r*1.18),(x+d*r*.26,y-r*1.52)]),'#d8b890',2) for d in (-2,-1,0,1,2)]
    return 'colline','hiver',[l1,lambda c:[tete(c,*f) for f in F],lambda c:oiseau(c,280,206,.92,-1)]
def orchis():
    ST=((92,520,90,300,.74),(270,520,274,286,.78),(180,520,182,268,1.12))
    def fl(c,x,y,r,s_=0):
        c.line(s3([(x,y),(x+s_*r*.2,y+r*1.05)]),'#b03a78',2); [petale(c,(x,y),a,r*l,r*w,ca,cb,'petale') for a,l,w,ca,cb in ((-155,.70,.22,'#d0508f','#ee8abc'),(-25,.70,.22,'#d0508f','#ee8abc'),(-90,.56,.24,'#c23a80','#e06aa6'),(142,.86,.26,'#e667a4','#f9a8cc'),(90,.92,.26,'#e667a4','#f9a8cc'),(38,.86,.26,'#e667a4','#f9a8cc'))]; c.circ((x*S,y*S),r*.13*S,'#ffe6f0')
    def mk(st):
        x0,y0,x,y,k=st
        def f(c):
            [feuille(c,(x0,y0),a,l*k,8*k,'epee',*G3,veins=0,cv=v) for a,l,v in ((-160,96,.5),(-136,118,.4),(-20,96,-.5),(-44,118,-.4),(-112,124,.15),(-68,124,-.15))]; q=tige(c,((x0,y0),((x0+x)/2,(y0+y)/2),(x,y)),5*k,4*k,'#8fb56e'); [feuille(c,q[j],di(q,j)+s_*10,54*k,4.6*k,'epee',*G2,veins=0) for j,s_ in ((14,-1),(24,1),(33,-1))]
            N=9; h=118*k
            for i in range(N):
                w=46*k*min(1,.62+.17*i)*(1-i/N)**.62+3*k; yy=y+10*k-i*h/N; m=max(1,int(round(w/(7.6*k)))) 
                for z in sorted(range(m),key=lambda z:-abs(z-(m-1)/2)): u=(z-(m-1)/2)/max(1,(m-1)/2) if m>1 else 0; fl(c,x+u*w*.92,yy-abs(u)*-5*k,(15-i*.75)*k,u)
        return f
    return 'colline','ete',[mk(s) for s in ST]
def millepertuis():
    b=(180,522); F=((180,166,30),(112,204,26),(250,198,27),(68,276,23),(296,268,24),(150,268,21),(216,272,22)); Q=[]
    def l1(c):
        for x,y,r in F:
            q=tige(c,(b,(180+(x-180)*.6,(y+522)/2+10),(x,y)),4.6,2.6,'#a87a52'); Q.append(q)
            for n,j in enumerate(range(6,37,4)):
                for s_ in (-1,1): a=di(q,j)+s_*56; feuille(c,q[j],a,27-j*.30,7.4-j*.06,'ovale',*(G3 if n%2 else G2),veins=0); [c.circ((*s3(q[j]+unit(r_(a))*(27-j*.3)*t+unit(r_(a+90))*z),),.9*S,'#f4fbd8') for t,z in ((.35,2),(.55,-2),(.72,1.6))]
    def l2(c):
        for n,(x,y,r) in enumerate(F):
            [petale(c,(x,y),-90+72*i+n*17,r*1.08,r*.27,'#e09a1e','#f7bf38','petale') for i in range(5)]; [c.circ(((x+r*(.95-abs(d)*.012)*math.cos(r_(-90+72*i+n*17+d)))*S,(y+r*(.95-abs(d)*.012)*math.sin(r_(-90+72*i+n*17+d)))*S),.75*S,'#5a2440') for i in range(5) for d in (-13,0,13)]
            for i in range(34): t=i*2.4; l=r*(.40+.36*((i*7)%5)/5); e=(x+l*math.cos(t),y+l*math.sin(t)); c.line(s3([(x,y),e]),'#fff6c4',1.5); c.circ((e[0]*S,e[1]*S),1.7*S,'#fffbe6')
            c.circ((x*S,y*S),r*.13*S,'#a9bc4a')
        for x,y in ((86,232),(276,226),(200,214)): feuille(c,(x,y+10),-90,20,6,'ovale','#d8982a','#f6c84a','#f6c84a',veins=0)
    return 'colline','braise',[l1,l2]
def bellenuit():
    b=(180,522); F=((112,208,36,0),(222,168,40,1),(286,262,33,0),(160,288,32,2),(70,304,28,1)); Q=[]; K=(('#2f7a5e','#4a9a78','#d0f0c8'),('#3a8a64','#5cab82','#dcf6cc'))
    def l1(c):
        for P,w in ((((180,522),(170,420),(150,320),(112,214)),8),(((180,470),(230,380),(220,280),(222,176)),7),(((190,440),(270,410),(290,340),(286,268)),6),(((172,440),(100,420),(70,370),(70,310)),5.4)): q=tige(c,P,w,w*.5,'#a86a72'); Q.append(q); [c.circ((*s3(q[j]),),w*.62*S,'#c08a8a') for j in (10,20,30)]
        for n,(i,j,s_,l) in enumerate([(i,j,s_,l) for i in range(4) for j,l in ((10,62),(20,54),(30,44)) for s_ in (-1,1)]): p=Q[i][j]; a=di(Q[i],j)+s_*64; e=p+unit(r_(a))*10; feuille(c,e,a,l,l*.44,'coeur',*K[n%2],veins=3,pet=p,pc='#a86a72')
    def l2(c):
        for x,y,r,k in F:
            [feuille(c,(x,y+r*.3),a,r*.72,r*.2,'goutte',*G2,veins=0) for a in (54,90,126)]; ca,cb,et=(('#c0307c','#e8619f','#ffb6d4'),('#e8a82a','#ffd45c','#fff0a8'),('#d8448a','#f58ab8','#ffe07a'))[k]; entonnoir(c,x,y,r,ca,cb,et)
            if k==2: [petale(c,(x,y),a,r*.92,r*.12,'#f6c43a','#ffe27a','petale') for a in (-120,-40,20,75,170)]
            for i in range(5): t=r_(-70+i*20); e=(x+r*.52*math.cos(t),y+r*.52*math.sin(t)); c.line(s3([(x,y),e]),'#ffe6f0',1.4); c.circ((e[0]*S,e[1]*S),2*S,'#f4c04a')
        for x,y in ((196,372),(250,392),(118,380)): [feuille(c,(x,y+3),a,15,4.4,'goutte',*G3,veins=0) for a in (20,90,160)]; c.circ((x*S,y*S),6.6*S,'#1c1420'); c.circ(((x-2)*S,(y-2)*S),1.7*S,'#a89ab8',.8)
    return 'ville','nuit',[l1,l2]
def lunaire():
    b=(180,522); D=((92,190,27),(140,144,28),(66,262,26),(118,250,28),(204,136,27),(262,170,28),(296,238,26),(236,236,27),(170,206,27),(150,302,24),(270,306,25),(212,304,23)); BR='#a89270'
    def l1(c):
        A=[tige(c,P,w,w*.5,BR) for P,w in ((((180,522),(176,400),(182,150)),6),(((178,430),(130,360),(84,210)),4.4),(((180,420),(240,350),(280,200)),4.4))]
        for x,y,r in D: q=min((p for a in A for p in a),key=lambda p:abs(p[0]-x)*1.0+abs(p[1]-(y+r+16))); tige(c,(q,((q[0]+x)/2,q[1]-4),(x,y+r*1.1)),2.2,1.8,BR)
        for n,(x,y,a,l) in enumerate(((172,478,-160,74),(190,478,-20,74),(170,430,-146,60),(192,430,-34,60),(176,500,-178,60),(186,500,-2,60))): feuille(c,(x+(-12 if a<-90 else 12),y),a,l,l*.62,'coeur',*(('#4f8a74','#74aa90','#e0f4e0') if n%2 else ('#5f9880','#86b89e','#eaf8e6')),crn=.10,k=9,veins=3,pet=(180,y+8),pc=BR)
    def l2(c):
        for x,y,r in D:
            t=np.linspace(0,2*np.pi,121); E=np.stack([x+r*.86*np.cos(t),y+r*1.12*np.sin(t)],1); c.fill(s3(E),'#dfe3ee',.90); c.fill(s3(np.vstack([E[70:112],[(x,y)]])),'#ffffff',.55); c.line(s3(E),'#b9a888',2.6,1,True); c.line(s3([(x,y-r*1.12),(x,y-r*1.42)]),'#b9a888',2)
            c.line(s3(np.stack([x+r*.62*np.cos(t[62:104]),y+r*.86*np.sin(t[62:104])],1)),'#ffffff',3,.9); c.line(s3(np.stack([x+r*.72*np.cos(t[2:44]),y+r*.96*np.sin(t[2:44])],1)),'#a9b4d0',2,.7)
            for i,(dx,dy) in enumerate(((-.26,-.30),(.26,.02),(-.20,.40))): c.line(s3([(x+r*dx,y+r*dy),(x+(r*.8 if dx>0 else -r*.8),y+r*(dy-.10))]),'#c3b7a6',1.2); feuille(c,(x+r*dx-6.5,y+r*dy),0,13,5.4,'ovale','#c2b39f','#d6c9b8','#e8dece',veins=0)
    def l3(c): [croix(c,x,y,17,'#a85aa8','#cf8ccf','#f0e08a',o) for x,y,o in ((40,344,10),(66,372,30),(320,352,0),(298,382,24),(48,404,16),(316,414,38))]; [tige(c,(p,((p[0]+x)/2,y+26),(x,y+3)),2,1.6,'#7f9f7a') for x,y,p in ()]
    def l0(c):
        for P in (((178,470),(90,440),(52,350)),((184,470),(270,446),(312,360))): tige(c,P,4,2.6,'#7f9f7a')
    return 'canal','hiver',[l0,l1,l3,l2]
RECETTES.clear(); RECETTES.update({'sambucus-ebulus':hieble,'bryonia-dioica':bryone,'clematis-vitalba':clematite,'solanum-dulcamara':douce,'mercurialis-annua':mercuriale,'euphorbia-lathyris':epurge,'euphorbia-maculata':maculee,'ecballium-elaterium':concombre,'ranunculus-repens':rampante,'lactuca-virosa':vireuse,'calystegia-sepium':lisehaies,'solanum-pseudocapsicum':pommier,'ornithogalum-umbellatum':ornithogale,'galega-officinalis':galega,'asplenium-trichomanes':capillaire,'polypodium-interjectum':polypode,'orobanche-hederae':orobanche,'dipsacus-fullonum':cardere,'anacamptis-pyramidalis':orchis,'hypericum-perforatum':millepertuis,'mirabilis-jalapa':bellenuit,'lunaria-annua':lunaire})
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p: print(p.map(rendre,sys.argv[1:] or list(RECETTES)))
