# Jalon 1 — Fiche de cadrage du binôme

Le premier jalon est de choisir un projet faisable, utile et vérifiable. Avant de coder une interface complète, définissez la fonctionnalité intelligente et les données nécessaires.

## 1. Questions de cadrage

| Question | Ce que vous devez définir |
|---|---|
| Qui ? | L'utilisateur cible et son contexte |
| Pourquoi ? | Le problème et ses conséquences |
| Quoi ? | L'entrée, le résultat IA, l'action réalisée |
| Quelles données ? | Source, licence, variables, cible, quantité et limites |
| Quel modèle ? | Régression, classification ou autre approche justifiée |
| Comment mesurer ? | Baseline, métriques métier, données de validation/test |
| Quel produit ? | Interface web, API, fonctionnalité essentielle |
| Quels risques ? | Données personnelles, biais, erreurs, sécurité et usage prévu |

## 2. Fiche à remplir

Copiez ce modèle dans le README de votre projet et complétez-le en binôme.

```text
Nom du projet :
Membres du binôme :

Utilisateur cible :
Problématique :
Action que l'application doit faciliter :

Fonctionnalité IA principale :
Entrées utilisateur :
Sortie attendue :
Exemple concret d'utilisation :

Source des données et licence :
Variables disponibles :
Cible (si apprentissage supervisé) :
Anomalies ou limites prévisibles :
Plan de séparation des données :

Baseline :
Algorithmes envisagés :
Métriques et raisons de leur choix :

Interface et parcours utilisateur :
Backend et intégration du modèle :
Fonctionnalités essentielles du MVP :
Fonctionnalités facultatives :

Risques et protections :
Indicateur de valeur métier :
Répartition du travail :
```

## 3. Réaliser le premier prototype

Le minimum est une chaîne reproductible : importer les données, les qualifier, préparer la séparation, construire une baseline et expérimenter un modèle approprié. Entraînez uniquement sur train. Choisissez les métriques correspondant à l'objectif réel. Par exemple, la MAE s'exprime dans l'unité d'une cible continue ; le rappel mesure les positifs détectés dans une tâche de classification.

<div class="de-grid" markdown="1">

<div class="de-card" markdown="1">

### Indispensable

Problème clair, dataset disponible, cible ou objectif défini, métriques, premier pipeline et architecture proposée.

</div>

<div class="de-card" markdown="1">

### À éviter

Sujet trop vaste, données introuvables, utilisation de données personnelles sans justification, application décorative sans fonctionnalité IA exploitable.

</div>

</div>

## 4. Validation du sujet

Présentez votre fiche à l'enseignant. Vérifiez ensemble que les données sont accessibles légalement, que le modèle correspond au besoin et qu'une démonstration de bout en bout est réalisable. Réduisez le périmètre si nécessaire avant de développer des fonctionnalités supplémentaires.

[Retour au projet](index.md){ .md-button }

[Consulter les livrables](livrables.md){ .md-button .md-button--primary }
