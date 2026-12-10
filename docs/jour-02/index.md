# Jour 2 — Generative AI & LLM Engineering

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARCOURS · B4C9</p>

<p class="de-title">Du modèle pré-entraîné à l'application générative</p>

<p class="de-lead">Comprendre les LLM, exploiter des API et construire un assistant documentaire fiable.</p>

</div>

## Avant de commencer : que va-t-on apprendre ?

Imaginez que vous développez une application de voyage. Hier, vous avez entraîné un modèle capable de prédire un retard. Aujourd'hui, un voyageur veut **poser une question en français**, obtenir une réponse lisible et retrouver la source de l'information.

| Besoin | Brique étudiée | Résultat |
|---|---|---|
| Classer un avis | Modèle pré-entraîné | Une catégorie ou des étoiles |
| Rédiger une réponse | LLM | Un texte |
| Intégrer le modèle dans un logiciel | API | Une réponse exploitable par le backend |
| Consulter une donnée métier | Function Calling | Un résultat fourni par une fonction |
| Répondre à partir de documents | RAG | Une réponse accompagnée de sources |

Vous n'avez pas besoin de connaître les réseaux neuronaux, les Transformers ou les API d'IA avant cette journée. Nous partirons de ce que vous connaissez déjà : des données, des fonctions Python et des applications web.

!!! tip "Le parcours essentiel"
    Comprendre les idées, savoir lire les exemples Python et distinguer les composants. Les calculs internes et les comparaisons de frameworks sont des approfondissements facultatifs. Il n'est pas demandé d'entraîner un LLM.

## Objectifs pédagogiques

Après le Jour 1, vous savez construire et évaluer un modèle prédictif. Aujourd'hui, vous apprenez à réutiliser des modèles pré-entraînés et à intégrer un système génératif dans une application. Il n'est pas nécessaire de savoir entraîner un Transformer.

<div class="de-grid" markdown="1">

<div class="de-card" markdown="1">

### 03 · Modèles pré-entraînés

Pré-entraînement, adaptation et Hugging Face.

[Explorer](03-deep-learning/index.md)

</div>

<div class="de-card" markdown="1">

### 04 · IA générative

Tokens, embeddings, attention et génération.

[Explorer](04-generative-ai/index.md)

</div>

<div class="de-card" markdown="1">

### 05 · LLM Engineering

API, prompts, JSON et appels d'outils.

[Explorer](05-llm-engineering/index.md)

</div>

<div class="de-card" markdown="1">

### 06 · RAG Engineering

Indexation, recherche, génération sourcée et évaluation.

[Explorer](06-rag/index.md)

</div>

<div class="de-card" markdown="1">

### TP3 · Rail Intelligence Assistant

Construire un assistant documentaire avec Chroma et LangChain.

[Explorer](tp3/index.md)

</div>

<div class="de-card" markdown="1">

### Projet personnel · Jalon 2

Définir l'intégration et son contrat applicatif.

[Explorer](../projet/integration.md)

</div>

</div>

## Fil conducteur

Un voyageur demande : « Mon train est retardé, que puis-je faire ? ». Un modèle de classification peut reconnaître le sujet, un LLM peut rédiger une réponse et un RAG peut apporter une information tirée de documents. Le backend contrôle les données, les appels d'outils et les droits. Les exemples ferroviaires de cette journée sont entièrement fictifs.

## Lire et exécuter les exemples

Les blocs Python sont accompagnés d'une console, de la documentation des fonctions et d'une interprétation. Les sorties locales identifiées comme exécutées proviennent de l'exécution des exemples pendant la compilation du site. Les réponses d'API et les valeurs nécessitant le téléchargement de modèles sont explicitement illustratives ou présentées comme formats attendus.

## Méthode de travail

Commencez par les explications, observez les schémas, manipulez les simulations, exécutez les exemples, puis transposez au TP et à votre projet. Les notions signalées comme approfondissement ne sont pas un prérequis.

!!! info "Compétence B4C9"
    Vous travaillez l'intégration de modèles pré-entraînés via des API et la conception d'architectures RAG. La fonctionnalité doit être utile, exploitable et évaluée.

[Commencer la partie 03](03-deep-learning/index.md){ .md-button .md-button--primary }
