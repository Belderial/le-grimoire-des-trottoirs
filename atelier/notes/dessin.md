# Les dessins

À lire pour une image qui n'est pas une carte, ou pour une forme nouvelle. Pour dessiner une carte, `cartes.md` suffit.

## La patte graphique

**Théâtre de papier** : des feuilles découpées et empilées, une ombre douce sous chaque couche, un grain de papier, une lumière venue du haut à gauche. Formes simples et rondes, contours nets sans trait noir, une clarté sur l'arête haute et une ombre sur l'arête basse.

| Rôle | Couleur |
|---|---|
| Nuit, fond des pages | `#33234f`, plus sombre `#271a3e` et `#1d1230` |
| Papier des feuilles | `#fbe9d0` |
| Crème des textes clairs | `#fff0d8` |
| Encre | `#33234f` |
| Or, action et réussite | `#f0c56b` |
| Lavande, rose | `#c9a6cf`, `#efbcc0` |
| Sarcelle | `#1f5f63` |
| Alerte | `#a31f45` |

Polices : Macondo Swash Caps pour les titres et les boutons, Spectral pour le texte (dossier `polices`, licence OFL). Largeur de contenu : 600 px au plus. Tout doit tenir à 360 px. Zones à toucher de 44 px au moins.

**Ambiances des cartes** (`AMB` dans `theatre.py`) : `crepuscule`, `aube`, `hiver`, `ete` pour les plantes comestibles ou inconnues ; `nuit` et `braise` pour les toxiques. Scènes : `colline`, `ville` (briques et clocher de Toulouse), `mur`, `canal`.

## Les scripts

**Ne pas utiliser de générateur d'images.** Toutes les images de l'appli sortent de scripts, ce qui garde 307 cartes cohérentes. Une image générée se verrait tout de suite à côté.

Outils : `cairocffi`, `opencv-python-headless`, `pillow`, `numpy`, `fonttools`. Lancer depuis la racine du dépôt.

**La machine à cartes.** Une carte est une fonction Python, une « recette », qui renvoie `scene, ambiance, [calque1, calque2, …]`. Un calque dessine dans un repère de 360 × 620. `rendre(id)` ajoute le décor, les ombres, le cadre et le bandeau, puis écrit :

- `img/cartes/<id>.webp`, 1080 × 1860
- `img/vignettes/<id>.webp`, 396 × 682
- `img/feux/<id>.webp`, 540 × 930, les lumières qui s'allument une fois la plante trouvée

Le nom de la plante n'est pas dans l'image : l'appli l'écrit sur le bandeau.

**Briques à réutiliser** (`theatre.py`, `plante.py`, puis les `plantes*.py`, qui s'importent en chaîne) : `pieds(c, F, …)` trace des tiges à partir de `F = ((x, hauteur, taille), …)` et renvoie leurs points ; `rosette`, `alt` (feuilles alternes), `feuille(c, base, angle, longueur, demi-largeur, genre, …)`, `petale`, `boule`, `trefle`, `pois` (fleur de pois), `s3` (passe à l'échelle), `unit`, `r_` (degrés en radians), `V`. L'angle -90 est vers le haut. Genres de feuille : goutte, ovale, lance, spatule, coeur, fleche, petale, lierre, laiteron, pissenlit, senecon.

**Exemple réel**, le mélilot :

```python
def melilot():
    F=((180,120,1.1),(104,170,.95),(258,162,.95),(60,250,.8),(304,242,.8)); Q=[]
    K=(('#4f9468','#80bc8c','#eefad8'),('#438258','#6ca678','#e0f0c8'))
    def l1(c):                                  # premier calque : tiges et feuilles
        Q.extend(pieds(c,F,w=6,col='#8faf6e',k=.42))
        for i,j,s_,l in ((0,4,-1,30),(0,9,1,30)):  # tige, point sur la tige, côté, longueur
            p=Q[i][j]; e=p+unit(r_(-90+s_*58))*l
            trefle(c,e,-90+s_*50,l,l*.32,K[j%2],p,ec=78,kind='ovale',crn=.14,k=7,veins=2)
    def l2(c):                                  # second calque : les grappes de fleurs
        for i,(x,y,k) in enumerate(F):
            for n,j in enumerate(range(24,40)):
                for s_ in (-1,1):
                    p=Q[i][j]; w=k*(1.08-.03*n); e=p+V(s_*7*w,3*w)
                    pois(c,e[0],e[1],9.6*w,(28 if s_>0 else 152)+n*s_*-2,
                         ('#e8b428','#ffdc56'),('#f4c83e','#ffec90'))
    return 'canal','braise',[l1,l2]
```

(Exemple raccourci : la version complète est dans `plantes13.py`.) Avant de dessiner une plante, lire deux ou trois recettes de la même famille et regarder la vraie photo. La carte doit montrer les trois signes. Le dernier calque porte les fleurs : `pousses.py` l'enlève pour dessiner la jeune plante du jardin.

**Les autres images** : `jardin.py` (ciels, clients, affiches), `ile.py` (sols et falaises), `statues.py`, `planches*.py` (planches de botanique), `perso.js` et `dessins.js` (SVG dans le code). Leur fonction commune est `compo(largeur, hauteur, calques)`, qui empile les papiers.
