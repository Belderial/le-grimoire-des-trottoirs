"""Quatrieme lot : les herbes tres communes (Poacees)."""
from plantes4 import *
H1=('#3f7f62','#63a57e','#d4ecc4'); H2=('#4f9068','#7ab588','#e2f2cc'); PA=('#b59a62','#dcc48c','#fbeecb')
def touffe(c,b,n,L,R,cols,amp=76,cv=.7,seed=1,**k):
    rg=R0(seed)
    for i in sorted(range(n),key=lambda i:-abs(i-(n-1)/2)): a=-90+(i-(n-1)/2)*(2*amp/(n-1)); feuille(c,b,a,L*rg.uniform(.78,1.06),R,'epee',*cols[i%len(cols)],veins=0,cv=(cv if a<-90 else -cv)*(abs(a+90)/amp)**.8,**k)
def chaume(c,P,w=4.6,col='#93b06c',noeuds=(.30,.56),L=92,R=4.2,cols=H1,w1=2.4):
    q=tige(c,P,w,w1,col)
    for n,t in enumerate(noeuds): p=pt(q,39*t); c.circ((p[0]*S,p[1]*S),w*.66*S,mix(col,'#3a2a30',.35)); s_=1 if n%2 else -1; feuille(c,p,di(q,39*t)+s_*26,L*(1-.2*n),R,'epee',*cols,veins=0,cv=s_*.75)
    return q
def epil(c,p,a,L,R,n,cols,ar=0,arc='#8a6248',coude=False,ev=12,aw=1.5):
    p=np.asarray(p,float); u=unit(r_(a))
    for i in range(n)[::-1]:
        s_=1 if i%2 else -1; q=p+u*(L*.60*i/max(1,n-1)); d=a+s_*(ev*(.6+.5*i/max(1,n-1))); e=q+unit(r_(d))*L*.46
        if ar:
            if coude: m=e+unit(r_(d))*ar*.42; c.line(s3([e,m,m+unit(r_(d+s_*34))*ar*.62]),arc,aw)
            else: c.line(s3([e,e+unit(r_(a+s_*ev*.7))*ar]),arc,aw)
        feuille(c,q,d,L*.50,R,'goutte',*cols,veins=0,lw=1)
def avoineb():
    b=(180,518); D=[]
    def l1(c):
        touffe(c,b,9,150,5.4,(H1,H2),66)
        for P,js,k in ((((180,518),(146,360),(150,190),(224,132)),range(17,40,3),1),(((180,518),(150,420),(96,330),(104,262)),range(22,40,4),.86)):
            q=chaume(c,P)
            for n,j in enumerate(js): p=pt(q,j); L=(58-(j-17)*1.5)*k; e=p+np.array([L*.86,L*.34+6]); t=tige(c,(p,p+np.array([L*.62,-10]),e),1.9,1.3,'#a9b878'); D.append((e,84-n%3*7,k)); D.append((t[22]+np.array([0,1]),96,k*.9)) if n%2==0 else None
    def l2(c): [epil(c,p,a,40*k,6.4*k,2,PA,34*k,'#8a5a42',True,9) for p,a,k in D]
    return 'colline','ete',[l1,l2]
def folle():
    b=(180,518); D=[]
    def l1(c):
        touffe(c,b,9,160,6.4,(H2,H1),62)
        q=chaume(c,(b,(176,340),(182,128)),5.4,L=110,R=5.4)
        for n,j in enumerate(range(16,39,4)):
            p=pt(q,j); L=(39-j)*3.1+26
            for s_ in (-1,1): e=p+np.array([s_*L,L*.10-4]); t=tige(c,(p,p+np.array([s_*L*.55,-L*.32-4]),e),2.1,1.4,'#a9b878'); D.append((e,90-s_*6)); D.append((t[24],90)) if L>62 else None
        D.append((q[39],80))
    def l2(c): [epil(c,p,a,46,8.2,3,(('#7f9a5a','#b2c27c','#f0f4cc')),36,'#5a3a34',True,10,1.8) for p,a in D]
    return 'colline','crepuscule',[l1,l2]
