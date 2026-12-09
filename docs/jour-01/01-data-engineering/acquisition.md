# 01. Acquisition et sources

<div class="de-hero" markdown="1">

<p class="de-kicker">DATA ENGINEERING / 01 · ACQUISITION</p>

<p class="de-title">De la source au contrat de données</p>

<p class="de-lead">Identifier ce que l'on observe, quand l'information devient disponible et comment garantir sa provenance.</p>

<div class="de-hero-steps"><span><b>01</b> Sources</span><span><b>02</b> Schéma</span><span><b>03</b> Contrat</span><span><b>04</b> Audit</span></div>

</div>

## 1. Comprendre le rôle du Data Engineering

Le Data Engineering regroupe les méthodes qui permettent de collecter, organiser, contrôler, transformer et rendre accessibles les données. Le Machine Learning apprend ensuite à partir de ces données. Dans notre cas, l’objectif n’est pas de collecter le plus possible, mais de disposer des informations utiles **avant le départ**.

![Sources, collecte, contrat de données et tableau](../../assets/diagrams/jour-01/data/sources.svg)

## 2. Identifier les sources et les formats

| Type | Structure | Exemple ferroviaire | Outil courant |
|---|---|---|---|
| Structurées | Colonnes et types définis | Horaires, température, retard | SQL, CSV, pandas |
| Semi-structurées | Clés et champs, schéma parfois variable | Réponse JSON d’une API trafic | JSON, parseur |
| Non structurées | Pas de tableau directement exploitable | Texte d’incident, image d’une gare | NLP, vision |

### 2.1 Sources, interfaces et formats : trois notions différentes

<div class="de-recap" markdown="1">

<div markdown="1">

**Source**

L'origine de l'information : service météo, système de circulation, historique ferroviaire.

</div>

<div markdown="1">

**Interface**

La manière d'accéder à l'information : fichier, API, requête SQL ou flux d'événements.

</div>

<div markdown="1">

**Format**

La représentation échangée : CSV, JSON, Parquet ou texte.

</div>

<div markdown="1">

**Contrat**

Les propriétés que le producteur et le consommateur s'engagent à respecter.

</div>

</div>

Un CSV n’impose pas à lui seul un type fiable : le texte `850` peut être lu comme un nombre tout en étant absurde pour une température ambiante. Une API est un mode d’accès, pas un format ; elle peut retourner du JSON ou un autre format.

## 3. Définir le problème avant la collecte

- **Unité d’observation :** un trajet, identifié dans cet exemple par `train_id` et `date`.
- **Instant de prédiction :** avant le départ du train.
- **Cible y :** le retard réellement constaté à l’arrivée, en minutes.
- **Entrées X :** les informations disponibles à l’instant de prédiction.

Les identifiants servent ici à reconnaître les lignes, pas à prédire. La date sert au découpage chronologique. Les retards historiques doivent être calculés exclusivement à partir d’événements déjà terminés avant la prédiction.

### 3.1 La frontière temporelle de la prédiction

![Chronologie des observations historiques, de la prédiction avant départ et de la cible après arrivée](../../assets/diagrams/jour-01/data/availability.svg){ .de-diagram }

[Ouvrir le schéma en grand format ↗](../../assets/diagrams/jour-01/data/availability.svg)

Une variable peut être utile en apparence et pourtant interdite : si sa valeur n'existe qu'après le départ, elle n'est pas utilisable pour la décision initiale. Il faut distinguer la date de l'événement de la date à laquelle l'information devient accessible au système.

### 3.2 Granularité et jointures

Si l'historique contient une ligne par trajet mais la météo une ligne par gare et par heure, il faut joindre les tables à la bonne granularité et au bon instant. Vérifiez que la jointure ne multiplie pas les trajets. Une jointure temporelle ne doit sélectionner que des informations déjà disponibles à la date de prédiction.

## 4. Examiner le jeu de données brut

| Train | Jour (oct.) | Gare | Temp. °C | Arrêts | Hist. min | Alerte | Heure | Incident futur | Retard min |
|---|---:|---|---:|---:|---:|---|---:|---:|---:|
| T01 | 12 | Rennes | 10 | 2 | 0 | faible | 8 | 0 | 5 |
| T02 | 12 | Laval | 12 | 1 | 5 | faible | 11 | 0 | 0 |
| T02 | 12 | Laval | 12 | 1 | 5 | faible | 11 | 0 | 0 |
| T03 | 13 | Nantes | — | 3 | — | — | 18 | 1 | 20 |
| T04 | 13 | Rennes | 14 | 2 | 10 | fort | 9 | 1 | 95 |
| T05 | 14 | ` laval ` | 16 | 1 | 15 | faible | 14 | 0 | 10 |
| T06 | 14 | Nantes | 850 | 4 | 90 | moyen | 17 | 1 | 35 |
| T07 | 15 | Rennes | 15 | 2 | 8 | faible | 10 | 0 | 12 |
| T08 | 16 | Laval | 18 | 1 | 12 | moyen | 8 | 0 | 0 |

