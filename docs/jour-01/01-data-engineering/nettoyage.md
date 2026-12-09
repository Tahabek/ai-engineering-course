# 02. Exploration et nettoyage

<div class="de-hero" markdown="1">

<p class="de-kicker">DATA ENGINEERING / 02 · DATA QUALITY</p>

<p class="de-title">Comprendre les anomalies avant de les corriger</p>

<p class="de-lead">Explorer les données, distinguer les erreurs des situations rares et apprendre les statistiques sans fuite.</p>

<div class="de-hero-steps"><span><b>01</b> Auditer</span><span><b>02</b> Corriger</span><span><b>03</b> Séparer</span><span><b>04</b> Imputer</span></div>

</div>

## 1. Comprendre avant de corriger : EDA

L’EDA (Exploratory Data Analysis) consiste à découvrir les caractéristiques des données. On examine la structure, les valeurs absentes, les doublons, les distributions et les relations entre variables. On commence par un audit technique ; les analyses qui orientent le choix du modèle se feront ensuite sur l’entraînement uniquement.

```python
import pandas as pd
df = pd.read_csv("railway_raw_cours.csv")
print(df.shape)
print(df.isna().sum())
print(df.duplicated().sum())
print(df.describe(include="all"))
```

![Barres des valeurs manquantes et de la température invalide](../../assets/diagrams/jour-01/data/audit.svg)

Le fichier brut contient 9 lignes, un doublon exact et trois cellules absentes (T03). T06 contient une température de 850 °C, qui n’est pas manquante pour pandas : seul un contrôle métier la détecte.

| Dimension de qualité | Question | Exemple |
|---|---|---|
| Complétude | Des informations manquent-elles ? | T03 |
| Unicité | Un trajet est-il répété ? | T02 |
| Validité | Les valeurs respectent-elles le contrat ? | 850 °C |
| Cohérence | Les conventions sont-elles identiques ? | ` laval ` et `Laval` |
| Représentativité | Les situations importantes sont-elles couvertes ? | Trains avec gros retards |
| Actualité | La donnée était-elle connue au bon moment ? | Incident futur |

### 1.1 Audit avant / après : ce qui change réellement

![Quatre anomalies concrètes dans le fichier brut et traitement retenu, en distinguant erreurs, manquants et valeurs rares](../../assets/diagrams/jour-01/data/quality-audit.svg){ .de-diagram }

[Ouvrir le schéma en grand format ↗](../../assets/diagrams/jour-01/data/quality-audit.svg)

### 1.2 Choisir l'action adaptée

Une anomalie signalée ne dicte pas automatiquement une correction. On peut normaliser une convention, exclure un champ inutilisable, convertir une valeur invalide en manquant, ou demander une vérification métier.

## 2. Corriger les anomalies une par une

### 2.0 Tableau de départ

Nous allons suivre **le même tableau de bout en bout**. Chaque opération part de l'état précédent et produit un nouveau tableau complet. Chaque type d'anomalie possède sa propre couleur, conservée d'un tableau à l'autre pour suivre les traitements. Sur téléphone, faites défiler le tableau horizontalement pour lire toutes les colonnes.

<div class="de-color-key" aria-label="Légende des couleurs des anomalies">
<span class="de-key-duplicate"><i aria-hidden="true"></i>Doublon T02</span>
<span class="de-key-station"><i aria-hidden="true"></i>Nom de gare T05</span>
<span class="de-key-invalid"><i aria-hidden="true"></i>Température invalide T06</span>
<span class="de-key-mean"><i aria-hidden="true"></i>Température manquante / moyenne</span>
<span class="de-key-median"><i aria-hidden="true"></i>Historique manquant / médiane</span>
<span class="de-key-mode"><i aria-hidden="true"></i>Alerte manquante / mode</span>
<span class="de-key-future"><i aria-hidden="true"></i>Information future</span>
<span class="de-key-extreme"><i aria-hidden="true"></i>Valeurs extrêmes à examiner</span>
</div>

**Comment lire les tableaux :** la couleur identifie le type d'anomalie. Un contour en pointillés signale une anomalie encore à traiter ; un contour plein signale la correction de l'étape en cours. Les corrections précédentes conservent leur couleur, avec un fond plus léger. Les valeurs rares conservées sont signalées comme telles. La température invalide de T06 passe de l'orange au turquoise lorsqu'elle est imputée par la moyenne.

Téléchargez [le CSV brut du cours](../../assets/downloads/jour-01/data/railway_raw_cours.csv){ download="railway_raw_cours.csv" }.


```python
import pandas as pd
raw = pd.read_csv("railway_raw_cours.csv")
df = raw.copy()
assert df.shape == (9, 10)
print(df.to_string(index=False))
```


**Tableau 0 — Données brutes** — 9 lignes, 10 colonnes.

