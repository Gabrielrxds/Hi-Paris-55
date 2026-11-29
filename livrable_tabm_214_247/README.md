# TabM retenu : arousal 214 Optuna et valence Yelp 247 FR/EN

Ce dossier permet de lancer l'inférence avec les poids retenus, de reconstruire
les 33 scores auxiliaires, d'augmenter des datasets disposant des 214 features
d'origine et de réentraîner les modèles. Il fonctionne après déplacement du
dossier entier : aucun import ni fichier du projet parent n'est nécessaire.

| Sortie | Entrées | Modèles moyennés | Loss d'entraînement |
| --- | --- | --- | --- |
| Arousal | 214 features d'origine | 5 plis × seeds 42, 17, 73 = 15 TabM | 0,25 MSE + 0,75 (1 − CCC) |
| Valence EN | 214 dont NRC enrichi + 28 GoEmotions + 5 Yelp | 3 TabM réentraînés sur tout le train | 1 − CCC |
| Valence FR | 214 d'origine + 28 GoEmotions FR + 5 Yelp FR | 3 TabM compatibles réentraînés sur tout le train | 1 − CCC |

La valence correspond à la version `submission_tabm_yelp_247_valence_fr_en.csv`
qui avait obtenu environ **0,65** sur la plateforme, selon le score communiqué.
L'arousal correspond à `submission_tabm_optuna_214.csv`.
**Le CSV produit associe ces deux colonnes.** L'ancienne soumission Yelp avait
une autre provenance pour sa colonne arousal ; elle n'est pas recopiée ici.
Les ajouts Civil Comments/DynaSent, les essais arousal ultérieurs et le CNN
ne font pas partie de cette livraison.

## Installation

Environnement de référence : **Python 3.13.5, CPU, quatre threads**. Les versions
des dépendances sont fixées dans `requirements.txt`. Depuis ce dossier :

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe run.py verify
```

Les commandes suivantes utilisent `python` pour alléger la lecture ; utiliser
le Python du venv, ou activer celui-ci. TabM 0.0.3 et rtdl-num-embeddings 0.0.12
sont inclus dans `vendor/`, avec leurs licences Apache 2.0. Aucun modèle ni
dataset n'est téléchargé à l'exécution. L'installation des dépendances requiert
un accès à leur dépôt si elles ne sont pas déjà disponibles.

## Inférence et CSV de soumission

Entrée CSV ou Parquet, **une ligne par texte**, avec :

- `id` unique, lu comme chaîne pour conserver les éventuels zéros initiaux ;
- `clean_text` dans la langue native du texte ;
- les **214 features d'origine**, dans le schéma `features_minimal/feature_names.json` ;
- `language` contenant `en`/`fr`, ou `source` avec les valeurs du challenge.

Routage du challenge : `assemblee`, `senat` → FR ; `uk_commons`, `us_congress` → EN.
Pour un dataset monolingue sans colonne de langue, ajouter `--language en` ou
`--language fr`. Une langue inconnue est refusée. Les labels éventuels ne sont
jamais utilisés par l'inférence.

```powershell
python run.py predict --input examples/input214.parquet --template examples/template.csv --output sortie_exemple.csv

