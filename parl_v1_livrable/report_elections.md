# Étape 2 — Élections (étude d'événement, discours anglais)

> **V/A selon notre modèle** : toutes les valeurs de valence (V) et d'arousal (A) de ce rapport sont des **prédictions** de notre modèle (TabM entraîné sur EmoBank, chaîne de la soumission valence 0,60 / arousal 0,72), pas des étiquettes humaines. Chaque résultat est donné **en brut** et **en résidu** (après retrait de l'effet de la longueur et de la part de « ! » / « ? », c'est-à-dire de la composition).

Méthode : série mensuelle pondérée par les mots, sans doublons ; résidu d'une **STL robuste (période 12)**, donc désaisonnalisé et sans tendance. Mois de moins de 100 discours = manquants (interpolés pour ajuster la STL, exclus de l'étude). Fenêtre −12 à +6 mois (0 = mois du scrutin) ; moyenne sur les élections, IC 95 % par bootstrap sur les élections (2 000 tirages). **Placebo** : 1 000 jeux de dates au hasard avec le même mois calendaire ; p = part des placebos dont |effet| ≥ |effet observé|, fenêtres [−3, −1] et [0, +2]. `V`, `A` = brut ; `Vres`, `Ares` = résidu de composition.

## Effets et p-valeurs placebo

| group | cible | fenêtre | effet | effet / σ résidu STL | p placebo (bilatéral) | placebo q2.5 | placebo q97.5 | n_elections |
|---|---|---|---|---|---|---|---|---|
| uk | V | [-3,-1] | -0,0003 | -0,1062 | 0,6020 | -0,0009 | 0,0015 | 8 |
| uk | V | [0,+2] | 0,0027 | 0,9571 | 0,0000 | -0,0013 | 0,0017 | 8 |
| uk | A | [-3,-1] | -0,0001 | -0,0863 | 0,7060 | -0,0005 | 0,0009 | 8 |
| uk | A | [0,+2] | 0,0013 | 0,8275 | 0,0020 | -0,0006 | 0,0009 | 8 |
| uk | Vres | [-3,-1] | -0,0004 | -0,1288 | 0,5480 | -0,0009 | 0,0014 | 8 |
| uk | Vres | [0,+2] | 0,0029 | 1,0003 | 0,0000 | -0,0014 | 0,0017 | 8 |
| uk | Ares | [-3,-1] | -0,0002 | -0,1241 | 0,5640 | -0,0005 | 0,0007 | 8 |
| uk | Ares | [0,+2] | 0,0012 | 0,7709 | 0,0040 | -0,0006 | 0,0008 | 8 |
| us_pres | V | [-3,-1] | 0,0014 | 0,1940 | 0,4640 | -0,0033 | 0,0040 | 8 |
| us_pres | V | [0,+2] | 0,0050 | 0,6729 | 0,0570 | -0,0056 | 0,0045 | 8 |
| us_pres | A | [-3,-1] | 0,0005 | 0,1719 | 0,4970 | -0,0021 | 0,0012 | 8 |
| us_pres | A | [0,+2] | 0,0011 | 0,3767 | 0,4040 | -0,0006 | 0,0024 | 8 |
| us_pres | Vres | [-3,-1] | 0,0012 | 0,1779 | 0,4750 | -0,0031 | 0,0039 | 8 |
| us_pres | Vres | [0,+2] | 0,0040 | 0,5848 | 0,1080 | -0,0057 | 0,0041 | 8 |
| us_pres | Ares | [-3,-1] | 0,0002 | 0,0868 | 0,6670 | -0,0018 | 0,0011 | 8 |
| us_pres | Ares | [0,+2] | 0,0008 | 0,3104 | 0,5620 | -0,0007 | 0,0025 | 8 |
| us_mid | V | [-3,-1] | 0,0019 | 0,2601 | 0,3000 | -0,0034 | 0,0038 | 8 |
| us_mid | V | [0,+2] | 0,0000 | 0,0041 | 0,9920 | -0,0058 | 0,0047 | 8 |
| us_mid | A | [-3,-1] | -0,0017 | -0,5610 | 0,0700 | -0,0021 | 0,0011 | 8 |
| us_mid | A | [0,+2] | -0,0003 | -0,1125 | 0,8230 | -0,0005 | 0,0024 | 8 |
| us_mid | Vres | [-3,-1] | 0,0017 | 0,2496 | 0,3020 | -0,0029 | 0,0038 | 8 |
| us_mid | Vres | [0,+2] | -0,0002 | -0,0335 | 0,9210 | -0,0060 | 0,0044 | 8 |
| us_mid | Ares | [-3,-1] | -0,0013 | -0,4718 | 0,0920 | -0,0017 | 0,0010 | 8 |
| us_mid | Ares | [0,+2] | -0,0004 | -0,1332 | 0,8110 | -0,0007 | 0,0025 | 8 |
| us_all | V | [-3,-1] | 0,0017 | 0,2270 | 0,2060 | -0,0024 | 0,0029 | 16 |
| us_all | V | [0,+2] | 0,0025 | 0,3385 | 0,1940 | -0,0042 | 0,0033 | 16 |
| us_all | A | [-3,-1] | -0,0006 | -0,1945 | 0,3800 | -0,0016 | 0,0008 | 16 |
| us_all | A | [0,+2] | 0,0004 | 0,1321 | 0,8440 | -0,0002 | 0,0020 | 16 |
| us_all | Vres | [-3,-1] | 0,0015 | 0,2137 | 0,2400 | -0,0022 | 0,0027 | 16 |
| us_all | Vres | [0,+2] | 0,0019 | 0,2756 | 0,3070 | -0,0041 | 0,0028 | 16 |
| us_all | Ares | [-3,-1] | -0,0005 | -0,1925 | 0,2840 | -0,0012 | 0,0007 | 16 |
| us_all | Ares | [0,+2] | 0,0002 | 0,0886 | 0,9090 | -0,0003 | 0,0020 | 16 |


