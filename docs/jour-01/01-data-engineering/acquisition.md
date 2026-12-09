# 01. Acquisition et sources

## De quoi parle-t-on ?

Le Data Engineering regroupe les méthodes qui permettent de collecter, organiser, contrôler, transformer et rendre accessibles les données. Le Machine Learning apprend ensuite à partir de ces données. Dans notre cas, l’objectif n’est pas de collecter le plus possible, mais de disposer des informations utiles **avant le départ**.

![Sources, collecte, contrat de données et tableau](../../assets/diagrams/jour-01/data/sources.svg)

## Les trois grandes formes de données

| Type | Structure | Exemple ferroviaire | Outil courant |
|---|---|---|---|
| Structurées | Colonnes et types définis | Horaires, température, retard | SQL, CSV, pandas |
| Semi-structurées | Clés et champs, schéma parfois variable | Réponse JSON d’une API trafic | JSON, parseur |
| Non structurées | Pas de tableau directement exploitable | Texte d’incident, image d’une gare | NLP, vision |

Un CSV n’impose pas à lui seul un type fiable : le texte `850` peut être lu comme un nombre tout en étant absurde pour une température ambiante. Une API est un mode d’accès, pas un format ; elle peut retourner du JSON ou un autre format.

## Définir le problème avant la collecte

- **Unité d’observation :** un trajet, identifié dans cet exemple par `train_id` et `date`.
- **Instant de prédiction :** avant le départ du train.
- **Cible y :** le retard réellement constaté à l’arrivée, en minutes.
- **Entrées X :** les informations disponibles à l’instant de prédiction.

Les identifiants servent ici à reconnaître les lignes, pas à prédire. La date sert au découpage chronologique. Les retards historiques doivent être calculés exclusivement à partir d’événements déjà terminés avant la prédiction.

## Le jeu de données brut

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

## Contrat et dictionnaire de données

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

## Lire les données en Python

```python
import pandas as pd

df = pd.read_csv("railway_raw_cours.csv")
print(df.shape)  # (9, 10)
print(df.dtypes)
print(df.head())
```

`read_csv` lit le tableau ; `shape` indique lignes et colonnes ; `dtypes` indique les types inférés, et `head()` présente les premières lignes. Pour un grand fichier, l’aperçu ne remplace pas l’audit de l’ensemble.


<form class="ae-quiz"><fieldset><legend>À quoi correspond une ligne de notre tableau ?</legend>
<label><input type="radio" name="acq1" value="0" data-explanation="Nous ne collectons pas de données de voyageurs."> Un voyageur</label>
<label><input type="radio" name="acq1" value="1" data-correct="true" data-explanation="La clé train_id + date identifie le trajet dans ce mini-jeu."> Un trajet daté</label>
<label><input type="radio" name="acq1" value="2" data-explanation="Plusieurs lignes peuvent concerner la même gare."> Une gare entière</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>

[Continuer → Exploration et nettoyage](nettoyage.md){ .md-button .md-button--primary }
