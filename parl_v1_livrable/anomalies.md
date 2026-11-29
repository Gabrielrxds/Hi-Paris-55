# Anomalies — une fiche par mois anormal

> **V/A selon notre modèle** : toutes les valeurs de valence (V) et d'arousal (A) de ce rapport sont des **prédictions** de notre modèle (TabM entraîné sur EmoBank, chaîne de la soumission valence 0,60 / arousal 0,72), pas des étiquettes humaines. Chaque résultat est donné **en brut** et **en résidu** (après retrait de l'effet de la longueur et de la part de « ! » / « ? », c'est-à-dire de la composition).

Règle : résidu STL mensuel (période 12, robuste), z robuste = (r − médiane) / (1,4826 × MAD), |z| > 3, mois de 100 discours ou plus. **Rattachement par le texte d'abord** (mots distinctifs contre les ±6 mois, discours contributeurs), **ensuite seulement** par l'histoire. « Appuyé par les mots » = le fait proposé apparaît dans les termes distinctifs ; « supposé » = plausible par la date seulement.

## uk_commons|A|1991-10 — + z = 3.09 (résidu de composition : z = 1.90), 364 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : hospital (8.3); health service (7.2); route (7.2); east midlands (6.8); investment (6.6); residential (6.6); waiting lists (6.4); commissioner (6.4); coal and (6.4); health (6.2); lists (6.1); midlands (6.1); underfunding (6.1); and steel (6.0); training (6.0)

**Composition** : part <20 mots (mois) 0.135; part <20 mots (voisins) 0.131; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.210; part phrases « ? » (voisins) 0.167; mots par discours (mois) 76.514; mots par discours (voisins) 86.029

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.514) :

- id 1065252, 306 mots, arousal 0.544, contribution +0.0003 : « What has been striking about this debate is that, on such an important matter as the national health service, Conservative Members have not been prepared, or have not found the courage, to speak up for their constituents-for all their constituents on waiting lists in pain and anxiety, for all their … »
- id 455839, 72 mots, arousal 0.622, contribution +0.0003 : « Taking up a point made by Opposition Members, does my hon. Friend agree that much defence work is inherently dangerous, which is why so much scrupulous care is put into the training and operation of submarines? Does my hon. Friend also agree that the submarine service believes that it can be justifi… »
- id 455759, 376 mots, arousal 0.534, contribution +0.0003 : « I am glad that we did not miss that point. No one doubts the necessity of diplomatic and royal protection being carried out to whatever level or extent is necessary to preserve life and safety. However, the Commissioner's report refers to the enormous increase in manpower involved in such protection… »

**Fait historique proposé** : Débats sur le NHS (listes d'attente, hôpitaux)  
**Niveau d'appui** : aucun événement identifié  
**Commentaire** : Thème, pas un événement ; t bootstrap 2,2, proche du bruit.

## uk_commons|A|1992-03 — + z = 3.77 (résidu de composition : z = 2.83), 522 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : review (7.3); billion (7.1); borrowing (6.9); review body (6.8); petition (6.6); wage (6.5); election (6.5); the labour (6.5); labour party (6.5); party (6.5); minimum wage (6.4); charities (6.0); pay review (6.0); budget (5.9); somalia (5.8)

**Composition** : part <20 mots (mois) 0.167; part <20 mots (voisins) 0.130; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.165; part phrases « ? » (voisins) 0.177; mots par discours (mois) 83.973; mots par discours (voisins) 82.957

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.515) :

- id 459073, 191 mots, arousal 0.656, contribution +0.0006 : « I am sorry; the hon. Lady has just spoken and I shall not allow her to butt in now. I had not spoken before the hon. Member for Dunfermline, East, as everyone knows, and I tried twice, courteously, to intervene, but he would not let me. Why did I wish to intervene? It was because I found it truly un… »
- id 459049, 345 mots, arousal 0.572, contribution +0.0004 : « As the Father of the House and one who has sat in this place for 42 years under the eagle eye of seven Speakers, I wish to say a few words on behalf of Back Benchers wherever they may sit. I recall that it was Sir Winston Churchill who once said that parliamentary government was the worst form of go… »
- id 1066623, 370 mots, arousal 0.562, contribution +0.0004 : « My two hon. Friends will definitely get re-elected. With their majorities, they cannot but get back here, and the same applies to my hon. Friend the Member for Pontypridd (Dr. Howells). I know Pontypridd because I knew the previous Member. With his nice majority, my hon. Friend the Member for Pontyp… »

**Fait historique proposé** : Budget du 10 mars 1992 et veille de la dissolution (élection du 9 avril)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « borrowing », « election », « labour party ».

## uk_commons|A|1992-05 — + z = 3.31 (résidu de composition : z = 1.97), 419 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : congratulate (6.6); the election (6.1); remand (5.9); election (5.7); values (5.6); transport (5.4); york (5.3); national power (5.2); maiden (5.0); citizen (5.0); capital (5.0); shadow chancellor (4.9); pollution (4.8); subsidiarity (4.8); for transport (4.7)

**Composition** : part <20 mots (mois) 0.153; part <20 mots (voisins) 0.125; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.191; part phrases « ? » (voisins) 0.176; mots par discours (mois) 78.432; mots par discours (voisins) 83.336

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.514) :

- id 1066753, 391 mots, arousal 0.591, contribution +0.0009 : « May I first congratulate you, Madam Deputy Speaker, on your elevation to your important post. It is nice to see you there, and I thank you very much for calling me in daylight. I have heard many speeches tonight-I gather that I am the 55th speaker-many of which have turned on the question of the sov… »
- id 1066710, 399 mots, arousal 0.588, contribution +0.0009 : « May I also welcome you to the Chair, Mr. Deputy Speaker. It is the first occasion on which you have called me, but I certainly hope that it will not be the last, in view of the length of the Parliament that stretches ahead of us. The whole House is pleased to see you in the Chair. I also congratulat… »
- id 459363, 321 mots, arousal 0.554, contribution +0.0004 : « First, I congratulate you, Mr. Deputy Speaker, on your appointment. I remember a long while ago returning from exile to Pontefract and the first meeting of an education committee under your chairmanship. It is nice to be back with your fairness and firmness once again. We people from Pontefract must… »

**Fait historique proposé** : Rentrée du Parlement élu le 9 avril 1992  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « congratulate », « the election », « maiden ».

## uk_commons|A|1997-05 — + z = 7.73 (résidu de composition : z = 8.05), 223 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : the bank (8.5); congratulate (8.4); bank of (8.2); appointment (8.1); bank (7.6); congratulations (7.5); congratulate the (7.3); of england (6.8); my congratulations (6.6); right hon (6.6); minister's questions (6.6); select (6.5); the right (6.5); his new (6.5); questions the (6.1)

**Composition** : part <20 mots (mois) 0.148; part <20 mots (voisins) 0.111; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.165; part phrases « ? » (voisins) 0.171; mots par discours (mois) 81.197; mots par discours (voisins) 89.768

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.515) :

- id 488486, 176 mots, arousal 0.608, contribution +0.0009 : « I congratulate my hon. Friend on his appointment as Minister and on his election as Member of Parliament for the great steel-producing town of Newport. You and I, Madam Speaker, who have held only one party card in our lives, will know how difficult it is to switch to another party. After the putsch… »
- id 488379, 281 mots, arousal 0.573, contribution +0.0009 : « I will come back to the hon. Gentleman. The welcome fall in unemployment today has brought the rate down to around 6 per cent. on the claimant count and 7.5 per cent. on the labour force survey. Either way, the rate is lower than in any other major country in Europe. Those are the very countries who… »
- id 488356, 249 mots, arousal 0.569, contribution +0.0007 : « I congratulate my right hon. Friend the Member for Manchester, Gorton (Mr. Kaufman) on his characteristically brilliant and witty speech. He and I worked closely together in the dark days of the early 1980s in the Labour party. I salute him for his courage and determination over many years, and for … »

**Fait historique proposé** : Rentrée après la victoire travailliste ; indépendance de la Banque d'Angleterre (6 mai 1997)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « congratulate », « bank of england » ; mois mince (223 discours).

## uk_commons|A|1997-10 — + z = 4.41 (résidu de composition : z = 2.39), 190 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : cyprus (9.5); commonwealth (7.3); armed forces (7.1); armed (6.8); of defence (6.6); the commonwealth (6.6); the chancellor (6.6); ministry of (6.4); single currency (6.4); currency (6.3); the ministry (6.3); the armed (6.2); enlargement (6.1); magistrates (6.1); economic (6.0)

**Composition** : part <20 mots (mois) 0.142; part <20 mots (voisins) 0.118; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.214; part phrases « ? » (voisins) 0.159; mots par discours (mois) 92.247; mots par discours (voisins) 92.816

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.514) :

- id 490074, 341 mots, arousal 0.557, contribution +0.0008 : « I should like to return to a point that I spent too long mentioning in an earlier intervention. I am one of the sponsors of the private Member's Bill presented by my hon. Friend the Member for Worcester (Mr. Foster) and, as I have said, I am not an urban Member as I represent a large rural constitue… »
- id 490127, 297 mots, arousal 0.554, contribution +0.0007 : « I thank the right hon. Lady for her statement. I hope that she fully recovers her voice soon. I thank her for giving us two weeks' business-it is a precedent that we hope she will follow regularly. Will the right hon. Lady confirm that in the debate on student grants and loans on Tuesday, we shall h… »
- id 1079951, 335 mots, arousal 0.547, contribution +0.0006 : « I am pleased to have been successful in obtaining the first Adjournment debate on the first Wednesday after our return from the summer recess. I begin by declaring my interest in the matter. I have been to Cyprus on a number of occasions and, for five days last month, I was fortunate enough to be th… »

**Fait historique proposé** : Déclaration de Gordon Brown sur la monnaie unique (27 oct. 1997)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « single currency », « commonwealth » ; mois mince (190).

## uk_commons|A|1999-01 — + z = 3.97 (résidu de composition : z = 4.11), 607 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : the age (8.7); credit (8.2); of consent (8.2); families (7.7); age (7.7); family (7.6); age of (7.3); consent (6.6); nurses (6.5); gay (6.4); tax credits (6.3); family credit (6.3); saddam (6.0); credits (5.9); ombudsman (5.9)

**Composition** : part <20 mots (mois) 0.092; part <20 mots (voisins) 0.115; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.144; part phrases « ? » (voisins) 0.159; mots par discours (mois) 97.547; mots par discours (voisins) 99.822

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.515) :

- id 498594, 245 mots, arousal 0.589, contribution +0.0003 : « We are spending more on pensioners. We are spending more on child benefit-a record amount. We are able to do that for two reasons. First, we are maintaining prudent control of public spending overall and have set our spending for the next three years. People accept that that is the right thing to do… »
- id 498199, 323 mots, arousal 0.561, contribution +0.0003 : « As I will say later, the Bill proposes a sharing of responsibility between national and local taxpayers on decisions that are made locally. People expect public services to be delivered in the most effective and efficient way, meeting their expectations on cost and quality. They are more concerned w… »
- id 498516, 232 mots, arousal 0.561, contribution +0.0002 : « May I say to the hon. Lady in a friendly spirit that I would welcome her coming back to her homeland, going perhaps a little wider than Kilmacolm, where she was born, and talking to the National Farmers Union of Scotland about the substantial package of aid twice put together in the past year to hel… »

**Fait historique proposé** : Vote sur l'abaissement de l'âge du consentement homosexuel (janv. 1999)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « age of consent », « gay ».

## uk_commons|A|2001-06 — + z = 5.16 (résidu de composition : z = 5.11), 208 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : programming (10.3); the modernisation (8.4); modernisation (8.2); the house (7.5); last parliament (7.1); footpaths (7.1); house (7.0); modernisation committee (6.8); the queen's (6.6); queen's (6.2); queen's speech (6.1); back benchers (5.9); june (5.9); the programming (5.9); previous parliament (5.8)

**Composition** : part <20 mots (mois) 0.135; part <20 mots (voisins) 0.114; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.143; part phrases « ? » (voisins) 0.159; mots par discours (mois) 100.019; mots par discours (voisins) 97.722

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.515) :

- id 514449, 407 mots, arousal 0.555, contribution +0.0008 : « Sir, I would only suggest that I am referring to the motions in respect of the question of whether there is sufficient time to discuss them. Their import is so great that, having identified the principles behind them, I am arguing that there is not. That is the purpose of my reference. It is difficu… »
- id 1090315, 210 mots, arousal 0.581, contribution +0.0007 : « Steady, I do judo you know! It has been a time for dishing out rewards and settling scores, but the Prime Minister would be most unwise if he did not realise that it is a time for delivery, because delivery has been put off for so long. The Government succeeded in persuading the British people to gi… »
- id 514333, 268 mots, arousal 0.563, contribution +0.0006 : « First, I was one of the hon. Members who argued consistently about that in the previous Parliament. In fact, I gave the then Leader of the House, my right hon. Friend the Member for Derby, South (Margaret Beckett), a lot of aggravation about her not implementing the Liaison Committee report, " Shift… »

**Fait historique proposé** : Rentrée après l'élection du 7 juin 2001 (discours du Trône, modernisation)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « last parliament », « queen's », « modernisation ».

## uk_commons|A|2003-10 — − z = -4.03 (résidu de composition : z = -4.18), 680 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : nato (10.9); cannabis (9.9); dairy (8.7); pensioners (7.9); overcrowding (7.1); milk (6.9); incineration (6.8); elections (6.4); drugs (6.3); postal (6.2); smoking (6.2); capability (6.1); defence (6.0); november (5.9); register (5.9)

**Composition** : part <20 mots (mois) 0.100; part <20 mots (voisins) 0.107; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.180; part phrases « ? » (voisins) 0.162; mots par discours (mois) 97.793; mots par discours (voisins) 96.496

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.515) :

- id 1096321, 248 mots, arousal 0.469, contribution -0.0002 : « I do not accept that; the contribution made by recycling cooking oil should not be underestimated. My hon. Friend the Member for Sherwood (Paddy Tipping) asked how the 20p duty reduction was calculated. I understand that the reduction takes into account the environmental benefits of biofuels. The ca… »
- id 528684, 312 mots, arousal 0.482, contribution -0.0002 : « I have not begun to develop my argument yet. My hon. Friend says, in effect, that the promoters of the Bill want to take a belt-and-braces approach; as well as the new powers that they seek, they want to reserve the power to continue to use the old system. That is the core of his argument, which I h… »
- id 528306, 209 mots, arousal 0.466, contribution -0.0002 : « The hon. Gentleman outlines the difficulty in establishing in the Bill a precise definition that can cover the practical implications. That is why the handbook is so important, and why the surveillance commissioner has a very important role in monitoring the ways in which the surveillance powers out… »

**Fait historique proposé** : Mois sans thème dominant (OTAN, cannabis, produits laitiers)  
**Niveau d'appui** : aucun événement identifié  
**Commentaire** : 

## uk_commons|A|2004-07 — − z = -5.09 (résidu de composition : z = -4.48), 745 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : intelligence (11.1); war (10.4); the intelligence (8.9); butler (7.6); the war (7.1); to war (7.1); the butler (7.1); spending (6.7); amendments (6.5); detainees (6.4); the referendums (6.4); tough (6.0); zimbabwe (5.7); spending review (5.6); the spending (5.5)

**Composition** : part <20 mots (mois) 0.102; part <20 mots (voisins) 0.096; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.154; part phrases « ? » (voisins) 0.166; mots par discours (mois) 95.195; mots par discours (voisins) 97.277

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.515) :

- id 534033, 322 mots, arousal 0.459, contribution -0.0003 : « I beg to move amendment No. 1, in page 8, leave out lines 3 to 5 and insert- (6) In relation to a decision of the comptroller whether to issue an opinion under this section- for the purposes of section 101 below, only the person making the request under subsection (1) above shall be regarded as a pa… »
- id 533897, 391 mots, arousal 0.474, contribution -0.0002 : « I should like to make a couple of points about that. First, we have not received representations about that issue, which in itself suggests that it is not likely to be a significant problem. Secondly, it is not at all clear that an additional cost will be imposed on small schemes. That is completely… »
- id 534145, 266 mots, arousal 0.462, contribution -0.0002 : « I beg to move amendment No. 1, in page 4, line 30 at end insert- '(3A) In determining how to exercise his functions under this section, the Auditor General for Wales shall take into account the views of the Audit Committee as to the studies which he should undertake or promote under this section.'. … »

**Fait historique proposé** : Rapport Butler sur le renseignement avant la guerre d'Irak (14 juil. 2004)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « intelligence », « war », « butler » ; arousal en baisse : ton technique.

## uk_commons|A|2010-10 — − z = -3.41 (résidu de composition : z = -3.55), 1158 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : vote (12.8); the referendum (12.3); elections (10.4); electoral (10.3); the electoral (9.8); referendum (9.7); voters (9.5); amendment (9.3); voting (9.3); to vote (9.0); ballot (8.8); counting (8.5); seats (8.5); av (8.3); system (8.0)

**Composition** : part <20 mots (mois) 0.085; part <20 mots (voisins) 0.078; part phrases « ! » (mois) 0.003; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.186; part phrases « ? » (voisins) 0.181; mots par discours (mois) 88.364; mots par discours (voisins) 90.210

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.517) :

- id 573643, 358 mots, arousal 0.470, contribution -0.0002 : « No. He is just going to continue chuntering. Fine. My point is that quite often, voters must go through an unnecessarily onerous process to register for a postal vote. Likewise, the returning officer goes through far too many hoops. Sometimes it makes sense to make administrative savings when one ca… »
- id 573345, 323 mots, arousal 0.466, contribution -0.0002 : « There are three amendments in the group, which seek to clarify the role of the Electoral Commission in providing information about the voting systems on which the public will be asked to vote. I ask hon. Members to support Government amendment 264, which clarifies the Electoral Commission's role, ma… »
- id 573155, 320 mots, arousal 0.465, contribution -0.0002 : « I take the hon. Gentleman's point entirely. One of the reasons put forward for holding that referendum on 3 March is that there might be contamination between the referendum on further powers, the referendum on AV and the Assembly elections. That argument has been made by those in all parties in Wal… »

**Fait historique proposé** : Projet de loi sur le référendum sur le vote alternatif (AV)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : Sujet législatif technique (« referendum », « electoral »), pas un choc.

## uk_commons|A|2011-05 — − z = -3.74 (résidu de composition : z = -4.27), 1127 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : pakistan (10.8); green deal (9.5); energy (8.1); child care (8.1); corporation (8.0); in pakistan (7.8); baccalaureate (7.6); corporation tax (7.5); discards (7.4); english baccalaureate (6.9); the green (6.8); tax cut (6.7); child (6.7); green (6.7); products (6.6)

**Composition** : part <20 mots (mois) 0.070; part <20 mots (voisins) 0.076; part phrases « ! » (mois) 0.004; part phrases « ! » (voisins) 0.002; part phrases « ? » (mois) 0.197; part phrases « ? » (voisins) 0.183; mots par discours (mois) 93.276; mots par discours (voisins) 89.936

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.517) :

- id 579429, 362 mots, arousal 0.471, contribution -0.0002 : « I do not think that that is true. It is perfectly normal and reasonable for the Treasury to work with industry and individual companies to look at the particular problems that they face. That is exactly what the previous Government did, and they introduced field allowances. There is no substance at … »
- id 579788, 338 mots, arousal 0.470, contribution -0.0002 : « I beg to move, That this House-(1) approves the Fifteenth Report of the Committee on Standards and Privileges (House of Commons Paper No. 1023);(2) endorses the recommendation in paragraph 39; and(3) accordingly suspends Mr David Laws from the service of the House for a period of seven sitting days,… »
- id 579668, 286 mots, arousal 0.466, contribution -0.0001 : « Our assessment is that it is possible to make the case that because article 115 of the TFEU relates to the effective functioning of the single market, it is relevant to consider whether the proposal would affect the single market. There is also the question whether there is any problem that needs to… »

**Fait historique proposé** : Mois sans thème dominant  
**Niveau d'appui** : aucun événement identifié  
**Commentaire** : 

## uk_commons|A|2011-08 — + z = 6.35 (résidu de composition : z = 6.49), 102 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : police (28.2); the police (20.9); officers (18.0); policing (11.2); police officers (10.5); night (10.0); tottenham (9.8); police in (9.1); riots (9.1); water (8.6); cannon (8.5); riot (8.2); streets (7.9); surge (7.7); of officers (7.7)

**Composition** : part <20 mots (mois) 0.039; part <20 mots (voisins) 0.080; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.002; part phrases « ? » (mois) 0.174; part phrases « ? » (voisins) 0.184; mots par discours (mois) 88.618; mots par discours (voisins) 90.241

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.518) :

- id 581973, 358 mots, arousal 0.559, contribution +0.0016 : « I ask hon. Members to bear with me, because I am very conscious of the fact that many will wish to speak in the debate. I want to move on to the questions about the police reaction to the violence, because I know that hon. Members, like members of the public, are concerned about the speed and qualit… »
- id 581918, 128 mots, arousal 0.573, contribution +0.0008 : « I welcome what the Prime Minister has said about the death of Mark Duggan and about compensation for victims. In Tottenham, 45 people have lost their homes, which were burnt to the ground. They were running out of their homes carrying their children in their arms, and their cry is, "Where were the p… »
- id 581985, 99 mots, arousal 0.587, contribution +0.0008 : « My hon. Friend makes an excellent point. That is very worrying. I am a great believer in the "broken windows" approach to tackling crime. Allowing low-level disorder simply encourages further criminality in the same area. The next point to consider is why this situation was allowed to spiral out of … »

**Fait historique proposé** : Émeutes d'août 2011 ; Chambre rappelée le 11 août  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « riots », « tottenham », « police » ; une seule séance (102 discours).

## uk_commons|A|2012-06 — − z = -3.86 (résidu de composition : z = -3.66), 931 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : electoral (11.2); the electoral (10.1); register (9.6); adviser (8.7); school (8.0); electoral commission (7.5); vote (7.1); polling (7.0); registration (7.0); meals (6.9); pay (6.9); canvass (6.8); free school (6.7); bullying (6.7); the register (6.6)

**Composition** : part <20 mots (mois) 0.084; part <20 mots (voisins) 0.083; part phrases « ! » (mois) 0.002; part phrases « ! » (voisins) 0.002; part phrases « ? » (mois) 0.188; part phrases « ? » (voisins) 0.182; mots par discours (mois) 87.959; mots par discours (voisins) 87.621

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.519) :

- id 589036, 369 mots, arousal 0.475, contribution -0.0002 : « I, too, was a Minister in the Department for Business, Innovation and Skills, and I have no recollection or knowledge of a special adviser behaving in that way. I suggest that the special adviser was appointed because the Secretary of State had an agenda to take forward the bid and ensure it went th… »
- id 589488, 381 mots, arousal 0.478, contribution -0.0002 : « I mentioned in the debate on an earlier group of amendments the extraordinarily valuable work that has been done between the Electoral Commission and the Association of Chief Police Officers. That work, which has involved comparing notes and finding best practice, has brought it home to local police… »
- id 589037, 392 mots, arousal 0.485, contribution -0.0002 : « I must say to the hon. Gentleman that I am not sure that political advisers to the previous Government are likely to have given the most objective evidence commenting on the performance of the Secretary of State. I believe that there is a serious concern about the role that special advisers undertak… »

**Fait historique proposé** : Projet de loi sur l'inscription électorale  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : Sujet législatif technique, pas un choc.

## uk_commons|A|2014-09 — + z = 3.42 (résidu de composition : z = 2.64), 689 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : isil (14.6); iraq (12.8); parking (9.9); syria (9.8); military (8.4); in iraq (8.2); iraqi (8.2); nursery (7.9); nato (7.4); ofgem (7.4); iraq and (7.3); humanitarian (7.1); in syria (7.1); isis (7.1); action (7.0)

**Composition** : part <20 mots (mois) 0.080; part <20 mots (voisins) 0.074; part phrases « ! » (mois) 0.002; part phrases « ! » (voisins) 0.002; part phrases « ? » (mois) 0.179; part phrases « ? » (voisins) 0.175; mots par discours (mois) 96.885; mots par discours (voisins) 90.431

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.520) :

- id 606983, 407 mots, arousal 0.649, contribution +0.0008 : « Some of my colleagues have talked about parking arrangements needing to change so that instead of getting a ticket at the beginning of their stay, people pay at the end. South Derbyshire has free car parking for everything, but it does not have a hospital, so my constituents have to travel to Burton… »
- id 607160, 304 mots, arousal 0.584, contribution +0.0003 : « I take the hon. Gentleman's point on board. There are a number of issues involved. I hope that today we are sending a message to the public to be wise and careful and to think before they shop, and sending a message to the Government to ask, "Can we look again at the legislation? It's not good enoug… »
- id 607204, 360 mots, arousal 0.563, contribution +0.0002 : « As a layperson, not someone with a legal background, I fully recognise some of the arguments the hon. Member for Hexham (Guy Opperman) makes, but my hon. Friend the Member for Edinburgh North and Leith (Mark Lazarowicz) is exactly right: for the last several years, there has been constitutional bick… »

**Fait historique proposé** : Rappel du 26 sept. 2014 : vote des frappes contre l'EI en Irak  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « isil », « iraq », « syria ».

## uk_commons|A|2016-07 — + z = 4.43 (résidu de composition : z = 4.07), 899 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : nuclear (13.4); weapons (12.9); channel (9.5); eu nationals (8.7); nationals (8.6); universities (7.6); teachers (7.1); iraq (7.1); providers (7.0); gibraltar (6.8); pupils (6.8); parents (6.6); spain (6.6); new prime (6.6); energy (6.2)

**Composition** : part <20 mots (mois) 0.067; part <20 mots (voisins) 0.075; part phrases « ! » (mois) 0.002; part phrases « ! » (voisins) 0.003; part phrases « ? » (mois) 0.168; part phrases « ? » (voisins) 0.175; mots par discours (mois) 92.482; mots par discours (voisins) 91.770

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.523) :

- id 622708, 395 mots, arousal 0.621, contribution +0.0005 : « The Bill comes before us at a time of great change, the most important of those changes being my birthday today. It was not that long ago that I was sitting in the Minister's place. In those days, I looked more like Denzel Washington; today, I look like Forest Whitaker. Last week's reshuffle saw the… »
- id 622562, 359 mots, arousal 0.623, contribution +0.0004 : « I completely agree. I am sure all of us in the Chamber have similar stories and have had similar emails and letters. Gatwick airport is the gateway to the United Kingdom. Some 40 million people come to Gatwick airport currently, let alone if a second runway is positioned there. What an impression th… »
- id 622495, 316 mots, arousal 0.623, contribution +0.0004 : « My hon. Friend, who takes a consistent and committed interest in these matters, is absolutely correct, and the precise intention of this motion is to flush out those issues and ensure that the Government do precisely as he says. In the aftermath of the leave vote, the Government's own external advis… »

**Fait historique proposé** : Vote sur le renouvellement de Trident (18 juil. 2016) ; statut des Européens après le référendum  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « nuclear weapons », « eu nationals ».

## uk_commons|A|2017-02 — − z = -3.83 (résidu de composition : z = -3.44), 1247 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : new clause (12.3); clause (11.7); white paper (8.2); the white (8.2); ivory (6.9); palestinian (6.8); new clauses (6.7); referendum (6.7); amendments (6.5); new (6.5); white (6.4); amendment (5.9); vote (5.8); heathrow (5.6); trump (5.5)

**Composition** : part <20 mots (mois) 0.083; part <20 mots (voisins) 0.073; part phrases « ! » (mois) 0.004; part phrases « ! » (voisins) 0.002; part phrases « ? » (mois) 0.166; part phrases « ? » (voisins) 0.179; mots par discours (mois) 89.405; mots par discours (voisins) 88.212

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.523) :

- id 627309, 323 mots, arousal 0.478, contribution -0.0001 : « This is the longest-running conflict in the modern era and its solution seems further away than ever, but its very intractability is a reason why we should rededicate ourselves to trying to move the process forward. Every time the international community has considered the competing claims in the re… »
- id 1138586, 375 mots, arousal 0.490, contribution -0.0001 : « I shall deal with the point in some detail when I speak about amendment 3. However, I agree that the thrust of the Bill is to enable community stations to go on to DAB. Theoretically they are already able to do so, but at present the scale is so large that very few operators of community stations ha… »
- id 626897, 224 mots, arousal 0.475, contribution -0.0001 : « Consultation is always important. The two issues are interlinked. Many hospitals are situated in and around town centres, and that can cause all sorts of pressures. The measures in the Bill would have a beneficial effect if the local authorities used them positively. If authorities decide to lower c… »

**Fait historique proposé** : Loi de notification du retrait de l'UE, examen des amendements  
**Niveau d'appui** : genre / procédure  
**Commentaire** : « new clause », « amendments » : débat procédural.

## uk_commons|A|2018-03 — + z = 4.27 (résidu de composition : z = 4.58), 1693 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : leveson (9.5); russia (9.2); hate crime (8.8); russian (8.4); hate (7.8); inquiry (7.7); the russian (7.3); school meals (7.3); putin (7.0); meals (6.9); free school (6.9); covenant (6.8); fisheries (6.8); allegations (6.7); fisheries policy (6.5)

**Composition** : part <20 mots (mois) 0.082; part <20 mots (voisins) 0.076; part phrases « ! » (mois) 0.003; part phrases « ! » (voisins) 0.002; part phrases « ? » (mois) 0.171; part phrases « ? » (voisins) 0.167; mots par discours (mois) 87.820; mots par discours (voisins) 90.961

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.523) :

- id 635840, 344 mots, arousal 0.610, contribution +0.0002 : « I am terribly sorry that the hon. Gentleman is not going to stay for the entirety of the debate. He regularly contributes to debates on this topic, but rarely stays around for the responses. If he wants to raise the issue of misandry, he is perfectly able to do so. To date, he has not. He has every … »
- id 636770, 404 mots, arousal 0.597, contribution +0.0002 : « That sounds like an absolutely wonderful initiative, and I hope that it is rolled out to many more organisations. We should all be working with local business communities to champion the potential of people with autism in the workplace. They have great skills to offer and should certainly be given t… »
- id 636189, 357 mots, arousal 0.590, contribution +0.0002 : « I thank the right hon. Lady for saying that, because I have those conversations all the time. When I trotted over to DExEU to read the wonderful insight reports that we were meant to see, I was absolutely appalled by the poor quality of analysis that would be devastating for the people I represent. … »

