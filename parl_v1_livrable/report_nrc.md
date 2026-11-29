# Étape 5 — Les limites structurelles de NRC (discours anglais)

> **V/A selon notre modèle** : toutes les valeurs de valence (V) et d'arousal (A) de ce rapport sont des **prédictions** de notre modèle (TabM entraîné sur EmoBank, chaîne de la soumission valence 0,60 / arousal 0,72), pas des étiquettes humaines. Chaque résultat est donné **en brut** et **en résidu** (après retrait de l'effet de la longueur et de la part de « ! » / « ? », c'est-à-dire de la composition).

Ici « résidu » = valence / arousal du modèle après retrait de la composition ; NRC (`nrc_V`, `nrc_A` = `nrc_*_mean` fournies, NRC VAD v2.1 recalé en 0–1, moyenne des mots appariés, 0,5 si aucun mot) n'est pas corrigé.

## Écart lexique / modèle (centré-réduit sur tous les discours EN sans doublons)

| source | cible | z NRC (moy.) | z modèle (moy.) | z modèle résidu (moy.) | z NRC (pondéré mots) | z modèle (pondéré mots) | Spearman NRC / modèle | Spearman NRC / modèle résidu | n discours |
|---|---|---|---|---|---|---|---|---|---|
| Communes (UK) | V | -0,089 | -0,148 | -0,153 | -0,166 | -0,153 | 0,642 | 0,653 | 295211 |
| Communes (UK) | A | -0,035 | 0,088 | 0,102 | 0,000 | 0,200 | 0,324 | 0,321 | 295211 |
| Congrès (US) | V | 0,099 | 0,164 | 0,170 | 0,043 | 0,307 | 0,730 | 0,726 | 265512 |
| Congrès (US) | A | 0,039 | -0,098 | -0,113 | 0,225 | 0,415 | 0,341 | 0,276 | 265512 |


Corrélation de Spearman par semestre : `nrc_gap_semester.csv`, figure [fig_nrc_spearman_time.png](fig_nrc_spearman_time.png). Communes (UK) : valence de 0,61 à 0,68, arousal de 0,28 à 0,38; Congrès (US) : valence de 0,69 à 0,81, arousal de 0,23 à 0,45.


## Vocabulaire protocolaire (50 000 discours par parlement  tirés au hasard  sans doublons)

Contribution d'un terme = fréquence (part des appariements) × (valence du terme − 0,5) ; la somme donne l'écart à 0,5 de la valence lexicale « poolée ». Le recalcul reproduit `nrc_V` fourni (corrélation dans le tableau).

| source | corr(nrc_V recalculé, nrc_V fourni) | valence lexicale moyenne (recalc.) | valence lexicale moyenne sans formules | part des appariements = formules (%) | contribution totale des formules | écart total à 0,5 (pooled) | valence modèle moyenne | valence modèle résidu moyenne |
|---|---|---|---|---|---|---|---|---|
| Communes (UK) | 1,0000 | 0,5676 | 0,5622 | 1,6421 | 0,0051 | 0,0640 | 0,4923 | 0,4922 |
| Congrès (US) | 1,0000 | 0,5756 | 0,5649 | 2,3999 | 0,0044 | 0,0723 | 0,5074 | 0,5074 |


### Top 30 des contributeurs — Communes (UK) (`nrc_contrib_uk.csv`)

have (+2.81), he (+2.33), will (+2.25), friend (+2.12*), we (+1.85), be (+1.84), gentleman (+1.29*), right (+1.08*), more (+0.78), new (+0.67), member (+0.60), can (+0.57), important (+0.54), prime minister (+0.53), that is (-0.52), will not (-0.52), agree (+0.49), do (+0.47), hope (+0.46), people (+0.44), support (+0.44), party (+0.43), government (-0.40), want to (+0.36), know (+0.35), may (+0.35), think (+0.35), clear (+0.35), just (+0.33), take (+0.33)

