# Le quiz et les chapitres lus

À lire pour toucher à `quiz.js` ou à `questions.py`.

- Essai-35. Base version 5, ajout du tiroir `choixGuides` par `ouvrirB` sans changer les objets de `lus`, `revisions` ou du jardin. `CHOIXG` conserve par chapitre la date d’activation du quiz (0 si retiré) et le favori. Sauvegarde ZIP et copie interne incluses. Une restauration conserve les choix locaux existants.
- La sélection du quiz commence vide, même pour les chapitres déjà lus. `paquet` et `actif_` respectent ce choix. Désactiver suspend les questions du chapitre, y compris dans les séances ouvertes et les échéances du jour, en conservant les réponses dans `RV`. Réactiver reprend les dates et la mémoire. Les chapitres `trefles`, `pissenlits` et `fleches` ont chacun reçu une question d’observation indépendante des comparaisons.
- Essai depuis `ee7311d` avec partie en cours, photo, lecture et révision échue, puis redémarrage hors ligne et réactivation de la révision. `essai_quiz.py` vérifie le choix explicite et sa restauration.
- Questions des chapitres : `atelier/questions.py`, à lancer après chaque changement, puis `construire.py`. Quatre à six par chapitre. Tout nouveau chapitre a les siennes.
- L'identifiant d'une question ne change jamais : `b:<chapitre>:<clé>`, `b:<chapitre>:n<numéro>` pour une planche (`PLQ`), `p:<plante>:<photo|manger|signes|sosie|famille>`. Ne pas réordonner la légende d'une planche de `PLQ`.
- Essai-66, à sa demande : aucune question sur les noms latins, ni au quiz, ni au jardin (`questionsJ`), ni dans les jeux. `latines` dans `quiz.js` écarte celles du chapitre `noms`.
- Pas d’exercice sur les sosies. `comparaisons` et `horsQuiz` dans `quiz.js` écartent les questions concernées des guides et `actif_` ignore aussi les anciennes entrées `p:<id>:sosie`. Les fiches, les avertissements et les historiques restent intacts. Les tris des duels sont exclus à la lecture dans `app.js`. Ne pas remettre les sosies dans les demandes de l’échoppe, les étiquettes du faussaire ni le quiz du jardin.
- Entraînement libre dans `#/quiz/libre-plantes` et `#/quiz/libre-botanique`. `exercice` a sa propre file. Aucun changement de `SE`, de `RV`, de quota ou de pénalité. Si le deck est vide, seul l’entraînement des plantes utilise les six cartes prêtées par les jeux.
- Les questions sur les plantes naissent toutes seules des cartes. `repere` dans une plante dit quoi regarder quand la photo du Muséum montre plusieurs espèces.
- `parJour()` fixe le plafond de nouvelles questions pour chaque paquet, en plus de toutes les révisions dues. `reglerQuiz(n)` réajuste la file ouverte sans supprimer la question en cours ni les erreurs à reprendre. Le réglage `neuves` vaut 5, 10, 20 ou 40. Depuis l’essai-28, le ZIP et la copie interne le gardent. Un ancien ZIP sans ce champ laisse le réglage local intact. L’objectif du jour reste distinct de ce plafond.
- Mémoire : FSRS 4.5, la méthode d'Anki, sans réglage. Une question tenue dix jours perd ses choix.
- Essai : `atelier/outils/essai_quiz.py` part de la version de `HEAD`, met à jour, lit, répond, avance de 40 jours, sauvegarde et restaure. Captures : `quiz_vues.py`.
