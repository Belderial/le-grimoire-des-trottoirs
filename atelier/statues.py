"""Statues des branches : une plante de chaque famille, moulée en métal gris. L'appli la teinte selon la qualité de la branche.
Lancer : python3 atelier/statues.py. Ajoute aussi le socle, le sol des statues et l'icône du quiz du jardin."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from jardin import *
import json,unicodedata,ile
W_,H_=210,281
EMB={'Astéracées':'bellis-perennis','Poacées':'hordeum-murinum','Fabacées':'trifolium-pratense','Lamiacées':'lamium-purpureum'}
slug=lambda s:''.join(c for c in unicodedata.normalize('NFD',s) if c.isascii()).lower()
def metal(id):
    im=Image.open(f'img/pousses/{id}.webp').convert('RGBA'); w=im.width//2; im=im.crop((w,0,w*2,im.height)); a0=np.array(im)[...,3]; ys,xs=np.where(a0>40); im=im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    k=min(168/im.width,196/im.height); im=im.resize((max(1,int(im.width*k)),max(1,int(im.height*k))),Image.LANCZOS); f=Image.new('RGBA',(W_,H_),(0,0,0,0)); f.alpha_composite(im,((W_-im.width)//2,214-im.height)); f=np.array(f).astype(np.float32)
    al=f[...,3]/255; al=np.clip(al*1.25,0,1); L=(f[...,0]*.3+f[...,1]*.55+f[...,2]*.15)/255; m=al>.5; lo,hi=np.percentile(L[m],(3,97)); L=np.clip((L-lo)/(hi-lo+1e-4),0,1)
    h=cv2.GaussianBlur((al*(.55+.45*L)).astype(np.float32),(0,0),1.5); gx,gy=cv2.Sobel(h,cv2.CV_32F,1,0),cv2.Sobel(h,cv2.CV_32F,0,1); lum=-(gx*.55+gy*.83)*1.0
    g=np.clip(.30+.34*L+.75*np.clip(lum,-.32,.6),.06,1); g=np.where(lum>.34,np.minimum(1,g+.16),g)
    v=(g*255).astype(np.uint8); return np.dstack([v,v,v,(al*255).astype(np.uint8)])
def socle():
    p='#a9a3bd'; q=lambda x0,x1,y0,y1,c_:(lambda c:c.fill(arr([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],2),c_))
    return compo(W_,H_,[q(44,166,250,276,mix(p,'#33234f',.30)),q(56,154,218,256,mix(p,'#33234f',.12)),q(48,162,206,222,mix(p,'#ffffff',.22)),lambda c:c.fill([(105+42*math.cos(a),212+5*math.sin(a)) for a in np.linspace(0,2*math.pi,40)],mix(p,'#33234f',.34)),lambda c:c.fill(arr(rec(82,230,46,15),2),'#e8c87e')],None,.42,5,6)
def sol(k):
    g=R(70+k); r=ile.pre(k)
    def dal(c):
        for i in range(12): a=2*math.pi*(i+.5*(k%2))/12; x,y=80+60*math.cos(a),ile.O_+68+40*math.sin(a); c.fill(arr(rec(x-15,y-10,30,20),2),mix('#8f8bad','#ffffff',g.uniform(.05,.32)))
        c.fill([(80+46*math.cos(a),ile.O_+68+29*math.sin(a)) for a in np.linspace(0,2*math.pi,40)],'#cfc3b4'); [c.circ((80+g.uniform(-34,34),ile.O_+68+g.uniform(-20,20)),g.uniform(1.4,3),('#b5a796','#e6dccf')[i%2]) for i in range(30)]
    return ile.dessus(r,[dal])
def boule():
    return compo(200,200,[lambda c:c.fill(arr([(52,186),(66,150),(134,150),(148,186)],3),'#8a5a3e'),lambda c:c.fill(arr(rec(58,144,84,14),2),'#e8b850'),lambda c:c.circ((100,88),64,'#6b4fa8'),lambda c:c.circ((94,80),50,'#8f74cc'),lambda c:[feu(c,102,122,a,l,11,'#8fce74','#c4eca4') for a,l in((-90,52),(-140,34),(-40,34))],lambda c:c.fill([(70+9*math.cos(a)-4*math.sin(a),56+15*math.sin(a)) for a in np.linspace(0,2*math.pi,24)],'#ffffff',.75)],None,.40,5,6)
if __name__=='__main__':
    C_=json.load(open('contenu.json')); garde('socle',socle(),82); garde('sol-statue',np.hstack([sol(k) for k in range(3)]),80); garde('quiz',boule(),82); os.makedirs('img/statues',exist_ok=True); RA=['CC','C','PC','R','RR','RRR']; tot=0
    for f in C_['familles']:
        l=[p for p in C_['plantes'] if p['famille']==f['nom']]
        if not l: continue
        id=EMB.get(f['nom']) or min(l,key=lambda p:(RA.index(p['rarete']),p['n']))['id']; p=f"img/statues/{slug(f['nom'])}.webp"; Image.fromarray(metal(id)).save(p,quality=72,method=6,alpha_quality=80); tot+=os.path.getsize(p)
    print(tot)