python run.py predict --input "CHEMIN/x_test_final.csv" --template "CHEMIN/y_test_zero.csv" --output submission_tabm_valence247_arousal214.csv
```

La sortie contient exactement `id`, `valence_chunks_weighted_mean`,
`arousal_chunks_weighted_mean`. Avec `--template`, sa couverture d'identifiants
doit être exactement celle de l'entrée et son ordre est respecté. Sans template,
l'ordre de l'entrée est conservé. Le fichier JSON voisin rapporte les empreintes,
le nombre de lignes et les plages de prédiction.

Les features sont traitées par blocs de 4 096 lignes, réglables avec
`--batch-size`. La progression s'affiche après chaque bloc : lignes traitées,
débit et temps écoulé. Avec un template ou une entrée Parquet, le nombre total
est connu : pourcentage et estimation du temps restant sont également affichés.
Pour un CSV sans template, le total reste inconnu afin d'éviter une lecture
supplémentaire du dataset. Le chargement des modèles et l'écriture finale sont
signalés séparément. Seuls les identifiants et les deux prédictions finales sont
accumulés pour l'alignement. Aucun ajustement sur le test, aucune traduction et
aucun réentraînement ne sont effectués pendant cette commande. Les sorties
sont sans clipping, comme les modèles de référence ; `--clip` active explicitement
une limitation à [0, 1]. Les cibles d'entraînement utilisent déjà l'échelle [0, 1].

**Attention au contrat des 214 colonnes :** les noms seuls ne permettent pas de
distinguer NRC original et NRC enrichi. Fournir les features originales du
challenge ou celles de `extract214`, pas un ancien export déjà enrichi pour la
valence. Le script prépare lui-même la variante anglaise. Une table augmentée
`valence247.parquet` ne remplace donc pas l'entrée originale de `predict`.

## Augmenter un dataset

```powershell
python run.py augment --input dataset214.parquet --output datasets_augmente
# Pour un corpus anglais sans colonne de langue : ajouter --language en.
```

Deux fichiers sont produits, en conservant les métadonnées et les targets :

- `arousal214.parquet` : les 214 valeurs originales ;
- `valence247.parquet` : les 247 colonnes compatibles avec la langue de chaque ligne.

Cette séparation conserve les valeurs NRC nécessaires à l'arousal. Pour EN,
seules les **60 colonnes `nrc_*`/`ctx_*`** sont recalculées avec le lexique enrichi ;
les 154 autres features sont conservées. Pour FR, les 214 valeurs sont conservées.
Les 33 scores sont recalculés à partir du texte natif. Ils concernent le texte
entier, sans ajout de statistiques de fenêtres.

Pour partir de textes **anglais** bruts (`id`, `clean_text`), le calcul des 214
features originales et ses ressources sont également inclus :

```powershell
python run.py extract214 --input textes_anglais.csv --output dataset214.parquet
python run.py augment --input dataset214.parquet --language en --output dataset247
```

L'extracteur combine statistiques de surface, marqueurs lexicaux/contextuels,
lexique NRC-VAD et moyenne GloVe 6B 50d. Le fichier GloVe est inclus pour rendre
cette étape autonome. Une première lecture collecte son vocabulaire utile.
**Cet extracteur brut est anglais.** Pour du français, le chemin livré attend
les 214 features déjà fournies par le challenge ; il ajoute les scores français.
Il ne recrée pas la chaîne de traduction/prétraitement historique qui a produit
les features françaises d'origine.

## Reconstruire les modèles

Les données préparées et les paramètres sélectionnés sont inclus. La procédure
de reproduction réentraîne les modèles gagnants à partir de zéro ; elle ne relance
pas toute la recherche Optuna ni la sélection historique des hyperparamètres de
distillation. Les poids livrés restent dans `models/`, les nouveaux vont par
défaut dans `models_retrained/`.

```powershell
# 1. Réentraîner les deux enseignants EN, puis leurs deux élèves FR.
python run.py train-aux --models models_retrained

# 2. Reconstruire les 15 réseaux arousal et les 6 réseaux valence.
python run.py train-tabm --models models_retrained

