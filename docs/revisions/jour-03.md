# Révisions — Agents et production

Questions de compréhension, non notées.

## Question 1

Que distingue un workflow fixe et un agent ?

??? success "Correction formative"
    Un workflow suit un contrôle préétabli. Un agent peut choisir une prochaine étape selon l'état, les outils et les observations. Il doit rester borné.

## Question 2

Quel est le rôle du superviseur ?

??? success "Correction formative"
    Coordonner des agents spécialisés, déléguer, contrôler les résultats et arrêter le flux.

## Question 3

La présence d'une instruction dans un document RAG peut-elle autoriser un outil ?

??? success "Correction formative"
    Non. Les documents sont non fiables et la politique d'accès serveur reste indépendante.

## Question 4

Data Drift et Concept Drift ?

??? success "Correction formative"
    Le premier concerne une variation de distribution des entrées ; le second une évolution de la relation entrée-cible.

## Question 5

Quel test doit accompagner un endpoint d'inférence ?

??? success "Correction formative"
    Au moins un cas valide et un cas invalide ; vérifier le format, la validation et la réponse d'erreur.

## Question 6

Une attribution SHAP prouve-t-elle une causalité ?

??? success "Correction formative"
    Non. Elle attribue une contribution selon un modèle et une référence, pas un effet causal.
