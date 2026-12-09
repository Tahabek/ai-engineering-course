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

## 2. Corriger les anomalies déterministes

### 2.0 Préparer le tableau de travail

Les exemples suivants sont à exécuter dans l'ordre avec [le mini-CSV du cours](../../assets/downloads/jour-01/data/railway_raw_cours.csv). On conserve les données brutes pour la traçabilité.


```python
import pandas as pd
raw = pd.read_csv("railway_raw_cours.csv")
df = raw.copy()
assert df.shape == (9, 10)
```

### 2.1 Cas 1 — Doublon exact : T02

**Détecter.** Deux lignes décrivent le même trajet, avec les mêmes valeurs. Un doublon donne artificiellement plus de poids à cette observation.


```python
print(df.loc[df.duplicated(keep=False)])
print(df.duplicated().sum())  # 1
```

**Que faire ?** Supprimer uniquement la répétition exacte. Si deux lignes ont la même clé mais des valeurs différentes, examiner leur provenance ; ne pas choisir arbitrairement la première.

**Appliquer au tableau.**


```python
df = df.drop_duplicates().copy()
assert not df.duplicated(["train_id", "date"]).any()
print(len(df))  # 8
```

<div class="de-case-result" markdown="1">

<div class="de-case-before" markdown="1">

**AVANT**

9 lignes ; T02 apparaît deux fois.

</div>

<div class="de-case-after" markdown="1">

**APRÈS / DÉCISION**

8 lignes ; T02 n'apparaît plus qu'une fois.

</div>

</div>

### 2.2 Cas 2 — Incohérence de catégorie : T05

**Détecter.** Les espaces et la casse font apparaître deux catégories différentes pour la même gare.


```python
print(df["gare"].unique())
print(df.loc[df.train_id.eq("T05"), "gare"].map(repr))
```

**Que faire ?** Harmoniser les noms selon le référentiel métier. Ici, les seuls écarts sont la casse et les espaces ; pour des noms complexes, préférer une table de correspondance validée.

**Appliquer au tableau.**


```python
df["gare"] = df["gare"].str.strip().str.title()
print(df.loc[df.train_id.eq("T05"), "gare"].iloc[0])
# Laval
```

<div class="de-case-result" markdown="1">

<div class="de-case-before" markdown="1">

**AVANT**

T05 : `" laval "`

</div>

<div class="de-case-after" markdown="1">

**APRÈS / DÉCISION**

T05 : `"Laval"`

</div>

</div>

### 2.3 Cas 3 — Valeur numériquement valide mais impossible : T06

**Détecter.** La température 850 °C est numérique, mais hors de l'intervalle pédagogique [-60, 60].


```python
invalid = df["temp"].notna() & ~df["temp"].between(-60, 60)
print(df.loc[invalid, ["train_id", "temp"]])
# T06  850.0
```

**Que faire ?** Vérifier la source. Faute de correction fiable dans ce jeu fictif, convertir la mesure invalide en valeur manquante. Ne pas remplacer 850 par 85 ou par une moyenne calculée sur l'ensemble du tableau.

**Appliquer au tableau.**


```python
df.loc[invalid, "temp"] = float("nan")
assert df["temp"].dropna().between(-60, 60).all()
print(df["temp"].isna().sum())  # 2
```

<div class="de-case-result" markdown="1">

<div class="de-case-before" markdown="1">

**AVANT**

T06 : 850 °C ; T03 : température déjà absente.

</div>

<div class="de-case-after" markdown="1">

**APRÈS / DÉCISION**

T06 et T03 : NaN. L'imputation attendra la séparation.

</div>

</div>

### 2.4 Cas 4 — Information future : incident_futur

**Détecter.** Cette colonne décrit un incident constaté après le départ. Elle est indisponible lorsque nous devons prédire.

**Que faire ?** Exclure cette variable des entrées. Conserver la cible retard dans le tableau historique pour l'entraînement supervisé, puis la séparer de X.

**Appliquer au tableau.**


```python
df = df.drop(columns="incident_futur")
assert "incident_futur" not in df.columns
print(df.shape)  # (8, 9)
```

<div class="de-case-result" markdown="1">

<div class="de-case-before" markdown="1">

**AVANT**

10 colonnes, dont une information future.

</div>

<div class="de-case-after" markdown="1">

**APRÈS / DÉCISION**

9 colonnes dans le tableau de travail ; la cible est conservée à part lors de la construction de X et y.

</div>

</div>

![Nettoyage, séparation puis imputation](../../assets/diagrams/jour-01/data/nettoyage.svg)

## 3. Séparer avant d’imputer

Dans les exemples suivants, nous n’utilisons que les six trajets T01–T06 pour calculer des statistiques. T07 et T08 sont réservés à la validation et au test.