## Lecture

- 4 tests sur 32 ont p < 0,05 (attendu par hasard : environ 1,6). Les tests ne sont pas indépendants (V/A, brut/résidu, groupes US emboîtés) ; aucune correction multiple.
- uk, V, [0,+2] : effet 0,0027 (0,96 σ du résidu STL), p = 0,000.
- uk, A, [0,+2] : effet 0,0013 (0,83 σ du résidu STL), p = 0,002.
- uk, Vres, [0,+2] : effet 0,0029 (1,00 σ du résidu STL), p = 0,000.
- uk, Ares, [0,+2] : effet 0,0012 (0,77 σ du résidu STL), p = 0,004.

## Trou de discours autour du scrutin (piège de la dissolution)

Dernier discours avant le scrutin, premier après, et nombre de discours (avec doublons) dans les mois −2 à +2. Un mois vide ou mince n'est **pas** lu comme un effet : il est exclu (< 100 discours).

| source | election | dernier discours avant | premier discours après | jours sans discours avant le scrutin | trou total (jours) | discours mois -2 | discours mois -1 | discours mois +0 | discours mois +1 | discours mois +2 |
|---|---|---|---|---|---|---|---|---|---|---|
| Communes (UK) | 1992-04-09 | 1992-03-16 | 1992-04-27 | 24 | 42 | 1185 | 568 | 7 | 447 | 1120 |
| Communes (UK) | 1997-05-01 | 1997-03-20 | 1997-05-07 | 42 | 48 | 670 | 0 | 234 | 969 | 1132 |
| Communes (UK) | 2001-06-07 | 2001-05-11 | 2001-06-14 | 27 | 34 | 784 | 421 | 222 | 666 | 0 |
| Communes (UK) | 2005-05-05 | 2005-04-07 | 2005-05-11 | 28 | 34 | 1121 | 260 | 251 | 944 | 731 |
| Communes (UK) | 2010-05-06 | 2010-04-08 | 2010-05-18 | 28 | 40 | 1284 | 268 | 97 | 1183 | 1468 |
| Communes (UK) | 2015-05-07 | 2015-03-26 | 2015-05-18 | 42 | 53 | 1145 | 0 | 72 | 1560 | 1135 |
| Communes (UK) | 2017-06-08 | 2017-04-27 | 2017-06-14 | 42 | 48 | 459 | 0 | 403 | 1122 | 0 |
| Communes (UK) | 2019-12-12 | 2019-11-05 | 2019-12-17 | 37 | 42 | 1682 | 59 | 1 | 0 | 0 |
| Congrès (US) | 1994-11-08 | 1994-10-08 | 1994-11-29 | 31 | 52 | 924 | 806 | 107 | 45 | 1814 |
| Congrès (US) | 1996-11-05 | 1996-10-21 | 1997-01-07 | 15 | 78 | 2180 | 173 | 0 | 0 | 228 |
| Congrès (US) | 1998-11-03 | 1998-10-21 | 1998-11-12 | 13 | 22 | 1477 | 1518 | 8 | 221 | 194 |
| Congrès (US) | 2000-11-07 | 2000-11-03 | 2000-11-13 | 4 | 10 | 1325 | 1954 | 181 | 266 | 227 |
| Congrès (US) | 2002-11-05 | 2002-10-31 | 2002-11-08 | 5 | 8 | 972 | 1093 | 527 | 0 | 821 |
| Congrès (US) | 2004-11-02 | 2004-10-11 | 2004-11-16 | 22 | 36 | 1381 | 1062 | 448 | 125 | 266 |
| Congrès (US) | 2006-11-07 | 2006-09-29 | 2006-11-09 | 39 | 41 | 1628 | 0 | 212 | 508 | 1260 |
| Congrès (US) | 2008-11-04 | 2008-10-03 | 2008-11-17 | 32 | 45 | 1532 | 191 | 84 | 139 | 901 |
| Congrès (US) | 2010-11-02 | 2010-09-29 | 2010-11-15 | 34 | 47 | 791 | 0 | 343 | 1053 | 712 |
| Congrès (US) | 2012-11-06 | 2012-11-02 | 2012-11-06 | 4 | 4 | 586 | 21 | 455 | 739 | 372 |
| Congrès (US) | 2014-11-04 | 2014-09-19 | 2014-11-12 | 46 | 54 | 536 | 0 | 351 | 670 | 736 |
| Congrès (US) | 2016-11-08 | 2016-09-29 | 2016-11-14 | 40 | 46 | 969 | 0 | 316 | 413 | 755 |
| Congrès (US) | 2018-11-06 | 2018-11-02 | 2018-11-06 | 4 | 4 | 612 | 151 | 294 | 585 | 595 |
| Congrès (US) | 2020-11-03 | 2020-11-02 | 2020-11-05 | 1 | 3 | 595 | 215 | 247 | 655 | 264 |
| Congrès (US) | 2022-11-08 | 2022-11-07 | 2022-11-10 | 1 | 3 | 547 | 42 | 230 | 591 | 472 |
| Congrès (US) | 2024-11-05 | 2024-11-01 | 2024-11-05 | 4 | 4 | 697 | 53 | 327 | 728 | 0 |
## Complément : l'effet post-électoral britannique est-il appuyé par le texte ?

