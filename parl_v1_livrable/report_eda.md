# Étape 6 — Mini EDA des quatre parlements

> **V/A selon notre modèle** : toutes les valeurs de valence (V) et d'arousal (A) de ce rapport sont des **prédictions** de notre modèle (TabM entraîné sur EmoBank, chaîne de la soumission valence 0,60 / arousal 0,72), pas des étiquettes humaines. Chaque résultat est donné **en brut** et **en résidu** (après retrait de l'effet de la longueur et de la part de « ! » / « ? », c'est-à-dire de la composition).

**Français** : les prédictions FR passent par des variables calculées sur une **traduction anglaise non fournie** (NRC, GloVe, `en_*`, une partie de `ctx_*`) et par l'estimation EMO FR (route A+B) ; aucune validation sur de vrais discours français n'existe. Les comparaisons FR / EN de niveau de V/A sont donc **à lire avec prudence**.

Comptes sur x_train + x_test (avec doublons) ; distributions de V/A **sans doublons**.

## Volume, longueur, ponctuation

| parlement | discours (avec doublons) | part de doublons (%) | années | mots médiane | mots Q1 | mots Q3 | part < 20 mots (%) | « ! » (% discours) | « ? » (% discours) | interruption (natif, %) | applaudissements (%) | rires (%) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Communes (UK) | 310677 | 5,0 | 1988–2019 | 69,0 | 37,0 | 110,0 | 14,0 | 0,3 | 38,5 | 0,1 | 0,0 | 0,0 |
| Congrès (US) | 310677 | 14,5 | 1994–2024 | 37,0 | 16,0 | 171,0 | 32,4 | 0,2 | 12,0 | 0,0 | 0,0 | 0,0 |
| Assemblée nationale | 310677 | 26,7 | 2007–2024 | 16,0 | 7,0 | 67,0 | 53,5 | 24,6 | 17,9 | 0,1 | 0,9 | 0,1 |
| Sénat | 310677 | 37,5 | 1996–2026 | 12,0 | 7,0 | 76,0 | 56,7 | 25,3 | 17,4 | 0,1 | 0,0 | 0,0 |


## V/A prédites (sans doublons ; non pondéré et pondéré par les mots)

| parlement | V moy. | V σ | V moy. pondérée | V q50 | V q50 pondéré | A moy. | A σ | A moy. pondérée | A q50 | A q50 pondéré | Vres moy. | Vres σ | Vres moy. pondérée | Vres q50 | Vres q50 pondéré | Ares moy. | Ares σ | Ares moy. pondérée | Ares q50 | Ares q50 pondéré |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Communes (UK) | 0,492 | 0,045 | 0,492 | 0,490 | 0,491 | 0,514 | 0,028 | 0,517 | 0,512 | 0,515 | 0,492 | 0,043 | 0,493 | 0,492 | 0,492 | 0,514 | 0,025 | 0,513 | 0,511 | 0,511 |
| Congrès (US) | 0,507 | 0,048 | 0,514 | 0,503 | 0,508 | 0,508 | 0,034 | 0,524 | 0,504 | 0,522 | 0,507 | 0,047 | 0,507 | 0,505 | 0,503 | 0,508 | 0,028 | 0,508 | 0,505 | 0,505 |
| Assemblée nationale | 0,495 | 0,058 | 0,493 | 0,493 | 0,491 | 0,538 | 0,082 | 0,522 | 0,506 | 0,510 | 0,495 | 0,057 | 0,494 | 0,494 | 0,493 | 0,538 | 0,029 | 0,537 | 0,534 | 0,532 |
| Sénat | 0,492 | 0,054 | 0,490 | 0,488 | 0,488 | 0,534 | 0,085 | 0,518 | 0,498 | 0,499 | 0,492 | 0,053 | 0,492 | 0,492 | 0,491 | 0,534 | 0,032 | 0,534 | 0,529 | 0,527 |


Quantiles 10 / 50 / 90 complets : `eda.csv`.


## Lecture