def bromed():
    b=(180,518); D=[]
    def l1(c):
        touffe(c,b,15,170,3.4,(H1,H2),44,.5)
        for x,y in ((108,214),(180,150),(254,214)):
            q=chaume(c,(b,(180+(x-180)*.4,380),(x,y)),4.2,noeuds=(.34,))
            for n,j in enumerate(range(24,39,3)): s_=1 if n%2 else -1; p=pt(q,j); a=-90+s_*(26-n*2)+(x-180)*.08; e=p+unit(r_(a))*(24-n*2); c.line(s3([p,e]),'#93b06c',1.7); D.append((e,a*.6-36))
            D.append((q[39],-90+(x-180)*.08))
    def l2(c): [epil(c,p,a,46,5.4,7,('#6f7f86','#9a8fae','#e6dcee') if i%3 else ('#5f8f62','#8db27c','#e4f0cc'),8,'#8a6a86',False,10,1.3) for i,(p,a) in enumerate(D)]
    return 'colline','aube',[l1,l2]
def bromes():
    b=(180,518); D=[]
    def l1(c):
        touffe(c,b,9,140,5,(H2,H1),66)
        for P,n0,k in ((((180,518),(170,340),(166,186),(192,136)),20,1),(((180,518),(210,420),(262,330),(268,268)),24,.8)):
            q=chaume(c,P)
            for n,j in enumerate(range(n0,40,3)):
                p=pt(q,j); s_=1 if n%2 else -1; L=(66-n*4)*k; e=p+np.array([s_*L*.86,L*.36]); tige(c,(p,p+np.array([s_*L*.66,-L*.42]),e),1.9,1.2,'#a89a86'); D.append((e,90-s_*10,k))
            D.append((q[39]+np.array([4,2]),62,k))
    def l2(c): [epil(c,p,a,42*k,4.8*k,6,('#7a5a78','#a985a4','#f0dcec'),34*k,'#a07a96',False,15,1.4) for p,a,k in D]
    return 'ville','crepuscule',[l1,l2]
def doigt(c,p,a,L,n,cols,r=6.6,cv=.12,ax='#7f9a5e',w=2.4):
    P=[np.asarray(p,float)]
    for i in range(1,31): P.append(P[-1]+unit(r_(a)+cv*i/30)*L/30)
    P=np.array(P); c.fill(s3(taper(P,w,w*.6)),ax)
    for i in range(n): j=2+i*27/(n-1); q=P[int(j)]; d=math.degrees(r_(a)+cv*j/30); s_=1 if i%2 else -1; feuille(c,q,d+s_*24,r*1.5,r*.36,'goutte',*cols,veins=0,lw=.8)
def chiendent():
    b=(180,512); F=((86,280),(136,214),(196,176),(250,232),(300,300))
    def l1(c):
        q=tige(c,((20,508),(120,496),(230,506),(344,500)),4.6,4,'#b08a62')
        for j in range(3,39,5): p=q[j]; [feuille(c,p,-90+s_*48,42,3.6,'epee',*(H1 if j%2 else H2),veins=0,cv=-s_*.3) for s_ in (-1,1)]; [c.line(s3([p,p+[d,11]]),'#b08a62',1.4) for d in (-4,0,4)]
        for x,y in F:
            t=tige(c,((180+(x-180)*.8,502),(180+(x-180)*.9,400),(x,y)),3.4,2.4,'#93b06c')
            for n,j in enumerate(range(5,30,5)): s_=1 if n%2 else -1; feuille(c,t[j],-90+s_*42,48-j*.5,3.6,'epee',*(H2 if n%2 else H1),veins=0,cv=-s_*.25)
    def l2(c): [doigt(c,(x,y),a+(x-180)*.12,62,17,(('#6f7a5a','#9aa878','#eef0d0') if i%2 else ('#7a5a78','#a585a0','#efdfee')),6.4,.10 if a>-90 else -.10) for x,y in F for i,a in enumerate((-148,-118,-90,-62,-32))]
    return 'ville','ete',[l1,l2]
def paquet(c,x,y,r,a0=-90,seed=1):
    rg=R0(seed)
    for i in range(34): t=rg.uniform(-1,1); q=rg.uniform(0,.62); a=a0+t*86; p=np.array([x,y])+unit(r_(a))*r*q; feuille(c,p,a+rg.uniform(-10,10),r*.62,r*.15,'goutte',*((('#6a8f62','#96b880','#eef6d4'),('#7a6a86','#a892b0','#f0e4f2'),('#5f8a6a','#86b08a','#e0f0d0'))[i%3]),veins=0,lw=.9)