# 3. Utiliser les nouveaux poids et les nouveaux encodeurs ensemble.
python run.py predict --models models_retrained --input "CHEMIN/x_test_final.csv" --template "CHEMIN/y_test_zero.csv" --output submission_retrained.csv
```

Étapes séparées possibles : `train-aux --stage go-en`, `yelp-en`, `go-fr`,
`yelp-fr`, dans cet ordre de dépendances et avec le même `--models`.
Les élèves chargent l'enseignant présent dans ce répertoire. Pour ne réentraîner
que TabM avec les encodeurs fournis :

```powershell
New-Item -ItemType Directory -Force models_retrained
Copy-Item models/encoders models_retrained/encoders -Recurse
python run.py train-tabm --models models_retrained
```

`train-tabm --target arousal` ou `--target valence` restreint la cible.
`--seed 42 --fold 0` sélectionne un modèle arousal ; `--seed 17 --route en`
sélectionne un modèle valence. Un répertoire partiellement entraîné n'est pas
accepté pour l'inférence : les 21 réseaux sont requis.

Conserver quatre threads et les versions fixées pour la reproduction numérique.
Le classifieur Yelp constitue l'étape la plus lourde : son entraînement initial
sur 200 000 avis a pris environ neuf minutes CPU dans l'environnement d'origine.
Les durées et la mémoire dépendent de la machine ; les matrices TF-IDF restent
creuses. Aucun GPU n'est nécessaire.

### Les 28 scores GoEmotions

L'enseignant est une union TF-IDF de mots 1–2 grammes (50 000 dimensions maximum)
et de caractères `char_wb` 3–5 grammes (30 000), suivie de **28 régressions
logistiques indépendantes** (`C=4`, `liblinear`, 300 itérations maximum, seed 42).
Il est appris sur 43 051 textes GoEmotions conservés après dédoublonnage et
exclusion des textes communs au train EmoBank. Les 5 372 lignes dev ne sont pas
ajoutées à son entraînement. Les 28 catégories incluent `neutral` et sont
multilabels : leurs scores ne somment pas à un. Leur ordre figure dans
`config/emotions.txt` et `config/features247.json`.

La projection SVD de l'encodeur historique est reconstruite pour conserver son
format ; ses composantes ne sont pas des entrées des modèles retenus.

### Les 5 scores Yelp

Le second enseignant emploie la même architecture TF-IDF et cinq régressions
logistiques binaires, une par note 1–5 étoiles. Ses cinq probabilités positives
sont ensuite normalisées pour sommer à un. Entraînement sur **200 000 avis**, soit
40 000 par classe, échantillonnés avec seed 20261129 ; 25 000 autres avis sont
réservés au dev. Les doublons et les recouvrements avec EmoBank, le corpus
parallèle et le test Yelp officiel sont exclus. Les paramètres ne sont pas
choisis sur le dev Yelp. Les étoiles sont des labels de satisfaction, pas des
annotations directes de valence/arousal.

### Transfert vers le français

Les enseignants produisent leurs scores sur la partie anglaise de **52 751
paires FR/EN** : 48 899 Europarl et 3 852 XED. Les partitions par groupes contiennent
42 218 paires train, 5 351 dev et 5 182 test. Europarl apporte le domaine politique ;
XED apporte des sous-titres. Les labels émotionnels humains XED ne servent pas à
l'apprentissage des élèves. Les doublons et recouvrements sont filtrés ; les
groupes correspondent à des blocs de 2 000 lignes Europarl et à des films XED.

Chaque élève utilise TF-IDF FR mots (40 000) + caractères (20 000) et une Ridge
`lsqr`, tolérance 1e-4, maximum 150 itérations. Les sources sont pondérées pour
contribuer à parts égales. Paramètres retenus sur la fidélité aux enseignants en
dev : GoEmotions `alpha=0.1`, régression des marges/logits puis sigmoid ; Yelp
`alpha=1.0`, régression des log-probabilités centrées puis softmax. Les élèves
finaux sont ajustés sur les **47 569 paires train+dev**, sans les 5 182 paires test.
Les paramètres de sélection retenus sont fixés dans la reproduction.

Il s'agit de transférer **les 33 scores auxiliaires**. Aucun régresseur TabM n'est
entraîné sur des targets françaises de valence ou d'arousal. Les deux branches
de valence apprennent sur les mêmes **8 062 textes anglais annotés d'EmoBank**,
avec les scores des enseignants anglais. La branche appelée « FR compatible »
conserve le NRC original pendant cet apprentissage ; la branche EN emploie le NRC
enrichi. À l'inférence FR, les élèves fournissent les 33 scores sur le texte français.

### Régression TabM et reproduction des entraînements retenus

Le train EmoBank contient 102 groupes : les documents reliés par des textes
dupliqués sont réunis. La validation historique utilise cinq plis par groupes,
avec un sous-ensemble documentaire interne pour l'early stopping, patience 15.
Les indices exacts sont dans `config/folds.json`. Chaque membre interne TabM
contribue à la loss ; ses huit prédictions sont moyennées à l'inférence.

| Paramètre | Arousal 214 | Valence 247 |
| --- | --- | --- |
| Blocs / largeur / membres | 3 / 64 / 8 | 3 / 96 / 8 |
| Dropout | 0,1 | 0,2 |
| Learning rate AdamW | 0,00047304900827403344 | 0,0007481533138752128 |
| Weight decay | 0,020028387573425156 | 0,0004905767650300285 |
| Taille de batch nominale | 1 024 | 1 024 |

Les entrées sont standardisées, les cibles centrées/réduites, exclusivement sur
les lignes d'entraînement du modèle concerné. Les calculs réseau utilisent float32.
Les batches équilibrés évitent un singleton final et les gradients sont limités
à une norme de 5. Seeds 42, 17 et 73, poids égaux.

Pour l'arousal, le candidat Optuna retenu est `6396502c0bbe838b` (trial sélectionné
7, après confirmation multi-seeds). Les 15 poids sont ceux des entraînements
sur les cinq plis externes, pas des refits sur tout le corpus. Pour la valence,
chaque seed est réentraînée sur les 8 062 lignes à la médiane des cinq durées
internes : EN seeds 17/42/73 = 45/46/62 epochs ; FR compatible = 63/53/64 epochs.
`config/training_plan.json` contient toutes les durées et architectures.
La commande `train-tabm` rejoue ces durées déjà sélectionnées. Le plan s'applique
au corpus canonique livré ; il ne constitue pas une procédure de sélection
automatique pour un nouveau dataset annoté.

Repères historiques, **CCC** : arousal 214 OOF = 0,486518 ; valence Yelp 247 EN
OOF = 0,669942 et test EmoBank officiel = 0,667980. Ces mesures anglaises ne sont
pas une évaluation française. Le score public communiqué pour la valence est
arrondi à 0,65. Les traces sources sont dans `provenance/`.

## Contenu et contrôles

```text
run.py                 commandes d'extraction, augmentation, train et prédiction
pipeline/              implémentation autonome
features_minimal/      extracteur, encodeurs et ressources lexicales/GloVe
vendor/                TabM officiel et rtdl-num-embeddings, avec licences
models/                4 encodeurs, 21 checkpoints et registre relatif
data/                  EmoBank train214, GoEmotions nettoyé, Yelp échantillonné,
                       paires FR/EN et leurs partitions
