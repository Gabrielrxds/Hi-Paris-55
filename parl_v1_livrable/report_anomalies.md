# Étape 3 — Anomalies mensuelles (discours anglais)

> **V/A selon notre modèle** : toutes les valeurs de valence (V) et d'arousal (A) de ce rapport sont des **prédictions** de notre modèle (TabM entraîné sur EmoBank, chaîne de la soumission valence 0,60 / arousal 0,72), pas des étiquettes humaines. Chaque résultat est donné **en brut** et **en résidu** (après retrait de l'effet de la longueur et de la part de « ! » / « ? », c'est-à-dire de la composition).

Résidu STL mensuel de la moyenne pondérée par les mots (sans doublons), z robuste, |z| > 3, mois ≥ 100 discours. Colonne `z_résidu_composition` : z du même mois sur la série des résidus de composition ; si |z| < 2, l'anomalie s'explique (au moins en partie) par la composition du mois (longueur, « ! », « ? »).

| source | cible | month | signe | z | z_résidu_composition | n_discours | fait proposé | appui |
|---|---|---|---|---|---|---|---|---|
| Communes (UK) | A | 1991-10 | + | 3,09 | 1,90 | 364 | Débats sur le NHS (listes d'attente, hôpitaux) | aucun événement identifié |
| Communes (UK) | A | 1992-03 | + | 3,77 | 2,83 | 522 | Budget du 10 mars 1992 et veille de la dissolution (élection du 9 avril) | appuyé par les mots |
| Communes (UK) | A | 1992-05 | + | 3,31 | 1,97 | 419 | Rentrée du Parlement élu le 9 avril 1992 | appuyé par les mots |
| Communes (UK) | A | 1997-05 | + | 7,73 | 8,05 | 223 | Rentrée après la victoire travailliste ; indépendance de la Banque d'Angleterre (6 mai 1997) | appuyé par les mots |
| Communes (UK) | A | 1997-10 | + | 4,41 | 2,39 | 190 | Déclaration de Gordon Brown sur la monnaie unique (27 oct. 1997) | appuyé par les mots |
| Communes (UK) | A | 1999-01 | + | 3,97 | 4,11 | 607 | Vote sur l'abaissement de l'âge du consentement homosexuel (janv. 1999) | appuyé par les mots |
| Communes (UK) | A | 2001-06 | + | 5,16 | 5,11 | 208 | Rentrée après l'élection du 7 juin 2001 (discours du Trône, modernisation) | appuyé par les mots |
| Communes (UK) | A | 2003-10 | − | -4,03 | -4,18 | 680 | Mois sans thème dominant (OTAN, cannabis, produits laitiers) | aucun événement identifié |
| Communes (UK) | A | 2004-07 | − | -5,09 | -4,48 | 745 | Rapport Butler sur le renseignement avant la guerre d'Irak (14 juil. 2004) | appuyé par les mots |
| Communes (UK) | A | 2010-10 | − | -3,41 | -3,55 | 1158 | Projet de loi sur le référendum sur le vote alternatif (AV) | appuyé par les mots |
| Communes (UK) | A | 2011-05 | − | -3,74 | -4,27 | 1127 | Mois sans thème dominant | aucun événement identifié |
| Communes (UK) | A | 2011-08 | + | 6,35 | 6,49 | 102 | Émeutes d'août 2011 ; Chambre rappelée le 11 août | appuyé par les mots |
| Communes (UK) | A | 2012-06 | − | -3,86 | -3,66 | 931 | Projet de loi sur l'inscription électorale | appuyé par les mots |
| Communes (UK) | A | 2014-09 | + | 3,42 | 2,64 | 689 | Rappel du 26 sept. 2014 : vote des frappes contre l'EI en Irak | appuyé par les mots |
| Communes (UK) | A | 2016-07 | + | 4,43 | 4,07 | 899 | Vote sur le renouvellement de Trident (18 juil. 2016) ; statut des Européens après le référendum | appuyé par les mots |
| Communes (UK) | A | 2017-02 | − | -3,83 | -3,44 | 1247 | Loi de notification du retrait de l'UE, examen des amendements | genre / procédure |
| Communes (UK) | A | 2018-03 | + | 4,27 | 4,58 | 1693 | Empoisonnement de Salisbury (Skripal, 4 mars 2018) | appuyé par les mots |
| Communes (UK) | V | 1989-12 | + | 3,99 | 3,60 | 863 | Mois sans thème dominant | aucun événement identifié |
| Communes (UK) | V | 1990-02 | + | 4,57 | 4,62 | 1129 | Libération de Nelson Mandela (11 févr. 1990) | appuyé par les mots |
| Communes (UK) | V | 1991-12 | − | -3,25 | -3,76 | 766 | Sommet de Maastricht (déc. 1991), chapitre social | supposé |
| Communes (UK) | V | 1992-03 | − | -4,03 | -4,20 | 522 | Budget de mars 1992 et campagne | appuyé par les mots |
| Communes (UK) | V | 1993-04 | − | -3,11 | -3,23 | 789 | Projet de loi de Maastricht en commission (amendements) | genre / procédure |
| Communes (UK) | V | 1993-06 | − | -4,77 | -5,43 | 882 | Réforme des syndicats, dons aux partis, chantier de Rosyth | supposé |
| Communes (UK) | V | 1995-06 | − | -4,48 | -4,58 | 910 | Mois sans thème dominant (Crown Agents, Coal Authority) | aucun événement identifié |
| Communes (UK) | V | 1996-02 | − | -3,13 | -2,02 | 1019 | Rapport Scott sur les ventes d'armes à l'Irak (15 févr. 1996) | appuyé par les mots |
| Communes (UK) | V | 1996-04 | − | -3,99 | -4,63 | 842 | Loi sur l'entrée en négociations en Irlande du Nord (forum) | appuyé par les mots |
| Communes (UK) | V | 1996-11 | − | -5,09 | -4,95 | 968 | Loi sur les armes après Dunblane (interdiction des armes de poing) | appuyé par les mots |
| Communes (UK) | V | 1996-12 | − | -4,84 | -4,73 | 614 | Débats sur la monnaie unique | supposé |
| Communes (UK) | V | 1997-05 | + | 14,42 | 14,26 | 223 | Rentrée après l'élection de 1997 (félicitations, Banque d'Angleterre) | appuyé par les mots |
| Communes (UK) | V | 1998-01 | + | 4,08 | 4,23 | 811 | Lois de dévolution (Parlement écossais, Assemblée galloise) | appuyé par les mots |
| Communes (UK) | V | 1998-06 | − | -5,08 | -5,45 | 887 | Libération anticipée des prisonniers paramilitaires après l'accord du Vendredi saint | appuyé par les mots |
| Communes (UK) | V | 1999-02 | + | 3,27 | 3,41 | 843 | Réforme de la Chambre des lords (pairs héréditaires) | appuyé par les mots |
| Communes (UK) | V | 2001-03 | − | -4,33 | -4,20 | 1156 | Épizootie de fièvre aphteuse (févr.–mars 2001) | appuyé par les mots |
| Communes (UK) | V | 2001-06 | + | 3,84 | 3,91 | 208 | Rentrée après l'élection de 2001 | appuyé par les mots |
| Communes (UK) | V | 2001-07 | + | 6,33 | 6,85 | 639 | Traité de Nice, présidences des commissions | appuyé par les mots |
| Communes (UK) | V | 2001-11 | − | -3,00 | -2,48 | 1188 | Loi antiterroriste après le 11-Septembre (SIAC) ; faillite de Railtrack | appuyé par les mots |
| Communes (UK) | V | 2002-04 | + | 4,43 | 4,99 | 626 | Budget du 17 avril 2002 ; hommages à la Reine mère (décès le 30 mars) | appuyé par les mots |
| Communes (UK) | V | 2002-05 | + | 5,36 | 5,84 | 802 | Crédits d'impôt, adoption | supposé |
| Communes (UK) | V | 2005-04 | + | 7,11 | 6,92 | 249 | Fin de législature avant l'élection du 5 mai 2005 | genre / procédure |
| Communes (UK) | V | 2007-06 | − | -4,31 | -3,94 | 979 | Loi sur les services juridiques (amendements) | genre / procédure |
| Communes (UK) | V | 2007-07 | + | 4,33 | 4,73 | 1020 | Nouveaux ministres du gouvernement Brown salués | appuyé par les mots |
| Communes (UK) | V | 2008-06 | − | -5,65 | -5,76 | 1143 | Rejet du traité de Lisbonne par l'Irlande (12 juin 2008) | appuyé par les mots |
| Communes (UK) | V | 2008-10 | + | 5,35 | 6,20 | 1083 | Sauvetage des banques (oct. 2008) ; remaniement (retour de Mandelson) | appuyé par les mots |
| Communes (UK) | V | 2008-12 | − | -3,09 | -2,17 | 549 | Arrestation du député Damian Green et perquisition au Parlement | appuyé par les mots |
| Communes (UK) | V | 2009-04 | + | 4,73 | 5,66 | 650 | Vote sur le droit d'installation des Gurkhas (29 avril 2009) | appuyé par les mots |
| Communes (UK) | V | 2010-11 | + | 4,40 | 4,10 | 1769 | Sport scolaire, immigration, législatures de cinq ans | supposé |
| Communes (UK) | V | 2011-04 | + | 7,18 | 8,54 | 425 | Jeux olympiques, radio locale de la BBC | supposé |
| Communes (UK) | V | 2011-08 | − | -16,06 | -16,51 | 102 | Émeutes d'août 2011 | appuyé par les mots |
| Communes (UK) | V | 2012-03 | + | 4,54 | 4,53 | 1270 | Budget du 21 mars 2012 | appuyé par les mots |
| Communes (UK) | V | 2013-04 | − | -3,24 | -3,91 | 632 | Corée du Nord, paris en ligne | supposé |
| Communes (UK) | V | 2013-06 | + | 5,24 | 5,63 | 1306 | Abattage des blaireaux, arts, lobbyistes | aucun événement identifié |
| Communes (UK) | V | 2014-03 | + | 4,78 | 5,05 | 1250 | Annexion de la Crimée | appuyé par les mots |
| Communes (UK) | V | 2014-11 | − | -6,09 | -6,10 | 1234 | Vote sur le mandat d'arrêt européen (10 nov. 2014) | appuyé par les mots |
| Communes (UK) | V | 2015-06 | + | 5,82 | 6,32 | 1496 | Rentrée après l'élection de 2015 ; Scotland Bill (autonomie fiscale) | appuyé par les mots |
| Communes (UK) | V | 2015-07 | − | -3,02 | -3,29 | 1079 | Budget de juillet 2015 ; « English votes for English laws » | appuyé par les mots |
| Communes (UK) | V | 2016-01 | − | -3,45 | -3,70 | 1435 | Inondations de l'hiver 2015–2016 | appuyé par les mots |
| Communes (UK) | V | 2016-04 | − | -3,71 | -3,60 | 987 | Crise de Tata Steel | appuyé par les mots |
| Communes (UK) | V | 2016-09 | + | 3,73 | 4,66 | 594 | Plan sur les grammar schools du gouvernement May | supposé |
| Congrès (US) | A | 1996-01 | + | 5,61 | 7,85 | 712 | Fermeture de l'administration (déc. 1995–janv. 1996) | appuyé par les mots |
| Congrès (US) | A | 1998-01 | + | 7,65 | 10,26 | 112 | Janvier mince : hommages | genre / procédure |
| Congrès (US) | A | 1998-12 | + | 5,74 | 0,12 | 210 | Destitution de Bill Clinton (19 déc. 1998) ; opération Desert Fox | appuyé par les mots |
| Congrès (US) | A | 1999-01 | − | -5,92 | -7,32 | 160 | Procès en destitution au Sénat (le Chief Justice préside) | appuyé par les mots |
| Congrès (US) | A | 1999-06 | + | 4,05 | 2,77 | 1502 | Débat sur les armes après Columbine ; amendement sur le drapeau | appuyé par les mots |
| Congrès (US) | A | 2000-12 | + | 6,12 | 3,80 | 241 | Adieux de fin de session | genre / procédure |
| Congrès (US) | A | 2001-02 | + | 4,78 | 4,82 | 283 | Commémorations de février (Black History Month, Reagan) | genre / procédure |
| Congrès (US) | A | 2001-09 | + | 9,06 | 10,41 | 892 | Attentats du 11 septembre 2001 | appuyé par les mots |
| Congrès (US) | A | 2003-01 | − | -4,35 | -0,14 | 652 | Loi de finances au Sénat (amendements) | genre / procédure |
| Congrès (US) | A | 2003-03 | + | 4,29 | 4,48 | 1178 | Invasion de l'Irak (20 mars 2003) ; résolution budgétaire | appuyé par les mots |
| Congrès (US) | A | 2004-01 | + | 6,04 | 8,44 | 195 | Janvier mince : hommages | genre / procédure |
| Congrès (US) | A | 2004-11 | + | 7,14 | 5,31 | 380 | Session de fin de mandat : hommages (scouts) | genre / procédure |
| Congrès (US) | A | 2005-06 | − | -3,09 | -4,22 | 1507 | Amendements aux lois de finances | genre / procédure |
| Congrès (US) | A | 2006-05 | − | -3,67 | -3,61 | 1561 | Amendements aux lois de finances | genre / procédure |
| Congrès (US) | A | 2006-08 | − | -12,38 | -12,71 | 132 | Août mince au Sénat : procédure (crédits de défense) | genre / procédure |
| Congrès (US) | A | 2006-11 | − | -3,91 | -4,44 | 167 | Session de fin de mandat : hommages ; accord nucléaire avec l'Inde | genre / procédure |
| Congrès (US) | A | 2008-12 | + | 4,48 | 3,95 | 114 | Sauvetage de l'industrie automobile (déc. 2008) | appuyé par les mots |
| Congrès (US) | A | 2009-08 | − | -6,66 | -4,52 | 103 | Août mince au Sénat : amendements | genre / procédure |
| Congrès (US) | A | 2010-01 | + | 5,26 | 5,18 | 361 | Séisme en Haïti (12 janv. 2010) | appuyé par les mots |
| Congrès (US) | A | 2010-02 | + | 5,24 | 4,35 | 577 | Hommages à John Murtha (décès le 8 févr. 2010), cybersécurité | supposé |
| Congrès (US) | A | 2010-11 | + | 4,23 | 4,33 | 295 | Session de fin de mandat : hommages | genre / procédure |
| Congrès (US) | A | 2012-11 | + | 4,98 | 6,21 | 395 | Relations commerciales avec la Russie (loi Magnitsky) | appuyé par les mots |
| Congrès (US) | A | 2014-02 | − | -4,97 | -4,62 | 444 | Mois sans thème dominant | aucun événement identifié |
| Congrès (US) | A | 2014-09 | − | -5,47 | -5,74 | 465 | Autorisation d'entraîner les rebelles syriens contre l'EI | appuyé par les mots |
| Congrès (US) | A | 2015-03 | + | 3,02 | 3,33 | 598 | Budget ; prix décernés à des jeunes (hommages locaux) | genre / procédure |
| Congrès (US) | A | 2017-01 | − | -4,16 | -4,54 | 628 | Début de l'abrogation de l'Obamacare | appuyé par les mots |
| Congrès (US) | A | 2017-02 | − | -3,52 | -3,42 | 442 | Résolutions du Congressional Review Act | genre / procédure |
| Congrès (US) | A | 2018-11 | + | 7,41 | 7,75 | 249 | Session de fin de mandat : adieux | genre / procédure |
| Congrès (US) | A | 2020-02 | − | -3,54 | -4,46 | 463 | Mois sans thème dominant | aucun événement identifié |
| Congrès (US) | A | 2020-07 | + | 3,35 | 2,93 | 541 | Hommages à John Lewis (décès le 17 juil. 2020) ; amendements à la loi de défense | appuyé par les mots |
| Congrès (US) | A | 2020-08 | + | 5,51 | 2,22 | 100 | Loi Delivering for America sur l'USPS (22 août 2020) | appuyé par les mots |
| Congrès (US) | A | 2021-04 | − | -4,12 | -4,10 | 386 | Hommages locaux | genre / procédure |
| Congrès (US) | A | 2021-10 | + | 6,05 | 7,11 | 303 | Plafond de la dette (oct. 2021) | supposé |
| Congrès (US) | A | 2021-11 | + | 4,58 | 5,49 | 425 | Vote du Build Back Better Act à la Chambre (19 nov. 2021) | appuyé par les mots |
| Congrès (US) | A | 2022-12 | − | -3,71 | -3,13 | 487 | Loi omnibus de fin de session | genre / procédure |
| Congrès (US) | A | 2023-05 | + | 3,98 | 4,49 | 480 | Semaine de la police ; crise du plafond de la dette (mai 2023) | appuyé par les mots |
| Congrès (US) | V | 1995-02 | − | -4,76 | -4,57 | 2111 | Lois du « Contract with America » (crime, veto ligne par ligne) | appuyé par les mots |
| Congrès (US) | V | 1995-11 | − | -10,93 | -10,76 | 1887 | Fermeture de l'administration (14–19 nov. 1995) | appuyé par les mots |
| Congrès (US) | V | 1995-12 | − | -6,31 | -6,07 | 1463 | Deuxième fermeture ; envoi de troupes en Bosnie | appuyé par les mots |
| Congrès (US) | V | 1996-10 | + | 6,57 | 6,74 | 149 | Fin de session : hommages | genre / procédure |
| Congrès (US) | V | 1997-01 | + | 3,73 | 2,54 | 198 | Ouverture du 105e Congrès : dépôts de projets de loi | genre / procédure |
| Congrès (US) | V | 1997-11 | − | -3,07 | -2,84 | 926 | Réforme de l'IRS, procédure accélérée pour le commerce (fast track) | appuyé par les mots |
| Congrès (US) | V | 1998-01 | + | 5,61 | 5,18 | 112 | Janvier mince : hommages | genre / procédure |
| Congrès (US) | V | 1998-12 | − | -11,93 | -12,98 | 210 | Destitution de Bill Clinton (19 déc. 1998) | appuyé par les mots |
| Congrès (US) | V | 2000-12 | + | 6,09 | 6,23 | 241 | Adieux de fin de session | genre / procédure |
| Congrès (US) | V | 2001-09 | − | -3,22 | -4,42 | 892 | Attentats du 11 septembre 2001 | appuyé par les mots |
| Congrès (US) | V | 2003-01 | − | -6,03 | -5,50 | 652 | Loi de finances au Sénat (amendements) | genre / procédure |
| Congrès (US) | V | 2004-01 | + | 3,99 | 4,73 | 195 | Janvier mince : hommages | genre / procédure |
| Congrès (US) | V | 2004-11 | + | 7,75 | 7,27 | 380 | Session de fin de mandat : hommages (scouts) | genre / procédure |
| Congrès (US) | V | 2005-12 | − | -4,99 | -4,97 | 880 | Rapport de conférence sur le renouvellement du Patriot Act | appuyé par les mots |
| Congrès (US) | V | 2006-08 | − | -4,42 | -4,48 | 132 | Août mince au Sénat : procédure | genre / procédure |
| Congrès (US) | V | 2006-11 | + | 6,80 | 6,69 | 167 | Session de fin de mandat : hommages | genre / procédure |
| Congrès (US) | V | 2009-12 | − | -5,30 | -4,75 | 427 | Débat sur la réforme de la santé au Sénat (déc. 2009) | supposé |
| Congrès (US) | V | 2010-04 | + | 4,51 | 4,84 | 706 | Loi sur Porto Rico ; hommages locaux | genre / procédure |
| Congrès (US) | V | 2010-11 | + | 6,50 | 6,15 | 295 | Session de fin de mandat : hommages | genre / procédure |
| Congrès (US) | V | 2011-08 | + | 7,73 | 7,65 | 112 | Août mince : résolutions d'hommage | genre / procédure |
| Congrès (US) | V | 2012-01 | + | 4,64 | 4,70 | 237 | Démission de Gabrielle Giffords (25 janv. 2012) : hommages | appuyé par les mots |
| Congrès (US) | V | 2012-03 | + | 3,57 | 3,88 | 747 | Budget, Medicare ; hommages à Donald Payne | supposé |
| Congrès (US) | V | 2013-10 | − | -5,27 | -5,44 | 902 | Fermeture de l'administration (oct. 2013) | appuyé par les mots |
| Congrès (US) | V | 2013-11 | − | -4,65 | -5,15 | 433 | Annulations de contrats d'assurance au lancement de l'ACA | appuyé par les mots |
| Congrès (US) | V | 2014-08 | − | -4,75 | -4,49 | 101 | Crise humanitaire à la frontière (mineurs non accompagnés) | appuyé par les mots |
| Congrès (US) | V | 2014-12 | + | 4,11 | 4,14 | 554 | Procédure de fin de session ; adieux (Coburn) | genre / procédure |
| Congrès (US) | V | 2015-03 | + | 3,35 | 3,99 | 598 | Hommages locaux ; budget | genre / procédure |
| Congrès (US) | V | 2015-11 | − | -4,78 | -5,13 | 562 | Amendements à la loi sur les routes ; attentats de Paris (13 nov. 2015) | genre / procédure |
| Congrès (US) | V | 2016-04 | + | 3,99 | 4,00 | 601 | Hommages locaux | genre / procédure |
| Congrès (US) | V | 2016-11 | + | 7,11 | 7,17 | 274 | Session de fin de mandat : hommages | genre / procédure |
| Congrès (US) | V | 2016-12 | + | 4,88 | 4,91 | 364 | Adieux des sénateurs sortants (Boxer, Coats) | genre / procédure |
| Congrès (US) | V | 2017-03 | − | -5,20 | -5,49 | 615 | American Health Care Act (« Trumpcare », mars 2017) | appuyé par les mots |
| Congrès (US) | V | 2017-06 | + | 4,18 | 4,31 | 632 | Financial CHOICE Act (abrogation de Dodd-Frank) | supposé |
| Congrès (US) | V | 2017-09 | − | -4,36 | -4,69 | 706 | Amendements aux lois de finances ; ouragans | genre / procédure |
| Congrès (US) | V | 2018-10 | + | 9,18 | 9,54 | 112 | Octobre mince : hommages (eagle scouts) | genre / procédure |
| Congrès (US) | V | 2018-11 | + | 6,06 | 6,28 | 249 | Session de fin de mandat : adieux | genre / procédure |
| Congrès (US) | V | 2019-12 | − | -5,50 | -5,91 | 629 | Première destitution de Donald Trump (18 déc. 2019) | appuyé par les mots |
| Congrès (US) | V | 2021-01 | − | -5,34 | -5,76 | 216 | Assaut du Capitole et seconde destitution | appuyé par les mots |
| Congrès (US) | V | 2021-03 | − | -5,64 | -5,93 | 607 | Lois sur le vote (HR1), les armes ; American Rescue Plan | appuyé par les mots |
| Congrès (US) | V | 2021-05 | − | -4,07 | -4,44 | 440 | Conflit Israël–Gaza ; crimes de haine anti-asiatiques ; semaine de la police | appuyé par les mots |
| Congrès (US) | V | 2022-08 | + | 3,55 | 3,52 | 179 | Inflation Reduction Act (août 2022) | appuyé par les mots |
| Congrès (US) | V | 2022-11 | + | 4,21 | 4,46 | 190 | Désignations (bureaux de poste, anciens combattants) | genre / procédure |
| Congrès (US) | V | 2023-05 | − | -4,31 | -4,85 | 480 | Semaine de la police ; crise du plafond de la dette | appuyé par les mots |
| Congrès (US) | V | 2023-11 | − | -6,77 | -7,06 | 688 | Amendements aux lois de finances | genre / procédure |


