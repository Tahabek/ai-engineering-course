# TP3 — Rail Intelligence Assistant

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / LABORATOIRE COMMUN · B4C9</p>

<p class="de-title">Construire un assistant documentaire RAG</p>

<p class="de-lead">Indexez un corpus ferroviaire fictif, récupérez des extraits, composez une réponse et évaluez les résultats.</p>

</div>

## 1. Mission

L'assistant doit retrouver les informations pertinentes et conserver leurs sources. Les huit documents sont fictifs : ne les utilisez pas pour connaître les règles d'un vrai transporteur. Ce laboratoire est distinct de votre projet personnel.

![Architecture du RAG](../../assets/diagrams/jour-02/rag.svg)

### Avant de commencer

Le TP vous accompagne étape par étape. Vous n'avez pas à écrire une base vectorielle, un modèle d'embeddings ou une interface web à partir de zéro : les composants sont fournis. Les fonctions marquées TODO permettent de pratiquer les cinq opérations essentielles. Lisez leurs commentaires, puis exécutez les cellules dans l'ordre.

Le mode local par défaut utilise TF-IDF, une représentation fondée sur les mots du corpus, et restitue des extraits. Il permet de comprendre la recherche sans compte API. Le mode sémantique et la génération LLM réelle sont des extensions si les ressources nécessaires sont disponibles.

## 2. Ressources

[ Télécharger le TP3 complet (.zip)](../../assets/downloads/jour-02/tp3/TP3_Rail_Intelligence_Etudiant.zip){ .md-button .md-button--primary download="TP3_Rail_Intelligence_Etudiant.zip" }

| Fichier | Utilité |
|---|---|
| [TP3_Rail_Intelligence.ipynb](../../assets/downloads/jour-02/tp3/TP3_Rail_Intelligence.ipynb){ download="TP3_Rail_Intelligence.ipynb" } | Notebook guidé, cinq exercices à compléter |
| [corpus.json](../../assets/downloads/jour-02/tp3/corpus.json){ download="corpus.json" } | Documents fictifs |
| [questions.json](../../assets/downloads/jour-02/tp3/questions.json){ download="questions.json" } | Questions et sources attendues |
| [rail_rag.py](../../assets/downloads/jour-02/tp3/rail_rag.py){ download="rail_rag.py" } | Composants fournis |
| [requirements.txt](../../assets/downloads/jour-02/tp3/requirements.txt){ download="requirements.txt" } | Dépendances locales |
| [requirements_optionnel.txt](../../assets/downloads/jour-02/tp3/requirements_optionnel.txt){ download="requirements_optionnel.txt" } | Encodeur sémantique et API |
| [LISEZ_MOI.txt](../../assets/downloads/jour-02/tp3/LISEZ_MOI.txt){ download="LISEZ_MOI.txt" } | Démarrage et précautions |

## 3. Installation

Décompressez l'archive dans un dossier unique. Utilisez un environnement Python isolé, puis installez les dépendances.



```bash
python -m pip install -r requirements.txt
jupyter lab
```


Ouvrez le notebook. Exécutez les cellules dans l'ordre et complétez uniquement les fonctions TODO. Les visualisations et les composants d'infrastructure sont fournis.

## 4. Trois possibilités

| Mode | Comportement |
|---|---|
| Local par défaut | TF-IDF lexical + Chroma + LangChain + restitution d'extraits. Pas de LLM ni de clé. |
| Embeddings sémantiques | Encodeur multilingue Hugging Face, téléchargement initial nécessaire. |
| Génération réelle optionnelle | Réponse via OpenAI, avec contexte et références validées ; compte API et coût éventuel. |

Le mode local permet de faire le TP sans budget API ; il est une baseline de recherche, pas une génération LLM. Pour la démonstration RAG complète, l'enseignant ou les étudiants disposant d'un accès autorisé peuvent activer la génération réelle. La clé n'est jamais écrite dans le notebook.

## 5. Parcours guidé

<div class="de-grid" markdown="1">

<div class="de-card" markdown="1">

### 01 · Corpus

Observer les documents et leurs métadonnées.

[Explorer](../06-rag/pipeline.md)

</div>

<div class="de-card" markdown="1">

### 02 · Chunking

Choisir taille et recouvrement.

[Explorer](../06-rag/pipeline.md)

</div>

<div class="de-card" markdown="1">

### 03 · Embeddings

Encoder une question dans le même espace.

[Explorer](../04-generative-ai/embeddings.md)

</div>

<div class="de-card" markdown="1">

### 04 · Retrieval

Récupérer le Top-k avec Chroma.

[Explorer](../06-rag/vecteurs.md)

</div>

<div class="de-card" markdown="1">

### 05 · Contexte et orchestration

Assembler les extraits, LangChain et réponse.

[Explorer](../06-rag/orchestration.md)

</div>

<div class="de-card" markdown="1">

### 06 · Évaluation

Hit@k, cas sans réponse et limites.

[Explorer](../06-rag/evaluation.md)

</div>

</div>

Les quatre figures préprogrammées montrent les longueurs des documents, celles des chunks, les similarités des passages et Hit@k. Les contrôles individuels aident à corriger les exercices. Un résultat formellement correct ne dispense pas d'interpréter les erreurs et les citations.

[Passer au projet personnel — Jalon 2](../../projet/integration.md){ .md-button .md-button--primary }
