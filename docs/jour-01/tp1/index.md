# TP1 — Rail Intelligence : préparer les données

<div class="de-hero" markdown="1">

<p class="de-kicker">PRACTICAL LAB / TP 01 · DATA ENGINEERING</p>

<p class="de-title">De la donnée brute au pipeline exploitable</p>

<p class="de-lead">Vous êtes ingénieur Data & IA. Votre mission : livrer un jeu de données contrôlé, documenté et reproductible pour anticiper les retards ferroviaires.</p>

<div class="de-hero-steps"><span><b>01</b> Auditer</span><span><b>02</b> Visualiser</span><span><b>03</b> Transformer</span><span><b>04</b> Valider</span></div>

</div>

!!! info "Mission et objectifs"
    Ce TP mobilise l'ensemble de la [Partie 1 — Data Engineering](../01-data-engineering/index.md). À la fin, vous disposerez de matrices prêtes pour le TP2, sans entraîner encore de modèle de prédiction.

## 0. Démarrage

### 0.1 Télécharger le matériel

<div class="de-grid" markdown="1">

<div class="de-card" markdown="1">

<p class="de-kicker">DATASET / CSV</p>

### Données ferroviaires

**732 lignes brutes · 10 colonnes · 120 jours.**

[ Télécharger railway_tp1_raw.csv ↗](../../assets/downloads/jour-01/tp1/railway_tp1_raw.csv){ .md-button .md-button--primary download="railway_tp1_raw.csv" }

</div>

<div class="de-card" markdown="1">

<p class="de-kicker">WORKSPACE / NOTEBOOK</p>

### Notebook de départ

Cellules guidées et étapes à compléter.

[Télécharger TP1_Rail_Intelligence.ipynb ↗](../../assets/downloads/jour-01/tp1/TP1_Rail_Intelligence.ipynb){ .md-button download="TP1_Rail_Intelligence.ipynb" }

</div>

<div class="de-card" markdown="1">

<p class="de-kicker">QUALITY GATE / TESTS</p>

### Vérificateur automatique

Contrôle les exports sans fournir le corrigé.

[Télécharger verifier_tp1.py ↗](../../assets/downloads/jour-01/tp1/verifier_tp1.py){ .md-button download="verifier_tp1.py" }

</div>

<div class="de-card" markdown="1">

<p class="de-kicker">ENVIRONMENT / PYTHON</p>

### Dépendances

Installer les bibliothèques nécessaires au TP.

[Télécharger requirements_tp1.txt ↗](../../assets/downloads/jour-01/tp1/requirements_tp1.txt){ .md-button download="requirements_tp1.txt" }

</div>

</div>

**Données entièrement synthétiques**, générées pour ce cours. Elles ne proviennent d'aucun opérateur ferroviaire et ne permettent pas d'évaluer un système réel.

### 0.2 Préparer l'environnement

Placez les quatre fichiers dans un même dossier. Python 3.10 ou supérieur est recommandé. Vous pouvez utiliser JupyterLab, VS Code ou un script Python.

```bash
python -m pip install -r requirements_tp1.txt
jupyter lab
```

Ouvrez le notebook. Les étudiants utilisant un script Python peuvent suivre exactement les mêmes étapes.

## 1. Comprendre le problème et les données

### 1.1 Besoin métier

Prédire, avant le départ, le nombre de minutes de retard à l'arrivée. La cible historique est connue uniquement lorsque le trajet est terminé. Une seconde tâche, réservée au ML, pourrait classifier les retards strictement supérieurs à 10 minutes.

### 1.2 Dictionnaire des données

