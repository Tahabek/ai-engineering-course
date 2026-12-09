# 04. Séparation et pipelines

<div class="de-hero" markdown="1">

<p class="de-kicker">DATA ENGINEERING / 04 · REPRODUCIBLE PIPELINES</p>

<p class="de-title">Apprendre une fois, transformer partout</p>

<p class="de-lead">Construire une préparation qui respecte le temps, évite les fuites et s'applique de manière identique en production.</p>

<div class="de-hero-steps"><span><b>01</b> Séparer</span><span><b>02</b> Ajuster</span><span><b>03</b> Transformer</span><span><b>04</b> Déployer</span></div>

</div>

## 1. La fuite d’information (data leakage)

Un modèle peut afficher un excellent score parce qu’il a reçu des informations qui ne seront pas disponibles lors de son utilisation. Un score artificiellement élevé n’est pas une preuve d’intelligence.

![Chronologie avant et après la prédiction](../../assets/diagrams/jour-01/data/leakage.svg)

Dans Rail Intelligence, l’incident constaté après le départ est interdit dans les entrées. Le retard réel est une cible historique autorisée pour l’apprentissage, mais jamais une entrée au moment de la prédiction. Il existe aussi une fuite plus discrète : calculer la moyenne ou l’écart-type sur l’ensemble des observations, y compris celles réservées au test.

### 1.1 Trois formes de fuite d'information

<div class="de-recap" markdown="1">

<div markdown="1">

**Fuite de cible**

Le retard réel est introduit dans X au lieu d'être conservé dans y.

</div>

<div markdown="1">

**Fuite temporelle**

Un incident constaté après le départ est utilisé pour prédire avant le départ.

</div>

<div markdown="1">

**Fuite de prétraitement**

La moyenne, l'encodage ou la mise à l'échelle sont appris aussi sur le test.

</div>

<div markdown="1">

**Fuite entre groupes**

Des observations quasi identiques ou liées au même événement se trouvent dans deux ensembles.

</div>

</div>

## 2. Trois ensembles, trois rôles

![Découpage chronologique en six observations train, une validation et une test](../../assets/diagrams/jour-01/data/split.svg)

| Ensemble | Dates | Rôle |
|---|---|---|
| Entraînement | 12–14 octobre | Apprendre les statistiques de préparation et les paramètres du modèle |
| Validation | 15 octobre | Comparer les modèles et régler les hyperparamètres |
| Test | 16 octobre | Estimer la performance finale sur le futur, une fois les choix arrêtés |

Ce découpage de 6/1/1 illustre le principe seulement. Une observation de validation ou de test ne permet pas une évaluation statistique sérieuse. En TP, il faudra un jeu beaucoup plus grand. Pour les données temporelles, on évite de mélanger passé et futur ; on utilise des dates de coupure et éventuellement une fenêtre glissante de validation. Les données liées au même événement ne doivent pas se retrouver des deux côtés d’une coupure de manière à divulguer la cible.

```python
train = df[df.date < "2026-10-15"].copy()
val = df[df.date == "2026-10-15"].copy()
test = df[df.date >= "2026-10-16"].copy()
assert (len(train), len(val), len(test)) == (6, 1, 1)
```

### 2.1 Choisir la séparation adaptée au contexte

Une séparation aléatoire peut convenir si les observations sont suffisamment indépendantes et que l'ordre temporel n'est pas pertinent. Des observations liées à un même individu ou événement demandent souvent une séparation par groupe. Pour Rail Intelligence, le temps impose une séparation chronologique.

## 3. Fit, transform et fit_transform

| Opération | Signification | Ensemble |
|---|---|---|
| `fit()` | Apprendre les paramètres de transformation | Train |
| `transform()` | Appliquer les paramètres déjà appris | Train, validation, test, nouvelle observation |
| `fit_transform()` | Apprendre puis appliquer | Train uniquement |

Par exemple, la moyenne de température apprise est 13 °C. Même si la validation contient 15 °C et le test 18 °C, la moyenne utilisée pour imputer une nouvelle température absente demeure 13 °C. Ne jamais refaire `fit` séparément sur le test.

### 3.1 Le flux à ne jamais inverser

