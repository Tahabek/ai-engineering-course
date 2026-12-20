# Révisions — LLM et RAG

Questions de compréhension, non notées.

## Question 1

Quelle différence entre token et embedding ?

??? success "Correction formative"
    Un token est une unité textuelle codée en identifiant. Un embedding est une représentation vectorielle.

## Question 2

Que fait un RAG avant la génération ?

??? success "Correction formative"
    Il récupère des documents ou passages pertinents et les place dans le contexte du modèle.

## Question 3

Pourquoi valider un Structured Output ?

??? success "Correction formative"
    Même une sortie structurée doit respecter le schéma et les contraintes métier côté application.

## Question 4

Qui exécute une fonction proposée par un LLM ?

??? success "Correction formative"
    Le logiciel ou l'outil autorisé, après validation des arguments et permissions, pas le texte du LLM lui-même.

## Question 5

Top-K élevé garantit-il une meilleure réponse ?

??? success "Correction formative"
    Non, il peut inclure du bruit, dupliquer les informations ou dépasser le budget de contexte.

## Question 6

Comment tester un RAG ?

??? success "Correction formative"
    Utiliser des requêtes annotées, mesurer la pertinence du retrieval et la fidélité aux sources, inclure des questions sans réponse.
