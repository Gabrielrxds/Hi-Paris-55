# Étape 1 — Séries temporelles (discours anglais)

> **V/A selon notre modèle** : toutes les valeurs de valence (V) et d'arousal (A) de ce rapport sont des **prédictions** de notre modèle (TabM entraîné sur EmoBank, chaîne de la soumission valence 0,60 / arousal 0,72), pas des étiquettes humaines. Chaque résultat est donné **en brut** et **en résidu** (après retrait de l'effet de la longueur et de la part de « ! » / « ? », c'est-à-dire de la composition).

Échantillon : discours `uk_commons` et `us_congress` de x_train + x_test, **sans doublons** (`is_dup`). Moyenne par période **pondérée par le nombre de mots** (temps de parole) ; erreur standard par bootstrap (500 tirages de discours dans la période, poids conservés). Périodes de moins de 30 discours exclues des tendances et des figures.

## Couverture

- Communes (UK) : 1988-11 → 2019-12, 332 mois avec au moins un discours, 295 211 discours sans doublons, médiane 895 discours par mois.
- Congrès (US) : 1994-01 → 2024-12, 360 mois avec au moins un discours, 265 512 discours sans doublons, médiane 623 discours par mois.

## Choix de la granularité (critère fixé d'avance)

Rapport signal / bruit = variance de la série entre périodes / moyenne des erreurs standard au carré.

| source | cible | SNR_month | SNR_semester | granularité retenue |
|---|---|---|---|---|
| Communes (UK) | V | 6,4 | 19,5 | semester |
| Communes (UK) | A | 7,8 | 39,7 | semester |
| Communes (UK) | Vres | 5,9 | 17,6 | semester |
| Communes (UK) | Ares | 8,6 | 45,5 | semester |
| Congrès (US) | V | 13,0 | 39,5 | semester |
| Congrès (US) | A | 5,9 | 33,7 | semester |
| Congrès (US) | Vres | 11,6 | 32,8 | semester |
| Congrès (US) | Ares | 5,3 | 30,5 | semester |


Granularité retenue pour la tendance (majorité des 4 cibles) : Communes (UK) = **semestre**, Congrès (US) = **semestre**. Le mois reste utilisé aux étapes 2 et 3.


## Tendances (pente par décennie, erreur standard HAC de Newey-West)

| source | cible | granularity | slope_per_decade | slope_se_hac | p_hac | first5 | last5 | delta_last_first | slope_withdups | corr_series_dedup_vs_dups |
|---|---|---|---|---|---|---|---|---|---|---|
| Communes (UK) | V | month | 0,0029 | 0,0004 | 0,0000 | 0,4883 | 0,4972 | 0,0088 | 0,0029 | 0,9929 |
| Communes (UK) | V | semester | 0,0030 | 0,0003 | 0,0000 | 0,4883 | 0,4976 | 0,0093 | 0,0030 | 0,9995 |
| Communes (UK) | A | month | 0,0032 | 0,0004 | 0,0000 | 0,5140 | 0,5237 | 0,0097 | 0,0033 | 0,9992 |
| Communes (UK) | A | semester | 0,0030 | 0,0004 | 0,0000 | 0,5140 | 0,5233 | 0,0093 | 0,0030 | 0,9998 |
| Communes (UK) | Vres | month | 0,0025 | 0,0004 | 0,0000 | 0,4896 | 0,4974 | 0,0078 |  |  |
| Communes (UK) | Vres | semester | 0,0026 | 0,0004 | 0,0000 | 0,4895 | 0,4977 | 0,0083 |  |  |
| Communes (UK) | Ares | month | 0,0033 | 0,0004 | 0,0000 | 0,5103 | 0,5201 | 0,0098 |  |  |
| Communes (UK) | Ares | semester | 0,0031 | 0,0004 | 0,0000 | 0,5104 | 0,5198 | 0,0094 |  |  |
| Congrès (US) | V | month | 0,0071 | 0,0011 | 0,0000 | 0,5057 | 0,5236 | 0,0178 | 0,0068 | 0,9995 |
| Congrès (US) | V | semester | 0,0068 | 0,0011 | 0,0000 | 0,5041 | 0,5203 | 0,0163 | 0,0065 | 0,9999 |
| Congrès (US) | A | month | 0,0038 | 0,0003 | 0,0000 | 0,5187 | 0,5289 | 0,0102 | 0,0036 | 0,9969 |
| Congrès (US) | A | semester | 0,0041 | 0,0004 | 0,0000 | 0,5177 | 0,5287 | 0,0111 | 0,0039 | 0,9987 |
| Congrès (US) | Vres | month | 0,0063 | 0,0010 | 0,0000 | 0,5000 | 0,5155 | 0,0155 |  |  |
| Congrès (US) | Vres | semester | 0,0059 | 0,0010 | 0,0000 | 0,4987 | 0,5125 | 0,0138 |  |  |
| Congrès (US) | Ares | month | 0,0036 | 0,0003 | 0,0000 | 0,5031 | 0,5123 | 0,0092 |  |  |
| Congrès (US) | Ares | semester | 0,0038 | 0,0003 | 0,0000 | 0,5024 | 0,5123 | 0,0100 |  |  |


`V`, `A` = brut ; `Vres`, `Ares` = résidu de composition. `first5` / `last5` = moyenne des 5 premières / 5 dernières années. `slope_withdups` = même pente avec doublons (contrôle) ; `corr_series_dedup_vs_dups` = corrélation entre les séries avec et sans doublons.


## Lecture

- Communes (UK), valence : brut 0,0030 par décennie (p = 0,000, significative), résidu 0,0026 (p = 0,000) → la tendance **subsiste sur les résidus**.
- Communes (UK), arousal : brut 0,0030 par décennie (p = 0,000, significative), résidu 0,0031 (p = 0,000) → la tendance **subsiste sur les résidus**.
- Congrès (US), valence : brut 0,0068 par décennie (p = 0,000, significative), résidu 0,0059 (p = 0,000) → la tendance **subsiste sur les résidus**.
- Congrès (US), arousal : brut 0,0041 par décennie (p = 0,000, significative), résidu 0,0038 (p = 0,000) → la tendance **subsiste sur les résidus**.

## Figures

- [fig_series_uk_V.png](fig_series_uk_V.png)
- [fig_series_uk_A.png](fig_series_uk_A.png)
- [fig_series_us_V.png](fig_series_us_V.png)
- [fig_series_us_A.png](fig_series_us_A.png)

## Limites

- Ce sont des prédictions : une tendance peut venir d'un changement de vocabulaire auquel le modèle réagit (dérive lexicale) sans changement de ton réel.
- La correction de composition est linéaire (log n_words, son carré, part de phrases « ! » et « ? ») ; elle ne retire pas d'autres changements de composition (sujets, orateurs, procédure).
- Les erreurs standard bootstrap supposent les discours indépendants dans la période ; les séances créent de la dépendance, donc les IC sont un peu trop étroits. Les p-valeurs de tendance utilisent une correction HAC.
- x_train + x_test est un échantillon des discours (règle de tirage inconnue) : le volume par période n'est pas forcément le volume réel.