**Fait historique proposé** : Empoisonnement de Salisbury (Skripal, 4 mars 2018)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « russia », « putin ».

## uk_commons|V|1989-12 — + z = 3.99 (résidu de composition : z = 3.60), 863 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : psa (8.6); the psa (8.5); socialism (8.1); fishing (7.6); television (7.3); conservation measures (6.7); conservation (6.6); the management (6.2); broadcasting (6.2); refugees (6.1); drugs (5.8); barrage (5.8); ethiopia (5.8); the barrage (5.7); management (5.7)

**Composition** : part <20 mots (mois) 0.153; part <20 mots (voisins) 0.126; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.168; part phrases « ? » (voisins) 0.166; mots par discours (mois) 82.414; mots par discours (voisins) 85.791

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.487) :

- id 1059744, 355 mots, valence 0.564, contribution +0.0004 : « Competitive bids were sought from British shipyards for a batch of between one and four type 23s. Three yards-Cammell Laird Shipbuilders in Birkenhead, Swan Hunter Shipbuilders in Newcastle upon Tyne and Yarrow Shipbuilders in Glasgow-responded, and it has been an extremely keen and commercial compe… »
- id 443083, 331 mots, valence 0.560, contribution +0.0003 : « To dealers. These things move along. . An individual may sell a puppy to a puppy farm. I am willing to consider what the right hon. Gentleman is saying, but we must ensure that any change in the law results in good, effective law that can be applied. If one could ensure by granting increased rights … »
- id 442604, 220 mots, valence 0.594, contribution +0.0003 : « The House will have noticed the remarkable contrast between my hon. Friend the Minister for Sport, who gave way generously to those who wished to intervene, and the hon. Member for Dagenham (Mr. Gould), who did not give way at all. I am not surprised, because my hon. Friend, like myself, is an ex-Ol… »

**Fait historique proposé** : Mois sans thème dominant  
**Niveau d'appui** : aucun événement identifié  
**Commentaire** : 

## uk_commons|V|1990-02 — + z = 4.57 (résidu de composition : z = 4.62), 1129 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : south africa (11.3); africa (11.2); grand (8.5); race (7.7); city (7.3); birmingham (7.3); ivory (7.1); mandela (7.0); african (7.0); sanctions (6.7); in south (6.7); navy (6.7); city council (6.5); royal navy (6.2); the student (6.1)

**Composition** : part <20 mots (mois) 0.110; part <20 mots (voisins) 0.138; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.160; part phrases « ? » (voisins) 0.164; mots par discours (mois) 83.640; mots par discours (voisins) 84.232

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.488) :

- id 444458, 304 mots, valence 0.558, contribution +0.0002 : « The Government welcome this opportunity, provided by the Opposition, to trumpet the continuing success of our energy policies, the continuing progress of our policies to improve the environment and the continuing success of our policies on privatisation. The debate has been all too short, but some t… »
- id 444311, 258 mots, valence 0.570, contribution +0.0002 : « Because I have read pretty well every word. I have read nearly all the debates, so I know. The Opposition have made no impact and have lost the intellectual argument throughout. That is a great credit to my hon. Friends who have spoken in the debate-in particular, to my hon. Friend the Under-Secreta… »
- id 1060373, 349 mots, valence 0.543, contribution +0.0002 : « I must tell my hon. Friend that I am not giving way to her, so she had better save her breath for when she makes her speech. It is to legislate for occasional dispensation only that the measure is brought before the House. Our own parliamentary Ecclesiastical Committee has likewise by a majority end… »

**Fait historique proposé** : Libération de Nelson Mandela (11 févr. 1990)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « south africa », « mandela », « sanctions ».

## uk_commons|V|1991-12 — − z = -3.25 (résidu de composition : z = -3.76), 766 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : community (7.0); law (6.4); garscadden (5.9); social (5.8); heat (5.8); and power (5.8); per cent (5.8); cent (5.8); the community (5.7); leicester (5.6); european (5.6); socialism (5.5); the law (5.5); rose (5.5); monetary (5.3)

**Composition** : part <20 mots (mois) 0.136; part <20 mots (voisins) 0.130; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.168; part phrases « ? » (voisins) 0.173; mots par discours (mois) 79.274; mots par discours (voisins) 84.563

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.489) :

- id 1065767, 372 mots, valence 0.401, contribution -0.0005 : « I am prepared to give way to the hon. Gentleman, but he continues to interrupt from a sedentary position, irrespective of your ruling, Madam Deputy Speaker. Hull city council, which Ministers accept is a good, efficiently run council, wanted to enforce the law, but, in practice, it cannot be enforce… »
- id 1065708, 286 mots, valence 0.385, contribution -0.0005 : « Many young people will be deterred from joyriding by this Bill. First, not only the person doing the driving away will be liable to the penalties under the Bill : all the other people in the car will be. That is an extension of the existing offence of taking and driving away. Such people will also b… »
- id 456886, 336 mots, valence 0.428, contribution -0.0003 : « At present, 15 and 16-year-olds may receive a sentence of only one year's custody unless they are guilty of an offence likely to carry a penalty of more than 14 years--usually rape, domestic burglary, murder, arson and such offences. That will not change. To answer my hon. Friend's question directly… »

**Fait historique proposé** : Sommet de Maastricht (déc. 1991), chapitre social  
**Niveau d'appui** : supposé  
**Commentaire** : « community », « social » compatibles ; t −2,2.

## uk_commons|V|1992-03 — − z = -4.03 (résidu de composition : z = -4.20), 522 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : review (7.3); billion (7.1); borrowing (6.9); review body (6.8); petition (6.6); wage (6.5); election (6.5); the labour (6.5); labour party (6.5); party (6.5); minimum wage (6.4); charities (6.0); pay review (6.0); budget (5.9); somalia (5.8)

**Composition** : part <20 mots (mois) 0.167; part <20 mots (voisins) 0.130; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.165; part phrases « ? » (voisins) 0.177; mots par discours (mois) 83.973; mots par discours (voisins) 82.957

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.489) :

- id 1066525, 355 mots, valence 0.416, contribution -0.0006 : « I am grateful for the hon. Gentleman's tribute to Lord Colville and the prison staff. His first question related to the de facto arrangements within Belfast prison. Following representations in 1990 by certain public representatives, the Government introduced new unlock arrangements to reduce the po… »
- id 458971, 351 mots, valence 0.434, contribution -0.0004 : « What our country needed today was a Budget for strengthening Britain and promoting sustainable recovery out of the recession caused by the Government. What we got was a Budget to try to bribe voters with borrowed money which they will have to repay. The borrowing that the Government are raising to f… »
- id 1066625, 338 mots, valence 0.440, contribution -0.0004 : « The hon. Member for Lancashire, West (Mr. Hind) was correct when he said that recovery is slow. I would say that it is imperceptible. There are many people, especially my constituents, who fail to find any evidence of it. They have suffered massive unemployment for many years. When I opened my mail … »

**Fait historique proposé** : Budget de mars 1992 et campagne  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : Même mois que l'anomalie d'arousal.

## uk_commons|V|1993-04 — − z = -3.11 (résidu de composition : z = -3.23), 789 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : amendment no (9.2); lottery (8.9); driving (8.7); disabled (8.5); tests (8.1); new clause (8.1); teachers (7.7); the post (7.4); referendum (7.2); post office (7.2); amendment (6.9); on amendment (6.9); national lottery (6.5); vote on (6.4); person (6.3)

**Composition** : part <20 mots (mois) 0.114; part <20 mots (voisins) 0.109; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.165; part phrases « ? » (voisins) 0.170; mots par discours (mois) 92.602; mots par discours (voisins) 86.602

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.490) :

- id 465289, 224 mots, valence 0.400, contribution -0.0003 : « Notwithstanding the gibes about the news industry that have been made by hon. Members on both sides of the House, the Foreign Secretary should be warned that the impression that there is a consensus of complacency while genocide goes on is strong among the people of Britain. The political leadership… »
- id 1069505, 167 mots, valence 0.383, contribution -0.0002 : « I thank my hon. Friend. I was coming to that point. I have consistently said for a long time that sexual manners are a moral responsibility. The Bill addresses an extremely serious offence and children who commit it should not think they can get away with it because they will be charged with the min… »
- id 465530, 381 mots, valence 0.447, contribution -0.0002 : « I support new clause 1. As a practising journalist for 25 years I have always believed that self-regulation regulates the press most effectively. I am a member of the NUJ. I am not employed by News International. I was reared in the great editorial tradition of Beaverbrook on the Sunday Express, und… »

**Fait historique proposé** : Projet de loi de Maastricht en commission (amendements)  
**Niveau d'appui** : genre / procédure  
**Commentaire** : « amendment no », « new clause ».

## uk_commons|V|1993-06 — − z = -4.77 (résidu de composition : z = -5.43), 882 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : employees (9.4); rosyth (9.1); boundary (8.2); party (8.2); nuclear (8.2); donations (7.8); trade unions (7.5); trade union (7.3); unions (7.1); employers (7.1); june (7.0); nadir (6.9); conservative party (6.9); the boundary (6.8); the conservative (6.7)

**Composition** : part <20 mots (mois) 0.117; part <20 mots (voisins) 0.109; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.175; part phrases « ? » (voisins) 0.167; mots par discours (mois) 83.525; mots par discours (voisins) 88.615

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.490) :

- id 466920, 195 mots, valence 0.352, contribution -0.0004 : « I would like children to look up to those role models that I respected when I was young-God, my father and the village policeman. They are the role models that I have in mind. Pathetic parents lead to badly behaved children and that leads to trouble in schools. With the abolition of corporal punishm… »
- id 1069864, 403 mots, valence 0.430, contribution -0.0003 : « It is silly for people in the same party when they have a disagreement to resort to that sort of personal abuse which is uncharacteristic of Members of the House. I am aware that when I was a Minister my hon. Friend the Member for Teignbridge (Mr. Nicholls) was one of those who thought that I was no… »
- id 466483, 224 mots, valence 0.397, contribution -0.0003 : « On a point of order, Madam Speaker. I ask for your help in protecting the rights and responsibilities of hon. Members. As you know, the miners who were made redundant in pits last week have been declared voluntarily redundant, and that means that they do not have mortgage protection insurance which … »

**Fait historique proposé** : Réforme des syndicats, dons aux partis, chantier de Rosyth  
**Niveau d'appui** : supposé  
**Commentaire** : 

## uk_commons|V|1995-06 — − z = -4.48 (résidu de composition : z = -4.58), 910 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : agents (7.3); the coal (7.1); coal authority (6.8); inquiry (6.7); gloucestershire (6.6); quiet (6.4); crown agents (6.0); the stock (6.0); stock exchange (5.9); brent (5.8); parish (5.6); national parks (5.6); crown (5.5); council (5.4); cycling (5.4)

**Composition** : part <20 mots (mois) 0.109; part <20 mots (voisins) 0.108; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.188; part phrases « ? » (voisins) 0.179; mots par discours (mois) 87.851; mots par discours (voisins) 87.248

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.492) :

- id 478590, 327 mots, valence 0.413, contribution -0.0003 : « I agree with every word that my hon. Friend has said. I know that he encounters such problems, because he represents a rural area. I give the Government credit for introducing the measure as part of the Criminal Justice and Public Order Act 1994, but in many parts of the country it is not being impl… »
- id 478385, 393 mots, valence 0.430, contribution -0.0003 : « The hon. Gentleman is critical of his Government. I was quoting a statement of Government policy on drugs in Scotland, that drug misuse tends to flourish in conditions of deprivation. I agree that it flourishes under many other conditions, but one must look for some explanation of the prevalence of … »
- id 1074955, 303 mots, valence 0.417, contribution -0.0003 : « Before I was so interestingly interrupted, I was talking about chill-out rooms. They are not for indignant shareholders of privatised power companies, or even for hon. Members, but for people at rave parties who are exposed to the risk of dehydration and fatigue in a context where drugs such as ecst… »

**Fait historique proposé** : Mois sans thème dominant (Crown Agents, Coal Authority)  
**Niveau d'appui** : aucun événement identifié  
**Commentaire** : La crise de leadership de Major (juin 1995) n'apparaît pas dans les mots.

## uk_commons|V|1996-02 — − z = -3.13 (résidu de composition : z = -2.02), 1019 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : scott (10.0); richard (9.8); sir (9.3); guidelines (8.9); sir richard (8.4); the attorney (8.3); attorney (8.2); attorney general (8.1); police (7.6); the guidelines (7.4); employer (7.2); report (7.1); the scott (6.9); export (6.5); the security (6.5)

**Composition** : part <20 mots (mois) 0.108; part <20 mots (voisins) 0.109; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.179; part phrases « ? » (voisins) 0.182; mots par discours (mois) 85.037; mots par discours (voisins) 88.096

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.490) :

- id 1076441, 303 mots, valence 0.399, contribution -0.0003 : « Not at the moment. That is very important. We all know how appalling torture is when it is used on an institutional basis by a nation or a particular regime or when it is used by individuals or criminals against others. Who could forget the appalling television pictures of our RAF service men who ha… »
- id 482086, 359 mots, valence 0.428, contribution -0.0003 : « I am sorry that my hon. Friend the Member for Roxburgh and Berwickshire (Mr. Kirkwood) did not manage to have the order withdrawn, because it would have been nice to see Scottish Office Ministers being sent back to the drawing board. The annual debate on the housing support grant never seems to chan… »
- id 481755, 335 mots, valence 0.433, contribution -0.0002 : « I have made it clear that we intend to announce the outcome of the consultation process that follows the local government commission's new review and to introduce the orders as soon as we are able to do so. I do not want it to last longer than anybody else. As the hon. Gentleman said, quite fairly, … »

**Fait historique proposé** : Rapport Scott sur les ventes d'armes à l'Irak (15 févr. 1996)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « scott », « sir richard », « attorney general ».

## uk_commons|V|1996-04 — − z = -3.99 (résidu de composition : z = -4.63), 842 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : forum (14.6); amendment (14.2); negotiations (13.2); the forum (12.6); amendments (11.9); the negotiations (11.4); parties (11.3); ireland (10.9); powers (10.7); the amendment (10.3); northern ireland (8.6); northern (8.5); the bill (8.4); unionist (8.1); amendment no (8.0)

**Composition** : part <20 mots (mois) 0.106; part <20 mots (voisins) 0.111; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.158; part phrases « ? » (voisins) 0.185; mots par discours (mois) 96.652; mots par discours (voisins) 86.524

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.490) :

- id 483009, 375 mots, valence 0.429, contribution -0.0003 : « No. I cannot give way; I do not have time. A completely different solution is advanced whenever the farmers unions are involved. I know that they play a vital role in the economy, but farmers in this country always get special treatment. The miners are told that it is the market, but we have to make… »
- id 483171, 385 mots, valence 0.446, contribution -0.0002 : « I very much welcome that contribution. It underlines my point that the procedure is not defined with sufficient clarity. We need a genuinely independent chairman who is respected by the elected representatives within the forum. Paragraph 22 of Cmnd. 3232 refers, rightly, to the business committee. W… »
- id 1076996, 321 mots, valence 0.440, contribution -0.0002 : « Naturally, you are correct, Madam Deputy Speaker. I shall briefly respond to my right hon. Friend. With all due respect, the question whether we would extradite to countries that have introduced penalties that are unacceptable to us-such as the death penalty-is bogus. This point has been made before… »

**Fait historique proposé** : Loi sur l'entrée en négociations en Irlande du Nord (forum)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « forum », « negotiations », « ireland ».

## uk_commons|V|1996-11 — − z = -5.09 (résidu de composition : z = -4.95), 968 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : sentence (8.0); handguns (7.9); hong kong (6.9); hong (6.9); kong (6.9); weapons (6.7); supervision (6.6); crime (6.2); directive (5.9); guns (5.9); gun (5.8); gold (5.7); french (5.7); firearms (5.6); hamilton (5.6)

**Composition** : part <20 mots (mois) 0.115; part <20 mots (voisins) 0.114; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.190; part phrases « ? » (voisins) 0.175; mots par discours (mois) 84.569; mots par discours (voisins) 88.579

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.489) :

- id 486104, 369 mots, valence 0.422, contribution -0.0003 : « At the beginning of the debate, the hon. Member for Islington, South and Finsbury (Mr. Smith) referred with approbation to many quotations about the so-called " crisis in the health service." He gave a further quote, that it was " close to collapse", and said that it was in the " worst position for … »
- id 1078026, 339 mots, valence 0.426, contribution -0.0003 : « Scottish people who may have the misfortune to see the hon. Member for Hamilton (Mr. Robertson) on " Scottish Lobby" on Sunday will be wholly mystified about what he is doing in his party. As you rightly ruled, Mr. Deputy Speaker, were the reasoned amendment to be accepted, the Bill would fall. Thos… »
- id 486059, 276 mots, valence 0.423, contribution -0.0002 : « As my right hon. Friend says, in some cases they are the same people; in others, for example, there will be a husband on the county council and a wife on one of the borough council Labour groups, or other forms of " partners" that the Labour party so often go in for, with one partner on the county c… »

**Fait historique proposé** : Loi sur les armes après Dunblane (interdiction des armes de poing)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « handguns », « weapons ».

## uk_commons|V|1996-12 — − z = -4.84 (résidu de composition : z = -4.73), 614 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : currency (8.6); breach (8.6); breach of (8.3); single (7.9); single currency (7.6); the peace (7.4); court (7.2); advice (7.0); medical (6.7); budget (6.4); green (6.4); peace (6.3); health (6.2); harassment (6.1); courts (5.8)

**Composition** : part <20 mots (mois) 0.122; part <20 mots (voisins) 0.112; part phrases « ! » (mois) 0.002; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.165; part phrases « ? » (voisins) 0.174; mots par discours (mois) 88.406; mots par discours (voisins) 88.062

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.490) :

- id 486501, 389 mots, valence 0.438, contribution -0.0004 : « I am a little concerned about the amendment, not because I disagree with the sentiments that have been expressed, but because I wonder whether it is absolutely necessary. I want to make a few points about breach of the peace generally. At the moment, the definition of a breach of the peace is wide a… »
- id 486760, 391 mots, valence 0.439, contribution -0.0004 : « I am a little concerned about the amendment, not because I disagree with the sentiments that have been expressed, but because I wonder whether it is absolutely necessary. I want to make a few points about breach of the peace generally. At the moment, the definition of a breach of the peace is wide a… »
- id 486496, 333 mots, valence 0.440, contribution -0.0003 : « On a point of order, Madam Speaker. I apologise for giving you only relatively short notice of my point of order, but it is on a serious matter that has been brought to my attention. Yesterday, I tabled four questions. The first was to the Lord Chancellor's Department, asking whether the new Lord Ch… »

**Fait historique proposé** : Débats sur la monnaie unique  
**Niveau d'appui** : supposé  
**Commentaire** : 

## uk_commons|V|1997-05 — + z = 14.42 (résidu de composition : z = 14.26), 223 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : the bank (8.5); congratulate (8.4); bank of (8.2); appointment (8.1); bank (7.6); congratulations (7.5); congratulate the (7.3); of england (6.8); my congratulations (6.6); right hon (6.6); minister's questions (6.6); select (6.5); the right (6.5); his new (6.5); questions the (6.1)

**Composition** : part <20 mots (mois) 0.148; part <20 mots (voisins) 0.111; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.165; part phrases « ? » (voisins) 0.171; mots par discours (mois) 81.197; mots par discours (voisins) 89.768

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.489) :

- id 488356, 249 mots, valence 0.603, contribution +0.0016 : « I congratulate my right hon. Friend the Member for Manchester, Gorton (Mr. Kaufman) on his characteristically brilliant and witty speech. He and I worked closely together in the dark days of the early 1980s in the Labour party. I salute him for his courage and determination over many years, and for … »
- id 488486, 176 mots, valence 0.584, contribution +0.0009 : « I congratulate my hon. Friend on his appointment as Minister and on his election as Member of Parliament for the great steel-producing town of Newport. You and I, Madam Speaker, who have held only one party card in our lives, will know how difficult it is to switch to another party. After the putsch… »
- id 1079246, 229 mots, valence 0.556, contribution +0.0008 : « The debate today is not only about devolution but about the position of the constitution generally. I am sure that the right hon. Member for Devizes (Mr. Ancram) appreciates that. I thank him on behalf of the Secretary of State for Scotland-my right hon. Friend the Member for Glasgow, Anniesland (Mr… »

**Fait historique proposé** : Rentrée après l'élection de 1997 (félicitations, Banque d'Angleterre)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : z = 14 : la plus forte anomalie de valence des Communes ; mois mince (223).

## uk_commons|V|1998-01 — + z = 4.08 (résidu de composition : z = 4.23), 811 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : parliament (13.1); welsh (12.1); assembly (10.8); westminster (10.5); the welsh (9.8); scottish (9.6); the scottish (9.5); the parliament (9.2); welsh assembly (8.8); powers (8.7); the assembly (8.2); sovereignty (8.0); scottish parliament (7.9); transfer (7.7); candidates (7.3)

**Composition** : part <20 mots (mois) 0.117; part <20 mots (voisins) 0.122; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.151; part phrases « ? » (voisins) 0.160; mots par discours (mois) 98.096; mots par discours (voisins) 94.868

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.490) :

- id 492042, 339 mots, valence 0.561, contribution +0.0003 : « I congratulate the hon. Member for Weaver Vale (Mr. Hall) on his success in the ballot and on introducing the Bill. It gives me particular pleasure to say that because-he will not realise this-I was born and raised in Northwich and attended Sir John Deane's grammar school in his constituency. I vivi… »
- id 491997, 312 mots, valence 0.561, contribution +0.0003 : « I welcome the Liberal Democrat Supply day, for which we are grateful, and the opportunity to debate our motion on the beef on the bone ban-an opportunity that is warmly welcomed by hon. Members on both sides of the House. I hope that the motion will receive all-party support. As the right hon. Membe… »
- id 491737, 301 mots, valence 0.560, contribution +0.0003 : « That is a good point and I hope that the Minister will deal specifically with it. I submit that the geography of any boundary must always be a special consideration, because we cannot start to look at any boundary without the geography. The wording is deficient and I believe, in a non-partisan way, … »

**Fait historique proposé** : Lois de dévolution (Parlement écossais, Assemblée galloise)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : 

## uk_commons|V|1998-06 — − z = -5.08 (résidu de composition : z = -5.45), 887 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : decommissioning (12.3); the agreement (9.6); prisoners (9.4); class (8.7); agreement (8.5); courts (8.3); violence (8.1); football (8.0); the courts (7.6); release (7.5); release of (7.4); released (7.3); terrorist (7.0); class sizes (7.0); sizes (6.7)

**Composition** : part <20 mots (mois) 0.127; part <20 mots (voisins) 0.121; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.163; part phrases « ? » (voisins) 0.159; mots par discours (mois) 98.647; mots par discours (voisins) 96.708

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.490) :

- id 1082234, 312 mots, valence 0.370, contribution -0.0004 : « I am grateful for that helpful intervention. Adair was certainly involved in such activity, although I believe that he was also involved in much of the other kind. Attempted murder is another issue. Let us suppose that someone is caught planting a large bomb, with the intention of causing the death … »
- id 495433, 374 mots, valence 0.423, contribution -0.0003 : « I reject utterly the observations made by the hon. Member for Basingstoke (Mr. Hunter). Far from being an obscenity, the Bill is a political inevitability, as my hon. Friend the Member for Newry and Armagh (Mr. Mallon) said in his quite remarkable speech. I hesitate to involve myself in debates of t… »
- id 1082359, 334 mots, valence 0.415, contribution -0.0003 : « It is even worse than that. My hon. Friend points out a contradiction, but there is an implicit reduction in local discretion. Local education authorities have to prioritise and, with governors and parents, they may decide to place more emphasis on factors other than class size. The Government's bla… »

**Fait historique proposé** : Libération anticipée des prisonniers paramilitaires après l'accord du Vendredi saint  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « decommissioning », « prisoners », « release ».

## uk_commons|V|1999-02 — + z = 3.27 (résidu de composition : z = 3.41), 843 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : hereditary (13.7); peers (12.5); of lords (11.7); lords (10.6); house of (10.5); hereditary peers (10.1); the hereditary (9.3); reform (8.7); upper (8.3); the upper (8.2); upper house (8.1); second chamber (8.1); hereditary principle (7.7); bmw (6.9); principle (6.8)

**Composition** : part <20 mots (mois) 0.110; part <20 mots (voisins) 0.113; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.143; part phrases « ? » (voisins) 0.162; mots par discours (mois) 103.233; mots par discours (voisins) 98.978

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.490) :

- id 1083622, 310 mots, valence 0.597, contribution +0.0004 : « I congratulate my hon. Friend the Member for Sittingbourne and Sheppey (Mr. Wyatt) on securing this debate. His commitment to reading, to books and to the part that books can play in the life of our society is well known in the House. I also thank my hon. Friend the Member for Ilford, North (Ms Perh… »
- id 498701, 347 mots, valence 0.565, contribution +0.0003 : « I hope that the hon. Gentleman will allow me to carry on. My Department takes that duty very seriously, but the key players in the delivery of public library services, as the legislation makes clear, are the local authorities that are responsible for running them. Decisions about the delivery of the… »
- id 498708, 173 mots, valence 0.621, contribution +0.0003 : « Thank you, Mr. Deputy Speaker, and I also thank the Minister. I will only take one minute, as I am encroaching on the hon. Gentleman's time. I congratulate the hon. Member for Middlesbrough, South and Cleveland, East (Dr. Kumar) on securing this debate and on the way in which he has presented it. Th… »

**Fait historique proposé** : Réforme de la Chambre des lords (pairs héréditaires)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : 

## uk_commons|V|2001-03 — − z = -4.33 (résidu de composition : z = -4.20), 1156 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : and mouth (9.1); foot (9.1); foot and (9.1); disease (8.9); mouth (8.9); animals (8.6); outbreak (8.1); the disease (7.6); minimum wage (6.8); sheep (6.7); wage (6.6); veterinary (6.6); slaughter (6.5); the outbreak (6.3); vets (6.3)

**Composition** : part <20 mots (mois) 0.124; part <20 mots (voisins) 0.120; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.164; part phrases « ? » (voisins) 0.152; mots par discours (mois) 92.459; mots par discours (voisins) 99.572

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.490) :

- id 513110, 308 mots, valence 0.395, contribution -0.0003 : « That is our point about Second Reading. On Second Reading, we are allowed to discuss the wisdom of introducing the Bill. My hon. Friends and I feel that Ministers could take action today to clarify the inconsistencies and the awful muddle. We are saying not that they have to be clarified in one way … »
- id 512814, 353 mots, valence 0.418, contribution -0.0002 : « The figures are clearly stated in the Red Book. We are complying with the fiscal rules that we have established. We are therefore not taking risks with the economy. Yesterday's Budget was prudent. We will not do as the Conservative Government did in the late 1980s. Let us consider Lord Lawson's Budg… »
- id 1089929, 369 mots, valence 0.431, contribution -0.0002 : « I welcome the opportunity to debate the important subject of the foot and mouth outbreak's impact on the rural economy in what can only be described as an escalating crisis. When I applied for the debate a week ago, we had not seen and heard about all the events of the past four or five days. The Pr… »

**Fait historique proposé** : Épizootie de fièvre aphteuse (févr.–mars 2001)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « foot and mouth », « outbreak ».

## uk_commons|V|2001-06 — + z = 3.84 (résidu de composition : z = 3.91), 208 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : programming (10.3); the modernisation (8.4); modernisation (8.2); the house (7.5); last parliament (7.1); footpaths (7.1); house (7.0); modernisation committee (6.8); the queen's (6.6); queen's (6.2); queen's speech (6.1); back benchers (5.9); june (5.9); the programming (5.9); previous parliament (5.8)

**Composition** : part <20 mots (mois) 0.135; part <20 mots (voisins) 0.114; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.143; part phrases « ? » (voisins) 0.159; mots par discours (mois) 100.019; mots par discours (voisins) 97.722

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.488) :

- id 514334, 380 mots, valence 0.552, contribution +0.0012 : « In a spirit of trying to build what consensus I can from the hon. Lady's questions- No, I am not. I assure the hon. Member for West Derbyshire (Mr. McLoughlin) that on this matter he and I can find full agreement. I welcome the hon. Lady's generous welcome to this post. On the business for next week… »
- id 514423, 146 mots, valence 0.611, contribution +0.0009 : « I begin by congratulating the hon. Member for Glasgow, Cathcart (Mr. Harris) on his excellent maiden speech. He spoke generously about his predecessors, which was appreciated throughout the House; he spoke with humour and he spoke quite movingly about some of the problems of the low turnout. We all … »
- id 1090321, 179 mots, valence 0.566, contribution +0.0007 : « I am grateful to my right hon. Friend for her comments, and I take the opportunity to pay tribute to her for the tremendous amount of work that she did in the Ministry of Agriculture, Fisheries and Food. I regret that she has chosen to devote more of her time to the interests of her constituents, an… »

**Fait historique proposé** : Rentrée après l'élection de 2001  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : t bootstrap 1,5 seulement (mois mince).

## uk_commons|V|2001-07 — + z = 6.33 (résidu de composition : z = 6.85), 639 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : european (16.1); treaty (12.3); the european (11.8); committees (10.6); select committees (10.1); referendum (9.2); nice (8.5); eu (8.3); the treaty (8.1); select (7.6); treaties (7.5); suffolk (7.3); enlargement (7.0); july (6.9); european parliament (6.9)

**Composition** : part <20 mots (mois) 0.160; part <20 mots (voisins) 0.109; part phrases « ! » (mois) 0.006; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.151; part phrases « ? » (voisins) 0.159; mots par discours (mois) 95.613; mots par discours (voisins) 98.123

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.488) :