<div class="de-history-scroll" tabindex="0" role="region" aria-label="Tableau 0 : données après l'étape 0">
<table class="de-history-table">
<thead><tr><th scope="col">Train</th><th scope="col">Date</th><th scope="col">Gare</th><th scope="col">Temp. °C</th><th scope="col">Arrêts</th><th scope="col">Hist. min</th><th scope="col">Alerte</th><th scope="col">Heure</th><th scope="col" class="de-cell-future de-pending">Incident futur</th><th scope="col">Retard min</th></tr></thead>
<tbody>
<tr><th scope="row">T01</th><td>2026-10-12</td><td>Rennes</td><td>10</td><td>2</td><td>0</td><td>faible</td><td>8</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>5</td></tr>
<tr><th scope="row" class="de-cell-duplicate de-pending" title="Doublon T02: À traiter / examiner">T02</th><td>2026-10-12</td><td>Laval</td><td>12</td><td>1</td><td>5</td><td>faible</td><td>11</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>0</td></tr>
<tr><th scope="row" class="de-cell-duplicate de-pending" title="Doublon T02: À traiter / examiner">T02</th><td>2026-10-12</td><td>Laval</td><td>12</td><td>1</td><td>5</td><td>faible</td><td>11</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>0</td></tr>
<tr><th scope="row">T03</th><td>2026-10-13</td><td>Nantes</td><td class="de-cell-mean de-pending" title="Température manquante / moyenne: À traiter / examiner">—</td><td>3</td><td class="de-cell-median de-pending" title="Historique manquant / médiane: À traiter / examiner">—</td><td class="de-cell-mode de-pending" title="Alerte manquante / mode: À traiter / examiner">—</td><td>18</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">1</td><td>20</td></tr>
<tr><th scope="row">T04</th><td>2026-10-13</td><td>Rennes</td><td>14</td><td>2</td><td>10</td><td>fort</td><td>9</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">1</td><td class="de-cell-extreme de-pending" title="Valeurs extrêmes à examiner: À traiter / examiner">95</td></tr>
<tr><th scope="row">T05</th><td>2026-10-14</td><td class="de-cell-station de-pending" title="Nom de gare T05: À traiter / examiner"><code> laval </code></td><td>16</td><td>1</td><td>15</td><td>faible</td><td>14</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>10</td></tr>
<tr><th scope="row">T06</th><td>2026-10-14</td><td>Nantes</td><td class="de-cell-invalid de-pending" title="Température invalide T06: À traiter / examiner">850</td><td>4</td><td class="de-cell-extreme de-pending" title="Valeurs extrêmes à examiner: À traiter / examiner">90</td><td>moyen</td><td>17</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">1</td><td>35</td></tr>
<tr><th scope="row">T07</th><td>2026-10-15</td><td>Rennes</td><td>15</td><td>2</td><td>8</td><td>faible</td><td>10</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>12</td></tr>
<tr><th scope="row">T08</th><td>2026-10-16</td><td>Laval</td><td>18</td><td>1</td><td>12</td><td>moyen</td><td>8</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>0</td></tr>
</tbody></table>
</div>

*Les cellules colorées attirent l’attention sur les anomalies ou valeurs à examiner. — = valeur absente ; 0 est une valeur réelle. La date et l'identifiant restent visibles.*


### 2.1 Anomalie 1 — Le doublon T02

**Comprendre.** Un doublon exact donne un poids artificiel au trajet répété.

**Détecter.**


```python
print(df.loc[df.duplicated(keep=False)])
print(df.duplicated().sum())  # 1
```

**Choisir la solution.** Supprimer la répétition exacte. Si deux lignes ont la même clé mais des valeurs contradictoires, vérifier leur provenance plutôt que supprimer arbitrairement l'une d'elles.

**Appliquer, vérifier et afficher.**


```python
df = df.drop_duplicates().copy()
assert not df.duplicated(["train_id", "date"]).any()
print(df.to_string(index=False))
```


**Tableau 1 — Après suppression du doublon** — 8 lignes, 10 colonnes.

<div class="de-history-scroll" tabindex="0" role="region" aria-label="Tableau 1 : données après l'étape 1">
<table class="de-history-table">
<thead><tr><th scope="col">Train</th><th scope="col">Date</th><th scope="col">Gare</th><th scope="col">Temp. °C</th><th scope="col">Arrêts</th><th scope="col">Hist. min</th><th scope="col">Alerte</th><th scope="col">Heure</th><th scope="col" class="de-cell-future de-pending">Incident futur</th><th scope="col">Retard min</th></tr></thead>
<tbody>
<tr><th scope="row">T01</th><td>2026-10-12</td><td>Rennes</td><td>10</td><td>2</td><td>0</td><td>faible</td><td>8</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>5</td></tr>
<tr><th scope="row" class="de-cell-duplicate de-active" title="Doublon T02: Traitement de cette étape">T02</th><td>2026-10-12</td><td>Laval</td><td>12</td><td>1</td><td>5</td><td>faible</td><td>11</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>0</td></tr>
<tr><th scope="row">T03</th><td>2026-10-13</td><td>Nantes</td><td class="de-cell-mean de-pending" title="Température manquante / moyenne: À traiter / examiner">—</td><td>3</td><td class="de-cell-median de-pending" title="Historique manquant / médiane: À traiter / examiner">—</td><td class="de-cell-mode de-pending" title="Alerte manquante / mode: À traiter / examiner">—</td><td>18</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">1</td><td>20</td></tr>
<tr><th scope="row">T04</th><td>2026-10-13</td><td>Rennes</td><td>14</td><td>2</td><td>10</td><td>fort</td><td>9</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">1</td><td class="de-cell-extreme de-pending" title="Valeurs extrêmes à examiner: À traiter / examiner">95</td></tr>
<tr><th scope="row">T05</th><td>2026-10-14</td><td class="de-cell-station de-pending" title="Nom de gare T05: À traiter / examiner"><code> laval </code></td><td>16</td><td>1</td><td>15</td><td>faible</td><td>14</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>10</td></tr>
<tr><th scope="row">T06</th><td>2026-10-14</td><td>Nantes</td><td class="de-cell-invalid de-pending" title="Température invalide T06: À traiter / examiner">850</td><td>4</td><td class="de-cell-extreme de-pending" title="Valeurs extrêmes à examiner: À traiter / examiner">90</td><td>moyen</td><td>17</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">1</td><td>35</td></tr>
<tr><th scope="row">T07</th><td>2026-10-15</td><td>Rennes</td><td>15</td><td>2</td><td>8</td><td>faible</td><td>10</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>12</td></tr>
<tr><th scope="row">T08</th><td>2026-10-16</td><td>Laval</td><td>18</td><td>1</td><td>12</td><td>moyen</td><td>8</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>0</td></tr>
</tbody></table>
</div>

<p class="de-action-note de-key-duplicate"><i aria-hidden="true"></i>Doublon retiré : une seule ligne T02 subsiste.</p>

*T02 n’apparaît plus qu’une fois. Toutes les autres anomalies sont encore présentes.*


### 2.2 Anomalie 2 — La gare de T05