config/                schémas, catégories, plis et plan d'entraînement retenu
examples/              32 textes des quatre sources et sorties historiques attendues
provenance/            sources, paramètres et mesures des expériences d'origine
SHA256.json            empreintes des fichiers livrés
```

Le test complet du challenge, les archives brutes et les caches des autres essais
sont laissés dans le projet d'origine. Les sous-ensembles préparés suffisent au
réentraînement ; les URL, révisions et empreintes de leurs sources sont conservées
pour retracer leur origine. Références : [GoEmotions](https://github.com/google-research/google-research/tree/master/goemotions),
[Yelp Review Full](https://huggingface.co/datasets/Yelp/yelp_review_full),
[Europarl v7](https://www.statmt.org/europarl/),
[XED](https://github.com/Helsinki-NLP/XED),
[EmoBank](https://github.com/JULIELab/EmoBank),
[NRC-VAD](https://saifmohammad.com/WebPages/nrc-vad.html),
[GloVe](https://nlp.stanford.edu/projects/glove/).

`python run.py verify` contrôle les empreintes et compare les deux sorties aux
colonnes des soumissions historiques sur l'exemple FR/EN (tolérance absolue 2e-7).
Le contrôle concerne les poids fournis ; une expérience dans `models_retrained/`
produit naturellement d'autres empreintes. `provenance/delivery_checks.json`
décrit également les vérifications réalisées lors de cette livraison.
Les tests de routage, de préservation des features et de prédiction par blocs
s'exécutent avec `python -m unittest test_pipeline -v`.

## Inférence demandée : les 10 000 premières lignes

`train.csv` contient les 10 000 premières observations de
`Hi!ckathon-Challenge/x_train_final.csv`, identifiants 0 à 9999, dans leur ordre
d'origine. Elles proviennent toutes de `assemblee` (français). Le fichier
conserve `id`, `clean_text`, les métadonnées et les 214 features originales.
La sélection est tracée dans `provenance/train_10000.json`.

Depuis ce dossier :

```powershell
python run.py predict --input train.csv --nrows 10000 --output predictions_10000.csv
```

`--nrows 10000` impose la limite directement dans `pd.read_csv(..., nrows=10000)`
lors de la lecture de l'entrée, même si le fichier est ensuite remplacé par un
CSV plus grand. L'inférence utilise les checkpoints conservés dans `models/`.
Elle produit les deux colonnes de prédiction et affiche sa progression.
Ne pas utiliser le template complet du test avec cet extrait du train.