- id 1090419, 168 mots, valence 0.608, contribution +0.0003 : « I agree with my hon. Friend. Schools do try to attain their own distinct ethos and we are working with the grain of schools in that respect. It is certainly our aim that all secondary schools develop their own ethos and mission. Some will find their voice in the specialist school movement and others… »
- id 1090433, 253 mots, valence 0.565, contribution +0.0003 : « I thoroughly endorse my hon. Friend's observation, and I know that the Leader of the House is well aware of the important Liaison Committee report on the matter. My hon. Friend is right that the power of the Whips, the usual channels and the establishment in trying to influence, if not dictate, who … »
- id 514539, 342 mots, valence 0.540, contribution +0.0003 : « My hon. Friend expresses my views entirely. I hope that we have the support of the hon. Member for Bexleyheath and Crayford in fighting the European habit of being obscure rather than transparent that appears to be creeping into British Government. The hon. Member for Wimbledon (Roger Casale) overst… »

**Fait historique proposé** : Traité de Nice, présidences des commissions  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : Sujet, pas un choc.

## uk_commons|V|2001-11 — − z = -3.00 (résidu de composition : z = -2.48), 1188 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : the bill (11.1); bill (9.9); railtrack (9.8); the home (8.8); home (7.6); drugs (7.6); home secretary (6.9); siac (6.7); evidence (6.6); powers (5.9); sheep (5.8); trade (5.7); bill is (5.7); food (5.7); overseas (5.6)

**Composition** : part <20 mots (mois) 0.109; part <20 mots (voisins) 0.107; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.002; part phrases « ? » (mois) 0.170; part phrases « ? » (voisins) 0.163; mots par discours (mois) 97.937; mots par discours (voisins) 99.594

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.492) :

- id 1090876, 223 mots, valence 0.359, contribution -0.0003 : « It is not immediately obvious that the hon. Lady has been listening carefully, but I welcome her to the debate. If she wants to dispute the fact that teacher morale is low and that there is a crisis in teacher recruitment and retention, she will not have to dispute it with me. She will have to dispu… »
- id 515844, 347 mots, valence 0.420, contribution -0.0002 : « That goes back to the points that were made about biosecurity. The swill was probably infected by imported products, but the fact that the pigs were transported so far down the country shows that the farmer was acting irresponsibly. There are other examples of irresponsible behaviour, including one … »
- id 516281, 301 mots, valence 0.412, contribution -0.0002 : « The fact that the police have not frequently used the powers is not an argument for their not having them at all. They have used them in circumstances in which they felt they were necessary. When the matter was raised in a Committee debate on what became the Crime and Disorder Act 1998, there was a … »

**Fait historique proposé** : Loi antiterroriste après le 11-Septembre (SIAC) ; faillite de Railtrack  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « siac », « home secretary », « railtrack ».

## uk_commons|V|2002-04 — + z = 4.43 (résidu de composition : z = 4.99), 626 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : national insurance (11.8); insurance (11.4); queen (10.0); the queen (9.7); the budget (9.6); budget (8.6); fsa (8.4); mother (8.0); the fsa (8.0); tax (7.9); insurance number (7.9); annuity (7.3); queen mother (7.2); societies (6.8); israel (6.7)

**Composition** : part <20 mots (mois) 0.115; part <20 mots (voisins) 0.103; part phrases « ! » (mois) 0.003; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.174; part phrases « ? » (voisins) 0.166; mots par discours (mois) 103.353; mots par discours (voisins) 99.122

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.490) :

- id 518896, 335 mots, valence 0.596, contribution +0.0006 : « I rise to support the Humble Address, and on behalf of my constituents I should like to extend my sincere sympathy to Her Majesty the Queen and the royal family. March 2002 will long be remembered by my constituents as a month of mixed emotions. Early in March, the honour of city status was conferre… »
- id 518895, 397 mots, valence 0.562, contribution +0.0004 : « In supporting the Humble Address, I wish to recall a day in 1985 that I will never forget. It was always easy to remember the Queen Mother's age, so Sir John King, the then chairman of British Airways, wondered in late 1984 what could be done for her 85th birthday. A message was sent to Clarence hou… »
- id 519242, 395 mots, valence 0.559, contribution +0.0004 : « I start by congratulating the hon. Member for Tatton (Mr. Osborne) on securing this debate. Both he and the hon. Member for Congleton (Mrs. Winterton) made their points extremely cogently. The hon. Gentleman managed to get almost all the way through his speech without making the partisan comments th… »

**Fait historique proposé** : Budget du 17 avril 2002 ; hommages à la Reine mère (décès le 30 mars)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « budget », « queen », « mother ».

## uk_commons|V|2002-05 — + z = 5.36 (résidu de composition : z = 5.84), 802 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : tax (12.4); couples (9.0); children (8.9); adoption (8.4); national insurance (8.2); fa (7.9); wales (7.9); north sea (7.7); sea (7.4); the fa (7.4); oil (7.3); rate of (6.8); child (6.8); married (6.6); insurance (6.2)

**Composition** : part <20 mots (mois) 0.087; part <20 mots (voisins) 0.106; part phrases « ! » (mois) 0.003; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.181; part phrases « ? » (voisins) 0.167; mots par discours (mois) 99.569; mots par discours (voisins) 99.182

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.490) :

- id 519422, 245 mots, valence 0.598, contribution +0.0003 : « I will not give way at the moment, if the hon. Gentleman does not mind, as I must continue. My hon. Friend the Member for South Dorset (Jim Knight) was right to draw hon. Members' attention to the attraction of the Jurassic coast. It is a world heritage site. That is a tremendous achievement. My hon… »
- id 519461, 289 mots, valence 0.563, contribution +0.0003 : « Indeed I do welcome the role of the CRE in all this work. I know that many of its officers have entered into fruitful discussion with many language groups on this important issue. Many of us were brought up on a heady diet of Welsh internationalism. I believe that the children's hymn " Draw, draw yn… »
- id 1092669, 267 mots, valence 0.568, contribution +0.0003 : « Of course I concede that there are instances of violence by the mother in the circumstances under discussion, although research has shown that that is infinitely less frequent than violence by the father. The new clause is gender-neutral. We are all endeavouring to prevent violence and harm to a chi… »

**Fait historique proposé** : Crédits d'impôt, adoption  
**Niveau d'appui** : supposé  
**Commentaire** : 

## uk_commons|V|2005-04 — + z = 7.11 (résidu de composition : z = 6.92), 249 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : wales (10.8); apr (9.8); ombudsman (9.5); postal (9.5); postal voting (8.3); stamp (8.2); welsh (7.8); film (7.4); duty (7.3); birmingham (7.2); in wales (7.2); confidentiality (7.2); of wales (7.0); equality (6.9); the ombudsman (6.7)

**Composition** : part <20 mots (mois) 0.092; part <20 mots (voisins) 0.095; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.152; part phrases « ? » (voisins) 0.164; mots par discours (mois) 105.530; mots par discours (voisins) 98.086

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.490) :

- id 1100683, 331 mots, valence 0.562, contribution +0.0009 : « Let me deal with this. I well remember our debate upstairs on stamp duty land tax. It was a good debate, and there was honest disagreement among hon. Members on both sides of the Committee about the desirability of those measures. We took the view that it was important to introduce the reform. We to… »
- id 538330, 327 mots, valence 0.557, contribution +0.0008 : « That is something that we would be happy to look at further in Standing Committee. I welcome the hon. Gentleman's implication that he does not consider the commission's reporting functions as unnecessary red tape. I hope that we can agree on that, at least. Whatever the interval, the report will be … »
- id 538385, 311 mots, valence 0.559, contribution +0.0008 : « The hon. Members for Chichester (Mr. Tyrie) and for Torridge and West Devon (Mr. Burnett) have carefully considered aspects of the duty of confidentiality throughout the passage of the Bill. The duty of confidentiality is a weighty matter for any Revenue department and the officers who work within i… »

**Fait historique proposé** : Fin de législature avant l'élection du 5 mai 2005  
**Niveau d'appui** : genre / procédure  
**Commentaire** : Mois mince (249) : expédition des affaires courantes.

## uk_commons|V|2007-06 — − z = -4.31 (résidu de composition : z = -3.94), 979 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : carers (10.0); legal (7.9); new clause (7.1); the legal (7.0); inquiry (6.9); minister (6.5); legal services (6.3); clause (6.2); the minister (6.1); bill (5.9); solicitors (5.8); the bill (5.8); mobility (5.6); heritage (5.6); proceedings (5.4)

**Composition** : part <20 mots (mois) 0.090; part <20 mots (voisins) 0.098; part phrases « ! » (mois) 0.003; part phrases « ! » (voisins) 0.002; part phrases « ? » (mois) 0.174; part phrases « ? » (voisins) 0.165; mots par discours (mois) 99.839; mots par discours (voisins) 97.385

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.494) :

- id 551873, 380 mots, valence 0.389, contribution -0.0004 : « As I listened to the debate, I became increasingly concerned by a thought that has been bearing down on me with ever greater force. Our ancestors would have gone to the stake before they allowed such a measure to pass through the House. In itself and cumulatively with other measures, it represents t… »
- id 552052, 404 mots, valence 0.413, contribution -0.0003 : « In order to make some progress, perhaps the hon. Lady and the hon. Member for Oxford, West and Abingdon would like to go outside and talk about this issue, or both contribute to this debate-if there is any time left after I have made my opening comments-rather than our holding this three-way convers… »
- id 551838, 355 mots, valence 0.406, contribution -0.0003 : « I beg to move, To leave out from "House" to the end of the Question, and to add instead thereof:"notes the Resolution of 31st October 2006; recognises that there have already been four separate independent committees of inquiry into military action in Iraq; further recognises the importance of learn… »

**Fait historique proposé** : Loi sur les services juridiques (amendements)  
**Niveau d'appui** : genre / procédure  
**Commentaire** : Le départ de Blair n'apparaît pas dans les mots.

## uk_commons|V|2007-07 — + z = 4.33 (résidu de composition : z = 4.73), 1020 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : welcome (9.1); stroke (7.7); pre release (7.3); his new (7.1); welcome the (7.0); environment agency (6.9); release (6.7); privy (6.6); agency (6.4); her new (6.4); welcome my (6.3); and learned (6.3); petitioners (6.2); flooding (6.1); the petitioners (6.1)

**Composition** : part <20 mots (mois) 0.102; part <20 mots (voisins) 0.094; part phrases « ! » (mois) 0.002; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.145; part phrases « ? » (voisins) 0.167; mots par discours (mois) 101.861; mots par discours (voisins) 97.291

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.493) :

- id 552508, 172 mots, valence 0.633, contribution +0.0002 : « I genuinely warmly welcome my right hon. Friend to his new job. What a way to start. His statement is good news for working people and their families, and for students who will be encouraged to enter higher education for the first time. Those of us who have looked at this area know that what is need… »
- id 552503, 320 mots, valence 0.552, contribution +0.0002 : « Ms Harman: I join the right hon. Lady in her welcome to the Deputy Leader of the House of Commons, my hon. Friend the Member for Bishop Auckland (Helen Goodman). The right hon. Lady asked about an opportunity for the House to debate our draft legislative programme, which is part of the changes annou… »
- id 552479, 372 mots, valence 0.543, contribution +0.0002 : « Well, here we are again, and I hope that this will be the last time. I welcome the Minister to his new mental health brief. He is the last man standing in the Department of Health Front-Bench team, and he has joined one of the most challenging pieces of legislation ever to go through his Department … »

**Fait historique proposé** : Nouveaux ministres du gouvernement Brown salués  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « welcome », « his new », « her new ».

## uk_commons|V|2008-06 — − z = -5.65 (résidu de composition : z = -5.76), 1143 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : irish (10.8); the irish (10.1); eco (8.6); young (7.8); young people (7.7); age (7.5); pedlars (7.5); pmoi (6.8); eco towns (6.7); the pmoi (6.6); year olds (6.6); olds (6.6); ratification (6.6); the vote (6.6); terrorist (6.5)

**Composition** : part <20 mots (mois) 0.072; part <20 mots (voisins) 0.093; part phrases « ! » (mois) 0.003; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.160; part phrases « ? » (voisins) 0.161; mots par discours (mois) 104.564; mots par discours (voisins) 97.361

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.492) :

- id 559106, 345 mots, valence 0.426, contribution -0.0002 : « The position taken by the Government to date is the position of the entire Government. When we proscribe organisations in an international rather than a domestic context, of course we consult Departments across Government, including the Foreign Office, whose position is in accord with ours. The PMOI… »
- id 558933, 362 mots, valence 0.432, contribution -0.0002 : « One of the most disappointing things about this debate and the motion is that they are focused entirely on the providers and not on where they should be focused-on the patients. That says an awful lot about the stance of the Conservative party. The hon. Member for Basingstoke (Mrs. Miller) said that… »
- id 1109432, 198 mots, valence 0.383, contribution -0.0002 : « Like my hon. Friend the Member for Cannock Chase (Dr. Wright), I think that the BMA's "Save our Surgeries" campaign has been disingenuous. It has created unnecessary fear and worry that GP surgeries around the country are about to close. That is simply not the case. I want to talk briefly about the … »

**Fait historique proposé** : Rejet du traité de Lisbonne par l'Irlande (12 juin 2008)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « irish ».

## uk_commons|V|2008-10 — + z = 5.35 (résidu de composition : z = 6.20), 1083 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : banks (9.3); bbc (9.2); small businesses (9.1); the bbc (8.6); small (7.0); his new (6.7); lottery (6.5); fee (6.4); stability (6.4); power (6.2); licence fee (6.1); banking (6.0); olympic (6.0); immigration (5.8); shipping (5.8)

**Composition** : part <20 mots (mois) 0.078; part <20 mots (voisins) 0.086; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.002; part phrases « ? » (mois) 0.157; part phrases « ? » (voisins) 0.164; mots par discours (mois) 102.207; mots par discours (voisins) 99.943

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.490) :

- id 559995, 297 mots, valence 0.600, contribution +0.0003 : « May I belatedly add my congratulations to the Under-Secretary on her new position, to which we warmly welcome her. I wish first to address new clause 19, amendment No. 89 and new clause 6. It is vital to ensure that the welfare of disabled children in long-term residential placements is promoted and… »
- id 559870, 201 mots, valence 0.637, contribution +0.0003 : « I am grateful to my hon. Friend, who gives me a useful prompt to say that I am sure that the whole House wishes to join me in congratulating our Olympians and Paralympians on their outstanding success at the Beijing Olympics in the summer. They truly inspired and lifted the entire nation, and we all… »
- id 560181, 344 mots, valence 0.571, contribution +0.0002 : « The shadow Deputy Chief Whip is heckling me from a sedentary position. I ask him to give me time. We shall see what we can do. The hon. Member for Northampton, South (Mr. Binley) made an interesting speech. He spoke of the way in which the south is deprived by the rich, the way in which the relative… »

**Fait historique proposé** : Sauvetage des banques (oct. 2008) ; remaniement (retour de Mandelson)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : Signe positif : vocabulaire « stability » / « his new », pas la panique.

## uk_commons|V|2008-12 — − z = -3.09 (résidu de composition : z = -2.17), 549 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : police (14.2); the police (11.8); stimulus (8.9); christmas (7.6); queen's (7.2); dental (7.1); our constituents (6.9); queen's speech (6.9); leaks (6.9); ashford (6.9); for ashford (6.9); constitutional (6.4); meters (6.4); the queen's (6.2); fiscal stimulus (6.2)

**Composition** : part <20 mots (mois) 0.128; part <20 mots (voisins) 0.081; part phrases « ! » (mois) 0.002; part phrases « ! » (voisins) 0.002; part phrases « ? » (mois) 0.178; part phrases « ? » (voisins) 0.163; mots par discours (mois) 96.173; mots par discours (voisins) 101.675

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.492) :

- id 561402, 380 mots, valence 0.405, contribution -0.0006 : « I agree that it is an issue but instead of immediately reaching for the statute book, the Government could now, and could have done so a long time ago, prosecute those licence-holders who are still escaping prosecution for selling alcohol to under-age children and for being the direct source of so m… »
- id 561418, 337 mots, valence 0.435, contribution -0.0004 : « With permission, Mr. Speaker, I should like to make a statement on the current police investigation into the unauthorised release of government information. As has been widely recognised across the House, some very important principles are at stake in this matter: that nobody should be above the law… »
- id 1110659, 354 mots, valence 0.440, contribution -0.0003 : « I genuinely congratulate the hon. Member for Croydon, Central (Mr. Pelling) on securing the Adjournment debate on an important issue. As several hon. Members have done, I deplore the attacks on him and other hon. Members for simply raising genuine human rights concerns in the House. With great inter… »

**Fait historique proposé** : Arrestation du député Damian Green et perquisition au Parlement  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « police », « leaks » ; t −2,1.

## uk_commons|V|2009-04 — + z = 4.73 (résidu de composition : z = 5.66), 650 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : red (16.9); the red (14.2); gurkhas (11.5); red cross (11.4); cross (10.0); the gurkhas (9.5); sri (9.0); symbol (9.0); crystal (8.5); asbestos (8.1); pleural (7.5); the sri (7.3); lankan (7.3); sri lankan (7.3); the budget (7.0)

**Composition** : part <20 mots (mois) 0.089; part <20 mots (voisins) 0.084; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.002; part phrases « ? » (mois) 0.176; part phrases « ? » (voisins) 0.166; mots par discours (mois) 105.320; mots par discours (voisins) 99.193

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.492) :

- id 1111637, 372 mots, valence 0.580, contribution +0.0005 : « I, too, congratulate my right hon. Friend the Member for Croydon, North (Malcolm Wicks) on bringing the Bill before the House. I look forward to supporting him as it goes forward, I hope, to its future stages. Like many hon. Members present, I have an association with previous legislation, and this … »
- id 564073, 362 mots, valence 0.560, contribution +0.0004 : « I thank the Minister for the courteous way in which he deals with my many and often detailed questions. I hope that they keep him and his office busy, but my intention is to ensure that the House's scrutiny is thorough. He is always courteous in how he handles it, despite being on a sticky wicket, a… »
- id 1111680, 342 mots, valence 0.559, contribution +0.0003 : « It gives me great pleasure to introduce the debate. Lord Liverpool, who was the longest serving Prime Minister of the 19th century, referred to the people's pleasure. This morning's debates-the one about pubs that we have just concluded and this one about the concept of listed sporting events that a… »

**Fait historique proposé** : Vote sur le droit d'installation des Gurkhas (29 avril 2009)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : 

## uk_commons|V|2010-11 — + z = 4.40 (résidu de composition : z = 4.10), 1769 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : sport (10.3); sports (7.8); five year (6.9); immigration (6.7); five (6.5); inquiries (6.5); shops (6.3); parliaments (6.3); school sport (6.2); crossing (6.0); elections (5.9); child trust (5.8); housing benefit (5.8); grand (5.7); trust fund (5.6)

**Composition** : part <20 mots (mois) 0.075; part <20 mots (voisins) 0.078; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.002; part phrases « ? » (mois) 0.177; part phrases « ? » (voisins) 0.184; mots par discours (mois) 89.522; mots par discours (voisins) 90.288

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.494) :

- id 1116194, 340 mots, valence 0.585, contribution +0.0002 : « I heard the hon. Gentleman's point about a double benefit. Social tourism is good for families who need a break, and for the industry and the resorts where they choose to go. I encourage the hon. Gentleman to forward his comments-the Hansard report of today's debate-to Alan Milburn so that he can ta… »
- id 575120, 317 mots, valence 0.587, contribution +0.0002 : « The answer to the right hon. Gentleman is, broadly, yes, as I will say in my conclusion. If I wanted to be positive, I would praise the previous Government for their work, for example, in building up the links between schools and sports clubs. Above everything, that increased the opportunity to prov… »
- id 574755, 372 mots, valence 0.569, contribution +0.0002 : « I am grateful to my hon. Friend, who made a powerful speech on the same theme. People going into public procurement often say, "We've got to do it for the long term, with a five-year, a seven-year, or an even longer contract period." If a relatively small and untested organisation is bidding, it wil… »

**Fait historique proposé** : Sport scolaire, immigration, législatures de cinq ans  
**Niveau d'appui** : supposé  
**Commentaire** : Plusieurs sujets.

## uk_commons|V|2011-04 — + z = 7.18 (résidu de composition : z = 8.54), 425 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : games (9.7); bbc (9.0); olympic (8.8); radio (8.7); sure start (8.4); the games (7.6); new homes (7.5); local radio (7.4); homes bonus (7.4); rugby (7.3); coins (6.9); equipment (6.8); irish (6.6); the bbc (6.5); traffic (6.4)

**Composition** : part <20 mots (mois) 0.089; part <20 mots (voisins) 0.076; part phrases « ! » (mois) 0.003; part phrases « ! » (voisins) 0.002; part phrases « ? » (mois) 0.210; part phrases « ? » (voisins) 0.182; mots par discours (mois) 85.544; mots par discours (voisins) 90.467

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.494) :

- id 579324, 390 mots, valence 0.635, contribution +0.0015 : « I am delighted to speak in this debate as a Member of Parliament from one of the host boroughs, the London borough of Tower Hamlets. I join other hon. Members in welcoming the Bill. My hon. Friend the Member for West Ham (Lyn Brown) highlighted the positive sentiments and great pride that were felt … »
- id 1118001, 394 mots, valence 0.568, contribution +0.0008 : « The right hon. Gentleman makes a valid point. It struck me how important the Mint was to the local economy when I visited it. The broader point that he rightly makes is that, as the economy grows in the coming years, we need to ensure that more growth is in manufacturing, and that more of that manuf… »
- id 579104, 359 mots, valence 0.557, contribution +0.0006 : « I thank my hon. Friend for his very wise remarks. He is a candid friend of our American allies, and his points are very well made. All people who are detained in custody deserve to be treated in detention according to the highest international standards, and we certainly expect nothing else-nothing … »

**Fait historique proposé** : Jeux olympiques, radio locale de la BBC  
**Niveau d'appui** : supposé  
**Commentaire** : Mois mince (425, vacances de Pâques).

## uk_commons|V|2011-08 — − z = -16.06 (résidu de composition : z = -16.51), 102 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : police (28.2); the police (20.9); officers (18.0); policing (11.2); police officers (10.5); night (10.0); tottenham (9.8); police in (9.1); riots (9.1); water (8.6); cannon (8.5); riot (8.2); streets (7.9); surge (7.7); of officers (7.7)

**Composition** : part <20 mots (mois) 0.039; part <20 mots (voisins) 0.080; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.002; part phrases « ? » (mois) 0.174; part phrases « ? » (voisins) 0.184; mots par discours (mois) 88.618; mots par discours (voisins) 90.241

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.493) :

- id 581973, 358 mots, valence 0.442, contribution -0.0020 : « I ask hon. Members to bear with me, because I am very conscious of the fact that many will wish to speak in the debate. I want to move on to the questions about the police reaction to the violence, because I know that hon. Members, like members of the public, are concerned about the speed and qualit… »
- id 581922, 141 mots, valence 0.407, contribution -0.0014 : « I was on the streets of Hackney at the height of the rioting on Monday night, and I know how frightened people were and remain. The most important thing is to regain control of our streets, but, on the Army, I am well aware how attractive the further militarisation of this situation is to some Membe… »
- id 581986, 240 mots, valence 0.444, contribution -0.0013 : « Two weekends ago, before the troubles occurred, I was out with the police in my constituency, and it was evident then that they were already stretched on a Friday night to respond to all the priority 1 calls. Over the next few years, until 2015, Merseyside police are set to lose 800 police officers,… »

**Fait historique proposé** : Émeutes d'août 2011  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : z = −16 : la plus forte anomalie des Communes ; une séance de rappel.

## uk_commons|V|2012-03 — + z = 4.54 (résidu de composition : z = 4.53), 1270 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : budget (12.1); work experience (10.1); the budget (8.9); care (7.8); post office (7.6); fishing (7.5); creative (7.3); water (7.1); experience (7.0); fisheries (6.7); industries (6.6); thames (6.6); dna (6.5); fish (6.2); commissioning (6.2)

**Composition** : part <20 mots (mois) 0.076; part <20 mots (voisins) 0.082; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.002; part phrases « ? » (mois) 0.184; part phrases « ? » (voisins) 0.183; mots par discours (mois) 87.921; mots par discours (voisins) 88.681

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.494) :

- id 1121473, 308 mots, valence 0.622, contribution +0.0004 : « I rise to support the motion in the name of the Prime Minister and to associate myself with the comments that hon. and right hon. Members have made with great eloquence so far. While I have the indulgence of the House, I want briefly to take only a few moments to report that the city of Leicester-an… »
- id 587081, 277 mots, valence 0.598, contribution +0.0003 : « I rise to speak in support of the motion tabled in my name and those of my colleagues in the Democratic Unionist party. The motion unashamedly blows the trumpet and beats the drum for Northern Ireland, and we are well known for beating the drum there. I was raised in a house in which, unless we coul… »
- id 586922, 348 mots, valence 0.565, contribution +0.0002 : « A training day for education in my constituency three weeks ago was attended by Denbighshire's director of education, who was very impressed by the statistics. There were also 56 practitioners from the health and education fields in Denbighshire, and they were highly enthused and wanted more trainin… »

**Fait historique proposé** : Budget du 21 mars 2012  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : 

## uk_commons|V|2013-04 — − z = -3.24 (résidu de composition : z = -3.91), 632 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : korea (8.3); machines (8.0); betting (8.0); mod (8.0); bonuses (7.8); betting shops (7.6); sheep (7.4); lords (7.3); north korea (7.2); tax (7.2); firefighters (7.0); the lords (6.8); korean (6.7); shops (6.7); detention (6.6)

**Composition** : part <20 mots (mois) 0.065; part <20 mots (voisins) 0.079; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.160; part phrases « ? » (voisins) 0.184; mots par discours (mois) 92.636; mots par discours (voisins) 90.268

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.493) :

- id 596023, 210 mots, valence 0.379, contribution -0.0004 : « I am sorry if I am upsetting the hon. Gentleman by having to emphasise some of the things that are going wrong in the Government's plan, but somebody has to wake up the Back Benchers after the scintillating comments that were made from the Government Front Bench. If the hon. Gentleman thinks he has … »
- id 596084, 379 mots, valence 0.431, contribution -0.0004 : « I want to make two points that were not those I intended to make originally. My third point is that I disagree with my hon. and learned Friend the Member for Harborough (Sir Edward Garnier) almost completely about this, so I will not put those arguments. Tesco Lotus in Thailand sued a journalist for… »
- id 596327, 332 mots, valence 0.425, contribution -0.0004 : « I have not made such an assessment. I have seen two of the statements, but I have not looked at what has happened in Scotland or in Northern Ireland. I know that there are differences, however, and it is inevitable that they will be pointed out. At one stage, I thought that I might do that today, bu… »

**Fait historique proposé** : Corée du Nord, paris en ligne  
**Niveau d'appui** : supposé  
**Commentaire** : Les hommages à Thatcher (décès le 8 avril) n'apparaissent pas dans les mots.

## uk_commons|V|2013-06 — + z = 5.24 (résidu de composition : z = 5.63), 1306 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : arts (10.8); tb (10.2); cull (9.9); cattle (8.6); farmers (8.5); badgers (8.3); lobbyists (8.0); the arts (7.6); the cull (7.5); museum (7.5); badger (7.4); internet (7.4); creative (7.3); nhs england (6.3); nhs (6.1)

**Composition** : part <20 mots (mois) 0.083; part <20 mots (voisins) 0.078; part phrases « ! » (mois) 0.003; part phrases « ! » (voisins) 0.001; part phrases « ? » (mois) 0.196; part phrases « ? » (voisins) 0.181; mots par discours (mois) 87.521; mots par discours (voisins) 90.796

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.493) :

- id 1125705, 259 mots, valence 0.581, contribution +0.0002 : « Yes, and we have introduced a minimum period of a year for apprenticeships. We absolutely have to do more on quality, which is what the Richard review is all about. We have introduced UTCs-university technical colleges-which will introduce the very best technical education in conjunction with univer… »
- id 597588, 342 mots, valence 0.550, contribution +0.0002 : « It is a real pleasure to speak in this debate. There is an incredible amount of expertise on and passion for the armed forces in Parliament, as we have heard today, and as the secretary of the all-party parliamentary group for the armed forces, it is a privilege for me to be able to see that passion… »
- id 597058, 353 mots, valence 0.545, contribution +0.0002 : « Conscious of the time, I will be brief. I thank everyone who contributed to the debate. When I applied for it, my objective was a debate that was constructive in tone and would enable us to discuss issues and to present facts and figures that are not normally publicised to the extent that they shoul… »

**Fait historique proposé** : Abattage des blaireaux, arts, lobbyistes  
**Niveau d'appui** : aucun événement identifié  
**Commentaire** : 

## uk_commons|V|2014-03 — + z = 4.78 (résidu de composition : z = 5.05), 1250 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : ukraine (9.6); autism (9.4); civil service (8.4); crimea (8.0); data (7.5); patients (7.4); the civil (7.4); russian (7.4); commissioners (7.3); russia (7.0); wales (6.8); appointments (6.7); devolution (6.7); care (6.6); the assembly (6.4)

**Composition** : part <20 mots (mois) 0.077; part <20 mots (voisins) 0.078; part phrases « ! » (mois) 0.002; part phrases « ! » (voisins) 0.002; part phrases « ? » (mois) 0.185; part phrases « ? » (voisins) 0.179; mots par discours (mois) 89.831; mots par discours (voisins) 89.346

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.493) :

- id 603951, 306 mots, valence 0.612, contribution +0.0003 : « I think that GPs are some of the most trusted people in our communities, and that the relationship between them and their patients is incredibly special and important. I certainly have not detected any lack of trust in GPs in the course of my constituency work. Let me tell the hon. Gentleman about a… »
- id 604200, 271 mots, valence 0.597, contribution +0.0002 : « I do, and I am about to say more about that in a minute; I think the hon. Gentleman has anticipated the rest of my speech. It is also important to implement strong performance management procedures to improve the quality of support and teaching in the classroom and to provide TAs with quality traini… »
- id 604239, 405 mots, valence 0.560, contribution +0.0002 : « We are instituting a school-led system, and it is important that head teachers and other teachers buy into that. We are making things easier by removing a lot of bureaucratic hurdles for schools. It is in a school's interest to have high-quality nursery education and child care in the school, to hel… »

**Fait historique proposé** : Annexion de la Crimée  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : Signe positif, peu intuitif.

## uk_commons|V|2014-11 — − z = -6.09 (résidu de composition : z = -6.10), 1234 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : arrest (10.6); warrant (10.3); bus (9.7); arrest warrant (9.3); petition (8.2); regulations (8.1); buses (8.0); european arrest (7.7); the regulations (6.7); wording (5.9); the petition (5.8); living wage (5.7); small (5.7); landlords (5.7); cancer (5.5)

