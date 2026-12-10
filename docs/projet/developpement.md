# Jalon 3 — Construire et tester l'application

<div class="de-hero" markdown="1">

<p class="de-kicker">PROJET PERSONNEL / JALON 3 · B4C9</p>

<p class="de-title">Un premier produit fonctionnel</p>

<p class="de-lead">Connecter votre modèle, réaliser une interface et démontrer un scénario de bout en bout.</p>

</div>

## 1. Repartir du contrat du Jalon 2

Chaque binôme conserve son propre sujet. Reprenez votre modèle, le préprocesseur d'origine et le contrat d'entrée/sortie. Si l'application nécessite un LLM, un RAG ou un agent, ajoutez uniquement la brique qui répond à votre besoin.

## 2. Architecture minimale

```mermaid
graph LR
    A[Utilisateur] --> B[Interface]
    B --> C[Backend : validation]
    C --> D[Prétraitement]
    D --> E[Modèle]
    E --> F[Résultat JSON]
    F --> B
    C --> G[Tests et mesures]
```

Dans un projet réel, le frontend fournit des données métier brutes ; le backend construit les features et réutilise le préprocesseur entraîné sur train. Le TP4 utilise des features déjà préparées seulement pour isoler le serving.

## 3. Construire le MVP

| Étape | Résultat attendu |
|---|---|
| API ou service | Une entrée valide donne un résultat du modèle |
| Frontend | Un utilisateur peut saisir ou sélectionner une entrée |
| Intégration | La prédiction est affichée avec son sens et ses limites |
| Tests | Au moins un cas nominal et des entrées invalides |
| Version | Modèle, dépendances et contrat identifiables |
| Monitoring | Mesures de fonctionnement, sans données sensibles |

Utiliser Copilot ou Cursor pour aider à coder est possible. Vérifiez le diff et exécutez les tests. Un agent n'est pas imposé : une application classique est préférable si elle suffit.

## 4. Préparer la démonstration

Le binôme doit pouvoir lancer son application, montrer une prédiction ou une autre fonctionnalité intelligente, expliquer l'entrée et la sortie, puis montrer ce qui se passe en cas d'erreur. Documentez les limites et les mesures réalisées.

[Retour au projet](index.md){ .md-button } [Consulter les livrables](livrables.md){ .md-button .md-button--primary }
