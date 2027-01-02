"""Les images des mini-jeux dans la liste : une petite scène par jeu, en hauteur, dessinée pour son cadre étroit.
La liste coupe en haut ou en bas selon la longueur du texte : garder le sujet entre y=170 et y=910.
Lancer : python3 atelier/affiches.py [ids]   écrit img/jardin/jeu-<id>.webp"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from jardin import *
from PIL import ImageFont,ImageDraw,ImageFilter
W_,H_=720,1080; TAU=2*math.pi
def el(x,y,a,b,t0=0,t1=TAU,n=60): return [(x+a*math.cos(t),y+b*math.sin(t)) for t in np.linspace(t0,t1,n)]
def rond(x,y,w,h,r):
    P=[]
    for cx,cy,t in((x+w-r,y+r,-.5),(x+w-r,y+h-r,0),(x+r,y+h-r,.5),(x+r,y+r,1)): P+=el(cx,cy,r,r,t*math.pi,(t+.5)*math.pi,12)
    return P
def tourne(P,a,c): a=math.radians(a); co,si=math.cos(a),math.sin(a); return [(c[0]+(x-c[0])*co-(y-c[1])*si,c[1]+(x-c[0])*si+(y-c[1])*co) for x,y in P]
def ciel_(haut,bas): y=np.linspace(0,1,H_)[:,None,None]; return (np.array(h2b(haut))*(1-y)+np.array(h2b(bas))*y).repeat(W_,1).astype(np.float32)
def lune(x,y,r,cols): return [lambda c,k=k,col=col:c.circ((x,y),r*(1-.22*k),col) for k,col in enumerate(cols)]
def etoiles(L,col='#fff0d8'):
    def f(c):
        for x,y,s in L: c.fill([(x+(s if j%2==0 else s*.34)*math.sin(math.pi*j/4),y-(s if j%2==0 else s*.34)*math.cos(math.pi*j/4)) for j in range(8)],col)
    return f
def colline(y,amp,ph,col,per=150):
    def f(c): x=np.linspace(-20,W_+20,120); c.fill(np.vstack([np.stack([x,y+amp*np.sin(x/per+ph)+amp*.4*np.sin(x/per*2.3+ph)],1),[(W_+20,H_+20),(-20,H_+20)]]),col)
    return f
# --- fleurs vues de face : chacune rend ses calques, du fond vers le coeur ---
def paquerette(x,y,r,a=0):
    def rang(d,l,ca,cb): return lambda c:[feu(c,x,y,a+d+i*360/13,l,r*.155,ca,cb,'spatule') for i in range(13)]
    return [rang(14,r*.97,'#e3d3dd','#efe2e6'),rang(0,r,'#fffaf0','#f0e5e4'),lambda c:(c.circ((x,y),r*.33,'#e5a02e'),c.circ((x-r*.03,y-r*.04),r*.25,'#f7c546'),[c.circ((x+r*.17*math.cos(k*2.4),y+r*.17*math.sin(k*2.4)),r*.026,'#d98f22') for k in range(8)])]
def coquelicot(x,y,r,a=0):
    def lobes(d,ca,cb):
        def f(c):
            for s in(0,180): t=math.radians(a+d+s); P=arr([(0,-.16*r),(.5*r,-.72*r),(.98*r,-.55*r),(1.0*r,0),(.98*r,.55*r),(.5*r,.72*r),(0,.16*r)],2); Q=[(x+u*math.cos(t)-v*math.sin(t),y+u*math.sin(t)+v*math.cos(t)) for u,v in P]; c.fill(Q,ca); Q=[(x+(u*.86)*math.cos(t)-v*.80*math.sin(t),y+u*.86*math.sin(t)+v*.80*math.cos(t)) for u,v in P]; c.fill(Q,cb)
        return f
    return [lobes(90,'#b52c2c','#cb3a34'),lobes(0,'#d8432f','#ec5f44'),lambda c:([c.circ((x+r*.36*math.cos(t),y+r*.36*math.sin(t)),r*.045,'#2c1a38') for t in np.linspace(0,TAU,15)[:-1]],c.circ((x,y),r*.22,'#33203f')),lambda c:(c.circ((x,y),r*.15,'#7fa868'),[c.line([(x,y),(x+r*.13*math.cos(t),y+r*.13*math.sin(t))],'#3f6a48',r*.03) for t in np.linspace(0,TAU,8)[:-1]])]
def mauve(x,y,r,a=0,ca='#b565b0',cb='#cf8ac6',vn='#7f3a86'):
    def f(c):
        for i in range(5):
            t=math.radians(a-90+i*72); rt=lambda P:[(x+u*math.cos(t)-v*math.sin(t),y+u*math.sin(t)+v*math.cos(t)) for u,v in P]
            P=arr([(0,-.05*r),(.55*r,-.40*r),(.95*r,-.40*r),(.86*r,0),(.95*r,.40*r),(.55*r,.40*r),(0,.05*r)],2); c.fill(rt(P),ca); c.fill(rt([p for p in P if p[1]<=0]+[(.86*r,0),(0,0)]),cb)
            for v in(-.2,0,.2): c.line(rt([(.15*r,v*.3*r),(.66*r,v*r)]),vn,r*.022,.8)
    return [f,lambda c:(c.circ((x,y),r*.17,'#fff0d8'),c.circ((x,y),r*.10,'#f0c56b'))]
def pissenlit(x,y,r,a=0): return [lambda c,d=d,l=l,ca=ca,cb=cb:[feu(c,x,y,a+d+i*360/n,r*l,r*.10,ca,cb,'spatule') for i in range(n)] for n,d,l,ca,cb in((20,0,1,'#e09a1e','#efb02c'),(16,9,.76,'#f0b52e','#fbcb46'),(11,4,.48,'#fbcf50','#ffe07a'))]+[lambda c:c.circ((x,y),r*.13,'#e8a526')]
def feuilles(x,y,L,ca='#3f8a62',cb='#68ad7c',k='ovale',e=.30): return lambda c:[(feu(c,x,y,a,l,l*e,ca,cb,k),c.line([(x+l*.05*math.cos(math.radians(a)),y+l*.05*math.sin(math.radians(a))),(x+l*.86*math.cos(math.radians(a)),y+l*.86*math.sin(math.radians(a)))],'#cfe6c0',max(2,l*.016),.7)) for a,l in L]
def tige_(x0,y0,x1,y1,b=0,w=13,col='#4f8f5c'): return lambda c:c.fill(taper(bez(np.array([x0,y0]),np.array([(x0+x1)/2+b,(y0+y1)/2]),np.array([x1,y1]),np.linspace(0,1,24)),w,w*.7),col)
def im_(cal,fd=None,w=W_,h=H_,**k): a=compo(w,h,cal,fd,**k); return Image.fromarray(a[...,[2,1,0,3]])
def police(t):
    import io; from fontTools.ttLib import TTFont; b=io.BytesIO(); f=TTFont([os.path.join('polices',x) for x in os.listdir('polices') if 'acondo' in x][0]); f.flavor=None; f.save(b); b.seek(0); return ImageFont.truetype(b,t)
def pose(im,o,x,y,flou=12,dy=12):
    """Pose un morceau transparent avec son ombre."""
    g=Image.new('RGBA',im.size); g.paste(o,(int(x),int(y))); s=Image.new('RGBA',im.size,(36,16,46,0)); m=Image.new('L',im.size); m.paste(g.split()[3],(4,dy)); s.putalpha(m.filter(ImageFilter.GaussianBlur(flou)).point(lambda v:int(v*.5))); im.alpha_composite(s); im.alpha_composite(g)
def ecris(n,im): im=im.convert('RGB').resize((480,720),Image.LANCZOS); im.save(D+f'jeu-{n}.webp',quality=82,method=6)
# --- les sept scènes ---
def carre():
    L=lune(360,520,470,('#2f7a78','#3f8f88','#58a596')); L+=[etoiles(((90,120,22),(620,90,16),(655,985,22),(70,960,15)))]
    im=im_(L,ciel_('#174d55','#2a6f6c')); t,p=196,212; q=Image.new('RGBA',(700,700))
    fl={(0,0):mauve,(2,0):paquerette,(1,2):coquelicot}
    for j in range(3):
        for i in range(3):
            x,y=34+i*p,34+j*p; cx,cy=x+t/2,y+t/2; f=fl.get((i,j)); mil=(i,j)==(1,1)
            bas,haut=('#d8bd96','#fbe9d0') if mil or f else ('#244f4a','#38766a'); cal=[lambda c:c.fill(rond(x,y+10,t,t,26),bas),lambda c:c.fill(rond(x,y,t,t,26),haut)]
            if f: cal+=[lambda c:c.line(rond(x+9,y+9,t-18,t-18,19),'#f0c56b',7,1,True),feuilles(cx,cy,((35,88),(145,88),(-90,88)))]+f(cx,cy,68,12*i)
            elif not mil: cal+=[feuilles(cx,cy+34,((-90,92),(-140,70),(-40,70)),'#2a5f58','#4d8f7c')]
            pose(q,im_(cal,None,700,700,om=.3,dy=5,fl=6),0,0,1,0)
    d=ImageDraw.Draw(q); d.text((34+p+t/2,34+p+t/2-4),'3',font=police(170),fill='#6b3f8f',anchor='mm')
    q=q.rotate(7,expand=True,resample=Image.BICUBIC).resize((700,700),Image.LANCZOS); pose(im,q,10,190,16,16); ecris('carre',im)
def verriere():
    vi,ve='#bfe3da','#8cc4bd'; cx=360
    arc=lambda m,y0=0:[(70+m,1100)]+el(cx,470,290-m,300-m,math.pi,TAU,50)+[(650-m,1100)]
    L=[etoiles(((70,130,18),(640,150,24),(120,250,12),(600,60,13)))]+lune(360,420,420,('#37708a','#4d8a9c'))+[colline(960,16,1,'#2c6a63'),
      lambda c:c.fill(arc(0),'#f0c56b'),lambda c:c.fill(arc(22),ve),lambda c:c.fill(arc(40),vi),
      lambda c:([c.line([(x,1100),(x,y)],'#f6dfa6',9) for x,y in((215,250),(360,205),(505,250))],c.line(el(cx,470,250,80,math.pi,TAU),'#f6dfa6',9),c.line([(90,470),(630,470)],'#f0c56b',12)),
      lambda c:[feu(c,x,1090,a,l,l*.17,ca,cb) for x,a,l,ca,cb in((130,-70,260,'#3f8a62','#68ad7c'),(190,-104,210,'#2f7a5c','#549a70'),(590,-110,260,'#3f8a62','#68ad7c'),(530,-76,210,'#2f7a5c','#549a70'),(360,-90,170,'#3f8a62','#68ad7c'))]]
    im=im_(L,ciel_('#1f4a6a','#2f6f7e'))
    def bulle(x,y,r,f,a=0):
        o=im_([lambda c:c.circ((r+20,r+20),r,'#eef9f4'),lambda c:c.circ((r+20,r+20),r*.90,'#cfeae4')]+[feuilles(r+20,r+20,((30,r*.8),(150,r*.8),(-90,r*.8)))]+f(r+20,r+20,r*.62,a)+[lambda c:(c.line(el(r+20,r+20,r*.80,r*.80,math.pi*1.08,math.pi*1.42,20),'#ffffff',r*.10,.95),c.circ((r+20+r*.50,r+20+r*.62),r*.06,'#ffffff',.9))],None,2*r+40,2*r+40,om=.26,dy=4,fl=5); pose(im,o,x-r-20,y-r-20,12,14)
    bulle(205,430,118,mauve); bulle(490,380,132,mauve,20); bulle(350,660,150,mauve,-14); bulle(590,690,62,paquerette); bulle(118,690,54,coquelicot); ecris('verriere',im)
def averse():
    L=lune(360,560,440,('#7f95cf','#9aaede','#b6c6ea'))+[colline(930,14,.6,'#4c6aa0'),colline(990,12,2,'#3b5488')]
    def goutte(c):
        for x,y,s in((70,470,1),(640,440,1.1),(110,720,.9),(655,690,.9),(330,420,.8),(250,640,.7),(520,600,.8),(440,770,.7)): r=13*s; c.fill([(x,y-34*s)]+el(x,y,r,r,-.5,math.pi+.5,24),'#eaf3ff')
    def nue(L_,col,y0): return lambda c:([c.circ(p[:2],p[2],col) for p in L_],c.fill(rec(-10,-10,740,y0),col))
    L+=[goutte]+[f for g,x,y,r,a in((coquelicot,205,500,82,20),(paquerette,520,455,78,8),(mauve,380,610,74,-14)) for f in g(x,y,r,a)]
    L+=[lambda c:[feu(c,x,y,a,86,22,'#3f8a62','#7abf86') for x,y,a in((90,600,60),(590,560,130),(470,700,40))],
        nue([(60,230,110),(230,265,120),(420,240,126),(610,262,120),(720,220,90)],'#7d78b4',230),nue([(-10,180,100),(130,212,104),(310,190,118),(500,214,110),(680,180,110)],'#b3a8d6',180),nue([(40,130,94),(210,146,100),(390,128,108),(570,148,98),(720,120,90)],'#efe6f6',120)]
    im=im_(L,ciel_('#4d5f9e','#a9bbe6')); k=Image.open(D+'panier.webp').convert('RGBA').resize((468,312),Image.LANCZOS)
    b=im_([feuilles(360,800,((-150,170),(-30,170),(-120,170),(-60,170)))]+pissenlit(265,770,64)+paquerette(455,772,66,9)+mauve(362,742,66,10),None); 
    # l'anse passe derrière les fleurs, le corps devant
    pose(im,k,126,672); pose(im,b,0,0,8,8); corps=k.crop((0,112,468,312)); pose(im,corps,126,784,6,4); ecris('averse',im)
def echoppe():
    L=lune(360,470,430,('#6a4a9a','#8260b0','#a07cc4'))+[etoiles(((90,420,16),(640,380,20),(560,300,12))),
      lambda c:[c.fill(rec(x,170,26,900),'#8a5a3e') for x in(58,636)]]
    def pot(x,col,fl,ca,h=0):
        y=748; return [tige_(x,y-70,x,y-240-h,8,13),feuilles(x,y-95,((-150,98),(-30,98),(-118,76),(-62,76)))]+fl(x,y-245-h,74,ca)+[lambda c:c.fill([(x-72,y-96),(x+72,y-96),(x+54,y+8),(x-54,y+8)],col),lambda c:c.fill(rond(x-82,y-114,164,34,12),mix(col,'#ffffff',.22))]
    for a in((172,'#c9713f',paquerette,5),(548,'#3f7f86',mauve,8),(360,'#a33a63',coquelicot,16,58)): L+=pot(*a)
    L+=[lambda c:c.fill(rec(24,800,672,300),'#a86c38'),lambda c:[c.fill(rec(34+k*166,812,154,290),('#c98d4e','#bd8044')[k%2]) for k in range(4)],lambda c:c.fill(rond(-6,744,732,62,16),'#e3b47a'),
        lambda c:c.circ((360,912),74,'#b9842f'),lambda c:c.circ((360,908),66,'#f0c56b'),lambda c:feuilles(360,950,((-90,82),(-142,56),(-38,56)),'#a8742a','#c08a35')(c)]
    n=6; w=W_/n
    def toile(c):
        for k in range(n): col=('#a33a63','#fff0d8')[k%2]; c.fill([(k*w,60),((k+1)*w,60),((k+1)*w,262)]+el(k*w+w/2,262,w/2,54,0,math.pi,24)+[(k*w,262)],col)
    L+=[toile,lambda c:c.fill(rec(-10,-10,740,86),'#7a2549'),lambda c:c.fill(rec(-10,66,740,18),'#f0c56b')]
    ecris('echoppe',im_(L,ciel_('#3a2760','#6a4a94')))
def jumelles():
    L=lune(360,500,450,('#a05a7c','#b87290','#cf90a4'))+[etoiles(((80,170,20),(640,200,15),(360,140,13),(90,930,15),(640,920,20)))]
    L+=[feuilles(360,560,((-160,330),(-20,330),(-128,300),(-52,300),(165,320),(15,320)),'#2f6a5c','#4d927a',e=.20)]
    L+=[lambda c:[c.fill([(x-96,470),(x+96,470),(x+(150 if x>360 else 118),760),(x-(118 if x>360 else 150),760)],'#2b1c46') for x in(200,520)],
        lambda c:[(c.fill(rond(x-92,330,184,150,34),'#4a3470'),c.fill(rond(x-70,290,140,54,18),'#2b1c46')) for x in(218,502)],
        lambda c:(c.fill(rond(292,420,136,210,40),'#3c2960'),c.circ((360,452),44,'#f0c56b'),c.circ((360,452),25,'#b9842f')),
        lambda c:[c.line([(x-84,402),(x+84,402)],'#f0c56b',12) for x in(218,502)]]
    for x in(190,530):
        L+=[lambda c,x=x:c.circ((x,690),172,'#33234f'),lambda c,x=x:c.circ((x,690),156,'#f0c56b'),lambda c,x=x:c.circ((x,690),138,'#9fd0cf'),lambda c,x=x:c.circ((x,690),124,'#c9e8e0'),feuilles(x,690,((35,112),(145,112),(-90,112)))]
        L+=coquelicot(x,690,86,18)+[lambda c,x=x:c.line(el(x,690,118,118,math.pi*1.10,math.pi*1.38,20),'#ffffff',13,.95)]
    ecris('jumelles',im_(L,ciel_('#6a2f56','#a85f7c')))
def cloche_():
    L=lune(360,520,460,('#8f4257','#ad5c5c','#c97c62','#e0a070'))+[lambda c:[c.line(el(360,560,r,r,a,a+.62,24),'#ffe2a0',11,.95) for r in(318,352) for a in(-.34,math.pi-.28)]]
    L+=[etoiles(((96,190,18),(620,170,22),(80,900,16),(650,890,18)),'#ffe2a0')]
    im=im_(L,ciel_('#5a2444','#a85848')); cl=Image.fromarray(clocheJ()[...,[2,1,0,3]]).resize((546,520),Image.LANCZOS).rotate(-9,expand=True,resample=Image.BICUBIC); pose(im,cl,360-cl.width//2,330,14,16)
    g=[feuilles(360,300,((-178,250),(-2,250),(158,220),(22,220),(-150,190),(-30,190)),'#2f6a5c','#5fa07c',e=.24)]
    for x,a in((228,0),(492,20)): g+=paquerette(x,312,92,a)
    g+=[lambda c:(c.fill(arr([(360,318),(270,262),(262,372)],2),'#a33a63'),c.fill(arr([(360,318),(450,262),(458,372)],2),'#a33a63')),lambda c:c.circ((360,318),30,'#c95a80')]
    pose(im,im_(g,None),0,0,10,10); ecris('cloche',im)
def faussaire():
    L=lune(360,420,430,('#3f5590','#566fae','#7088c4'))+[etoiles(((80,190,18),(640,230,22),(110,400,12),(620,440,13)))]
    im=im_(L,ciel_('#22305e','#4f66a4')); f=Image.open(D+'faussaire.webp').convert('RGBA'); pe='#e8bfa0'
    # sans la plume
    f.paste((0,0,0,0),(184,92,240,240)); f=f.resize((600,600),Image.LANCZOS); pose(im,f,60,130,14,10)
    c0=(360,770); P=lambda x,y,w,h,r=10:tourne(rond(x,y,w,h,r),-4,c0); R_=lambda Q:tourne(Q,-4,c0)
    S=[lambda c:c.fill(P(66,538,588,620),'#d9bf94'),lambda c:c.fill(P(76,530,568,620),'#fbe9d0'),lambda c:c.line(P(98,552,524,600),'#d9c09a',5,1,True),
       lambda c:[c.fill(R_(rond(x,500,58,82,26)),pe) for x in(120,184,478,542)],lambda c:[c.fill(R_(rond(x+13,508,32,30,13)),'#f6dcc8') for x in(120,184,478,542)],
       tige_(262,905,262,706,-18,13),feuilles(258,850,((-160,110),(-22,110),(165,84),(15,84)))]+mauve(262,690,84,8)
    S+=[lambda c:c.fill(R_(rec(214,808,96,22)),'#f0c56b',.9),lambda c:[c.fill(R_(rond(404,y,w,15,7)),'#b9a0c4') for y,w in((640,178),(682,140),(724,166))],
        lambda c:c.fill(R_([(512+(92 if k%2 else 78)*math.cos(k*math.pi/14),834+(92 if k%2 else 78)*math.sin(k*math.pi/14)) for k in range(28)]),'#a31f45'),lambda c:c.circ(R_([(512,834)])[0],62,'#c93a5e'),
        lambda c:[c.line(R_([(512-s*28,806),(512+s*28,862)]),'#fff0d8',15) for s in(-1,1)]]
    pose(im,im_(S,None),0,0,14,10); ecris('faussaire',im)
J={'carre':carre,'verriere':verriere,'averse':averse,'echoppe':echoppe,'jumelles':jumelles,'cloche':cloche_,'faussaire':faussaire}
if __name__=='__main__':
    for k in sys.argv[1:] or J: J[k]()
