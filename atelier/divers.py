"""En-tete, grain de papier et icones."""
from plantes import *
im=decor('ville','crepuscule',(262,372))
def bas(c): P,_,_=hill(492,6,5,1.6); c.fill(s3(P),'#33234f'); rg=R0(9); [c.fill(s3(taper(bez(np.array([x,500]),np.array([x+1,490]),np.array([x+rg.uniform(-7,7),482-rg.uniform(0,10)]),np.linspace(0,1,10)),2.6,.2)),'#33234f') for x in np.arange(2,360,4.1)]
im=put(im,bas,4,10,.5); L=allume('ville'); im=over(im,np.dstack([(L[...,:3].astype(np.uint16)*L[...,3:]//255).astype(np.uint8),L[...,3]])); save('img/entete.webp',im[270*3:500*3],80)
g=np.clip(128+GR[:384,:384]*70,0,255).astype(np.uint8); g=cv2.resize(g,(256,256)); a=np.abs(g.astype(int)-128); Image=__import__('PIL.Image',fromlist=['Image']); Image.fromarray(np.dstack([np.where(g>128,255,0)]*3+[np.clip(a*.55,0,17)]).astype(np.uint8)).save('img/grain.webp',quality=40,method=6)
c=cv2.imread('img/cartes/viola-odorata.webp'); x0,y0,d=(196-68)*3,(184-68)*3,136*3; ic=c[y0:y0+d,x0:x0+d]
for n in (192,512): cv2.imwrite(f'img/icone-{n}.png',cv2.resize(ic,(n,n),interpolation=cv2.INTER_CUBIC))
