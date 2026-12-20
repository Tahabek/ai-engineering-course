# 06 · RAG Engineering

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 06 · B4C9</p>

<p class="de-title">06 · RAG Engineering</p>

<p class="de-lead">Associer une recherche documentaire à un modèle de langage.</p>

</div>

## 1. Pourquoi le RAG ?

### Partir d'un problème concret

Notre entreprise fictive possède des documents décrivant les procédures voyageurs. Un client demande : « Comment demander un remboursement si mon train est supprimé ? ». La réponse peut dépendre d'un règlement interne qui n'a jamais été vu par le LLM pendant son entraînement.

On ne veut ni réentraîner le modèle à chaque changement de document, ni lui demander d'inventer une procédure. On veut retrouver les informations utiles dans les documents, puis les lui fournir au moment où il doit répondre.

**RAG** signifie Retrieval-Augmented Generation, ou génération augmentée par la recherche. Il combine deux opérations : retrouver des passages et générer un texte à partir des passages retrouvés.

| Approche | Limite ou intérêt |
|---|---|
| LLM seul | Peut ignorer les documents de l'entreprise |
| Copier tout le corpus dans le prompt | Peu adapté si les documents sont volumineux |
| RAG | Recherche d'abord les passages utiles, puis construit le prompt |

Le RAG ne modifie pas les poids du LLM. Il modifie les informations que le modèle reçoit à l'inférence.

Un voyageur interroge une procédure interne qui peut évoluer. Un LLM seul peut ne pas connaître le document et inventer une règle. Le RAG (Retrieval-Augmented Generation) récupère d'abord des passages pertinents puis les fournit au modèle avec la question.


![Les deux phases du pipeline RAG](../../assets/diagrams/hd/pipeline-rag-hd.webp)

[Ouvrir le schéma en grand format ↗](../../assets/diagrams/hd/pipeline-rag-hd.webp)

*Les deux phases du pipeline RAG — illustration originale, données d'exemple fictives.*

## Le RAG avec citations : du prompt à la réponse sourcée

![Retrieval Augmented Generation with Citations : prompt, retriever, documents Top-K, LLM et réponse avec références](../../assets/diagrams/hd/rag-citations.webp)

[Ouvrir le schéma en grand format ↗](../../assets/diagrams/hd/rag-citations.webp)

*Schéma fourni par l'enseignant ; provenance originale non renseignée. Les références [1], [2], [3] représentent les identifiants des extraits retrouvés.*

1. **User prompt** : l'utilisateur formule une question et demande de citer les sources.
2. **Retriever** : il recherche dans la base de connaissances et sélectionne les passages Top-K pertinents.
3. **Augmentation et génération** : le contexte récupéré et les identifiants de sources sont ajoutés au prompt transmis au LLM.
4. **Réponse avec citations** : le LLM rédige une réponse fondée sur le contexte. L'application vérifie que les citations renvoient à des extraits effectivement récupérés et que ceux-ci étayent les affirmations. Si les sources sont insuffisantes, le système s'abstient.

!!! important "Une citation n'est pas une preuve automatique"
    Le LLM peut mal interpréter un extrait ou citer une source qui n'étaye pas l'affirmation. Évaluez séparément la pertinence du retrieval, la fidélité de la réponse et la validité des citations.

## 2. Indexation et réponse

### Deux phases à ne pas confondre

**Avant les questions : l'indexation.** L'application prépare les documents, les découpe en extraits (chunks), transforme chaque extrait en vecteur (embedding) et conserve ces vecteurs avec leurs textes et leurs sources dans une base.

**À chaque question : la recherche puis la génération.** L'application calcule un embedding de la question, retrouve les extraits les plus proches, construit le contexte et demande au LLM de répondre en s'appuyant sur ces extraits.

### Exemple suivi tout au long du chapitre

| Étape | Exemple |
|---|---|
| Corpus | Documents fictifs sur billets, remboursements et bagages |
| Chunk | Un passage consacré au remboursement |
| Embedding | Une liste de nombres représentant ce passage |
| Recherche | Les extraits proches de la question |
| Contexte | Extraits sélectionnés avec identifiants de sources |
| Réponse | Reformulation fondée sur ces extraits |

La base vectorielle sert à retrouver des textes ; le LLM sert à formuler une réponse. Les deux composants ne remplissent pas la même fonction. En l'absence de passage suffisant, le système doit pouvoir s'abstenir.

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