def dactyle():
    b=(180,518)
    def l1(c):
        touffe(c,b,13,190,6.2,(H1,H2),56,.75)
        q=chaume(c,(b,(174,350),(186,150)),6,L=120,R=5.4); p=pt(q,25); tige(c,(p,(p+[120,232])/2+[8,-6],(118,226)),3.4,2.8,'#93b06c'); p=pt(q,31); tige(c,(p,(p+[156,186])/2+[4,-4],(158,180)),2.8,2.4,'#93b06c'); t=chaume(c,(b,(230,420),(270,300)),4.6,noeuds=(.4,)); p=pt(t,30); tige(c,(p,(p+[236,318])/2,(236,322)),2.6,2.2,'#93b06c')
    def l2(c): paquet(c,112,226,34,-118,1); paquet(c,152,180,29,-116,2); paquet(c,180,156,34,-104,3); paquet(c,182,204,29,-128,4); paquet(c,266,300,28,-108,5); paquet(c,230,322,22,-128,6); [(c.line(s3([(x,y),(x-9,y+13)]),'#fff0c0',1.1),c.circ(((x-9)*S,(y+14)*S),2*S,'#f4d98a')) for x,y in ((96,232),(108,238),(144,192),(158,166),(170,214),(256,310),(222,328),(176,166))]
    return 'colline','crepuscule',[l1,l2]
def digitaire():
    b=(180,518); F=((180,250,1),(94,344,.72),(272,336,.72))
    def l1(c):
        for x,y,k in F:
            q=tige(c,(b,(180+(x-180)*.45,430),(x,y)),4.6,3,'#a86a72')
            for n,j in enumerate((5,13,22)):
                s_=1 if n%2 else -1; p=q[j]; a=-90+s_*(50-n*4); l=92-n*8; feuille(c,p,a,l,8.4,'epee',*(H2 if n%2 else H1),veins=0,cv=-s_*.4,lw=1.8); [c.line(s3([p+[d,-g],p+[d*2.1,-g-2]]),'#f4f6dc',1.1,.9) for d in (-3.4,3.4) for g in (2,7,12)]
    def l2(c): [doigt(c,(x+dx,y-i%3*6*k),a,L*k,26,('#7a3a56','#a8607e','#f2cfe0') if i%2 else ('#5f7a52','#8fa672','#eaf0cc'),6.6*k,.16 if a>-90 else -.16,'#8a4a62',2.6) for x,y,k in F for i,(a,L,dx) in enumerate(((-156,112,-2),(-132,128,0),(-110,136,1),(-90,142,0),(-70,136,-1),(-48,128,0),(-24,112,2)))]
    return 'ville','aube',[l1,l2]
def orge():
    b=(180,518); F=((100,282,.86),(176,232,1.08),(256,276,.9),(140,372,.7),(226,376,.66))
    def l1(c): touffe(c,b,11,130,5.6,(H2,H1),66); [chaume(c,(b,(180+(x-180)*.4,420),(x,y)),4.4,noeuds=(.5,),L=70) for x,y,k in F]
    def l2(c):
        for x,y,k in F:
            o=(x-180)*.10
            for i in range(12):
                g=y-i*7.2*k
                for s_ in (-1,1):
                    p=np.array([x+o*i*.12+s_*2.4*k,g]); a=-90+s_*(30-i*1.6)+o*.4
                    for d,L in ((0,60),(9*s_,46),(-7*s_,52)): c.line(s3([p,p+unit(r_(a+d))*(L-i*.8)*k]),'#d9c07c' if d else '#c6d089',1.5)
            for i in range(12):
                g=y-i*7.2*k; [feuille(c,(x+o*i*.12,g),-90+s_*30+o*.4,19*k,4.2*k,'goutte',*(PA if i%2 else ('#7f9a5a','#b2c27c','#f0f4cc')),veins=0) for s_ in (-1,1)]
    return 'ville','ete',[l1,l2]
