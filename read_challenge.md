# Brief challenge Hi!ckathon 2026 — dataset & tâche

> Document de contexte destiné à être transmis à un LLM pour une discussion parallèle.
> Il décrit uniquement ce qui a été vérifié dans les fichiers et les PDF présents dans `/home/james/Downloads/hackathon`.
> Les points non résolus sont listés en fin de document.

## TL;DR pour un LLM

- Tâche : prédire deux scores continus par discours parlementaire, **valence** et **arousal**.
- Train/test : 869 896 / 372 812 lignes, 4 parlements équilibrés, 214 features numériques.
- **Aucun label d'entraînement** n'est fourni : seulement des proxies lexicaux `nrc_V_*`, `nrc_A_*`, `nrc_D_*` et `ctx_*`.
- `y_test_zero.csv` est un template de soumission rempli de zéros, avec les colonnes `id`, `valence_chunks_weighted_mean`, `arousal_chunks_weighted_mean`.
- `sample_x_test.csv` est un échantillon du **train**, pas du test.
- Métrique du leaderboard non documentée localement ; modèles pré-entraînés et AutoML interdits.

## Contexte

Le Hi!ckathon 2026 porte sur le thème **« IA & démocratie »**. La tâche data science est de **prédire l'émotionalité de discours parlementaires**, c'est-à-dire deux indices continus :

- **Valence** : plutôt positif ↔ plutôt négatif ;
- **Arousal** : plutôt calme ↔ plutôt intense / activé.

Les discours viennent de 4 parlements : **Assemblée nationale, Sénat, UK House of Commons, US Congress**. Un fichier italien est fourni pour les comparaisons internationales.

---

## 1. Les fichiers et leurs rôles

| Fichier | Lignes | Colonnes | Rôle |
|---|---:|---:|---|
| `x_train_final.csv` | 869 896 | 218 | Données d'entraînement : texte + features, **mais aucun label** |
| `x_test_final.csv` | 372 812 | 218 | Données à prédire : même schéma que le train |
| `y_test_zero.csv` | 372 812 | 3 | **Template de soumission** : `id` + 2 cibles remplies de `0` |
| `sample_x_test.csv` / `.xlsx` | 10 000 | 218 | Échantillon de 10 000 lignes pour tester le code, **tiré du train** |
| `x_Italia.csv` | 438 394 | 216 | Discours italiens, sans `id` ni `source`, pour analyse comparative |
| `Features_dictionary_EN_FR.xlsx` | — | — | Dictionnaire des variables, en anglais et français |
| `dictionnaire_thematiques_parlement.xlsx` | — | — | 10 thèmes avec mots-clés FR/EN/IT pour les analyses sociétales |
| PDF / docx | — | — | Règlement, opening, consignes de livrables, lien Google Drive |

### Détail important sur les IDs

- `x_train_final.csv` : `id` de **0 à 869 895**
- `x_test_final.csv` : `id` de **869 896 à 1 242 707**
- `y_test_zero.csv` : les mêmes 372 812 IDs que `x_test_final.csv`, **dans le même ordre**
- `sample_x_test.csv` : IDs entre **31 et 869 721**, donc bien un échantillon du **train**, malgré son nom. Il correspond à 10 000 lignes du train, à quelques différences de formatage floats près.

> Ne soumettez pas de prédictions sur `sample_x_test.csv` : ce n'est pas le vrai test set.

---

## 2. Format des CSV principaux

`x_train_final.csv` et `x_test_final.csv` ont exactement le même schéma :

```text
id, clean_text, date, source, <214 features numériques>
```

### Métadonnées

| Colonne | Description |
|---|---|
| `id` | Identifiant unique de la ligne |
| `clean_text` | Texte nettoyé du discours, dans sa langue d'origine |
| `date` | Date du discours, par exemple `2007-10-23` |
| `source` | `assemblee`, `senat`, `uk_commons`, `us_congress` |

Les splits sont équilibrés par source :

- Train : 217 474 discours par source × 4
- Test : 93 203 discours par source × 4

Les dates couvrent environ **1988 → 2026**.

`x_Italia.csv` contient `clean_text`, `date` et les mêmes 214 features, mais **ni `id` ni `source`**.

---

## 3. Les 214 features fournies

Le dictionnaire décrit **342 variables**, mais les CSV n'en contiennent que **214**. Elles se regroupent en 6 familles présentes :