Discours des mois 0 à +2 après les 8 élections, contre les mois −12 à −4 des mêmes élections (sans doublons). « Maiden / félicitations » = le texte contient « maiden speech », « congratulat », « predecessor », etc.

| groupe | discours | V pondérée | Vres pondérée | A pondérée | part maiden / félicitations (%) | V pondérée hors maiden |
|---|---|---|---|---|---|---|
| mois −12 à −4 | 56438 | 0,4929 | 0,4934 | 0,5187 | 2,9058 | 0,4920 |
| mois 0 à +2 | 13157 | 0,4959 | 0,4966 | 0,5178 | 3,9295 | 0,4944 |


Mots distinctifs des mois 0 à +2 (log-odds, z) : budget (19.8); the previous (19.6); election (18.4); the election (18.0); previous government (17.9); previous (17.7); the budget (15.9); academies (14.1); committees (13.7); parliament (13.1); select committees (12.6); last parliament (12.6); scottish (12.5); the coalition (12.4); coalition (12.4); previous parliament (11.7); debt (11.7); election campaign (11.5); tax (11.5); scottish parliament (11.4)


Attention au mois 0 au Royaume-Uni : la Chambre est dissoute 3 à 6 semaines avant le scrutin, donc le mois 0 ne contient que des discours **d'après** le scrutin (rentrée du nouveau Parlement : élection du Speaker, serment, discours du Trône). Il n'est valide (≥ 100 discours) que pour 4 élections sur 8 (1997, 2001, 2005, 2017) ; le mois +1 l'est pour 7. Le pic du mois 0 décrit donc la **rentrée parlementaire**, pas la campagne.


Lecture : si l'écart de valence se réduit fortement hors discours « maiden / félicitations », l'effet vient du **rituel de début de législature** (premiers discours, félicitations aux nouveaux élus, hommages aux prédécesseurs), c'est-à-dire d'un changement de **genre** de discours plutôt que d'un changement d'humeur.

