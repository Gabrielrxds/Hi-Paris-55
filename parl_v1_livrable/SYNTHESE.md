# parl_v1 — Synthèse : V/A des parlements dans le temps, élections, anomalies, limites de NRC

> **V/A selon notre modèle.** Tous les chiffres sont des **prédictions** de notre modèle (TabM entraîné sur EmoBank, chaîne de la soumission valence 0,60 / arousal 0,72), appliquées aux 1 242 708 discours de x_train + x_test. Ce ne sont pas des étiquettes humaines. Chaque résultat est donné **en brut** et **en résidu de composition** (après retrait de la longueur et de la part de phrases « ! » / « ? »). Les doublons (formules répétées) sont exclus par défaut.

## Les résultats les plus solides

| # | Résultat | Chiffre | Niveau de preuve |
|---|---|---|---|
| 1 | **Les deux parlements anglophones deviennent plus « positifs » et plus « activés » selon le modèle**, et la tendance subsiste en résidu de composition | Congrès : valence +0,0068 par décennie (+0,016 entre les 5 premières et les 5 dernières années, soit environ 0,35 σ par discours) ; Communes : V +0,0030, A +0,0030, avec une accélération de l'arousal après 2010. p (HAC) < 0,001 partout, en brut et en résidu ; identique avec doublons (corrélation des séries ≥ 0,99) | Descriptif, robuste à la composition et aux doublons ([report_series.md](report_series.md)) |
| 2 | **Communes : V et A montent au moment de l'élection**, mais il s'agit de la **rentrée du nouveau Parlement**, pas de la campagne : la Chambre est dissoute 3 à 6 semaines avant le scrutin | Fenêtre [0, +2] mois : V +0,0027 (≈ 1 σ du résidu STL), p placebo < 0,001 ; A +0,0013, p = 0,002 ; même chose en résidu. Mots distinctifs : « budget », « previous government », « election ». L'effet reste aux 4/5 hors premiers discours et félicitations | **Placebo significatif + appuyé par le texte** ([report_elections.md](report_elections.md)) |
| 3 | **Les grands chocs se lisent dans les séries mensuelles** | 138 mois anormaux (\|z\| > 3), dont 73 appuyés par les mots : 11-Septembre (arousal US z = +9,1, valence z = −3,2), shutdown de nov. 1995 (V z = −10,9), destitutions de Clinton (V z = −11,9) et de Trump, 6 janvier, émeutes de 2011 (V UK z = −16), Skripal, libération de Mandela | **Appuyé par le texte** pour 73 mois ([report_anomalies.md](report_anomalies.md)) |
| 4 | **Une partie des anomalies vient du genre de discours, pas de l'humeur** | 44 mois sur 138 relèvent du genre ou de la procédure : la plupart des pics positifs du Congrès sont des mois minces de fin de session (hommages, adieux, scouts) ; la plupart des creux sont des mois d'amendements (« Mr. Chairman ») | Appuyé par le texte ; c'est un effet de composition que la correction longueur / ponctuation ne retire pas |
| 5 | **Saisonnalité de 12 mois confirmée** dans les deux parlements ; **aucun cycle de 24, 48 ou 60 mois** | 12 mois : p ≤ 0,03 (Communes) et p < 0,001 (Congrès), aussi en résidu. 24, 48 et 60 mois : tous p > 0,09. Au Congrès, valence au plus bas en juillet (lois de finances) et au plus haut en novembre–décembre (hommages de fin de session) | Test par permutation, mais cause probable : le **calendrier des tâches** ([report_periodicity.md](report_periodicity.md)) |
| 6 | **NRC et le modèle s'accordent en valence, pas en arousal** ; le lexique a des biais structurels | Spearman NRC / modèle : valence 0,64–0,73, arousal 0,32–0,34. « will » (lu comme le nom « volonté ») est le 3e contributeur positif des Communes ; « will not » vaut −0,65 et rend très négatif chaque refus poli | Démonstration chiffrée + 10 exemples ([report_nrc.md](report_nrc.md), [nrc_examples.md](nrc_examples.md)) |
| 7 | **L'arousal français est surtout le « ! » des transcriptions** | La composition explique 86–88 % de la variance de l'arousal FR, contre 21–29 % en anglais ; « ! » dans 24–25 % des discours FR, 0,2–0,3 % des discours EN | Descriptif ([report_eda.md](report_eda.md)) |

## Ce qui ne tient pas