![Préprocesseur ajusté sur le train uniquement, puis appliqué au train, à la validation, au test et à une observation nouvelle](../../assets/diagrams/jour-01/data/fit-transform.svg){ .de-diagram }

[Ouvrir le schéma en grand format ↗](../../assets/diagrams/jour-01/data/fit-transform.svg)

### 3.2 Cas pratique — Corriger une fuite de prétraitement

**Mauvaise approche :** calculer une moyenne de température sur les huit trajets avant séparation. Elle vaut environ 14,17 °C après retrait des valeurs invalides. Elle intègre la validation et le test.

**Bonne approche :** apprendre sur les six trajets train uniquement, puis réutiliser le même transformateur.


```python
from sklearn.impute import SimpleImputer
imp = SimpleImputer(strategy="mean")
imp.fit(train[["temp"]])
print(imp.statistics_)  # [13.]
nouveau = pd.DataFrame({"temp": [float("nan")]})
print(imp.transform(nouveau))  # [[13.]]
```

<div class="de-case-result" markdown="1">

<div class="de-case-before" markdown="1">

**AVANT**

Moyenne globale : utilise des observations futures.

</div>

<div class="de-case-after" markdown="1">

**APRÈS / DÉCISION**

Moyenne apprise : 13 °C. Toute température absente est imputée avec cette valeur tant que le préprocesseur n'est pas réentraîné.

</div>

</div>

## 4. Construire un pipeline avec scikit-learn

### 4.1 Définir les branches de transformation

Un pipeline enchaîne plusieurs opérations. Un `ColumnTransformer` répartit les variables selon leur type, puis concatène les résultats. La même recette est appliquée au passé et aux nouvelles entrées.

![Branches de transformation pour variables numériques et catégories](../../assets/diagrams/jour-01/data/pipeline.svg)

```python
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline

def num(strategy):
    return Pipeline([
        ("imp", SimpleImputer(strategy=strategy)),
        ("scale", StandardScaler()),
    ])

cat = Pipeline([
    ("imp", SimpleImputer(strategy="most_frequent")),
    ("enc", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
])

prep = ColumnTransformer([
    ("temp", num("mean"), ["temp"]),
    ("hist", num("median"), ["hist", "arrets"]),
    ("cat", cat, ["gare", "niveau"]),
    ("pointe", "passthrough", ["pointe"]),
], verbose_feature_names_out=False)
```

### 4.2 Appliquer les règles et ajuster sur train

Avant d'appeler `prep`, on applique la règle `pointe` aux trois ensembles séparément, sans apprendre de statistiques. La fonction `num` crée un pipeline d’imputation puis de mise à l’échelle. Les catégories passent par une autre branche ; `passthrough` conserve l’indicateur de pointe. Les colonnes non sélectionnées sont écartées par défaut.

```python
for part in (train, val, test):
    h = part["heure"]
    part["pointe"] = (h.between(7, 9) | h.between(17, 19)).astype(int)

features = ["temp", "hist", "arrets", "gare", "niveau", "pointe"]
X_train = prep.fit_transform(train[features])
X_val = prep.transform(val[features])
X_test = prep.transform(test[features])
y_train = train["retard"]
```

### 4.3 Intégrer le modèle dans le pipeline

Pour la validation croisée, le préprocesseur et le modèle devront être réunis dans un même objet. Cela permet d'ajuster la préparation uniquement sur le sous-ensemble d'entraînement de chaque pli. Pour des données temporelles, les plis doivent eux-mêmes respecter la chronologie.

```python
from sklearn.linear_model import LinearRegression

systeme = Pipeline([
    ("preparation", prep),
    ("modele", LinearRegression()),
])
# X contient ici les six features brutes, dont pointe.
# Exemple d'architecture uniquement : six trajets ne suffisent pas
# pour valider un modèle réel.
```

## 5. Résultat numérique exact

| Variable | T03 |
|---|---:|
| temp | 0,000 |
| hist | −0,377 |
| arrets | 0,781 |
| gare_Laval | 0 |
| gare_Nantes | 1 |
| gare_Rennes | 0 |
| niveau_faible | 1 |
| niveau_fort | 0 |
| niveau_moyen | 0 |
| pointe | 1 |

