# Soumission finale : valence 0,60, arousal 0,72 (LB)

Code minimal de la dernière soumission (`submission_arousal_v2_emo_default.csv`). Il permet de refaire la prédiction en direct sur n'importe quel fichier au format `x_test`.

## Ce que fait le modèle

```
x_test (id, clean_text, source, 214 variables des organisateurs)
   │
   ├─ EMO (44 var.) : émotions GoEmotions (28 + agrégats par polarité)
   │     EN : annotateur TF-IDF + régression logistique appris sur GoEmotions (pas de modèle pré-entraîné)
   │     FR : moyenne de 2 routes (A+B)/2
   │          A = CatBoost : 148 variables issues de la traduction EN → 44 EMO
   │          B = élève français TF-IDF + Ridge appris sur Europarl en-fr (le professeur EN note le côté anglais),
   │              puis recalage par quantiles
   │
   ├─ neg2_delta (9 var.) : négations et contrastes (« not », « ne… pas », « mais »…) natifs FR / EN,
   │     lexique NRC v2.1 (EN) et NRC français (FR). Corrige le bug « n't » des variables fournies.
   │
   ├─ VALENCE : TabM, 267 var. (214 + 44 + 9), config Optuna « trial011 »
   │     15 modèles = 5 plis GroupKFold(leakage_group) × graines 42/17/73, moyenne des 15 × 8 têtes
   │
   └─ AROUSAL : TabM, 258 var. (214 + 44), config arousal de tabm_optuna_all214, mêmes 15 plis
```

Tout est entraîné sur EmoBank. Aucun LLM, aucun modèle pré-entraîné, aucun scraping.

## Lancer la prédiction

1. Dézipper les deux archives **à la racine du projet** (là où se trouvent `src/` et `teammate_tabm/`), en gardant les chemins.
2. Environnement : `teammate_tabm/.venv` (`requirements.txt`), plus `catboost` et `joblib`.
3. Commande (PowerShell) :

```powershell
$env:AROUSAL2_CHOICE = 'choice_repli_emo_default.json'   # variante arousal soumise (obligatoire)
teammate_tabm/.venv/Scripts/python src/arousal2_infer.py <entree.csv> <sortie.csv>
```

Sous bash : `AROUSAL2_CHOICE=choice_repli_emo_default.json python src/arousal2_infer.py in.csv out.csv`

- Entrée : même schéma que `x_test_final.csv`.
- Sortie : `id, valence_chunks_weighted_mean, arousal_chunks_weighted_mean`, valeurs entre 0 et 1.
- Temps : environ 25 s pour 10 000 lignes sur CPU.

Sans la variable `AROUSAL2_CHOICE`, le script prend `choice.json`, qui désigne une autre variante (trial011) dont les modèles ne sont pas fournis.

**Vérifié :** depuis un dossier vierge, sur une autre machine, la sortie sur 2 000 lignes de x_test est identique à la soumission (écart maximal 1e-7, dû à l'arrondi CSV).

## Fichiers

**Code** (`final_v060_code.zip`)

| Fichier | Rôle |
|---|---|
| `src/arousal2_infer.py` | **point d'entrée** : inférence de bout en bout |
| `src/submit_emoneg.py` | chaîne valence : EMO EN/FR, neg2_delta, 15 TabM 267 |
| `src/arousal2_submit.py`, `arousal2_common.py`, `arousal2_cv.py` | chaîne arousal : chargement et entraînement des 15 TabM 258 |
| `src/optuna_emoneg_lib.py` | protocole TabM : données et `fit` |
| `src/annot2_features.py`, `annot2_common.py`, `annot2_submit.py`, `annot_common.py` | annotateur EMO anglais (GoEmotions) |
| `src/emofr_common.py`, `emofr_routeA.py`, `emofr_routeB.py`, `emofr_submit.py` | EMO pour le français, routes A et B |
| `src/neg_features.py`, `neg_delta.py` | variables de négation |
| `teammate_tabm/tabm_minimal/tabm_model.py` | modèle TabM de base |

**Modèles et ressources** (`final_v060_modeles.zip`, 66 Mo)

- `outputs/submit_emoneg/models_trial011/` : 15 modèles valence
- `outputs/arousal_v2/models_final_emo_default/` : 15 modèles arousal, plus les fichiers `choice*.json` et `kept_vars_v2.json`
- `outputs/annot_v2/models/emo.joblib` : annotateur GoEmotions, plus `kept_vars.json`, `phase1_emo.json` et `combos/eb_neg2_delta.parquet` (noms de colonnes)
- `outputs/emo_fr/models/` : route A (CatBoost), route B (élève et recalage)
- `features_minimal/`, `data/lexicons/`, `data/external/goemotions/emotions.txt`, `tabm_optuna_all214/best_parameters.json`, `outputs/optuna_emoneg/best_parameters.json`

## Réentraîner (avec le dépôt complet et les données externes)

Ces commandes ont besoin des parquets EmoBank et des jeux externes, qui ne sont pas dans le zip. Ordre :

```
python src/annot2_features.py                      # annotateur EMO (EN) + filtre de transfert
python src/emofr_routeA.py teacher | train         # route A (FR)
python src/emofr_routeB.py europarl | student      # route B (FR)
python src/submit_emoneg.py neg                    # variables neg2_delta
python src/submit_emoneg.py train trial011         # 15 modèles valence
python src/arousal2_submit.py train                # 15 modèles arousal (avec AROUSAL2_CHOICE ci-dessus)
```

## Résultats

| Étape | Valence LB | Arousal LB |
|---|---|---|
| TabM 214 (base) | 0,56 | ~0,70 |
| + EMO (EN seulement) | 0,59 | |
| + EMO FR (A+B) + négation + Optuna trial011 | **0,60** | |
| arousal TabM 214 + EMO | | **0,72** |

La validation EmoBank pondérée « comme les discours » reproduit le LB : valence 0,557 contre 0,56, arousal 0,689 contre ~0,70.

## Licences

- Lexique NRC français (`data/lexicons/`) : usage académique, **ne pas republier publiquement** (ni dépôt public, ni rendu public).
- GoEmotions (Apache 2.0), Europarl (libre), NRC VAD v2.1 (usage de recherche) : citer les sources dans le rapport.