**Comprendre.** Les espaces et la casse créent une catégorie artificielle : ` laval ` ne devrait pas être distinguée de Laval.

**Détecter.**


```python
print(df["gare"].unique())
print(df.loc[df.train_id.eq("T05"), "gare"].map(repr))
```

**Choisir la solution.** Harmoniser avec le référentiel métier. Ici, enlever les espaces aux extrémités et harmoniser la casse suffit ; pour des noms complexes, utiliser une table de correspondance validée.

**Appliquer, vérifier et afficher.**


```python
df["gare"] = df["gare"].str.strip().str.title()
assert df.loc[df.train_id.eq("T05"), "gare"].iloc[0] == "Laval"
print(df.to_string(index=False))
```


**Tableau 2 — Après harmonisation des gares** — 8 lignes, 10 colonnes.

<div class="de-history-scroll" tabindex="0" role="region" aria-label="Tableau 2 : données après l'étape 2">
<table class="de-history-table">
<thead><tr><th scope="col">Train</th><th scope="col">Date</th><th scope="col">Gare</th><th scope="col">Temp. °C</th><th scope="col">Arrêts</th><th scope="col">Hist. min</th><th scope="col">Alerte</th><th scope="col">Heure</th><th scope="col" class="de-cell-future de-pending">Incident futur</th><th scope="col">Retard min</th></tr></thead>
<tbody>
<tr><th scope="row">T01</th><td>2026-10-12</td><td>Rennes</td><td>10</td><td>2</td><td>0</td><td>faible</td><td>8</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>5</td></tr>
<tr><th scope="row" class="de-cell-duplicate de-done" title="Doublon T02: Correction précédente">T02</th><td>2026-10-12</td><td>Laval</td><td>12</td><td>1</td><td>5</td><td>faible</td><td>11</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>0</td></tr>
<tr><th scope="row">T03</th><td>2026-10-13</td><td>Nantes</td><td class="de-cell-mean de-pending" title="Température manquante / moyenne: À traiter / examiner">—</td><td>3</td><td class="de-cell-median de-pending" title="Historique manquant / médiane: À traiter / examiner">—</td><td class="de-cell-mode de-pending" title="Alerte manquante / mode: À traiter / examiner">—</td><td>18</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">1</td><td>20</td></tr>
<tr><th scope="row">T04</th><td>2026-10-13</td><td>Rennes</td><td>14</td><td>2</td><td>10</td><td>fort</td><td>9</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">1</td><td class="de-cell-extreme de-pending" title="Valeurs extrêmes à examiner: À traiter / examiner">95</td></tr>
<tr><th scope="row">T05</th><td>2026-10-14</td><td class="de-cell-station de-active" title="Nom de gare T05: Traitement de cette étape">Laval</td><td>16</td><td>1</td><td>15</td><td>faible</td><td>14</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>10</td></tr>
<tr><th scope="row">T06</th><td>2026-10-14</td><td>Nantes</td><td class="de-cell-invalid de-pending" title="Température invalide T06: À traiter / examiner">850</td><td>4</td><td class="de-cell-extreme de-pending" title="Valeurs extrêmes à examiner: À traiter / examiner">90</td><td>moyen</td><td>17</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">1</td><td>35</td></tr>
<tr><th scope="row">T07</th><td>2026-10-15</td><td>Rennes</td><td>15</td><td>2</td><td>8</td><td>faible</td><td>10</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>12</td></tr>
<tr><th scope="row">T08</th><td>2026-10-16</td><td>Laval</td><td>18</td><td>1</td><td>12</td><td>moyen</td><td>8</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>0</td></tr>
</tbody></table>
</div>

*Seule la gare de T05 change. Les données manquantes et la température invalide restent inchangées.*


### 2.3 Anomalie 3 — La température impossible de T06

**Comprendre.** 850 °C est un nombre valide pour pandas, mais hors contrat métier [-60, 60].

**Détecter.**


```python
invalid = df["temp"].notna() & ~df["temp"].between(-60, 60)
print(df.loc[invalid, ["train_id", "temp"]])
```

**Choisir la solution.** Rechercher la mesure réelle à la source. Comme elle n'est pas disponible dans ce jeu fictif, convertir 850 en NaN. Ne pas inventer 85 °C ou une autre valeur.

**Appliquer, vérifier et afficher.**


```python
df.loc[invalid, "temp"] = float("nan")
assert df["temp"].dropna().between(-60, 60).all()
assert df["temp"].isna().sum() == 2
print(df.to_string(index=False))
```


**Tableau 3 — Après contrôle de température** — 8 lignes, 10 colonnes.

