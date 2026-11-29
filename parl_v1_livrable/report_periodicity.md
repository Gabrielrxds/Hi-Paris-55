# Étape 4 — Périodicité (discours anglais)

> **V/A selon notre modèle** : toutes les valeurs de valence (V) et d'arousal (A) de ce rapport sont des **prédictions** de notre modèle (TabM entraîné sur EmoBank, chaîne de la soumission valence 0,60 / arousal 0,72), pas des étiquettes humaines. Chaque résultat est donné **en brut** et **en résidu** (après retrait de l'effet de la longueur et de la part de « ! » / « ? », c'est-à-dire de la composition).

Série mensuelle pondérée par les mots, sans doublons, **sans tendance** (observé − tendance STL), avant désaisonnalisation. Mois < 100 discours = manquants, d'où le **périodogramme de Lomb-Scargle**. Pic cherché dans ±10 % de chaque période attendue. Significativité contre 1 000 permutations :

- **années permutées, mois gardés** (consigne) : garde la saison, casse les cycles pluriannuels → p utile pour 24, 48 et 60 mois ;
- **mois permutés dans chaque année** (ajout) : casse la saison → p utile pour 12 mois. Le premier null ne peut pas tester 12 mois, puisqu'il conserve le profil intra-annuel.

**Mois calendaires exclus** (valides, c'est-à-dire ≥ 100 discours, moins de 5 années ; leur moyenne dépendrait d'un ou deux mois exceptionnels, comme le rappel d'août 2011 pendant les émeutes) : Communes (UK) : 8; Congrès (US) : aucun.

| source | cible | période attendue | pic trouvé (mois) | puissance LS | p (années permutées) | p (mois permutés dans l'année) | ACF au décalage | p (null adapté) |
|---|---|---|---|---|---|---|---|---|
| Communes (UK) | V | 12 mois | 11,906 | 0,058 | 0,352 | 0,002 | -0,025 | 0,002 |
| Communes (UK) | V | 24 mois | 23,899 | 0,005 | 0,968 | 0,909 | 0,063 | 0,968 |
| Communes (UK) | V | 48 mois | 46,631 | 0,010 | 0,418 | 0,459 | 0,063 | 0,418 |
| Communes (UK) | V | 60 mois | 54,078 | 0,003 | 0,925 | 0,975 | 0,131 | 0,925 |
| Communes (UK) | A | 12 mois | 11,828 | 0,043 | 0,019 | 0,027 | 0,074 | 0,027 |
| Communes (UK) | A | 24 mois | 22,488 | 0,019 | 0,158 | 0,334 | 0,081 | 0,158 |
| Communes (UK) | A | 48 mois | 52,588 | 0,002 | 0,935 | 0,990 | 0,006 | 0,935 |
| Communes (UK) | A | 60 mois | 65,992 | 0,002 | 0,908 | 0,987 | 0,031 | 0,908 |
| Communes (UK) | Vres | 12 mois | 11,906 | 0,069 | 0,266 | 0,000 | -0,003 | 0,000 |
| Communes (UK) | Vres | 24 mois | 23,742 | 0,004 | 0,971 | 0,905 | 0,076 | 0,971 |
| Communes (UK) | Vres | 48 mois | 46,396 | 0,008 | 0,537 | 0,522 | 0,079 | 0,537 |
| Communes (UK) | Vres | 60 mois | 65,365 | 0,003 | 0,909 | 0,959 | 0,149 | 0,909 |
| Communes (UK) | Ares | 12 mois | 11,828 | 0,041 | 0,014 | 0,028 | 0,063 | 0,028 |
| Communes (UK) | Ares | 24 mois | 22,488 | 0,018 | 0,111 | 0,394 | 0,070 | 0,111 |
| Communes (UK) | Ares | 48 mois | 49,375 | 0,001 | 0,988 | 0,996 | -0,020 | 0,988 |
| Communes (UK) | Ares | 60 mois | 54,078 | 0,000 | 0,998 | 0,999 | 0,015 | 0,998 |
| Congrès (US) | V | 12 mois | 11,985 | 0,062 | 0,443 | 0,000 | 0,119 | 0,000 |
| Congrès (US) | V | 24 mois | 23,821 | 0,029 | 0,094 | 0,921 | 0,305 | 0,094 |
| Congrès (US) | V | 48 mois | 43,417 | 0,027 | 0,107 | 0,060 | 0,257 | 0,107 |
| Congrès (US) | V | 60 mois | 60,976 | 0,006 | 0,851 | 0,178 | -0,052 | 0,851 |
| Congrès (US) | A | 12 mois | 11,985 | 0,096 | 0,955 | 0,000 | 0,103 | 0,000 |
| Congrès (US) | A | 24 mois | 22,253 | 0,003 | 0,976 | 0,978 | 0,162 | 0,976 |
| Congrès (US) | A | 48 mois | 50,550 | 0,004 | 0,869 | 0,826 | 0,048 | 0,869 |
| Congrès (US) | A | 60 mois | 54,078 | 0,003 | 0,944 | 0,479 | 0,005 | 0,944 |
| Congrès (US) | Vres | 12 mois | 11,985 | 0,059 | 0,468 | 0,002 | 0,131 | 0,002 |
| Congrès (US) | Vres | 24 mois | 23,821 | 0,025 | 0,178 | 0,964 | 0,294 | 0,178 |
| Congrès (US) | Vres | 48 mois | 43,496 | 0,024 | 0,127 | 0,083 | 0,252 | 0,127 |
| Congrès (US) | Vres | 60 mois | 61,368 | 0,005 | 0,901 | 0,177 | -0,057 | 0,901 |
| Congrès (US) | Ares | 12 mois | 12,063 | 0,094 | 0,702 | 0,000 | 0,082 | 0,000 |
| Congrès (US) | Ares | 24 mois | 22,253 | 0,007 | 0,756 | 0,702 | 0,161 | 0,756 |
| Congrès (US) | Ares | 48 mois | 43,261 | 0,006 | 0,730 | 0,559 | 0,041 | 0,730 |
| Congrès (US) | Ares | 60 mois | 54,078 | 0,003 | 0,917 | 0,342 | -0,024 | 0,917 |


## Lecture (p du null adapté : mois permutés pour 12 mois, années permutées sinon)

- Communes (UK), valence, 12 mois : pic à 11,9 mois, p = 0,002 → **confirmée** (résidu de composition : p = 0,000).
- Communes (UK), valence, 24 mois : pic à 23,9 mois, p = 0,968 → **non confirmée** (résidu de composition : p = 0,971).
- Communes (UK), valence, 48 mois : pic à 46,6 mois, p = 0,418 → **non confirmée** (résidu de composition : p = 0,537).
- Communes (UK), valence, 60 mois : pic à 54,1 mois, p = 0,925 → **non confirmée** (résidu de composition : p = 0,909).
- Communes (UK), arousal, 12 mois : pic à 11,8 mois, p = 0,027 → **confirmée** (résidu de composition : p = 0,028).
- Communes (UK), arousal, 24 mois : pic à 22,5 mois, p = 0,158 → **non confirmée** (résidu de composition : p = 0,111).
- Communes (UK), arousal, 48 mois : pic à 52,6 mois, p = 0,935 → **non confirmée** (résidu de composition : p = 0,988).
- Communes (UK), arousal, 60 mois : pic à 66,0 mois, p = 0,908 → **non confirmée** (résidu de composition : p = 0,998).
- Congrès (US), valence, 12 mois : pic à 12,0 mois, p = 0,000 → **confirmée** (résidu de composition : p = 0,002).
- Congrès (US), valence, 24 mois : pic à 23,8 mois, p = 0,094 → **non confirmée** (résidu de composition : p = 0,178).
- Congrès (US), valence, 48 mois : pic à 43,4 mois, p = 0,107 → **non confirmée** (résidu de composition : p = 0,127).
- Congrès (US), valence, 60 mois : pic à 61,0 mois, p = 0,851 → **non confirmée** (résidu de composition : p = 0,901).
- Congrès (US), arousal, 12 mois : pic à 12,0 mois, p = 0,000 → **confirmée** (résidu de composition : p = 0,000).
- Congrès (US), arousal, 24 mois : pic à 22,3 mois, p = 0,976 → **non confirmée** (résidu de composition : p = 0,756).
- Congrès (US), arousal, 48 mois : pic à 50,6 mois, p = 0,869 → **non confirmée** (résidu de composition : p = 0,730).
- Congrès (US), arousal, 60 mois : pic à 54,1 mois, p = 0,944 → **non confirmée** (résidu de composition : p = 0,917).

## Profil saisonnier

Écart moyen à la tendance par mois calendaire (IC 95 % bootstrap sur les années) et nombre de discours par mois calendaire : voir `seasonal_profile.csv` et les figures. **Prudence** : une saisonnalité de V/A peut venir du **calendrier des sujets** (budget, fin de session, débats de rentrée) et du **calendrier des séances** (août vide, rentrée chargée), pas d'une « humeur » saisonnière.

- Communes (UK), valence : maximum en juillet (0,0013), minimum en février (-0,0011) ; amplitude 0,0024.
- Communes (UK), arousal : maximum en septembre (0,0008), minimum en janvier (-0,0005) ; amplitude 0,0013.
- Congrès (US), valence : maximum en novembre (0,0065), minimum en juillet (-0,0058) ; amplitude 0,0123.
- Congrès (US), arousal : maximum en janvier (0,0021), minimum en août (-0,0029) ; amplitude 0,0050.
- Au Congrès, la valence est la plus basse en été (juillet, mois le plus chargé : lois de finances, amendements) et la plus haute en novembre–décembre (fin de session : hommages et adieux, cf. étape 3). Le profil suit donc le **calendrier des tâches** législatives.


## Figures

- [fig_periodogram_uk_V.png](fig_periodogram_uk_V.png)
- [fig_periodogram_uk_A.png](fig_periodogram_uk_A.png)
- [fig_seasonal_uk.png](fig_seasonal_uk.png)
- [fig_periodogram_us_V.png](fig_periodogram_us_V.png)
- [fig_periodogram_us_A.png](fig_periodogram_us_A.png)
- [fig_seasonal_us.png](fig_seasonal_us.png)

## Limites

- Séries de 25 à 31 ans : un cycle de 60 mois n'est observé que 5 à 6 fois, la puissance est faible.
- Les cycles de 24 et 48 mois aux États-Unis coïncident avec les élections : un pic à 24 mois peut être l'effet des mois minces d'octobre-novembre les années électorales (calendrier des séances), pas du ton.
- Le null « années permutées » suppose les années échangeables ; une tendance mal retirée peut créer de la puissance aux longues périodes.
