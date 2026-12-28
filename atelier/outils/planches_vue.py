"""Assemble des planches du petit livre pour les relire. Ex. : python3 planches_vue.py racines boire ; resultat dans /tmp/grimoire/planche.jpg"""
import os,sys,cv2,numpy as np
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..")); K=sys.argv[1:]; I=[cv2.resize(cv2.imread(f'{R}/img/planches/{k}.webp'),(640,448),interpolation=cv2.INTER_AREA) for k in K]
while len(I)%3: I.append(np.zeros_like(I[0]))
cv2.imwrite('/tmp/grimoire/planche.jpg',np.vstack([np.hstack(I[i:i+3]) for i in range(0,len(I),3)]),[cv2.IMWRITE_JPEG_QUALITY,84])
