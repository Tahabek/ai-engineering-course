# 10 · MLOps

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 03 / PARTIE 10 · B4C9</p>

<p class="de-title">10 · MLOps</p>

<p class="de-lead">Faire passer un modèle entraîné à un service logiciel maintenable.</p>

</div>

## 1. Pourquoi le MLOps ?

Au TP2, un modèle a été entraîné, évalué puis sauvegardé. Il reste à l'utiliser depuis une application et à vérifier qu'il fonctionne dans le temps. Le MLOps regroupe les pratiques de mise à disposition, de versionnement et de surveillance des modèles.

![Cycle de vie MLOps](../../assets/diagrams/jour-03/mlops.svg)

*Les mesures en production alimentent une analyse, puis une éventuelle amélioration validée.*

## 2. Entraînement et inférence

| Entraînement | Inférence |
|---|---|
| Apprend les paramètres | Réutilise les paramètres |
| Données train et validation | Nouvelle entrée utilisateur |
| Produit un artefact modèle | Produit une prédiction |

Un artefact est un fichier sauvegardé, par exemple un modèle joblib. Il faut aussi conserver la version des bibliothèques, le contrat des features, la version des données et les métriques. Ne chargez jamais un fichier joblib de provenance inconnue.

## 3. Les deux étapes du chapitre

<div class="de-grid" markdown="1">

<div class="de-card" markdown="1">

### 10.1 · Serving FastAPI

Requête JSON, validation, chargement, prédiction et tests.

[Explorer](serving.md)

</div>

<div class="de-card" markdown="1">

### 10.2 · Monitoring et drift

Mesurer le service et surveiller les changements.

[Explorer](monitoring.md)

</div>

</div>

## Vérifier sa compréhension

??? question "Est-il nécessaire de réentraîner un modèle à chaque requête ?"
    Non. Le service charge un modèle validé et exécute l'inférence.

[Continuer →](serving.md){ .md-button .md-button--primary }
