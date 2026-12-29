"""Onzieme lot : herbes, laiches et joncs communs (235 a 261)."""
from plantes11 import *
import plantes11
BH=(180,518)
KV=(('#4f8f5a','#7cb878','#e0f4c4'),('#428048','#6aa666','#d0e8b2')); KG=(('#5f9a94','#8cc0b4','#e8f8f0'),('#4f8a84','#7cb0a4','#d8ece4')); KJ=(('#8f9a4e','#bcc472','#f6f6c8'),('#7f8a42','#acb464','#e8eab4'))
def chau(c,F,b=BH,w=4.4,col='#93b06c',k=.45,noeuds=(.32,),L=84,R=4.2,cols=H1,x0=0):
    return [chaume(c,((b[0]+(x-b[0])*x0,b[1]),(b[0]+(x-b[0])*k,(y+b[1])/2),(x,y)),w,col,noeuds=noeuds,L=L,R=R,cols=cols) for x,y,*_ in F]
_ed=epidense
def epidense(c,p,a,L,R,cols,**k): _ed(c,p,a,L,R,tuple(x[:2] for x in cols),**k)
def panicule(c,q,j0,j1,pas,Lm,ang,f,ax='#a9b878',mince=.35,n=(1,.55)):
    """rameaux par etages, un epillet a chaque bout"""
    for m,j in enumerate(range(j0,j1,pas)):
        L=Lm*(1-(m*pas)/(j1-j0))**.8+7
        for s_ in (-1,1):
            p=q[j]; a=di(q,j)+s_*ang; e=p+unit(r_(a))*L; c.line(s3([p,e]),ax,1.6)
            for t in n: f(c,p+(e-p)*t,a+(0 if t==1 else -s_*20))
    f(c,q[39],di(q,39))
def fromental():
    F=((180,120),(102,196),(262,186)); D=[]
    def l1(c):
        touffe(c,BH,11,170,5.6,KV,60); Q=chau(c,F,L=110,R=5,noeuds=(.28,.5))
        for i,q in enumerate(Q): panicule(c,q,20,39,3,30 if i==0 else 24,34,lambda c,p,a:D.append((p,a)),n=(1,.4))
    def l2(c):
        for p,a in D: m=p+unit(r_(a))*9; c.line(s3([p,m,m+unit(r_(a+34))*13]),'#8a5a42',1.4); epil(c,p,a,17,4.4,2,('#a8b46a','#d8dc9a','#fbfbe0'),0); [c.circ((*s3(p+np.array([d,7])),),1.5*S,'#f0c24a') for d in (-2.4,2.4)]
    return 'colline','ete',[l1,l2]
def barbon():
    F=((180,170,1.15),(92,226,.95),(270,218,.95),(136,280,.8),(228,274,.8))
    def l1(c): touffe(c,BH,13,170,4.4,KG,62); [[c.circ((*s3(q[j]),),3.6*S,'#e8e0c8') for j in (12,20)] for q in chau(c,F,w=4,L=70,col='#b8a07a')]
    def l2(c):
        for x,y,k in F:
            for n,a in enumerate((-126,-112,-101,-90,-79,-68,-54)):
                L=(70-abs(a+90)*.45)*k; P=[rep((x,y+8),a,L,(a+90)*.004,u,0) for u in np.linspace(0,L,16)]; c.line(s3(P),'#c8a88a',1.6)
                for m,p in enumerate(P[2:]):
                    for s_ in (-1,1): [c.line(s3([p,p+unit(r_(a+s_*(26+z)))*(15-m*.4)*k]),'#ffffff',1.2,.85) for z in (0,16)]
                    if m%2: feuille(c,p,a+(12 if m%4 else -12),8*k,2*k,'goutte','#b8846a','#e0b498','#fff0e0',veins=0)
    return 'ville','crepuscule',[l1,l2]
def brograppe():
    F=((180,136),(108,208),(256,200)); D=[]
    def l1(c):
        touffe(c,BH,11,150,5,KV,58)
        for i,q in enumerate(chau(c,F,L=84)):
            for n,j in enumerate(range(20,39,3)): s_=1 if n%2 else -1; e=q[j]+unit(r_(di(q,j)+s_*24))*(20-n*1.6); c.line(s3([q[j],e]),'#a9b878',1.7); D.append((e,di(q,j)+s_*14,1.1 if i==0 else .92))
            D.append((q[39],di(q,39),1.1 if i==0 else .92))
    return 'colline','aube',[l1,lambda c:[epil(c,p,a,40*k,6.2*k,6,('#6f9a62','#a8cc88','#f4fbe0'),11*k,'#a87a62',False,11,1.3) for p,a,k in D]]