<div class="de-history-scroll" tabindex="0" role="region" aria-label="Tableau 3 : données après l'étape 3">
<table class="de-history-table">
<thead><tr><th scope="col">Train</th><th scope="col">Date</th><th scope="col">Gare</th><th scope="col">Temp. °C</th><th scope="col">Arrêts</th><th scope="col">Hist. min</th><th scope="col">Alerte</th><th scope="col">Heure</th><th scope="col" class="de-cell-future de-pending">Incident futur</th><th scope="col">Retard min</th></tr></thead>
<tbody>
<tr><th scope="row">T01</th><td>2026-10-12</td><td>Rennes</td><td>10</td><td>2</td><td>0</td><td>faible</td><td>8</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>5</td></tr>
<tr><th scope="row" class="de-cell-duplicate de-done" title="Doublon T02: Correction précédente">T02</th><td>2026-10-12</td><td>Laval</td><td>12</td><td>1</td><td>5</td><td>faible</td><td>11</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>0</td></tr>
<tr><th scope="row">T03</th><td>2026-10-13</td><td>Nantes</td><td class="de-cell-mean de-pending" title="Température manquante / moyenne: À traiter / examiner">—</td><td>3</td><td class="de-cell-median de-pending" title="Historique manquant / médiane: À traiter / examiner">—</td><td class="de-cell-mode de-pending" title="Alerte manquante / mode: À traiter / examiner">—</td><td>18</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">1</td><td>20</td></tr>
<tr><th scope="row">T04</th><td>2026-10-13</td><td>Rennes</td><td>14</td><td>2</td><td>10</td><td>fort</td><td>9</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">1</td><td class="de-cell-extreme de-pending" title="Valeurs extrêmes à examiner: À traiter / examiner">95</td></tr>
<tr><th scope="row">T05</th><td>2026-10-14</td><td class="de-cell-station de-done" title="Nom de gare T05: Correction précédente">Laval</td><td>16</td><td>1</td><td>15</td><td>faible</td><td>14</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>10</td></tr>
<tr><th scope="row">T06</th><td>2026-10-14</td><td>Nantes</td><td class="de-cell-invalid de-active" title="Température invalide T06: Traitement de cette étape">—</td><td>4</td><td class="de-cell-extreme de-pending" title="Valeurs extrêmes à examiner: À traiter / examiner">90</td><td>moyen</td><td>17</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">1</td><td>35</td></tr>
<tr><th scope="row">T07</th><td>2026-10-15</td><td>Rennes</td><td>15</td><td>2</td><td>8</td><td>faible</td><td>10</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>12</td></tr>
<tr><th scope="row">T08</th><td>2026-10-16</td><td>Laval</td><td>18</td><td>1</td><td>12</td><td>moyen</td><td>8</td><td class="de-cell-future de-pending" title="Information future: À traiter / examiner">0</td><td>0</td></tr>
</tbody></table>
</div>

*850 °C devient une valeur manquante. T03 avait déjà une température absente. Rien n'est encore imputé.*


### 2.4 Anomalie 4 — Une information du futur

**Comprendre.** L'incident constaté après le départ ne peut pas servir à prédire avant le départ. Ce n'est pas une valeur erronée, mais une variable interdite pour cet usage.

**Choisir la solution.** Exclure incident_futur du tableau de préparation. Retard reste la cible historique et sera séparé de X.


```python
df = df.drop(columns="incident_futur")
assert "incident_futur" not in df.columns
assert df.shape == (8, 9)
print(df.to_string(index=False))
```


**Tableau 4 — Après exclusion de l’information future** — 8 lignes, 9 colonnes.

<div class="de-history-scroll" tabindex="0" role="region" aria-label="Tableau 4 : données après l'étape 4">
<table class="de-history-table">
<thead><tr><th scope="col">Train</th><th scope="col">Date</th><th scope="col">Gare</th><th scope="col">Temp. °C</th><th scope="col">Arrêts</th><th scope="col">Hist. min</th><th scope="col">Alerte</th><th scope="col">Heure</th><th scope="col">Retard min</th></tr></thead>
<tbody>
<tr><th scope="row">T01</th><td>2026-10-12</td><td>Rennes</td><td>10</td><td>2</td><td>0</td><td>faible</td><td>8</td><td>5</td></tr>
<tr><th scope="row" class="de-cell-duplicate de-done" title="Doublon T02: Correction précédente">T02</th><td>2026-10-12</td><td>Laval</td><td>12</td><td>1</td><td>5</td><td>faible</td><td>11</td><td>0</td></tr>
<tr><th scope="row">T03</th><td>2026-10-13</td><td>Nantes</td><td class="de-cell-mean de-pending" title="Température manquante / moyenne: À traiter / examiner">—</td><td>3</td><td class="de-cell-median de-pending" title="Historique manquant / médiane: À traiter / examiner">—</td><td class="de-cell-mode de-pending" title="Alerte manquante / mode: À traiter / examiner">—</td><td>18</td><td>20</td></tr>
<tr><th scope="row">T04</th><td>2026-10-13</td><td>Rennes</td><td>14</td><td>2</td><td>10</td><td>fort</td><td>9</td><td class="de-cell-extreme de-pending" title="Valeurs extrêmes à examiner: À traiter / examiner">95</td></tr>
<tr><th scope="row">T05</th><td>2026-10-14</td><td class="de-cell-station de-done" title="Nom de gare T05: Correction précédente">Laval</td><td>16</td><td>1</td><td>15</td><td>faible</td><td>14</td><td>10</td></tr>
<tr><th scope="row">T06</th><td>2026-10-14</td><td>Nantes</td><td class="de-cell-invalid de-pending" title="Température invalide T06: À traiter / examiner">—</td><td>4</td><td class="de-cell-extreme de-pending" title="Valeurs extrêmes à examiner: À traiter / examiner">90</td><td>moyen</td><td>17</td><td>35</td></tr>
<tr><th scope="row">T07</th><td>2026-10-15</td><td>Rennes</td><td>15</td><td>2</td><td>8</td><td>faible</td><td>10</td><td>12</td></tr>
<tr><th scope="row">T08</th><td>2026-10-16</td><td>Laval</td><td>18</td><td>1</td><td>12</td><td>moyen</td><td>8</td><td>0</td></tr>
</tbody></table>
</div>

<p class="de-action-note de-key-future"><i aria-hidden="true"></i>Colonne violette-rose « Incident futur » supprimée ; elle n’apparaît plus dans les tableaux suivants.</p>

*La colonne incident_futur disparaît. Retard reste la cible historique, pas une feature.*


![Nettoyage, séparation puis imputation](../../assets/diagrams/jour-01/data/nettoyage.svg)

## 3. Séparer avant d’imputer

L'imputation apprend des statistiques. Si nous les calculons à partir de toutes les lignes, nous utilisons des données futures. Il faut donc séparer maintenant.


```python
train = df[df["date"] < "2026-10-15"].copy()
val = df[df["date"] == "2026-10-15"].copy()
test = df[df["date"] >= "2026-10-16"].copy()
assert (len(train), len(val), len(test)) == (6, 1, 1)

# Vue pédagogique cumulative, distincte des données
# non imputées utilisées plus tard par le pipeline.
vue = df.copy()
vue["ensemble"] = "Train"
vue.loc[vue.train_id.isin(val.train_id), "ensemble"] = "Validation"
vue.loc[vue.train_id.isin(test.train_id), "ensemble"] = "Test"
print(vue.to_string(index=False))
```


