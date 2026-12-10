# 08 · Systèmes multi-agents

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 03 / PARTIE 08 · B4C9</p>

<p class="de-title">08 · Systèmes multi-agents</p>

<p class="de-lead">Comprendre quand la spécialisation de plusieurs agents est pertinente.</p>

</div>

## 1. Un agent unique ou plusieurs ?

Imaginez une application qui doit estimer un retard, retrouver une procédure documentaire et vérifier la cohérence de la réponse. Un agent unique peut utiliser plusieurs outils. Un système multi-agents peut aussi répartir le travail entre agents ayant des missions distinctes.

Un agent spécialisé dispose d'un objectif, d'un contexte et d'outils adaptés. Une simple collection de fonctions Python n'est pas automatiquement un système multi-agents ; le rôle de décision du modèle compte.

### Schéma de référence publié

<div style="background:#fff;border:1px solid #d5dce5;border-radius:10px;padding:12px;margin:12px 0;text-align:center;">
<a href="https://github.com/langchain-ai/langgraph-supervisor-py" target="_blank" rel="noopener noreferrer"><img src="https://raw.githubusercontent.com/langchain-ai/langgraph-supervisor-py/main/static/img/supervisor.png" alt="Figure LangGraph : superviseur, agents spécialisés, délégation et retour du résultat" style="display:block;max-width:100%;height:auto;margin:auto;" loading="lazy" referrerpolicy="no-referrer"></a>
</div>

*Source : LangChain, Inc., LangGraph Multi-Agent Supervisor, illustration du dépôt MIT (architecture de référence ; dépôt archivé en 2026). [Consulter la publication originale](https://github.com/langchain-ai/langgraph-supervisor-py) · [Ouvrir l'image originale](https://raw.githubusercontent.com/langchain-ai/langgraph-supervisor-py/main/static/img/supervisor.png).*

**Comment lire le schéma ?** À gauche, le superviseur est relié à deux spécialistes, recherche et calcul. À droite, le superviseur transmet une tâche à un agent (handoff), puis récupère son résultat (agent output). Le zoom montre qu'un spécialiste peut lui-même utiliser un LLM et des outils. Le schéma illustre le pattern, pas une obligation d'utiliser cette ancienne bibliothèque.

## 2. Pattern 3 — Supervisor / Orchestrator-Workers

Un superviseur reçoit la demande, choisit les spécialistes, valide les résultats et construit la synthèse. Les tâches indépendantes peuvent parfois être parallélisées ; les dépendances imposent un ordre.

Avantage : séparation des responsabilités. Inconvénient : plus d'appels de modèles, de latence, de coûts et de risques de coordination. Il faut vérifier que cette complexité apporte un bénéfice mesurable.

## Vérifier sa compréhension

??? question "Faut-il plusieurs agents pour utiliser plusieurs outils ?"
    Non. Un seul agent peut appeler plusieurs outils. Ajoutez des spécialistes seulement si la séparation des missions est utile.

[Étudier le superviseur](orchestration.md){ .md-button .md-button--primary }