**Composition** : part <20 mots (mois) 0.053; part <20 mots (voisins) 0.075; part phrases « ! » (mois) 0.002; part phrases « ! » (voisins) 0.002; part phrases « ? » (mois) 0.181; part phrases « ? » (voisins) 0.174; mots par discours (mois) 89.838; mots par discours (voisins) 91.565

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.494) :

- id 608912, 319 mots, valence 0.408, contribution -0.0002 : « I thank the Minister and, through him, the Secretary of State for tabling today's instruction. I will, if I may, speak very briefly in support of the instruction and about the comments that have just been made by the Minister and the shadow Minister. It is absolutely essential that we crack down on … »
- id 608696, 276 mots, valence 0.410, contribution -0.0002 : « To leave would be to expose us to criminals, terrorists, rapists and child abusers, and that appears to be a cost that those from UKIP and elsewhere think worth paying. I do not think we could look at the mothers and fathers of people who had been killed by villains if those crimes could have been p… »
- id 608423, 344 mots, valence 0.429, contribution -0.0002 : « The hon. Gentleman is absolutely right that the testing of nuclear weapons-they were physically fired and exploded-had effects. That is why there have been subsequent agreements to ensure that no testing of that sort is ever done again in the atmosphere. He is absolutely right about that, but I am a… »

**Fait historique proposé** : Vote sur le mandat d'arrêt européen (10 nov. 2014)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : 

## uk_commons|V|2015-06 — + z = 5.82 (résidu de composition : z = 6.32), 1496 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : scotland (15.2); scottish (14.6); the scottish (14.2); referendum (14.2); fiscal (10.5); autonomy (10.2); the referendum (9.9); full fiscal (9.6); fiscal autonomy (9.3); european (9.0); scottish parliament (8.9); in scotland (8.5); smith (8.4); the smith (8.3); the european (8.1)

**Composition** : part <20 mots (mois) 0.072; part <20 mots (voisins) 0.078; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.003; part phrases « ? » (mois) 0.183; part phrases « ? » (voisins) 0.169; mots par discours (mois) 90.367; mots par discours (voisins) 91.160

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.495) :

- id 613018, 397 mots, valence 0.600, contribution +0.0003 : « One of the purposes of the lottery was to support sport in particular, as well as charitable activities, and it seemed to me to be an extremely good use of lottery money to invest in something that has produced such enormous benefit in many different areas. Also, the lottery will benefit from some r… »
- id 612412, 381 mots, valence 0.585, contribution +0.0003 : « It is a pleasure to see you in the Chair, Sir Roger, for a Westminster Hall debate early in the new Session. Like other hon. Members, I congratulate my hon. Friend the Member for Stroud (Neil Carmichael) on securing this interesting and important debate to celebrate national Vocational Qualification… »
- id 1132369, 416 mots, valence 0.575, contribution +0.0002 : « This is a Second Reading debate, so I want to support the principle of what is happening and to celebrate the fact that we will have the in/out referendum. However, the hon. Gentleman raises an issue that slightly concerns me, which, it will be no surprise to learn, is the timetabling of the Bill's … »

**Fait historique proposé** : Rentrée après l'élection de 2015 ; Scotland Bill (autonomie fiscale)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : 

## uk_commons|V|2015-07 — − z = -3.02 (résidu de composition : z = -3.29), 1079 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : english (13.8); mps (9.9); wage (9.3); crown (8.4); the crown (8.3); standing orders (7.9); the budget (7.9); budget (7.5); scottish (7.0); living wage (7.0); orders (7.0); wales (7.0); the living (6.7); credits (6.7); tax credits (6.6)

**Composition** : part <20 mots (mois) 0.068; part <20 mots (voisins) 0.078; part phrases « ! » (mois) 0.002; part phrases « ! » (voisins) 0.003; part phrases « ? » (mois) 0.171; part phrases « ? » (voisins) 0.170; mots par discours (mois) 85.323; mots par discours (voisins) 92.632

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.496) :

- id 1133031, 244 mots, valence 0.370, contribution -0.0003 : « I rise to present a petition on a matter of great importance to people in my constituency and across the UK. I have received numerous representations from my constituents about the dire humanitarian crisis in Yemen. A petition on the matter has been signed by more than 600 individuals in Liverpool a… »
- id 613906, 211 mots, valence 0.363, contribution -0.0003 : « I am sure that Members throughout the Chamber will join the community in Wood Green in mourning the loss of Mr Erdogan Guzel. Our condolences go to his wife and two children, who lost their beloved father and husband. Mr Guzel was fatally shot last Friday while sitting outside his friend's bakery on… »
- id 613398, 258 mots, valence 0.413, contribution -0.0002 : « As was indicated earlier, tomorrow we will mark the 10th anniversary of the terrorist attacks on 7 July 2005. It was indeed a dark day in this country's history, when ordinary people just going about their daily lives, many of them on their way to work, were cruelly and despicably attacked. Fifty-tw… »

**Fait historique proposé** : Budget de juillet 2015 ; « English votes for English laws »  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : 

## uk_commons|V|2016-01 — − z = -3.45 (résidu de composition : z = -3.70), 1435 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : charities (9.1); wind (8.1); housing (8.0); flood (7.0); legal aid (6.7); oil (6.7); universal credit (6.6); saudi (6.5); palestinian (6.4); substances (6.4); farms (6.3); theatre (6.3); china (6.2); saudi arabia (6.2); arabia (6.1)

**Composition** : part <20 mots (mois) 0.077; part <20 mots (voisins) 0.077; part phrases « ! » (mois) 0.003; part phrases « ! » (voisins) 0.003; part phrases « ? » (mois) 0.171; part phrases « ? » (voisins) 0.170; mots par discours (mois) 96.290; mots par discours (voisins) 92.072

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.496) :

- id 1134474, 334 mots, valence 0.384, contribution -0.0003 : « No, I am sorry. I will not take any more interventions. I understand and accept that legally applying civil law to Palestinians in the west bank would be tantamount to unlawful annexation of the area. I agree with that point but, when dealing with civilians, both civil and military laws should be eq… »
- id 618223, 385 mots, valence 0.402, contribution -0.0003 : « I beg to move, That this House has considered in-work poverty. It is a pleasure to serve under your excellent chairmanship, Mr Turner. This Government are failing to make work pay, and their cuts to in-work support risk increasing the number of working families in poverty even further. Over the prev… »
- id 617371, 286 mots, valence 0.392, contribution -0.0002 : « I believe that the hon. Lady is wrong about the evidence that interrogations are held in Arabic. I have the figure for investigations of which an audio or audio-visual recording was made. The number of cases in 2013 and 2014-the figures that I have-in which the investigating officer recorded the hea… »

**Fait historique proposé** : Inondations de l'hiver 2015–2016  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « flood ».

## uk_commons|V|2016-04 — − z = -3.71 (résidu de composition : z = -3.60), 987 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : steel (8.8); academy (8.7); trade unions (8.2); unions (8.0); tata (7.9); facility time (7.9); evasion (7.9); trade union (7.8); tax evasion (7.5); vellum (7.5); libyan (7.2); schools (7.1); beneficial (6.9); beneficial ownership (6.8); facility (6.7)

**Composition** : part <20 mots (mois) 0.066; part <20 mots (voisins) 0.077; part phrases « ! » (mois) 0.003; part phrases « ! » (voisins) 0.003; part phrases « ? » (mois) 0.161; part phrases « ? » (voisins) 0.172; mots par discours (mois) 97.942; mots par discours (voisins) 92.156

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.497) :

- id 620584, 322 mots, valence 0.399, contribution -0.0003 : « I cherish the history of this country; I cherish the Book of Aneirin, Y Gododdin, presumably written on vellum:"Gwyr a aeth i Gatreath Godidog oedd eu gwedd". That goes back to the early centuries, before English existed as a language. Of course we treasure the past, and our heritage, but it has not… »
- id 620786, 250 mots, valence 0.377, contribution -0.0003 : « I am grateful, Mr Hollobone, and will take your comments on board. I would be grateful if the Minister could respond to the details I have sent him in writing regarding an inquiry to investigate the qualifications, training and behaviour of assessors; just how widespread the appalling behaviour we w… »
- id 620536, 378 mots, valence 0.426, contribution -0.0003 : « The hon. Gentleman makes an important point, showing the complexity of the situation. As I understand it, the Kurdish army, the peshmerga, has said that, as a result of direct representations by the US Government, it is no longer recruiting foreign fighters, but militias are different and continue t… »

**Fait historique proposé** : Crise de Tata Steel  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « steel », « tata ».

## uk_commons|V|2016-09 — + z = 3.73 (résidu de composition : z = 4.66), 594 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : grammar (9.2); boys (8.0); grammar schools (7.9); vat (7.8); stps (7.3); victims (6.8); arts (6.7); revolution (6.6); victims of (6.3); fraud (6.3); the arts (6.2); korea (5.8); industrial revolution (5.8); megabits (5.6); meat (5.5)

**Composition** : part <20 mots (mois) 0.062; part <20 mots (voisins) 0.075; part phrases « ! » (mois) 0.003; part phrases « ! » (voisins) 0.002; part phrases « ? » (mois) 0.197; part phrases « ? » (voisins) 0.172; mots par discours (mois) 87.146; mots par discours (voisins) 90.530

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.498) :

- id 623266, 358 mots, valence 0.595, contribution +0.0007 : « Thank you, Ms Vaz. It is a pleasure to be under your chairmanship. I think your powers of foresight are admirable, if perhaps optimistic. It is a great pleasure to respond to the debate. I thank all right hon. and hon. Members who have contributed to it. It has been a generally well informed and ser… »
- id 623046, 290 mots, valence 0.605, contribution +0.0006 : « We have had a positive, insightful and wide-ranging debate, and I thank the hon. Member for Hove (Peter Kyle) for co-sponsoring the motion. He gave an eloquent and impressive speech, and I was particularly pleased to hear references in it to Margaret Thatcher. The hon. Gentleman is a great credit to… »
- id 623096, 250 mots, valence 0.597, contribution +0.0005 : « My hon. Friend the Member for Bristol East has a track record of raising that issue on a number of occasions and has been a champion for animal welfare. Certainly, we could raise the greyhound issue with the Government again. Perhaps we could even seek a further debate here so that we give campaigne… »

**Fait historique proposé** : Plan sur les grammar schools du gouvernement May  
**Niveau d'appui** : supposé  
**Commentaire** : 

## us_congress|A|1996-01 — + z = 5.61 (résidu de composition : z = 7.85), 712 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : government (13.7); shutdown (13.1); the president (12.7); the government (12.7); vetoed (11.9); federal employees (11.4); speaker (11.0); mr speaker (10.8); default (10.7); balanced budget (10.4); credit (10.3); employees (9.8); balanced (9.7); shut (9.3); house (9.2)

**Composition** : part <20 mots (mois) 0.230; part <20 mots (voisins) 0.287; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.036; part phrases « ? » (voisins) 0.035; mots par discours (mois) 106.473; mots par discours (voisins) 94.053

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.518) :

- id 677965, 370 mots, arousal 0.659, contribution +0.0007 : « Mr. SHAYS. It would be just a moment. I found myself walking through this Chamber and being captivated by your discussion of an extraordinarily great woman. I have found the most patriotic people in our black churches, and it always amazed me how the African-American community could be so patriotic,… »
- id 678152, 369 mots, arousal 0.601, contribution +0.0004 : « Mr. MICA. I thank the gentleman for yielding. This really does concern me, because it is again another scare tactic. We saw the scare tactic with Medicare, the comments about Medicare dying on the vine. In fact, the President's own commission said that this program was going to die on the vine if we… »
- id 1160455, 300 mots, arousal 0.614, contribution +0.0004 : « Mrs. SCHROEDER. Mr. Speaker, reclaiming my time, I thank the gentleman for his statement, because I think that is absolutely right. People are already out of this Chamber. I wish I knew, I wish I had the bloodhounds to go find out where they are meeting and where we are now having the rewrite of thi… »

**Fait historique proposé** : Fermeture de l'administration (déc. 1995–janv. 1996)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « shutdown », « vetoed ».

## us_congress|A|1998-01 — + z = 7.65 (résidu de composition : z = 10.26), 112 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : medicare (13.9); sonny (13.6); child care (12.1); the medicare (11.2); care (11.1); church (10.2); january (10.2); crs (9.7); pastor (9.3); the minimum (9.2); pastor of (9.1); minimum wage (8.8); bonnie (8.6); wage (8.5); coverage (8.3)

**Composition** : part <20 mots (mois) 0.214; part <20 mots (voisins) 0.278; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.016; part phrases « ? » (voisins) 0.031; mots par discours (mois) 114.696; mots par discours (voisins) 96.239

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.518) :

- id 696121, 309 mots, arousal 0.626, contribution +0.0026 : « Mr. COVERDELL. Mr. President, it is interesting to hear the good Senator from Alabama, and I appreciate the personal experience he had confronting these people that were being made free for the first time. I had the opportunity to do that as well. I will never forget the faces of those people who ha… »
- id 696061, 213 mots, arousal 0.674, contribution +0.0026 : « Mr. DOYLE. Mr. Speaker, I rise today to put a face and a name to the spirit that embodies one of the strengths of our country: community involvement. Community involvement that stems from a life of dedication and determination. It is a distinct privilege to extend my congratulations to Joe Piccone, … »
- id 1168216, 284 mots, arousal 0.570, contribution +0.0012 : « Mr. DIXON. Mr. Speaker, I rise to call to the attention of the Congress the historic 90 year old Saint Paul Baptist Church of Los Angeles, California, whose great congregation will come together on Friday, February 13 to commemorate the one year anniversary of their esteemed Pastor, Dr. Joel Anthony… »

**Fait historique proposé** : Janvier mince : hommages  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 112 discours.

## us_congress|A|1998-12 — + z = 5.74 (résidu de composition : z = 0.12), 210 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : impeachment (26.9); the president (24.6); constitution (17.0); mr speaker (16.4); truth (15.4); speaker (15.4); saddam (15.3); the constitution (15.3); articles (14.7); gulf (14.6); oath (14.5); of impeachment (14.3); iraq (14.3); evidence (14.0); hussein (13.9)

**Composition** : part <20 mots (mois) 0.248; part <20 mots (voisins) 0.256; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.013; part phrases « ? » (voisins) 0.027; mots par discours (mois) 116.100; mots par discours (voisins) 102.418

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.519) :

- id 1172218, 223 mots, arousal 0.714, contribution +0.0018 : « Ms. ROS-LEHTINEN. Mr. Speaker, I would like to take a moment to honor my predecessor, Congressman Claude Pepper, who faithfully and honestly served this House for 27 years. A school in my district bears his name which celebrates his memory of unselfish service and sacrifice. During a recent visit to… »
- id 705296, 306 mots, arousal 0.608, contribution +0.0011 : « Mr. TRAFICANT. Mr. Speaker, I support our troops like every American. Saddam Hussein deserves this. He earned it. He had it coming. But I do not support this process. What has happened to the backbone of the Congress of the United States? We have allowed the executive branch to usurp nearly all of o… »
- id 1172221, 350 mots, arousal 0.578, contribution +0.0008 : « Mr. CUMMINGS. Mr. Speaker, I think that we need to pause here for a moment. There is a songwriter who wrote a song that says, give me a higher love. Mr. Speaker, the Framers of the Constitution did not entrust this House with the power to impeach the President of the United States in order to establ… »

**Fait historique proposé** : Destitution de Bill Clinton (19 déc. 1998) ; opération Desert Fox  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : z résidu de composition = 0,1 : l'arousal s'explique par la composition (longueur, ponctuation).

## us_congress|A|1999-01 — − z = -5.92 (résidu de composition : z = -7.32), 160 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : chief justice (18.4); chief (16.8); mr chief (16.6); mr lott (16.5); lott (15.9); lott mr (12.7); justice (12.6); january (11.1); endangered (10.3); evans (9.3); recess (9.2); clerk (9.1); immigration (9.0); the clerk (8.7); species (8.6)

**Composition** : part <20 mots (mois) 0.200; part <20 mots (voisins) 0.261; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.011; part phrases « ? » (voisins) 0.028; mots par discours (mois) 115.594; mots par discours (voisins) 101.882

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.520) :

- id 705506, 375 mots, arousal 0.475, contribution -0.0009 : « Mr. ROBB. Mr. President, I rise to introduce the Separate Enrollment and Line Item Veto Act of 1999. I'm pleased to be joined by my long- time colleague and tireless fighter for budget sanity, Senator Hollings of South Carolina. As former governors, we both understand the importance of line-item vet… »
- id 705505, 302 mots, arousal 0.479, contribution -0.0007 : « Mr. MOYNIHAN. Mr. President, I rise today to introduce, along with my friend and colleague Senator Schumer, a bill to extend the authorization for the Upper Delaware River Citizens Advisory Committee and authorize the construction of a visitors center. The Upper Delaware is a 73-mile stretch of free… »
- id 705478, 303 mots, arousal 0.484, contribution -0.0006 : « Mrs. EMERSON. Mr. Speaker, I rise today to introduce a constitutional amendment to ensure that students can choose to pray in school. Regrettably, the notion of the separation of church and state has been widely misrepresented in recent years, and the government has strayed far from the vision of Am… »

**Fait historique proposé** : Procès en destitution au Sénat (le Chief Justice préside)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : Procédure.

## us_congress|A|1999-06 — + z = 4.05 (résidu de composition : z = 2.77), 1502 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : mr chairman (21.5); gun (18.6); chairman (18.1); chairman yield (14.2); june (14.1); guns (13.5); flag (11.9); mccarthy (10.7); scott (10.0); mr scott (9.5); amendment (9.0); criminals (8.8); bill of (8.8); of rights (8.7); gun safety (8.6)

**Composition** : part <20 mots (mois) 0.266; part <20 mots (voisins) 0.263; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.028; part phrases « ? » (voisins) 0.030; mots par discours (mois) 101.760; mots par discours (voisins) 102.525

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.519) :

- id 709493, 404 mots, arousal 0.620, contribution +0.0003 : « Mr. SALMON. Mr. Chairman, I would like to commend the gentleman from California. I agree with him. I think it would be despicable to condemn an entire industry for the actions of people. We have got to get to personal responsibility. I am so proud that the Democrats would never condemn an entire ind… »
- id 710004, 357 mots, arousal 0.610, contribution +0.0002 : « Mr. DAVIS of Illinois. Mr. Speaker, I rise in opposition to H.R. 1218, the Child Custody Protection Act which could more appropriately be called: The Teen Endangerment Act. Specifically, I rise to speak against the criminal sanctions this bill would impose on grandmothers, aunts and clergy, responsi… »
- id 709578, 333 mots, arousal 0.615, contribution +0.0002 : « Mr. REID. Mr. President, I say to the majority leader and the others assembled here, not only have we done a good job this week on those things we voted upon--major appropriations bills--but also there are a lot of things that have gotten a lot of attention that are completed and passed in this body… »

**Fait historique proposé** : Débat sur les armes après Columbine ; amendement sur le drapeau  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « gun », « flag ».

## us_congress|A|2000-12 — + z = 6.12 (résidu de composition : z = 3.80), 241 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : dixon (12.8); henry (11.0); abraham (9.9); madison (9.7); gonzalez (9.6); senator abraham (8.7); december (8.1); julian (7.8); mr mccollum (7.7); his family (7.7); connie (7.6); miss (7.5); dominic (7.4); julian dixon (7.4); mccollum (7.3)

**Composition** : part <20 mots (mois) 0.191; part <20 mots (voisins) 0.249; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.016; part phrases « ? » (voisins) 0.026; mots par discours (mois) 122.979; mots par discours (voisins) 102.279

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.520) :

- id 723562, 335 mots, arousal 0.592, contribution +0.0008 : « Mr. JOHNSON. Mr. President, it gives me great pleasure to honor Marilyn Herz, a sixth grade language arts teacher from Rapid City, who has recently been named South Dakota's Teacher of the Year for 2001. Marilyn currently teaches at West Middle School in Rapid City and has taught various grade level… »
- id 723507, 340 mots, arousal 0.591, contribution +0.0008 : « Mr. WYNN. Mr. Speaker, I rise to salute Julian Dixon. I believe he represents the very best of this institution. Not because of fiery rhetoric, not because of eloquent words, although he was certainly capable of both, but because of his ability and his skill to work within this institution across th… »
- id 1179989, 307 mots, arousal 0.593, contribution +0.0008 : « Mr. HATCH. Mr. President, I would like to take just a moment to offer my public thanks and appreciation to the Judiciary Committee's chief counsel and staff director, Manus Cooney, for all his dedicated work over the last 7 years he has served on my staff, and for his exemplary 12-year career in the… »

**Fait historique proposé** : Adieux de fin de session  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|A|2001-02 — + z = 4.78 (résidu de composition : z = 4.82), 283 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : february (17.1); black (11.1); dale (10.1); diabetes (9.6); security (9.2); heart (9.1); reagan (8.9); on february (8.9); social security (8.8); catholic (8.3); and medicare (8.1); social (8.1); burn (7.9); illness (7.7); projections (7.2)

**Composition** : part <20 mots (mois) 0.198; part <20 mots (voisins) 0.243; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.014; part phrases « ? » (voisins) 0.027; mots par discours (mois) 119.064; mots par discours (voisins) 105.361

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.520) :

- id 1180136, 384 mots, arousal 0.631, contribution +0.0013 : « Mr. BONIOR. Mr. Speaker, I thank my colleague for taking the time to honor our dear friend, Joe Moakley. I think above all, Joe communicates. The dedication of this Post Office to him fits his ability to communicate with people, whether it is a funny story, in which there are endless numbers, and th… »
- id 723889, 286 mots, arousal 0.625, contribution +0.0009 : « Mr. BAUCUS. Mr. President, I rise today to compliment and honor the men and women of Malmstrom Air Force Base in Great Falls, MT. I recently visited the base to congratulate the personnel at Malmstrom for receiving an ``excellent'' rating during their Combat Capability Assessment. After two weeks of… »
- id 1180167, 377 mots, arousal 0.596, contribution +0.0008 : « Mr. LEVIN. Mr. President, there is a family in my home State of Michigan who is to be honored for its courage. The family of Kayla Rolland, the little girl who was shot by her first-grade classmate, has been a source of inspiration to all families who have lost loved ones in gun tragedies. Despite h… »

**Fait historique proposé** : Commémorations de février (Black History Month, Reagan)  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|A|2001-09 — + z = 9.06 (résidu de composition : z = 10.41), 892 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : acts (16.8); terrorists (15.7); america (15.4); attack (15.4); nation (15.1); freedom (15.0); war (14.7); americans (14.5); attacks (14.4); victims (13.9); justice (13.8); yesterday (13.8); resolve (13.6); madam chairman (13.2); our nation (13.1)

**Composition** : part <20 mots (mois) 0.202; part <20 mots (voisins) 0.250; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.011; part phrases « ? » (voisins) 0.028; mots par discours (mois) 119.405; mots par discours (voisins) 106.248

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.522) :

- id 729392, 247 mots, arousal 0.712, contribution +0.0004 : « Mr. DUNCAN. Mr. Speaker, I am amazed at the many heroic and kind deeds that we have seen since the horrible terrorist attacks of September 11. The Nation has developed a unity of spirit and patriotism such as I have never seen in my lifetime. This spirit has been captured in a beautiful way in a poe… »
- id 729017, 331 mots, arousal 0.635, contribution +0.0004 : « Mr. MASCARA. Mr. Speaker, yesterday, America was wounded. Wounded in our souls. wounded by an unimaginable evil. Our nation will forever remember this despicable attack on America, on our people, and on the freedom we enjoy as Americans. These horrific events will be forever engrained in the minds o… »
- id 1182450, 386 mots, arousal 0.605, contribution +0.0003 : « Mr. INSLEE. Mr. Speaker, I have a special responsibility to speak tonight. I represent Bainbridge Island just west of Seattle. It is full of great people, and it is a great place to live. In early 1942, the United States Government herded up some American citizens of Bainbridge Island and marched th… »

**Fait historique proposé** : Attentats du 11 septembre 2001  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : z = +9,1 ; « terrorists », « attack », « war », « victims ».

## us_congress|A|2003-01 — − z = -4.35 (résidu de composition : z = -0.14), 652 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : mr stevens (15.2); stevens (14.8); flood (11.7); amendment no (11.5); stevens mr (11.4); th congress (11.2); catholic (10.9); benefits (10.9); senator (10.9); january (10.5); football (10.1); by senator (9.1); championship (8.9); unemployment benefits (8.7); mr gregg (8.5)

**Composition** : part <20 mots (mois) 0.278; part <20 mots (voisins) 0.252; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.044; part phrases « ? » (voisins) 0.031; mots par discours (mois) 97.934; mots par discours (voisins) 105.250

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.524) :

- id 739197, 373 mots, arousal 0.471, contribution -0.0003 : « Ms. HART. Mr. Speaker, I stand before my colleagues today supportive, clearly, of extending unemployment benefits. I represent parts of six counties in western Pennsylvania; and we have seen the unemployment rate rise, as others have in this body. But to call what we are doing today a dereliction of… »
- id 1186893, 318 mots, arousal 0.466, contribution -0.0003 : « Mr. RENZI. Mr. Speaker, on behalf of Representatives Kolbe, Pastor, Hayworth and Grijalva, I rise today to introduce the Zuni Indian Tribe Water Rights Settlement Act of 2003. Senators Kyl and McCain will be introducing the Senate version of this important legislation. The Zuni Indian Tribe Water Ri… »
- id 739497, 301 mots, arousal 0.468, contribution -0.0003 : « Mr. SARBANES. Mr. President, the purpose of this amendment is to redirect funding that was made available in the Transportation Equity Act for the 21st Century for the construction of a pedestrian and bicycle bridge across the Susquehanna between Havre de Grace and Perryville, MD to a related projec… »

**Fait historique proposé** : Loi de finances au Sénat (amendements)  
**Niveau d'appui** : genre / procédure  
**Commentaire** : z résidu = −0,1 : composition.

## us_congress|A|2003-03 — + z = 4.29 (résidu de composition : z = 4.48), 1178 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : budget (18.8); troops (13.0); nickles (12.9); cuts (12.5); mr nickles (11.9); conrad (11.9); women (11.8); march (11.4); our troops (11.4); and women (11.2); the budget (11.1); men and (11.1); budget resolution (10.6); men (10.4); mr conrad (10.3)

**Composition** : part <20 mots (mois) 0.256; part <20 mots (voisins) 0.245; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.030; part phrases « ? » (voisins) 0.031; mots par discours (mois) 109.346; mots par discours (voisins) 106.030

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.522) :

- id 740705, 315 mots, arousal 0.687, contribution +0.0004 : « Mr. LANTOS. Mr. Speaker, I yield myself such time as I may consume. Mr. Speaker, I rise in strong support of this resolution. First I would like to congratulate my good friend and colleague, the gentlewoman from Minnesota (Ms. McCollum), the principal author of this important resolution, for bringin… »
- id 740305, 310 mots, arousal 0.686, contribution +0.0004 : « Ms. WATSON. Mr. Speaker, today I rise to share the good news of the nomination of The Rosa Parks Story for an NAACP Image Award. It is nominated in the category of Outstanding Television Movie, Miniseries or Dramatic Special. Ms. Angela Bassett is also nominated for an award for Outstanding Actress … »
- id 1187349, 262 mots, arousal 0.685, contribution +0.0003 : « Mr. McINNIS. Mr. Speaker, I would like to take this opportunity to pay tribute to Carl Goss of Pueblo, Colorado on the occasion of his ninetieth birthday. A true Colorado native, Carl was born on April 1, 1913. As Carl celebrates this impressive milestone in his life, I would like to honor him and h… »

**Fait historique proposé** : Invasion de l'Irak (20 mars 2003) ; résolution budgétaire  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « troops », « our troops ».

## us_congress|A|2004-01 — + z = 6.04 (résidu de composition : z = 8.44), 195 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : catholic (13.8); pension (10.9); bankruptcy (10.2); luther (9.5); the pension (9.1); user (8.9); kenneth (8.7); january (8.5); user fee (8.1); schools (8.0); polio (8.0); janet (7.8); anderson (7.7); hal (7.7); girl scouts (7.7)

**Composition** : part <20 mots (mois) 0.138; part <20 mots (voisins) 0.235; part phrases « ! » (mois) 0.002; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.018; part phrases « ? » (voisins) 0.030; mots par discours (mois) 127.323; mots par discours (voisins) 108.301

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.522) :

- id 748938, 337 mots, arousal 0.641, contribution +0.0016 : « Mr. WELDON of Florida. Mr. Speaker, I rise to commemorate the life and service of Rev. Luther Vincent Laite III. Rev. Laite, a pastor and disabled American veteran of the United States Navy. Rev. Laite died on December 7, 2003, of complications from asbestosis, a disease contracted while serving his… »
- id 748954, 218 mots, arousal 0.642, contribution +0.0010 : « Ms. GINNY BROWN-WAITE of Florida. Mr. Speaker, I rise today to honor Hattie Hall, a resident of my Fifth Congressional District of Florida and a woman who has become something very few of us ever will. Mrs. Hall is a centenarian and at 101 she is a mother to 5 sons, a grandmother to 10 grandchildren… »
- id 748943, 415 mots, arousal 0.585, contribution +0.0010 : « Mr. DAVIS of Illinois. Mr. Speaker, I yield myself such time as I may consume as I prepare to close. Listening to the discussion reminds me of the fact that I spent some time as a big brother, and I think I may have gotten more out of the relationship than the young fellow who was my little brother.… »

**Fait historique proposé** : Janvier mince : hommages  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|A|2004-11 — + z = 7.14 (résidu de composition : z = 5.31), 380 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : scouts (12.3); the boy (11.7); boy scouts (11.3); boy (11.2); november (9.9); professor (9.5); scout (9.2); williams (8.5); scouts of (8.2); marine (7.9); lipinski (7.8); boston (7.6); cadet (7.4); american indian (7.2); eagle scout (7.1)

**Composition** : part <20 mots (mois) 0.158; part <20 mots (voisins) 0.227; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.014; part phrases « ? » (voisins) 0.024; mots par discours (mois) 135.734; mots par discours (voisins) 112.796

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.524) :

