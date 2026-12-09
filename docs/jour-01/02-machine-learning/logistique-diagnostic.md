# Classification — diagnostiquer la régression logistique

!!! abstract "Objectifs pédagogiques"
    Interpréter les scores train/validation, identifier un problème de capacité et choisir un remède propre à cet algorithme.

La régression logistique peut manquer une frontière courbe, ou devenir trop flexible après création de nombreuses features polynomiales. Dans l’exemple de réussite à l’examen, les deux caractéristiques pourraient être le temps de révision et un score de maîtrise. Le nuage ci-dessous est une expérience synthétique indépendante, pas un modèle réel des étudiants.

## Trois comportements sur les mêmes données

![Frontières de décision calculées avec trois configurations](../../assets/diagrams/jour-01/ml/logistique-trois-regimes.svg)

Chaque modèle est ajusté sur les mêmes 80 points (dont 5 labels inversés volontairement). La validation indépendante contient 240 points avec le bruit des caractéristiques, sans inversion volontaire des labels. Les labels d’entraînement ont donc un bruit supplémentaire connu ; la baisse de validation illustre la sensibilité à ce bruit, et l’écart seul ne prouve pas un surapprentissage. Le fond représente la classe prédite ; les points dessinés sont les données train. Les scores de validation ne servent pas à ajuster les coefficients.

### 1. Sous-apprentissage

Frontière linéaire : elle ne peut pas suivre la courbure des groupes. **Accuracy train : 85.0% ; validation : 84.2%.**

### 2. Bon compromis

Avec quelques interactions polynomiales, la frontière épouse la tendance sans suivre chaque erreur. **Accuracy train : 90.0% ; validation : 93.3%.**

### 3. Surapprentissage

Avec un degré élevé et une pénalité faible, la frontière peut se déformer pour suivre les labels bruités. **Accuracy train : 97.5% ; validation : 85.4%.**

## Courbe de validation

![Comparaison des scores en fonction de la complexité](../../assets/diagrams/jour-01/ml/logistique-validation.svg)

| Réglage | Accuracy train | Accuracy validation |
|---|---:|---:|
| 1 | 85.0% | 84.2% |
| 3 | 90.0% | 93.3% |
| 12 | 97.5% | 85.4% |

Le bon compromis désigne ici la configuration la mieux placée sur cette validation parmi les candidats comparés, pas un seuil universel. Une erreur élevée se juge aussi face à une baseline, au bruit, à la métrique et au besoin métier. Le test final indépendant reste à constituer dans un véritable projet.

## Diagnostic et remèdes

| Situation | Réglage à essayer |
|---|---|
| Sous-apprentissage | Ajouter des features pertinentes ou un degré modéré ; diminuer une pénalité trop forte. |
| Surapprentissage | Choisir un degré inférieur et/ou diminuer C ; standardiser dans un pipeline. |
| Bon compromis | Confirmer sur un test intact et vérifier les erreurs métier. |

Dans scikit-learn, C est l’inverse de la force de régularisation : C petit = pénalité forte. Modifier C et le degré séparément ou par recherche sur grille. Le seuil de décision contrôle les faux positifs et négatifs mais ne change pas les coefficients appris.

## Reproduire en Python

```python
from sklearn.datasets import make_moons
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler, PolynomialFeatures
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

X, y = make_moons(n_samples=80, noise=.27, random_state=8)
V, v = make_moons(n_samples=240, noise=.27, random_state=28)
y[[3,12,25,48,66]] = 1 - y[[3,12,25,48,66]]
for h in [1, 3, 12]:
    model = make_pipeline(PolynomialFeatures(h, include_bias=False), StandardScaler(), LogisticRegression(C=100, max_iter=5000))
    model.fit(X, y)
    print(h, model.score(X, y), model.score(V, v))
```

Les valeurs peuvent varier légèrement selon les versions de scikit-learn. Le bruit artificiel sert uniquement à mettre en évidence les différences.

## Vérifier sa compréhension

<form class="ae-quiz"><fieldset><legend>Le seuil de décision seul permet-il de réparer une frontière mal apprise ?</legend>
<label><input type="radio" name="logistique-diag" value="0" data-explanation="Le seuil déplace la décision mais ne réapprend pas le modèle."> Oui, toujours</label>
<label><input type="radio" name="logistique-diag" value="1" data-correct="true" data-explanation="Exact : les coefficients et la représentation sont déterminants."> Non : revoir les features et la régularisation</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>

[Voir la synthèse générale](evaluation.md)
