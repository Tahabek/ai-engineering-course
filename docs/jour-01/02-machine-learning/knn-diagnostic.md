# KNN — quand le voisinage devient trop petit ou trop grand

!!! abstract "Objectifs pédagogiques"
    Interpréter les scores train/validation, identifier un problème de capacité et choisir un remède propre à cet algorithme.

Dans la reconnaissance de fruits, une observation atypique (fruit mal étiqueté) peut perturber le vote. Le nuage synthétique ci-dessous utilise deux caractéristiques abstraites de même ordre de grandeur. Les classes A/B représentent ici des catégories fictives.

## Trois comportements sur les mêmes données

[Comparer les trois représentations côte à côte ↗](../../assets/diagrams/jour-01/ml/knn-trois-regimes.svg)

Chaque modèle est ajusté sur les mêmes 80 points (dont 5 labels inversés volontairement). La validation indépendante contient 240 points avec le bruit des caractéristiques, sans inversion volontaire des labels. Les labels d’entraînement ont donc un bruit supplémentaire connu ; la baisse de validation illustre la sensibilité à ce bruit, et l’écart seul ne prouve pas un surapprentissage. Le fond représente la classe prédite ; les points dessinés sont les données train. Les scores de validation ne servent pas à ajuster les coefficients.

### 1. Sous-apprentissage

![Sous-apprentissage — knn](../../assets/diagrams/jour-01/ml/knn-sous.svg)

**Diagnostic :** Un très grand k dilue les groupes locaux : presque tous les voisins votent ensemble. **Accuracy train : 51.2% ; validation : 50.0%.**

**Correction / décision :** Réduire `n_neighbors` progressivement (79 → 21 → 11 → 7 par exemple). Vérifier que les distances sont pertinentes : normaliser les échelles, retirer les variables non informatives et choisir une distance adaptée.

### 2. Bon compromis

![Bon ajustement — bon compromis — knn](../../assets/diagrams/jour-01/ml/knn-bon.svg)

**Diagnostic :** Un k intermédiaire lisse les fluctuations locales tout en respectant les groupes. **Accuracy train : 88.8% ; validation : 89.2%.**

**Correction / décision :** Dans l'exemple, k=7 donne 88,8 % / 89,2 %, contre 100 % / 79,6 % avec k=1. Garder la valeur qui généralise et dont la latence reste acceptable.

### 3. Surapprentissage

![Surapprentissage — knn](../../assets/diagrams/jour-01/ml/knn-sur.svg)

**Diagnostic :** Avec k=1, chaque point train vote pour lui-même ; un label erroné crée une petite région parasite. **Accuracy train : 100.0% ; validation : 79.6%.**

**Correction / décision :** Augmenter `n_neighbors` (1 → 3 → 7 → 11). Tester `weights='uniform'` pour lisser les voisins ; la pondération par distance peut au contraire renforcer les points proches, donc la valider séparément. Corriger les labels bruités et enrichir les données représentatives.

## Courbe de validation

![Comparaison des scores en fonction de la complexité](../../assets/diagrams/jour-01/ml/knn-validation.svg)

| Réglage | Accuracy train | Accuracy validation |
|---|---:|---:|
| 79 | 51.2% | 50.0% |
| 7 | 88.8% | 89.2% |
| 1 | 100.0% | 79.6% |

Le bon compromis désigne ici la configuration la mieux placée sur cette validation parmi les candidats comparés, pas un seuil universel. Une erreur élevée se juge aussi face à une baseline, au bruit, à la métrique et au besoin métier. Le test final indépendant reste à constituer dans un véritable projet.

## Diagnostic et remèdes

| Situation | Réglage à essayer |
|---|---|
| Sous-apprentissage | Diminuer k ; vérifier les variables et leur échelle. |
| Surapprentissage | Augmenter k, tester des poids uniformes, corriger les labels et ajouter des observations ; la pondération par distance est à valider séparément. |
| Bon compromis | Confirmer sur un test intact et vérifier les erreurs métier. |

Le choix de k dépend du nombre de points, de la métrique et de la distribution. Ajuster le scaler seulement sur train (dans chaque pli). Un k impair limite certaines égalités en binaire, sans éliminer tous les cas de distances égales.


## Régler et vérifier le modèle

**Réglages candidats :** `n_neighbors` dans `[1, 3, 5, 7, 11, 21]` (toutes les valeurs doivent être inférieures ou égales à la taille du plus petit pli train) ; `weights` uniform/distance ; distance euclidienne ou Manhattan.

**Comment vérifier que la correction fonctionne ?** Observer une hausse du score validation sans chute excessive du score train ; comparer F1 et latence. Conserver le scaler ajusté uniquement sur train.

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
for h in [79, 7, 1]:
    model = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=h))
    model.fit(X, y)
    print(h, model.score(X, y), model.score(V, v))
```

Les valeurs peuvent varier légèrement selon les versions de scikit-learn. Le bruit artificiel sert uniquement à mettre en évidence les différences.

## Vérifier sa compréhension

<form class="ae-quiz"><fieldset><legend>Le modèle k=1 est parfait sur train. Est-il forcément le meilleur ?</legend>
<label><input type="radio" name="knn-diag" value="0" data-explanation="Le point est son propre voisin ; il peut mémoriser le bruit."> Oui</label>
<label><input type="radio" name="knn-diag" value="1" data-correct="true" data-explanation="Oui, la validation estime la capacité à traiter de nouveaux points."> Non, comparer la validation</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>

[Voir la synthèse générale](evaluation.md)

## Autre expérience : vérifier que le meilleur k dépend du jeu

KNN avec un voisin mémorise les labels locaux. Avec un nombre très grand de voisins, la décision est trop lissée. Ici les frontières sont réellement calculées sur 75 observations fictives, puis évaluées sur 165 observations indépendantes. Les fonds colorés indiquent la classe prédite.

![Frontières KNN pour k égal à 65, 9 et 1](../../assets/diagrams/jour-01/ml/knn-generalisation.svg)

| k | Accuracy train | Accuracy validation |
|---:|---:|---:|
| 65 | 77.3% | 74.5% |
| 9 | 92.0% | 96.4% |
| 1 | 100.0% | 86.1% |

Le modèle avec k=1 obtient 100 % sur ses données d'entraînement (chaque point est son propre voisin), mais il n'obtient pas le meilleur score de validation. Ces observations illustrent un compromis : k=9 n'est pas une valeur universellement optimale.

![Choisir la complexité pour KNN, arbre et régression](../../assets/diagrams/jour-01/ml/diagnostic-algorithmes.svg)

