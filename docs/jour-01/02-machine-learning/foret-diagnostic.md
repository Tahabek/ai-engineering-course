# Random Forest — réguler une forêt d’arbres

!!! abstract "Objectifs pédagogiques"
    Interpréter les scores train/validation, identifier un problème de capacité et choisir un remède propre à cet algorithme.

La forêt réduit souvent la variance par agrégation, mais ses arbres peuvent rester trop simples ou trop flexibles. On reprend exactement le jeu de classification synthétique de l’arbre. Les 100 arbres sont conservés dans toutes les configurations pour isoler l’effet de la profondeur.

## Trois comportements sur les mêmes données

[Comparer les trois représentations côte à côte ↗](../../assets/diagrams/jour-01/ml/foret-trois-regimes.svg)

Chaque modèle est ajusté sur les mêmes 80 points (dont 5 labels inversés volontairement). La validation indépendante contient 240 points avec le bruit des caractéristiques, sans inversion volontaire des labels. Les labels d’entraînement ont donc un bruit supplémentaire connu ; la baisse de validation illustre la sensibilité à ce bruit, et l’écart seul ne prouve pas un surapprentissage. Le fond représente la classe prédite ; les points dessinés sont les données train. Les scores de validation ne servent pas à ajuster les coefficients.

### 1. Sous-apprentissage

![Sous-apprentissage — random-forest](../../assets/diagrams/jour-01/ml/random-forest-sous.svg)

**Diagnostic :** Des arbres de profondeur 1 restent des modèles très simples, même agrégés. **Accuracy train : 87.5% ; validation : 83.8%.**

**Correction / décision :** Augmenter la profondeur des arbres, réduire un `min_samples_leaf` trop élevé, revoir `max_features` si les arbres ne rencontrent pas assez de variables informatives. Augmenter `n_estimators` seulement si la moyenne est encore instable.

### 2. Bon compromis

![Bon ajustement — bon compromis — random-forest](../../assets/diagrams/jour-01/ml/random-forest-bon.svg)

**Diagnostic :** Des arbres de profondeur intermédiaire saisissent mieux les interactions. **Accuracy train : 90.0% ; validation : 89.6%.**

**Correction / décision :** Dans l'exemple, profondeur 2 : 90,0 % / 89,6 %, contre 100,0 % / 88,3 % pour les arbres libres. Comparer les moyennes et écarts-types sur plusieurs plis, ainsi que le coût de calcul.

### 3. Surapprentissage

![Surapprentissage — random-forest](../../assets/diagrams/jour-01/ml/random-forest-sur.svg)

**Diagnostic :** Des arbres libres peuvent encore capter le bruit ; la forêt réduit parfois l’écart par rapport à un arbre unique, mais pas toujours. **Accuracy train : 100.0% ; validation : 88.3%.**

**Correction / décision :** Limiter la profondeur, augmenter `min_samples_leaf`, ajuster `max_features` pour favoriser la diversité si nécessaire, supprimer les variables à fuite ou les identifiants. Collecter davantage de données fiables.

## Courbe de validation

![Comparaison des scores en fonction de la complexité](../../assets/diagrams/jour-01/ml/foret-validation.svg)

| Réglage | Accuracy train | Accuracy validation |
|---|---:|---:|
| 1 | 87.5% | 83.8% |
| 2 | 90.0% | 89.6% |
| libre | 100.0% | 88.3% |

Le bon compromis désigne ici la configuration la mieux placée sur cette validation parmi les candidats comparés, pas un seuil universel. Une erreur élevée se juge aussi face à une baseline, au bruit, à la métrique et au besoin métier. Le test final indépendant reste à constituer dans un véritable projet.

## Diagnostic et remèdes

| Situation | Réglage à essayer |
|---|---|
| Sous-apprentissage | Augmenter la profondeur ou revoir min_samples_leaf et max_features. |
| Surapprentissage | Limiter la profondeur, augmenter min_samples_leaf, ajuster max_features et vérifier les variables. |
| Bon compromis | Confirmer sur un test intact et vérifier les erreurs métier. |

Augmenter n_estimators stabilise généralement la moyenne, avec un coût de calcul supplémentaire. Ce n’est pas le réglage principal pour contrôler la complexité de chaque arbre. max_features influence la diversité ; le nombre d’arbres ne doit pas être confondu avec la profondeur.


## Régler et vérifier le modèle

**Réglages candidats :** `max_depth` dans `[2, 5, 10, None]`, `min_samples_leaf` dans `[1, 5, 10]`, `max_features` dans `['sqrt', 0.5, 1.0]`, `n_estimators` dans `[100, 200]` ; commencer par un sous-ensemble des combinaisons.

**Comment vérifier que la correction fonctionne ?** Comparer scores validation et dispersion des plis ; inspecter les erreurs par groupe. L'OOB est un contrôle auxiliaire si bootstrap est activé, pas un remplacement du test intact.

!!! tip "Ne jamais régler sur le test"
    Comparer les candidats sur la même validation (ou par validation croisée) et ne faire varier qu'un levier à la fois pour comprendre son effet. Une fois la configuration choisie, évaluer sur le jeu de test intact lorsque la tâche le permet. Aucun réglage ne garantit une absence totale de surapprentissage ou de sous-apprentissage.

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
for h in [1, 2, None]:
    model = RandomForestClassifier(n_estimators=100, max_depth=h, max_features="sqrt", random_state=42, n_jobs=1)
    model.fit(X, y)
    print(h, model.score(X, y), model.score(V, v))
```

Les valeurs peuvent varier légèrement selon les versions de scikit-learn. Le bruit artificiel sert uniquement à mettre en évidence les différences.

## Vérifier sa compréhension

<form class="ae-quiz"><fieldset><legend>Pour corriger le surapprentissage, faut-il systématiquement diminuer n_estimators ?</legend>
<label><input type="radio" name="foret-diag" value="0" data-explanation="Moins d’arbres peut augmenter la variance."> Oui</label>
<label><input type="radio" name="foret-diag" value="1" data-correct="true" data-explanation="Exact : profondeur et taille des feuilles sont de meilleurs premiers leviers."> Non : régler la complexité des arbres et vérifier la validation</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>

[Voir la synthèse générale](evaluation.md)