- id 755702, 279 mots, arousal 0.660, contribution +0.0007 : « Mr. McINNIS. Mr. Speaker, it is my honor to rise and pay tribute to a tremendous public servant from my hometown of Grand Junction, Colorado. Kristi Knowles was recently nominated as Grand Junction, Colorado's ``Officer of the Year''; it is my honor to call her heroic service to the attention of thi… »
- id 755829, 287 mots, arousal 0.650, contribution +0.0007 : « Mr. BURTON of Indiana. I thank the gentleman for yielding me this time. Mr. Speaker, I am no longer the chairman of the Committee on Government Reform, but I am the chairman of a subcommittee and I do appreciate it. The gentleman from Virginia (Mr. Tom Davis) might take issue with that. Let me just … »
- id 755826, 379 mots, arousal 0.613, contribution +0.0007 : « Mr. TAYLOR of Mississippi. Mr. Speaker, there is a lot of talk about morality on this House floor and about patriotism. I want someone to explain to me how it can be moral for a father to stick his kids with his bills. How can it be moral for me to stick my three kids and Charlie Stenholm's beautifu… »

**Fait historique proposé** : Session de fin de mandat : hommages (scouts)  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|A|2005-06 — − z = -3.09 (résidu de composition : z = -4.22), 1507 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : mr chairman (23.4); chairman (20.4); domenici (13.8); june (13.2); mr domenici (12.6); amendment (12.4); obey (12.1); wolf (11.1); mr obey (11.0); chairman yield (10.9); flag (10.4); mr wolf (10.4); united nations (10.1); nations (10.0); burns (9.9)

**Composition** : part <20 mots (mois) 0.260; part <20 mots (voisins) 0.228; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.027; part phrases « ? » (voisins) 0.025; mots par discours (mois) 108.364; mots par discours (voisins) 112.648

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.524) :

- id 1195595, 296 mots, arousal 0.450, contribution -0.0001 : « Mr. BURNS. Mr. President, I ask unanimous consent that other than a series of amendments which have been cleared by both managers, all other amendments be withdrawn, with the exception of the following amendments, and, further, that the amendments be considered as follows: Boxer amendment No. 1023, … »
- id 759052, 279 mots, arousal 0.447, contribution -0.0001 : « Mr. THOMAS. Mr. President, I would like to announce for the information of the Senate and the public that the following hearing has been scheduled before the Subcommittee on National Parks of the Committee on Energy and Natural Resources: The hearing will be held on Tuesday, June 14th 2005, at 10:00… »
- id 759525, 386 mots, arousal 0.481, contribution -0.0001 : « Mr. UDALL of Colorado. Mr. Speaker, I rise today to introduce the Weather Modification Research and Technology Transfer Authorization Act. This bill will increase and enhance research and development in weather modification to better understand its effectiveness in addressing drought in our country.… »

**Fait historique proposé** : Amendements aux lois de finances  
**Niveau d'appui** : genre / procédure  
**Commentaire** : « mr chairman », « amendment ».

## us_congress|A|2006-05 — − z = -3.67 (résidu de composition : z = -3.61), 1561 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : mr chairman (20.4); chairman (17.8); amendment (14.3); million (11.7); energy (10.9); chairman yield (10.5); forest (10.3); this amendment (10.0); mr specter (9.9); oil (9.3); specter mr (9.0); specter (8.9); gas (8.5); earmarks (8.1); mr cochran (7.9)

**Composition** : part <20 mots (mois) 0.254; part <20 mots (voisins) 0.234; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.027; part phrases « ? » (voisins) 0.026; mots par discours (mois) 107.644; mots par discours (voisins) 111.284

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.525) :

- id 767247, 275 mots, arousal 0.460, contribution -0.0001 : « Mr. SOUDER. Mr. Speaker, I rise today in support of a bill that would offer relief to Mennonite Mutual Aid, a organization affiliated with the Mennonite church based in Indiana that provides individuals with socially-conscious investment and retirement options. For more than 40 years Mennonite Mutua… »
- id 767383, 238 mots, arousal 0.452, contribution -0.0001 : « Mr. SPECTER. Mr. President, I ask unanimous consent the following first-degree amendments be in order: First, Senator Leahy on No. 4117, with 20 minutes equally divided; Senator Grassley on title III, with 20 minutes for Senator Cornyn, 5 minutes for Senator Kennedy, 5 minutes for Senator Obama, 5 m… »
- id 1198867, 315 mots, arousal 0.472, contribution -0.0001 : « Mrs. FEINSTEIN. Mr. President, I rise to introduce legislation that will restore authority to the Forest Service to retain marina permit revenue for local expenditure. Within some National Forests, the Forest Service has partnered with local small business owners, allowing them to operate houseboat … »

**Fait historique proposé** : Amendements aux lois de finances  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|A|2006-08 — − z = -12.38 (résidu de composition : z = -12.71), 132 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : stevens (15.4); mr stevens (15.1); counseling (12.1); stevens mr (11.5); mr president (11.3); defense appropriations (10.7); tax (10.6); xvi (10.4); rule xvi (10.4); death tax (9.9); credit (9.3); fencing (9.2); pension (9.0); information security (9.0); mr frist (8.9)

**Composition** : part <20 mots (mois) 0.235; part <20 mots (voisins) 0.229; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.026; part phrases « ? » (voisins) 0.024; mots par discours (mois) 100.273; mots par discours (voisins) 113.219

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.524) :

- id 769816, 298 mots, arousal 0.453, contribution -0.0016 : « Mr. DREIER. Mr. Speaker, the Committee on Rules has announced that it may meet the week of September 4th to grant a rule which could limit the amendment process for floor consideration of the bill H.R. 503, to amend the Horse Protection Act to prohibit the shipping, transporting, moving, delivering,… »
- id 769842, 295 mots, arousal 0.460, contribution -0.0014 : « Mr. STEVENS. Madam President, this amendment violates rule XVI in terms of the second portion of the amendment, part (b)(2), page 2. If it applied just to the reports delivered to the Appropriations Committee, it would not, in my opinion. I have already said I am going to raise rule XVI on any amend… »
- id 1199807, 302 mots, arousal 0.467, contribution -0.0013 : « Mr. SESSIONS. Mr. President, I want to take a minute to let my colleagues know what the chairman of the Finance Committee, Senator Coleman, and I have discussed with respect to the consideration of a particular section of the Pension Protection Act of 2006--Section 1220. Namely, that section would e… »

**Fait historique proposé** : Août mince au Sénat : procédure (crédits de défense)  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 132 discours.

## us_congress|A|2006-11 — − z = -3.91 (résidu de composition : z = -4.44), 167 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : lugar (12.7); india (11.7); mr lugar (11.2); lugar mr (9.7); northeast (9.5); brooklyn (9.1); hutchison (8.9); midwest (8.9); laredo (8.8); jon (8.6); hutchison mr (8.6); the agriculture (8.3); mrs hutchison (8.2); res res (8.2); agriculture appropriations (8.1)

**Composition** : part <20 mots (mois) 0.144; part <20 mots (voisins) 0.226; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.016; part phrases « ? » (voisins) 0.024; mots par discours (mois) 125.886; mots par discours (voisins) 112.305

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.524) :

- id 771118, 357 mots, arousal 0.476, contribution -0.0008 : « Mr. CUELLAR. Mr. Speaker, I rise today to honor Judge George P. Kazen as a recipient of the 2006 Longhorn Legacy Awards, given to him on October 5th, 2006 by the Laredo Chapter of the University of Texas Ex- Students Association. Judge Kazen received his law degree with honors from the University of… »
- id 771045, 192 mots, arousal 0.453, contribution -0.0007 : « Mr. RADANOVICH. Mr. Speaker, I yield myself as much time as I may consume. H.R. 1129, introduced by Representative Mark Udall, would authorize a small land exchange in Pitkin County, Colorado, between the Bureau of Land Management, the U.S. Forest Service, and Pitkin County. This bill was passed by … »
- id 1200374, 308 mots, arousal 0.482, contribution -0.0006 : « Mr. BRADY of Pennsylvania. Mr. Speaker, I rise to honor one of Philadelphia's most important leaders, my friend, Wade Stevens. Mr. Stevens is the Business Manager of the Laborer's International Union's District Council of the Metropolitan Area of Philadelphia and Vicinity. In this capacity he has be… »

**Fait historique proposé** : Session de fin de mandat : hommages ; accord nucléaire avec l'Inde  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|A|2008-12 — + z = 4.48 (résidu de composition : z = 3.95), 114 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : auto (12.9); industry (12.2); rick (11.8); auto industry (11.4); bankruptcy (9.9); trafficking (9.8); phil (9.1); diana (8.8); the auto (8.6); mr dreier (8.4); dreier (8.3); automakers (8.3); karen (8.3); human trafficking (8.3); scout (7.7)

**Composition** : part <20 mots (mois) 0.237; part <20 mots (voisins) 0.230; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.016; part phrases « ? » (voisins) 0.024; mots par discours (mois) 117.211; mots par discours (voisins) 113.318

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.527) :

- id 788611, 175 mots, arousal 0.655, contribution +0.0017 : « Mr. COURTNEY. Madam Speaker, Carol Girard of Voluntown, Connecticut, is an inspiration to all of us. Last year a devastating fire forced Carol, her husband, Thomas, and family from their home and into a camper in the shadow of the home's charred remains. After that loss, Carol suffered the ultimate … »
- id 1207871, 313 mots, arousal 0.582, contribution +0.0013 : « Mr. ROSKAM. Mr. Speaker, I want to applaud the gentleman from Ohio (Mr. Kucinich) with his passion and his clarity really, but really want to urge a little bit of caution. And I think the reason for caution was on display today in the House Financial Services Committee on a different issue. We had s… »
- id 788653, 213 mots, arousal 0.596, contribution +0.0011 : « Mrs. CLINTON. Madam President, I would like to take a moment to remember one of my constituents and a life-long New Yorker, Mary Sweeney of Niagara Falls. Seven years ago, it was my great honor to send congratulations to Mary and her husband John on the occasion of their 50th wedding anniversary. I … »

**Fait historique proposé** : Sauvetage de l'industrie automobile (déc. 2008)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « auto industry », « bankruptcy ».

## us_congress|A|2009-08 — − z = -6.66 (résidu de composition : z = -4.52), 103 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : kohl (15.1); clinics (13.0); mr kohl (12.7); animal (11.2); mr president (11.0); tenants (11.0); amendment no (10.9); president (10.7); amendment (10.3); senator (10.1); ask unanimous (9.6); hunter (9.6); unanimous consent (9.4); brownback (9.4); unanimous (9.4)

**Composition** : part <20 mots (mois) 0.301; part <20 mots (voisins) 0.228; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.019; part phrases « ? » (voisins) 0.026; mots par discours (mois) 78.922; mots par discours (voisins) 115.252

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.527) :

- id 794861, 355 mots, arousal 0.476, contribution -0.0022 : « Mr. DODD. Mr. President, for too long, tenants have been the innocent victims of the foreclosure crisis. Countless tenants across the country have been forced to leave their homes simply because their landlords were unable to pay their mortgages. Too often, these tenants had no idea that the propert… »
- id 1210507, 367 mots, arousal 0.480, contribution -0.0021 : « Mr. LEAHY. Mr. President, today I am introducing legislation to clarify the application of the Federal Tort Claims Act and how it applies to free medical clinics. In my home State of Vermont, free clinics provide important health care, and in these tough economic times they provide an essential safe… »
- id 1210513, 133 mots, arousal 0.461, contribution -0.0011 : « Mr. BINGAMAN. Mr. President, I would like to announce for the information of the Senate and the public that a field hearing has been scheduled before the Subcommittee on National Parks. The hearing will be held on Monday, August 24, 2009, at 1:30 p.m., in the Board Room of Town Hall, 170 MacGregor A… »

**Fait historique proposé** : Août mince au Sénat : amendements  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 103 discours ; t −1,9.

## us_congress|A|2010-01 — + z = 5.26 (résidu de composition : z = 5.18), 361 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : haiti (14.9); january (11.0); cancer (10.5); specter (10.2); detection (9.8); of haiti (9.6); early detection (9.0); dr (8.7); earthquake (8.5); breast (8.5); catholic (8.5); haitian (8.5); breast cancer (8.4); school of (8.3); on january (8.0)

**Composition** : part <20 mots (mois) 0.144; part <20 mots (voisins) 0.207; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.014; part phrases « ? » (voisins) 0.026; mots par discours (mois) 139.346; mots par discours (voisins) 117.301

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.525) :

- id 1211341, 348 mots, arousal 0.635, contribution +0.0008 : « Ms. JACKSON LEE of Texas. Madam Speaker, I rise today in strong support of H. Res. 1011, to recognize the importance of cervical health and of detecting cervical cancer during its earliest stages and supporting the goals and ideals of Cervical Health Awareness Month, introduced by my distinguish col… »
- id 1211332, 243 mots, arousal 0.671, contribution +0.0007 : « Mr. LAUTENBERG. Mr. President, I thank my colleague from Pennsylvania, and I congratulate him for having cast 10,000 votes. We all know Senator Specter so well, and we know that 10,000 votes cast by him represents 10,000 thoughtful decisions. He is a lawyer of distinction. He came to the Senate and … »
- id 796651, 406 mots, arousal 0.586, contribution +0.0005 : « Mr. AKIN. So we've got some solutions. I was just thinking about the voters in all the different States that are frustrated. They may be listening to us even here on the floor of the Congress, and they're thinking, Do they guys get it or not? Why are they talking about these huge Big Government solu… »

**Fait historique proposé** : Séisme en Haïti (12 janv. 2010)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « haiti », « earthquake ».

## us_congress|A|2010-02 — + z = 5.24 (résidu de composition : z = 4.35), 577 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : intelligence (17.0); cybersecurity (12.2); the intelligence (11.2); february (11.2); jack (10.7); intelligence community (9.8); on february (8.7); elementary (8.5); murtha (8.4); paygo (8.0); our intelligence (7.9); antitrust (7.7); hoekstra (7.6); conservation (7.6); tax cuts (7.5)

**Composition** : part <20 mots (mois) 0.196; part <20 mots (voisins) 0.197; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.028; part phrases « ? » (voisins) 0.024; mots par discours (mois) 124.232; mots par discours (voisins) 118.668

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.526) :

- id 797044, 286 mots, arousal 0.650, contribution +0.0005 : « Ms. JACKSON LEE of Texas. Madam Speaker, I rise today in strong support of H. Con. Res. 227, brought forth by my esteemed colleague, Representative Edolphus Towns, New York, which articulates support for the ultimate goal that the National Urban Crimes Awareness Week stands to convey. This message i… »
- id 796963, 402 mots, arousal 0.612, contribution +0.0005 : « Mr. CARTER. You brought up something that has bothered me about this whole process since the day it started. First off, I would argue, and I think that the evidence shows overwhelmingly, that we are being treated as--both the Republican minority and the American people--by a group of folks who belie… »
- id 796875, 207 mots, arousal 0.669, contribution +0.0004 : « Mr. CAO. Mr. Speaker, the New Orleans Saints' first trip to the Super Bowl this Sunday has not only boosted the morale of Orleans and Jefferson Parishes, but it has also changed the way New Orleanians think of their city and themselves. I am honored to convey New Orleanians' sentiments regarding the… »

**Fait historique proposé** : Hommages à John Murtha (décès le 8 févr. 2010), cybersécurité  
**Niveau d'appui** : supposé  
**Commentaire** : 

## us_congress|A|2010-11 — + z = 4.23 (résidu de composition : z = 4.33), 295 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : november (14.2); on november (11.5); farmers (10.2); jerry (9.9); medal (8.9); holocaust (8.7); justice (8.7); madam speaker (7.9); gear (7.8); college (7.5); harrison (7.4); howard (7.4); woolsey mr (7.1); nato (7.1); food safety (7.1)

**Composition** : part <20 mots (mois) 0.163; part <20 mots (voisins) 0.221; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.012; part phrases « ? » (voisins) 0.022; mots par discours (mois) 129.790; mots par discours (voisins) 119.201

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.527) :

- id 1213650, 292 mots, arousal 0.725, contribution +0.0015 : « Mr. DANIEL E. LUNGREN of California. Madam Speaker, I rise today to pay tribute to Calvin ``Cal'' Worthington, a great American entrepreneur who is turning 90 years old this week. When I think of Mr. Worthington, the first thing which comes to mind is that he is a true ``Renaissance Man.'' He proudl… »
- id 1213654, 332 mots, arousal 0.615, contribution +0.0008 : « Mr. LEVIN. Madam Speaker, I yield myself such time as I may consume. Madam Speaker, this is called an emergency bill because it is an emergency. For millions of people, this is an emergency. Unemployment benefits are going to run out in a few days. Therefore, it is an emergency for the United States… »
- id 1213635, 350 mots, arousal 0.590, contribution +0.0006 : « Mr. OLSON. I thank my colleague from Florida. Mr. Speaker, I rise today in support of Senate bill 3774. I introduced companion legislation, H.R. 5790, which would do the same thing as this good bill. Two years ago, Hurricane Ike tore through the Gulf of Mexico and made landfall in Galveston, Texas. … »

**Fait historique proposé** : Session de fin de mandat : hommages  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|A|2012-11 — + z = 4.98 (résidu de composition : z = 6.21), 395 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : mr levin (13.2); levin (13.1); russia (12.2); trade (11.2); stem (8.8); visas (8.7); taylor (8.2); levin mr (8.0); november (7.7); wind (7.7); dave (7.7); israel (7.6); staff sergeant (7.5); congregation (7.5); afghanistan (7.4)

**Composition** : part <20 mots (mois) 0.223; part <20 mots (voisins) 0.207; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.022; part phrases « ? » (voisins) 0.018; mots par discours (mois) 115.147; mots par discours (voisins) 119.872

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.527) :

- id 814640, 342 mots, arousal 0.639, contribution +0.0008 : « Mr. LEAHY. I join my colleagues in welcoming him back to this body, in which he has served with distinction from his very first day here as he did in the other body. It tears my heart apart to hear of this kind of suppression. In Vermont, we have pride in our ability to vote. We have Town Meeting Da… »
- id 814764, 342 mots, arousal 0.612, contribution +0.0006 : « Ms. AYOTTE. Mr. President, today I want to honor my Air Force legislative fellow, active duty MAJ Alison ``Babs'' Kamataris. For the past year, Babs has been an invaluable member of my legislative team. Babs has served with honor and distinction in the United States Air Force for nearly 15 years. Sh… »
- id 814713, 384 mots, arousal 0.580, contribution +0.0005 : « Mr. SHULER. Mr. Speaker, I rise today to honor the members of my Congressional Staff who have served with me over the past six years while I have been in office. A Member of Congress' most important responsibility is to provide exceptional constituent services and my team is second to none in provid… »

**Fait historique proposé** : Relations commerciales avec la Russie (loi Magnitsky)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : Sujet législatif.

## us_congress|A|2014-02 — − z = -4.97 (résidu de composition : z = -4.62), 444 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : february (14.9); water (11.2); on february (10.6); regulations (8.3); consumer (7.4); fish (7.2); tucson (7.0); of water (6.9); scranton (6.7); february at (6.7); central valley (6.6); grazing (6.5); bear (6.5); phone (6.5); the delta (6.5)

**Composition** : part <20 mots (mois) 0.239; part <20 mots (voisins) 0.207; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.016; part phrases « ? » (voisins) 0.020; mots par discours (mois) 108.270; mots par discours (voisins) 123.357

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.527) :

- id 822027, 358 mots, arousal 0.460, contribution -0.0005 : « Ms. FOXX. Mr. Speaker, when the Committee on Oversight and Government Reform filed its report (H. Rept. 113-352, Part 1) to accompany H.R. 899 on February 14, 2014, it included an exchange of letters between the Chairman of the Committee on Rules and the Chairman of the Committee on Oversight and Go… »
- id 822049, 270 mots, arousal 0.466, contribution -0.0003 : « Mr. LANKFORD. Mr. Chairman, I am submitting for the Record letters of exchange between the Committee on Oversight and Government Reform and the Committees on Budget and Judiciary and Rules regarding the committees' jurisdictional interest in H.R. 899. House of Representatives, Committee on Rules, Wa… »
- id 1222148, 252 mots, arousal 0.470, contribution -0.0003 : « Mr. REID. I ask unanimous consent that at a time to be determined by the majority leader, with the concurrence of Senator McConnell, the Senate proceed to the consideration of Calendar No. 251, S. 1752; that if a cloture motion is filed on the bill, there be 2 hours of debate on S. 1752 and S. 1917,… »

**Fait historique proposé** : Mois sans thème dominant  
**Niveau d'appui** : aucun événement identifié  
**Commentaire** : 

## us_congress|A|2014-09 — − z = -5.47 (résidu de composition : z = -5.74), 465 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : september (11.2); isis (10.7); alabama (10.4); syrian (9.0); on september (8.9); syria (8.8); isil (8.6); music (8.2); army (8.0); valley (7.8); mckeon (6.7); continuing resolution (6.4); mr mckeon (6.4); iraq (6.4); threat (6.2)

**Composition** : part <20 mots (mois) 0.187; part <20 mots (voisins) 0.209; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.009; part phrases « ? » (voisins) 0.014; mots par discours (mois) 127.209; mots par discours (voisins) 119.244

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.527) :

- id 1223545, 282 mots, arousal 0.477, contribution -0.0002 : « Mr. VALADAO. Mr. Speaker, I rise today to congratulate the University of California Cooperative Extension (UCCE) Kings County and Bob Beede for being named the 2014 Agriculture Supporter of the Year by the Lemoore Chamber of Commerce. For 100 years, UCCE advisors and specialists have worked with com… »
- id 825464, 301 mots, arousal 0.491, contribution -0.0002 : « Mr. WAXMAN. I yield myself 2 additional minutes. We said it is not fair to discriminate and deny, allow insurance companies to deny the chance for people with preexisting conditions to buy insurance. The Republicans said, Oh, yeah, we don't think that is a good idea, but they didn't have a plan to d… »
- id 825153, 200 mots, arousal 0.473, contribution -0.0002 : « Mr. LOWENTHAL. Mr. Speaker, this bill would provide an exemption to the Migratory Bird Treaty Act, the MBTA, for the sale of Alaskan Native handicrafts that seems consistent with exemptions provided to Alaska Natives in other important conservation laws, like the Endangered Species Act and the Marin… »

**Fait historique proposé** : Autorisation d'entraîner les rebelles syriens contre l'EI  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : Arousal en baisse.

## us_congress|A|2015-03 — + z = 3.02 (résidu de composition : z = 3.33), 598 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : budget (25.1); march (12.0); forty (11.9); the budget (11.9); award (10.7); arvada (10.6); wheat ridge (10.4); wheat (10.4); for youth (10.0); ridge (9.9); ambassadors for (9.9); ambassadors (9.8); ridge service (9.8); youth award (9.8); service ambassadors (9.8)

**Composition** : part <20 mots (mois) 0.172; part <20 mots (voisins) 0.203; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.016; part phrases « ? » (voisins) 0.013; mots par discours (mois) 128.007; mots par discours (voisins) 118.508

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.527) :

- id 1224559, 369 mots, arousal 0.631, contribution +0.0005 : « Mr. SWALWELL of California. The bay area is a beautiful place to live. It is 80 degrees there this week. It is one of the most educated places in the world. It has an innovation economy that is charting the course for the new American economy and is really defining how the American worker is going t… »
- id 827624, 325 mots, arousal 0.600, contribution +0.0003 : « Mr. HELLER. Mr. President, today, I wish to congratulate Justice Best on being chosen as a second prize winner in C-SPAN's national 2015 StudentCam competition. Ms. Best is a junior at Spanish Springs High School in Sparks, NV, and was one of 5,000 students in 45 States to compete. This was the larg… »
- id 827199, 287 mots, arousal 0.608, contribution +0.0003 : « Mr. WOMACK. I appreciate the gentleman's perspective. Finally, Mr. Speaker, I want to show you this one. I was fortunate to get elected in 2010 by a significant majority of the people in the Third District of Arkansas. I consider that area of our State to be the most dynamic in all of our State. It … »

**Fait historique proposé** : Budget ; prix décernés à des jeunes (hommages locaux)  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|A|2017-01 — − z = -4.16 (résidu de composition : z = -4.54), 628 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : repeal (14.4); abortion (13.4); obamacare (10.4); the affordable (10.2); affordable care (10.2); affordable (9.7); care (9.6); january (9.0); now yield (8.9); insurance (8.9); abortions (8.7); care act (8.7); budget (8.6); resolution (8.6); regulations (8.3)

**Composition** : part <20 mots (mois) 0.217; part <20 mots (voisins) 0.161; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.014; part phrases « ? » (voisins) 0.012; mots par discours (mois) 118.842; mots par discours (voisins) 132.223

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.529) :

- id 837208, 279 mots, arousal 0.464, contribution -0.0002 : « Ms. JACKSON LEE. Mr. Speaker, I rise in support of H.R. 460, the ``Improving Rural Call Quality and Reliability Act of 2017'', which amends the Communications Act of 1934 to require voice communications that charge users to register with the FCC, and comply with service quality standards to be estab… »
- id 837107, 286 mots, arousal 0.468, contribution -0.0002 : « Mr. ADERHOLT. Mr. Chairman, I yield myself such time as I may consume. Mr. Chairman, I present to you an amendment, as the chairman of the Appropriations Subcommittee for Agriculture, that provides funding oversight for the Commodity Futures Trading Commission, known as the CFTC. This amendment that… »
- id 1228693, 298 mots, arousal 0.475, contribution -0.0002 : « Ms. CHENEY. Madam Speaker, I rise today in support of House Resolution 55, which provides a closed rule for consideration of H.R. 7, the No Taxpayer Funding for Abortion and Abortion Insurance Full Disclosure Act. This bipartisan bill will codify and make permanent what is commonly referred to as th… »

**Fait historique proposé** : Début de l'abrogation de l'Obamacare  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « repeal », « obamacare ».

## us_congress|A|2017-02 — − z = -3.52 (résidu de composition : z = -3.42), 442 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : rule (18.1); this rule (11.3); buffalo (11.0); february (10.2); coal (9.7); alaska (8.3); this resolution (7.6); congressional review (7.4); review act (7.4); colorado (7.3); forty (7.2); title (7.2); resolution (7.1); blm (7.0); family planning (7.0)

**Composition** : part <20 mots (mois) 0.190; part <20 mots (voisins) 0.158; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.013; part phrases « ? » (voisins) 0.011; mots par discours (mois) 127.176; mots par discours (voisins) 133.198

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.529) :

- id 837446, 280 mots, arousal 0.463, contribution -0.0003 : « Ms. JACKSON LEE. Mr. Speaker, I rise in support of H.R. 460, the Improving Rural Call Quality and Reliability Act of 2017, which amends the Communications Act of 1934 to require voice communications that charge users to register with the FCC and comply with service quality standards to be establishe… »
- id 837520, 253 mots, arousal 0.464, contribution -0.0003 : « Mr. COTTON. Mr. President, I have five requests for committees to meet during today's session of the Senate. They have the approval of the Majority and Minority leaders. Pursuant to Rule XXVI, paragraph 5(a), of the Standing Rules of the Senate, the following committees are authorized to meet during… »
- id 837699, 317 mots, arousal 0.477, contribution -0.0003 : « Mr. CONNOLLY. Mr. Speaker, I rise today to recognize the nominees for 2016-2017 Principal of the Year Award for Prince William County Public Schools. The winner will be named the Prince William County Principal of the Year. Principals who meet the criteria for the award are those who manage effectiv… »

**Fait historique proposé** : Résolutions du Congressional Review Act  
**Niveau d'appui** : genre / procédure  
**Commentaire** : Procédure.

## us_congress|A|2018-11 — + z = 7.41 (résidu de composition : z = 7.75), 249 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : our state (12.4); messer (11.1); friendship (10.9); mr messer (10.5); messer mr (10.5); god has (10.1); indiana (9.6); planned for (9.6); has planned (9.6); on personal (9.5); personal note (9.5); success in (9.5); friendship and (9.4); that god (9.4); in congress (9.3)

**Composition** : part <20 mots (mois) 0.080; part <20 mots (voisins) 0.167; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.005; part phrases « ? » (voisins) 0.009; mots par discours (mois) 152.863; mots par discours (voisins) 129.593

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.528) :

- id 846083, 401 mots, arousal 0.590, contribution +0.0007 : « Mr. LAMBORN. Mr. Speaker, I thank my colleague for being here tonight and for all of his work in Congress. We are honored to have him as one of our colleagues. I appreciate his service as a veteran for many years in the U.S. Marine Corps. Mr. Speaker, I am going to talk for a few minutes about an ex… »
- id 846069, 238 mots, arousal 0.626, contribution +0.0006 : « Mr. KEATING. Mr. Speaker, I rise today in recognition of David Tyler Carleton, a resident of Bourne, Massachusetts, who will turn 100 years young on November 27th. Mr. Carleton has been lucky enough to call Massachusetts his home for much of his life. Born in East Bridgewater, David graduated from M… »
- id 845952, 356 mots, arousal 0.594, contribution +0.0006 : « Ms. COLLINS. Mr. President, today I wish to commemorate the 300th anniversary of the town of Falmouth, ME. As one of the oldest communities in Maine, Falmouth holds a very special place in our State's history and one that exemplifies the determination and resiliency of our people. While this landmar… »

**Fait historique proposé** : Session de fin de mandat : adieux  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|A|2020-02 — − z = -3.54 (résidu de composition : z = -4.46), 463 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : union (15.0); puerto (11.5); puerto rico (10.9); rico (10.9); february (10.7); gun (10.3); medicaid (9.8); tobacco (9.2); gun violence (9.0); scout (8.6); the union (8.5); wilderness (8.3); pro (8.3); eagle (8.1); lake (8.1)

**Composition** : part <20 mots (mois) 0.184; part <20 mots (voisins) 0.206; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.006; part phrases « ? » (voisins) 0.009; mots par discours (mois) 133.888; mots par discours (voisins) 125.733

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.529) :

