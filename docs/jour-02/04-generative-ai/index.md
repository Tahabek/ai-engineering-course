# 04 · IA générative

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 04 · B4C9</p>

<p class="de-title">04 · IA générative</p>

<p class="de-lead">Comprendre le trajet d'un texte dans un LLM, de la tokenisation à la génération.</p>

</div>

## 1. Prédire ou générer ?

Un modèle du TP2 produit un nombre ou une catégorie. Un LLM auto-régressif produit progressivement des tokens conditionnés par le contexte. Il peut rédiger, résumer ou reformuler, mais il peut également inventer une information.


![Du texte au prochain token](../../assets/diagrams/jour-02/llm.svg)

*Du texte au prochain token — illustration originale, données d'exemple fictives.*

## 2. Les étapes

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
