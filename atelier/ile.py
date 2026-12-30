"""Images de l'îlot : sols vus d'en haut, murets et mares qui se raccordent, falaises, vide. Lancer : python3 atelier/ile.py
Une case fait 160 x 124, avec 40 au-dessus pour ce qui dépasse. Masque des raccords : 1 nord, 2 est, 4 sud, 8 ouest."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from jardin import *
L_,H_,O_,M_=160,124,40,24
def fond(cal,s=0,om=.30):
    im=compo(L_+2*M_,H_+2*M_,cal,None,om,4,4)[M_:M_+H_,M_:M_+L_]; im=im.copy(); im[...,3]=255; r=np.zeros((H_+O_,L_,4),np.uint8); r[O_:]=im; return r
def dessus(r,cal,om=.42):
    """Pose des calques découpés, qui peuvent dépasser au nord."""
    q=compo(L_,H_+O_,cal,None,om,4,4).astype(np.float32); a=q[...,3:]/255; b=r[...,3:].astype(np.float32)/255; A=a+b*(1-a); C_=(q[...,:3]*a+r[...,:3]*b*(1-a))/np.maximum(A,1e-4); return np.dstack([np.clip(C_,0,255),np.clip(A*255,0,255)]).astype(np.uint8)
plein=lambda c,col:c.fill(rec(0,0,L_+2*M_,H_+2*M_),col)
def brins(c,g,n,ca,cb,y0=O_,y1=O_+H_-4,h=(9,19)):
    P=sorted((g.uniform(y0,y1),g.uniform(6,L_-6)) for _ in range(n))
    for i,(y,x) in enumerate(P): b=g.uniform(-6,6); c.fill(taper(bez(np.array([x,y+3]),np.array([x+b*.2,y-7]),np.array([x+b,y-g.uniform(*h)]),np.linspace(0,1,8)),5,.5),(ca,cb)[i%2])
def pre(k):
    g=R(20+k); r=fond([lambda c:plein(c,'#7fae62'),lambda c:[c.circ((g.uniform(M_,M_+L_),g.uniform(M_,M_+H_)),g.uniform(8,20),mix('#7fae62','#5c8a4e',.35),.55) for _ in range(9)]])
    def fl(c):
        for _ in range(3+k): x,y=g.uniform(14,146),g.uniform(O_+12,O_+H_-12); [c.circ((x+3.4*math.cos(a),y+3.4*math.sin(a)),2.5,('#fff6e4','#f6d36a','#f0c0d8')[k]) for a in np.linspace(0,5,5)]; c.circ((x,y),2,'#e0a03c')
    return dessus(r,[lambda c:brins(c,g,34,'#5c8a4e','#97c274'),fl])
def pave(k):
    g=R(30+k); a='#8f8bad'
    def d(c):
        for j,(y0,y1) in enumerate(((0,62),(62,124))):
            X=(0,L_/2,L_) if (j+k)%2 else (0,L_*.27,L_*.77,L_)
            for x0,x1 in zip(X,X[1:]): c.fill(rec(M_+x0+1.6,M_+y0+1.6,x1-x0-3.2,y1-y0-3.2),mix(a,'#ffffff',g.uniform(.04,.24)))
    return dessus(fond([lambda c:plein(c,'#5f5a7c'),d],om=.5),[lambda c:(c.fill(arr([(66,96),(84,90),(98,102),(92,122),(74,126),(60,112)],2),'#4a3448'),brins(c,g,7,'#6a9a56','#8fbf6a',112,128,(7,12))) if k==0 else brins(c,g,5+k*2,'#6a9a56','#8fbf6a',O_+58,O_+66,(6,11))])
def haie(k):
    g=R(40+k); r=fond([lambda c:plein(c,'#7a6248'),lambda c:[c.circ((g.uniform(M_,M_+L_),g.uniform(M_+30,M_+H_)),g.uniform(2,6),('#8d7458','#64503e')[i%2]) for i in range(26)]])
    def bu(c):
        for j in range(4):
            for i in range(13): x=7+i*12.2+g.uniform(-3,3); feu(c,x,O_+34-j*11,-90+g.uniform(-52,52),g.uniform(17,25),6.5,('#38634a','#446f50','#4f7d56','#5c8f62')[j],('#467654','#54855c','#629465','#7aac76')[j])
    def fl(c): [c.circ((g.uniform(12,148),g.uniform(O_-14,O_+28)),3.6,('#fff6e4','#d8485c','#f0c56b')[k]) for _ in range(7)]
    return dessus(r,[lambda c:brins(c,g,14,'#5f8f52','#80ac64',O_+44),bu,fl])
def bois(k):
    g=R(50+k); r=fond([lambda c:plein(c,'#5a4a54')])
    def fe(c):
        for i in range(52): feu(c,g.uniform(16,144),g.uniform(O_+12,O_+H_-12),g.uniform(0,360),g.uniform(13,21),5,('#a8623e','#7a4a4a','#b8824a','#8a5a3e','#6b5a4a')[i%5],('#c47a4e','#946058','#d0a062','#a5724e','#857058')[i%5])
    def pl_(c):
        for _ in range(3): x,y=g.uniform(20,140),g.uniform(O_+20,O_+H_-8); [feu(c,x,y,-90+d,g.uniform(18,26),4.5,'#4f7a52','#6f9f66') for d in(-58,-28,0,28,58)]
        if k==1: [(c.fill(rec(x-2.5,y-10,5,12),'#f0e2cc'),c.fill([(x+9*math.cos(a),y-9+8*math.sin(a)) for a in np.linspace(math.pi,2*math.pi,20)],'#c8483c'),c.circ((x-3,y-13),1.6,'#fff6e4'),c.circ((x+3,y-12),1.4,'#fff6e4')) for x,y in((122,138),(134,146))]
        if k==2: c.fill(arr(rec(14,O_+12,74,17),2),'#7a5a50'); c.circ((82,O_+20.5),8,'#c9a07c'); c.circ((82,O_+20.5),4,'#a87c5c')
    return dessus(r,[fe,pl_])
def clip(c,Rs,f):
    c.c.save()
    for x,y,w,h in Rs: c.c.rectangle(x,y,w,h)
    c.c.clip(); f(c); c.c.restore()
def muret(m):
    """Assise de terre, puis un mur de brique relevé de 34, qui file vers les murets voisins."""
    g=R(60+m); r=fond([lambda c:plein(c,'#8c8468'),lambda c:[c.circ((g.uniform(M_,M_+L_),g.uniform(M_,M_+H_)),g.uniform(3,9),('#9a9274','#7a7a58')[i%2]) for i in range(30)]])
    h=34; y0,y1=O_+44,O_+96; x0,x1=46,114; F=[(x0,y0,x1-x0,y1-y0)]
    if m&1: F.append((x0,O_-1,x1-x0,y0-O_+2))
    if m&4: F.append((x0,y1-1,x1-x0,O_+H_-y1+2))
    if m&2: F.append((x1-1,y0,L_-x1+2,y1-y0))
    if m&8: F.append((-1,y0,x0+2,y1-y0))
    b='#b8707c'; a='#e0b8a4'; G=[(x,y-h,w,k+h) for x,y,w,k in F]; T_=[(x,y-h,w,k) for x,y,w,k in F]
    def face(c): clip(c,G,lambda c:(c.fill(rec(0,0,L_,H_+O_),mix(b,'#3a1838',.35)),[c.fill(rec(-14+i*32+(16 if j%2 else 0),y1-10.5-j*11.3,29,9),mix(b,'#ffffff' if (i+j)%3 else '#3a1838',.08+.05*((i*3+j)%3))) for j in range(14) for i in range(7)]))
    def cap(c): clip(c,T_,lambda c:(c.fill(rec(0,0,L_,H_+O_),mix(a,'#7a3a4a',.38)),[c.fill(rec(x+1.2,y+1.2,w-2.4,k-2.4),mix(a,'#ffffff',.06+.12*((i*5)%3)/2)) for i,(x,y,w,k) in enumerate([(x,y0-h,w,y1-y0) for x,w in((-12,58),(46,68),(114,58))]+[(x0,yy,x1-x0,34) for yy in(y0-h-34,y0-h-68,y1-h,y1-h+34,y1-h+68)])]))
    return dessus(r,[lambda c:brins(c,g,16,'#6f8f52','#8fae68',O_+4,O_+H_-6,(7,14)),face,cap],.5)
def mare(m):
    g=R(80+m); r=fond([lambda c:plein(c,'#4a8bab'),lambda c:[c.fill(arr(rec(M_+x,M_+y,w,7),2),'#5d9fbd') for x,y,w in((18,30,54),(92,52,46),(30,84,60),(100,98,40))],lambda c:[c.line([(M_+x+t*w,M_+y-2.5*abs(math.sin(t*9))) for t in np.linspace(0,1,24)],'#bfe0ea',2.4,.8) for x,y,w in((34,46,40),(100,34,34),(80,76,46),(22,104,36))]],.12)
    def bord(c):
        S=[]
        for bit,cote in((1,'n'),(2,'e'),(4,'s'),(8,'o')):
            if m&bit: continue
            if cote in'ns': S+=[(x,O_+(9 if cote=='n' else H_-10)) for x in np.linspace(10,150,8)]
            else: S+=[(9 if cote=='o' else L_-9,y) for y in np.linspace(O_+10,O_+H_-12,6)]
        for i,(x,y) in enumerate(S): w,k=g.uniform(20,25),g.uniform(15,20); c.fill(arr(rec(min(max(x-w/2,1),L_-w-1),y-k/2,w,k),2),mix('#7a7596','#ffffff',(.10,.24,.34,.18)[i%4]))
    def nen(c):
        if m in(0,3,6,9,12,15,5): x,y=(112,O_+82) if m%2 else (50,O_+86); t=np.linspace(.5,5.8,30); c.fill(np.vstack([[(x,y)],np.stack([x+17*np.cos(t),y+10*np.sin(t)],1)]),'#5f9a5a'); c.circ((x+4,y-4),4.5,'#f6d8e4')
    return dessus(r,[nen,bord])
def falaise(m):
    """Sous une case sans voisine au sud. 1 : bord libre à l'ouest, 2 : à l'est."""
    h=96; x=np.linspace(0,L_,60)
    def bas(y,a,ph):
        z=y+a*np.sin(2*math.pi*x/L_+ph)+a*.6*np.sin(6*math.pi*x/L_+ph*2)
        if m&1: z=z-np.maximum(0,1-x/64)**1.6*y*.9
        if m&2: z=z-np.maximum(0,1-(L_-x)/64)**1.6*y*.9
        return np.vstack([[(0,-20)],np.stack([x,np.maximum(z,3)],1),[(L_,-20)]])
    def mk(P,col): return lambda c:c.fill([(M_+a,20+b) for a,b in np.vstack([P[:1]-[M_ if not m&1 else 0,0],P[1:2]-[M_ if not m&1 else 0,0],P[1:-1],P[-2:-1]+[M_ if not m&2 else 0,0],P[-1:]+[M_ if not m&2 else 0,0]])],col)
    g=R(90+m)
    def cail(c): [c.fill(arr(rec(M_+g.uniform(34,118),20+g.uniform(8,30),g.uniform(9,17),g.uniform(7,11)),2),('#a58a86','#8a6a70')[i%2]) for i in range(5)]
    return compo(L_+2*M_,h+40,[mk(bas(80,9,.4),'#4a3354'),mk(bas(56,7,2.2),'#6b4a5a'),mk(bas(32,5,4.0),'#8a6256'),cail],None,.4,5,5)[20:20+h,M_:M_+L_]
def vide(n,amb,lune,r):
    w,h=720,1200; sky,ring,plan,cad,cadf,et=AMB[amb]; yy=np.linspace(0,1,h); f=np.stack([np.interp(yy,np.linspace(0,1,5),[h2b(c)[k] for c in sky]) for k in range(3)],1)[:,None,:].repeat(w,1).astype(np.float32); nu=amb=='nuit'
    def et_(c):
        g=R(4)
        for i in range(44 if amb in('nuit','crepuscule') else 0): x,y=g.uniform(10,710),g.uniform(20,1000); s=g.uniform(3,7); c.fill([(x+(s if j%2==0 else s*.4)*math.sin(math.pi*j/4),y-(s if j%2==0 else s*.4)*math.cos(math.pi*j/4)) for j in range(8)],et)
    cal=[lambda c,q=q,col=col:c.circ(lune,r*q,col) for q,col in zip((2.6,2.0,1.48,1),ring)]+[et_,lambda c:nuages(c,((90,330,.8),(640,250,.7),(560,620,.9),(110,760,1)),mix(sky[1],'#ffffff',.14 if nu else .5)),lambda c:nuages(c,((680,880,1.1),(40,1010,1.2),(330,1080,1.3),(620,1150,1.5),(120,1180,1.5)),mix(sky[3],'#ffffff',.14 if nu else .5))]
    garde('vide-'+n,compo(w,h,cal,f),70)
if __name__=='__main__':
    for n,f in(('pelouse',pre),('trottoir',pave),('haie',haie),('sous-bois',bois)): garde('sol-'+n,np.hstack([f(k) for k in range(3)]),80)
    for n,f in(('mur',muret),('eau',mare)): garde('sol-'+n,np.vstack([np.hstack([f(j*4+i) for i in range(4)]) for j in range(4)]),80)
    garde('falaise',np.hstack([falaise(m) for m in range(4)]),80)
    for n,a,l,r in(('aube','aube',(200,190),84),('jour','ete',(540,170),84),('soir','crepuscule',(230,210),84),('nuit','nuit',(530,180),70)): vide(n,a,l,r)
