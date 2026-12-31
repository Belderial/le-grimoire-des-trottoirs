"""Guide des Amaranthacées. Échelles distinctes pour le port, les feuilles et les détails."""
import plantes19 as a
import planches as pl
from planches2 import *

def panneaux(n):
    im=ciel('aube',(181,110),108)
    def papier(c):
        for i in range(n):
            x=(i+.5)*360/n;w=180/n-5
            c.fill(s3(chaikin([(x-w,9),(x+w,9),(x+w,242),(x-w,242)],2)),('#fff0d3','#e5eff0')[i%2])
    return put(im,papier,4,8,.35)

def dessus(im,points):
    return put(im,nums(points,11),2,3,.32)

def grandes():
    im=panneaux(3)
    def branches(c):
        for i,x in enumerate((60,180,300)):
            col='#b35963' if i==2 else '#92ad65'
            tige(c,[(x,221),(x+1,158),(x,58)],5,2,col)
            for s in (-1,1):
                p=(x,201 if s==1 else 185);ang=-90+51*s
                feuille(c,a.rayon16(p,ang,8),ang,51,17,'ovale',*G3,pet=p,pc=col,lw=1)
            if not i:
                for j in range(18):
                    s=(-1)**j;a.trait16(c,(x+s*2,176+j*2.4),(x+s*6,174+j*2.4),'#aa803e',1)
    def epis(c):
        for i,x in enumerate((60,180,300)):
            K=a.MAGENTA if i==2 else a.BILLES
            for j in range(8):
                r=(13,5,8)[i];ang=-90+(-1)**j*(30,39,23)[i]
                a.grain19(c,(x,153-j*8),ang,(43,58,68)[i]-j*2,r,K,12)
            a.grain19(c,(x,157),-90,108,(17,7,10)[i],K,24)
    im=put(put(im,branches),epis)
    # Extrémité d’un tépale de fleur femelle, fortement grossi.
    for x,bout in ((94,True),(214,False)):
        def detail(c):
            z=[(-9,6),(-12,-7),(-10,-13),(-2,-13),(0,-16),(2,-13),(10,-13),(12,-7),(9,6)] if bout else [(-9,6),(-9,0),(0,-18),(9,0),(9,6)]
            c.fill(s3([(x-5,215)]+[(x+dx,195+dy) for dx,dy in z]+[(x+5,215)]),'#729651')
            a.trait16(c,(x,212),(x,182),'#d0e499',1.7)
        im=fenetre(im,x,195,21,'#fff5de',detail)
    return dessus(im,[(60,24),(180,24),(300,24)]),(175,122,230)

def basses():
    im=terre(ciel('ete',(180,114),88),111,pas=(0,12,22))
    def t(c):
        for i,x in enumerate((60,180,300)):
            for u in (-2,-1,0,1,2):
                h=(28,58,71)[i]*(1-abs(u)*.21)
                q=tige(c,[(x,114),(x+u*17,111 if i!=2 else 71),(x+u*24,114-h)],3,1.3,('#ca827b','#b05458','#ede2b1')[i])
                for j in (9,17,26,34):
                    feuille(c,q[j],-90+(-1)**(j//8)*57,15,4,'ovale' if i==1 else 'spatule',*G3,veins=0,lw=.6)
                    if i!=1:a.noeud15(c,q[j],2.8,5,a.BILLES)
                if i==1:a.grain19(c,q[-1],-90+u*9,24,4,('#bc7865','#cca879','#a19160'),12)
    im=put(im,t,2,4,.34)
    for i,x in enumerate((60,180,300)):
        def zoom(c):
            p=(x,192); col=('#cc7970','#9e665c','#cab66e')[i]
            a.trait16(c,(x,245),(x,131),col,5)
            if i==1:
                a.grain19(c,(x,199),-90,46,12,('#c4706a','#e6c48c','#957855'),13)
                for j in range(9):a.trait16(c,(x+3,202+j*3),(x+6,200+j*3),'#986950',.9)
            else:
                if i==2:
                    for b in (-155,-125,-64,-41):petale(c,(x,179),b,24,2.1,'#968540','#caac54','lance')
                a.noeud15(c,(x,180),10,12,a.BILLES)
            for s in (-1,1):
                p=(x,198+s*6);ang=-90+69*s
                feuille(c,a.rayon16(p,ang,8),ang,40,13,'ovale' if i==1 else 'spatule',*G3,pet=p,veins=2,lw=1)
        im=fenetre(im,x,190,49,'#ffefcc',zoom)
    return dessus(im,[(60,18),(180,18),(300,18)]),None

def limbe(c,x,y,l,r,k,K,pr=0):
    p=(x,y);feuille(c,p,-90,l,r,k,*K,pet=(x,y+18),veins=4,lw=1.5)
    if pr:a.poudre19(c,p,-90,l,r,pr)

def arroches():
    im=panneaux(2)
    def f(c):
        limbe(c,92,177,128,40,'etalee',G3)
        limbe(c,267,177,126,69,'couchee',G4,60)
        for x in (92,267):
            a.trait16(c,(x-8,207),(x+8,207),'#ad6852',2)
            a.trait16(c,(x,205),(x,186),'#ad6852',2)
    im=put(im,f)
    def paire(c):
        a.trait16(c,(180,245),(180,207),'#91a765',3)
        c.circ((180*S,198*S),11*S,'#6f4533')
        for s in (-1,1):
            c.fill(s3([(180,219),(180+24*s,202),(180+13*s,173),(180+7*s,200)]),'#9a9346' if s>0 else '#e6ab60')
            a.trait16(c,(180,219),(180+13*s,176),'#ffe89a',1)
    im=fenetre(im,180,198,36,'#ffefd0',paire)
    return dessus(im,[(90,25),(270,25),(180,151)]),None

def chenos():
    im=ciel('hiver',(175,108),112)
    def f(c):
        for x,y,l,r,k,K,v in [(65,106,84,29,'patte',a.CENDRE,65),(180,106,82,42,'obier',G4,76),(295,106,83,36,'murs',G2,0),(65,224,80,28,'ovale',G3,0),(180,224,65,24,'fetide',a.CENDRE,140),(295,224,83,25,'epazote',a.CITRON,0)]:
            limbe(c,x,y,l,r,k,K,v)
    return dessus(put(im,f),[(21,28),(135,28),(249,28),(21,154),(135,154),(249,154)]),None

if __name__=='__main__':
    cv2.setNumThreads(1)
    for k,f in [('amarantes',grandes),('arroches',arroches),('chenopodes',chenos),('petites-amarantes',basses)]:
        pl.RECETTES[k]=f
        print(pl.rendre_p(k))
