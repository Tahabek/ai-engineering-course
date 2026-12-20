# 07 · Agentic AI

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 03 / PARTIE 07 · B4C9</p>

<p class="de-title">07 · Agentic AI</p>

<p class="de-lead">Comprendre pourquoi et quand une application utilise un agent.</p>

</div>

## 1. Une situation concrète

Un voyageur demande : « Mon train risque-t-il d'être en retard et que dois-je faire ? ». Pour répondre correctement, une application peut devoir consulter une prédiction, puis une procédure. Le LLM ne connaît pas ces informations par défaut. Il doit utiliser des outils.

Un **agent IA** désigne ici un système qui utilise un modèle pour sélectionner des actions en fonction d'un objectif et des résultats observés, dans des limites définies par le développeur. Il ne faut pas confondre autonomie contrôlée et liberté d'exécuter n'importe quoi.

## 2. Chatbot, workflow ou agent ?

| Système | Qui choisit l'étape suivante ? | Exemple |
|---|---|---|
| Chatbot simple | Une requête, puis une réponse | Reformuler un texte |
| Workflow | Le programme fixe les étapes | Toujours prédire puis afficher |
| Agent | Le modèle peut sélectionner l'action suivante | Consulter un outil seulement si nécessaire |

Une application peut combiner les trois. Un workflow fixe est souvent plus simple à tester et moins coûteux qu'un agent : commencez par lui lorsque la tâche est bien définie.

![Architecture générale d'un agent](../../assets/diagrams/hd/pipeline-agent-hd.webp)

[Ouvrir le schéma en grand format ↗](../../assets/diagrams/hd/pipeline-agent-hd.webp)

*Le modèle reçoit un objectif et des observations. Le runtime valide et exécute les outils. L'état conserve les résultats.*

## 3. Parcours

<div class="de-grid" markdown="1">

<div class="de-card" markdown="1">

### 07.1 · Anatomie et boucle

Brain, outils, état, mémoire et arrêt.

[Explorer](boucle.md)

</div>

<div class="de-card" markdown="1">

### 07.2 · ReAct

Adapter l'action aux observations.

[Explorer](react.md)

</div>

<div class="de-card" markdown="1">

### 07.3 · Plan-and-Execute

Définir un plan puis vérifier les étapes.

[Explorer](plan-execute.md)

</div>

<div class="de-card" markdown="1">

### 07.4 · MCP

Connecter le host aux services et outils.

[Explorer](mcp.md)

</div>

</div>

## Vérifier sa compréhension

??? question "Faut-il un agent pour une prédiction toujours effectuée avec les mêmes entrées ?"
    Non. Une fonction ou une API classique est généralement suffisante.

[Continuer →](boucle.md){ .md-button .md-button--primary }
