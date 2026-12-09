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

```python
df["gare"] = df["gare"].str.strip().str.title()
df = df.drop_duplicates().copy()
assert not df.duplicated(["train_id", "date"]).any()
df.loc[~df["temp"].between(-60, 60), "temp"] = float("nan")
df = df.drop(columns="incident_futur")
```

`strip()` enlève les espaces externes, `title()` harmonise la casse dans ce mini-jeu. `drop_duplicates()` retire les lignes exactement identiques ; si deux lignes partagent une clé mais se contredisent, il faut rechercher leur provenance plutôt que choisir arbitrairement. `between` vérifie la borne de température. Le 850 devient une valeur absente, pas une valeur inventée. L’incident futur est retiré des entrées.

![Nettoyage, séparation puis imputation](../../assets/diagrams/jour-01/data/nettoyage.svg)

## 3. Séparer avant d’imputer

Dans les exemples suivants, nous n’utilisons que les six trajets T01–T06 pour calculer des statistiques. T07 et T08 sont réservés à la validation et au test. Le chapitre Séparation et pipelines détaillera le protocole.

## 4. Traiter les données manquantes

Une valeur absente n’est pas nécessairement égale à zéro. On peut supprimer une ligne si cela est justifié, la compléter à partir d’une source fiable, imputer une valeur statistique, ou utiliser un modèle qui accepte les valeurs absentes. Le choix dépend du mécanisme d’absence et de l’impact sur le problème.

### 4.1 Imputation par la moyenne (mean)

Pour les températures observées du train : 10, 12, 14 et 16 °C.

$$
\bar{x}=\frac{1}{n}\sum_{i=1}^{n} x_i=\frac{10+12+14+16}{4}=13
$$

$n$ est le nombre de valeurs disponibles. Nous imputons T03 et T06 à 13 °C. La moyenne est simple, mais sensible aux valeurs extrêmes.

### 4.2 Imputation par la médiane (median)

On trie les retards historiques : 0, 5, **10**, 15, 90. La médiane est la valeur du milieu (ou la moyenne des deux centrales pour un effectif pair). Elle vaut 10 min, contre une moyenne de 24 min. On impute T03 à 10.

![Comparaison moyenne et médiane et boîte à moustaches](../../assets/diagrams/jour-01/data/outliers.svg)

### 4.3 Imputation par le mode (most frequent)

Pour l’alerte, les catégories connues sont faible, faible, fort, faible, moyen. La plus fréquente est **faible** (3 sur 5). T03 reçoit cette catégorie. En présence d’égalité, on doit définir une règle reproductible. Il peut être préférable d’utiliser une catégorie « inconnu » si l’absence a un sens propre.

| Stratégie | T03 temp | T03 hist | T03 alerte |
|---|---:|---:|---|
| Valeur brute | — | — | — |
| Imputation retenue | 13 °C | 10 min | faible |

L’imputation est une approximation, pas une observation réelle. On peut ajouter un indicateur de manquant si cela apporte une information utile, à vérifier sur validation.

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

### 5.1 Trois décisions possibles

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