```python
train = df[df["date"] < "2026-10-15"].copy()
val = df[df["date"] == "2026-10-15"].copy()
test = df[df["date"] >= "2026-10-16"].copy()
assert (len(train), len(val), len(test)) == (6, 1, 1)
# Vue pédagogique : ne pas écraser les données avant le fit du pipeline.
train_impute = train.copy()
```

Le chapitre Séparation et pipelines détaillera ce protocole.

## 4. Traiter les données manquantes

Une valeur absente n’est pas nécessairement égale à zéro. On peut supprimer une ligne si cela est justifié, la compléter à partir d’une source fiable, imputer une valeur statistique, ou utiliser un modèle qui accepte les valeurs absentes. Le choix dépend du mécanisme d’absence et de l’impact sur le problème.

### 4.1 Imputation par la moyenne (mean)

Pour les températures observées du train : 10, 12, 14 et 16 °C.

$$
\bar{x}=\frac{1}{n}\sum_{i=1}^{n} x_i=\frac{10+12+14+16}{4}=13
$$

$n$ est le nombre de valeurs disponibles. Nous imputons T03 et T06 à 13 °C. La moyenne est simple, mais sensible aux valeurs extrêmes.

**Détecter :** T03 et T06 sont manquants dans temp. **Décider :** utiliser la moyenne des quatre températures valides d'entraînement. **Appliquer :**


```python
mu = train["temp"].mean()
train_impute["temp"] = train["temp"].fillna(mu)
assert mu == 13
print(train_impute.loc[train_impute.train_id.isin(["T03", "T06"]),
                       ["train_id", "temp"]])
```

<div class="de-case-result" markdown="1">

<div class="de-case-before" markdown="1">

**AVANT**

T03 : NaN ; T06 : NaN.

</div>

<div class="de-case-after" markdown="1">

**APRÈS / DÉCISION**

T03 : 13 °C ; T06 : 13 °C (estimations, pas mesures).

</div>

</div>

### 4.2 Imputation par la médiane (median)

On trie les retards historiques : 0, 5, **10**, 15, 90. La médiane est la valeur du milieu (ou la moyenne des deux centrales pour un effectif pair). Elle vaut 10 min, contre une moyenne de 24 min. On impute T03 à 10.

![Comparaison moyenne et médiane et boîte à moustaches](../../assets/diagrams/jour-01/data/outliers.svg)

**Détecter :** T03 ne possède pas de retard historique. **Décider :** choisir la médiane, car 90 minutes influence fortement la moyenne. **Appliquer :**


```python
med = train["hist"].median()
train_impute["hist"] = train["hist"].fillna(med)
assert med == 10
print(train_impute.loc[train_impute.train_id.eq("T03"), "hist"].iloc[0])
```

<div class="de-case-result" markdown="1">

<div class="de-case-before" markdown="1">

**AVANT**

T03 : historique absent.

</div>

<div class="de-case-after" markdown="1">

**APRÈS / DÉCISION**

T03 : 10 min imputées ; T06 conserve 90 min.

</div>

</div>

### 4.3 Imputation par le mode (most frequent)

Pour l’alerte, les catégories connues sont faible, faible, fort, faible, moyen. La plus fréquente est **faible** (3 sur 5). T03 reçoit cette catégorie. En présence d’égalité, on doit définir une règle reproductible. Il peut être préférable d’utiliser une catégorie « inconnu » si l’absence a un sens propre.

| Stratégie | T03 temp | T03 hist | T03 alerte |
|---|---:|---:|---|
| Valeur brute | — | — | — |
| Imputation retenue | 13 °C | 10 min | faible |

L’imputation est une approximation, pas une observation réelle. On peut ajouter un indicateur de manquant si cela apporte une information utile, à vérifier sur validation.

**Détecter :** le niveau de T03 est absent. **Décider :** dans cet exemple, prendre la modalité la plus fréquente du train. **Appliquer :**


```python
mode = train["niveau"].mode().iloc[0]
train_impute["niveau"] = train["niveau"].fillna(mode)
assert mode == "faible"
assert not train_impute[["temp", "hist", "niveau"]].isna().any().any()
```

<div class="de-case-result" markdown="1">

<div class="de-case-before" markdown="1">

**AVANT**

T03 : alerte non renseignée.

</div>

<div class="de-case-after" markdown="1">

**APRÈS / DÉCISION**

T03 : faible (valeur imputée).

</div>

</div>

Pour validation, test et inférence, réutiliser mu, med et mode appris sur train ; ne pas recalculer ces valeurs. Dans le chapitre pipelines, SimpleImputer automatisera cette opération.

### 4.4 Pourquoi les données manquent-elles ?

| Mécanisme | Intuition | Exemple possible |
|---|---|---|
| MCAR | Absence indépendante des valeurs observées ou manquantes | Perte aléatoire d'une mesure |
| MAR | Absence expliquée par des variables observées | Capteur absent dans certaines gares |
| MNAR | Absence dépendant notamment de la valeur non observée | Mesures non remontées lors de perturbations extrêmes |