## Bilan

- appuyé par les mots : 73
- genre / procédure : 44
- supposé : 13
- aucun événement identifié : 8

## Repères attendus (à vérifier, pas à forcer)

| Repère | Parlement | Mois examinés | Anomalie trouvée |
|---|---|---|---|
| 11 septembre 2001 | Congrès (US) | V 2001-09 z = -3.2; A 2001-09 z = +9.1; V 2001-10 z = +1.0; A 2001-10 z = +1.2 | A 2001-09 z = +9.1; V 2001-09 z = -3.2 |
| 11 septembre 2001 | Communes (UK) | V 2001-09 mois mince (< 100 discours); A 2001-09 mois mince (< 100 discours); V 2001-10 z = -0.2; A 2001-10 z = +1.0 | aucune (|z| ≤ 3) |
| Guerre d'Irak (mars 2003) | Congrès (US) | V 2003-03 z = +1.1; A 2003-03 z = +4.3; V 2003-04 z = -1.6; A 2003-04 z = +0.7 | A 2003-03 z = +4.3 |
| Guerre d'Irak (mars 2003) | Communes (UK) | V 2003-03 z = -0.0; A 2003-03 z = +0.8; V 2003-04 z = +1.0; A 2003-04 z = +1.1 | aucune (|z| ≤ 3) |
| Crise financière (sept.–oct. 2008) | Congrès (US) | V 2008-09 z = -0.7; A 2008-09 z = -0.2; V 2008-10 z = -0.2; A 2008-10 z = +1.2 | aucune (|z| ≤ 3) |
| Crise financière (sept.–oct. 2008) | Communes (UK) | V 2008-09 mois mince (< 100 discours); A 2008-09 mois mince (< 100 discours); V 2008-10 z = +5.3; A 2008-10 z = +0.6 | V 2008-10 z = +5.3 |
| Référendum Brexit (juin 2016) | Communes (UK) | V 2016-06 z = -0.5; A 2016-06 z = +0.2; V 2016-07 z = +0.3; A 2016-07 z = +4.4 | A 2016-07 z = +4.4 |
| COVID (mars–avril 2020) | Congrès (US) | V 2020-03 z = -1.3; A 2020-03 z = -0.4; V 2020-04 z = +0.4; A 2020-04 z = -1.0 | aucune (|z| ≤ 3) |

Fiches détaillées : [anomalies.md](anomalies.md). Figures : [fig_anomalies_uk.png](fig_anomalies_uk.png), [fig_anomalies_us.png](fig_anomalies_us.png)

## Limites

- Un mois anormal pour le modèle peut être un mois où le **vocabulaire** change (un sujet domine) sans changement de ton : les mots distinctifs le montrent, le modèle ne fait pas la différence.
- Le seuil |z| > 3 sur environ 300–370 mois : sous une loi normale, on attendrait environ 1 faux positif par série ; les queues des résidus sont plus épaisses que la normale.
- Les mois en bord de série (début / fin) ont une STL moins précise.
- L'attribution historique est un jugement : elle n'est « appuyée » que si les mots distinctifs la montrent.
