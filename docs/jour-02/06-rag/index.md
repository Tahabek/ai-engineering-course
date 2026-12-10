# 06 · RAG Engineering

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 06 · B4C9</p>

<p class="de-title">06 · RAG Engineering</p>

<p class="de-lead">Associer une recherche documentaire à un modèle de langage.</p>

</div>

## 1. Pourquoi le RAG ?

Un voyageur interroge une procédure interne qui peut évoluer. Un LLM seul peut ne pas connaître le document et inventer une règle. Le RAG (Retrieval-Augmented Generation) récupère d'abord des passages pertinents puis les fournit au modèle avec la question.


![Les deux phases du pipeline RAG](../../assets/diagrams/jour-02/rag.svg)

*Les deux phases du pipeline RAG — illustration originale, données d'exemple fictives.*

## 2. Indexation et réponse

L'indexation est réalisée lorsque le corpus est préparé ou mis à jour. La réponse utilise la recherche vectorielle sur cet index, construit un contexte limité et appelle un modèle. Les sources doivent être conservées tout au long du flux.

<div class="de-grid" markdown="1">

<div class="de-card" markdown="1">

### 06.1 · Documents et chunking

Découper et conserver la provenance.

[Explorer](pipeline.md)

</div>

<div class="de-card" markdown="1">

### 06.2 · Bases vectorielles

Chroma, Pinecone et Top-k.

[Explorer](vecteurs.md)

</div>

<div class="de-card" markdown="1">

### 06.3 · Orchestration

Assembler les composants avec LangChain.

[Explorer](orchestration.md)

</div>

<div class="de-card" markdown="1">

### 06.4 · Évaluer un RAG

Séparer pertinence, fidélité et abstention.

[Explorer](evaluation.md)

</div>

</div>

!!! warning "Limites"
    RAG ne garantit pas la vérité. Un mauvais passage, une source obsolète ou un prompt mal construit peuvent conduire à une mauvaise réponse. Il faut tester le retrieval et la génération séparément.

[Continuer →](pipeline.md){ .md-button .md-button--primary }