**Tableau 5 — Après séparation chronologique** — 8 lignes, 9 colonnes (ensemble affiché en plus pour le suivi).

<div class="de-history-scroll" tabindex="0" role="region" aria-label="Tableau 5 : données après l'étape 5">
<table class="de-history-table">
<thead><tr><th scope="col">Train</th><th scope="col">Date</th><th scope="col">Gare</th><th scope="col">Temp. °C</th><th scope="col">Arrêts</th><th scope="col">Hist. min</th><th scope="col">Alerte</th><th scope="col">Heure</th><th scope="col">Retard min</th><th scope="col">Ensemble</th></tr></thead>
<tbody>
<tr><th scope="row">T01</th><td>2026-10-12</td><td>Rennes</td><td>10</td><td>2</td><td>0</td><td>faible</td><td>8</td><td>5</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row" class="de-cell-duplicate de-done" title="Doublon T02: Correction précédente">T02</th><td>2026-10-12</td><td>Laval</td><td>12</td><td>1</td><td>5</td><td>faible</td><td>11</td><td>0</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T03</th><td>2026-10-13</td><td>Nantes</td><td class="de-cell-mean de-pending" title="Température manquante / moyenne: À traiter / examiner">—</td><td>3</td><td class="de-cell-median de-pending" title="Historique manquant / médiane: À traiter / examiner">—</td><td class="de-cell-mode de-pending" title="Alerte manquante / mode: À traiter / examiner">—</td><td>18</td><td>20</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T04</th><td>2026-10-13</td><td>Rennes</td><td>14</td><td>2</td><td>10</td><td>fort</td><td>9</td><td class="de-cell-extreme de-pending" title="Valeurs extrêmes à examiner: À traiter / examiner">95</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T05</th><td>2026-10-14</td><td class="de-cell-station de-done" title="Nom de gare T05: Correction précédente">Laval</td><td>16</td><td>1</td><td>15</td><td>faible</td><td>14</td><td>10</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T06</th><td>2026-10-14</td><td>Nantes</td><td class="de-cell-invalid de-pending" title="Température invalide T06: À traiter / examiner">—</td><td>4</td><td class="de-cell-extreme de-pending" title="Valeurs extrêmes à examiner: À traiter / examiner">90</td><td>moyen</td><td>17</td><td>35</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T07</th><td>2026-10-15</td><td>Rennes</td><td>15</td><td>2</td><td>8</td><td>faible</td><td>10</td><td>12</td><td class="de-split-validation">Validation</td></tr>
<tr><th scope="row">T08</th><td>2026-10-16</td><td>Laval</td><td>18</td><td>1</td><td>12</td><td>moyen</td><td>8</td><td>0</td><td class="de-split-test">Test</td></tr>
</tbody></table>
</div>

*6 trajets train, 1 validation, 1 test. La colonne Ensemble est un repère visuel, pas une feature. Aucun remplacement n'a encore été effectué.*


## 4. Traiter les données manquantes

### 4.0 Comment choisir la bonne méthode ?

Avant d'imputer, chercher si la valeur peut être récupérée auprès de la source. Sinon, le choix dépend du type de variable, de sa distribution, de l'origine des absences et de l'usage métier.

| Méthode | Quand l'utiliser ? | Quand éviter ? |
|---|---|---|
| Moyenne | Variable numérique, distribution assez équilibrée, peu de valeurs extrêmes influentes | Forte asymétrie, valeurs extrêmes, catégories |
| Médiane | Variable numérique asymétrique ou contenant des valeurs extrêmes | Catégorie nominale ; si la moyenne représente mieux le phénomène |
| Mode | Catégorie nominale ou ordinale, modalité dominante pertinente | Si l'absence a un sens propre ou si la modalité dominante masque des groupes rares |
| Catégorie « inconnu » | L'absence catégorielle porte une information utile | Si le contrat exige une vraie valeur et que la source peut la fournir |
| Suppression | Ligne inutilisable, absence justifiée, impact et représentativité contrôlés | Si beaucoup de lignes disparaissent ou si l'absence concerne des groupes importants |
| Imputation conditionnelle / modèle | Relations utiles avec d'autres variables disponibles | Si les données sont insuffisantes ou que la méthode introduit des fuites |

Une imputation simple ne reconstitue pas la vérité. Elle peut réduire la variance ou introduire des biais. Le choix reste à comparer sur validation. Ne jamais imputer automatiquement une cible inconnue pour fabriquer un label.

### 4.1 Anomalie 5 — Températures manquantes : utiliser la moyenne

**Détecter.** T03 et T06 ont une température absente.

**Comparer.** Températures valides sur train : 10, 12, 14, 16 °C. Elles sont équilibrées ; moyenne et médiane donnent toutes deux 13 °C. La moyenne est ici un choix pédagogique raisonnable.

$$
\bar{x}=\frac{10+12+14+16}{4}=13
$$

**Appliquer la moyenne apprise sur train au tableau de suivi.**


```python
mu = train["temp"].mean()
assert mu == 13
vue["temp"] = vue["temp"].fillna(mu)
assert vue["temp"].isna().sum() == 0
print(vue.to_string(index=False))
```


**Tableau 6 — Après imputation des températures** — 8 lignes, 9 colonnes (ensemble affiché en plus pour le suivi).

