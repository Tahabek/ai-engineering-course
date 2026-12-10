# 05 · LLM Engineering

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 05 · B4C9</p>

<p class="de-title">05 · LLM Engineering</p>

<p class="de-lead">Transformer un modèle de langage en composant logiciel.</p>

</div>

## 1. Une API n'est pas une interface de chat

Votre application envoie une requête au fournisseur, reçoit une réponse puis décide quoi en faire. Le backend contrôle les entrées, la configuration, les secrets et la validation. Le fournisseur réalise l'inférence.


![Architecture d'une intégration par API](../../assets/diagrams/jour-02/api.svg)

*Architecture d'une intégration par API — illustration originale, données d'exemple fictives.*

## 2. Parcours

<div class="de-grid" markdown="1">

<div class="de-card" markdown="1">

### 05.1 · API

Messages, SDK, paramètres et erreurs.

[Explorer](api.md)

</div>

<div class="de-card" markdown="1">

### 05.2 · Prompt Engineering

Consignes, contexte, exemples et tests.

[Explorer](prompts.md)

</div>

<div class="de-card" markdown="1">

### 05.3 · Structured Outputs

JSON Schema et validation Pydantic.

[Explorer](structured.md)

</div>

<div class="de-card" markdown="1">

### 05.4 · Function Calling

Outils, arguments, exécution et résultat.

[Explorer](tools.md)

</div>

</div>

!!! tip "Avant le code"
    Les exemples d'API réelles nécessitent un compte API, une clé et un modèle disponible. Les accès peuvent être payants ; aucun appel n'est nécessaire pour lire le cours ou manipuler les exemples locaux.

[Continuer →](api.md){ .md-button .md-button--primary }