(contribution × 1000 ; * = formule protocolaire de la liste fixée d'avance)


### Top 30 des contributeurs — Congrès (US) (`nrc_contrib_us.csv`)

have (+2.26), we (+1.82), he (+1.36), be (+1.24), will (+1.17), gentleman (+1.12*), today (+0.98), new (+0.87), thank (+0.82), president (+0.80), speaker (+0.76*), support (+0.73), yield (+0.65*), just (+0.55), more (+0.54), want to (+0.51), would like (+0.48), bill (-0.48), great (+0.47), chairman (+0.46*), important (+0.45), community (+0.44), consent (+0.44), time (+0.44), think (+0.43), can (+0.43), children (+0.42), united (+0.41), family (+0.39), life (+0.38)

(contribution × 1000 ; * = formule protocolaire de la liste fixée d'avance)


### Top 30 des termes qui expliquent l'écart UK − US (`nrc_contrib_uk_minus_us.csv`)

friend (+1.86*), will (+1.08), he (+0.97), right (+0.89*), president (-0.77), speaker (-0.70*), today (-0.69), yield (-0.65*), be (+0.59), thank (-0.58), have (+0.55), prime minister (+0.51), agree (+0.44), chairman (-0.43*), consent (-0.43), honor (-0.38), party (+0.37), member (+0.37), would like (-0.36), government (-0.33), senator (+0.33), lady (+0.30*), support (-0.29), community (-0.29), family (-0.28), leadership (-0.27), bill (+0.27), life (-0.27), will not (-0.27), time (-0.26)


## Recalcul sans formules

Liste fixée d'avance : honourable, friend, gentleman, lady, right, noble, learned, gallant, speaker, chairman, madam, mister, mr, colleague, distinguished, gentlewoman, yield.

- écart UK − US NRC (brut, unités 0–1) : **-0,0080**
- écart UK − US NRC sans formules : **-0,0028**
- réduction de l'écart NRC (%) : **65,7**
- écart UK − US NRC (z) : **-0,1932**
- écart UK − US NRC sans formules (z) : **-0,0662**
- écart UK − US modèle (z) : **-0,3204**
- écart UK − US modèle résidu (z) : **-0,3338**
- part de l'écart pooled UK − US expliquée par les formules (%) : **-8,3**

## Lecture

- **Hypothèse « les formules gonflent la valence lexicale des Communes » : infirmée dans sa forme simple.** Les Communes sont lexicalement **moins** positives que le Congrès (écart -0,19 σ), et le modèle va dans le même sens (-0,32 σ ; -0,33 σ en résidu).
- Les formules pèsent pourtant sur l'écart lexical : sans elles, il passe de -0,19 à -0,07 σ (−66 %). C'est le **Congrès** qui en profite le plus : « yield », « gentleman », « speaker », « chairman » (« mr » n'est pas dans le lexique). Aux Communes, « friend » et « gentleman » montent la valence, mais l'abréviation « hon. » n'est pas dans le lexique (seul « honourable » en entier l'est).
- Sur la valence **poolée** (tous les mots du corpus), les formules poussent au contraire les Communes vers le haut (« friend » est le premier terme de l'écart UK − US). La différence vient des discours très courts du Congrès faits presque seulement de formules (« Will the gentleman yield? »), qui pèsent autant qu'un long discours dans la moyenne par discours.
- **Modalité** : « will » (le nom « volonté » dans NRC, +0,40 en brut) est le 3e contributeur positif des Communes et le 5e du Congrès. Un auxiliaire du futur est donc lu comme un mot émotionnel. À l'inverse, « will not » vaut −0,65 : chaque refus poli devient très négatif.
- Accord discours par discours : Spearman NRC / modèle de 0,64 à 0,73 en valence, mais seulement 0,32–0,34 en arousal : pour l'arousal, le lexique et le modèle mesurent des choses différentes.

## Cas d'échec typiques

Voir [nrc_examples.md](nrc_examples.md).


## Figures

- [fig_nrc_vs_model.png](fig_nrc_vs_model.png)
- [fig_nrc_spearman_time.png](fig_nrc_spearman_time.png)

## Limites

- Le modèle utilise lui-même les variables NRC (parmi 258–267) : l'accord NRC / modèle est en partie mécanique ; le désaccord montre ce que les autres variables (GloVe, EMO, négation) ajoutent.
- On ne sait pas qui a raison sans étiquette humaine : les exemples sont lus par nous, pas annotés.
- La liste des formules est fixée d'avance ; « right » couvre aussi « droit » et « exact », et « friend » des emplois non protocolaires : le recalcul est une borne, pas une mesure exacte de la convention.
- Contributions calculées sur la valence poolée (tous les mots du corpus), alors que `nrc_V` est une moyenne par discours : l'ordre de grandeur est le même, pas la valeur exacte.