| Variable | Type logique | Signification et contrat |
|---|---|---|
| train_id | texte | identifiant du trajet simulé |
| date | date ISO | date du trajet ; du 01/01 au 30/04/2026 |
| gare | catégorie | gare de départ ; normaliser espaces et casse |
| temp | réel | température prévue, °C ; borne [-60, 60] |
| arrets | entier | nombre d'arrêts, ≥ 0 |
| hist | réel | historique de retard disponible avant départ, minutes ≥ 0 |
| niveau | catégorie | faible, moyen, fort ; alerte connue avant départ |
| heure | entier | heure prévue, de 0 à 23 |
| incident_futur | binaire | constat après départ ; **interdit comme feature** |
| retard | réel | retard constaté à l'arrivée, minutes ≥ 0 ; cible y |

### 1.3 Audit technique — Exercice 1

1. Charger le CSV dans un DataFrame `raw`. Afficher la taille, les types, les cinq premières lignes.
2. Compter les valeurs manquantes par colonne, les doublons exacts et les doublons de clé.
3. Détecter les températures impossibles, les valeurs négatives interdites et les heures hors domaine.
4. Identifier les modalités brutes de gare et niveau. Distinguer absence, incohérence et valeur rare.
5. Rédiger un tableau d'audit : anomalie, nombre de lignes ou cellules, risque, décision.

```python
import pandas as pd
raw = pd.read_csv("railway_tp1_raw.csv")
print(raw.shape)
print(raw.dtypes)
# TODO : compléter l'audit
```

!!! question "Question d'ingénieur"
    Pourquoi un nombre valide pour pandas peut-il être invalide pour le métier ? Pourquoi incident_futur ne doit-il pas être utilisé pour prédire avant le départ ?

## 2. Nettoyer sans fuite d'information — Exercice 2

### 2.1 Règles déterministes

Travaillez sur une copie de raw, sans écraser le fichier original.

- Retirer les doublons exacts ; contrôler ensuite l'unicité de train_id.
- Normaliser la gare (espaces, casse) ; convertir date avec contrôle des erreurs.
- Convertir les températures hors [-60, 60] en valeurs manquantes.
- Contrôler les domaines des autres variables.
- Retirer incident_futur du tableau de préparation.
- Ne pas supprimer un gros retard ou un historique élevé uniquement parce qu'il est rare.

### 2.2 Cas à traiter un par un

Pour chaque cas, exécutez d'abord une commande de détection, écrivez votre décision, appliquez la transformation, puis démontrez le résultat avec un contrôle avant/après. Le [chapitre de nettoyage](../01-data-engineering/nettoyage.md) fournit les exemples corrigés sur le petit jeu du cours.

| Anomalie ou situation | Décision attendue | Preuve à fournir dans le notebook |
|---|---|---|
| Doublons exacts | Retirer seulement les répétitions identiques | Nombre de lignes avant/après ; unicité de la clé |
| Gare avec casse ou espaces incohérents | Harmoniser les catégories | Modalités distinctes avant/après |
| Température hors contrat | Convertir en manquant si aucune correction fiable | Lignes signalées ; aucune température invalide restante |
| Cellules numériques manquantes | Après séparation, ajuster moyenne ou médiane sur train | Statistiques apprises et exemples imputés |
| Alerte manquante | Après séparation, ajuster le mode sur train | Catégorie apprise et résultat de transformation |
| Retard historique rare | Vérifier et documenter, conserver si plausible | Bornes IQR et observations signalées sur train |
| Incident futur | Écarter des entrées | Liste de features autorisées |
| Gare inconnue en validation ou test | Encoder sans réajuster | Vecteur produit et dimensions conservées |

Ne donnez pas seulement le code final : gardez les étapes intermédiaires et expliquez les décisions. Les statistiques apprises restent propres au TP1 ; ne recopiez pas les nombres du mini-exemple du cours.

### 2.3 Vérifications

Écrire des assertions pour la clé, la cible, les heures et les températures restantes. Justifier chaque règle dans le notebook.

!!! warning "Ne pas imputer maintenant"
    Une moyenne ou une médiane apprise sur tout le tableau utiliserait des informations de validation et de test. Séparez les données avant d'ajuster les transformations.

