# Partie 1 — Data Engineering

<div class="de-hero" markdown="1">

<p class="de-kicker">DATA ENGINEERING / 01 · FOUNDATIONS</p>

<p class="de-title">La qualité des données précède l’intelligence du modèle.</p>

<p class="de-lead">Construire un jeu de données fiable, traçable et reproductible, de la source à la matrice numérique.</p>

<div class="de-hero-steps"><span><b>01</b> Acquérir</span><span><b>02</b> Nettoyer</span><span><b>03</b> Représenter</span><span><b>04</b> Industrialiser</span></div>

</div>

![Les données sont le premier pilier de l’apprentissage](../../assets/diagrams/jour-01/data/pilier-data.svg)

Dans la partie précédente, nous avons identifié les deux piliers de l’apprentissage : les données et le modèle. Imaginez un algorithme très performant entraîné avec des températures impossibles ou des informations qui ne sont connues qu’après le trajet : les résultats risquent d’être trompeurs. Avant de choisir un modèle, nous construisons donc un jeu de données fiable.

!!! info "Objectifs pédagogiques"
    Identifier les sources et les types de données, contrôler leur qualité, traiter les anomalies, transformer les variables en entrées numériques, éviter les fuites d’information et construire une préparation reproductible.

## 1. Notre mission : Rail Intelligence

Nous cherchons à prédire le retard d’un train avant son départ. Chaque ligne représente un trajet daté. Toutes les valeurs du mini-jeu de données sont fictives ; elles servent à comprendre les calculs, pas à estimer les performances de la SNCF.

![Aperçu de la transformation des neuf lignes brutes](../../assets/diagrams/jour-01/data/nettoyage.svg)

## 2. Vue d'ensemble du processus

![Cycle de préparation : sources, validation, séparation, apprentissage des transformations et matrice prête pour le modèle](../../assets/diagrams/jour-01/data/data-lifecycle.svg){ .de-diagram }

[Ouvrir le schéma en grand format ↗](../../assets/diagrams/jour-01/data/data-lifecycle.svg)

La préparation n'est pas une simple succession de commandes pandas : c'est une chaîne de décisions qui doit respecter le moment de prédiction et la séparation entre les données d'apprentissage et d'évaluation.

## 3. Explorer les quatre sous-chapitres

<div class="de-grid" markdown="1">

<div class="de-card" markdown="1">

<p class="de-kicker">CHAPITRE 01</p>

### Acquisition et sources

Du problème métier au contrat de données.

<p class="de-tags">Formats · provenance · schéma · cible</p>

[Explorer le chapitre →](acquisition.md)

</div>

<div class="de-card" markdown="1">

<p class="de-kicker">CHAPITRE 02</p>

### Exploration et nettoyage

Auditer le tableau et corriger les anomalies.

<p class="de-tags">EDA · manquants · doublons · valeurs extrêmes</p>

[Explorer le chapitre →](nettoyage.md)

</div>

<div class="de-card" markdown="1">

<p class="de-kicker">CHAPITRE 03</p>

### Représentation et features

Transformer les variables en vecteurs exploitables.

<p class="de-tags">One-hot · standardisation · feature engineering</p>

[Explorer le chapitre →](features.md)

</div>

<div class="de-card" markdown="1">

<p class="de-kicker">CHAPITRE 04</p>

### Séparation et pipelines

Garantir la reproductibilité et éviter les fuites.

<p class="de-tags">Train/val/test · fit/transform · ColumnTransformer</p>

[Explorer le chapitre →](pipelines.md)

</div>

</div>

## 4. Ce que nous allons produire

<div class="de-recap" markdown="1">

<div markdown="1">

**Un contrat de données**

Des types, unités, règles de validation et contraintes temporelles.

</div>

<div markdown="1">

**Un tableau qualifié**

Des anomalies documentées, des entrées cohérentes et des cibles séparées.

</div>

<div markdown="1">

**Un préprocesseur appris**

Une transformation ajustée sur le train, puis réutilisable en inférence.

</div>

<div markdown="1">

**Une matrice numérique**

Des variables numériques et catégorielles transformées dans un ordre stable.

</div>

</div>

## 5. Ressources à manipuler

- [Télécharger le CSV brut](../../assets/downloads/jour-01/data/railway_raw_cours.csv)
- [Ouvrir le laboratoire de nettoyage](../../assets/labs/data-cleaning.html){ .md-button .md-button--primary }
- [Télécharger le script Python complet](../../assets/downloads/jour-01/data/railway_preparation_cours.py)

## 6. Passer à la pratique

[TP1 — Rail Intelligence : jeu de données, notebook, visualisations et tests](../tp1/index.md){ .md-button .md-button--primary }

Le chapitre suivant commence par la collecte. Nous suivrons **le même tableau** jusqu’à la matrice numérique finale.

[Commencer → Acquisition et sources](acquisition.md){ .md-button .md-button--primary }
