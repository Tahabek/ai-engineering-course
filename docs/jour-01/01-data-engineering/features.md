# 03. Représentation et features

Un modèle de ML attend une représentation exploitable. Les variables de départ sont de types différents : température, gare, heure, alerte. On doit convertir les catégories et, selon l’algorithme, rendre les échelles comparables.

![Du trajet T03 au vecteur numérique](../../assets/diagrams/jour-01/data/features.svg)

## 1. Catégories nominales et ordinales

Une catégorie nominale n’a pas d’ordre naturel : Laval, Nantes, Rennes. Les remplacer par 0, 1, 2 pourrait faire croire à un modèle que Rennes est deux fois plus grande que Nantes. Le **one-hot encoding** crée une colonne par catégorie.

| Gare | gare_Laval | gare_Nantes | gare_Rennes |
|---|---:|---:|---:|
| Laval | 1 | 0 | 0 |
| Nantes | 0 | 1 | 0 |
| Rennes | 0 | 0 | 1 |

Une catégorie ordinale admet un ordre, par exemple faible < moyen < fort. Un encodage ordinal est possible si cet ordre est utile, mais attribuer 0, 1, 2 implique aussi des écarts numériques égaux. Dans notre pipeline, nous utilisons le one-hot pour éviter cette hypothèse.

```python
from sklearn.preprocessing import OneHotEncoder
enc = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
enc.fit(train[["gare"]])
print(enc.transform(pd.DataFrame({"gare": ["Nantes"]})))
# [[0. 1. 0.]]
```

`fit` découvre les catégories dans l’entraînement. `transform` applique l’encodage appris. Une gare inconnue donne des zéros pour cette branche avec `handle_unknown="ignore"` ; en production, il faut surveiller ces catégories nouvelles.

## 2. Pourquoi changer l’échelle ?

Deux trains diffèrent de 2 °C et de 80 minutes d’historique. Une distance euclidienne brute vaut :

$$
d=\sqrt{2^2+80^2}\approx 80{,}025
$$

La différence en minutes domine la distance, indépendamment de son utilité métier. Les méthodes utilisant des distances (K-Means), des produits scalaires et certains optimiseurs sont sensibles à l’échelle. Les arbres de décision et Random Forest n’exigent généralement pas de standardisation.

![Comparaison des observations avant et après standardisation](../../assets/diagrams/jour-01/data/scaling.svg)

### Normalisation Min-Max

$$
x'=\frac{x-x_{min}}{x_{max}-x_{min}}
$$

Avec 10 °C et 16 °C comme minimum et maximum de train :

$$
x'(14)=\frac{14-10}{16-10}=\frac23\approx0{,}667
$$

Les valeurs de train sont ramenées à [0,1]. Une nouvelle observation peut dépasser cet intervalle. Si toutes les valeurs sont identiques, le dénominateur est nul : le transformateur logiciel doit gérer ce cas.

### Standardisation (z-score)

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

## 3. Feature engineering

Créer des variables à partir de l’information disponible peut rendre la tâche plus simple. Par exemple, on construit `pointe` à partir de l’heure de départ prévue. Dans notre scénario : 7–9 h ou 17–19 h (bornes incluses) → 1, sinon 0. Ces plages sont un choix pédagogique et doivent être validées en production.

```python
h = train["heure"]
train["pointe"] = (h.between(7, 9) | h.between(17, 19)).astype(int)
```

Pour T03, 18 h → pointe = 1. Pour T05, 14 h → pointe = 0. La règle est déterministe et ne consulte aucune cible. Dans une application réelle, les horaires sont cycliques : 23 h et 0 h sont proches. On pourrait utiliser des variables sinus/cosinus en approfondissement.

## 4. Séparer X et y

Le vecteur d’entrée de T03 contient les variables préparées. Sa cible de régression est `retard = 20`. Pour une classification, on pourrait créer une cible binaire avec le seuil pédagogique de la partie 0 : retard strictement supérieur à 10 min → 1, sinon 0.

```python
X = train[["temp", "hist", "arrets", "gare", "niveau", "pointe"]]
y = train["retard"]
y_class = (y > 10).astype(int)
```

Le modèle ne doit jamais recevoir `retard` comme variable explicative. Nous n’utilisons pas non plus `train_id` ni la date brute parmi les entrées de ce mini-exemple.


<form class="ae-quiz"><fieldset><legend>Comment représenter la gare Nantes sans introduire un ordre artificiel ?</legend>
<label><input type="radio" name="feature1" value="0" data-explanation="Un numéro pourrait introduire un ordre ou une distance."> Par un numéro arbitraire 2</label>
<label><input type="radio" name="feature1" value="1" data-correct="true" data-explanation="Le one-hot représente chaque gare sans ordre naturel."> Par trois indicateurs 0, 1, 0</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>

[Continuer → Séparation et pipelines](pipelines.md){ .md-button .md-button--primary }