## 3. Séparer les données — Exercice 3

![Découpage chronologique des 720 trajets distincts](../../assets/diagrams/jour-01/tp1/split.svg){ .de-diagram }

| Ensemble | Période inclusive | Rôle |
|---|---|---|
| Train | 1 janvier – 25 mars | Apprendre les paramètres |
| Validation | 26 mars – 12 avril | Comparer les choix au TP2 |
| Test | 13 avril – 30 avril | Évaluation finale au TP2 |

Créer train, val et test. Trier chaque ensemble par date puis train_id. Contrôler l'absence de trajets communs, les dates de coupure et la somme des effectifs.

## 4. Visualisation et analyse exploratoire — Exercice 4

### 4.1 Audit des valeurs manquantes

Tracer un diagramme en barres sur le fichier brut. L'axe horizontal représente les variables, l'axe vertical le nombre de cellules absentes. Une valeur aberrante n'est pas nécessairement comptée par isna().

```python
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(8, 3))
raw.isna().sum().plot.bar(ax=ax)
ax.set(title="Valeurs manquantes brutes", ylabel="Nombre de cellules")
fig.tight_layout()
plt.show()
```

### 4.2 Distributions et relations sur train uniquement

Construire une figure en 2 × 2 contenant les quatre visualisations suivantes. Le premier graphique peut réutiliser l'audit brut ; les trois autres utilisent **uniquement le train**.

![Exemples des deux premiers graphiques, calculés sur le jeu synthétique](../../assets/diagrams/jour-01/tp1/eda.svg){ .de-diagram }

| Graphique | Variable(s) | Question à analyser |
|---|---|---|
| Barres | Valeurs manquantes brutes | Quelles variables sont incomplètes ? |
| Histogramme | retard (train) | Les retards sont-ils concentrés ou dispersés ? |
| Boîte à moustaches | retard selon niveau (train) | Les distributions diffèrent-elles ? |
| Nuage de points | hist et retard (train) | Existe-t-il une tendance ? Quelle dispersion ? |

**Indications :** `ax.hist()`, `DataFrame.boxplot()`, `ax.scatter()`. Utilisez `train["hist"]` et non `train.hist` : ce dernier désigne une méthode pandas. Les observations dont une variable est manquante peuvent être exclues d'un graphique, à condition de le signaler.

Enregistrer la figure sous `outputs/eda.png`, avec titres, axes et unités. Rédiger au moins quatre observations argumentées. Pour le nuage, ne pas confondre corrélation et causalité.

### 4.3 Aller plus loin (facultatif)

Étudier une matrice de corrélation numérique sur train, comparer moyenne et médiane de hist, et observer la proportion de retards > 10 minutes. Ne pas utiliser validation ou test pour sélectionner les features.

## 5. Construire les features — Exercice 5

### 5.1 Feature engineering

Créer pointe : 1 pour les heures 7–9 h ou 17–19 h, bornes incluses ; 0 sinon. Appliquer la même règle aux trois ensembles.

### 5.2 Séparer entrées et cible

```python
features = ["temp", "hist", "arrets", "gare", "niveau", "pointe"]
# X : les six colonnes ci-dessus ; y : retard
```

Les identifiants et dates restent dans un fichier de traçabilité, pas dans X. Ne pas inclure retard ni incident_futur dans les entrées.

## 6. Créer le pipeline — Exercice 6

![Architecture du préprocesseur et séparation de la cible](../../assets/diagrams/jour-01/tp1/preprocessing.svg){ .de-diagram }

### 6.1 Définir les transformations

| Branche | Colonnes | Transformations |
|---|---|---|
| Numérique A | temp | SimpleImputer(mean) → StandardScaler |
| Numérique B | hist, arrets | SimpleImputer(median) → StandardScaler |
| Catégorielle | gare, niveau | SimpleImputer(most_frequent) → OneHotEncoder |
| Déterministe | pointe | passthrough |