Ces mécanismes sont des hypothèses : on ne peut pas les déduire avec certitude du seul tableau. Une imputation simple peut introduire des biais ou réduire artificiellement la variabilité. Comparer les stratégies sur validation, en tenant compte du cas métier.

<div class="de-focus" markdown="1">

<p class="de-kicker">RÈGLE D'OR</p>

**Une valeur imputée n'est pas une vérité mesurée.** Conservez si nécessaire un indicateur d'absence et documentez la stratégie retenue.

</div>

## 5. Examiner les valeurs extrêmes

Une valeur aberrante statistiquement n’est pas forcément fausse. Pour 0, 5, 10, 15, 90, avec l’interpolation linéaire de pandas : $Q_1=5$, $Q_3=15$.

$$
IQR=Q_3-Q_1=10
$$

$$
B_{inf}=Q_1-1{,}5 IQR=-10\qquad B_{sup}=Q_3+1{,}5 IQR=30
$$

90 dépasse 30 : c’est un signal à examiner, mais un gros retard peut être réel. On le conserve dans ce scénario. La température 850, en revanche, viole une règle physique/métier explicite. Attention à ne pas supprimer les retards importants simplement parce qu’ils sont rares : c’est précisément ce que l’application doit apprendre à anticiper.

### 5.1 Cas pratique — Valeur extrême T06

**Détecter :** calculer les quartiles sur les valeurs historiques observées de train, avant imputation. **Décider :** examiner les observations hors bornes. Le dépassement est un signal, pas une justification de suppression.


```python
q1, q3 = train["hist"].quantile([0.25, 0.75])
iqr = q3 - q1
extremes = train["hist"].lt(q1 - 1.5 * iqr) | train["hist"].gt(q3 + 1.5 * iqr)
print(train.loc[extremes, ["train_id", "hist"]])
# T06  90.0
# Décision : conserver cette valeur plausible.
assert train_impute.loc[train_impute.train_id.eq("T06"), "hist"].iloc[0] == 90
```

<div class="de-case-result" markdown="1">

<div class="de-case-before" markdown="1">

**AVANT**

T06 : 90 min, au-dessus du seuil IQR de 30 min.

</div>

<div class="de-case-after" markdown="1">

**APRÈS / DÉCISION**

T06 : 90 min conservées ; signalement documenté. Le retard réel de 95 min de T04 est également conservé.

</div>

</div>

### 5.2 Trois décisions possibles

<div class="de-recap" markdown="1">

<div markdown="1">

**Erreur confirmée**

850 °C : convertir en manquant après contrôle du contrat.

</div>

<div markdown="1">

**Valeur rare plausible**

90 minutes d'historique : conserver et documenter.

</div>

<div markdown="1">

**Valeur incertaine**

Rechercher la source et appliquer une règle explicite, sans inventer une mesure.

</div>

<div markdown="1">

**Cible extrême**

Ne pas supprimer automatiquement les retards importants : ils font partie du problème.

</div>

</div>

## 6. Observer le résultat et contrôler les transformations

| Train | Gare | Temp. | Hist. | Alerte |
|---|---|---:|---:|---|
| T01 | Rennes | 10 | 0 | faible |
| T02 | Laval | 12 | 5 | faible |
| T03 | Nantes | 13 | 10 | faible |
| T04 | Rennes | 14 | 10 | fort |
| T05 | Laval | 16 | 15 | faible |
| T06 | Nantes | 13 | 90 | moyen |

Ce tableau est une **vue transformée de l’entraînement**, pas le fichier brut. Les transformations statistiques seront automatisées avec un pipeline.

```python
train = df[df.date < "2026-10-15"].copy()
print(train.temp.mean())       # 13
print(train['hist'].median())     # 10
print(train.niveau.mode()[0])  # faible
```

### 6.1 Bilan de toutes les corrections

| Cas | Observation | Action appliquée | Contrôle |
|---|---|---|---|
| T02 | Doublon exact | Suppression de la répétition | 8 trajets uniques |
| T05 | ` laval ` | Normalisation | Laval |
| T06 | 850 °C | NaN, puis moyenne de train | 13 °C imputées |
| T03 | Température absente | Moyenne de train | 13 °C imputées |
| T03 | Historique absent | Médiane de train | 10 min imputées |
| T03 | Niveau absent | Mode de train | faible |
| T06 | Historique extrême | Conservation après examen | 90 min |
| T04 | Cible extrême | Conservation | 95 min |
| Tous | Incident futur | Exclusion | Colonne absente de X |


```python
assert train_impute.shape == (6, 9)
assert not train_impute.isna().any().any()
print(train_impute[["train_id", "gare", "temp", "hist", "niveau"]])
```


Cette vue pédagogique permet de vérifier chaque correction. Le pipeline du chapitre 04 sera ajusté sur train non imputé, pour apprendre lui-même les paramètres.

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