<div class="de-history-scroll" tabindex="0" role="region" aria-label="Tableau 6 : données après l'étape 6">
<table class="de-history-table">
<thead><tr><th scope="col">Train</th><th scope="col">Date</th><th scope="col">Gare</th><th scope="col">Temp. °C</th><th scope="col">Arrêts</th><th scope="col">Hist. min</th><th scope="col">Alerte</th><th scope="col">Heure</th><th scope="col">Retard min</th><th scope="col">Ensemble</th></tr></thead>
<tbody>
<tr><th scope="row">T01</th><td>2026-10-12</td><td>Rennes</td><td>10</td><td>2</td><td>0</td><td>faible</td><td>8</td><td>5</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row" class="de-cell-duplicate de-done" title="Doublon T02: Correction précédente">T02</th><td>2026-10-12</td><td>Laval</td><td>12</td><td>1</td><td>5</td><td>faible</td><td>11</td><td>0</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T03</th><td>2026-10-13</td><td>Nantes</td><td class="de-cell-mean de-active" title="Température manquante / moyenne: Traitement de cette étape">13</td><td>3</td><td class="de-cell-median de-pending" title="Historique manquant / médiane: À traiter / examiner">—</td><td class="de-cell-mode de-pending" title="Alerte manquante / mode: À traiter / examiner">—</td><td>18</td><td>20</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T04</th><td>2026-10-13</td><td>Rennes</td><td>14</td><td>2</td><td>10</td><td>fort</td><td>9</td><td class="de-cell-extreme de-pending" title="Valeurs extrêmes à examiner: À traiter / examiner">95</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T05</th><td>2026-10-14</td><td class="de-cell-station de-done" title="Nom de gare T05: Correction précédente">Laval</td><td>16</td><td>1</td><td>15</td><td>faible</td><td>14</td><td>10</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T06</th><td>2026-10-14</td><td>Nantes</td><td class="de-cell-mean de-active" title="Température manquante / moyenne: Traitement de cette étape">13</td><td>4</td><td class="de-cell-extreme de-pending" title="Valeurs extrêmes à examiner: À traiter / examiner">90</td><td>moyen</td><td>17</td><td>35</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T07</th><td>2026-10-15</td><td>Rennes</td><td>15</td><td>2</td><td>8</td><td>faible</td><td>10</td><td>12</td><td class="de-split-validation">Validation</td></tr>
<tr><th scope="row">T08</th><td>2026-10-16</td><td>Laval</td><td>18</td><td>1</td><td>12</td><td>moyen</td><td>8</td><td>0</td><td class="de-split-test">Test</td></tr>
</tbody></table>
</div>

*Les deux températures manquantes sont remplacées par 13 °C. L'historique et l'alerte de T03 restent manquants.*


La validation et le test ne participent pas au calcul. Si une température y était absente, on utiliserait également 13 °C.

### 4.2 Anomalie 6 — Historique manquant : utiliser la médiane

**Détecter.** T03 n'a pas d'historique renseigné.

**Comparer.** Les valeurs observées sur train sont 0, 5, 10, 15, 90 minutes.

$$
\bar{x}=\frac{0+5+10+15+90}{5}=24
$$

$$
\mathrm{Mediane}=10
$$

La valeur 90 tire la moyenne vers le haut. La médiane résiste davantage à cette observation extrême. Elle est donc retenue pour cette démonstration ; cela ne signifie pas que 90 est une erreur.

![Comparaison moyenne et médiane et boîte à moustaches](../../assets/diagrams/jour-01/data/outliers.svg)

**Appliquer, vérifier et afficher.**


```python
med = train["hist"].median()
assert med == 10
vue["hist"] = vue["hist"].fillna(med)
assert vue["hist"].isna().sum() == 0
print(vue.to_string(index=False))
```


**Tableau 7 — Après imputation de l’historique** — 8 lignes, 9 colonnes (ensemble affiché en plus pour le suivi).

<div class="de-history-scroll" tabindex="0" role="region" aria-label="Tableau 7 : données après l'étape 7">
<table class="de-history-table">
<thead><tr><th scope="col">Train</th><th scope="col">Date</th><th scope="col">Gare</th><th scope="col">Temp. °C</th><th scope="col">Arrêts</th><th scope="col">Hist. min</th><th scope="col">Alerte</th><th scope="col">Heure</th><th scope="col">Retard min</th><th scope="col">Ensemble</th></tr></thead>
<tbody>
<tr><th scope="row">T01</th><td>2026-10-12</td><td>Rennes</td><td>10</td><td>2</td><td>0</td><td>faible</td><td>8</td><td>5</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row" class="de-cell-duplicate de-done" title="Doublon T02: Correction précédente">T02</th><td>2026-10-12</td><td>Laval</td><td>12</td><td>1</td><td>5</td><td>faible</td><td>11</td><td>0</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T03</th><td>2026-10-13</td><td>Nantes</td><td class="de-cell-mean de-done" title="Température manquante / moyenne: Correction précédente">13</td><td>3</td><td class="de-cell-median de-active" title="Historique manquant / médiane: Traitement de cette étape">10</td><td class="de-cell-mode de-pending" title="Alerte manquante / mode: À traiter / examiner">—</td><td>18</td><td>20</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T04</th><td>2026-10-13</td><td>Rennes</td><td>14</td><td>2</td><td>10</td><td>fort</td><td>9</td><td class="de-cell-extreme de-pending" title="Valeurs extrêmes à examiner: À traiter / examiner">95</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T05</th><td>2026-10-14</td><td class="de-cell-station de-done" title="Nom de gare T05: Correction précédente">Laval</td><td>16</td><td>1</td><td>15</td><td>faible</td><td>14</td><td>10</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T06</th><td>2026-10-14</td><td>Nantes</td><td class="de-cell-mean de-done" title="Température manquante / moyenne: Correction précédente">13</td><td>4</td><td class="de-cell-extreme de-pending" title="Valeurs extrêmes à examiner: À traiter / examiner">90</td><td>moyen</td><td>17</td><td>35</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T07</th><td>2026-10-15</td><td>Rennes</td><td>15</td><td>2</td><td>8</td><td>faible</td><td>10</td><td>12</td><td class="de-split-validation">Validation</td></tr>
<tr><th scope="row">T08</th><td>2026-10-16</td><td>Laval</td><td>18</td><td>1</td><td>12</td><td>moyen</td><td>8</td><td>0</td><td class="de-split-test">Test</td></tr>
</tbody></table>
</div>

