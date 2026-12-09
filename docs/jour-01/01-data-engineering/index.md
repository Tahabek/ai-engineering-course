# Partie 1 — Data Engineering

<div class="course-hero ae-day ae-day-1">
<p class="course-kicker">JOUR 01 · PARTIE 01 · B4C9</p>
<p class="course-heading">Transformer des données brutes en données exploitables</p>
<p>Collecter → explorer → contrôler → représenter → préparer.</p>
</div>

![Les données sont le premier pilier de l’apprentissage](../../assets/diagrams/jour-01/data/pilier-data.svg)

Dans la partie précédente, nous avons identifié les deux piliers de l’apprentissage : les données et le modèle. Imaginez un algorithme très performant entraîné avec des températures impossibles ou des informations qui ne sont connues qu’après le trajet : les résultats risquent d’être trompeurs. Avant de choisir un modèle, nous construisons donc un jeu de données fiable.

!!! info "Objectifs pédagogiques"
    Identifier les sources et les types de données, contrôler leur qualité, traiter les anomalies, transformer les variables en entrées numériques, éviter les fuites d’information et construire une préparation reproductible.

## Notre mission : Rail Intelligence

Nous cherchons à prédire le retard d’un train avant son départ. Chaque ligne représente un trajet daté. Toutes les valeurs du mini-jeu de données sont fictives ; elles servent à comprendre les calculs, pas à estimer les performances de la SNCF.

![Aperçu de la transformation des neuf lignes brutes](../../assets/diagrams/jour-01/data/nettoyage.svg)

## Parcours

<div class="grid cards ae-steps" markdown>

-   **01 · [Acquisition et sources](acquisition.md)**

    Formats, schéma, provenance, cible et qualité.

-   **02 · [Exploration et nettoyage](nettoyage.md)**

    EDA, doublons, manquants, anomalies, imputation.

-   **03 · [Représentation et features](features.md)**

    Encodage, mise à l’échelle et création de variables.

-   **04 · [Séparation et pipelines](pipelines.md)**

    Fuite d’information, découpage temporel, fit/transform et ColumnTransformer.

</div>

## Ressources à manipuler

- [Télécharger le CSV brut](../../assets/downloads/jour-01/data/railway_raw_cours.csv)
- [Ouvrir le laboratoire de nettoyage](../../assets/labs/data-cleaning.html){ .md-button .md-button--primary }
- [Télécharger le script Python complet](../../assets/downloads/jour-01/data/railway_preparation_cours.py)

Le chapitre suivant commence par la collecte. Nous suivrons **le même tableau** jusqu’à la matrice numérique finale.

[Commencer → Acquisition et sources](acquisition.md){ .md-button .md-button--primary }
