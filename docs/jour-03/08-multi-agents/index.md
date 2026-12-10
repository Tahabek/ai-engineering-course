# 08 · Systèmes multi-agents

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 03 / PARTIE 08 · B4C9</p>

<p class="de-title">08 · Systèmes multi-agents</p>

<p class="de-lead">Comprendre quand la spécialisation de plusieurs agents est pertinente.</p>

</div>

## 1. Un agent unique ou plusieurs ?

Imaginez une application qui doit estimer un retard, retrouver une procédure documentaire et vérifier la cohérence de la réponse. Un agent unique peut utiliser plusieurs outils. Un système multi-agents peut aussi répartir le travail entre agents ayant des missions distinctes.

Un agent spécialisé dispose d'un objectif, d'un contexte et d'outils adaptés. Une simple collection de fonctions Python n'est pas automatiquement un système multi-agents ; le rôle de décision du modèle compte.

![Architecture superviseur et spécialistes](../../assets/diagrams/jour-03/superviseur.svg)

*Le superviseur distribue les missions puis rassemble les résultats. Chaque spécialiste doit avoir un contrat clair.*

## 2. Pattern 3 — Supervisor / Orchestrator-Workers

Un superviseur reçoit la demande, choisit les spécialistes, valide les résultats et construit la synthèse. Les tâches indépendantes peuvent parfois être parallélisées ; les dépendances imposent un ordre.

Avantage : séparation des responsabilités. Inconvénient : plus d'appels de modèles, de latence, de coûts et de risques de coordination. Il faut vérifier que cette complexité apporte un bénéfice mesurable.

## Vérifier sa compréhension

??? question "Faut-il plusieurs agents pour utiliser plusieurs outils ?"
    Non. Un seul agent peut appeler plusieurs outils. Ajoutez des spécialistes seulement si la séparation des missions est utile.

[Étudier le superviseur](orchestration.md){ .md-button .md-button--primary }

