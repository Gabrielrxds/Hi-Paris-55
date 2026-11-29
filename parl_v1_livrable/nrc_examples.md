# NRC : 10 cas d'échec typiques

> **V/A selon notre modèle** : toutes les valeurs de valence (V) et d'arousal (A) de ce rapport sont des **prédictions** de notre modèle (TabM entraîné sur EmoBank, chaîne de la soumission valence 0,60 / arousal 0,72), pas des étiquettes humaines. Chaque résultat est donné **en brut** et **en résidu** (après retrait de l'effet de la longueur et de la part de « ! » / « ? », c'est-à-dire de la composition).

Discours courts (≤ 200 caractères) où le lexique NRC (`nrc_V`) et le modèle divergent le plus, dans trois familles : négation, temps / modalité, ironie. z = écart en écarts-types sur l'ensemble des discours EN. Le commentaire est notre lecture, pas une étiquette.

| # | Famille | Parlement | Texte | NRC (z) | Modèle (z) | Lecture |
|---|---|---|---|---|---|---|
| 1 | négation | Communes (UK) | « The hon. Gentleman does not know the answer. » | 0,708 (+3.30) | 0,467 (-0.68) | NRC compte « gentleman », « know », « answer » comme positifs et ignore « not » ; c'est un reproche. Le modèle descend sous la moyenne. |
| 2 | négation | Congrès (US) | « Mr. RYAN of Ohio. They have not made a mistake. » | 0,378 (-4.65) | 0,451 (-1.02) | « not … mistake » est une défense, donc plutôt positive ; NRC ne voit que « mistake » (z −4,7). |
| 3 | négation | Communes (UK) | « There is nothing wrong with fish and chips- » | 0,372 (-4.80) | 0,481 (-0.40) | « nothing wrong » est un éloge déguisé ; NRC lit « wrong » (z −4,8), le modèle reste près de la moyenne. |
| 4 | négation + modalité | Congrès (US) | « Mr. WELLSTONE. Mr. President, I will not object. » | 0,390 (-4.35) | 0,438 (-1.30) | Formule de consentement : « will not » vaut −0,65 dans NRC, d'où z −4,4 pour une phrase neutre. |
| 5 | modalité | Congrès (US) | « Mr. TALENT. Mr. Chairman, will the gentlewoman yield? » | 0,773 (+4.86) | 0,526 (+0.57) | « will » est noté comme le nom (la volonté, +0,40), « gentlewoman » et « yield » comme des mots positifs : une simple demande d'interruption sort à z +4,9. |
| 6 | modalité | Communes (UK) | « Will the hon. Gentleman give us the information now? » | 0,719 (+3.56) | 0,505 (+0.13) | Question de défi (« give us the information now? ») ; NRC +3,6 à cause de « will » et « gentleman ». |
| 7 | modalité | Communes (UK) | « No, I am afraid that I really must get on. » | 0,432 (-3.34) | 0,184 (-6.68) | Contre-exemple : ici c'est le MODÈLE qui se trompe (z −6,7, sans doute « afraid ») ; la phrase est une formule polie pour refuser de céder la parole. |
| 8 | ironie | Communes (UK) | « Of course he is not listening; he does not want to hear this and that is perfectly all right. » | 0,666 (+2.28) | 0,498 (-0.02) | Sarcasme : « perfectly all right » tire NRC vers le haut ; le modèle est neutre, il ne détecte pas non plus l'ironie. |
| 9 | ironie | Congrès (US) | « Mr. KINGSTON. Let me ask you this, because the Democrats keep talking about, of course, they want a balanced budget. Surely they have submitted a balanced budget; is that right? » | 0,590 (+0.44) | 0,463 (-0.77) | « Surely they have submitted a balanced budget; is that right? » : question rhétorique ; NRC légèrement positif, le modèle négatif. |
| 10 | ironie | Congrès (US) | « Mr. DELAHUNT. Well, congratulations once more. » | 0,776 (+4.91) | 0,657 (+3.34) | « Well, congratulations once more » : probablement ironique en contexte, mais NRC ET modèle la notent très positive (z +4,9 et +3,3). Sans contexte, aucun des deux ne peut le savoir. |
