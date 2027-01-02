# Identifier et l'album

À lire pour toucher à `identifier.js`.

- Essai-36. Le mois reste vide au démarrage, à la reprise d’une ancienne enquête et en venant de l’album. Un mois choisi à la main vaut pour la recherche en cours. Les autres critères continuent à se restaurer.

- Tout est dans `identifier.js` et `identifier.css`. Route `#/identifier` (l'ancienne `#/indices` y mène encore).
- Essai-32. Recherche avancée en liste libre. Plus de conseil automatique ni de bouton pour passer la suggestion.
- Les caractères de la recherche avancée viennent d'`atelier/caracteres.py`, qui les écrit dans le champ `car` de chaque plante. Toute nouvelle plante doit y avoir sa ligne, puis `caracteres.py`, puis `construire.py`. Le script signale les signes de la carte qui le contredisent : beaucoup sont de fausses alertes, les relire.
- Les mots, définitions et dessins sont dans `CAR` (`identifier.js`). Un caractère absent d'une plante ne l'écarte pas, sauf dans `STRICTS`.
- Essai-35. `epingler` dans `identifier.js` ouvre la vue choisie de l’album dans un cadre fixe hors de `#vue`. On déplace la photo au doigt et on change sa taille avec deux doigts ou les boutons. Une seule photo à la fois, le temps de la navigation dans le Grimoire. L’URL locale est libérée à la fermeture ou au remplacement.
- Album : tiroir `album` de la base, version 4. Une photo ne quitte l'album qu'après l'enregistrement de la carte. L'album est dans la sauvegarde.
- Pl@ntNet : `navigator.share` avec la photo (Pl@ntNet accepte les images partagées sur Android, voir son journal des versions), sinon copie dans les téléchargements. Le lien d'ouverture est un `intent:` ; si Android ne l'ouvre pas, il mène à la page du Play Store.
- Essai : `atelier/outils/essai_identifier.py [commit]`.
- Chaque feuille de style a ses propres noms de classe : un nom partagé entre `style.css` et `jeu.css` avait cassé le quiz et les familles. Tout nouveau fichier js ou css s'ajoute à la liste de `construire.py`.
- Essai-57, à sa demande : les deux recherches montrent toutes les cartes, sans bouton. `grilleI` en écrit 30, `suiteI` (lancé par `regarder`) ajoute le reste par paquets, pour que chaque indice réponde vite. Les fenêtres passent par `ouvrirVite`, jamais `showModal` sur cette page. Essai : `essai_toutes.py`.
- Essai-66 : `glisserPhotos` change de photo au doigt, sur la fiche de l’album et en grand écran (`agrandir`), sauf quand la photo est grossie. `voirA` change la photo sans redessiner la page.