def bromou():
    F=((180,176,1.1),(100,230,.92),(264,222,.92),(62,310,.8),(304,302,.8)); K=(('#8fa87a','#c0d4a4','#fbfff0'),('#a88a7a','#d4b8a4','#fff6ec')); D=[]
    def l1(c): touffe(c,BH,13,120,5.4,KV,68); [poils(c,q,24,6,'#ffffff',1) for q in chau(c,F,w=4,L=66)]
    def l2(c):
        for x,y,k in F:
            for n,(dx,dy,a) in enumerate(((-22,14,-116),(22,10,-64),(-15,-10,-106),(15,-14,-74),(-5,-32,-96),(6,-48,-84),(0,4,-90))): c.line(s3([(x,y+30*k),(x+dx*k,y+dy*k)]),'#a9b878',1.6); epil(c,(x+dx*k,y+dy*k),a,37*k,7.4*k,7,K[n%2],9*k,'#a87a62',False,13,1.2)
    return 'colline','crepuscule',[l1,l2]
def laichet(c,b,F,K,ax='#8fae6a',w=3.4,arc=.5,k=.4): 
    return [liane(c,(b,(b[0]+(x-b[0])*k*.4,b[1]-(b[1]-y)*.55),(b[0]+(x-b[0])*k,y-10),(x,y)),w,ax,w*.7) for x,y,*_ in F]
def boulep(c,p,r,K,n=11):
    for i in range(n): a=360*i/n; feuille(c,p,a,r,r*.30,'goutte',*K[i%2],veins=0,lw=.8)
    c.circ((*s3(p),),r*.34*S,K[0][1])
def lecartee():
    F=((44,262),(104,176),(196,140),(276,186),(326,270)); K=(('#6f9a4e','#a4cc74','#f4fbd0'),('#5f8a42','#94bc66','#e4f0c0'))
    def l1(c): touffe(c,BH,17,190,4.2,KV,74,.9); Q.extend(laichet(c,BH,F,K))
    Q=[]
    def l2(c):
        for q in Q: [boulep(c,q[j],r,K) for j,r in ((20,8),(26,8.6),(31,9),(35,9),(38,9))]; [c.line(s3([q[20],q[20]+unit(r_(di(q,20)+22))*26]),'#8fae6a',1.8)]
    return 'ville','hiver',[l1,l2]
def catapode():
    F=((180,190,-92),(112,236,-108),(248,230,-72),(62,306,-122),(300,300,-58),(146,300,-98),(216,294,-82)); K=(('#7f9a52','#b0c878','#fbfbd8'),('#9a7a5a','#c8a880','#fbeed4'))
    def l1(c):
        touffe(c,(180,440),15,104,3.4,KJ,78,.5)
        for x,y,a in F: c.line(s3(bez(np.array([180.,440]),np.array([180+(x-180)*.5,(y+440)/2+20]),np.array([x,y+44.]),np.linspace(0,1,20))),'#a89a5a',3.4)
    def l2(c):
        for m,(x,y,a) in enumerate(F):
            u=unit(r_(a)); o=np.array([-u[1],u[0]]); p0=np.array([x,y+44.]); L=92 if y<240 else 70; c.line(s3([p0,p0+u*L]),'#a89a5a',2.8)
            for n in range(9):
                s_=1 if n%2 else -1; p=p0+u*L*(.08+.10*n); l=24-n*1.7; epil(c,p,a+s_*34,l,2.9,6,K[(n+m)%2],0,ev=17)
            epil(c,p0+u*L*.95,a,15,2.7,5,K[0],0,ev=16)
    return 'mur','ete',[l1,l2]