- id 851561, 373 mots, arousal 0.466, contribution -0.0004 : « Mr. SCOTT of Virginia. Mr. Chair, under current law, which has been in effect since 1935, an employer may voluntarily recognize the union if a majority of employees have demonstrated support through signed cards or a petition to organize. If an employer decides not to recognize the union based on th… »
- id 851559, 329 mots, arousal 0.482, contribution -0.0002 : « Ms. WILD. Mr. Chairman, I yield myself such time as I may consume. I rise to offer a very simple amendment that I am hopeful will assuage the concerns of my friend and colleague, Ms. Foxx, regarding privacy issues. This amendment very simply clarifies a provision in the PRO Act that deals with the l… »
- id 851670, 249 mots, arousal 0.469, contribution -0.0002 : « Mr. KELLY of Mississippi. Madam Speaker, our Nation's small business manufacturers have an invaluable impact on our economy. This past October, I introduced H.R. 4702, the Small Business Size Standard Manufacturing Clarification Act of 2019. This legislation will help thousands of defense and nation… »

**Fait historique proposé** : Mois sans thème dominant  
**Niveau d'appui** : aucun événement identifié  
**Commentaire** : Le COVID n'apparaît pas encore.

## us_congress|A|2020-07 — + z = 3.35 (résidu de composition : z = 2.93), 541 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : amendment (15.1); this amendment (12.7); lewis (11.6); john (11.5); amendments (9.7); childcare (9.7); john lewis (9.5); en bloc (9.2); my amendment (9.1); no nay (9.1); bloc (9.0); july (8.4); nay on (8.0); nay (7.5); nuclear (7.1)

**Composition** : part <20 mots (mois) 0.283; part <20 mots (voisins) 0.193; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.009; part phrases « ? » (voisins) 0.008; mots par discours (mois) 126.150; mots par discours (voisins) 120.387

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.529) :

- id 1235439, 307 mots, arousal 0.651, contribution +0.0006 : « Mr. CARDENAS. Mr. Speaker, I appreciate this hour to honor one of the most beautiful human beings that ever walked this Earth. Many of us believe in God, and many of us try to be the best that we can be, but few of us are capable and able to live a life of true love and of tremendous dignity and res… »
- id 1235441, 387 mots, arousal 0.596, contribution +0.0004 : « Mr. AUSTIN SCOTT of Georgia. Mr. Speaker, I thank the gentleman from North Carolina (Mr. Walker) for yielding to me to speak about my friend and colleague, Congressman John Lewis, a man that I loved. I will miss dearly him saying, ``I love you too, brother.'' There is no telling how many times John … »
- id 852994, 360 mots, arousal 0.593, contribution +0.0003 : « Mr. BLUMENAUER. Mr. Speaker, it is an honor and a joy to acknowledge my one-quarter century relationship with our friend, John Lewis. The better I got to know him, the deeper my respect for his courage, his determination, and his strength. People have remarked about his gentle spirit, his kindness, … »

**Fait historique proposé** : Hommages à John Lewis (décès le 17 juil. 2020) ; amendements à la loi de défense  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : 

## us_congress|A|2020-08 — + z = 5.51 (résidu de composition : z = 2.22), 100 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : call no (15.9); postal (15.3); on roll (15.0); roll call (14.9); roll (14.7); nay on (14.2); no nay (13.9); nay (13.7); postal service (13.4); the postal (13.2); mail (12.9); call (12.3); august (9.6); postmaster (8.7); no yea (8.2)

**Composition** : part <20 mots (mois) 0.130; part <20 mots (voisins) 0.204; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.015; part phrases « ? » (voisins) 0.009; mots par discours (mois) 149.590; mots par discours (voisins) 122.794

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.529) :

- id 853220, 274 mots, arousal 0.640, contribution +0.0020 : « Mr. McGOVERN. Madam Speaker, I yield myself such time as I may consume. I am just getting a little sick and tired of all of the excuses as to why my Republican friends don't want to join us in helping the American people. My friend mentioned the appropriations bills. Well, with all due respect, we p… »
- id 853249, 260 mots, arousal 0.613, contribution +0.0015 : « Mr. TIMMONS. Madam Speaker, I missed votes during the weeks of July 20th and 27th and on August 22nd due to full-time military duties with South Carolina Air National Guard. Had I been present, I would have voted: NAY on Roll Call No. 139; NAY on Roll Call No. 140; NAY on Roll Call No. 141; NAY on R… »
- id 853169, 230 mots, arousal 0.606, contribution +0.0012 : « Mr. NEGUSE. Madam Speaker, today I rise because the country has lost a true American hero. A giant whose sacrifices and relentless pursuit of equality paved the road for so many of us who stand here now. One of the greatest honors of my life was serving with Congressman Lewis. Occasionally, I'd have… »

**Fait historique proposé** : Loi Delivering for America sur l'USPS (22 août 2020)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : Mois mince (100 discours) ; t 1,9.

## us_congress|A|2021-04 — − z = -4.12 (résidu de composition : z = -4.10), 386 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : april (11.2); workplace (9.5); pay (9.4); perlmutter (9.0); arvada (8.9); hard work (8.9); ridge (8.8); youth (8.6); mr perlmutter (8.5); wheat ridge (8.4); the arvada (8.4); youth award (8.3); beyer (8.2); wheat (8.2); award (8.0)

**Composition** : part <20 mots (mois) 0.140; part <20 mots (voisins) 0.192; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.007; part phrases « ? » (voisins) 0.010; mots par discours (mois) 123.855; mots par discours (voisins) 123.063

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.530) :

- id 1236564, 214 mots, arousal 0.448, contribution -0.0004 : « Mr. DURBIN. Mr. President, I have 5 requests for committees to meet during today's session of the Senate. They have the approval of the Majority and Minority leaders. Pursuant to rule XXVI, paragraph 5(a), of the Standing Rules of the Senate, the following committees are authorized to meet during to… »
- id 855594, 363 mots, arousal 0.483, contribution -0.0004 : « Mr. McHENRY. Furthermore, we see cannabis-legal States like California, Washington, and Colorado, as the subject of recent news reports that cartels have found that it is easier to grow and process marijuana in legal States like Colorado and ship it throughout the United States than it is to bring i… »
- id 855625, 325 mots, arousal 0.479, contribution -0.0003 : « Mr. BLUMENAUER. Madam Speaker, today I introduced the Rebuilding America's Airport Infrastructure Act of 2021. This legislation makes a long-overdue update to the Passenger Facility Charge (PFC) by increasing the maximum-allowable PFC by just $1.00/year, starting in 2023, for four years and then ind… »

**Fait historique proposé** : Hommages locaux  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|A|2021-10 — + z = 6.05 (résidu de composition : z = 7.11), 303 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : foster (8.9); wayne (7.9); baker (7.6); october (7.4); the debt (7.0); debt (6.8); wayne county (6.8); mothers (6.7); mr lujan (6.5); foster youth (6.5); domestic violence (6.5); lujan (6.4); irs (6.0); rich (6.0); nursing (5.9)

**Composition** : part <20 mots (mois) 0.155; part <20 mots (voisins) 0.168; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.012; part phrases « ? » (voisins) 0.010; mots par discours (mois) 132.175; mots par discours (voisins) 128.681

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.530) :

- id 1237392, 331 mots, arousal 0.619, contribution +0.0007 : « Mr. SMITH of Missouri. Mr. Speaker, I want to thank the gentlewoman from Minnesota for pointing out the truth. I am glad that I decided to wear my boots today because it is getting deep in the swamp up here today, listening to the garbage on the other side of the aisle. Let's put it this way: The De… »
- id 857632, 219 mots, arousal 0.653, contribution +0.0007 : « Mr. McGOVERN. Mr. Speaker, I yield myself such time as I may consume. Mr. Speaker, I appreciate the gentlewoman updating us on the bills that she has cosponsored and her opinions about the IRS, which have nothing to do with the underlying bill that we are debating here today. But it is stunning to m… »
- id 857594, 347 mots, arousal 0.598, contribution +0.0006 : « Mr. TONY GONZALES of Texas. Mr. Speaker, I rise today to highlight October as Domestic Violence Awareness Month. There is a lot going on in the world right now, and it is very easy to forget that we have millions of Americans who are living in a very abusive environment. Many people walk around with… »

**Fait historique proposé** : Plafond de la dette (oct. 2021)  
**Niveau d'appui** : supposé  
**Commentaire** : « the debt ».

## us_congress|A|2021-11 — + z = 4.58 (résidu de composition : z = 5.49), 425 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : build back (12.3); back better (12.3); the build (11.1); build (10.5); better act (9.2); veterans (8.0); land (7.6); november (7.6); god bless (7.4); bless (7.1); better (7.1); mcgovern madam (7.0); god (6.7); bible (6.4); tax (6.3)

**Composition** : part <20 mots (mois) 0.167; part <20 mots (voisins) 0.170; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.010; part phrases « ? » (voisins) 0.011; mots par discours (mois) 130.282; mots par discours (voisins) 128.235

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.530) :

- id 1237640, 333 mots, arousal 0.606, contribution +0.0005 : « Mr. CARTER of Georgia. Madam Speaker, I rise today in honor of National Bible Week and in celebration of my faith and of our Lord and Savior, Jesus Christ, the living God. Last week, we got to spend time with our families as we celebrated the Thanksgiving holiday, and I was able to use that time for… »
- id 858051, 320 mots, arousal 0.600, contribution +0.0004 : « Mrs. MILLER of Illinois. Madam Speaker, I thank my friend, Congressman Lamborn, for hosting this wonderful Special Order this evening. It is fitting that we commemorate the Bible's central role in moral, educated, and free societies and that we get to celebrate the freedom that we have in this count… »
- id 1237588, 183 mots, arousal 0.650, contribution +0.0004 : « Mr. PHILLIPS. Madam Speaker, I love freedom. I love George Washington. I keep this book on my desk, ``George Washington's Rules of Civility and Decent Behaviour.'' I encourage every colleague in this body--every one of us--to keep this on your desk and refer to it. I have heard everything talked abo… »

**Fait historique proposé** : Vote du Build Back Better Act à la Chambre (19 nov. 2021)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : 

## us_congress|A|2022-12 — − z = -3.71 (résidu de composition : z = -3.13), 487 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : post office (8.2); madam speaker (8.1); december (7.7); york madam (7.1); concur (6.9); omnibus (6.9); judge (6.8); madam (6.8); rep (6.7); national defense (6.6); th air (6.5); post (6.5); miami (6.4); reed (6.4); mobility wing (6.4)

**Composition** : part <20 mots (mois) 0.119; part <20 mots (voisins) 0.175; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.007; part phrases « ? » (voisins) 0.009; mots par discours (mois) 129.883; mots par discours (voisins) 136.446

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.529) :

- id 861760, 323 mots, arousal 0.472, contribution -0.0003 : « Mrs. CAROLYN B. MALONEY of New York. Madam Speaker, I yield myself such time as I may consume. Madam Speaker, I rise today in support of H.R. 9074 to designate the facility of the United States Postal Service located at 333 North Sunrise Way in Palm Springs, California, as the Chairman Richard Milan… »
- id 861980, 258 mots, arousal 0.467, contribution -0.0003 : « Mr. LATTA. Mr. Speaker, I yield myself such time as I may consume. Mr. Speaker, I rise in support of S. 3405, the Low Power Protection Act. The Low Power Protection Act protects the smallest low power television stations from being displaced by full power stations and fills important gaps in broadca… »
- id 861799, 304 mots, arousal 0.480, contribution -0.0002 : « Mr. DURBIN. Mr. President, today, the Senate will vote to confirm Judge Dana Douglas to the U.S. Court of Appeals for the Fifth Circuit. Born and raised in New Orleans, Judge Douglas' passion for the law and public service was inspired by her family's background in law enforcement. In particular, he… »

**Fait historique proposé** : Loi omnibus de fin de session  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|A|2023-05 — + z = 3.98 (résidu de composition : z = 4.49), 480 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : law enforcement (15.8); police (15.7); officers (15.6); enforcement (14.9); fentanyl (13.9); default (12.8); debt (12.1); law (11.4); fraud (11.0); republicans (11.0); enforcement officers (10.5); unemployment (9.2); mr speaker (8.8); week (8.6); drug (8.2)

**Composition** : part <20 mots (mois) 0.148; part <20 mots (voisins) 0.179; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.008; part phrases « ? » (voisins) 0.008; mots par discours (mois) 148.404; mots par discours (voisins) 134.282

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.527) :

- id 863392, 278 mots, arousal 0.629, contribution +0.0004 : « Mr. NORMAN. Mr. Speaker, it is an honor to speak to you today in honor of our police force. What better time to honor the brave men and women of law enforcement. They don't do it for the money. They do it because of service. What you are hearing from the other side is just not true. They are the par… »
- id 863488, 383 mots, arousal 0.597, contribution +0.0004 : « Mr. SCHWEIKERT. Mr. Speaker, my last board, and then I intend to yield to my friend. Look, this is the chart I was going to end with. Remember how we have been talking about what is happening when we start to have more deaths than births? Understand, that 18-year number, it doesn't just stop there. … »
- id 863489, 209 mots, arousal 0.631, contribution +0.0003 : « Ms. TOKUDA. Madam Speaker, I rise today to congratulate Iam Tongi, a proud son of Kahuku, on winning season 21 of ``American Idol.'' A fellow child of the Windward side, a ``keiki,'' ``child'' of Ko'olauloa, Iam is the first Hawaii-born and Pacific Islander contestant to ever win ``American Idol.'' … »

**Fait historique proposé** : Semaine de la police ; crise du plafond de la dette (mai 2023)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : 

## us_congress|V|1995-02 — − z = -4.76 (résidu de composition : z = -4.57), 2111 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : crime (16.2); item veto (15.4); line item (15.1); veto (14.9); item (14.2); the gentleman (13.8); police (13.5); gentleman (13.4); mr mccollum (13.3); mccollum (13.3); constitution (13.1); constitutional (12.3); balanced budget (12.1); the constitution (11.5); mr chairman (11.4)

**Composition** : part <20 mots (mois) 0.303; part <20 mots (voisins) 0.296; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.047; part phrases « ? » (voisins) 0.039; mots par discours (mois) 91.780; mots par discours (voisins) 91.412

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.500) :

- id 662688, 269 mots, valence 0.373, contribution -0.0002 : « Mr. YOUNG of Florida. Mr. Chairman, I rise today in support of H.R. 665, the Victim Restitution Act. This legislation represents title III of the Taking Back Our Streets Act, one of the 10 points of the Republican Contract With America, and begins our efforts here in the House to address our Nation'… »
- id 1153973, 283 mots, valence 0.387, contribution -0.0002 : « Mr. WATT of North Carolina. Mr. Chairman, I move to strike the requisite number of words. Mr. Chairman, I am not going to give the same speech I gave the last time, although it would be equally applicable in the context of this amendment. But we are making a mockery of the Constitution, and we just … »
- id 662737, 298 mots, valence 0.400, contribution -0.0002 : « Mr. BRYANT of Tennessee. Actually, it is excluding evidence from the trial. That is the remedy that the Court has foisted upon us. If it was deemed illegal evidence, then it is actually kept away from the jury. A classic example is the ongoing trial in California and the issue of the glove that the … »

**Fait historique proposé** : Lois du « Contract with America » (crime, veto ligne par ligne)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : t −11,9.

## us_congress|V|1995-11 — − z = -10.93 (résidu de composition : z = -10.76), 1887 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : budget (21.1); speaker (19.5); the president (17.6); mr speaker (17.5); balanced budget (17.3); balanced (16.8); continuing (15.9); continuing resolution (15.6); balance the (14.8); peace (14.1); november (13.0); balance (13.0); the budget (12.2); to balance (12.0); speaker yield (11.2)

**Composition** : part <20 mots (mois) 0.275; part <20 mots (voisins) 0.289; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.038; part phrases « ? » (voisins) 0.038; mots par discours (mois) 97.629; mots par discours (voisins) 92.835

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.500) :

- id 1159195, 404 mots, valence 0.423, contribution -0.0002 : « Mr. DOGGETT. Mr. Chairman, the hard truth is, sir, some can never conceive of a circumstance when an abortion is proper, even when it requires that the mother sacrifice her life. They call themselves pro- life? What about the life of mother which is at stake here? Because that is what is involved. I… »
- id 1159203, 291 mots, valence 0.398, contribution -0.0002 : « Mr. SOLOMON. Mr. Speaker, after 3 years President Clinton finally did something right in the war on drugs. Yesterday he signed into law legislation denying the Sentencing Commission's recommendation on crack cocaine. President Clinton reaffirmed that offenses involving crack cocaine deserve more sev… »
- id 675131, 298 mots, valence 0.404, contribution -0.0002 : « Mr. LAUTENBERG. Last, Mr. President, we hear about the concerns expressed by people on both sides about Bosnia and about whether or not we ought to have American service people in Bosnia as part of a peacekeeping operation. I think that question is yet to [[Page S 16575]] be resolved. I think it is … »

**Fait historique proposé** : Fermeture de l'administration (14–19 nov. 1995)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : z = −10,9, t = −27 : l'anomalie la plus nette du Congrès.

## us_congress|V|1995-12 — − z = -6.31 (résidu de composition : z = -6.07), 1463 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : speaker (21.4); mr speaker (21.2); budget (17.5); troops (17.0); balanced (15.5); the president (14.8); balanced budget (14.7); christmas (12.8); speaker yield (12.5); bosnia (12.0); december (11.5); resolution (11.2); conference report (10.8); on standards (10.6); our troops (10.6)

**Composition** : part <20 mots (mois) 0.243; part <20 mots (voisins) 0.289; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.034; part phrases « ? » (voisins) 0.037; mots par discours (mois) 102.846; mots par discours (voisins) 93.593

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.500) :

- id 677266, 385 mots, valence 0.363, contribution -0.0004 : « Mr. MILLER of California. Mr. Speaker, the reason we are here talking about a Republican proposal that they want to pretend is the President's budget is because what the Republicans do not want to talk about is their budget, because this may be the most unpopular budget in the history of this countr… »
- id 676892, 315 mots, valence 0.382, contribution -0.0002 : « Mr. MICA. Mr. Speaker, this measure asks us to ignore the policy. My colleagues, how can we ignore the policy? How can we ignore this ultimate policy failure of this administration and this President? How can we ignore the failed policy of Somalia that turned a humanitarian mission into a nation-bui… »
- id 677503, 393 mots, valence 0.415, contribution -0.0002 : « Mr. GIBBONS. Mr. Speaker, where is everybody? I look around the floor today, and this is about the paltriest guard I think I have ever seen in the place. I am not talking about the quality of the people here. There is nobody here. There are far more staff here than there are Members. This is a very … »

**Fait historique proposé** : Deuxième fermeture ; envoi de troupes en Bosnie  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : 

## us_congress|V|1996-10 — + z = 6.57 (résidu de composition : z = 6.74), 149 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : nursing (9.0); nurses (8.8); lott mr (8.0); mr lott (7.8); lott (7.8); baptist (7.7); the urban (7.5); coin (7.4); magazine (7.3); pell (7.2); parks bill (7.1); baptist church (7.1); coins (7.1); pulse (7.0); urban (7.0)

**Composition** : part <20 mots (mois) 0.201; part <20 mots (voisins) 0.265; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.018; part phrases « ? » (voisins) 0.030; mots par discours (mois) 115.201; mots par discours (voisins) 100.492

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.506) :

- id 1164280, 400 mots, valence 0.596, contribution +0.0021 : « Mr. THURMOND. Mr. President, I rise to pay tribute to Senator William S. Cohen, who is retiring at the end of the present year. When one thinks of New England, many images come to mind. Lighthouses on rocky points, lobster and clam bakes on beaches, and men and women of few words but great wisdom. O… »
- id 1164281, 288 mots, valence 0.626, contribution +0.0020 : « Mr. DAVIS. Mr. Speaker, it gives me great pleasure to rise today to pay tribute to the Second Baptist Church, of Fall Church, VA, and to their esteemed pastor, James E. Browne. The Second Baptist Church is celebrating its 122d anniversary and their 20th anniversary of guidance under Reverend Browne.… »
- id 686918, 324 mots, valence 0.602, contribution +0.0018 : « Mrs. BOXER. Mr. President, in the closing minutes of the 104th Congress, I just want to express my deep appreciation for all of those who worked so hard to pass the parks bill. As everyone knows, that omnibus parks bill contains the Presidio trust legislation which I sponsored in the Senate, and whi… »

**Fait historique proposé** : Fin de session : hommages  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 149 discours.

## us_congress|V|1997-01 — + z = 3.73 (résidu de composition : z = 2.54), 198 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : january (14.9); th congress (10.4); introduce (10.0); cocaine (9.4); january the (9.1); retirees (8.6); lott (8.6); mr lott (8.5); edward (8.3); session (8.3); the college (8.2); tempore (8.2); pro tempore (8.2); the th (8.0); legislation (7.8)

**Composition** : part <20 mots (mois) 0.212; part <20 mots (voisins) 0.280; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.024; part phrases « ? » (voisins) 0.030; mots par discours (mois) 129.833; mots par discours (voisins) 97.200

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.508) :

- id 1164372, 270 mots, valence 0.667, contribution +0.0017 : « Ms. MIKULSKI. Mr. President, each year an elite group of young women rise above the ranks of their peers and confront the challenge of attaining the Girl Scouts of the United States of America's highest rank in scouting, the Girl Scout Gold Award. It is with great pleasure that I recognize and appla… »
- id 687031, 258 mots, valence 0.628, contribution +0.0012 : « Ms. ROS-LEHTINEN. Mr. Speaker, I would like to take this opportunity to express my congratulations to the Coral Gables Senior High School Rueda Kids for their fantastic dancing abilities and their desire to keep our Hispanic heritage alive through their performances in Cuban salsa music--Rueda Casin… »
- id 1164341, 312 mots, valence 0.598, contribution +0.0011 : « Mr. BERMAN. Mr. Speaker, I rise today to pay tribute to Sara and Simha Lainer, close friends of mine for more than 40 years and people passionately dedicated to the welfare of the Jewish community of Los Angeles. This year the couple are receiving the Lifetime Humanitarian Achievement Award from the… »

**Fait historique proposé** : Ouverture du 105e Congrès : dépôts de projets de loi  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|V|1997-11 — − z = -3.07 (résidu de composition : z = -2.84), 926 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : irs (16.7); the irs (16.3); speaker (14.8); mr speaker (13.8); fast (13.2); fast track (12.8); speaker yield (12.7); charter (12.7); trade (12.7); track (12.5); november (11.9); charter schools (10.4); mr riggs (9.6); riggs (9.3); mr martinez (8.6)

**Composition** : part <20 mots (mois) 0.239; part <20 mots (voisins) 0.283; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.023; part phrases « ? » (voisins) 0.032; mots par discours (mois) 99.625; mots par discours (voisins) 97.485

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.508) :

- id 695508, 299 mots, valence 0.408, contribution -0.0003 : « Mr. HEFNER. Mr. Speaker, to my dear friend from New York, Mr. Solomon, who was obviously not here in the era of Mr. Bauman from Maryland, when he used every delaying tactic that we can imagine to call for votes and this sort of thing. But this is a right for any Member in this House. And I have been… »
- id 695772, 300 mots, valence 0.422, contribution -0.0003 : « Mr. GORTON. Mr. President, despite the efforts in conference of Senator Gregg and his staff, the Conference report provides no funding for a Puget Sound crab license buyback. I deplore this omission, which reportedly resulted from the House conferees' resistance to providing Federal funding for buyo… »
- id 695401, 192 mots, valence 0.390, contribution -0.0002 : « Mr. SARBANES. It says: For years mainstream economists and economic journalists explained away public concern over the U.S. trade deficit by arguing the true cause of the deficit was the huge U.S. Federal budget deficit and, more recently, low U.S. savings. Exactly the argument the Senator from New … »

**Fait historique proposé** : Réforme de l'IRS, procédure accélérée pour le commerce (fast track)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : Sujet.

## us_congress|V|1998-01 — + z = 5.61 (résidu de composition : z = 5.18), 112 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : medicare (13.9); sonny (13.6); child care (12.1); the medicare (11.2); care (11.1); church (10.2); january (10.2); crs (9.7); pastor (9.3); the minimum (9.2); pastor of (9.1); minimum wage (8.8); bonnie (8.6); wage (8.5); coverage (8.3)

**Composition** : part <20 mots (mois) 0.214; part <20 mots (voisins) 0.278; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.016; part phrases « ? » (voisins) 0.031; mots par discours (mois) 114.696; mots par discours (voisins) 96.239

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.507) :

- id 696061, 213 mots, valence 0.673, contribution +0.0028 : « Mr. DOYLE. Mr. Speaker, I rise today to put a face and a name to the spirit that embodies one of the strengths of our country: community involvement. Community involvement that stems from a life of dedication and determination. It is a distinct privilege to extend my congratulations to Joe Piccone, … »
- id 1168216, 284 mots, valence 0.616, contribution +0.0024 : « Mr. DIXON. Mr. Speaker, I rise to call to the attention of the Congress the historic 90 year old Saint Paul Baptist Church of Los Angeles, California, whose great congregation will come together on Friday, February 13 to commemorate the one year anniversary of their esteemed Pastor, Dr. Joel Anthony… »
- id 696081, 233 mots, valence 0.618, contribution +0.0020 : « Mr. BOND. Mr. President, I rise today to recognize Steven Miller whose dedication to Missouri athletics has earned him a place in the Missouri State Track and Cross Country Coaches Hall of Fame. For more than 20 years Coach Miller has strived to make his Francis Howell High School team in St. Charle… »

**Fait historique proposé** : Janvier mince : hommages  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|V|1998-12 — − z = -11.93 (résidu de composition : z = -12.98), 210 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : impeachment (26.9); the president (24.6); constitution (17.0); mr speaker (16.4); truth (15.4); speaker (15.4); saddam (15.3); the constitution (15.3); articles (14.7); gulf (14.6); oath (14.5); of impeachment (14.3); iraq (14.3); evidence (14.0); hussein (13.9)

**Composition** : part <20 mots (mois) 0.248; part <20 mots (voisins) 0.256; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.013; part phrases « ? » (voisins) 0.027; mots par discours (mois) 116.100; mots par discours (voisins) 102.418

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.508) :

- id 1172155, 352 mots, valence 0.399, contribution -0.0016 : « Mr. ROHRABACHER. Mr. Speaker, I rise in strong support of the resolution and strong support of our troops who are in action in the Persian Gulf. Today, even amidst a political crisis at home, our military personnel are engaged in a major operation against the regime of Iraqi dictator Saddam Hussein.… »
- id 1172211, 378 mots, valence 0.416, contribution -0.0014 : « Mr. TAYLOR of North Carolina. Mr. Speaker, this is a sad day for our Nation, but, unfortunately, a necessary one. The President took an oath to uphold all the laws of the Nation. I recognize in that many respects the Nation has become a morass of regulations that have the effect of law, which someti… »
- id 1172221, 350 mots, valence 0.411, contribution -0.0014 : « Mr. CUMMINGS. Mr. Speaker, I think that we need to pause here for a moment. There is a songwriter who wrote a song that says, give me a higher love. Mr. Speaker, the Framers of the Constitution did not entrust this House with the power to impeach the President of the United States in order to establ… »

**Fait historique proposé** : Destitution de Bill Clinton (19 déc. 1998)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : z = −11,9.

## us_congress|V|2000-12 — + z = 6.09 (résidu de composition : z = 6.23), 241 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : dixon (12.8); henry (11.0); abraham (9.9); madison (9.7); gonzalez (9.6); senator abraham (8.7); december (8.1); julian (7.8); mr mccollum (7.7); his family (7.7); connie (7.6); miss (7.5); dominic (7.4); julian dixon (7.4); mccollum (7.3)

**Composition** : part <20 mots (mois) 0.191; part <20 mots (voisins) 0.249; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.016; part phrases « ? » (voisins) 0.026; mots par discours (mois) 122.979; mots par discours (voisins) 102.279

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.513) :

- id 723562, 335 mots, valence 0.670, contribution +0.0018 : « Mr. JOHNSON. Mr. President, it gives me great pleasure to honor Marilyn Herz, a sixth grade language arts teacher from Rapid City, who has recently been named South Dakota's Teacher of the Year for 2001. Marilyn currently teaches at West Middle School in Rapid City and has taught various grade level… »
- id 1179930, 271 mots, valence 0.625, contribution +0.0010 : « Ms. ROS-LEHTINEN. Mr. Speaker, I would like to honor an exceptional group of women in my community, the members of the Epsilon Chapter of the Delta Kappa Gamma Society. Established on May 11, 1929, in Austin, TX, the Delta Kappa Gamma Society is an international honorary society of over 150,000 key … »
- id 723472, 360 mots, valence 0.593, contribution +0.0010 : « Mr. HATCH. I thank the Senator for his very intelligent question. There is no question that this bill will make dramatic changes in bankruptcy laws to the benefit of children, parents, families, farmers--just name them--in large measure because of the work of the distinguished Senators, Mr. Grassley… »

**Fait historique proposé** : Adieux de fin de session  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|V|2001-09 — − z = -3.22 (résidu de composition : z = -4.42), 892 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : acts (16.8); terrorists (15.7); america (15.4); attack (15.4); nation (15.1); freedom (15.0); war (14.7); americans (14.5); attacks (14.4); victims (13.9); justice (13.8); yesterday (13.8); resolve (13.6); madam chairman (13.2); our nation (13.1)

**Composition** : part <20 mots (mois) 0.202; part <20 mots (voisins) 0.250; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.011; part phrases « ? » (voisins) 0.028; mots par discours (mois) 119.405; mots par discours (voisins) 106.248

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.515) :

- id 1182367, 272 mots, valence 0.346, contribution -0.0004 : « Mr. CRENSHAW. Mr. Speaker, I rise in support of this resolution. As I walked up the steps of the Capitol this morning alone, I was overcome by an eerie sense of silence, silence that said to me, it is finally hitting home what happened yesterday, because yesterday I was struck with disbelief as I wa… »
- id 729015, 318 mots, valence 0.396, contribution -0.0004 : « Mr. LARSON of Connecticut. Mr. Speaker, I rise today in strong support of H.J. Res. 61. Yesterday, September 11, 2001, a cowardly attack of horrific proportions was perpetrated against the United States. Words simply cannot explain the enormity and horror of what was witnessed yesterday. It was a da… »
- id 729016, 310 mots, valence 0.395, contribution -0.0003 : « Mr. WAXMAN. Mr. Speaker, I join my colleagues in shock, horror, and outrage over the indescribable tragedy that has engulfed our nation. Yesterday, extremists hijacked our own domestic airplanes and used them as missiles in a horrific terrorist attack against the symbols of American economic and mil… »

