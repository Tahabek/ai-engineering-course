# 03. Représentation et features

<div class="de-hero" markdown="1">

<p class="de-kicker">DATA ENGINEERING / 03 · FEATURE ENGINEERING</p>

<p class="de-title">Du tableau au vecteur numérique</p>

<p class="de-lead">Comprendre l'encodage, les échelles et les variables qui rendent une observation exploitable par un modèle.</p>

<div class="de-hero-steps"><span><b>01</b> Encoder</span><span><b>02</b> Mettre à l'échelle</span><span><b>03</b> Créer</span><span><b>04</b> Séparer</span></div>

</div>

Un modèle de ML attend une représentation exploitable. Les variables de départ sont de types différents : température, gare, heure, alerte. On doit convertir les catégories et, selon l’algorithme, rendre les échelles comparables.

![Du trajet T03 au vecteur numérique](../../assets/diagrams/jour-01/data/features.svg)

## 1. Représenter les variables catégorielles

### 1.1 Catégories nominales : one-hot encoding

Une catégorie nominale n’a pas d’ordre naturel : Laval, Nantes, Rennes. Les remplacer par 0, 1, 2 pourrait faire croire à un modèle que Rennes est deux fois plus grande que Nantes. Le **one-hot encoding** crée une colonne par catégorie.

| Gare | gare_Laval | gare_Nantes | gare_Rennes |
|---|---:|---:|---:|
| Laval | 1 | 0 | 0 |
| Nantes | 0 | 1 | 0 |
| Rennes | 0 | 0 | 1 |

### 1.2 Catégories ordinales : conserver ou non l'ordre

Une catégorie ordinale admet un ordre, par exemple faible < moyen < fort. Un encodage ordinal est possible si cet ordre est utile, mais attribuer 0, 1, 2 implique aussi des écarts numériques égaux. Dans notre pipeline, nous utilisons le one-hot pour éviter cette hypothèse.

```python
from sklearn.preprocessing import OneHotEncoder
enc = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
enc.fit(train[["gare"]])
print(enc.transform(pd.DataFrame({"gare": ["Nantes"]})))
# [[0. 1. 0.]]
```

`fit` découvre les catégories dans l’entraînement. `transform` applique l’encodage appris. Une gare inconnue donne des zéros pour cette branche avec `handle_unknown="ignore"` ; en production, il faut surveiller ces catégories nouvelles.

### 1.3 Catégories inconnues et cardinalité

Un grand nombre de modalités peut produire une matrice très large. Selon le problème, on peut regrouper des catégories rares ou utiliser d'autres représentations, à condition d'ajuster leur stratégie uniquement sur les données d'entraînement.

### 1.4 Cas pratique — Une gare inconnue en production

**Détecter :** une gare qui n'appartient pas aux catégories apprises. **Décider :** conserver l'ordre et le nombre de features, utiliser handle_unknown="ignore" et signaler la nouvelle catégorie pour le suivi.


```python
# enc a été ajusté sur train dans la section précédente.
nouvelle_gare = pd.DataFrame({"gare": ["Angers"]})
print(enc.transform(nouvelle_gare))
# [[0. 0. 0.]]
```

<div class="de-case-result" markdown="1">

<div class="de-case-before" markdown="1">

**AVANT**

Angers : catégorie inconnue du mini-jeu d'entraînement.

</div>

<div class="de-case-after" markdown="1">

**APRÈS / DÉCISION**

Vecteur [0, 0, 0] pour cette branche. Ne pas refaire fit sur la nouvelle observation.

</div>

</div>
Une catégorie inconnue n'est pas nécessairement une erreur : elle peut être un changement réel du périmètre d'activité.

## 2. Pourquoi changer l’échelle ?

Deux trains diffèrent de 2 °C et de 80 minutes d’historique. Une distance euclidienne brute vaut :

$$
d=\sqrt{2^2+80^2}\approx 80{,}025
$$

La différence en minutes domine la distance, indépendamment de son utilité métier. Les méthodes utilisant des distances (K-Means), des produits scalaires et certains optimiseurs sont sensibles à l’échelle. Les arbres de décision et Random Forest n’exigent généralement pas de standardisation.

![Comparaison des observations avant et après standardisation](../../assets/diagrams/jour-01/data/scaling.svg)

### 2.1 Normalisation Min-Max

$$
x'=\frac{x-x_{min}}{x_{max}-x_{min}}
$$

Avec 10 °C et 16 °C comme minimum et maximum de train :

$$
x'(14)=\frac{14-10}{16-10}=\frac23\approx0{,}667
$$

Les valeurs de train sont ramenées à [0,1]. Une nouvelle observation peut dépasser cet intervalle. Si toutes les valeurs sont identiques, le dénominateur est nul : le transformateur logiciel doit gérer ce cas.

### 2.2 Standardisation (z-score)

$$
z=\frac{x-\mu}{\sigma}\qquad\sigma=\sqrt{\frac1n\sum_{i=1}^{n}(x_i-\mu)^2}
$$

