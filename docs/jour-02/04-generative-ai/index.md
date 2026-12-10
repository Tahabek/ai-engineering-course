# 04 · IA générative

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 04 · B4C9</p>

<p class="de-title">04 · IA générative</p>

<p class="de-lead">Comprendre le trajet d'un texte dans un LLM, de la tokenisation à la génération.</p>

</div>

## 1. Prédire ou générer ?

Un **LLM** (Large Language Model, grand modèle de langage) est un modèle entraîné sur du texte, capable notamment de produire du texte. Dans ce cours, nous nous intéressons aux LLM auto-régressifs : ils prédisent une unité de texte à la fois.

Prenons « Le train arrive en ». Un modèle peut attribuer différents scores à « gare », « retard » ou « avance ». Il sélectionne une unité, la rajoute au texte et recommence. Ce mécanisme, répété de nombreuses fois, permet de produire des phrases entières.

| Au Jour 1 | Au Jour 2 |
|---|---|
| Entrée : caractéristiques d'un trajet | Entrée : texte et contexte |
| Sortie : retard estimé en minutes | Sortie : suite de tokens formant un texte |
| Exemple : 20 | Exemple : « Le train est annoncé avec un retard de 20 minutes. » |

La seconde sortie n'est fiable que si l'information des 20 minutes est étayée. Un LLM ne connaît pas automatiquement les données de notre application.

Un modèle du TP2 produit un nombre ou une catégorie. Un LLM auto-régressif produit progressivement des tokens conditionnés par le contexte. Il peut rédiger, résumer ou reformuler, mais il peut également inventer une information.


![Du texte au prochain token](../../assets/diagrams/jour-02/llm.svg)

*Du texte au prochain token — illustration originale, données d'exemple fictives.*

## 2. Les étapes

### Comment lire le schéma précédent

- Le tokenizer produit des identifiants de tokens.
- Les embeddings transforment ces identifiants en vecteurs.
- Le Transformer combine les informations du contexte.
- Les logits sont les scores des candidats pour le token suivant.
- La stratégie de génération choisit le prochain token, puis la boucle continue.

Retenez cette chaîne générale. Nous allons expliquer chaque mot séparément, sans entrer dans l'entraînement des grands réseaux.

<div class="de-grid" markdown="1">

<div class="de-card" markdown="1">

### 04.1 · Tokenisation

Du texte aux identifiants numériques.

[Explorer](tokens.md)

</div>

<div class="de-card" markdown="1">

### 04.2 · Embeddings

Vecteurs, proximité et similarité cosinus.

[Explorer](embeddings.md)

</div>

<div class="de-card" markdown="1">

### 04.3 · Transformers

Attention, contexte et prédiction.

[Explorer](transformers.md)

</div>

<div class="de-card" markdown="1">

### 04.4 · Génération

Logits, softmax, température et limites.

[Explorer](generation.md)

</div>

</div>

!!! info "Périmètre"
    Nous étudions le fonctionnement nécessaire à l'intégration, sans entraîner un réseau profond ni dériver la rétropropagation.

[Continuer →](tokens.md){ .md-button .md-button--primary }
