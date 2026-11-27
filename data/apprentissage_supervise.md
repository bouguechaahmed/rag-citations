# Apprentissage supervisé

Source : https://fr.wikipedia.org/wiki/Apprentissage_supervisé (licence CC BY-SA 4.0)

L'apprentissage supervisé (supervised learning en anglais) est une tâche d'apprentissage automatique consistant à apprendre une fonction de prédiction à partir d'exemples annotés, au contraire de l'apprentissage non supervisé. On distingue les problèmes de régression des problèmes de classement. Ainsi, on considère que les problèmes de prédiction d'une variable quantitative sont des problèmes de régression tandis que les problèmes de prédiction d'une variable qualitative sont des problèmes de classification.
Les exemples annotés constituent une base d'apprentissage, et la fonction de prédiction apprise peut aussi être appelée « hypothèse » ou « modèle ». On suppose cette base d'apprentissage représentative d'une population d'échantillons plus large et le but des méthodes d'apprentissage supervisé est de bien généraliser, c'est-à-dire d'apprendre une fonction qui fasse des prédictions correctes sur des données non présentes dans l'ensemble d'apprentissage.
L'apprentissage auto-supervisé, lui, demande au modèle d'apprendre à partir de données non étiquetées, en fabriquant ses propres étiquettes ou signaux de supervision à partir de la structure des données ; le modèle crée lui‑même la « bonne réponse » à prédire, en masquant ou transformant une partie de l’entrée et en apprenant à la reconstituer.


== Définition mathématique ==
Soit (Ω,𝒜,ℙ), un espace probabilisé.


=== Jeu de données supervisées ===
Soit (𝒳,ℱX),(𝒴,ℱY) deux espaces mesurables. On peut définir une base de données d'apprentissage (ou ensemble d'apprentissage) comme un ensemble de couples entrée-sortie (xn,yn)1≤n≤N où chaque xn∈𝒳 et yn∈𝒴 sont des réalisations respectives des variables aléatoires Xn et Yn. Les couples de la suite ((Xn,Yn))n≤N sont indépendants et identiquement distribués suivant la loi d'un couple (X,Y) à valeurs dans (𝒳×𝒴,ℱX⊗ℱY). On rappelle que cette loi est caractérisée par une mesure de probabilité ℙ(X,Y) définie pour tout évènement A∈ℱX⊗ℱY par ℙ(X,Y)(A)=ℙ[(X,Y)−1(A)]
Par exemple Xn suit une loi uniforme et Yn=f(Xn)+ϵn où ϵn est un bruit centré. 
Dans ce cas, la méthode d'apprentissage supervisé utilise cette base d'apprentissage pour déterminer une estimation de f notée g et appelée indistinctement fonction de prédiction, hypothèse ou modèle qui à une nouvelle entrée x associe une sortie g(x). Le but d'un algorithme d'apprentissage supervisé est donc de généraliser pour des entrées inconnues ce qu'il a pu « apprendre » grâce aux données déjà annotées par des experts, ceci de façon « raisonnable ». On dit que la fonction de prédiction apprise doit avoir de bonnes garanties en généralisation.


=== Théorie de la décision ===
Plus généralement, l'objectif de l'apprentissage supervisé est d'apprendre une fonction f qui « minimise l'écart entre les variables aléatoires f(X) et Y ». Pour définir cet écart, nous introduisons une fonction de perte L:𝒴×𝒴→ℝ+ qui quantifie la distance entre une prédiction du modèle f(x) et une sortie attendue y. 
À partir de cette fonction, nous pouvons définir le risque statistique d'un modèle f. Il est noté R et est défini par :

En pratique, on n'a jamais accès directement à ℙ(X,Y), en revanche il est possible de l'estimer à partir du jeu de données en utilisant la mesure empirique ℙ(X,Y)N définie pour tout A∈ℱX⊗ℱY par ℙ(X,Y)N(A)=1N∑n=1Nδ(Xn,Yn)(A).
Dès lors, un algorithme d'apprentissage supervisé mettra en œuvre des algorithmes d'optimisation afin de trouver une fonction f qui minimise le risque empirique RN(f)=1N∑n=1NL(Yn,f(Xn)). Il faut noter que RN n'est rien d'autre que la moyenne des écart (au sens de L) entre les prédictions du modèle et les sorties attendues.


=== Classification et régression ===
On distingue trois types de problèmes solubles avec une méthode d'apprentissage automatique supervisée :

𝒴⊂ℝ : lorsque la sortie que l'on cherche à estimer est une valeur dans un ensemble continu de réels, on parle d'un problème de régression. La fonction de prédiction est alors appelée un régresseur.
𝒴={1,…,I} : lorsque l'ensemble des valeurs de sortie est fini, on parle d'un problème de classification, qui revient à attribuer une étiquette à chaque entrée. La fonction de prédiction est alors appelée un classifieur.
Lorsque 𝒴 est un ensemble de données structurées, on parle d'un problème de prédiction structurée, qui revient à attribuer une sortie complexe à chaque entrée. Par exemple, en bio-informatique le problème de prédiction de réseaux d’interactions entre gènes peut être considéré comme un problème de prédiction structurée dans laquelle l'ensemble possible des sorties structurées est l'ensemble de tous les graphes modélisant les interactions possibles.


=== Coût quadratique en régression ===
Une bonne estimation de f vérifierait f(X)=𝔼(Y|X). On estimerait donc Y par son espérance conditionnelle par rapport à X. Le théorème suivant montre l'intérêt d'utiliser la fonction de perte quadratique dans le cas d'une régression.


== Méthodes d'apprentissage supervisé ==
Boosting
Machine à vecteurs de support
Réseau de neurones artificiels
Méthode des k plus proches voisins
Arbre de décision
Classification naïve bayésienne
Inférence grammaticale
Espace de versions


== Applications ==
Machine learning
Vision par ordinateur
Reconnaissance de formes
Reconnaissance de l'écriture manuscrite
Reconnaissance vocale
Traitement automatique de la langue
Bio-informatique
Reconnaissance optique de caractères