def paturin():
    b=(180,516); F=((78,330),(122,252),(182,196),(240,256),(290,336))
    def l1(c): touffe(c,b,15,104,5.4,(H2,('#58a06a','#86c48c','#eaf8d4')),72,.4); [tige(c,(b,(180+(x-180)*.5,430),(x,y+60)),3.4,2.6,'#9fc07a') for x,y in F]
    def l2(c):
        for x,y in F:
            c.line(s3([(x,y+62),(x,y-26)]),'#9fc07a',2.4)
            for i,g in enumerate((50,28,8,-10)):
                for s_ in (-1,1):
                    L=48-i*11; e=np.array([x+s_*L,y+g+4-i*2]); c.line(s3([(x,y+g),e]),'#9fc07a',1.6)
                    for t in (1,.62,.30): p=np.array([x+s_*L*t,y+g+(4-i*2)*t]); epil(c,p,-90+s_*(56-i*8),17,3.6,4,('#6fa86a','#a5d08c','#ffffff') if t!=.62 else ('#8a7a96','#c0aac6','#ffffff'),0,ev=16)
            epil(c,(x,y-24),-90,19,3.8,4,('#6fa86a','#a5d08c','#ffffff'),0,ev=16)
    return 'ville','hiver',[l1,l2]
def sorgho():
    b=(180,520); rg=R0(8); D=[]; K=('#2f7058','#4a9270','#f4f6e6')
    def l1(c):
        q=tige(c,(b,(176,330),(182,150)),10,4,'#9aae66'); [c.circ((pt(q,j)[0]*S,pt(q,j)[1]*S),6*S,'#6f7a4a') for j in (6,13,20)]
        for x,y,a,l,v in ((178,488,-150,176,-.9),(182,478,-30,176,.9),(177,420,-136,170,-1),(181,410,-44,170,1),(178,356,-124,140,-.9),(181,346,-56,140,.9)): feuille(c,(x,y),a,l,12,'epee',*K,veins=0,cv=v,lw=3.2)
        for n,j in enumerate(range(23,40,2)):
            p=pt(q,j); L=(40-j)*4.4+22
            for s_ in (-1,1):
                e=p+unit(r_(-90+s_*(52-n*1.5)))*L; t=tige(c,(p,(p+e)/2+[s_*3,-6],e),2,1.2,'#a86a5a'); [D.append((t[i],-90+s_*46+rg.uniform(-24,24))) for i in range(12,40,5)]
        D.append((q[39],-90))
    def l2(c): [feuille(c,p,a,14,4,'goutte',*((('#7a2f3a','#a84a50','#f4c0a8'),('#9a5a3e','#c98a5a','#ffe2b8'))[i%2]),veins=0) for i,(p,a) in enumerate(D)]
    return 'colline','braise',[l1,l2]
def sporobole():
    b=(180,518); F=((84,232,0),(130,180,1),(182,148,0),(232,176,0),(280,238,1))
    def l1(c): touffe(c,b,19,178,3.6,(H1,G5,H2),58,.6); [tige(c,(b,(180+(x-180)*.45,400),(x,y)),4,1.8,'#93a86a') for x,y,_ in F]
    def l2(c):
        for x,y,n in F:
            q=bez(np.array(b,float),np.array([180+(x-180)*.45,400.]),np.array([x,y],float),np.linspace(0,1,120))
            for i in range(52,120):
                p=q[i]; d=q[min(i+1,119)]-q[i-1]; a=math.degrees(math.atan2(d[1],d[0])); s_=1 if i%2 else -1; w=1-.55*(i-52)/68; feuille(c,p,a+s_*22,11*w+2,2.9*w+.6,'goutte',*(('#2a2430','#4a4250','#8a8090') if n and i>76 else ('#6f7f5a','#9fae7c','#eef0d0')),veins=0,lw=.8)
    return 'ville','hiver',[l1,l2]
RECETTES.clear(); RECETTES.update({'avena-barbata':avoineb,'avena-fatua':folle,'bromus-erectus':bromed,'bromus-sterilis':bromes,'cynodon-dactylon':chiendent,'dactylis-glomerata':dactyle,'digitaria-sanguinalis':digitaire,'hordeum-murinum':orge,'poa-annua':paturin,'sorghum-halepense':sorgho,'sporobolus-indicus':sporobole})
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p: print(p.map(rendre,sys.argv[1:] or list(RECETTES)))
