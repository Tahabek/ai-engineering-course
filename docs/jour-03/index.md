# Jour 3 — Agentic AI & MLOps

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 03 / PARCOURS · B4C9</p>

<p class="de-title">Des modèles aux systèmes intelligents</p>

<p class="de-lead">Comprendre les agents, choisir une architecture simple et servir un modèle dans une application.</p>

</div>


## 1. Où en sommes-nous ?

Au Jour 1, vous avez entraîné un modèle prédictif ; au Jour 2, vous avez étudié les LLM, le Function Calling et le RAG. Aujourd'hui, nous relions ces briques. Un assistant peut demander une prédiction à un outil plutôt que d'inventer une valeur.

| Besoin | Brique | Résultat |
|---|---|---|
| Choisir une action selon un résultat | Agent | Boucle contrôlée |
| Organiser plusieurs tâches | Planification ou superviseur | Étapes et résultats |
| Développer plus efficacement | Assistant de code | Code proposé puis testé |
| Rendre le modèle accessible | FastAPI | Service JSON |
| Maintenir le service | MLOps | Versions, mesures, alertes |

## 2. Parcours essentiel

<div class="de-grid" markdown="1">

<div class="de-card" markdown="1">

### 07 · Agentic AI

Anatomie, boucle, ReAct, planification-exécution et MCP.

[Explorer](07-agentic-ai/index.md)

</div>

<div class="de-card" markdown="1">

### 08 · Multi-agents

Superviseur et agents spécialisés, choix des patterns.

[Explorer](08-multi-agents/index.md)

</div>

<div class="de-card" markdown="1">

### 09 · Développement assisté

Copilot, Cursor, tests et revue.

[Explorer](09-ai-assisted-dev/index.md)

</div>

<div class="de-card" markdown="1">

### 10 · MLOps

Serving, monitoring et drift.

[Explorer](10-mlops/index.md)

</div>

<div class="de-card" markdown="1">

### TP4 · Rail Intelligence

Exposer le modèle du TP2, tester son API et appeler un outil.

[Explorer](tp4/index.md)

</div>

<div class="de-card" markdown="1">

### Projet personnel · Jalon 3

Connecter le modèle, construire l'interface et tester.

[Explorer](../projet/developpement.md)

</div>

</div>

!!! tip "Une initiation, pas un catalogue de frameworks"
    Trois patterns complémentaires suffisent pour apprendre à choisir une architecture. Les simulations Python expliquent les mécanismes sans clé API ; elles ne sont pas des LLM autonomes. Les extensions réelles sont signalées. Les exemples sont commentés et les sorties locales sont produites pendant la compilation.

[Commencer →](07-agentic-ai/index.md){ .md-button .md-button--primary }
