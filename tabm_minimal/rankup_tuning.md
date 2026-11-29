# Essais hyperparametriques RankUp/ARC sur EmoBank

Les comparaisons sont des predictions OOF sur les 8 062 observations EmoBank,
avec GroupKFold (5 plis) ; le modele est moyenne sur les graines indiquees.
CCC est a maximiser ; MAE/RMSE a minimiser ; Spearman a maximiser.

## Reference et meilleure variante testee

| Cible | Variante | Graines | CCC | MAE | RMSE | Spearman |
|---|---|---:|---:|---:|---:|---:|
| Valence | TabM reference | 3 | 0.5776 | 0.04978 | 0.06870 | 0.5967 |
| Valence | RankUp ARC initial + FixMatch | 3 | 0.5360 | 0.05280 | 0.07248 | 0.5463 |
| Valence | ARC supervise, sans FixMatch | 3 | 0.5558 | 0.05086 | 0.06991 | 0.5739 |
| Arousal | TabM reference | 3 | 0.4525 | 0.04414 | 0.05706 | 0.4049 |
| Arousal | RankUp ARC initial + FixMatch | 3 | 0.4123 | 0.04659 | 0.06002 | 0.3475 |
| Arousal | ARC supervise, sans FixMatch | 3 | 0.4224 | 0.04532 | 0.05842 | 0.3714 |

La variante sans FixMatch conserve la tete ARC et son poids de loss a 0.5. Elle
est meilleure que RankUp initial sur chacune des quatre metriques, mais reste
en retrait par rapport a TabM. Le gain relatif au RankUp initial est notamment
coherent avec un ecart de domaine entre EmoBank (labels) et le pool parlementaire
utilise par FixMatch.

## Variantes de graine unique examinees

Ces essais sont exploratoires et ne sont pas directement comparables aux
references moyennees sur trois graines.

| Reglage | Valence CCC / MAE / RMSE / Spearman | Arousal CCC / MAE / RMSE / Spearman |
|---|---|---|
| Poids ARC 0.1, FixMatch standard | 0.5339 / 0.05325 / 0.07314 / 0.5394 | 0.4065 / 0.04667 / 0.05989 / 0.3439 |
| Poids FixMatch 0.1, seuil 0.95 | 0.5341 / 0.05372 / 0.07353 / 0.5361 | 0.4009 / 0.04645 / 0.05987 / 0.3476 |
| MLP 128, dropout 0.35, weight decay 0.05 | 0.5140 / 0.05329 / 0.07366 / 0.5433 | 0.4007 / 0.04649 / 0.06014 / 0.3496 |
| Poids ARC 1.0, sans FixMatch | 0.5387 / 0.05330 / 0.07325 / 0.5410 | 0.4068 / 0.04619 / 0.05938 / 0.3539 |

Les OOF complets de la meilleure variante sont dans
`models_rankup_tune_supervised_3seed_oof.csv`; les metriques comparatives et
les resultats des predictions parlementaires (accord seulement) sont dans
`comparison_tuning_supervised/`.
