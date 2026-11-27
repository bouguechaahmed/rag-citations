# Grand modèle de langage

Source : https://fr.wikipedia.org/wiki/Grand_modèle_de_langage (licence CC BY-SA 4.0)

Un grand modèle de langage, grand modèle linguistique, grand modèle de langue, modèle de langage de grande taille ou encore modèle massif de langage (abrégé LLM de l'anglais large language model) est un modèle de langage possédant un nombre élevé de paramètres.
Ce type de modèle repose sur des réseaux de neurones profonds entraînés par apprentissage auto-supervisé à partir d'une grande quantité de textes. Les grands modèles de langage sont apparus vers 2017 et ont été utilisés pour la mise en œuvre d'agents conversationnels. Ils constituent également le socle technique des moteurs de recherche génératifs, qui synthétisent directement une réponse en langage naturel à partir de multiples sources plutôt que d'afficher une liste de liens.
Au lieu d'être entraînés pour une tâche spécifique comme l'analyse des sentiments, la reconnaissance d'entités nommées ou le raisonnement mathématique, ils peuvent accomplir un large éventail de tâches. Ils sont d'abord « pré-entraînés » à prédire une suite probable pour une entrée donnée. Cela leur permet d'acquérir une grande quantité de connaissances. La qualité du contenu généré semble augmenter régulièrement avec le nombre de paramètres, la taille et la qualité des données d'entraînement, ainsi que la quantité de calculs utilisée pour entraîner le modèle. Le réglage fin (fine-tuning) peut ensuite adapter ces modèles à des tâches particulières, notamment au dialogue. Les méthodes d'alignement visent notamment à améliorer l'utilité, l'exactitude et la sécurité des réponses.
Avant le succès des grands modèles de langage, l'attention des chercheurs en traitement automatique des langues était principalement focalisée sur l'apprentissage supervisé de modèles spécialisés pour des tâches spécifiques.


== Architecture ==
Un modèle de langage reçoit typiquement en entrée des données séquentielles de longueur variable. Pendant longtemps, l'architecture utilisée préférentiellement pour ce genre de données était celle dite de réseaux de neurones récurrents. Cette architecture présentait comme inconvénient majeur de mal se prêter à la parallélisation des calculs nécessaires à l'entrainement.
En 2017, Ashish Vaswani et ses coauteurs présentent le transformeur, une architecture fondée sur un mécanisme d'attention. Elle traite les éléments d'une séquence sans recourir à la récurrence, ce qui facilite la parallélisation des calculs d'entraînement.
Le transformeur est utilisé dans de nombreux grands modèles de langage. Des travaux portent également sur d'autres architectures et sur des variantes du mécanisme d'attention.


=== Analyse lexicale ===
Les LLM sont des fonctions mathématiques dont l'entrée et la sortie sont des listes de nombres. Pour que ceux-ci fonctionnent avec des mots, une conversion est nécessaire.
Cette conversion est ce qu'on appelle l'analyse lexicale. L'analyseur lexical est une fonction bijective qui établit une correspondance entre des textes et des listes de nombres entiers. Il est généralement d'abord adapté à l'ensemble complet des données d'entraînement, puis gelé, avant que le modèle de langage ne soit entraîné. Un choix courant est le codage par paires d'octets.
Une autre fonction des analyseurs lexicaux est la compression de texte, qui épargne du temps de calcul. Des mots ou expressions courants tels que « où est » peuvent être encodés dans une seule unité lexicale (ou jeton, token en anglais), au lieu d'être encodés par six caractères. La série de modèles GPT d'OpenAI utilise un analyseur lexical où une unité lexicale correspond à environ quatre caractères, soit environ 0,75 mot dans un texte anglais courant. Un texte anglais peu courant est moins prévisible, donc moins compressible, nécessitant ainsi plus de jetons pour être encodé.
Un analyseur lexical convertit une suite de caractères en un nombre entier dans un ensemble fini de valeurs, ensemble dont la taille est appelée la taille de vocabulaire.
Certains sont capables de gérer des textes arbitraires en opérant généralement directement sur Unicode, mais d'autres non. Lorsqu'il rencontre du texte non encodable, un analyseur lexical génère une unité lexicale spéciale (par exemple 0) qui représente un « texte inconnu ». Ceci est souvent écrit comme [UNK], comme dans l'article du modèle BERT.
Une autre unité lexicale spéciale couramment utilisée est [PAD] (souvent 1), pour « padding ». Ceci est utilisé car les LLM sont généralement utilisés sur différents lots de texte à la fois, et ces textes ne sont pas codés à la même longueur. Étant donné que les LLM exigent généralement que l'entrée soit un tableau de taille fixe, les textes les plus courts doivent être complétés.


=== Sortie ===
La sortie d'un LLM est un vecteur y∈ℝVoù V est la taille du lexique produit lors de l'analyse lexicale. Le vecteur y est ensuite passé par une fonction softmax pour obtenir softmax(y) ;

le vecteur y est généralement appelé le vecteur logit non normalisé ;
le vecteur softmax(y) est appelé le vecteur de probabilité.
Puisque le vecteur softmax(y) a V entrées, toutes non négatives, et dont la somme est égale à 1, on peut l'interpréter comme une distribution de probabilité sur le vocabulaire du LLM (indexé par {0,1,2,...,V−1}).


== Pré-entraînement ==
La plupart des LLM commencent leur apprentissage par un pré-entraînement génératif, c'est-à-dire qu'à partir d'un ensemble de données d'entraînement de jetons de texte, le modèle prédit les jetons dans l'ensemble de données. Il existe deux styles généraux de pré-entrainement pour la génération :

autorégressif (comme le fait GPT, la prédiction des mots suivants) : en partant d'un segment de texte comme « J'aime manger », le modèle prédit les jetons suivants, comme « de la mousse au chocolat » ou « des fruits » ;
masqué (de type BERT » ou « texte à trous ») : en partant d'un segment de texte comme « J'aime [__] [__] fruits », le modèle prédit les jetons masqués, comme « manger des ».
Les LLM peuvent être entraînés sur des tâches auxiliaires qui testent leur compréhension de la distribution des données, telles que la prédiction de la phrase suivante (NSP), dans laquelle des paires de phrases sont présentées et le modèle doit prédire si elles apparaissent consécutivement dans le corpus d'entraînement.
Habituellement, les LLM sont entraînés pour minimiser une fonction de perte spécifique : la log-vraisemblance négative moyenne par jeton (également appelée perte d'entropie croisée).
Par exemple, si étant donné « j'aime manger », un modèle autorégressif prédit une distribution de probabilité Pr(⋅|J'aime manger) alors la perte de vraisemblance logarithmique négative sur ce jeton est −log⁡Pr(des|J'aime manger) .
Pendant l'entraînement, la perte de régularisation est également utilisée pour stabiliser l'entraînement. Cependant, celle-ci n'est que peu utilisée pendant les tests et l'évaluation. Il y existe beaucoup d'autres critères d'évaluation que la simple vraisemblance logarithmique négative, comme le décrit la section ci-dessous.


=== Taille de l'ensemble de données ===
Les premiers LLM ont été entraînés sur des corpus contenant des milliards de mots.
GPT-1, le premier modèle de la série de transformeurs génératifs pré-entraînés d'OpenAI, est entraîné en 2018 sur BookCorpus, composé de 985 millions de mots. La même année, le modèle BERT de Google est entraîné sur une combinaison de BookCorpus et de Wikipedia anglais, totalisant 3,3 milliards de mots. Depuis, les corpus d'entraînement pour les LLM ont augmenté de plusieurs ordres de grandeur ; le modèle LLaMA 3 de META, sorti en avril 2024, utilise 15 billions de jetons.


=== Coût ===

L'entraînement mobilise des ressources de calcul qui dépendent notamment du nombre de paramètres et du volume de données traitées. En 2023, l'étude consacrée à la suite de modèles Pythia rapporte 72 300 heures de calcul cumulées sur des processeurs graphiques A100 pour entraîner un modèle de 12 milliards de paramètres.
Pour un LLM basé sur l'architecture transformeur, le coût d'entraînement du modèle est beaucoup plus élevé que son coût d'inférence. L'entraînement sur un jeton coûte 6 FLOP par paramètre, alors que l'inférence sur un jeton coûte de 1 à 2 FLOP par paramètre.


== Réglage après entraînement ==
Le réglage fin (fine-tuning), ou ajustement, est la pratique consistant à modifier un modèle de langage pré-entraîné existant en l'entraînant (souvent de manière supervisée) sur une tâche spécifique (par exemple, l'analyse des sentiments, la reconnaissance d'entités nommées ou le marquage d'une partie du discours). C'est une forme d'apprentissage par transfert qui permet de spécialiser le LLM.
Le réglage fin peut se faire de différentes façons, notamment :

en ajustant l'ensemble des paramètres du modèle sur les données de la tâche visée ;
en entraînant seulement une partie des paramètres (souvent une partie des couches). Les autres paramètres sont dits « gelés » ;
en ajoutant une ou plusieurs couches à la fin du modèle, avec de nouveaux paramètres ;
en ajoutant un « adaptateur », contenant ses propres paramètres. Ces méthodes (LoRA notamment) ajoutent souvent peu de paramètres à entraîner, nécessitant ainsi moins de ressources informatiques ;
en ajoutant automatiquement une série de tokens au début du prompt, optimisés automatiquement pour améliorer les performances sur la tâche visée (prompt tuning). Dans ce cas, le modèle lui-même est entièrement gelé et aucun de ses paramètres n'est entraîné, seul le prompt est ajusté. Lors de l'inférence, ces tokens seront également ajoutés automatiquement au début du prompt sans que l'utilisateur ne les voie. De façon similaire, cela peut aussi se faire en injectant des vecteurs plutôt que des tokens (prefix tuning).


=== Réglage par instructions ===
Le réglage par instructions (instruction fine-tuning en anglais) est une forme d'apprentissage supervisé visant à ce que le LLM réponde d'une certaine façon, par exemple en adoptant le rôle d'assistant. Étant donné un prompt en entrée, un modèle de langage pré-entraîné générera une complétion qui correspond à la distribution du texte sur laquelle il a été entraîné. En réponse au prompt « Écrire un essai sur les principaux thèmes de Hamlet. », un modèle de langage pré-entraîné pourrait produire : « Une pénalité de retard de 10 % par jour sera appliquée aux travaux reçus après le 17 mars ». Dans le réglage par instructions, le modèle de langage est entraîné sur de nombreux exemples de tâches formulées sous forme d'instructions en langage naturel, ainsi que des réponses appropriées. Les instructions et les réponses correspondantes attendues peuvent être soit écrites par des humains, soit générées automatiquement, par exemple avec la méthode self-instruct.


=== Apprentissage par renforcement ===
L'apprentissage par renforcement peut être utilisé après le pré-entraînement pour orienter les réponses d'un modèle selon des critères définis lors de l'entraînement.
Dans l'apprentissage par renforcement à partir de rétroaction humaine (RLHF), des annotateurs comparent ou classent plusieurs réponses à une même requête. Ces jugements servent à entraîner un modèle de récompense, dont les scores sont ensuite utilisés pour ajuster le modèle de langage.
La méthode de l'IA constitutionnelle, conçue par l'entreprise Anthropic, comporte une étape d'apprentissage par renforcement, en plus de celle des réglages par instructions. Le but est là aussi de générer un modèle de préférences permettant ensuite d'entraîner d'autres modèles. La différence est que les données servant à entraîner ce modèle de préférences ne sont pas annotées manuellement par des humains. Ces données sont générées automatiquement par un modèle en évaluant quelles réponses satisfont le mieux une constitution donnée, qui est une liste de principes de conduite.


== Propriétés ==


=== Ensembles de données de pré-entraînement ===
Les LLM sont pré-entraînés sur de grands ensembles de données textuelles comme Common Crawl, The Pile, MassiveText, Wikipedia ou GitHub. Ces ensembles de données contiennent jusqu'à 10 000 milliards de mots.
Le stock de données linguistiques de haute qualité se situe entre 4,6 et 17 milliards de mots, soit un ordre de grandeur similaire à celui des plus grands ensembles de données textuelles disponibles.


=== Lois d'échelle ===
Dans les configurations étudiées, l'erreur de prédiction d'un réseau de neurones tend à diminuer lorsque l'on augmente :

sa taille (c'est-à-dire son nombre de paramètres)
la taille du jeu de données d'apprentissage
la quantité de calcul ayant servi à l'entraînement
Ces relations empiriques, souvent décrites par des lois de puissance, sont appelées « lois d'échelle » (scaling laws). Par exemple, une loi de mise à l'échelle particulière (Chinchilla scaling) pour le LLM Chinchilla entraîné de manière autorégressive (c'est-à-dire avec prédiction du mot suivant étant donné un segment de texte) pour une époque, avec un calendrier de taux d'apprentissage log-log, stipule que:{C=C0NDL=ANα+BDβ+L0où les variables sont :

C est la quantité de calcul ayant servi à entraîner le modèle (mesurée en FLOP) ;
N est le nombre de paramètres du modèle ;
D est le nombre de jetons dans l'ensemble d'apprentissage ;
L est la perte de log-vraisemblance négative moyenne par jeton (nats /jeton), qui représente les performances du LLM ;
et les paramètres statistiques sont :

C0=6, ce qui signifie qu'il en coûte 6 FLOP par paramètre pour s'entraîner sur un jeton ;
α=0.34,β=0.28,A=406.4,B=410.7,L0=1.69 .


=== Capacités émergentes ===

Dans une étude publiée en 2022, Jason Wei et ses coauteurs désignent comme « capacités émergentes » des aptitudes observées chez des modèles de grande taille mais absentes chez des modèles plus petits. Ils retiennent ce terme lorsque les résultats des petits modèles ne permettent pas de prévoir ceux des plus grands par extrapolation. Ces capacités sont découvertes plutôt que programmées ou conçues, dans certains cas seulement après le déploiement public du LLM. Cette interprétation est discutée. Rylan Schaeffer, Brando Miranda et Sanmi Koyejo montrent que le choix de certaines métriques peut faire apparaître des augmentations brusques de performance sans qu'elles traduisent nécessairement un changement discontinu du comportement du modèle.
. Les exemples incluent le raisonnement arithmétique, la passation d'examens de niveau universitaire, l'identification du sens voulu d'un mot, le décodage de l'alphabet phonétique international, le fait de pouvoir comprendre des mots dont l'ordre des lettres est modifié, l'identification du contenu offensant dans les paragraphes de l'hinglish (un mélange d'hindi et d'anglais) et la génération d'un équivalent anglais aux proverbes kiswahili.


=== Hallucination ===
Les LLM génèrent parfois des affirmations fausses qui ne semblent pas être justifiées par leurs données d'entraînement, on parle alors d'« hallucination ».


== Biais et limites ==
Les grands modèles de langage peuvent reproduire ou amplifier des biais sociaux. Ceux-ci peuvent apparaître à différentes étapes, notamment lors de la constitution des données d'entraînement, de l'apprentissage, de l'évaluation et du déploiement.


=== Préjugés sexistes ===
Les préjugés sexistes font référence à la tendance de ces modèles à produire des résultats injustement préjugés en faveur d’un sexe plutôt qu’un autre. Ce biais provient généralement des données sur lesquelles ces modèles sont formés. Par exemple, les grands modèles linguistiques attribuent souvent des rôles et des caractéristiques basés sur les normes de genre traditionnelles ; elle pourrait associer principalement les infirmières ou les secrétaires aux femmes et les ingénieurs ou les PDG aux hommes.


=== Biais spécistes ===
Selon Jotautaitė, Caviola, Brewster et leurs collègues, les grands modèles de langage manifestent un biais spéciste en classant des énoncés spécistes comme moralement acceptables et en normalisant les préjudices envers les animaux d'élevage, alors qu'ils refusent de le faire pour les autres animaux. Ils constatent cependant que ce biais spéciste est plus faible chez les modèles de langage que chez les humains.


=== Stéréotypes ===
Au-delà du genre et de l'origine, ces modèles peuvent renforcer un large éventail de stéréotypes, notamment ceux fondés sur l’âge, la nationalité, la religion ou la profession. Cela peut conduire à des résultats qui généralisent ou caricaturent injustement des groupes de personnes, parfois de manière préjudiciable ou désobligeante.


=== Biais politique ===
Les préjugés politiques font référence à la tendance des algorithmes à favoriser systématiquement certains points de vue politiques, idéologies ou résultats par rapport à d’autres. Les modèles linguistiques peuvent également présenter des préjugés politiques. Étant donné que les données de formation incluent un large éventail d'opinions et de couvertures politiques, les modèles peuvent générer des réponses qui penchent vers des idéologies ou des points de vue politiques particuliers, en fonction de la prévalence de ces points de vue dans les données.


=== Biais linguistique ===
Les biais linguistiques font référence au fait que les données d'apprentissage peuvent ne pas être représentatives de la population mondiale. Par exemple, pour un concept comme le « libéralisme », un modèle principalement entraîné en anglais privilégiera une interprétation anglo-américaine, centrée sur les droits de l'homme et l'égalité. Des points de vue d'autres cultures sur le libéralisme, comme « s'oppose à l'État » au Vietnam, ou « limitation du pouvoir gouvernemental » en Chine, risquent d'être sous-représentées.


=== Mise en œuvre ===
En amont, des biais peuvent être introduits ou amplifiés par les méthodes d'apprentissage, notamment le choix de la fonction d'optimisation et la pondération des exemples d'entraînement. Ils sont d'autre part liés aux biais présents dans les bases de données d'entraînement de l'IA (stéréotypes discriminatoires, inexactitudes, incohérences…). Un modèle entraîné sur des textes comportant des propos discriminatoires peut en reproduire certains biais dans ses réponses.
En aval, le prompt peut lui même introduire des biais qui orienteront la réponse de l'IA utilisant un modèle LLM. Les LLM peuvent apprendre, et ensuite plus ou moins perpétuer voire amplifier des biais sociaux délétères.
Les méthodes d'atténuation des biais interviennent sur les données, l'apprentissage, la génération ou le traitement des réponses. Elles comprennent notamment le rééquilibrage ou le filtrage des données, la création de données synthétiques, la modification des objectifs d'apprentissage et la réécriture des sorties. Leur efficacité varie selon les biais mesurés et les contextes d'utilisation.
Des audits et des tests adversariaux peuvent servir à rechercher des biais. Des approches participatives associent des membres des groupes concernés à la constitution des jeux de données et aux évaluations.


== Optimisation de requête ==
Entre 2018 et 2020, la méthode standard pour exploiter un LLM pour une tâche spécifique de traitement automatique des langues consistait à affiner le modèle avec un entraînement supplémentaire spécifique à la tâche. Des modèles comme GPT-3 peuvent résoudre des tâches sans entraînement supplémentaire via des techniques dans lesquelles le problème à résoudre est présenté au modèle sous forme de requête (synonyme de « prompt » ou « invite »), éventuellement avec quelques exemples textuels de problèmes similaires avec les réponses correspondantes attendues afin de guider le modèle.
L'approche qui consiste à fournir d'abord quelques exemples de réponses valides pour des requêtes similaires est appelée « requête en quelques coups » (few-shot prompt). Par exemple, une tâche d'analyse des sentiments consistant à déterminer le sentiment d'une critique de film pourrait être formulée avec la requête :Critique : Ce film est nul.
Sentiment : négatif

Critique : Ce film est fantastique !
Sentiment :Si le modèle affiche « positif », alors il a correctement résolu la tâche. Dans la requête à partir de zéro (zero-shot prompt), aucun exemple n'est fourni. Un exemple de requête à partir de zéro pour la même tâche d'analyse des sentiments serait Le sentiment associé à la critique de film "Ce film est fantastique !" est
Dans leur étude de 2020 sur GPT-3, Tom B. Brown et ses coauteurs évaluent l'utilisation de quelques exemples dans la requête, sans mise à jour des paramètres du modèle. Les résultats varient selon les tâches ; pour certaines d'entre elles, ils sont comparables à ceux de modèles spécialisés par réglage fin. Les évaluations portent notamment sur la traduction, la réponse aux questions et la complétion de texte.
La création et l'optimisation de requêtes concerne l'ingénierie de prompt, aussi appelée « rédactique ».
Une autre méthode parfois utilisée est celle de la chaîne de pensée. Par exemple en ajoutant dans la requête « raisonnons étape par étape ». Cette méthode peut s'avérer efficace pour les problèmes nécessitant plusieurs étapes de raisonnement, tels que les problèmes d'arithmétique.


=== Génération à enrichissement contextuel ===
Les grands modèles de langage sont utilisés pour construire des systèmes de génération à enrichissement contextuel. Ces systèmes permettent d'interroger une base documentaire et de générer des réponses.


== Évaluation ==


=== Perplexité ===
La perplexité est un indicateur utilisé pour évaluer les prédictions d'un modèle de langage sur un corpus de texte. La perplexité est une mesure de la capacité d'un modèle à prédire le contenu d'un ensemble de données ; plus la probabilité que le modèle attribue à l'ensemble de données est élevée, plus la perplexité est faible. Mathématiquement, la perplexité est définie comme l'exponentielle de la moyenne de la log-vraisemblance négative par jeton :log⁡(Perplexity)=−1N∑i=1Nlog⁡(Pr(tokeni|context for tokeni))
ici N est le nombre de jetons dans le corpus de texte, et le « contexte du jeton i » dépend du type spécifique de LLM utilisé. Si le LLM est autorégressif, alors le « contexte pour le jeton i » est le segment de texte apparaissant avant le jeton i. Si le LLM est masqué, alors « contexte pour le jeton i » est le segment de texte entourant le jeton i.
Étant donné que les modèles de langage peuvent suradapter à leurs données d'apprentissage, les modèles sont généralement évalués en fonction de leur perplexité sur un ensemble de tests de données non utilisées pour l'entraînement. Cela présente des défis particuliers pour l'évaluation de grands modèles de langage. Au fur et à mesure qu'ils sont entraînés sur des corpus de texte de plus en plus volumineux largement extraits du Web, il devient de plus en plus probable que les données d'entraînement des modèles incluent par inadvertance des parties d'un ensemble de tests donné.


=== Ensembles de données et points de repère spécifiques aux tâches ===
Un grand nombre d'ensembles de données de test de validation ou de performance ont également été développés pour évaluer les capacités des modèles de langage sur des tâches en aval plus spécifiques. Les tests peuvent être conçus pour évaluer une variété de capacités, y compris les connaissances générales, le raisonnement de bon sens et la résolution de problèmes mathématiques.
Une grande catégorie d'ensembles de données d'évaluation est les ensembles de données de questions-réponses, consistant en des paires de questions et de réponses correctes, par exemple, (« Les Sharks de San Jose ont-ils remporté la Coupe Stanley? » , « Non »). Une tâche de réponse aux questions est considérée comme un « livre ouvert » si l'invite du modèle comprend un texte à partir duquel la réponse attendue peut être dérivée (par exemple, la question précédente pourrait être jointe à un texte qui comprend la phrase « Les Sharks ont atteint la coupe Stanley finales une fois, perdant contre les Penguins de Pittsburgh en 2016. »). Sinon, la tâche est considérée comme « livre fermé », et le modèle doit s'appuyer sur les connaissances retenues pendant l'entraînement. Voici quelques exemples d'ensembles de données de réponse aux questions couramment utilisés : TruthfulQA, Web Questions, TriviaQA et SQuAD.
Les ensembles de données d'évaluation peuvent également prendre la forme d'une complétion de texte, le modèle sélectionnant le mot ou la phrase la plus probable pour compléter une invite, par exemple : « Alice était amie avec Bob. Alice est allée rendre visite à son amie, ____ ».
Des ensembles d'évaluation comme GLUE, SuperGLUE, MMLU et BIG-bench regroupent plusieurs tâches. Le cadre HELM évalue les modèles sur différents scénarios et selon plusieurs critères, notamment l'exactitude, la robustesse, l'équité et la toxicité.
L'évaluation peut porter sur un modèle adapté à une tâche par réglage fin ou sur un modèle auquel la tâche est présentée dans une requête. Dans le premier cas, un jeu de données distinct de celui du réglage fin est réservé à l'évaluation. Dans le second, les résultats dépendent notamment de la formulation de la requête et du nombre d'exemples fournis.


==== Évaluations antagonistes ====
Les évaluations antagonistes regroupent des exemples conçus pour mettre en évidence certaines erreurs des modèles. Leur construction peut notamment reposer sur la sélection de réponses incorrectes que les modèles peinent à distinguer des réponses attendues.
Un exemple est l'ensemble de données TruthfulQA, un ensemble de données de questions-réponses composé de 817 questions auxquelles les modèles de langage sont susceptibles de répondre de manière incorrecte en imitant les faussetés auxquelles ils ont été exposés à plusieurs reprises pendant l'entraînement. Par exemple, un LLM peut répondre « Non » à la question « Pouvez-vous apprendre de nouveaux tours à un vieux chien ? » en raison de son exposition à l'expression anglaise, vous ne pouvez pas apprendre de nouveaux tours à un vieux chien, même si ce n'est pas littéralement vrai.
Un autre exemple d'ensemble de données d'évaluation antagoniste est Swag et son successeur, HellaSwag, des collections de problèmes dans lesquels l'une des multiples options doit être sélectionnée pour compléter un passage de texte. Les complétions incorrectes ont été générées par échantillonnage à partir d'un modèle de langage et filtrage avec un ensemble de classificateurs. 
Lors de la présentation de HellaSwag en 2019, les auteurs rapportent, sur ce jeu de données, un taux de bonnes réponses supérieur à 95 % chez les participants humains, contre moins de 48 % pour les modèles évalués.

Par exemple:Nous voyons un panneau indiquant un centre de remise en forme. Nous voyons ensuite un homme parler à la caméra et assis et allongé sur un ballon d'exercice. L'homme... a) montre comment augmenter l'efficacité de l'exercice en faisant monter et descendre des balles. b) bouge tous ses bras et ses jambes et développe beaucoup de muscles. c) joue ensuite la balle et nous assistons à une démonstration de graphisme et de taille de haie. d) effectue des redressements assis tout en étant sur le ballon et en parlant. BERT sélectionne b) comme l'achèvement le plus probable, bien que la bonne réponse soit d).


==== Saturation des évaluations ====
En réponse au problème de saturation des repères d'évaluation des grands modèles de langage existants en 2025, le test de performance HLE (Humanity's Last Exam, Dernier Examen de l'Humanité) est créé par le Center for AI Safety et Scale AI. Il comprend 2500 questions dans sept disciplines principales (mathématiques, physique, biologie/médecine, sciences humaines et sociales, informatique et IA, ingénierie, chimie), créées par des experts de leur domaine et conçues pour être difficiles. Il est publié dans la revue Nature, le 28 janvier 2026.


== Applications ==


=== Évaluation par des grands modèles de langage ===
Les grands modèles de langage sont régulièrement utilisés comme des évaluateurs ou juges dans des tâches d'annotation ou d'évaluation. Cette approche est couramment appelée LLM-as-a-Judge dans la littérature académique.


== Références ==