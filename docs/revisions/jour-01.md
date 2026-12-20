# Révisions — Données et modèles

Questions de compréhension, non notées.

## Question 1

Pourquoi calculer la médiane sur train uniquement ?

??? success "Correction formative"
    Pour ne pas transmettre au pipeline des informations du jeu de test. La médiane calculée sur train est ensuite utilisée pour transformer validation et test.

## Question 2

Une cible est le prix d'une maison. Classification ou régression ?

??? success "Correction formative"
    Régression, car on prédit une quantité continue. On pourrait utiliser MAE en euros et comparer à une baseline médiane.

## Question 3

TP=30, FP=10, FN=20, TN=40 : calculez précision et rappel.

??? success "Correction formative"
    Précision 30/40 = 75 % ; rappel 30/50 = 60 %. L'accuracy vaut 70 %.

## Question 4

Pourquoi ne pas choisir k à partir du score test ?

??? success "Correction formative"
    Le test doit rester indépendant du réglage. Choisir k sur validation ou par validation croisée, puis évaluer sur test.

## Question 5

À quoi sert une baseline ?

??? success "Correction formative"
    Elle donne une référence simple ; un modèle plus complexe doit apporter un bénéfice mesurable.

## Question 6

K-Means nécessite-t-il une cible ?

??? success "Correction formative"
    Non. Il minimise l'inertie intra-cluster sans étiquette. Le choix de k et l'échelle des variables influencent le résultat.