def cheveux():
    rg=R0(5)
    def l0(c): [feuille(c,(180+d*.18,520),-90+d,rg.uniform(170,240),1.7,'epee',*KJ[n%2],veins=0,cv=(1 if d>0 else -1)*(.5+abs(d)/70)) for n,d in enumerate(np.linspace(-52,52,46))]
    def l1(c):
        for n,d in enumerate(np.linspace(-46,46,30)):
            L=rg.uniform(280,372)-abs(d)*1.6; cv=(1 if d>=0 else -1)*(.45+abs(d)/52); P=[rep((180+d*.15,518),-90+d*.7,L,cv,u,0) for u in np.linspace(0,L,40)]; c.line(s3(P),('#d8b46a','#f0d490','#c89a52')[n%3],1.7)
            for g in range(24,40,2): a=math.degrees(r_(-90+d*.7)+cv*g/40); [c.line(s3([P[g],P[g]+unit(r_(a+s_*13))*30]),('#fbe8b8','#f0d490')[g%4//2],1,.9) for s_ in (-1,1)]; feuille(c,P[g],a+(12 if g%4 else -12),7,1.4,'goutte','#b8864a','#e0b87a','#fff4d8',veins=0)
    return 'ville','ete',[l0,l1]
def epiplat(c,p,a,L,R,n,K,cv=0,ar=0,tranche=False):
    P=[rep(p,a,L,cv,u,0) for u in np.linspace(0,L,30)]; c.line(s3(P),'#8fa85e',3)
    for i in range(n):
        u=i/(n-1)*.94; s_=1 if i%2 else -1; q=rep(p,a,L,cv,L*u,0); d=a+math.degrees(cv*u); k=1-.30*u
        for z in ((14,24,34) if not tranche else (18,)): feuille(c,q,d+s_*z,R*k,R*(.17 if not tranche else .24)*k,'goutte',*K[(i//2+(z>20))%2],veins=0,lw=.8); ar and c.line(s3([q+unit(r_(d+s_*z))*R*k*.9,q+unit(r_(d+s_*z*.7))*(R*k+ar)]),'#c8b478',1.1)
def rampant(c,y=498):
    q=tige(c,((14,y+4),(120,y-10),(230,y+8),(350,y-4)),5,4.4,'#e8d8a8'); [c.line(s3([q[j],q[j]+[d,14]]),'#e8d8a8',1.6) for j in range(3,39,4) for d in (-5,1,6)]; [c.circ((*s3(q[j]),),3.4*S,'#c8a870') for j in range(3,39,4)]; return q
def chiendentr():
    F=((180,176,96),(92,226,80),(268,218,82),(46,306,60),(316,298,62))
    def l1(c):
        rampant(c)
        for x,y,L in F: b=(180+(x-180)*.92,496); q=chaume(c,(b,(b[0],(y+496)/2),(x,y+20)),4.2,noeuds=(.2,.45,.68),L=84,R=6.4,cols=H1)
    return 'ville','aube',[l1,lambda c:[epiplat(c,(x,y+22),-90+(x-180)*.05,L,24,15,(('#5f9a5a','#94c480','#f0fad4'),('#6fa864','#a8d08e','#fafde4'))) for x,y,L in F]]
def chiendentp():
    F=((180,150,112),(104,206,92),(258,198,94),(58,290,70),(304,282,72))
    def l1(c):
        rampant(c,502)
        for x,y,L in F: b=(180+(x-180)*.8,498); chaume(c,(b,(b[0],(y+498)/2),(x,y+20)),4.4,'#7f9e96',noeuds=(.16,.34,.54,.72),L=78,R=3.8,cols=KG[0])
    return 'canal','hiver',[l1,lambda c:[epiplat(c,(x,y+22),-90+(x-180)*.04,L,22,17,(('#4f8a86','#84b8ae','#ecf8f4'),('#5f9a94','#98c8bc','#f8fdfb')),tranche=True) for x,y,L in F]]
def pieddecoq():
    F=((180,140,1.15),(92,222,.9),(274,214,.92)); K=(('#7a4a5e','#a8708a','#f4d8e4'),('#6f8a4e','#a0bc74','#f0f8d0'))
    def l1(c):
        [feuille(c,(x,518),a,l,8.4,'epee',*KV[n%2],veins=1,cv=v,lw=2) for n,(x,a,l,v) in enumerate(((170,-150,150,-.8),(190,-30,150,.8),(164,-124,170,-.6),(196,-56,170,.6)))]
        for x,y,k in F: q=chaume(c,(BH,(180+(x-180)*.5,(y+518)/2+10),(x,y+20)),6,'#a8707a',noeuds=(.3,.52),L=104,R=7,cols=KV[0])
    def l2(c):
        for x,y,k in F:
            c.line(s3([(x,y+24),(x,y-46*k)]),'#a8707a',3)
            for n in range(9):
                s_=1 if n%2 else -1; p=np.array([x,y+(24-n*8.4)*k]); a=-90+s_*(62-n*4.6); L=(48-n*3)*k
                for m in range(7): e=p+unit(r_(a))*L*(.16+.14*m); [c.line(s3([e,e+unit(r_(a+z))*13*k]),'#b87a92',1.1) for z in (-28,28)]; [feuille(c,e,a+z,10.4*k,3.4*k,'ovale',*K[(m+n)%2],veins=0,lw=.7) for z in (-46,46)]
            epil(c,(x,y-46*k),-90,24*k,4.4*k,5,K[0],9*k,'#b87a92')
    return 'canal','crepuscule',[l1,l2]
def eleusine():
    F=((180,196,1.2),(82,270,.92),(284,262,.94),(134,340,.76),(232,336,.76)); K=(('#5f9a5e','#94c884','#f4fcdc'),('#4f8a50','#84b874','#e4f0c8'))
    def l1(c): touffe(c,BH,13,136,8,KV,80,.5); [tige(c,(BH,(180+(x-180)*.6,(y+518)/2+16),(x,y)),6*k,4.4*k,'#a8c48a') for x,y,k in F]
    def l2(c):
        for x,y,k in F:
            for n,(a,dy) in enumerate(((-142,0),(-116,0),(-92,0),(-66,0),(-38,0),(-20,22))):
                L=(82-abs(a+90)*.16)*k; o=(x,y+dy*k); c.line(s3([o,rep(o,a,L,0,L,0)]),'#7fae6e',4.4*k)
                for m in range(15): u=L*(.06+.062*m); [feuille(c,rep(o,a,L,0,u,0),a+s_*34,12*k,3*k,'goutte',*K[(m+(s_>0))%2],veins=0,lw=.8) for s_ in (-1,1)]
    return 'ville','hiver',[l1,l2]
def pampa():
    F=((180,128,1.2,-90),(94,190,1,-102),(270,180,1,-78),(44,280,.8,-114),(320,270,.8,-66))
    def l1(c): touffe(c,(180,520),35,210,4.4,KG,84,1.0,3); [tige(c,((180+(x-180)*.2,516),(180+(x-180)*.7,(y+516)/2),(x,y+44)),5.4,4,'#c8b48a') for x,y,k,a in F]
    def l2(c):
        for x,y,k,a in F:
            o=(x,y+54*k); L=128*k; rg=R0(int(x))
            for i in range(70)[::-1]:
                t=i/69; w=math.sin(math.pi*min(1,.16+t*.9))**.7; p=rep(o,a,L,0,L*t*.86,rg.uniform(-1,1)*13*w*k); feuille(c,p,a+rg.uniform(-32,32)*(1-t*.6),(26-8*t)*k,3.4*k,'goutte',*((('#e4d4b8','#fff8e8','#ffffff'),('#d8c0a4','#f8ead0','#ffffff'),('#e8c8c4','#fdeee8','#ffffff'))[i%3]),veins=0,lw=.8)
    return 'colline','crepuscule',[l1,l2]
def raygrass():
    F=((180,140,122),(112,190,104),(246,182,106),(62,272,82),(298,264,84))
    def l1(c): touffe(c,BH,17,140,4.6,KV,66); chau(c,[(x,y+30) for x,y,L in F],w=3.8,L=80,k=.4)
    return 'colline','hiver',[l1,lambda c:[epiplat(c,(x,y+32),-90+(x-180)*.06,L,20,16,(('#5a9a52','#90c878','#f0fcd0'),('#6aa85e','#a4d48a','#fafee0')),tranche=False) for x,y,L in F]]
def jonc(col,hl,F,B,scene,amb,serre=True):
    def l1(c):
        for n in range(23): d=(n-11)*3.1; h=170+((n*53)%90); a=-90+d*.9; tige(c,((180+d*1.5,520),(180+d*1.7,520-h*.6),(180+d*2.6,520-h*1.35)),4,.9,col if n%2 else hl)
        for x,y,h in F: q=tige(c,((180+(x-180)*.3,520),(180+(x-180)*.55,(y+520)/2),(x,y)),4.6,3.4,col); c.line(s3(q-[1,0]),hl,1.3); e=np.array([x+(x-180)*.16,y-h]); c.fill(s3(taper(bez(np.array([x,y],float),np.array([x+(x-180)*.06,y-h*.5]),e,np.linspace(0,1,20)),3.4,.5)),col)
    def l2(c):
        for x,y,h in F:
            s_=1 if x>=180 else -1; rg=R0(int(x)); N=20 if serre else 15
            for i in range(N): a=(-20 if s_>0 else -160)+rg.uniform(-62,62); L=rg.uniform(6,19) if serre else rg.uniform(12,34); e=np.array([x,y])+unit(r_(a))*L; c.line(s3([(x,y),e]),B[0],1.4); [petale(c,e,60*z,5,1.7,B[0],B[1],'lance') for z in range(6)]; c.circ((*s3(e),),1.5*S,B[2])
    return scene,amb,[l1,l2]
def joncample(): return jonc('#4f9a5a','#8cd084',((120,224,96),(206,180,84),(258,240,96),(168,276,104),(72,300,90),(304,310,80)),('#8a5a3a','#c89062','#f4e0b0'),'canal','aube')
def joncglauque(): return jonc('#4f8a8c','#94c8c0',((110,214,86),(200,170,76),(262,226,84),(156,270,96),(64,296,84),(308,300,74)),('#6a4a3a','#a87a5a','#e8d0a0'),'canal','nuit',False)
def fleole():
    F=((180,160,84),(108,210,70),(252,204,72),(62,290,56),(302,282,58),(146,296,52),(218,292,54))
    def l1(c): touffe(c,BH,11,96,5,KV,74,.5); [poils(c,q,20,5,'#ffffff',1) for q in chau(c,[(x,y+36) for x,y,L in F],w=3.4,L=54,R=4)]
    return 'ville','ete',[l1,lambda c:[epidense(c,(x,y+38),-90+(x-180)*.08,L,13 if L>66 else 10.4,(('#8fae6a','#c8e09a','#ffffff'),('#a4bc7a','#dcecb0','#ffffff'),('#7f9e5e','#b4d08a','#ffffff')),n=int(L*.62),l=.86,w=.17,kind='goutte',fin=.45,ec=40) for x,y,L in F]]
def laipend():
    K=(('#5f8a42','#94b866','#f0f8cc'),('#7a6a3a','#a8985a','#f0e8b8')); T3=(((180,520),(150,300),(170,120),(262,110)),((176,520),(120,360),(90,190),(30,186)),((184,520),(230,380),(270,250),(338,250))); Q=[]
    def l1(c): [feuille(c,(180+d,520),a,l,12,'epee',*KV[n%2],veins=1,cv=v,lw=2.6) for n,(d,a,l,v) in enumerate(((-16,-158,170,-.9),(16,-22,170,.9),(-12,-134,196,-.8),(12,-46,196,.8),(-6,-112,180,-.5),(6,-68,180,.5)))]; Q.extend(liane(c,P,5,'#8fae5a',3) for P in T3)
    def l2(c):
        for i,q in enumerate(Q):
            for n,(j,L) in enumerate(((20,92),(25,92),(30,86),(35,78)) if i==0 else ((22,84),(28,80),(34,72))):
                p=q[j]; s_=1 if i!=1 else -1; e=p+np.array([s_*9,12]); c.line(s3(bez(p,p+np.array([s_*8,-2]),e,np.linspace(0,1,10))),'#8fae5a',1.8); epidense(c,e,90-s_*4,L,5.6,K,n=int(L*.6),l=1.1,w=.32,kind='goutte',fin=.7,ec=38)
            epidense(c,q[39],di(q,39)+(28 if i!=1 else -28),46,4,(('#a8784a','#d4a878','#fbecd0'),('#b88a5a','#e0bc8c','#fff4dc')),n=26,l=1,w=.24,fin=.5,ec=20)
    return 'canal','crepuscule',[l1,l2]
def lairenard():
    F=((180,166,1.2),(104,218,1),(258,210,1),(58,300,.82),(304,292,.82)); K=(('#7a5a34','#a8845a','#f4e0b4'),('#6f8a42','#a4bc6a','#f4f8cc'))
    def l1(c):
        touffe(c,BH,15,170,7.4,KV,66)
        for x,y,k in F: q=tige(c,((180+(x-180)*.3,518),(180+(x-180)*.7,(y+518)/2),(x,y+20)),7*k,5*k,'#6f9a52'); c.line(s3(q+[1.3,0]),'#b4d48a',2)
    def l2(c):
        for x,y,k in F:
            c.line(s3([(x,y+30*k),(x+22*k,y+2*k)]),'#7aa45a',2.4)
            for n in range(6): p=np.array([x,y+(24-n*12)*k]); w=(1-.09*n)*k; [ [feuille(c,p+np.array([s_*7*w,0]),-90+s_*(66-z*22),17*w,4.2*w,'goutte',*K[(z+n)%2],veins=0,lw=.8) for z in range(5)] for s_ in (-1,1)]
            [feuille(c,(x,y-40*k),-90+z,16*k,4*k,'goutte',*K[abs(z)//20%2],veins=0) for z in (-40,-20,0,20,40)]
    return 'canal','aube',[l1,l2]
def laiglauque():
    F=((180,150,-90),(108,200,-100),(254,192,-80),(64,286,-108),(298,278,-72)); K=(('#4a3a4a','#7a6478','#e8d8e4'),('#6f8a5a','#a0b884','#f0f8dc')); Q=[]
    def l1(c): touffe(c,BH,19,170,5.4,KG,74,.8); Q.extend([liane(c,((180+(x-180)*.3,518),(180+(x-180)*.4,400),(x,y+110),(x,y+36)),3.4,'#7f9e86',2.6) for x,y,a in F])
    def l2(c):
        for q,(x,y,a) in zip(Q,F):
            k=1.05 if x==180 else .88
            for g,z,L in ((0,0,40),(6,-16,32)): epidense(c,(x+g*.3,y+38),a+z,L*k,4.6*k,(('#8a5a4a','#b8846a','#f4d8c4'),('#6a4a4a','#9a7068','#ecd0c4')),n=20,l=1,w=.26,fin=.5,ec=22)
            for j,s_,L in ((32,1,34),(26,-1,36)): p=q[j]; e=p+np.array([s_*17,6]); c.line(s3(bez(p,p+np.array([s_*13,-8]),e,np.linspace(0,1,12))),'#7f9e86',1.8); epidense(c,e,90-s_*12,L*k,7.4*k,K,n=20,l=.9,w=.36,kind='ovale',fin=.7,ec=48)
    return 'colline','hiver',[l1,l2]
def luzule():
    F=((180,176,1.15),(108,228,.95),(256,220,.95),(66,310,.8),(302,302,.8)); K=(('#5f9a4e','#94c470','#fbfff0'),('#6fa85a','#a4d080','#ffffff'))
    def l1(c):
        for n,(a,l) in enumerate(((-172,96),(-8,96),(-152,118),(-28,118),(-130,122),(-50,122),(-108,110),(-72,110))):
            v=(a+90)*-.004; feuille(c,B0,a,l,6.4,'epee',*K[n%2],veins=1,cv=v); [c.line(s3([rep(B0,a,l,v,l*u,s_*5),rep(B0,a,l,v,l*u+5,s_*19)]),'#ffffff',1.1,.95) for u in (.15,.3,.45,.6,.75,.88) for s_ in (-1,1)]
        pieds(c,F,w=3.4,col='#9a8a5a',e=20)
    def l2(c):
        for x,y,k in F:
            for n,(dx,dy) in enumerate(((0,-26),(-30,-4),(30,-6),(-15,12),(16,12))):
                X,Y=x+dx*k,y+dy*k; c.line(s3(bez(np.array([x,y+24*k]),np.array([x+dx*k*.4,Y]),np.array([X,Y]),np.linspace(0,1,12))),'#8a7a4a',2.6)
                for gx,gy in ((-6,0),(6,0),(0,-7),(0,5)): [petale(c,(X+gx*k,Y+gy*k),60*z+n*9,8*k,2.4*k,'#6a4230','#a87650','lance') for z in range(6)]; [c.circ(((X+gx*k+3*k*math.cos(t))*S,(Y+gy*k+3*k*math.sin(t))*S),1.4*k*S,'#ffe27a') for t in np.linspace(0,5.2,6)]
    return 'colline','aube',[l1,l2]
def paspale():
    F=((180,132,1.15,1),(104,206,.95,-1),(262,198,.95,1)); K=(('#6f9a5a','#a4c880','#fbffe8'),('#7fa864','#b8d894','#ffffff')); Q=[]
    def l1(c): touffe(c,BH,13,170,8.4,KV,72); Q.extend(chau(c,F,w=5,L=110,R=8,cols=KV[0]))
    def l2(c):
        for q,(x,y,k,z) in zip(Q,F):
            for n,j in enumerate((23,28,33,38)):
                s_=z*(1 if n%2 else -1); p=q[j]; a=-90+s_*46; L=(80-n*5)*k; cv=s_*1.9; P=[rep(p,a,L,cv,u,0) for u in np.linspace(0,L,30)]; c.line(s3(P),'#a8b878',2)
                for m in range(2,30,2):
                    d=a+math.degrees(cv*m/30); o=unit(r_(d+90)); [ (ell_(c,*(P[m]+o*g*4.2*k),4*k,3.4*k,K[(m//2+(g>0))%2][0]),ell_(c,*(P[m]+o*g*4.2*k-np.array([.8,.9])),2.7*k,2.2*k,K[(m//2+(g>0))%2][1])) for g in (-1,1)]
                    if m%4==0: [c.line(s3([P[m]+o*g*7*k,P[m]+o*g*13*k]),'#2a1a34',1.8) for g in (-1,1)]
                    elif m%6==0: c.circ((*s3(P[m]+o*11*k),),1.7*S,'#e8c04a')
    return 'canal','ete',[l1,l2]
def patcommun():
    F=((180,120),(100,200),(264,192)); D=[]
    def l1(c):
        touffe(c,BH,13,140,5,KV,64)
        for i,q in enumerate(chau(c,F,w=4,L=96,noeuds=(.26,.46))): panicule(c,q,19,39,4,62 if i==0 else 48,58,lambda c,p,a:D.append((p,a)),n=(1,.74,.48))
    return 'ville','crepuscule',[l1,lambda c:[epil(c,p,a,13,3.4,3,(('#6a9a5e','#a4d08c','#ffffff') if i%3 else ('#8a6a8e','#bc9cc0','#ffffff')),0,ev=16) for i,(p,a) in enumerate(D)]]
def roseau():
    F=((180,150,1.2,16),(90,210,1,-14),(272,202,1,18),(40,300,.8,-12),(322,292,.8,14))
    def l1(c):
        for x,y,k,z in F:
            b=180+(x-180)*.9; q=tige(c,((b,528),(b+4,(y+528)/2),(x,y+40)),7*k,4.4*k,'#b8b878'); [c.circ((*s3(q[j]),),5*k*S,'#8a8a52') for j in (8,17,26)]
            for n,j in enumerate((7,13,19,25,31)): s_=1 if (n+int(z>0))%2 else -1; feuille(c,q[j],-90+s_*46,(94-n*5)*k,8*k,'epee',*KG[n%2],veins=1,cv=s_*.5,lw=2)
    def l2(c):
        for x,y,k,z in F:
            o=np.array([x,y+44.]); L=112*k; rg=R0(int(x)); cv=z*.02
            for i in range(60)[::-1]: t=i/59; p=rep(o,-90,L,cv,L*t*.9,0); s_=1 if i%2 else -1; a=-90+math.degrees(cv*t)+s_*rg.uniform(14,46)*(1-t*.5)+z*.5; l=(44-22*t)*k*min(1,.6+t*3); e=p+unit(r_(a))*l; c.line(s3([p,e]),'#a8886a',1.2); [feuille(c,p+(e-p)*u,a+g,12*k,2.6*k,'goutte',*((('#7a5a78','#aa8aa6','#f8ecf4'),('#a88a6a','#d8bc98','#fff8e8'))[(i//2)%2]),veins=0,lw=.7) for u in (.4,.7,1) for g in (-12,12)]
    return 'canal','ete',[onde(470,5,*EAU,.5),l1,l2]
def setaire(F,K,soie,scene,amb,crochet=False,cv=0):
    def l1(c): touffe(c,BH,11,130,7.4,KV,70); [chaume(c,(BH,(180+(x-180)*.45,(y+518)/2),(x,y+46)),4.2,'#a8a870',noeuds=(.34,.56),L=88,R=7,cols=KV[0]) for x,y,L,z in F]
    def l2(c):
        for x,y,L,z in F:
            o=(x,y+48); a=-90+(x-180)*.05; n=int(L*.42)
            for i in range(n)[::-1]:
                t=i/(n-1); w=(1-.45*t**2); g=z*cv
                for s_ in (-1,1):
                    p=rep(o,a,L,g,L*t,s_*3.4*w); d=a+math.degrees(g*t)
                    for u,l in ((34,21),(58,18)):
                        e=p+unit(r_(d+s_*u))*l*w; c.line(s3([p,e]),soie,1.2,.95); crochet and [c.line(s3([p+(e-p)*v,p+(e-p)*v-unit(r_(d+s_*u+h))*4]),soie,1.1) for v in (.6,.95) for h in (-32,32)]
                    feuille(c,p,d+s_*40,10*w,3.6*w,'ovale',*K[(i+(s_>0))%2],veins=0,lw=.7)
    return scene,amb,[l1,l2]
def setrugueuse(): return setaire(((180,150,104,0),(100,206,86,0),(262,198,88,0),(50,296,64,0),(312,288,66,0)),(('#5f9a5a','#94c884','#ffffff'),('#4f8a4c','#84b874','#f0ffe0')),'#7a4a6a','ville','aube',True)
def setverte(): return setaire(((180,150,100,1),(100,206,82,-1),(262,198,84,1),(50,296,62,-1),(312,288,64,1)),(('#6aa84e','#a4d878','#ffffff'),('#5a983f','#94c868','#f4ffdc')),'#f4f0b8','ville','ete',False,.55)
def souchet(F,K,ax,scene,amb,plat,b=BH):
    def l1(c):
        touffe(c,b,13,170,7,KV,70,.8)
        for x,y,k in F: q=tige(c,((180+(x-180)*.25,518),(180+(x-180)*.6,(y+518)/2),(x,y+30*k)),7*k,5*k,'#6fa85a'); c.line(s3(q+[1.4,0]),'#b8e09a',2)
        for x,y,k in F: [feuille(c,(x,y+30*k),a,l*k,5.4*k,'epee',*KV[n%2],veins=1,cv=v) for n,(a,l,v) in enumerate(((-176,96,-.35),(-4,96,.35),(-206,70,-.1),(26,70,.1),(-150,64,-.3),(-30,64,.3)))]
    def l2(c):
        for x,y,k in F:
            for n,(a,L) in enumerate(((-152,50),(-28,50),(-128,60),(-52,60),(-106,66),(-74,66),(-90,34),(-90,4))):
                e=np.array([x,y+30*k])+unit(r_(a))*L*k; c.line(s3([(x,y+30*k),e]),ax,2)
                if plat:
                    for i in range(11): feuille(c,e,i*360/11+n*9,14*k,4*k,'ovale',*K[i%2],veins=1,lw=.8)
                    c.circ((*s3(e),),3*k*S,K[0][1])
                else: [feuille(c,e-unit(r_(a))*g,a+z,20*k,2.7*k,'lance',*K[(i)%2],veins=0,lw=.8) for i,(z,g) in enumerate(((-64,0),(64,0),(-38,0),(38,0),(-14,0),(14,0),(-52,9),(52,9)))]
    return scene,amb,[l1,l2]
def soufausse(): return souchet(((180,150,1.2),(84,232,.92),(280,224,.92)),(('#7fae4a','#b8dc74','#f8ffd0'),('#6f9e3e','#a4cc62','#e8f4b8')),'#8fb85a','canal','hiver',True)
def soulong(): return souchet(((180,140,1.2),(88,226,.94),(276,218,.94)),(('#8a3f2e','#c4704e','#fbd8b8'),('#a0523a','#d88a62','#ffe8cc')),'#8fb85a','canal','aube',False)
RECETTES=plantes11.RECETTES; RECETTES.clear(); RECETTES.update({'arrhenaterum-elatius':fromental,'botriochloa-barbinodis':barbon,'bromus-racemosus':brograppe,'bromus-hordeaceus':bromou,'carex-divulsa':lecartee,'catapodium-rigidum':catapode,'nassella-tenuissima':cheveux,'elytrigia-repens':chiendentr,'elytrigia-pungens':chiendentp,'echinochloa-crus-galli':pieddecoq,'eleusine-indica':eleusine,'cortaderia-selloana':pampa,'lolium-perenne':raygrass,'juncus-effusus':joncample,'juncus-glaucus':joncglauque,'rostraria-cristata':fleole,'carex-pendula':laipend,'carex-vulpina':lairenard,'carex-flacca':laiglauque,'luzula-campestris':luzule,'paspalum-dilatatum':paspale,'poa-trivialis':patcommun,'phragmites-australis':roseau,'setaria-verticillata':setrugueuse,'setaria-viridis':setverte,'cyperus-eragrostis':soufausse,'cyperus-longus':soulong})
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p: print(p.map(rendre,sys.argv[1:] or list(RECETTES),chunksize=1))