La matrice X_train est de dimension 6 × 10 et y_train contient 6 valeurs ; X_val et X_test ont chacune 1 ligne et 10 colonnes. La cible de T03 est 20 min, conservée séparément. Les valeurs sont arrondies uniquement pour l’affichage.

### 5.1 Vérifier les dimensions

```python
assert X_train.shape == (6, 10)
assert X_val.shape == X_test.shape == (1, 10)
print(prep.get_feature_names_out())
```

Contrôler également l'ordre des colonnes et le type des entrées : une matrice de bonne dimension peut encore contenir des variables dans le mauvais ordre.

## 6. Reproductibilité et contrôle

```python
import joblib
joblib.dump(prep, "preprocessor.joblib")
```

En production, conserver le schéma des entrées, la version des données, les règles de contrôle, le code et les versions des bibliothèques. Il faut également reproduire les transformations déterministes (par exemple `pointe`) avant l’appel au préprocesseur. Ne charger des fichiers joblib que depuis une source de confiance ; ce format peut exécuter du code lors du chargement. Dans la partie ML, nous réunirons préparation et modèle dans un même pipeline pour la validation croisée, afin que le préprocesseur soit réappris dans chaque pli.

### 6.1 Ce qu'il faut versionner

<div class="de-recap" markdown="1">

<div markdown="1">

**Données**

Version, provenance, dates de coupure et contrat d'entrée.

</div>

<div markdown="1">

**Transformations**

Code des règles, paramètres appris et ordre des colonnes.

</div>

<div markdown="1">

**Environnement**

Versions Python et des bibliothèques, configuration et tests.

</div>

<div markdown="1">

**Évaluation**

Protocole, métriques, limites et résultats sur données inédites.

</div>

</div>

## 7. Qualité, biais et représentativité

Les six observations ne représentent pas tout le trafic ferroviaire. Si une gare, une saison ou les situations perturbées sont sous-représentées, le modèle risque d’être moins fiable dans ces conditions. Documenter les sources, mesurer les distributions par sous-groupe sur des données adaptées, et surveiller les changements de distribution. L’absence de données personnelles dans ce mini-jeu ne dispense pas de vérifier les droits et la finalité de collecte sur le vrai projet.


<form class="ae-quiz"><fieldset><legend>Une température manque dans le test. Quelle moyenne utilise-t-on ?</legend>
<label><input type="radio" name="pipe1" value="0" data-explanation="Le test ne doit pas participer à l’apprentissage des transformations."> Celle du test</label>
<label><input type="radio" name="pipe1" value="1" data-correct="true" data-explanation="On réutilise le préprocesseur déjà ajusté."> 13 °C, apprise sur train</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>

<form class="ae-quiz"><fieldset><legend>Pourquoi ne pas entraîner un modèle fiable sur ces huit trajets ?</legend>
<label><input type="radio" name="pipe2" value="0" data-explanation="Le tableau est valide pour la démonstration."> Le CSV est inutilisable</label>
<label><input type="radio" name="pipe2" value="1" data-correct="true" data-explanation="Il sert à comprendre les transformations, pas à valider un modèle réel."> Le jeu est trop petit et non représentatif</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>

## 8. Reproduire la démonstration

Télécharge [le CSV brut](../../assets/downloads/jour-01/data/railway_raw_cours.csv) et [le script complet](../../assets/downloads/jour-01/data/railway_preparation_cours.py) dans le même dossier. Dans un environnement Python de TP :

```bash
python -m pip install pandas numpy "scikit-learn>=1.2" matplotlib
python railway_preparation_cours.py
```

Le script affiche l’audit, les statistiques et la matrice transformée. Il contient des assertions sur le résultat de T03. La préparation est maintenant définie : le TP1 permettra de la pratiquer sur un jeu plus conséquent.

??? note "Références techniques"
    - [Scikit-learn — Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html)
    - [Scikit-learn — Pipelines and composite estimators](https://scikit-learn.org/stable/modules/compose.html)
    - [Scikit-learn — Preprocessing data](https://scikit-learn.org/stable/modules/preprocessing.html)
    - [Pandas — Documentation](https://pandas.pydata.org/docs/)

[Continuer → TP1 — Préparer les données](../tp1/index.md){ .md-button .md-button--primary }
