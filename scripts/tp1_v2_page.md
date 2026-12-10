# TP1 — Rail Intelligence | Data Engineering

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 01 / LABORATOIRE COMMUN · 75 MINUTES</p>

<p class="de-title">De la donnée brute au pipeline exploitable</p>

<p class="de-lead">Votre mission : préparer un export ferroviaire simulé pour prédire le retard à l'arrivée, 30 minutes avant le départ prévu.</p>

<div class="de-hero-steps"><span><b>10 300</b> Lignes brutes</span><span><b>25</b> Variables</span><span><b>11</b> Exercices à compléter</span><span><b>27</b> Contrôles automatiques</span></div>

</div>

!!! info "Contexte et objectif"
    Vous intervenez en tant que data engineer sur un export contenant des données imparfaites : météo, trafic, réservations, horaires et résultats ferroviaires. Les trajets et mesures sont entièrement synthétiques, non issus de la SNCF. Les noms de gares correspondent à des lieux réels. Le TP prépare les données pour le Machine Learning du TP2 ; aucun entraînement de modèle n'est exigé ici. Rail Intelligence est un TP commun : votre projet personnel en binôme est distinct.

## 1. Télécharger le TP1

[ Télécharger le dossier étudiant complet (.zip)](../../assets/downloads/jour-01/tp1/TP1_Rail_Intelligence_75min_Etudiant.zip){ .md-button .md-button--primary download="TP1_Rail_Intelligence_75min_Etudiant.zip" }

Le ZIP est la méthode recommandée : il contient le notebook, le CSV, le dictionnaire, les deux fichiers d'autocorrection, les dépendances et la notice. Décompressez l'ensemble dans un même dossier. Les téléchargements séparés sont également disponibles.

| Fichier | Utilité |
|---|---|
| [TP1_Rail_Intelligence.ipynb](../../assets/downloads/jour-01/tp1/TP1_Rail_Intelligence.ipynb){ download="TP1_Rail_Intelligence.ipynb" } | Notebook guidé (71 cellules), 11 exercices à compléter, retours immédiats |
| [railway_raw.csv](../../assets/downloads/jour-01/tp1/railway_raw.csv){ download="railway_raw.csv" } | Export brut, 10 300 lignes et 25 variables |
| [autocorrection.py](../../assets/downloads/jour-01/tp1/autocorrection.py){ download="autocorrection.py" } | Vérificateur intégré au notebook |
| [controles.json](../../assets/downloads/jour-01/tp1/controles.json){ download="controles.json" } | Empreintes et paramètres de contrôle |
| [dictionnaire.txt](../../assets/downloads/jour-01/tp1/dictionnaire.txt){ download="dictionnaire.txt" } | Contrat métier des 25 variables (texte) |
| [requirements.txt](../../assets/downloads/jour-01/tp1/requirements.txt){ download="requirements.txt" } | Dépendances Python |
| [LISEZ_MOI.txt](../../assets/downloads/jour-01/tp1/LISEZ_MOI.txt){ download="LISEZ_MOI.txt" } | Instructions de démarrage |

## 2. Démarrer le notebook

Python 3.10+ est nécessaire. Installez les dépendances avant le cours dans le dossier décompressé.

```bash
python -m pip install -r requirements.txt
jupyter lab
```

Ouvrez TP1_Rail_Intelligence.ipynb dans JupyterLab ou VS Code. Exécutez les cellules dans l'ordre. Les 16 étapes fournies sont à exécuter telles quelles : lire la logique et observer les résultats. Complétez uniquement les 11 cellules TODO, en remplaçant raise NotImplementedError. Les 27 contrôles fournissent une validation ou une indication d'erreur. Ne modifiez pas le CSV brut, autocorrection.py ni controles.json.

## 3. Parcours guidé — 1 h 15

| Séquence | Temps | Travail en autonomie |
|---|---:|---|
| Audit | 5 min | Observer les données, identifier la cible |
| Nettoyage | 20 min | Doublon exact, catégorie, température, réservations |
| Split et EDA | 15 min | Séparation chronologique et IQR |
| Features | 5 min | Taux d'occupation |
| Imputations | 12 min | Moyenne, médiane, mode |
| Pipeline | 12 min | Fit sur train, transform sur chaque ensemble |
| Export et bilan | 6 min | Exécuter les exports et rédiger une synthèse |
| **Total** | **75 min** | **11 exercices à compléter** |