Utiliser Pipeline et ColumnTransformer. Pour obtenir un résultat comparable au vérificateur : `OneHotEncoder(handle_unknown="ignore", sparse_output=False)` et `verbose_feature_names_out=False`. Respecter l'ordre des branches.

### 6.2 Ajuster et transformer

Ajuster le préprocesseur sur train uniquement. Transformer ensuite train, val et test avec le même objet. Créer les DataFrames numériques en utilisant les noms de colonnes retournés par `get_feature_names_out()`.

### 6.3 Cas de robustesse

Une gare absente de train peut apparaître plus tard. Testez le comportement de la branche gare pour une catégorie inconnue. Pourquoi l'encodeur ne doit-il pas être réajusté sur ce nouveau trajet ?

!!! tip "Contrat de sortie"
    Les noms attendus, dans cet ordre, sont : temp, hist, arrets, gare_Laval, gare_Nantes, gare_Rennes, niveau_faible, niveau_fort, niveau_moyen, pointe. Les colonnes de gare inconnue valent toutes zéro dans cette branche.

## 7. Tests et export — Exercice 7

### 7.1 Écrire vos propres tests

- Dimensions et ordre des colonnes identiques entre ensembles.
- Aucune valeur NaN ou infinie dans X.
- Aucune cible ou information future dans X.
- Moyenne proche de 0 et écart-type population proche de 1 pour les trois colonnes numériques de train.
- Cohérence entre X, y et la table de traçabilité.
- Une deuxième application de transform sur les mêmes données donne le même résultat.

### 7.2 Exporter les livrables

Créer le dossier outputs. Exporter chaque CSV avec index=False. Conserver les identifiants et la date dans un fichier séparé, dans le même ordre de lignes que X et y.

```text
outputs/
├── X_train.csv
├── X_val.csv
├── X_test.csv
├── y_train.csv
├── y_val.csv
├── y_test.csv
├── index_train.csv
├── index_val.csv
├── index_test.csv
├── preprocessor.joblib
└── eda.png
```

Les fichiers y contiennent uniquement la colonne retard. Les fichiers index contiennent train_id puis date. Sauvegarder le préprocesseur ajusté avec joblib.dump. Ne chargez jamais un fichier joblib de provenance inconnue.

### 7.3 Lancer le vérificateur

```bash
python verifier_tp1.py railway_tp1_raw.csv outputs
```

Le vérificateur contrôle les dimensions, les identifiants, les dates, les cibles, les valeurs numériques finies, le codage catégoriel, pointe et les statistiques de train. Il vérifie la présence du préprocesseur et de la figure sans désérialiser de fichier potentiellement dangereux.

Il ne prouve pas à lui seul l'absence de toutes les fuites : votre code, votre démarche et vos graphiques doivent être examinés.

## 8. Rapport et critères de réussite

Remettre le notebook complété, le dossier outputs et une synthèse courte répondant aux questions suivantes : quelles anomalies ? Pourquoi ces transformations ? Quelles conclusions des visualisations ? Comment la fuite d'information est-elle évitée ? Quelles limites et améliorations avant déploiement ?

| Critère formatif | Points proposés |
|---|---:|
| Audit et contrat des données | 4 |
| Nettoyage et traçabilité | 4 |
| Visualisations et interprétation | 4 |
| Séparation, features et pipeline | 5 |
| Tests, exports, synthèse | 3 |
| **Total** | **20** |

Ce barème est indicatif, non certifiant. Il doit être validé avec l'équipe pédagogique avant utilisation officielle.

!!! success "Objectif atteint"
    Vous avez préparé une chaîne de données reproductible. Les trois matrices serviront à comparer des modèles dans le TP2. Aucun score prédictif n'est exigé ici.

[Continuer → Machine Learning](../02-machine-learning/index.md){ .md-button .md-button--primary }
