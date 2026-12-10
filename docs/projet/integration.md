# Jalon 2 — Concevoir l'intégration intelligente

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PROJET PERSONNEL · B4C9</p>

<p class="de-title">Du notebook à un contrat applicatif</p>

<p class="de-lead">Définir la fonctionnalité à intégrer dans votre propre application.</p>

</div>

## 1. Repartir du modèle du Jour 1

Votre binôme a défini un besoin, sélectionné ses données et expérimenté un modèle. Déterminez ce que l'utilisateur doit saisir, ce que le modèle doit produire et comment l'application interprète ce résultat. Le pipeline de préparation des données doit être réutilisé à l'inférence.

## 2. Choisir la bonne brique

| Besoin | Brique pertinente |
|---|---|
| Prédire une valeur ou une classe | Modèle ML du projet |
| Reformuler ou produire un texte | LLM, si utile |
| Répondre à partir de documents | RAG si le corpus existe et est autorisé |
| Déclencher une action contrôlée | Function Calling si nécessaire |

N'ajoutez pas de LLM ou de RAG uniquement pour utiliser une technologie. Une application prédictive bien intégrée est pertinente si elle répond au besoin et démontre les compétences demandées.

## 3. Contrat d'entrée et de sortie



```json
{"input":{"feature_1":1.2,"feature_2":"exemple"},"output":{"prediction":2.4,"model_version":"v1","limites":"exemple de format"}}
```


Adaptez les champs, types et contraintes à votre modèle. Définissez aussi les erreurs : champ absent, entrée hors domaine, modèle indisponible. Ne présentez pas un exemple de JSON comme un résultat réellement mesuré.

## 4. Prototype minimal



```mermaid
graph LR
    A[Utilisateur] --> B[Interface]
    B --> C[Backend : validation]
    C --> D[Préprocesseur et modèle]
    D --> E[Résultat typé]
    E --> B
```


Implémentez une fonction d'inférence testable qui prend une entrée validée et retourne un résultat structuré. Si vous ajoutez un RAG, documentez les sources, définissez des questions attendues et des cas sans réponse. Si vous utilisez une API distante, utilisez une clé côté serveur et des données autorisées.

## 5. Travail à conserver

- Architecture et scénario utilisateur.
- Contrat JSON d'entrée, de sortie et d'erreur.
- Fonction d'inférence ou prototype de la brique générative.
- Exemples de tests et limites identifiées.
- Décisions sur les données, les coûts et la confidentialité.

[Retour au projet](index.md){ .md-button } [Consulter les livrables](livrables.md){ .md-button .md-button--primary }