!!! tip "Le code non essentiel est déjà développé"
    Les transformations répétitives, les dates et heures, les conflits de clé, les autres valeurs invalides, les annulations, les six graphiques et les exports sont fournis. Le pipeline d'encodage et de standardisation est préconstruit : vous complétez son ajustement et sa transformation. Le but est de comprendre chaque opération, pas de réécrire toute l'infrastructure. Les contrôles et les extraits avant/après restent disponibles pour toutes les anomalies. Les temps sont indicatifs, hors installation.

### Les étapes détaillées

<div class="de-grid" markdown="1">

<div class="de-card" markdown="1">

<p class="de-kicker">01 · AUDIT</p>

### Observer les données brutes

Contrat métier, types, valeurs manquantes, doublons et anomalies de format. Conserver la source intacte.

</div>

<div class="de-card" markdown="1">

<p class="de-kicker">02 · NETTOYAGE</p>

### Traiter une anomalie à la fois

Doublons exacts et contradictoires, catégories, dates, heures, trajets incohérents, valeurs numériques invalides, réservations, cibles et annulations. Observer le tableau avant/après et conserver un journal.

</div>

<div class="de-card" markdown="1">

<p class="de-kicker">03 · SÉPARATION</p>

### Respecter le temps

Séparer chronologiquement les observations, sans apprendre de statistiques sur validation ou test.

</div>

<div class="de-card" markdown="1">

<p class="de-kicker">04 · EDA</p>

### Comprendre les distributions

Six visualisations, calcul des bornes IQR et distinction entre valeur rare plausible et erreur.

</div>

<div class="de-card" markdown="1">

<p class="de-kicker">05 · FEATURES</p>

### Construire les variables

Taux d'occupation, heures de pointe, week-end, représentations cycliques et exclusion des fuites d'information.

</div>

<div class="de-card" markdown="1">

<p class="de-kicker">06 · IMPUTATION</p>

### Choisir une stratégie adaptée

Moyenne, médiane et mode : comparer, justifier, appliquer les statistiques apprises sur train et vérifier les résultats.

</div>

<div class="de-card" markdown="1">

<p class="de-kicker">07 · PIPELINE</p>

### Automatiser les transformations

SimpleImputer, StandardScaler, OneHotEncoder et ColumnTransformer. Ajuster sur train uniquement, puis transformer les trois ensembles.

</div>

<div class="de-card" markdown="1">

<p class="de-kicker">08 · VALIDATION</p>

### Exporter et documenter

Contrôler les matrices, le préprocesseur, les graphiques et la traçabilité. Préparer les livrables et le rapport.

</div>

</div>

## 4. Règles à respecter

| Ensemble | Période | Usage |
|---|---|---|
| Train | Jusqu'au 31 mai 2025 inclus | Apprentissage des transformations |
| Validation | 1er juin – 14 septembre 2025 | Comparaison des choix au TP2 |
| Test | À partir du 15 septembre 2025 | Évaluation finale au TP2 |

Les statistiques d'imputation et de standardisation sont ajustées sur train. Les événements observés après le moment de prédiction sont interdits dans les entrées. Une annulation n'a pas de retard d'arrivée mesurable : ne pas inventer une cible. Une valeur extrême plausible ne doit pas être supprimée automatiquement.

## 5. Autocorrection et travail attendu

Les 27 étapes contrôlent notamment les transformations successives, la cohérence des données et la qualité des matrices exportées. Après une erreur, corrigez votre fonction et relancez sa cellule. Le vérificateur suit une politique de traitement prescrite : toute stratégie alternative doit être argumentée et validée par l'enseignant. Les tests ne remplacent pas l'interprétation scientifique.

### Livrables

- Notebook complété avec vos explications et résultats.
- Dossier outputs : X, y et index des trois ensembles, préprocesseur, journal des traitements, lignes exclues et figure EDA.
- Synthèse courte (5–6 lignes) : une anomalie corrigée, une valeur rare conservée, le choix des imputations, le rôle de la séparation et une observation graphique.

### Barème indicatif

| Critère | Points |
|---|---:|
| Audit et compréhension métier | 3 |
| Nettoyage et traçabilité | 5 |
| Visualisations et interprétation | 4 |
| Séparation et features | 3 |
| Pipeline et exports | 4 |
| Rapport | 1 |
| **Total** | **20** |

!!! success "La suite du TP commun"
    Les données préparées serviront à construire et comparer les modèles dans le TP2. Les données sont simulées : les résultats ne mesurent pas la performance réelle d'un service ferroviaire.

[Revoir le nettoyage](../01-data-engineering/nettoyage.md){ .md-button }

[Continuer → Machine Learning](../02-machine-learning/index.md){ .md-button .md-button--primary }
