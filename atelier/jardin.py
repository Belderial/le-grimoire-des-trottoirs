"""Images de Petit Jardin et des mini-jeux : ciels, buttes, tuiles, clients, panier, nuage, auvent, affiches. Lancer : python3 atelier/jardin.py [noms]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cairotools import *; from plante import *; from theatre import AMB,mix,h2b,half,chaikin
from PIL import Image
D='img/jardin/'; os.makedirs(D,exist_ok=True); R=np.random.default_rng
def gr(w,h): return noise(w,h,3.2,5,2)-.5,noise(w,h,70,6,3)-.5
def compo(w,h,cal,fond=None,om=.40,dy=8,fl=9):
    """Empile des calques de papier. fond None : image transparente."""
    g1,g2=gr(w,h); im=np.zeros((h,w,4),np.float32) if fond is None else np.dstack([np.clip(fond*(1+.07*g1[...,None]+.08*g2[...,None]),0,255),np.full((h,w),255,np.float32)]).astype(np.float32)
    for f in cal:
        c=C(w,h); f(c); p=c.np(); a=p[...,3].astype(np.float32)/255; o=np.roll(np.roll(p[...,3],dy,0),dy//3,1); o[:max(dy,0)]=0; sh=blur(o,fl).astype(np.float32)/255*om
        s4=np.dstack([sh*30,sh*16,sh*34,sh*255]); im=s4+im*(1-sh[...,None]) if fond is None else np.dstack([im[...,:3]*(1-sh[...,None])+np.array((44,22,48),np.float32)*sh[...,None],im[...,3]])
        q=p.astype(np.float32); hi=np.clip(a-np.roll(np.roll(a,3,0),2,1),0,1); lo=np.clip(a-np.roll(np.roll(a,-3,0),-2,1),0,1)
        q[...,:3]=np.clip(q[...,:3]*(1+.10*g1[...,None]+.10*g2[...,None])+hi[...,None]*42-lo[...,None]*24*a[...,None],0,255); q[...,:3]=np.minimum(q[...,:3],p[...,3:]); im=q+im*(1-a[...,None])
    a=im[...,3:]; im=im.copy(); im[...,:3]=np.where(a>0,im[...,:3]*255/np.maximum(a,1),0); return np.clip(im,0,255).astype(np.uint8)
def garde(n,im,q=78): im=im[...,[2,1,0,3]]; Image.fromarray(im if im[...,3].min()<255 else im[...,:3]).save(D+n+'.webp',quality=q,alpha_quality=80,method=6)
rec=lambda x,y,w,h:[(x,y),(x+w,y),(x+w,y+h),(x,y+h)]
def feu(c,x,y,a,L,l,ca,cb,kind='ovale'):
    P=half(kind,L,l); a=math.radians(a); co,si=math.cos(a),math.sin(a); t=lambda Q:[(x+u*co-v*si,y+u*si+v*co) for u,v in Q]; c.fill(t(np.vstack([P,[(P[0,0],0)]])),ca); c.fill(t(np.vstack([P*[1,-1],[(P[0,0],0)]])),cb)
# --- ciels : 1080 x 720 ---
def nuages(c,L,col):
    for x,y,k in L:
        for dx,dy,r in ((-62,0,34),(-24,-20,44),(26,-14,40),(64,2,30)): c.circ((x+dx*k,y+dy*k),r*k,col)
        c.fill(rec(x-92*k,y-2*k,186*k,34*k),col)
def ciel(n,amb,lune=(780,220),r=92):
    w,h=1080,720; sky,ring,plan,cad,cadf,et=AMB[amb]; yy=np.linspace(0,1,h); f=np.stack([np.interp(yy,np.linspace(0,1,5),[h2b(c)[k] for c in sky]) for k in range(3)],1)[:,None,:].repeat(w,1).astype(np.float32)
    cal=[lambda c,q=q,col=col:c.circ(lune,r*q,col) for q,col in zip((2.6,2.0,1.48,1),ring)]
    def et_(c):
        g=R(4)
        for i in range(26 if amb in('nuit','crepuscule') else 0): x,y=g.uniform(20,1060),g.uniform(20,330); s=g.uniform(4,9); c.fill([(x+(s if j%2==0 else s*.4)*math.sin(math.pi*j/4),y-(s if j%2==0 else s*.4)*math.cos(math.pi*j/4)) for j in range(8)],et)
    def loin(c):
        y=560; x=330
        for k in range(5):
            l=92-k*15; b=y-50*(k+1); c.fill(rec(x-l/2,b,l,54),plan[0])
            for j in range(3): c.circ((x-l/2+l*(j+.5)/3,b+22),l*.085,plan[1]); c.fill(rec(x-l/2+l*(j+.5)/3-l*.085,b+22,l*.17,22),plan[1])
        c.fill([(x-18,y-248),(x+18,y-248),(x,y-360)],plan[0])
        for x,l,t in ((0,130,70),(150,120,110),(430,140,80),(600,150,120),(770,130,74),(930,170,110)): c.fill(rec(x,y-t,l,260),plan[0]); c.fill([(x-10,y-t),(x+l+10,y-t),(x+l/2,y-t-32)],plan[0])
    def toits(c):
        for x,l,y in ((-20,130,560),(105,120,600),(225,150,570),(380,120,610),(505,160,580),(670,120,606),(790,150,566),(945,160,596)): c.fill(rec(x,y,l,200),plan[1]); c.fill([(x-10,y+3),(x+l+10,y+3),(x+l-12,y-26),(x+12,y-26)],cadf)
    def haie(c):
        x=np.linspace(-20,1100,240); c.fill(np.vstack([np.stack([x,664-16*np.abs(np.sin(x/46))-10*np.sin(x/170)],1),[(1100,740),(-20,740)]]),plan[2])
    cal+=[et_,lambda c:nuages(c,((170,150,1.0),(560,90,.7)),mix(sky[1],'#ffffff',.55 if amb!='nuit' else .14)),lambda c:nuages(c,((960,330,.95),(60,330,.8)),mix(sky[2],'#ffffff',.6 if amb!='nuit' else .16)),loin,toits,haie]; garde('ciel-'+n,compo(w,h,cal,f),74)
# --- buttes : 1080 x 400, papier ondule ---
def butte(n,col,ph):
    def f(c): x=np.linspace(-20,1100,200); c.fill(np.vstack([np.stack([x,46+15*np.sin(x/190+ph)+8*np.sin(x/83+ph*2)],1),[(1100,420),(-20,420)]]),col)
    def h(c):
        g=R(int(ph*10)+1)
        for i in range(90): x=g.uniform(0,1080); y=46+15*math.sin(x/190+ph)+8*math.sin(x/83+ph*2)+8; b=g.uniform(-9,9); c.fill(taper(bez(np.array([x,y]),np.array([x+b*.2,y-14]),np.array([x+b,y-g.uniform(18,32)]),np.linspace(0,1,8)),7,.6),mix(col,'#ffffff',.10))
    garde('butte-'+n,compo(1080,400,[h,f],None,.34,-7,8),72)
# --- tuiles : 264 x 176, une jardiniere vue d'un peu haut ---
HA=[(30,22),(234,22),(258,106),(6,106)]; FA=rec(6,106,252,52)
dans=lambda u,v:(30-24*v+(204+48*v)*u,22+84*v)
def tuile(n):
    g=R(7); L=[]
    if n=='trottoir':
        a,b='#8a86a8','#6a6488'; L=[lambda c:(c.fill(FA,b),c.fill(HA,a)),lambda c:([c.fill([dans(u0,v0),dans(u1,v0),dans(u1,v1),dans(u0,v1)],mix(a,'#ffffff',t)) for u0,v0,u1,v1,t in ((.02,.04,.30,.46,.18),(.33,.04,.67,.46,.06),(.70,.04,.98,.46,.22),(.02,.54,.46,.97,.10),(.54,.54,.98,.97,.16))],[c.fill(rec(12+k*82,112,76,40),mix(b,'#ffffff',.10+.05*(k%2))) for k in range(3)])]
        L.append(lambda c:c.fill([dans(.47,.30),dans(.55,.42),dans(.62,.60),dans(.57,.80),dans(.46,.86),dans(.38,.66),dans(.42,.46)],'#4a3448'))
    elif n=='pelouse':
        a,b='#7fae62','#5c8a4e'; L=[lambda c:(c.fill(FA,'#8a6a52'),c.fill(HA,a)),lambda c:(c.fill(np.vstack([[(6,100)],np.stack([np.linspace(6,258,60),118+7*np.abs(np.sin(np.linspace(0,22,60)))],1),[(258,100)]]),b),[c.circ((g.uniform(20,244),g.uniform(130,152)),g.uniform(2,4),'#a98a70') for _ in range(9)])]
        def br(c):
            for i in range(60): u,v=g.uniform(0,1),g.choice([.02,.5,.98],p=[.45,.15,.4]); x,y=dans(u,v); bb=g.uniform(-6,6); c.fill(taper(bez(np.array([x,y+3]),np.array([x+bb*.2,y-8]),np.array([x+bb,y-g.uniform(10,20)]),np.linspace(0,1,8)),5,.5),mix(b if i%2 else a,'#ffffff',.12*(i%3)))
        L.append(br)
    elif n=='mur':
        a,b='#e0b8a4','#b8707c'; L=[lambda c:(c.fill(FA,b),c.fill(HA,a)),lambda c:([c.fill(rec(x,y,40,14),mix(b,'#ffffff' if (i+j)%3 else '#3a1838',.10+.04*((i*3+j)%3))) for j,y in enumerate((111,127,143)) for i in range(7) for x in [max(8,-14+i*43+(21 if j%2 else 0))] if x+40<258],[c.fill([dans(u,.05),dans(u+.23,.05),dans(u+.23,.95),dans(u,.95)],mix(a,'#ffffff',.18*(k%2)+.05)) for k,u in enumerate((.01,.26,.51,.76))]),lambda c:c.fill([dans(.30,.52),dans(.44,.42),dans(.60,.48),dans(.72,.56),dans(.60,.66),dans(.42,.64)],'#6a4450')]
    elif n=='haie':
        a='#4f7a58'; L=[lambda c:(c.fill(FA,'#6a4a44'),c.fill(HA,'#7a5a4a'))]
        def bu(c):
            for i in range(46): u=g.uniform(-.02,1.02); x,y=dans(u,-.04 if i<30 else .1); feu(c,x,y+4,-90+g.uniform(-60,60),g.uniform(16,27),6,('#3f6a50','#5c8f62')[i%2],('#56845a','#78a874')[i%2])
            for i in range(16): x=(20 if i%2 else 246)+g.uniform(-4,4); feu(c,x,g.uniform(50,110),-90+(-30 if i%2 else 30)+g.uniform(-40,40),20,5.5,'#4a7656','#69996a')
        L+=[bu,lambda c:[c.circ((g.uniform(16,248),g.uniform(118,150)),g.uniform(2,5),'#8d6a5c') for _ in range(12)]]
    elif n=='sous-bois':
        L=[lambda c:(c.fill(FA,'#4a3a4c'),c.fill(HA,'#5e4a54'))]
        def fe(c):
            for i in range(34): x,y=dans(g.uniform(.02,.98),g.uniform(.04,.96)); feu(c,x,y,g.uniform(0,360),g.uniform(17,26),6,('#a8623e','#7a4a4a','#c08a4a','#8a5a3e')[i%4],('#c47a4e','#946058','#d8a862','#a5724e')[i%4])
        L+=[fe,lambda c:(c.fill(np.vstack([[(6,104)],np.stack([np.linspace(6,258,60),120+9*np.abs(np.sin(np.linspace(1,15,60)))],1),[(258,104)]]),'#6f8f5a'),[feu(c,g.uniform(16,248),g.uniform(134,150),g.uniform(-30,30),16,4,'#8a5a3e','#a5724e') for _ in range(5)])]
    else:
        a='#4a86a8'; L=[lambda c:(c.fill(FA,'#7a7596'),c.fill(HA,'#8d88aa')),lambda c:c.fill([dans(.05,.10),dans(.95,.10),dans(.97,.90),dans(.03,.90)],a),
        lambda c:[c.line([(dans(u0,v)[0]+t*(dans(u1,v)[0]-dans(u0,v)[0]),dans(.5,v)[1]-3*abs(math.sin(t*9))) for t in np.linspace(0,1,30)],'#bfe0ea',2.6,.8) for u0,u1,v in ((.12,.42,.26),(.56,.90,.36),(.10,.36,.62),(.60,.92,.70),(.34,.58,.84))],
        lambda c:[c.fill(chaikin(rec(x,y,l,h),2),mix('#7a7596','#ffffff',t)) for x,y,l,h,t in ((8,108,56,26,.16),(66,110,50,24,.28),(118,108,62,26,.12),(182,110,74,24,.24),(12,134,70,24,.26),(84,134,58,24,.10),(144,134,52,24,.22),(198,134,58,24,.14))]]
    garde('tuile-'+n,compo(264,176,L,None,.42,5,5),82)
# --- clients : six marionnettes de papier, 240 x 240 chacune ---
def client(i):
    cx=120; pe=('#f2c9a8','#c98d66','#f0bfa0','#8a5a44','#f6d6ba','#d9a27c')[i]; ha=('#7a4fb5','#1f5f63','#d86a7c','#e0a03c','#3f78b4','#6a7f4a')[i]; ch=('#d8d2dc','#4a3038','#b85a34','#2a2035','#e8c060','#7a4a34')[i]
    def dos(c):
        if i==0: c.circ((cx,54),26,ch); c.circ((cx,104),56,ch)
        elif i==2: [c.circ((cx+s*62,122),23,ch) for s in(-1,1)]; [feu(c,cx+s*60,128,90+s*8,52,13,ch,mix(ch,'#ffffff',.14)) for s in(-1,1)]; c.circ((cx,102),53,ch)
        elif i==3: c.circ((cx,98),62,ch); [c.circ((cx+58*math.cos(a),96+56*math.sin(a)),18,ch) for a in np.linspace(2.7,6.7,11)]
        elif i==4: c.fill([(cx-56,96),(cx+56,96),(cx+66,196),(cx-66,196)],ch); c.circ((cx,98),56,ch)
        else: c.circ((cx,100),52,ch)
    def buste(c): x=np.linspace(-1,1,50); c.fill(np.vstack([np.stack([cx+98*x,186+44*np.abs(x)**2.6],1),[(cx+98,250),(cx-98,250)]]),ha); c.fill(rec(cx-17,146,34,46),mix(pe,'#7a3a3a',.16))
    def col(c): c.fill([(cx-34,180),(cx,206),(cx-14,226),(cx-46,192)],mix(ha,'#ffffff',.30)); c.fill([(cx+34,180),(cx,206),(cx+14,226),(cx+46,192)],mix(ha,'#ffffff',.30))
    def tete(c): x=np.linspace(0,2*math.pi,80); c.fill(np.stack([cx+45*np.sin(x),108+52*np.cos(x)*(1+.04*np.cos(x))],1),pe); [c.circ((cx+s*46,112),9,pe) for s in(-1,1)]
    def trait(c):
        [c.circ((cx+s*17,107),4.6,'#2a2035') for s in(-1,1)]; [c.circ((cx+s*27,126),9,'#e0707c',.42) for s in(-1,1)]; c.fill([(cx-1,110),(cx+8,126),(cx-4,127)],mix(pe,'#7a3a3a',.28))
        if i!=5: c.line([(cx-13+26*t,136+7*math.sin(math.pi*t)) for t in np.linspace(0,1,14)],'#8a3040',4)
        if i==0: [c.circ((cx+s*18,107),14,'#4a3a6a',1,3.4) for s in(-1,1)]; c.line([(cx-4,106),(cx+4,106)],'#4a3a6a',3.4)
        if i==5: c.fill(np.vstack([np.stack([cx+44*np.linspace(-1,1,40),122+4*np.cos(np.linspace(-3,3,40))],1),np.stack([cx+44*np.linspace(1,-1,40),124+46*np.sqrt(np.maximum(0,1-np.linspace(1,-1,40)**2))],1)]),ch); c.fill([(cx-13,141),(cx+13,141),(cx,149)],'#f4e2d4')
    def haut(c):
        if i==0: c.fill(np.vstack([np.stack([cx+48*np.cos(t),104+54*np.sin(t)] ,0)[None] for t in np.linspace(math.pi*1.02,math.pi*1.98,40)]+[[(cx+20,74),(cx-20,74)]]),ch)
        elif i==1: x=np.linspace(0,2*math.pi,60); c.fill(np.stack([cx-6+62*np.cos(x),64+21*np.sin(x)],1),'#2a3a5a'); c.fill(rec(cx-46,66,92,16),'#22304c'); c.fill(rec(cx-8,34,5,12),'#2a3a5a')
        elif i==2: c.fill(np.vstack([[(cx+50*math.cos(t),102+52*math.sin(t)) for t in np.linspace(math.pi*1.0,math.pi*2.0,40)],[(cx+30,84),(cx,70),(cx-30,84)]]),ch); [c.circ((cx+s*58,106),8,'#f0c56b') for s in(-1,1)]
        elif i==3: c.fill(np.vstack([[(cx+52*math.cos(t),92+34*math.sin(t)) for t in np.linspace(math.pi*1.02,math.pi*1.98,30)],[(cx+50,96),(cx-50,96)]]),'#d8574c'); [c.circ((cx-36+k*18,82),4,'#ffe3a6') for k in range(5)]
        elif i==4: c.fill(np.stack([cx+92*np.cos(np.linspace(0,2*math.pi,60)),72+15*np.sin(np.linspace(0,2*math.pi,60))],1),'#4a3670'); c.fill([(cx-46,72),(cx+46,72),(cx+22,14),(cx+40,-4),(cx-6,6)],'#5b437c'); c.fill([(cx-46,72),(cx+46,72),(cx+42,60),(cx-41,60)],'#f0c56b')
        else: c.fill(np.vstack([[(cx+50*math.cos(t),88+44*math.sin(t)) for t in np.linspace(math.pi,2*math.pi,40)],[(cx+50,92),(cx-50,92)]]),ch)
    return compo(240,240,[dos,buste,col,tete,trait,haut],None,.36,5,6)
def panier():
    a,b='#c98d4e','#a86c38'
    def anse(c): c.line([(180+128*math.cos(t),96+82*math.sin(t)) for t in np.linspace(math.pi,2*math.pi,40)],b,15); c.line([(180+128*math.cos(t),96+82*math.sin(t)) for t in np.linspace(math.pi,2*math.pi,40)],mix(a,'#ffffff',.25),4)
    def corps(c): c.fill([(26,96),(334,96),(300,226),(60,226)],b)
    def tress(c):
        for j in range(5):
            y=108+j*24; m=(y-96)/130*34
            for k in range(8): x0=26+m; w=(308-2*m)/8; x=x0+k*w; c.fill(chaikin(rec(x+2,y+(3 if (k+j)%2 else 0),w-4,18),1),a if (k+j)%2 else mix(a,'#ffffff',.22))
    def bord(c): c.fill(chaikin(rec(12,86,336,24),2),mix(a,'#ffffff',.30)); [c.line([(20+k*22,88),(32+k*22,108)],b,3) for k in range(15)]
    garde('panier',compo(360,240,[anse,corps,tress,bord],None,.42,6,7))
def nuage():
    def un(c,L,col):
        for x,y,r in L: c.circ((x,y),r,col)
        c.fill(rec(-10,-10,1100,90),col)
    garde('nuage',compo(1080,260,[lambda c:un(c,[(60,120,80),(220,140,92),(400,120,84),(560,146,96),(740,122,86),(900,144,92),(1040,118,82)],'#8f86bd'),lambda c:un(c,[(-10,70,74),(140,92,86),(310,78,80),(480,96,88),(660,74,82),(820,96,86),(980,80,80),(1090,70,60)],'#c3b6de'),lambda c:un(c,[(50,20,70),(230,34,82),(420,20,76),(600,36,80),(780,18,78),(950,36,78),(1090,20,60)],'#efe6f6')],None,.34,7,9),76)
def auvent():
    def f(c):
        n=12; w=1080/n
        for k in range(n):
            col='#7a4fb5' if k%2 else '#fff0d8'; c.fill([(k*w,0),((k+1)*w,0),((k+1)*w,92),(k*w,92)],col); c.c.new_sub_path(); c.c.arc(k*w+w/2,92,w/2,0,math.pi); c.src(col); c.c.fill()
    garde('auvent',compo(1080,170,[f,lambda c:c.fill(rec(0,0,1080,22),'#f0c56b')],None,.46,9,10),78)
def rideau():
    def pan(c,x0,l,col):
        x=np.linspace(0,1,60); c.fill(np.vstack([[(x0,-10)],np.stack([x0+l*x,60+92*np.sin(math.pi*x)],1),[(x0+l,-10)]]),col)
        for k in range(1,5): c.line([(x0+l*t,-6+k*24*math.sin(math.pi*t)+20*(1-abs(2*t-1))*.2) for t in np.linspace(.02,.98,30)],mix(col,'#2a1030',.22),5,.6)
        c.line(np.stack([x0+l*x,60+92*np.sin(math.pi*x)],1),'#f0c56b',9,1)
    def cote(c,s_):
        X=lambda u:(u if s_<0 else 1080-u); y=np.linspace(0,1,50); c.fill([(X(-10),-10),(X(118),-10)]+[(X(118-46*math.sin(t*1.5)-30*t),t*420) for t in y]+[(X(-10),420)],'#8f2f55')
        for k in(26,56,84): c.line([(X(k-k*.42*math.sin(t*1.5)),t*414) for t in y],'#6d2144',6,.7)
        c.line([(X(118-46*math.sin(t*1.5)-30*t),t*420) for t in y],'#f0c56b',7)
    garde('rideau',compo(1080,440,[lambda c:(cote(c,-1),cote(c,1)),lambda c:[pan(c,x,300,'#7a2549') for x in(-40,250,530,820)],lambda c:[pan(c,x,250,'#a33a63') for x in(110,415,700)],lambda c:c.fill(rec(0,0,1080,26),'#f0c56b')],None,.46,9,10),78)
def carte(id,h,rot):
    im=Image.open(f'img/vignettes/{id}.webp').convert('RGB'); w=int(h*360/620); im=im.resize((w,h),Image.LANCZOS); m=Image.new('L',(w*3,h*3),0); __import__('PIL.ImageDraw',fromlist=['x']).Draw(m).rounded_rectangle((0,0,w*3,h*3),w//5,fill=255); im.putalpha(m.resize((w,h),Image.LANCZOS)); return im.rotate(rot,expand=True,resample=Image.BICUBIC)
def colle(im,o,x,y):
    a=o.split()[3]; sh=Image.new('RGBA',o.size,(24,10,36,0)); sh.putalpha(a.point(lambda v:int(v*.45))); from PIL import ImageFilter; g=Image.new('RGBA',(o.width+40,o.height+40)); g.paste(sh,(20,20)); g=g.filter(ImageFilter.GaussianBlur(7)); im.alpha_composite(g,(max(0,x-16),max(0,y-8))) if x>=16 and y>=8 else None; im.alpha_composite(o,(x,y))
def affiches():
    ouvre=lambda n:Image.open(D+n+'.webp').convert('RGBA'); W_,H_=900,400
    def base(c1,c2): g1,g2=gr(W_,H_); y=np.linspace(0,1,H_)[:,None,None]; a=np.array(h2b(c1))*(1-y)+np.array(h2b(c2))*y; a=np.clip(a*(1+.07*g1[...,None]+.08*g2[...,None]),0,255).astype(np.uint8); return Image.fromarray(a[...,::-1].repeat(1,1)).convert('RGBA')
    im=base('#5a6aa8','#d7def3'); n=ouvre('nuage').resize((900,216)); im.alpha_composite(n,(0,0))
    for i,(k,x,y,r) in enumerate((('papaver-rhoeas',150,96,14),('hedera-helix',330,150,-9),('bellis-perennis',500,82,-16),('trifolium-pratense',650,140,10))): colle(im,carte(k,178,r),x,y)
    p=ouvre('panier').resize((250,167)); colle(im,p,60,250); colle(im,p,590,250); im.convert('RGB').save(D+'affiche-averse.webp',quality=78,method=6)
    im=base('#4a3670','#8a6aa8'); cl=ouvre('clients')
    for i,x in ((1,40),(3,250),(4,460),(0,670)): colle(im,cl.crop((i*240,0,i*240+240,240)).resize((200,200)),x,92)
    for k,x in (('trifolium-pratense',70),('urtica-dioica',270),('papaver-rhoeas',480),('borago-officinalis' if os.path.exists('img/pousses/borago-officinalis.webp') else 'malva-sylvestris',690)):
        t=ouvre('tuile-pelouse').resize((158,105)); colle(im,t,x-2,292); s=Image.open(f'img/pousses/{k}.webp').convert('RGBA').crop((210,0,420,281)).resize((105,140)); im.alpha_composite(s,(x+25,196))
    im.alpha_composite(ouvre('auvent').resize((900,142)),(0,-0)); im.convert('RGB').save(D+'affiche-echoppe.webp',quality=78,method=6)
    im=base('#1f5f63','#5fa08d'); L=['vicia-sativa','2','lotus-corniculatus','hedera-helix','1','trifolium-repens','bellis-perennis','urtica-dioica','3','medicago-lupulina','papaver-rhoeas','1','malva-sylvestris','2']; from PIL import ImageDraw,ImageFont
    import io; from fontTools.ttLib import TTFont; b=io.BytesIO(); f=TTFont([os.path.join('polices',x) for x in os.listdir('polices') if 'acondo' in x][0]); f.flavor=None; f.save(b)
    for i,k in enumerate(L):
        x,y=30+(i%7)*121,68+(i//7)*136; q=Image.new('RGBA',(112,124),(0,0,0,0)); d=ImageDraw.Draw(q); d.rounded_rectangle((0,0,111,123),12,fill='#fbe9d0' if k.isdigit() else '#33234f')
        if k.isdigit(): b.seek(0); d.text((56,60),k,font=ImageFont.truetype(b,78),fill='#6b3f8f',anchor='mm')
        else: v=Image.open(f'img/vignettes/{k}.webp').convert('RGBA'); w=v.width; v=v.crop((int(w*.08),int(w*.12),int(w*.92),int(w*1.05))).resize((104,116)); q.alpha_composite(v,(4,4))
        if i in(0,2,5,9): d=ImageDraw.Draw(q); d.rounded_rectangle((2,2,109,121),12,outline='#f0c56b',width=7)
        colle(im,q,x,y)
    im.convert('RGB').save(D+'affiche-carre.webp',quality=78,method=6)
T={'ciel':lambda:[ciel('aube','aube',(250,300)),ciel('jour','ete',(800,190)),ciel('soir','crepuscule',(300,330)),ciel('nuit','nuit',(790,190),80)],'butte':lambda:[butte('a','#4f8088',.3),butte('b','#40707c',2.1),butte('c','#335f70',4.0)],'tuile':lambda:[tuile(n) for n in('trottoir','pelouse','mur','haie','sous-bois','eau')],'client':lambda:garde('clients',np.hstack([client(i) for i in range(6)]),80),'panier':panier,'nuage':nuage,'auvent':auvent,'rideau':rideau,'affiche':affiches}
if __name__=='__main__':
    for k in sys.argv[1:] or T: T[k](); print(k)
