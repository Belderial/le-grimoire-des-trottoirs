"""Lot NUMERO. Dessins des cartes, sur le modele d'atelier/modele_dessin.py."""
import plantesAVANT
from plantesAVANT import *

RECETTES=plantesAVANT.RECETTES
RECETTES.clear()

# --- une plante ---
# A DESSINER ID : NOM. Regarder la vraie photo, remplacer l'ébauche, puis effacer cette ligne.
@carte('ID','colline','aube')
def FONCTION():
    F=((180,150,1),(96,262,.8),(268,250,.8))            # bout de chaque tige : x, hauteur, taille
    Q,tiges=tiges15(F,KA,5,kind='ovale',L=70,R=18,js=(5,12,19,26))  # tiges et feuilles
    def fleurs(c):                                       # dernier calque : les fleurs
        for x,y,k in F:fleur5(c,x,y,26*k,.4,'#e0e5f4','#fffdf4')
    return tiges,fleurs

