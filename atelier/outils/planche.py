"""Planche des cartes dont on donne les id, dans /tmp/grimoire/planche.jpg"""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T="/tmp/grimoire";os.makedirs(T,exist_ok=True)
import cv2,numpy as np,sys
k=sys.argv[1:]; n=6; I=[cv2.resize(cv2.imread(R+f'/img/cartes/{x}.webp')[60:1600],(290,414),interpolation=cv2.INTER_AREA) for x in k]
while len(I)%n: I.append(np.zeros_like(I[0]))
cv2.imwrite(T+'/planche.jpg',np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]),[cv2.IMWRITE_JPEG_QUALITY,86])
