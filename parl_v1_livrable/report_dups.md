# Doublons (étape 0)

> **V/A selon notre modèle** : toutes les valeurs de valence (V) et d'arousal (A) de ce rapport sont des **prédictions** de notre modèle (TabM entraîné sur EmoBank, chaîne de la soumission valence 0,60 / arousal 0,72), pas des étiquettes humaines. Chaque résultat est donné **en brut** et **en résidu** (après retrait de l'effet de la longueur et de la part de « ! » / « ? », c'est-à-dire de la composition).

Doublon = texte normalisé (NFKC, minuscules, ponctuation retirée) identique à au moins un autre discours du même parlement, x_train et x_test réunis. **Toutes les occurrences** sont marquées `is_dup` et exclues des analyses par défaut.

## Part de doublons par parlement

| parlement | discours | part de doublons (%) | textes distincts dupliqués | part des mots dans les doublons (%) | longueur médiane des doublons (mots) |
|---|---|---|---|---|---|
| Communes (UK) | 310677 | 5,0 | 1576 | 0,5 | 6,0 |
| Congrès (US) | 310677 | 14,5 | 10460 | 2,4 | 12,0 |
| Assemblée nationale | 310677 | 26,7 | 6331 | 3,3 | 6,0 |
| Sénat | 310677 | 37,5 | 8512 | 4,5 | 7,0 |


## Les 20 formules les plus fréquentes, par parlement


### Communes (UK)

| rang | formule (exemple) | occurrences |
|---|---|---|
| 1 | Will the hon. Gentleman give way? | 2432 |
| 2 | Will the Minister give way? | 1235 |
| 3 | Will my hon Friend give way? | 706 |
| 4 | Will the right hon. Gentleman give way? | 686 |
| 5 | Will the hon. Lady give way? | 609 |
| 6 | indicated dissent | 482 |
| 7 | Order | 462 |
| 8 | ) indicated assent. | 352 |
| 9 | Will my right hon. Friend give way. | 339 |
| 10 | Will the Secretary of State give way? | 273 |
| 11 | I beg to move, That the clause be read a Second time. | 269 |
| 12 | No. | 205 |
| 13 | On a point of order, Mr. Speaker. | 189 |
| 14 | Yes. | 189 |
| 15 | If he will make a statement on his departmental responsibilities. | 171 |
| 16 | Will the right hon. Lady give way? | 133 |
| 17 | I refer the hon. Gentleman to the reply that I gave some moments ago. | 105 |
| 18 | Will the right hon. and learned Gentleman give way? | 94 |
| 19 | Not moved. | 83 |
| 20 | I beg to move, That this House agrees with the Lords in the said amendment | 82 |


### Congrès (US)

| rang | formule (exemple) | occurrences |
|---|---|---|
| 1 | Mr. REID. Mr. President, I ask unanimous consent that the order for the quorum c | 312 |
| 2 | Mr. McCONNELL. Mr. President, I ask unanimous consent that the order for the quo | 205 |
| 3 | Mr. REID. Mr. President, I suggest the absence of a quorum. | 138 |
| 4 | Mr. DURBIN. Mr. President, I ask unanimous consent that the text of the bill be  | 136 |
| 5 | Mr. REID. I suggest the absence of a quorum. | 131 |
| 6 | Mr. DURBIN. Mr. President, I ask unanimous consent that the order for the quorum | 127 |
| 7 | Mr. SCHUMER. Mr. President, I ask unanimous consent that the order for the quoru | 123 |
| 8 | Mr. LOTT. Mr. President, I ask unanimous consent that the order for the quorum c | 107 |
| 9 | Mr. GRASSLEY. Mr. President, I ask unanimous consent that the order for the quor | 105 |
| 10 | Mr. DORGAN. Mr. President, I ask unanimous consent that the order for the quorum | 105 |
| 11 | Mr. LEAHY. Mr. President, I ask unanimous consent that the order for the quorum  | 95 |
| 12 | Mr. STEVENS. Mr. President, I ask unanimous consent that the order for the quoru | 88 |
| 13 | Mr. CORNYN. Mr. President, I ask unanimous consent that the order for the quorum | 83 |
| 14 | Mr. THUNE. Mr. President, I ask unanimous consent that the order for the quorum  | 79 |
| 15 | Mr. HATCH. Mr. President, I ask unanimous consent that the order for the quorum  | 77 |
| 16 | Mr. REID. Madam President, I ask unanimous consent that the order for the quorum | 72 |
| 17 | Mr. McCONNELL. Mr. President, if there is no further business to come before the | 70 |
| 18 | Mr. FRIST. Mr. President, I ask unanimous consent that the order for the quorum  | 67 |
| 19 | Mr. BYRD. Mr. President, I ask unanimous consent that the order for the quorum c | 67 |
| 20 | Mr. CORNYN. Mr. President, I ask unanimous consent that the text of the bill be  | 65 |


### Assemblée nationale

| rang | formule (exemple) | occurrences |
|---|---|---|
| 1 | Quel est l'avis du Gouvernement ? | 7866 |
| 2 | Quel est l'avis de la commission ? | 6885 |
| 3 | Très bien. | 3627 |
| 4 | Intervention uniquement disponible en vidéo. Consulter la vidéo en cliquant sur  | 1789 |
| 5 | (disponible uniquement en vidéo) | 1545 |
| 6 | Eh, oui ! | 1211 |
| 7 | Il est défendu. | 1167 |
| 8 | C'est vrai ! | 929 |
| 9 | Tout à fait ! | 815 |
| 10 | Défavorable ! | 736 |
| 11 | Bravo ! | 702 |
| 12 | Exactement. | 644 |
| 13 | La parole est à M. le ministre. | 611 |
| 14 | Absolument ! | 602 |
| 15 | Défendu. | 562 |
| 16 | La parole est à Mme la ministre. | 487 |
| 17 | Très juste ! | 484 |
| 18 | Avis défavorable. | 460 |
| 19 | Bien sûr ! | 457 |
| 20 | La séance est reprise. | 425 |


### Sénat

| rang | formule (exemple) | occurrences |
|---|---|---|
| 1 | Quel est l'avis du Gouvernement ? | 13337 |
| 2 | Quel est l'avis de la commission ? | 9940 |
| 3 | Très bien. | 4705 |
| 4 | Favorable. | 1922 |
| 5 | Je demande la parole. | 1343 |
| 6 | La parole est à M. le ministre. | 1335 |
| 7 | Eh oui ? | 1333 |
| 8 | Même avis. | 1308 |
| 9 | Je demande la parole pour explication de vote. | 1154 |
| 10 | C'est vrai ! | 1072 |
| 11 | Défavorable ! | 1040 |
| 12 | Tout à fait ! | 1014 |
| 13 | Absolument ! | 1013 |
| 14 | La parole est à M. le rapporteur. | 977 |
| 15 | La parole est à Mme la ministre. | 807 |
| 16 | La séance est reprise. | 748 |
| 17 | La parole est à M. le ministre délégué. | 724 |
| 18 | Oui. | 698 |
| 19 | Bravo ! | 666 |
| 20 | Bien sûr ! | 643 |
