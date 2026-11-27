# Perceptron

Source : https://fr.wikipedia.org/wiki/Perceptron (licence CC BY-SA 4.0)

Le perceptron est un algorithme d'apprentissage supervisé de classifieurs binaires (c'est-à-dire séparant deux classes). Il a été inventé en 1957 par Frank Rosenblatt au laboratoire d'aéronautique de l'université Cornell. Il s'agit d'un  neurone formel muni d'une règle d'apprentissage qui permet de déterminer automatiquement les poids synaptiques de manière à séparer un problème d'apprentissage supervisé. Si le problème est linéairement séparable, un théorème assure que la règle du perceptron permet de trouver une séparation entre les deux classes.


== Définition ==
Le perceptron est le réseau de neurones à action directe le plus simple. Dans sa version initiale, le perceptron est mono-couche et n'a qu'une seule sortie (booléenne) à laquelle toutes les entrées (booléennes) sont connectées. Plus généralement, les entrées peuvent être des nombres réels et c'est alors un classifieur linéaire de données vectorielles réelles.
Un perceptron à n entrées x=(x1,…,xn) et à une seule sortie y est un modèle paramétrique défini par n poids (w1,…,wn) et un biais (ou seuil) θ par:

y={1si∑i=1nwixi≥θ0sinon
La sortie y résulte alors de l'application de la fonction de Heaviside au potentiel post-synaptique z=∑i=1nwixi−θ, où la fonction de Heaviside est :

∀z∈ℝ, H(z)={0siz<01siz≥0.
On a alors y=H(∑i=1nwixi−θ). La fonction H est non linéaire et appelée fonction d'activation. Une alternative couramment employée est f=tanh, la tangente hyperbolique.


== Algorithme d'apprentissage ==


=== Notations ===
Dans la suite de cet article, on considère un échantillon fini de données labélisées 𝒮={(X1,y1), … ,(Xn,yn)}, avec pour tout k∈[[1,n]], Xk=(x1(k),…,xd(k),xd+1(k))∈ℝd+1, où xd+1(k)=1, et yk∈{−1,1}. On dit alors que les vecteurs Xk sont les « exemples » et que les points yk sont leurs « classes ». Puisque le perceptron ne traite que les problèmes de classification binaire, les yk ne peuvent prendre que deux valeurs, par convention −1 et 1.
Enfin, on pose R=maxk∈[[1,n]]‖Xk‖, et γ=maxW∈ℝd+1min⁡{y⟨W,X⟩‖W‖|(X,y)∈𝒮}.
On suppose également que 𝒮 est linéairement séparable, donc γ est (strictement) positif. Le fait que γ soit non-nul découle du lemme suivant :


=== Énoncé ===
Il existe plusieurs algorithmes d'apprentissage pour un perceptron. L'un des premiers est l'algorithme du perceptron de Rosenblatt, inventé en 1957, qui a pour but de trouver les paramètres d'un hyperplan séparant correctement les deux classes de données :

Entrées : un échantillon 𝒮={(X1,y1), … ,(Xn,yn)} de données labellisées
Sortie : la matrice W de poids telle que ∀(Xk,yk)∈S,yk(⟨W,Xk⟩+b)>0
1 Initialiser W=0ℝd+1
2 Répéter
3    Pour i=1 à n
4        Si yi⟨W,Xi⟩≤0 alors
5            W←W+yiXi
6    Fin pour
7 jusqu'à ce qu'il n'y ait plus d'erreurs
8 Retourner W

L'algorithme du perceptron de Rosenblatt est un cas particulier de l'algorithme du gradient stochastique utilisant comme fonction objectif C(W)=∑i∈ℳyi⟨W,Xi⟩, où ℳ est l'ensemble des exemples mal classés ; et un taux d'apprentissage de 1.


=== Convergence ===
La convergence de l'algorithme est démontrée en 1962 par Novikoff.Lorsque les données entrées ne sont pas linéairement séparables, l'algorithme ne converge pas, et la suite (Wk) est périodique. Le cycle peut cependant être long et difficile à détecter.


== Règle de Hebb ==

La règle de Hebb, établie par Donald Hebb, est une règle d'apprentissage des réseaux de neurones artificiels dans le contexte de l'étude d'assemblées de neurones.
Cette règle suggère que lorsque deux neurones sont excités conjointement, ils créent ou renforcent un lien les unissant.
Dans le cas d'un neurone artificiel seul utilisant la fonction signe comme fonction d'activation cela signifie que :

W'i=Wi+α(Y.Xi)
où W'i représente le poids i corrigé et α représente le pas d'apprentissage.
Cette règle n'est malheureusement pas applicable dans certains cas bien que la solution existe.


== Règle d'apprentissage du perceptron (loi de Widrow-Hoff) ==
Le perceptron de Frank Rosenblatt est très proche de la règle de Hebb, la grande différence étant qu'il tient compte de l'erreur observée en sortie.
Cette fonction est recommandée lorsque la tangente hyperbolique (tanh) est utilisée comme fonction d'activation.

W'i=Wi+α(Yt−Y)Xi
avec :

W'i = le poids i corrigé ;
Yt = sortie attendue ;
Y = sortie observée ;
α  = le taux d'apprentissage ;
Xi = l'entrée du poids i pour la sortie attendue Yt ;
Wi = le poids i actuel.