**Fait historique proposé** : Attentats du 11 septembre 2001  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : Valence en baisse, arousal en hausse.

## us_congress|V|2003-01 — − z = -6.03 (résidu de composition : z = -5.50), 652 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : mr stevens (15.2); stevens (14.8); flood (11.7); amendment no (11.5); stevens mr (11.4); th congress (11.2); catholic (10.9); benefits (10.9); senator (10.9); january (10.5); football (10.1); by senator (9.1); championship (8.9); unemployment benefits (8.7); mr gregg (8.5)

**Composition** : part <20 mots (mois) 0.278; part <20 mots (voisins) 0.252; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.044; part phrases « ? » (voisins) 0.031; mots par discours (mois) 97.934; mots par discours (voisins) 105.250

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.512) :

- id 739249, 379 mots, valence 0.408, contribution -0.0006 : « Mr. GREGG. This is a significant point. We have had a number of extraordinarily enlightening discussions on this floor involving the history of the Senate and the history of the Senate in the context, for example, of the Roman Senate. If you look at the history of this Senate and at the history of l… »
- id 739265, 210 mots, valence 0.354, contribution -0.0005 : « Mr. SMITH. Mr. President, I rise today to speak about the need for hate crimes legislation. In the last Congress Senator Kennedy and I introduced the Local Law Enforcement Act, a bill that would add new categories to current hate crimes law, sending a signal that violence of any kind is unacceptable… »
- id 739423, 180 mots, valence 0.357, contribution -0.0004 : « Mr. SMITH. Mr. President, I rise today to speak about the need for hate crimes legislation. In the last Congress Senator Kennedy and I introduced the Local Law Enforcement Act, a bill that would add new categories to current hate crimes law, sending a signal that violence of any kind is unacceptable… »

**Fait historique proposé** : Loi de finances au Sénat (amendements)  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|V|2004-01 — + z = 3.99 (résidu de composition : z = 4.73), 195 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : catholic (13.8); pension (10.9); bankruptcy (10.2); luther (9.5); the pension (9.1); user (8.9); kenneth (8.7); january (8.5); user fee (8.1); schools (8.0); polio (8.0); janet (7.8); anderson (7.7); hal (7.7); girl scouts (7.7)

**Composition** : part <20 mots (mois) 0.138; part <20 mots (voisins) 0.235; part phrases « ! » (mois) 0.002; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.018; part phrases « ? » (voisins) 0.030; mots par discours (mois) 127.323; mots par discours (voisins) 108.301

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.511) :

- id 1190876, 263 mots, valence 0.684, contribution +0.0018 : « Ms. GINNY BROWN-WAITE of Florida. Mr. Speaker, I rise today to honor Elsa F. Anderson, a resident of my fifth congressional district of Florida and a woman who has become something very few of us ever will. Elsa Anderson is a centenarian and at 102 she is a mother to 2, a grandmother to 2 grandchild… »
- id 748954, 218 mots, valence 0.711, contribution +0.0018 : « Ms. GINNY BROWN-WAITE of Florida. Mr. Speaker, I rise today to honor Hattie Hall, a resident of my Fifth Congressional District of Florida and a woman who has become something very few of us ever will. Mrs. Hall is a centenarian and at 101 she is a mother to 5 sons, a grandmother to 10 grandchildren… »
- id 1190877, 231 mots, valence 0.650, contribution +0.0013 : « Ms. GINNY BROWN-WAITE of Florida. Mr. Speaker, I rise today to honor William J. Anderson, a resident of my Fifth Congressional District of Florida and a man who has become something very few of us ever will. William Anderson is a centenarian and at 101 years old he is a father to one child, a grandf… »

**Fait historique proposé** : Janvier mince : hommages  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|V|2004-11 — + z = 7.75 (résidu de composition : z = 7.27), 380 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : scouts (12.3); the boy (11.7); boy scouts (11.3); boy (11.2); november (9.9); professor (9.5); scout (9.2); williams (8.5); scouts of (8.2); marine (7.9); lipinski (7.8); boston (7.6); cadet (7.4); american indian (7.2); eagle scout (7.1)

**Composition** : part <20 mots (mois) 0.158; part <20 mots (voisins) 0.227; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.014; part phrases « ? » (voisins) 0.024; mots par discours (mois) 135.734; mots par discours (voisins) 112.796

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.513) :

- id 755953, 344 mots, valence 0.642, contribution +0.0009 : « Mr. CARDOZA. Mr. Speaker, it is with the greatest pleasure that I rise today to honor Charles Foster and Marlene Anne Beiswanger on the occasion of their 50th Wedding Anniversary. Chuck and Marlene were married on October 16, 1954 and celebrated their Golden Anniversary on October 16, 2004. Charles … »
- id 755701, 350 mots, valence 0.615, contribution +0.0007 : « Mr. CAPUANO. Mr. Speaker, it is with great pleasure that I rise today to honor Howard Leibowitz as he completes his service with the City of Boston. Howard served as the director of the Office of Intergovernmental Relations for Mayor Thomas M. Menino since 1994, creating strong relationships with me… »
- id 755791, 333 mots, valence 0.619, contribution +0.0007 : « Mr. KENNEDY. Mr. President, it is a privilege to take this opportunity to commend two college professors in Massachusetts for the national recognition they have won today. Professor of English Howard Tinberg at Bristol Community College in Fall River was named an Outstanding Community College Profes… »

**Fait historique proposé** : Session de fin de mandat : hommages (scouts)  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|V|2005-12 — − z = -4.99 (résidu de composition : z = -4.97), 880 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : patriot act (13.2); conference (13.1); patriot (12.9); conference report (12.8); the patriot (12.3); korean (12.0); december (10.1); the conference (9.9); no yes (9.5); provisions (9.4); christmas (9.3); vote no (9.1); mr speaker (9.1); cord (8.8); defense appropriations (8.7)

**Composition** : part <20 mots (mois) 0.208; part <20 mots (voisins) 0.244; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.026; part phrases « ? » (voisins) 0.027; mots par discours (mois) 116.168; mots par discours (voisins) 108.967

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.511) :

- id 764296, 352 mots, valence 0.417, contribution -0.0003 : « Ms. ZOE LOFGREN of California. Mr. Chairman, I yield myself such time as I may consume. I will support this amendment, and I was very sad to hear about the tragic situation that the Members have spoken of where a family was so devastated. I would just like to note that when you look at the current I… »
- id 1197416, 396 mots, valence 0.432, contribution -0.0003 : « Ms. ZOE LOFGREN of California. Mr. Chairman, I yield myself such time as I may consume. I will note that the amendment does not really accomplish anything; although, I certainly really would not want to oppose enforcing the law. The gentleman mentioned some things that are deficient in the administr… »
- id 1197452, 331 mots, valence 0.420, contribution -0.0003 : « Mr. BERMAN. Mr. Chairman, I thank the gentleman for yielding to me an additional minute. To follow up, I support very strongly the Velazquez amendment, and I am glad that the chairman and the majority support it as well. It is very important. But as I look at the bill, I find an issue that will take… »

**Fait historique proposé** : Rapport de conférence sur le renouvellement du Patriot Act  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : 

## us_congress|V|2006-08 — − z = -4.42 (résidu de composition : z = -4.48), 132 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : stevens (15.4); mr stevens (15.1); counseling (12.1); stevens mr (11.5); mr president (11.3); defense appropriations (10.7); tax (10.6); xvi (10.4); rule xvi (10.4); death tax (9.9); credit (9.3); fencing (9.2); pension (9.0); information security (9.0); mr frist (8.9)

**Composition** : part <20 mots (mois) 0.235; part <20 mots (voisins) 0.229; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.026; part phrases « ? » (voisins) 0.024; mots par discours (mois) 100.273; mots par discours (voisins) 113.219

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.515) :

- id 1199787, 351 mots, valence 0.438, contribution -0.0020 : « Mr. KYL. Mr. President, I appreciate that. We had testimony before the Terrorism Subcommittee of the Judiciary Committee, which I chair and on which Senator Feinstein is the ranking member, about what the results of that fencing in San Diego have meant--on both sides of the border. The testimony was… »
- id 769789, 200 mots, valence 0.384, contribution -0.0020 : « Mr. SMITH. Mr. President, I rise today to speak about the need for hate crimes legislation. Each Congress, Senator Kennedy and I introduce hate crimes legislation that would add new categories to current hate crimes law, sending a signal that violence of any kind is unacceptable in our society. Like… »
- id 769842, 295 mots, valence 0.441, contribution -0.0016 : « Mr. STEVENS. Madam President, this amendment violates rule XVI in terms of the second portion of the amendment, part (b)(2), page 2. If it applied just to the reports delivered to the Appropriations Committee, it would not, in my opinion. I have already said I am going to raise rule XVI on any amend… »

**Fait historique proposé** : Août mince au Sénat : procédure  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|V|2006-11 — + z = 6.80 (résidu de composition : z = 6.69), 167 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : lugar (12.7); india (11.7); mr lugar (11.2); lugar mr (9.7); northeast (9.5); brooklyn (9.1); hutchison (8.9); midwest (8.9); laredo (8.8); jon (8.6); hutchison mr (8.6); the agriculture (8.3); mrs hutchison (8.2); res res (8.2); agriculture appropriations (8.1)

**Composition** : part <20 mots (mois) 0.144; part <20 mots (voisins) 0.226; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.016; part phrases « ? » (voisins) 0.024; mots par discours (mois) 125.886; mots par discours (voisins) 112.305

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.515) :

- id 771120, 316 mots, valence 0.625, contribution +0.0017 : « Mrs. JONES of Ohio. Mr. Speaker, I rise today in recognition of Professors Mark Lewine and Ormond Brathwaite, both of Cuyahoga Community College (Tri-C) located in my congressional district, who will be honored on Thursday, November 16, 2006 here in Washington, DC for their excellence in undergradua… »
- id 1200359, 340 mots, valence 0.603, contribution +0.0014 : « Mr. KUCINICH. Mr. Speaker, I rise today in honor of the Commission on Catholic Community Action's 25th Anniversary of the Peace and Justice Awards Dinner. Established in 1969, the Commission on Catholic Community Action continuously pursues their mission to protect and promote human dignity, with a … »
- id 771131, 367 mots, valence 0.594, contribution +0.0014 : « Mr. OWENS. Mr. Speaker, Whereas, I have worked with Coran James in various activities for more than 10 years in education, political and social projects. In addition to her role as a community activist, she is a dedicated mother of a daughter who graduated from Spelman College. As an educator she re… »

**Fait historique proposé** : Session de fin de mandat : hommages  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|V|2009-12 — − z = -5.30 (résidu de composition : z = -4.75), 427 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : senator (12.9); the senator (12.8); tax (12.3); december (10.9); taxes (9.9); senator from (9.6); rollcall (9.0); side (9.0); other side (9.0); rollcall no (8.7); drugs (8.1); maine (7.9); christmas (7.7); mr mccain (7.6); sanctions (7.3)

**Composition** : part <20 mots (mois) 0.225; part <20 mots (voisins) 0.211; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.039; part phrases « ? » (voisins) 0.025; mots par discours (mois) 105.611; mots par discours (voisins) 117.440

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.517) :

- id 796302, 199 mots, valence 0.378, contribution -0.0006 : « Mr. COHEN. Mr. Speaker, The New York Times and CBS released a poll recently that showed what the feelings are and the effects of unemployment on Americans. We've had 10 percent unemployment and many people that are long-term unemployed. The effects are devastating. People who are unemployed are more… »
- id 796468, 389 mots, valence 0.455, contribution -0.0005 : « Mr. BAUCUS. That is not what happened. I was in the room constantly. I talked to those Senators many times. That is not what happened. I will tell you what did happen. Your leadership pressured them, pressured them, pressured them not to work together. There was no European-style effort in that room… »
- id 796370, 225 mots, valence 0.411, contribution -0.0005 : « Mr. BARRETT of South Carolina. Madam Speaker, unfortunately, I missed the following recorded votes on the House floor on Tuesday, December 15, 2009 and on the morning of Wednesday, December 16, 2009. On Tuesday, December 15, 2009, had I been present I would have voted ``aye'' on rollcall vote No. 97… »

**Fait historique proposé** : Débat sur la réforme de la santé au Sénat (déc. 2009)  
**Niveau d'appui** : supposé  
**Commentaire** : « tax », « other side », « rollcall ».

## us_congress|V|2010-04 — + z = 4.51 (résidu de composition : z = 4.84), 706 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : puerto (14.0); april (13.1); rico (12.5); puerto rico (12.4); on april (10.8); height (10.7); arvada (10.6); youth (10.6); dr (10.1); wheat ridge (10.1); wheat (10.0); ambassadors (9.9); the arvada (9.9); ridge service (9.9); arvada wheat (9.9)

**Composition** : part <20 mots (mois) 0.184; part <20 mots (voisins) 0.195; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.020; part phrases « ? » (voisins) 0.024; mots par discours (mois) 127.613; mots par discours (voisins) 119.453

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.517) :

- id 1212269, 337 mots, valence 0.696, contribution +0.0007 : « Mr. KUCINICH. Madam Speaker, I rise today in honor and recognition of Dorothy Ann Mueller upon the joyous occasion of her 80th birthday on April 4th, 2010. Mrs. Mueller grew up in the Tremont neighborhood, in a lively household surrounded by three siblings and her parents, Ann and Joe Kmetz. Her fam… »
- id 1212156, 380 mots, valence 0.661, contribution +0.0006 : « Mr. DINGELL. Madam Speaker, I rise today in recognition of one of the most respected and honored musical groups in the nation, the University of Michigan Men's Glee Club. Alumni of this august group, which has received international acclaim for its outstanding singing over the years, will be hosting… »
- id 798441, 288 mots, valence 0.655, contribution +0.0004 : « Mr. ROYCE. Madam Speaker, I rise in recognition of Lady Betty Griffiths, a resident of Laguna Niguel, California, who recently passed away. Lady Betty was the daughter of a Dutch farmer who supplied essential agricultural products to Great Britain during the German blockade. She loved farm life, esp… »

**Fait historique proposé** : Loi sur Porto Rico ; hommages locaux  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|V|2010-11 — + z = 6.50 (résidu de composition : z = 6.15), 295 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : november (14.2); on november (11.5); farmers (10.2); jerry (9.9); medal (8.9); holocaust (8.7); justice (8.7); madam speaker (7.9); gear (7.8); college (7.5); harrison (7.4); howard (7.4); woolsey mr (7.1); nato (7.1); food safety (7.1)

**Composition** : part <20 mots (mois) 0.163; part <20 mots (voisins) 0.221; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.012; part phrases « ? » (voisins) 0.022; mots par discours (mois) 129.790; mots par discours (voisins) 119.201

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.516) :

- id 1213602, 333 mots, valence 0.654, contribution +0.0012 : « Mr. KOHL. Mr. President, today I recognize the 75th anniversary of the Marcus Corporation. Not only does this month mark a monumental anniversary, it also gives us a time to look back at the accomplishments of the Marcus family. Founded by Ben Marcus, the company opened a theater with just one scree… »
- id 1213650, 292 mots, valence 0.635, contribution +0.0009 : « Mr. DANIEL E. LUNGREN of California. Madam Speaker, I rise today to pay tribute to Calvin ``Cal'' Worthington, a great American entrepreneur who is turning 90 years old this week. When I think of Mr. Worthington, the first thing which comes to mind is that he is a true ``Renaissance Man.'' He proudl… »
- id 1213616, 347 mots, valence 0.614, contribution +0.0009 : « Mr. PETERS. Madam Speaker, I rise to recognize the Birmingham Optimist Club on the occasion of its 50th Anniversary of service to the community. As a Member of Congress, it is both my honor and privilege to recognize this outstanding community organization on achieving this most impressive milestone… »

**Fait historique proposé** : Session de fin de mandat : hommages  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|V|2011-08 — + z = 7.73 (résidu de composition : z = 7.65), 112 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : border (10.2); august (10.1); aurora (9.9); of wyoming (9.5); whereas (9.2); drum (8.7); and whereas (8.6); species (8.5); the blue (8.5); wyoming (8.5); blue (8.4); wilkes (8.1); dreier (7.9); river (7.8); ukrainian (7.8)

**Composition** : part <20 mots (mois) 0.116; part <20 mots (voisins) 0.243; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.007; part phrases « ? » (voisins) 0.022; mots par discours (mois) 138.009; mots par discours (voisins) 116.235

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.512) :

- id 1216089, 312 mots, valence 0.639, contribution +0.0026 : « Mr. LATHAM. Mr. Speaker, I rise today to recognize Iowa's Class A Baseball State Champions and current holder of the national-record winning streak, the Martensdale-St. Mary's Blue Devils. Ladies and gentlemen of the House, what this team has accomplished is nothing short of amazing. Last week, the … »
- id 1216073, 245 mots, valence 0.631, contribution +0.0019 : « Mr. ANDREWS. Mr. Speaker, I rise today to honor and congratulate the Puerto Rican community of Camden on the occasion of the Parada San Juan Bautista. The parade celebrates St. John the Baptist, the patron saint of Puerto Rico and the namesake of its capital, San Juan. This year's festivities occurr… »
- id 807692, 340 mots, valence 0.595, contribution +0.0018 : « Mr. CARDOZA. Mr. Speaker, it is with the greatest respect and admiration that I rise today to honor Faustino Adame, Jr. who is a dedicated community member and a proud veteran of the United States Marine Corps. Born January 27, 1947 in French Camp, California to Faustino Adame and Lupe Gutierrez, Ti… »

**Fait historique proposé** : Août mince : résolutions d'hommage  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 112 discours.

## us_congress|V|2012-01 — + z = 4.64 (résidu de composition : z = 4.70), 237 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : january (10.5); azerbaijan (8.9); giffords (8.9); collins (8.8); soviet (8.6); gabby (8.4); fibrosis (8.0); griffith (7.8); alpha (7.8); mayor (7.6); pulmonary (7.5); ron (7.3); the hearing (7.3); fire (7.2); medal the (7.2)

**Composition** : part <20 mots (mois) 0.169; part <20 mots (voisins) 0.231; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.019; part phrases « ? » (voisins) 0.021; mots par discours (mois) 140.004; mots par discours (voisins) 116.177

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.514) :

- id 810074, 373 mots, valence 0.618, contribution +0.0012 : « Mr. VISCLOSKY. Mr. Speaker, it is with great pleasure that I congratulate Mr. Ronald Szafarczyk on his retirement from his position of Clerk-Treasurer for the town of Griffith, Indiana. Ron has dedicated his life to public service and the interests of the residents of Griffith. For his lifetime of s… »
- id 810043, 327 mots, valence 0.631, contribution +0.0012 : « Ms. JACKSON LEE of Texas. Mr. Speaker, you would wonder how do you claim victory out of a season that if you are a professional football player does not end in the Super Bowl. I rise today to congratulate and thank my hometown team of the Houston Texans, a very young franchise that came together and… »
- id 810035, 200 mots, valence 0.653, contribution +0.0008 : « Mr. LATHAM. Mr. Speaker, I rise today to recognize and congratulate Wyatt Carpenter for achieving the rank of Eagle Scout. The Eagle Scout rank is the highest advancement rank in scouting. Only about five percent of Boy Scouts earn the Eagle Scout Award. The award is a performance based achievement … »

**Fait historique proposé** : Démission de Gabrielle Giffords (25 janv. 2012) : hommages  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « giffords », « gabby ».

## us_congress|V|2012-03 — + z = 3.57 (résidu de composition : z = 3.88), 747 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : medicare (17.4); march (16.0); on march (12.0); budget (11.6); payne (10.8); seniors (10.3); donald (9.6); care (9.0); mikulski (8.9); republican budget (8.5); health care (8.4); the medicare (8.1); march at (8.1); scouts (7.8); this budget (7.6)

**Composition** : part <20 mots (mois) 0.216; part <20 mots (voisins) 0.221; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.017; part phrases « ? » (voisins) 0.021; mots par discours (mois) 120.272; mots par discours (voisins) 118.831

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.515) :

- id 811265, 328 mots, valence 0.651, contribution +0.0005 : « Mr. GEORGE MILLER of California. Mr. Speaker, it is with great pleasure that I rise today to recognize and congratulate the men and women of the Richmond Police Activities League as they celebrate 30 years of public service. The Richmond Police Activities League was first established in 1982 to offe… »
- id 1217445, 272 mots, valence 0.643, contribution +0.0004 : « Mr. SESSIONS. Mr. Speaker, I rise today to honor my good friend Ebby Halliday Acres as she celebrates her one hundred and first birthday tomorrow. Ebby is a remarkable woman who has made a lifelong impact on the Dallas Community through her leadership and philanthropic endeavors. Ebby Halliday Realt… »
- id 810922, 368 mots, valence 0.599, contribution +0.0003 : « Mr. CHAMBLISS. Madam President, I rise for a very special honor to be given to the Girl Scouts of the United States of America on their 100th anniversary. One hundred years ago in Savannah, GA, Juliette Gordon Low brought together a group of 18 girls from very different backgrounds to give them oppo… »

**Fait historique proposé** : Budget, Medicare ; hommages à Donald Payne  
**Niveau d'appui** : supposé  
**Commentaire** : 

## us_congress|V|2013-10 — − z = -5.27 (résidu de composition : z = -5.44), 902 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : government (25.0); shutdown (21.2); the government (16.3); government shutdown (13.6); october (13.1); open (11.2); speaker (10.9); sugar (10.5); taiwan (10.0); clean (9.9); cr (9.9); mr speaker (9.5); on october (9.3); shut (9.2); end this (9.2)

**Composition** : part <20 mots (mois) 0.204; part <20 mots (voisins) 0.211; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.028; part phrases « ? » (voisins) 0.021; mots par discours (mois) 123.040; mots par discours (voisins) 123.120

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.517) :

- id 819970, 281 mots, valence 0.405, contribution -0.0003 : « Mr. GRIFFITH of Virginia. Madam Speaker, I did not plan to take the floor today, but I was receiving a call this afternoon from Felecia Shelor, who runs the Poor Farmers Market in Meadows of Dan. She was calling both on her behalf and on behalf of her friends who run Mabry Mill, an establishment jus… »
- id 819882, 311 mots, valence 0.418, contribution -0.0003 : « Ms. DeLAURO. Mr. Speaker, I yield myself such time as I may consume. First of all, I would just say very, very quickly to my colleague from Georgia, the affordable care bill is launched. It is the law of the land. It's going forward. I'm sorry to tell my friends on the other side of the aisle: Get o… »
- id 820314, 276 mots, valence 0.409, contribution -0.0003 : « Mrs. BUSTOS. Mr. Speaker, I rise today to again speak about the human consequences of this reckless and irrational government shutdown. We have now reached day 15 of this foolishness. Each day, I spend time speaking with people from my congressional district who are suffering through this through no… »

**Fait historique proposé** : Fermeture de l'administration (oct. 2013)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « shutdown ».

## us_congress|V|2013-11 — − z = -4.65 (résidu de composition : z = -5.15), 433 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : plan (14.2); november (14.1); plans (11.8); lands (11.0); coverage (10.2); on november (10.0); care (9.7); gas (9.6); canceled (9.5); federal lands (9.1); promise (9.0); energy (8.9); keep (8.5); health (8.0); month (7.8)

**Composition** : part <20 mots (mois) 0.194; part <20 mots (voisins) 0.218; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.023; part phrases « ? » (voisins) 0.021; mots par discours (mois) 126.836; mots par discours (voisins) 121.326

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.516) :

- id 1221692, 380 mots, valence 0.419, contribution -0.0007 : « Mr. GRAHAM. Exactly right. Every military lawyer who has looked at this is very worried about what we are about to do in terms of practical military justice. Imagine being 18 years of age. You have too much to drink and you write a bad check. Part of being a commander and a first sergeant is the pat… »
- id 1221693, 221 mots, valence 0.377, contribution -0.0006 : « Mr. McGOVERN. Mr. Speaker, I yield myself such time as I may consume. Mr. Speaker, I want to associate myself with the remarks of our distinguished whip. It is frustrating to serve in the people's House and watch as this leadership purposely tries to avoid doing the people's business. It is frustrat… »
- id 820787, 220 mots, valence 0.396, contribution -0.0005 : « Mrs. BUSTOS. Mr. Speaker, I rise today to talk about the devastating tornado that hit my region of Illinois this past Sunday. The tornado, which has been classified as an EF-4, hit speeds of up to 190 miles per hour. The city of Pekin in my district was especially hard hit. More than 200 structures … »

**Fait historique proposé** : Annulations de contrats d'assurance au lancement de l'ACA  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « canceled », « plans ».

## us_congress|V|2014-08 — − z = -4.75 (résidu de composition : z = -4.49), 101 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : border (14.7); humanitarian (11.3); job corps (11.0); humanitarian crisis (11.0); the border (10.9); immigration (9.6); comprehensive immigration (9.6); crisis (9.5); reform bill (9.5); taylor (9.5); the humanitarian (9.4); immigration reform (9.3); corps (8.8); address the (8.4); iron (8.4)

**Composition** : part <20 mots (mois) 0.208; part <20 mots (voisins) 0.213; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.011; part phrases « ? » (voisins) 0.014; mots par discours (mois) 99.653; mots par discours (voisins) 118.561

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.520) :

- id 825043, 228 mots, valence 0.349, contribution -0.0039 : « Mrs. LOWEY. Mr. Speaker, I rise in strong support of this emergency supplemental furthering our commitment and support to our steadfast ally through critically-needed funding for the Iron Dome missile defense system. Israel is currently embroiled in a devastating war on terrorism. For weeks, Hamas, … »
- id 825072, 354 mots, valence 0.443, contribution -0.0027 : « Ms. ROYBAL-ALLARD. Mr. Speaker, as a nation, Americans have always valued children and families. If we pass this inadequate, irresponsible bill tonight, we will be breaking from that tradition and turning our backs on America's enduring commitment to fairness and justice. Two weeks ago, I visited th… »
- id 825045, 261 mots, valence 0.453, contribution -0.0017 : « Mr. FRELINGHUYSEN. Mr. Speaker, because I stand with Israel I rise in strong support of this bill to provide $225 million to the State of Israel to support the Iron Dome system. These funds are in addition to what the House has already approved in the FY 2015 Defense Appropriations Bill. For the pas… »

**Fait historique proposé** : Crise humanitaire à la frontière (mineurs non accompagnés)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : Mois mince ; t −1,5.

## us_congress|V|2014-12 — + z = 4.11 (résidu de composition : z = 4.14), 554 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : december (8.8); congressman (8.5); concur (8.5); to concur (8.1); coburn (7.8); motion to (7.4); on december (7.4); housing (7.3); the motion (7.2); motion (7.1); cotton (7.1); hall (7.0); lakes (6.9); ralph (6.8); mr reid (6.6)

**Composition** : part <20 mots (mois) 0.171; part <20 mots (voisins) 0.213; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.007; part phrases « ? » (voisins) 0.015; mots par discours (mois) 114.484; mots par discours (voisins) 117.327

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.520) :

- id 825928, 232 mots, valence 0.678, contribution +0.0006 : « Mr. PAULSEN. Mr. Speaker, I rise today to congratulate the Wayzata High School Boys Cross Country team on winning the Minnesota Cross Country 2A Championship Meet, held at St. Olaf College in Northfield. The Trojans--led by Coach Bill Miles--dominated the field and finished with the lowest score in … »
- id 826031, 245 mots, valence 0.661, contribution +0.0005 : « Mr. PAULSEN. Mr. Speaker, I rise today to congratulate the members of the Orono High School girls' soccer team on winning the 2014 Minnesota State Soccer Championship recently. After playing to a nil-nil draw through regulation and extra time in the finals, Orono displayed teamwork, grit, and nerves… »
- id 1223946, 367 mots, valence 0.611, contribution +0.0005 : « Mr. UDALL of New Mexico. Mr. President, in New Mexico we are very proud to be the home of Los Alamos National Laboratory. LANL employs some of the finest scientists and researchers in the world. Each day, these brilliant public servants go to work and make vital contributions to our national securit… »

**Fait historique proposé** : Procédure de fin de session ; adieux (Coburn)  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|V|2015-03 — + z = 3.35 (résidu de composition : z = 3.99), 598 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : budget (25.1); march (12.0); forty (11.9); the budget (11.9); award (10.7); arvada (10.6); wheat ridge (10.4); wheat (10.4); for youth (10.0); ridge (9.9); ambassadors for (9.9); ambassadors (9.8); ridge service (9.8); youth award (9.8); service ambassadors (9.8)

**Composition** : part <20 mots (mois) 0.172; part <20 mots (voisins) 0.203; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.016; part phrases « ? » (voisins) 0.013; mots par discours (mois) 128.007; mots par discours (voisins) 118.508

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.522) :

- id 1224587, 316 mots, valence 0.666, contribution +0.0006 : « Mr. YOUNG of Iowa. Mr. Speaker, I rise today to congratulate and recognize Justine Peebles for being named a 2015 Forty Under 40 honoree by the award-winning central Iowa publication, Business Record. Since 2000, Business Record has undertaken an exhaustive annual review to identify a standout group… »
- id 1224497, 307 mots, valence 0.669, contribution +0.0006 : « Mr. HULTGREN. Mr. Speaker, I would like to congratulate and honor a young student from Illinois' 14th Congressional District who has achieved national recognition for exemplary volunteer service to the community. Madeline Hoskins-Cumbey of Oswego has been named one of the top honorees in Illinois by… »
- id 827432, 311 mots, valence 0.664, contribution +0.0006 : « Mr. REID. Mr. President, I rise to honor the 60th anniversary of Bishop Gorman High School in Las Vegas, NV. In 1954, Bishop Gorman High School opened as the first Catholic high school in Southern Nevada. I congratulate the institution on 60 years of leading our country in first-rate education while… »

**Fait historique proposé** : Hommages locaux ; budget  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|V|2015-11 — − z = -4.78 (résidu de composition : z = -5.13), 562 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : madam chair (11.2); transportation (11.1); november (10.9); amendment (9.3); shuster (9.3); defazio (9.2); paris (9.0); highway (8.3); mr shuster (8.2); in paris (7.9); projects (7.9); mr defazio (7.8); auto (7.6); refugees (7.5); payne (7.5)