| Famille | Nb | Contenu |
|---|---:|---|
| **A** | 29 | Longueur, complexité, ponctuation, marqueurs de style sur le texte original |
| **B** | 32 | Statistiques du lexique **NRC VAD** sur le texte anglais : valence, arousal, dominance, quantiles, couverture |
| **D** | 50 | Moyenne des 50 dimensions d'un embedding **GloVe** du texte anglais |
| **F** | 37 | Marqueurs linguistiques dans la langue d'origine : pronoms, négation, obligation, incertitude, applaudissements, interruptions, etc. |
| **G** | 38 | Les mêmes types de marqueurs calculés sur le texte anglais |
| **H** | 28 | Features contextuelles : mots négatifs à fort arousal, portée de la négation, intensificateurs, contexte avant `!` / après `?`, etc. |

Les 128 variables manquantes dans les CSV sont les familles :

- **E** : 64 composantes `tfidf_svd_XX` à partir de TF-IDF mots ;
- **I** : 64 composantes `char_tfidf_svd_XX` à partir de TF-IDF de caractères.

Elles sont décrites dans le dictionnaire mais pas livrées dans les fichiers présents.

### Remarque sur la langue

Vous ne recevez que `clean_text` en langue originale. Pour les features `nrc_*`, `glove_*`, `en_*` et une partie de `ctx_*`, le dictionnaire indique qu'elles ont été calculées sur une **version anglaise** du discours, traduite si nécessaire. Cette version traduite n'est pas fournie directement.

---

## 4. La cible à prédire

Le template `y_test_zero.csv` contient :

```text
id,valence_chunks_weighted_mean,arousal_chunks_weighted_mean
```

Les valeurs sont actuellement toutes à `0` : ce sont des **placeholders**, pas des vraies étiquettes.

Le nom suggère que la cible est une **moyenne pondérée par chunks** : le discours est découpé en segments, un score de valence/arousal est obtenu par segment, puis agrégé en un score unique par discours. Les échelles du lexique NRC étant en `[0, 1]`, les cibles sont probablement continues sur cette plage, mais la distribution réelle n'est pas visible.

> **Point majeur** : il n'y a aucun `y_train` dans les fichiers fournis. `x_train_final.csv` ne contient que des features, pas de valence/arousal observés. Il faudra donc clarifier avec les organisateurs comment superviser l'entraînement, ou construire des pseudo-labels à partir des features NRC (`nrc_V_mean`, `nrc_A_mean`, etc.).

---

## 5. Ce qu'il faut réaliser

### Tâche principale — leaderboard

1. Entraîner un modèle qui prédit l'émotionalité des discours.
2. Générer un CSV au format de `y_test_zero.csv`.
3. Soumettre les prédictions sur la plateforme HFactory.
4. Monter dans le leaderboard ; le **meilleur score** donne le prix « Best score ».

Les slides d'ouverture mentionnent surtout la **valence** comme cible de soumission (« *Submit your predictions of speech Valence …* »), mais le template contient **valence et arousal**. À vérifier sur la plateforme : le plus sûr est de remplir les deux colonnes du template.

### Métrique

Le règlement dit explicitement que la métrique du leaderboard est **communiquée au démarrage du concours**. Elle n'apparaît dans aucun des fichiers locaux. Il faut donc la récupérer sur HFactory / Discord / consignes orales.

### Contraintes techniques

- Python uniquement : `.py` ou `.ipynb`
- Modèles pré-entraînés interdits
- AutoML interdit : AutoGluon, H2O AutoML, auto-sklearn, FLAML, TPOT…
- Pas d'API payante ni de GPU personnel
- Maximum **10 soumissions** au leaderboard
- Le code doit être exécutable en direct sur **10 000 lignes** — d'où `sample_x_test.csv`
- Interdiction de reconstituer les labels de test ou de réidentifier les personnes

### Autres livrables

En plus du modèle et des prédictions :

- **Article scientifique** : 2 pages
- **White Book** : 1 page d'insights sociétaux
- **Page web** : par exemple GitHub Pages
- **Vidéo de pitch** : 3 minutes, pour les 12 finalistes

Les 10 thèmes du dictionnaire (`Économie & emploi`, `Retraites`, `Immigration`, `Climat`, `Numérique & IA`, etc.) servent à répondre à une question sociétale, par exemple : *où l'émotionalité augmente-t-elle, au-delà de ce que le thème explique ?*

---

## 6. Questions ouvertes à discuter avec un LLM

Ces points sont ceux sur lesquels l'aide d'un LLM tiers est la plus utile.

1. **Où sont les labels d'entraînement ?** Aucun `y_train` n'est présent.
2. **La métrique exacte du leaderboard** : RMSE, corrélation, CCC, moyenne des deux cibles ?
3. **Faut-il soumettre valence seule ou valence + arousal ?** Le slide dit valence, le template contient les deux.
4. **Le guide notebook mentionné dans les slides** n'est pas dans le dossier local ; il peut contenir la procédure de chargement et peut-être la définition des cibles.