- **« Les formules protocolaires gonflent la valence lexicale des Communes »** : infirmé dans sa forme simple. Les Communes sont lexicalement **moins** positives que le Congrès (−0,19 σ, et −0,32 σ pour le modèle). Retirer les formules réduit l'écart NRC de 66 % (−0,19 → −0,07 σ), surtout parce que le **Congrès** profite de « yield », « gentleman », « speaker ». L'abréviation « hon. » n'est pas dans le lexique.
- **Effet des élections américaines** : rien de significatif, ni pour les présidentielles, ni pour les mi-mandats, ni pour les deux réunies (meilleur p = 0,057, présidentielles, V [0, +2]).
- **Cycles électoraux de 24 et 48 mois, cycle de 60 mois des Communes** : non confirmés.
- **Repères historiques attendus** : le COVID (mars–avril 2020, US) et le référendum sur le Brexit (juin 2016) ne sortent **pas** comme anomalies (le mois de juillet 2016 sort, avec Trident et le statut des Européens). La guerre d'Irak sort au Congrès (mars 2003, A z = +4,3), pas aux Communes. La crise financière sort aux Communes (oct. 2008), mais avec une valence **en hausse** (« stability », sauvetage, nouveaux ministres).
- **Lire le pic électoral britannique comme un effet de campagne** : le mois 0 ne contient que des discours d'après le scrutin.

## Pourquoi l'anglais seul pour les analyses (sauf l'EDA)

- **Valence EN validée sur de vrais discours** : sur HanDeSeT (1 251 discours des Communes, labels humains, proxy de ton), l'AUC de la chaîne 0,60 est de **0,618** (0,602 pour le témoin TabM 214 ; CLAUDE.md § 7.14 et 7.20). C'est faible, mais au-dessus du hasard et mesuré sur des discours parlementaires.
- **Le français n'a aucune validation** : 148 des 214 variables (NRC, GloVe, `en_*`, une partie de `ctx_*`) sont calculées sur une **traduction anglaise non fournie** ; les 44 variables EMO FR sont estimées (route A : R² médian 0,67 ; corrélation entre routes A et B : 0,79, § 7.18) ; aucun label FR n'existe.
- **L'arousal FR est dominé par la ponctuation** (R² de la composition 0,87, contre 0,21–0,29 en anglais).
- **Réserve sur l'arousal anglais lui-même** : il n'a pas de validation externe sur des discours. Sur EmoBank repondéré pour ressembler aux discours anglais, sa CCC n'est que de **0,28**, contre 0,75 pour les discours français (§ 7.21). Les résultats d'arousal anglais sont donc moins sûrs que ceux de valence.

## Limites générales

- **Prédictions, pas étiquettes** : une tendance ou une anomalie peut venir d'un changement de vocabulaire (sujet, dérive lexicale) auquel le modèle réagit, sans changement de ton.
- **Composition** : la correction ne retire que la longueur et la ponctuation, pas le **genre** de discours (hommages, procédure, questions), qui explique une bonne part des anomalies et de la saisonnalité.
- **Échantillon** : x_train + x_test est un tirage de 310 677 discours par parlement, selon une règle inconnue. Les volumes par mois ne sont pas les volumes réels, et certains mois (août, campagne) sont minces ou vides.
- **Tests multiples** : 32 tests électoraux, 64 tests de périodicité et environ 1 450 mois examinés pour les anomalies, sans correction globale. Les effets retenus ici ont p < 0,001, ou bien sont appuyés par le texte.
- **Petits effets absolus** : les écarts entre périodes sont de l'ordre de 0,003 à 0,02 sur l'échelle 0–1, à comparer à un écart-type par discours de 0,045 en valence. Ils sont lisibles parce que les moyennes portent sur des milliers de discours.

## Reproductibilité

Python : `teammate_tabm/.venv/Scripts/python` (torch 2.8.0+cu128 ; ajout de `statsmodels` 0.15 pour la STL). Variable d'environnement : `PYTHONIOENCODING=utf-8`. Code dans `src/parl_*.py` ; aucun script existant n'est modifié.

| Étape | Commande | Temps |
|---|---|---|
| 0 | `python src/parl_predict.py check` (xtest2000 : identique bit à bit à la soumission) | 13 s |
| 0 | `python src/parl_predict.py train` puis `merge` (x_train, 18 morceaux de 50 000 lignes, reprise possible) | 31 min |
| 0 | `python src/parl_table.py extract`, puis `build`, puis `dups` | 41 s + 5 s + 2 s |
| 1 | `python src/parl_series.py` | 21 s |
| 2 | `python src/parl_elections.py`, puis `python src/parl_elections_text.py` | 4 s + 20 s |
| 3 | `python src/parl_anomalies.py detect`, puis `python src/parl_anomaly_attribution.py` (attribution écrite à la main après lecture de `anomalies_raw.md`), puis `python src/parl_anomalies.py report` | 116 s + 1 s + 60 s |
| 4 | `python src/parl_periodicity.py` | 4–5 min |
| 5 | `python src/parl_nrc.py run`, puis `python src/parl_nrc.py examples` (choix à la main dans `nrc_examples_choice.json`) | 25 s |
| 6 | `python src/parl_eda.py` | 50 s |

Données intermédiaires : `outputs/parl_v1/data/` (speeches.parquet, pred_train.parquet, textes par parlement, environ 0,3 Go ; non redistribuables, car elles contiennent les textes). Avancement : [progress.md](progress.md).