- **Deux styles de transcription** : les parlements français ont des interventions très courtes (médiane 12–16 mots, plus de la moitié sous 20 mots) et un « ! » dans un quart des discours ; les Communes ont des discours plus longs (médiane 69 mots) et beaucoup de « ? » (38 %, questions au gouvernement) ; le Congrès est bimodal (formules courtes et longues déclarations).
- **L'arousal français vient du « ! »** : σ de l'arousal FR = 0,08 en brut, mais 0,03 en résidu de composition (R² de la composition ≈ 0,86–0,88, contre 0,21–0,29 en anglais). Comparer l'arousal FR et EN revient surtout à comparer des conventions de ponctuation.
- **Valence** : écarts de niveau faibles entre parlements (0,49–0,51) ; le Congrès est le plus positif, aussi en résidu. Pondérer par les mots change peu la valence, mais remonte l'arousal du Congrès (0,508 → 0,524) : ses longs discours sont plus « activés » que ses formules.
- **Mots distinctifs** : la procédure domine (« friend », « right » aux Communes ; « mr speaker », « yield », « amendment » au Congrès ; « rectifié », « alinéa » au Sénat ; « soutenir » (un amendement), noms de groupes à l'Assemblée).


## Mots distinctifs (log-odds, a priori de Dirichlet ; 50 000 discours par parlement ; z entre parenthèses)


### Communes (UK)

| rang | contre même langue | contre les trois autres |
|---|---|---|
| 1 | friend (98) | government (144) |
| 2 | government (93) | friend (141) |
| 3 | right (90) | right (138) |
| 4 | the government (74) | member (105) |
| 5 | secretary (68) | people (103) |
| 6 | minister (60) | house (102) |
| 7 | point (58) | the house (100) |
| 8 | secretary of (58) | the government (99) |
| 9 | member (58) | secretary (97) |
| 10 | agree (56) | made (88) |
| 11 | the secretary (55) | agree (85) |
| 12 | of state (54) | said (85) |
| 13 | the house (54) | debate (83) |
| 14 | the right (52) | members (83) |
| 15 | member for (50) | the right (81) |
| 16 | friend the (50) | secretary of (80) |
| 17 | hon (49) | way (80) |
| 18 | party (47) | gentleman (78) |
| 19 | made (45) | point (77) |
| 20 | debate (45) | the secretary (76) |


### Congrès (US)

| rang | contre même langue | contre les trois autres |
|---|---|---|
| 1 | mr (192) | mr (267) |
| 2 | speaker (105) | speaker (149) |
| 3 | mr speaker (87) | bill (121) |
| 4 | president (75) | time (120) |
| 5 | amendment (71) | mr speaker (116) |
| 6 | chairman (62) | amendment (113) |
| 7 | today (57) | today (104) |
| 8 | ask (56) | president (99) |
| 9 | madam (54) | ask (98) |
| 10 | rise (52) | thank (84) |
| 11 | bill (51) | chairman (84) |
| 12 | colleagues (50) | states (82) |
| 13 | american (49) | colleagues (81) |
| 14 | states (49) | committee (81) |
| 15 | minutes (48) | years (81) |
| 16 | this bill (47) | support (80) |
| 17 | time (47) | community (79) |
| 18 | consent (45) | madam (76) |
| 19 | vote (44) | act (76) |
| 20 | thank (44) | rise (74) |


### Assemblée nationale

| rang | contre même langue | contre les trois autres |
|---|---|---|
| 1 | soutenir (49) | loi (73) |
| 2 | pour soutenir (34) | soutenir (72) |
| 3 | comment (23) | amendement (72) |
| 4 | députés (21) | suis (69) |
| 5 | rapporteure (20) | peut (69) |
| 6 | majorité (20) | ministre (68) |
| 7 | ump (19) | faut (67) |
| 8 | le groupe (19) | france (66) |
| 9 | en commission (19) | parole (66) |
| 10 | êtes (18) | l'amendement (65) |
| 11 | groupe ump (18) | monsieur (64) |
| 12 | soutenir l'amendement (17) | je suis (64) |
| 13 | bancs (17) | la parole (63) |
| 14 | vous êtes (16) | groupe (63) |
| 15 | pouvez (16) | amendements (62) |
| 16 | merci (16) | sans (62) |
| 17 | est défendu (16) | parole est (62) |
| 18 | qu'on (16) | entre (61) |
| 19 | la rapporteure (16) | contre (59) |
| 20 | applaudissements (16) | deux (58) |


### Sénat

| rang | contre même langue | contre les trois autres |
|---|---|---|
| 1 | ainsi (71) | ainsi (140) |
| 2 | rectifié (55) | l'article (136) |
| 3 | l'article (53) | l'amendement (135) |
| 4 | alinéa (51) | mme (121) |
| 5 | présenté (50) | amendement (118) |
| 6 | mme (46) | la commission (114) |
| 7 | code (45) | loi (108) |
| 8 | article (44) | commission (104) |
| 9 | du code (42) | gouvernement (101) |
| 10 | l'amendement rectifié (42) | cet amendement (96) |
| 11 | mots (42) | parole (95) |
| 12 | mm (42) | la parole (95) |
| 13 | présenté par (40) | monsieur (94) |
| 14 | les mots (40) | rectifié (91) |
| 15 | l'article du (40) | article (91) |
| 16 | rédigé (39) | code (88) |
| 17 | la commission (39) | parole est (87) |
| 18 | ii (38) | après (86) |
| 19 | est ainsi (36) | le gouvernement (85) |
| 20 | de l'article (36) | ministre (84) |


## Figures

- [fig_eda_per_year.png](fig_eda_per_year.png)
- [fig_eda_length.png](fig_eda_length.png)
- [fig_eda_violin_V.png](fig_eda_violin_V.png)
- [fig_eda_violin_A.png](fig_eda_violin_A.png)
- [fig_eda_punct.png](fig_eda_punct.png)

## Limites

- Les volumes par an sont ceux de l'échantillon fourni (équilibré à 310 677 discours par parlement), pas l'activité réelle.
- Les marques d'interruption et de ponctuation dépendent des conventions de transcription de chaque parlement.
- FR : prédictions via traduction, sans validation (voir l'encadré ci-dessus).
- Mots distinctifs : comptés sur des jetons en minuscules, sans lemmatisation ; les noms propres et la procédure dominent.