*T03 reçoit 10 min. T06 conserve 90 min. L'alerte de T03 reste manquante.*


### 4.3 Anomalie 7 — Alerte manquante : utiliser le mode

**Détecter.** T03 n'a pas de niveau d'alerte.

**Comparer.** Une moyenne ou une médiane numérique n'est pas adaptée aux libellés de catégories utilisés ici. Sur train, faible apparaît trois fois, moyen une fois et fort une fois.

| Niveau | Effectif observé |
|---|---:|
| faible | 3 |
| moyen | 1 |
| fort | 1 |

**Choisir la solution.** Le mode est faible. Si l'absence signifiait « aucun renseignement disponible » et apportait une information utile, une catégorie inconnue pourrait être préférable. En cas d'égalité, définir une règle reproductible.

**Appliquer, vérifier et afficher.**


```python
mode = train["niveau"].mode().iloc[0]
assert mode == "faible"
vue["niveau"] = vue["niveau"].fillna(mode)
assert not vue.isna().any().any()
print(vue.to_string(index=False))
```


**Tableau 8 — Après imputation de l’alerte** — 8 lignes, 9 colonnes (ensemble affiché en plus pour le suivi).

<div class="de-history-scroll" tabindex="0" role="region" aria-label="Tableau 8 : données après l'étape 8">
<table class="de-history-table">
<thead><tr><th scope="col">Train</th><th scope="col">Date</th><th scope="col">Gare</th><th scope="col">Temp. °C</th><th scope="col">Arrêts</th><th scope="col">Hist. min</th><th scope="col">Alerte</th><th scope="col">Heure</th><th scope="col">Retard min</th><th scope="col">Ensemble</th></tr></thead>
<tbody>
<tr><th scope="row">T01</th><td>2026-10-12</td><td>Rennes</td><td>10</td><td>2</td><td>0</td><td>faible</td><td>8</td><td>5</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row" class="de-cell-duplicate de-done" title="Doublon T02: Correction précédente">T02</th><td>2026-10-12</td><td>Laval</td><td>12</td><td>1</td><td>5</td><td>faible</td><td>11</td><td>0</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T03</th><td>2026-10-13</td><td>Nantes</td><td class="de-cell-mean de-done" title="Température manquante / moyenne: Correction précédente">13</td><td>3</td><td class="de-cell-median de-done" title="Historique manquant / médiane: Correction précédente">10</td><td class="de-cell-mode de-active" title="Alerte manquante / mode: Traitement de cette étape">faible</td><td>18</td><td>20</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T04</th><td>2026-10-13</td><td>Rennes</td><td>14</td><td>2</td><td>10</td><td>fort</td><td>9</td><td class="de-cell-extreme de-pending" title="Valeurs extrêmes à examiner: À traiter / examiner">95</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T05</th><td>2026-10-14</td><td class="de-cell-station de-done" title="Nom de gare T05: Correction précédente">Laval</td><td>16</td><td>1</td><td>15</td><td>faible</td><td>14</td><td>10</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T06</th><td>2026-10-14</td><td>Nantes</td><td class="de-cell-mean de-done" title="Température manquante / moyenne: Correction précédente">13</td><td>4</td><td class="de-cell-extreme de-pending" title="Valeurs extrêmes à examiner: À traiter / examiner">90</td><td>moyen</td><td>17</td><td>35</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T07</th><td>2026-10-15</td><td>Rennes</td><td>15</td><td>2</td><td>8</td><td>faible</td><td>10</td><td>12</td><td class="de-split-validation">Validation</td></tr>
<tr><th scope="row">T08</th><td>2026-10-16</td><td>Laval</td><td>18</td><td>1</td><td>12</td><td>moyen</td><td>8</td><td>0</td><td class="de-split-test">Test</td></tr>
</tbody></table>
</div>

*Toutes les cellules manquantes ont été traitées. Les valeurs 90 min et 95 min restent à examiner, sans suppression automatique.*


### 4.4 Comprendre pourquoi une donnée manque

| Mécanisme | Intuition | Exemple possible |
|---|---|---|
| MCAR | Absence indépendante des valeurs observées ou manquantes | Perte aléatoire d'une mesure |
| MAR | Absence expliquée par des variables observées | Capteur absent dans certaines gares |
| MNAR | Absence dépendant notamment de la valeur non observée | Mesures non remontées lors de perturbations extrêmes |

Ces mécanismes sont des hypothèses, pas des conclusions déductibles avec certitude du seul tableau. Une valeur imputée reste une estimation.

## 5. Examiner les valeurs extrêmes

### 5.1 Anomalie 8 — Historique de 90 minutes pour T06

**Détecter.** La méthode IQR, calculée sur les valeurs observées de train avant imputation, identifie les valeurs éloignées de la distribution. Pour 0, 5, 10, 15, 90 :

$$
Q_1=5,\qquad Q_3=15,\qquad IQR=Q_3-Q_1=10
$$

$$
B_{inf}=5-1{,}5\times10=-10,\qquad B_{sup}=15+1{,}5\times10=30
$$


```python
q1, q3 = train["hist"].quantile([0.25, 0.75])
iqr = q3 - q1
extremes = train["hist"].lt(q1-1.5*iqr) | train["hist"].gt(q3+1.5*iqr)
print(train.loc[extremes, ["train_id", "hist"]])
# T06 : 90 minutes
```

**Choisir la solution.** Vérifier l'origine. Un historique de 90 minutes est rare mais plausible ici. On le conserve et on documente le signalement. Un seuil IQR n'est pas une frontière de validité métier.

### 5.2 Anomalie 9 — Retard réel de 95 minutes pour T04

**Décision.** Cette cible élevée est plausible dans le scénario. La retirer automatiquement ferait perdre un exemple de retard important, précisément ce que l'application doit apprendre à anticiper.