Après imputation, les températures d’entraînement sont 10, 12, 13, 14, 16, 13. La moyenne est 13, l’écart-type population est $\sqrt{20/6}\approx1{,}826$. Pour 14 °C :

$$
z=\frac{14-13}{1{,}826}\approx0{,}548
$$

| Méthode | Résultat pour 14 °C | Particularité |
|---|---:|---|
| Min-Max | 0,667 | Bornes de train utilisées |
| StandardScaler | 0,548 | Centrage et écart-type de train |
| RobustScaler | Dépend de la médiane et de l’IQR | Moins sensible aux extrêmes |

`StandardScaler` utilise l’écart-type population (ddof=0). Les deux transformations n’ont pas la même signification. Elles ne rendent pas forcément la distribution gaussienne et n’éliminent pas les valeurs extrêmes.

### 2.3 Comparer les transformations selon le modèle

| Famille | Sensibilité typique aux échelles |
|---|---|
| KNN, K-Means | Forte : les distances dépendent des unités |
| Régression avec régularisation | Les échelles influencent la pénalisation des coefficients |
| Réseaux de neurones | La mise à l'échelle facilite souvent l'optimisation |
| Arbres, Random Forest | Généralement faible pour les transformations monotones usuelles |

![Chaîne de représentation de T03, depuis les variables mixtes jusqu'aux dix valeurs numériques et à la cible séparée](../../assets/diagrams/jour-01/data/feature-vector.svg){ .de-diagram }

[Ouvrir le schéma en grand format ↗](../../assets/diagrams/jour-01/data/feature-vector.svg)

### 2.4 Cas pratique — Appliquer le changement d'échelle à 14 °C

**Décider :** utiliser le StandardScaler lorsque l'algorithme est sensible aux échelles. Ajuster sur les températures d'entraînement imputées, puis transformer la valeur 14 °C.


```python
from sklearn.preprocessing import StandardScaler
t = train[["temp"]].fillna(train["temp"].mean())
scaler = StandardScaler().fit(t)
print(scaler.transform(pd.DataFrame({"temp": [14]})).round(3))
# [[0.548]]
```

<div class="de-case-result" markdown="1">

<div class="de-case-before" markdown="1">

**AVANT**

14 °C : unité physique d'origine.

</div>

<div class="de-case-after" markdown="1">

**APRÈS / DÉCISION**

0,548 : coordonnée standardisée sans unité. La donnée brute reste disponible pour l'interprétation.

</div>

</div>

## 3. Feature engineering

Créer des variables à partir de l’information disponible peut rendre la tâche plus simple. Par exemple, on construit `pointe` à partir de l’heure de départ prévue. Dans notre scénario : 7–9 h ou 17–19 h (bornes incluses) → 1, sinon 0. Ces plages sont un choix pédagogique et doivent être validées en production.

```python
h = train["heure"]
train["pointe"] = (h.between(7, 9) | h.between(17, 19)).astype(int)
```

Pour T03, 18 h → pointe = 1. Pour T05, 14 h → pointe = 0. La règle est déterministe et ne consulte aucune cible. Dans une application réelle, les horaires sont cycliques : 23 h et 0 h sont proches. On pourrait utiliser des variables sinus/cosinus en approfondissement.

### 3.1 Représenter une heure comme une variable cyclique

Une heure est périodique : minuit suit 23 h. Une représentation possible est :

$
h_{sin}=\sin(2\pi h/24),\qquad h_{cos}=\cos(2\pi h/24)
$

Ces deux variables situent l'heure sur un cercle. Cette représentation est une piste d'approfondissement, **non utilisée dans notre matrice de dix variables**, qui conserve l'indicateur de pointe.

### 3.2 Contrôler chaque feature

<div class="de-focus" markdown="1">

<p class="de-kicker">CHECKLIST</p>

**Disponibilité · pertinence · stabilité · coût.** Une feature doit être calculable lors de l'inférence, apporter une information utile et rester reproductible.

</div>

## 4. Séparer X et y

Le vecteur d’entrée de T03 contient les variables préparées. Sa cible de régression est `retard = 20`. Pour une classification, on pourrait créer une cible binaire avec le seuil pédagogique de la partie 0 : retard strictement supérieur à 10 min → 1, sinon 0.

```python
X = train[["temp", "hist", "arrets", "gare", "niveau", "pointe"]]
y = train["retard"]
y_class = (y > 10).astype(int)
```

Le modèle ne doit jamais recevoir `retard` comme variable explicative. Nous n’utilisons pas non plus `train_id` ni la date brute parmi les entrées de ce mini-exemple.


## 5. Vérifier sa compréhension

<form class="ae-quiz"><fieldset><legend>Comment représenter la gare Nantes sans introduire un ordre artificiel ?</legend>
<label><input type="radio" name="feature1" value="0" data-explanation="Un numéro pourrait introduire un ordre ou une distance."> Par un numéro arbitraire 2</label>
<label><input type="radio" name="feature1" value="1" data-correct="true" data-explanation="Le one-hot représente chaque gare sans ordre naturel."> Par trois indicateurs 0, 1, 0</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>

[Continuer → Séparation et pipelines](pipelines.md){ .md-button .md-button--primary }
