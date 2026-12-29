"""Les plantes sans leur decor, pour Petit Jardin. Une image par plante : a gauche la jeune plante (sans son dernier calque, donc souvent sans fleurs), a droite la plante mure.
Ex. : python3 atelier/pousses.py [ids]. Sans id, seulement les plantes qui n'ont pas encore leur image."""
import sys,os,importlib; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import theatre as th
from theatre import *
TOUT={}
for m in ['plantes']+[f'plantes{i}' for i in range(2,40)]:
    if not os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),m+'.py')): break
    TOUT.update(dict(importlib.import_module(m).RECETTES))
def poser(im,f):
    c=C(W,H); f(c); p=c.np(); a=p[...,3].astype(np.float32)/255
    if a[1530:1545,40:-40].mean()>.93 and a[1380:1400,40:-40].mean()>.93: return im # une nappe d'eau, pas la plante
    sh=blur(np.roll(np.roll((a*255).astype(np.uint8),8,0),3,1),9).astype(np.float32)/255*.34*im[...,3:].max(-1)/255 # l'ombre ne tombe que sur la plante
    im=im.copy(); im[...,:3]=im[...,:3]*(1-sh[...,None])+np.array((40,20,44),np.float32)*sh[...,None]*im[...,3:]/255
    q=p.astype(np.float32); q[...,:3]=np.clip(q[...,:3]*(1+.10*GR[...,None]+.10*GR2[...,None]),0,255); hi=np.clip(a-np.roll(np.roll(a,3,0),2,1),0,1); lo=np.clip(a-np.roll(np.roll(a,-3,0),-2,1),0,1)
    q[...,:3]=np.clip(q[...,:3]+hi[...,None]*46-lo[...,None]*26*a[...,None],0,255); q[...,:3]=np.minimum(q[...,:3],p[...,3:]); return q+im*(1-a[...,None])
def pousse(k):
    _,_,cal=TOUT[k](); im=np.zeros((H,W,4),np.float32); E=[im]
    for l in cal: im=poser(im,l); E.append(im)
    fin=E[-1]; av=[e for e in E[1:-1] if e[...,3].sum()>.22*fin[...,3].sum()]; j=av[-1] if av else fin; out=[]
    for e in (j,fin):
        e=e[40*S:522*S].copy(); e[-9:]*=np.linspace(1,0,9)[:,None,None]; e=cv2.resize(e,(210,281),interpolation=cv2.INTER_AREA); a=e[...,3:]; e[...,:3]=np.where(a>0,e[...,:3]*255/np.maximum(a,1),0); out.append(e)
    from PIL import Image; o=np.clip(np.hstack(out),0,255).astype(np.uint8); Image.fromarray(o[...,[2,1,0,3]]).save(f'img/pousses/{k}.webp',quality=74,alpha_quality=70,method=6); return k
if __name__=='__main__':
    os.makedirs('img/pousses',exist_ok=True); ks=sys.argv[1:] or [k for k in TOUT if not os.path.exists(f'img/pousses/{k}.webp')]
    from multiprocessing import Pool
    with Pool() as p: print(len(p.map(pousse,ks,chunksize=1)),'plants')