```python
assert vue.loc[vue.train_id.eq("T06"), "hist"].iloc[0] == 90
assert vue.loc[vue.train_id.eq("T04"), "retard"].iloc[0] == 95
print(vue.to_string(index=False))
```


**Tableau 9 — Après examen des valeurs extrêmes** — 8 lignes, 9 colonnes (ensemble affiché en plus pour le suivi).

<div class="de-history-scroll" tabindex="0" role="region" aria-label="Tableau 9 : données après l'étape 9">
<table class="de-history-table">
<thead><tr><th scope="col">Train</th><th scope="col">Date</th><th scope="col">Gare</th><th scope="col">Temp. °C</th><th scope="col">Arrêts</th><th scope="col">Hist. min</th><th scope="col">Alerte</th><th scope="col">Heure</th><th scope="col">Retard min</th><th scope="col">Ensemble</th></tr></thead>
<tbody>
<tr><th scope="row">T01</th><td>2026-10-12</td><td>Rennes</td><td>10</td><td>2</td><td>0</td><td>faible</td><td>8</td><td>5</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row" class="de-cell-duplicate de-done" title="Doublon T02: Correction précédente">T02</th><td>2026-10-12</td><td>Laval</td><td>12</td><td>1</td><td>5</td><td>faible</td><td>11</td><td>0</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T03</th><td>2026-10-13</td><td>Nantes</td><td class="de-cell-mean de-done" title="Température manquante / moyenne: Correction précédente">13</td><td>3</td><td class="de-cell-median de-done" title="Historique manquant / médiane: Correction précédente">10</td><td class="de-cell-mode de-done" title="Alerte manquante / mode: Correction précédente">faible</td><td>18</td><td>20</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T04</th><td>2026-10-13</td><td>Rennes</td><td>14</td><td>2</td><td>10</td><td>fort</td><td>9</td><td class="de-cell-extreme de-retained" title="Valeurs extrêmes à examiner: Valeur plausible conservée">95</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T05</th><td>2026-10-14</td><td class="de-cell-station de-done" title="Nom de gare T05: Correction précédente">Laval</td><td>16</td><td>1</td><td>15</td><td>faible</td><td>14</td><td>10</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T06</th><td>2026-10-14</td><td>Nantes</td><td class="de-cell-mean de-done" title="Température manquante / moyenne: Correction précédente">13</td><td>4</td><td class="de-cell-extreme de-retained" title="Valeurs extrêmes à examiner: Valeur plausible conservée">90</td><td>moyen</td><td>17</td><td>35</td><td class="de-split-train">Train</td></tr>
<tr><th scope="row">T07</th><td>2026-10-15</td><td>Rennes</td><td>15</td><td>2</td><td>8</td><td>faible</td><td>10</td><td>12</td><td class="de-split-validation">Validation</td></tr>
<tr><th scope="row">T08</th><td>2026-10-16</td><td>Laval</td><td>18</td><td>1</td><td>12</td><td>moyen</td><td>8</td><td>0</td><td class="de-split-test">Test</td></tr>
</tbody></table>
</div>

*Les 90 min d'historique de T06 et les 95 min de retard de T04 sont conservées : rares, mais plausibles dans ce scénario. Ce sont les valeurs mises en évidence, pas des corrections numériques.*


## 6. Bilan — Le tableau final

Nous avons conservé le même jeu de données et appliqué les transformations successivement. Le tableau 9 est la vue finale de nettoyage et d'imputation, **pas encore la matrice numérique du modèle**.

| Contrôle | Avant | Après |
|---|---:|---:|
| Nombre de lignes | 9 | 8 |
| Doublons exacts | 1 | 0 |
| Cellules manquantes | 3 | 0 |
| Températures hors contrat | 1 | 0 |
| Information future | présente | exclue |
| Cibles et historiques rares plausibles | présents | conservés |

Entre les tableaux 2 et 3, le nombre de manquants augmente de trois à quatre : nous avons détecté une valeur invalide supplémentaire. Les trois imputations résolvent ensuite ces quatre cellules manquantes.


```python
assert vue.shape == (8, 10)  # 9 colonnes + ensemble
assert not vue.isna().any().any()
assert not vue.duplicated(["train_id", "date"]).any()
assert vue["temp"].between(-60, 60).all()
assert "incident_futur" not in vue.columns
train_impute = vue.loc[vue["ensemble"].eq("Train")].drop(columns="ensemble")
assert train_impute.shape == (6, 9)
print("Contrôles de la vue pédagogique réussis.")
```

**Important :** train, val et test non imputés sont préservés. Nous ajusterons le préprocesseur sur train dans le chapitre Pipelines pour apprendre et réutiliser automatiquement les mêmes statistiques. La vue ci-dessus ne doit pas servir à réajuster un pipeline sur validation ou test.

## 7. Expérimenter et vérifier

Dans le laboratoire, cherchez le doublon, la température invalide et les données manquantes. Comparez les effets des corrections avec les résultats calculés à la main.

[Manipuler les anomalies dans le laboratoire](../../assets/labs/data-cleaning.html){ .md-button .md-button--primary }


<form class="ae-quiz"><fieldset><legend>Que faire de la valeur historique de 90 minutes ?</legend>
<label><input type="radio" name="clean1" value="0" data-explanation="Une valeur extrême peut être réelle."> La supprimer automatiquement</label>
<label><input type="radio" name="clean1" value="1" data-correct="true" data-explanation="Une vérification métier distingue erreur et rareté."> La signaler et la conserver si elle est plausible</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>

<form class="ae-quiz"><fieldset><legend>Sur quel ensemble calculer la moyenne d’imputation ?</legend>
<label><input type="radio" name="clean2" value="0" data-explanation="Les statistiques du futur contamineraient l’apprentissage."> Toutes les lignes</label>
<label><input type="radio" name="clean2" value="1" data-correct="true" data-explanation="Les mêmes paramètres seront réutilisés pour validation et test."> Le train seulement</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>

[Continuer → Représentation et features](features.md){ .md-button .md-button--primary }