Un tiret indique une valeur absente. La colonne `incident_futur` a été introduite volontairement pour illustrer une fuite d’information. La valeur de retard 95 minutes est plausible dans ce scénario.

## 5. Formaliser le contrat et le dictionnaire de données

| Colonne | Type logique | Règle ou rôle |
|---|---|---|
| train_id, date | texte, date ISO | clé composée ; date valide |
| gare | catégorie nominale | nom normalisé |
| temp | numérique continue | °C ; intervalle pédagogique [-60, 60] |
| arrets | entier | nombre ≥ 0 |
| hist | numérique | minutes ≥ 0, historique disponible avant départ |
| niveau | catégorie ordinale | faible, moyen, fort ; connu avant départ |
| heure | entier | 0 à 23 |
| incident_futur | binaire | interdit dans les entrées |
| retard | numérique | cible historique, non disponible lors de l’inférence |

Les bornes proposées sont propres au scénario : en production, elles sont discutées avec les spécialistes du métier. Documentez aussi la source, la date d’extraction, la licence, les unités et les droits d’usage. Le RGPD impose notamment de limiter les données personnelles à ce qui est nécessaire ; ne publiez ni identifiants de voyageurs ni secrets d’API. Une pseudonymisation ne suffit pas toujours à rendre les données anonymes.

### 5.1 Contrôler le contrat à l'entrée

Un contrôle de type ne garantit pas la validité métier. Le contrat doit distinguer une erreur de schéma (colonne absente), une valeur invalide (850 °C) et une observation inhabituelle mais plausible (95 minutes de retard).

<div class="de-focus" markdown="1">

<p class="de-kicker">DÉCISION D'INGÉNIERIE</p>

**Ne pas corriger silencieusement.** Une anomalie doit être détectée, documentée et orientée vers une règle de traitement. Conserver la provenance permet de reproduire l'analyse.

</div>

## 6. Lire et contrôler les données en Python

```python
import pandas as pd

df = pd.read_csv("railway_raw_cours.csv")
print(df.shape)  # (9, 10)
print(df.dtypes)
print(df.head())
```

### 6.1 Inspecter les types et la clé

```python
print(df.columns.tolist())
print(df[["train_id", "date"]].duplicated().sum())
print(df.isna().sum())
```

Le doublon sur la clé est un signal à examiner, même si les lignes sont identiques. Ne supprimez pas encore une ligne contradictoire sans comprendre son origine.

### 6.2 Interpréter le résultat

`read_csv` lit le tableau ; `shape` indique lignes et colonnes ; `dtypes` indique les types inférés, et `head()` présente les premières lignes. Pour un grand fichier, l’aperçu ne remplace pas l’audit de l’ensemble.


### 6.3 Appliquer le contrat au fichier brut

**Cas :** vérifier qu'une température est valide, repérer un doublon et détecter les champs incomplets avant de corriger quoi que ce soit.


```python
print(df.loc[df.duplicated(keep=False), ["train_id", "date"]])
invalid = df["temp"].notna() & ~df["temp"].between(-60, 60)
print(df.loc[invalid, ["train_id", "temp"]])
print(df.loc[df.isna().any(axis=1), ["train_id", "temp", "hist", "niveau"]])
```

<div class="de-case-result" markdown="1">

<div class="de-case-before" markdown="1">

**AVANT**

Le CSV contient 9 lignes et des anomalies non traitées.

</div>

<div class="de-case-after" markdown="1">

**APRÈS / DÉCISION**

Audit : doublon T02, température 850 °C de T06, trois cellules absentes de T03. Les règles de correction sont appliquées dans le chapitre suivant.

</div>

</div>
L'audit ne modifie pas les données. [Passer à l'application des corrections](nettoyage.md).

## 7. Vérifier sa compréhension

<div class="de-recap" markdown="1">

<div markdown="1">

**À retenir**

Définir l'unité d'observation et la cible avant la collecte.

</div>

<div markdown="1">

**À vérifier**

Disponibilité temporelle, provenance, types et contraintes métier.

</div>

</div>

<form class="ae-quiz"><fieldset><legend>À quoi correspond une ligne de notre tableau ?</legend>
<label><input type="radio" name="acq1" value="0" data-explanation="Nous ne collectons pas de données de voyageurs."> Un voyageur</label>
<label><input type="radio" name="acq1" value="1" data-correct="true" data-explanation="La clé train_id + date identifie le trajet dans ce mini-jeu."> Un trajet daté</label>
<label><input type="radio" name="acq1" value="2" data-explanation="Plusieurs lignes peuvent concerner la même gare."> Une gare entière</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>

[Continuer → Exploration et nettoyage](nettoyage.md){ .md-button .md-button--primary }
