TabM minimal - Python 3.13 (CPU)

Ce dossier est autonome. Aucun import depuis le projet d'origine.
Il contient seulement le code, les dependances et le Parquet d'entrainement.
Les gros CSV du challenge et les modeles deja entraines ne sont pas copies.

Installation, depuis ce dossier :
  python -m venv .venv
  .venv\Scripts\python -m pip install -r requirements.txt

Reentrainement et validation :
  .venv\Scripts\python model.py train --output models

Le Parquet contient les 8 062 lignes officielles train d'EmoBank, dans
l'ordre d'origine, les 214 features (y compris !), les labels normalises
sur [0,1] et les groupes documentaires relies par les textes dupliques.
Les splits officiels dev/test ne sont pas utilises.

Protocole conserve : 5 plis GroupKFold, arret anticipe sur des documents
internes reserves, graines 42/17/73, puis reentrainement sur tout le train
de chaque pli. 15 modeles par cible. Deux blocs de 64, 8 membres TabM,
dropout 0.30, AdamW weight_decay 0.01, lr 0.001, batch 1024, 100 epoques
maximum, patience 15. Perte : 0.5 MSE standardisee + 0.5 (1-CCC), calculee
par membre. Normalisations apprises uniquement sur les lignes permises.

Resultats locaux : models/validation_metrics.csv et models/oof_predictions.csv.
Reference 3 graines : CCC valence 0.578295, arousal 0.452141.
Le rechargement reprend les modeles termines si les empreintes correspondent.
Pour changer les parametres, utiliser un nouveau dossier de sortie.
La reproductibilite numerique peut varier selon la machine ou les bibliotheques.

Tendances parlementaires (TabM simple) :
  .venv\Scripts\python parliamentary_trends.py

Le script reutilise les checkpoints du TabM supervise et produit
parliamentary_trends/predictions_by_row.csv (id, date, source, valence,
arousal) et parliamentary_trends/monthly_trends.csv (moyennes, ecarts-types
et nombre de discours par parlement et mois). Trois lignes avec une date
invalide restent dans le fichier de predictions individuelles, mais ne sont
pas incluses dans les agregats mensuels. Les scores sont des estimations
transferees depuis EmoBank, pas des annotations verifiees sur les parlements.

Predictions et fichier de soumission depuis un CSV de features :
  .venv\Scripts\python model.py predict --models models --input "CHEMIN/x_test_final.csv" --template "CHEMIN/y_test_zero.csv" --output predictions.csv

Les 214 features et id doivent deja etre presentes dans le CSV.
Pas d'extraction de features depuis le texte brut, de clipping ou de recalibrage.
La prediction est la moyenne des 5 plis x 3 graines, comme la soumission
signalee a 0.53 en valence et 0.71 en arousal par l'utilisateur.
Aucune connexion ni soumission automatique a la plateforme.

Evaluation avec de VRAIS labels disponibles :
  .venv\Scripts\python model.py evaluate --labels vrais_labels.csv --predictions predictions.csv --output scores.csv

Format : id,valence_chunks_weighted_mean,arousal_chunks_weighted_mean
Les noms courts valence/arousal sont aussi acceptes. Les IDs sont alignes
strictement, sans perdre silencieusement des lignes. Les vrais labels doivent
etre normalises sur [0,1]. CCC de Lin (a maximiser), MAE, RMSE et Spearman.
y_test_zero.csv est uniquement un gabarit : il ne permet pas d'evaluer le test.

RankUp/ARC (prototype tabulaire, sans RDA) :
  .venv\Scripts\python rankup_model.py train --unlabeled x_train_final.csv --output models_rankup
  .venv\Scripts\python rankup_model.py predict --models models_rankup --input "CHEMIN/x_test_final.csv" --template "CHEMIN/y_test_zero.csv" --output predictions_rankup.csv

Cette implementation ajoute une tete ARC a deux logits au reseau MLP partage
avec la regression, et entraine les deux sorties conjointement. Quand
--unlabeled est fourni, les lignes sans labels sont exploitees par la perte
FixMatch de l'ARC sur des perturbations faibles/fortes des features. Sans cet
argument, seule la perte ARC supervisee est active. Les 214 features sont
conservees. Les checkpoints incluent les normalisations, la configuration et
les predicteurs OOF ; le CSV de prediction garde les IDs du gabarit dans le
meme ordre. Utiliser un nouveau dossier --output si les reglages changent.
Ce modele RankUp est distinct du modele.py TabM ; les commandes originales du
README continuent d'entrainer ou predire TabM. Les resultats sur EmoBank ne
garantissent pas les performances de transfert vers les discours parlementaires.

Comparaison TabM / RankUp :
  .venv\Scripts\python compare_models.py

Par defaut, le script lit les predictions OOF des deux dossiers de modeles et
calcule CCC de Lin, MAE, RMSE et Spearman contre les annotations EmoBank, apres
alignement strict sur id et target et moyenne des graines. Il compare aussi les
fichiers tabm_predictions.csv et predictions_rankup.csv : ces scores sont des
mesures d'accord entre les deux modeles, pas des metriques d'exactitude, car le
test parlementaire n'a pas de vraies etiquettes disponibles localement. Les
sorties sont enregistrees dans comparison/.

Experience TabM + ARC + FixMatch :
  .venv\Scripts\python tabm_arc_experiment.py train --output models_tabm_arc_fixmatch
  .venv\Scripts\python tabm_arc_experiment.py predict --models models_tabm_arc_fixmatch --output predictions_tabm_arc_fixmatch.csv

Cette experience garde le backbone et la perte de regression TabM (MSE+CCC),
ajoute une tete ARC partagee et utilise x_train_final.csv comme donnees non
annotees pour FixMatch. Les checkpoints et predictions OOF sont separes de
ceux de TabM standard. Comparer les exports OOF avec compare_models.py en
passant --rankup-oof models_tabm_arc_fixmatch/oof_predictions.csv et un
dossier --output distinct. Les metriques OOF EmoBank mesurent la generalisation
intra-EmoBank, pas la performance garantie sur les discours parlementaires.

Donnees derivees d'EmoBank : https://github.com/JULIELab/EmoBank
Version utilisee : 248ce2a43e165a66d31aeaed83cff9641d6654e0
Les conditions de licence des donnees sources restent applicables.