**Composition** : part <20 mots (mois) 0.242; part <20 mots (voisins) 0.189; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.011; part phrases « ? » (voisins) 0.013; mots par discours (mois) 116.351; mots par discours (voisins) 124.956

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.525) :

- id 1226285, 342 mots, valence 0.409, contribution -0.0006 : « Mr. PITTS. Mr. Speaker, I yield myself such time as I may consume. Mr. Speaker, the bill before us today begins to combat the rise of prenatal opioid abuse and neonatal abstinence syndrome. Over the past several years, opioid addiction has risen dramatically in the United States, reaching epidemic p… »
- id 831613, 217 mots, valence 0.372, contribution -0.0005 : « Ms. HAHN. Mr. Speaker, I rise today to remember Nohemi Gonzalez, a 23-year-old Cal State Long Beach student whose life was cut short Friday night in the terrorist attacks in Paris. Nohemi was a shining star of the Cal State Long Beach design department. She was in Paris for the semester, studying at… »
- id 831512, 317 mots, valence 0.423, contribution -0.0005 : « Mr. REID. Madam President, the Fifth Circuit Court's decision yesterday was a political move that ignores past precedents on Executive action on immigration. The Republicans have spoken out against the President's action on what he has done on immigration. Why did he do it? Because he was trapped. H… »

**Fait historique proposé** : Amendements à la loi sur les routes ; attentats de Paris (13 nov. 2015)  
**Niveau d'appui** : genre / procédure  
**Commentaire** : « paris » présent, mais le mois est surtout procédural.

## us_congress|V|2016-04 — + z = 3.99 (résidu de composition : z = 4.00), 601 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : irs (15.7); april (13.9); the irs (13.9); forty (10.1); on april (9.9); award (9.9); business (9.5); employees (8.7); guam (8.4); business record (8.4); and applaud (8.3); applaud (8.2); arvada (7.7); retirement (7.6); adams county (7.5)

**Composition** : part <20 mots (mois) 0.128; part <20 mots (voisins) 0.188; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.008; part phrases « ? » (voisins) 0.014; mots par discours (mois) 149.616; mots par discours (voisins) 124.608

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.522) :

- id 1227028, 305 mots, valence 0.667, contribution +0.0005 : « Mr. YOUNG of Iowa. Mr. Speaker, I rise today to recognize and congratulate Josh Ehlen for being named a 2016 Forty Under 40 honoree by the award-winning central Iowa publication, Business Record. Since 2000, Business Record has undertaken an exhaustive annual review to identify a standout group of y… »
- id 833454, 314 mots, valence 0.655, contribution +0.0005 : « Mr. YOUNG of Iowa. Mr. Speaker, I rise today to recognize and congratulate Nathan D. Ritz for being named a 2016 Forty Under 40 honoree by the award-winning central Iowa publication, Business Record. Since 2000, Business Record has undertaken an exhaustive annual review to identify a standout group … »
- id 1227131, 336 mots, valence 0.645, contribution +0.0005 : « Mr. COTTON. Mr. President, this week I encourage Arkansans and all Americans to take a moment and enjoy your local national parks as we celebrate National Park Week 2016. This year National Park Week is particularly important because it also happens to be the 100th anniversary of the National Park S… »

**Fait historique proposé** : Hommages locaux  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|V|2016-11 — + z = 7.11 (résidu de composition : z = 7.17), 274 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : county (8.4); minnesota (8.4); campus (8.4); ribbon (8.3); november (8.3); elementary school (8.2); school (7.6); russell (7.5); blue (7.5); students (7.4); blue ribbon (7.3); schools (7.3); the minnesota (7.3); pitts (7.2); trafficking (7.1)

**Composition** : part <20 mots (mois) 0.106; part <20 mots (voisins) 0.180; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.003; part phrases « ? » (voisins) 0.014; mots par discours (mois) 145.489; mots par discours (voisins) 128.373

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.522) :

- id 1228306, 356 mots, valence 0.698, contribution +0.0016 : « Mrs. BROOKS of Indiana. Mr. Speaker, I rise today to congratulate an outstanding school in my district that is being honored as a 2016 National Blue Ribbon School. It is a pleasure to congratulate Union Elementary School in Zionsville, Indiana in celebration of this special occasion. The National Bl… »
- id 836447, 333 mots, valence 0.634, contribution +0.0009 : « Mr. MILLER of Florida. Mr. Speaker, it is with great pleasure that I rise to recognize Addison Russell for his incredible athletic talent and honor him for Addison Russell Day at Pace High School. His natural ability to lead by example both on and off the field has distinguished him among his peers … »
- id 836378, 322 mots, valence 0.625, contribution +0.0008 : « Mr. HELLER. Mr. President, today I wish to recognize Dr. Matti Vazeen, an incredible ophthalmologist, for the unwavering care and support he provides to all of his patients in northern Nevada. Dr. Vazeen stands as a true example of someone who has spent many years dedicated to the Silver State. Befo… »

**Fait historique proposé** : Session de fin de mandat : hommages  
**Niveau d'appui** : genre / procédure  
**Commentaire** : L'élection de 2016 n'apparaît pas dans les mots.

## us_congress|V|2016-12 — + z = 4.88 (résidu de composition : z = 4.91), 364 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : christmas (8.7); december (8.7); ann (8.4); coats (8.3); banks (8.2); senator (8.2); valor (8.0); boxer (7.5); portman mr (7.2); mr portman (7.1); honda (7.0); portman (7.0); of utah (6.9); boozman mr (6.9); ann arbor (6.9)

**Composition** : part <20 mots (mois) 0.173; part <20 mots (voisins) 0.166; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.012; part phrases « ? » (voisins) 0.013; mots par discours (mois) 132.069; mots par discours (voisins) 130.795

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.524) :

- id 836629, 276 mots, valence 0.665, contribution +0.0008 : « Mr. DAVIDSON. Mr. Speaker, I rise to honor and pay tribute to Ohio State Representative Jim Buchy. Representative Jim Buchy will retire from the State House at the end of the year. In fact, this week will likely mark the last time on the floor for Jim Buchy as a representative, having served for mor… »
- id 1228497, 349 mots, valence 0.625, contribution +0.0007 : « Ms. WASSERMAN SCHULTZ. Mr. Speaker, I rise today to honor the career of ``Young'' Ron Brewer and congratulate him on his well deserved retirement. A veteran of the airwaves for more than 40 years, Brewer's 26-year partnership with Paul Castronovo made him one of South Florida's most popular radio pe… »
- id 1228493, 250 mots, valence 0.642, contribution +0.0006 : « Mr. LaMALFA. Mr. Speaker, this week, I had the opportunity to participate in the American Red Cross Holiday Mail for Heroes program, where we sent Christmas cards to servicemembers who are serving far from home this Christmas season. Though it is a seemingly simple gesture of honoring these patriots… »

**Fait historique proposé** : Adieux des sénateurs sortants (Boxer, Coats)  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|V|2017-03 — − z = -5.20 (résidu de composition : z = -5.49), 615 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : care (13.6); health care (12.1); health (11.7); medicaid (10.5); obamacare (10.1); trumpcare (9.9); privacy (9.8); coverage (9.7); care act (9.4); people (9.1); insurance (8.5); tom (8.4); march (8.4); plan (8.1); the va (8.0)

**Composition** : part <20 mots (mois) 0.167; part <20 mots (voisins) 0.166; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.016; part phrases « ? » (voisins) 0.010; mots par discours (mois) 130.415; mots par discours (voisins) 131.821

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.528) :

- id 837883, 283 mots, valence 0.399, contribution -0.0005 : « Mr. GENE GREEN of Texas. Mr. Speaker, on February 25 and 26, 1992, twenty-five years ago, the Armenian military forces occupied the town of Khojaly and destroyed hundreds of innocent lives. Those that weren't killed were wounded or taken hostage while their city was under siege. Khojaly was recogniz… »
- id 837991, 301 mots, valence 0.410, contribution -0.0004 : « Mr. BUCK. Mr. Speaker, I yield myself such time as I may consume. My friend from Florida talked about the specificity that he used in describing the conditions of these veterans, but that is not what the rule says. What the rule says, Mr. Speaker, is that if someone--if a veteran needs a fiduciary, … »
- id 837758, 304 mots, valence 0.412, contribution -0.0004 : « Mr. SHERMAN. Mr. Speaker, we have reached the 29th anniversary of a dark chapter in modern history. During the Nagorno-Karabakh War of 1988 to 1994, Armenian civilians were indiscriminately attacked in the city of Sumgait. Today, I condemn these pogroms and commemorate the victims. On the evening of… »

**Fait historique proposé** : American Health Care Act (« Trumpcare », mars 2017)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « trumpcare », « medicaid ».

## us_congress|V|2017-06 — + z = 4.18 (résidu de composition : z = 4.31), 632 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : june (13.7); financial (12.9); dodd (10.8); dodd frank (10.5); frank (10.5); choice act (10.0); the financial (9.9); education (8.5); on june (8.3); technical education (8.2); foster (8.1); ambassadors for (8.1); ridge service (8.1); arvada wheat (8.1); service ambassadors (8.1)

**Composition** : part <20 mots (mois) 0.133; part <20 mots (voisins) 0.171; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.008; part phrases « ? » (voisins) 0.012; mots par discours (mois) 140.679; mots par discours (voisins) 128.904

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.521) :

- id 839151, 321 mots, valence 0.679, contribution +0.0006 : « Ms. JACKSON LEE. Mr. Speaker, as we reflect on our colleagues and pray for their speedy recovery, let me stop for a moment to pay tribute to a very special time in certain parts of the United States now being celebrated, really, across the land. As I go home this weekend, we will be celebrating, com… »
- id 838946, 369 mots, valence 0.629, contribution +0.0004 : « Ms. BROWNLEY of California. Mr. Speaker, today I rise to congratulate the Boys and Girls Club of Camarillo on the occasion of their 50th anniversary as a remarkable afterschool institution servicing the youth and families of the City of Camarillo. Since 1967, the Boys and Girls Club of Camarillo has… »
- id 1229537, 366 mots, valence 0.612, contribution +0.0004 : « Mrs. COMSTOCK. Mr. Speaker, I rise to recognize the award-winning Mason and Partners (MAP) health care clinic and to congratulate George Mason University School of Nursing and its partners on the establishment of a permanent MAP Clinic in Manassas Park, Virginia. The clinic provides residents of med… »

**Fait historique proposé** : Financial CHOICE Act (abrogation de Dodd-Frank)  
**Niveau d'appui** : supposé  
**Commentaire** : 

## us_congress|V|2017-09 — − z = -4.36 (résidu de composition : z = -4.69), 706 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : mr chairman (24.0); amendment (23.5); chairman (22.5); this amendment (17.9); chairman yield (11.8); chair (11.7); mr chair (11.1); hurricane (10.2); amendment and (9.9); september (9.8); dreamers (9.5); the amendment (9.4); no nay (9.0); on roll (8.9); calvert (8.7)

**Composition** : part <20 mots (mois) 0.208; part <20 mots (voisins) 0.148; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.008; part phrases « ? » (voisins) 0.011; mots par discours (mois) 123.853; mots par discours (voisins) 132.838

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.524) :

- id 840493, 271 mots, valence 0.374, contribution -0.0005 : « Ms. LOFGREN. Madam Speaker, I yield myself such time as I may consume. Madam Speaker, I just want to make a couple of closing comments on this bill. I think it is a given that every Member of this body wants to do something about gangs. I have gangs in my district. I think I heard Mr. King speak so … »
- id 840448, 382 mots, valence 0.436, contribution -0.0004 : « Mr. KAINE. Mr. President, sexual assault is a major issue on our Nation's college campuses. Too many young people are sexually assaulted while in school. Alarmingly, the majority of these crimes will go unreported. The consequences of these crimes are often destructive to a student's mental, physica… »
- id 840232, 296 mots, valence 0.422, contribution -0.0003 : « Ms. HERRERA BEUTLER. Mr. Chair, I will make this brief. I think a lot of the points the gentleman from Oregon made are valid, and I don't reject them at all. I think we need to come up with solutions to pay for these things. We need to fix the congestion issue. We are one region, and we need to work… »

**Fait historique proposé** : Amendements aux lois de finances ; ouragans  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|V|2018-10 — + z = 9.18 (résidu de composition : z = 9.54), 112 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : girls (11.6); solano (11.3); october (10.9); community (10.6); scout (10.5); her community (10.4); sri (9.6); eagle (9.4); eagle scout (9.4); solano county (9.3); garamendi mr (9.0); cameron (9.0); syracuse (8.9); and girls (8.9); woman of (8.9)

**Composition** : part <20 mots (mois) 0.062; part <20 mots (voisins) 0.161; part phrases « ! » (mois) 0.001; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.004; part phrases « ? » (voisins) 0.009; mots par discours (mois) 160.875; mots par discours (voisins) 130.862

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.526) :

- id 845834, 353 mots, valence 0.672, contribution +0.0028 : « Mr. GOHMERT. Mr. Speaker, Texas is blessed to have had some absolutely extraordinary, inspirational people who have accomplished some manifestly phenomenal things. One of those extraordinary, inspirational individuals who has already inspired a nation is London Hibbs of Tyler, Texas who, as Miss Tex… »
- id 845926, 365 mots, valence 0.631, contribution +0.0021 : « Ms. MICHELLE LUJAN GRISHAM of New Mexico. Mr. Speaker, I rise today to honor Cameron Martinez, who tragically lost his life earlier this month. Cameron is remembered by all who knew him for his kindness, generosity, and enormous personality. He was a remarkable young man and a loving brother, son, a… »
- id 1232353, 228 mots, valence 0.662, contribution +0.0017 : « Ms. JAYAPAL. Mr. Speaker, today I rise to proudly congratulate the Seattle Storm, winners of the 2018 WNBA title. To the players and coaches, thank you for the hard work, determination, grit and talent that propelled you to the end and made us all so proud of Seattle. To friends and families of the … »

**Fait historique proposé** : Octobre mince : hommages (eagle scouts)  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 112 discours.

## us_congress|V|2018-11 — + z = 6.06 (résidu de composition : z = 6.28), 249 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : our state (12.4); messer (11.1); friendship (10.9); mr messer (10.5); messer mr (10.5); god has (10.1); indiana (9.6); planned for (9.6); has planned (9.6); on personal (9.5); personal note (9.5); success in (9.5); friendship and (9.4); that god (9.4); in congress (9.3)

**Composition** : part <20 mots (mois) 0.080; part <20 mots (voisins) 0.167; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.005; part phrases « ? » (voisins) 0.009; mots par discours (mois) 152.863; mots par discours (voisins) 129.593

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.525) :

- id 845952, 356 mots, valence 0.635, contribution +0.0010 : « Ms. COLLINS. Mr. President, today I wish to commemorate the 300th anniversary of the town of Falmouth, ME. As one of the oldest communities in Maine, Falmouth holds a very special place in our State's history and one that exemplifies the determination and resiliency of our people. While this landmar… »
- id 846015, 272 mots, valence 0.661, contribution +0.0010 : « Ms. TENNEY. Mr. Speaker, this past weekend our country reflected on the bravery and sacrifice of veterans who answered the call to defend our Nation. New York's 22nd District is home to more than 55,000 veterans, and it is a true honor to serve each and every one of them in Congress. Whether part of… »
- id 846130, 370 mots, valence 0.623, contribution +0.0009 : « Mr. HUDSON. Mr. Speaker, I rise today to recognize the City of Charlotte, North Carolina on the 250th anniversary of its founding. I am proud to hail from Charlotte, and I want to celebrate the Queen City on this momentous occasion. As a graduate of A.G. Middle School, Myers Park High School and UNC… »

**Fait historique proposé** : Session de fin de mandat : adieux  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|V|2019-12 — − z = -5.50 (résidu de composition : z = -5.91), 629 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : impeachment (17.4); drug (15.0); president (12.6); the president (11.1); december (10.5); drugs (10.4); constitution (10.1); costs (10.1); lower (9.9); power (9.6); articles (9.6); of impeachment (9.6); prices (9.5); ukraine (9.5); usmca (9.4)

**Composition** : part <20 mots (mois) 0.215; part <20 mots (voisins) 0.203; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.008; part phrases « ? » (voisins) 0.008; mots par discours (mois) 125.043; mots par discours (voisins) 124.412

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.522) :

- id 850902, 227 mots, valence 0.331, contribution -0.0006 : « Mr. HIGGINS of Louisiana. Mr. Speaker, I have descended into the belly of the beast. I have witnessed the terror within, and I rise committed to oppose the insidious forces which threaten our Republic. America is being severely injured by this betrayal, by this unjust and weaponized impeachment brou… »
- id 850712, 334 mots, valence 0.395, contribution -0.0005 : « Mrs. HAYES. Mr. Chairman, I rise in support of the Elijah E. Cummings Lower Drug Costs Now Act, a bill that would take power wielded and weaponized by massive drug companies and put it back in the hands of the American people. It is beyond unacceptable that families in my district and around the cou… »
- id 850829, 348 mots, valence 0.422, contribution -0.0004 : « Mr. SCHIFF. Madam Speaker, I yield myself such time as I may consume. Madam Speaker, I have heard several of my colleagues in a row now, and it is interesting to see how very few of them want to address any of the facts of the President's misconduct. Apparently, Madam Speaker, I have struck a nerve.… »

**Fait historique proposé** : Première destitution de Donald Trump (18 déc. 2019)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « impeachment ».

## us_congress|V|2021-01 — − z = -5.34 (résidu de composition : z = -5.76), 216 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : president (15.9); trump (13.1); donald (12.6); the president (12.5); donald trump (12.4); yield seconds (11.7); impeachment (11.7); general (11.3); mob (11.2); seconds to (11.2); vice president (10.6); seconds (10.5); vice (10.4); austin (9.8); capitol (9.7)

**Composition** : part <20 mots (mois) 0.370; part <20 mots (voisins) 0.188; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.017; part phrases « ? » (voisins) 0.009; mots par discours (mois) 101.120; mots par discours (voisins) 124.183

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.517) :

- id 854533, 289 mots, valence 0.398, contribution -0.0016 : « Mr. LOWENTHAL. Madam Speaker, I rise today in support of impeaching President Donald Trump for the second time. This is not an action I take lightly, but an action I am compelled to take in order to uphold my oath as a Member of Congress. President Trump is a threat to our nation and in full public … »
- id 1236132, 326 mots, valence 0.415, contribution -0.0015 : « Mr. McGOVERN. Mr. Speaker, some of us objected 4 years ago as a protest vote to raise concerns about what all of our intelligence agencies had stated clearly, which was that Russia had interfered in our election. What the gentleman fails to acknowledge is that we all acknowledged that Donald Trump w… »
- id 854538, 186 mots, valence 0.368, contribution -0.0013 : « Mrs. BOEBERT. Glory to God. Madam Speaker, I rise today to oppose this impeachment and denounce the recent violence on the Capitol, just as I opposed the previous impeachment and the violence we have all witnessed all summer long across our great country. Make no mistake here, the hypocrisy of the l… »

**Fait historique proposé** : Assaut du Capitole et seconde destitution  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : « mob », « impeachment », « trump ».

## us_congress|V|2021-03 — − z = -5.64 (résidu de composition : z = -5.93), 607 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : march (13.0); gun (11.7); elections (9.7); voter (9.5); rescue plan (8.8); second amendment (8.6); mr nadler (8.5); union (8.5); reopen (8.3); nadler (8.3); election (8.2); amendment (8.1); right (8.1); american rescue (8.0); rescue (8.0)

**Composition** : part <20 mots (mois) 0.231; part <20 mots (voisins) 0.179; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.014; part phrases « ? » (voisins) 0.009; mots par discours (mois) 113.044; mots par discours (voisins) 123.668

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.518) :

- id 855394, 331 mots, valence 0.389, contribution -0.0006 : « Ms. JACKSON LEE. Madam Speaker, I rise in sad remembrance of the 50th anniversary of the Bengali Hindu Genocide, and celebrate and honor the lives of the more than two million Bengali Hindu persons who were systematically killed by the Pakistani Army when it launched an offensive into East Pakistan,… »
- id 855363, 376 mots, valence 0.412, contribution -0.0006 : « Mr. SCALISE. Madam Speaker, I thank the gentleman from Ohio for yielding. Madam Speaker, I rise in strong opposition to this amnesty bill. And if you look at what is happening at our southern border right now, America is facing a serious crisis. Our southern border is being overrun, the facilities, … »
- id 855376, 169 mots, valence 0.294, contribution -0.0006 : « Mr. GREEN of Texas. Madam Speaker, when you are a son of the segregated south, when you have heard your mother called girl, and your father called boy, when you have had to go to the back door, when you have had the Klan burn a cross on your property, you know hate when you see it. You know what a h… »

**Fait historique proposé** : Lois sur le vote (HR1), les armes ; American Rescue Plan  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : Sujets.

## us_congress|V|2021-05 — − z = -4.07 (résidu de composition : z = -4.44), 440 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : israel (17.2); police (12.0); officers (11.4); firefighters (9.9); hate (9.1); suicide (8.9); volunteer (8.8); asian (8.8); law enforcement (8.4); colonel (8.2); attacks (8.0); enforcement (7.9); azerbaijan (7.7); capitol (7.1); hate crimes (7.0)

**Composition** : part <20 mots (mois) 0.175; part <20 mots (voisins) 0.187; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.011; part phrases « ? » (voisins) 0.010; mots par discours (mois) 129.232; mots par discours (voisins) 122.965

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.516) :

- id 855807, 330 mots, valence 0.362, contribution -0.0009 : « Mr. GROTHMAN. Mr. Speaker, I stand to honor our policemen and -women on National Police Week. Few things in this job are more illuminating than doing a ride-along with local law enforcement, and I strongly suggest to those people out there who think we have to change the laws to harm the police, con… »
- id 856044, 336 mots, valence 0.372, contribution -0.0009 : « Mr. BABIN. Mr. Speaker, I thank my good friend from Louisiana (Mr. Johnson). Mr. Speaker, I come to the floor today with one clear message for the American people: Bad policies have bad consequences. Not that many weeks ago, we had a thriving and stable economy. We were energy-independent. We were a… »
- id 856025, 336 mots, valence 0.381, contribution -0.0008 : « Mrs. GREENE of Georgia. Mr. Speaker, I rise in opposition to this bill and to the January 6 commission. I do so as a Member of Congress because I believe this institution's duty is to serve the people of this country and not itself. In this past year, we have witnessed violent riots in American citi… »

**Fait historique proposé** : Conflit Israël–Gaza ; crimes de haine anti-asiatiques ; semaine de la police  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : 

## us_congress|V|2022-08 — + z = 3.55 (résidu de composition : z = 3.52), 179 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : reduction (13.3); tax (12.6); irs (12.4); inflation reduction (11.3); inflation (11.2); reduction act (11.1); emissions (10.9); the inflation (10.6); prescription (9.8); climate (9.8); the irs (9.6); costs (9.5); budget (8.9); weathers (8.9); taxes (8.3)

**Composition** : part <20 mots (mois) 0.201; part <20 mots (voisins) 0.167; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.016; part phrases « ? » (voisins) 0.010; mots par discours (mois) 131.475; mots par discours (voisins) 130.163

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.520) :

- id 861002, 368 mots, valence 0.624, contribution +0.0016 : « Mr. THOMPSON of Mississippi. Madam Speaker, I rise today to honor a remarkable individual, Barbara Lynn Thomas. Barbara Lynn Thomas was born Barbara Parks to the late Booker Parks and Emma Parks of Darling, MS. She is the eldest daughter born to this union. Barbara attended school in the Quitman Cou… »
- id 1238855, 202 mots, valence 0.647, contribution +0.0011 : « Mr. McCONNELL. Mr. President, today I wish to congratulate this year's winners of the Congressional Award. Established by Congress in 1979, the award recognizes the achievements of young Americans between the ages of 14 and 23 years old and celebrates their accomplishment in four program areas: volu… »
- id 1238903, 348 mots, valence 0.590, contribution +0.0010 : « Mr. FALLON. Madam Speaker, I rise today to honor Mrs. Mae Lois Tudman White of Mount Pleasant, Texas. Mrs. White has dedicated her life to service in her community, through both teaching as well as volunteering at her church, Maranatha Church of God in Christ. Mrs. White is a true woman of God, dist… »

**Fait historique proposé** : Inflation Reduction Act (août 2022)  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : 

## us_congress|V|2022-11 — + z = 4.21 (résidu de composition : z = 4.46), 190 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : corporal (11.9); veterans (9.7); va (9.5); horse (8.2); dick (8.2); takano mr (8.2); clothing (7.6); to designate (7.6); as amended (7.4); medal (7.4); designate (7.3); designate the (7.2); marriage (7.2); designation (7.2); amended (7.1)

**Composition** : part <20 mots (mois) 0.058; part <20 mots (voisins) 0.175; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.003; part phrases « ? » (voisins) 0.010; mots par discours (mois) 143.905; mots par discours (voisins) 133.166

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.517) :

- id 861427, 354 mots, valence 0.610, contribution +0.0012 : « Mr. GIMENEZ. Madam Speaker, I rise today to celebrate the groundbreaking of Concourse A at Key West International Airport (EYW). As the proud representative of Florida's 26th Congressional District, I fought hard to include crucial funding for Monroe County, including the nearly $40 million in feder… »
- id 1239116, 259 mots, valence 0.634, contribution +0.0011 : « Mr. NEAL. Madam Speaker, I would like to take this opportunity to extend my warmest congratulations to Springfield Museums and the Seymour Planetarium on celebrating the Planetarium's 85th anniversary. This milestone achievement deserves the highest praise for the hard work and dedication of the org… »
- id 861531, 240 mots, valence 0.637, contribution +0.0011 : « Mr. BURCHETT. Madam Speaker, I rise to honor Oak Ridge National Laboratory Director Thomas Zacharia, who announced his intent to retire after 35 years at our nation's largest science and energy laboratory. Dr. Zacharia joined ORNL in 1987 as a postdoctoral researcher, then accepted a staff position … »

**Fait historique proposé** : Désignations (bureaux de poste, anciens combattants)  
**Niveau d'appui** : genre / procédure  
**Commentaire** : 

## us_congress|V|2023-05 — − z = -4.31 (résidu de composition : z = -4.85), 480 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : law enforcement (15.8); police (15.7); officers (15.6); enforcement (14.9); fentanyl (13.9); default (12.8); debt (12.1); law (11.4); fraud (11.0); republicans (11.0); enforcement officers (10.5); unemployment (9.2); mr speaker (8.8); week (8.6); drug (8.2)

**Composition** : part <20 mots (mois) 0.148; part <20 mots (voisins) 0.179; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.008; part phrases « ? » (voisins) 0.008; mots par discours (mois) 148.404; mots par discours (voisins) 134.282

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.516) :

- id 1239920, 367 mots, valence 0.397, contribution -0.0006 : « Mrs. BOEBERT. Mr. Chair, I yield myself such time as I may consume. Mr. Chair, I rise in favor of my amendment, which will require the Department of Homeland Security to create an annual report on the number of illegal aliens who have been deported for assaulting a law enforcement officer. This repo… »
- id 1239889, 281 mots, valence 0.366, contribution -0.0006 : « Ms. GARCIA of Texas. Mr. Speaker, I rise in opposition to H.R. 2, the Secure the Border Act of 2023, scheduled for a vote on the House floor later today. This legislation is harmful, dangerous, irresponsible, and just plain wrong. Instead of securing the border, this bill will separate families, put… »
- id 1239862, 302 mots, valence 0.411, contribution -0.0004 : « Ms. TLAIB. Madam Speaker, I rise today as the daughter of immigrants to urge my colleagues to please vote ``no'' on an even more dehumanizing bill. It dehumanizes our immigrant neighbors. H.R. 2, which is known better as the child deportation act, is fueled with hateful rhetoric that I think is very… »

**Fait historique proposé** : Semaine de la police ; crise du plafond de la dette  
**Niveau d'appui** : appuyé par les mots  
**Commentaire** : 

## us_congress|V|2023-11 — − z = -6.77 (résidu de composition : z = -7.06), 688 discours

**Mots / bigrammes distinctifs** (log-odds, a priori de Dirichlet, contre ±6 mois) : mr chair (17.1); amendment (17.1); chair (16.7); this amendment (15.2); mr chairman (14.3); my time (11.3); balance of (11.3); the balance (11.2); balance (11.2); chairman (11.0); amendment and (9.6); funding (9.3); back the (8.8); yield back (8.8); ms delauro (8.5)

**Composition** : part <20 mots (mois) 0.192; part <20 mots (voisins) 0.171; part phrases « ! » (mois) 0.000; part phrases « ! » (voisins) 0.000; part phrases « ? » (mois) 0.010; part phrases « ? » (voisins) 0.008; mots par discours (mois) 130.940; mots par discours (voisins) 136.013

**3 discours qui contribuent le plus** (référence = moyenne pondérée des ±6 mois, 0.520) :

- id 865371, 353 mots, valence 0.419, contribution -0.0004 : « Mr. ROY. Mr. Chairman, the problem is that if you listen to our Secretary, we saw that in 2 months after he made those comments, California asked EV owners to stop charging amid a heat wave. Secretary Granholm literally pushed aside a pregnant woman and her family from the ability to charge at a cha… »
- id 865752, 294 mots, valence 0.406, contribution -0.0004 : « Mr. MEEKS. Mr. Chairman, I rise today to say to my Republican colleagues: Stop the xenophobic rhetoric about asylum seekers and draft some meaningful policy that addresses the migrant crisis in New York and across this country. Deception and extremism are what my colleagues across the aisle are spew… »
- id 865324, 243 mots, valence 0.392, contribution -0.0003 : « Mr. LaMALFA. Mr. Speaker, in only 3 years, President Biden's failed foreign policies have caused chaos around the globe. In the Middle East, Biden failed to enforce congressionally enacted sanctions while opening up new lines of cash for Iran to fund terror. Now, Israel is under attack from Iran-bac… »

**Fait historique proposé** : Amendements aux lois de finances  
**Niveau d'appui** : genre / procédure  
**Commentaire** : « mr chair », « amendment ».
