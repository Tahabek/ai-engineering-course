# Decision Tree — contrôler la profondeur

!!! abstract "Objectifs pédagogiques"
    Interpréter les scores train/validation, identifier un problème de capacité et choisir un remède propre à cet algorithme.

Pour décider si un match est maintenu, un arbre apprend des coupures à partir de la météo. Une seule question est parfois trop simple ; une suite de questions très spécifique peut mémoriser les matchs passés. Le nuage synthétique ci-dessous montre l’effet de coupures sur deux caractéristiques abstraites.

## Trois comportements sur les mêmes données

[Comparer les trois représentations côte à côte ↗](../../assets/diagrams/jour-01/ml/arbre-trois-regimes.svg)

Chaque modèle est ajusté sur les mêmes 80 points (dont 5 labels inversés volontairement). La validation indépendante contient 240 points avec le bruit des caractéristiques, sans inversion volontaire des labels. Les labels d’entraînement ont donc un bruit supplémentaire connu ; la baisse de validation illustre la sensibilité à ce bruit, et l’écart seul ne prouve pas un surapprentissage. Le fond représente la classe prédite ; les points dessinés sont les données train. Les scores de validation ne servent pas à ajuster les coefficients.

### 1. Sous-apprentissage

![Sous-apprentissage — decision-tree](../../assets/diagrams/jour-01/ml/decision-tree-sous.svg)

**Diagnostic :** Une seule coupure ne saisit pas toutes les interactions. **Accuracy train : 86.2% ; validation : 81.7%.**

**Correction / décision :** Augmenter `max_depth` ou `max_leaf_nodes` progressivement ; réduire un `min_samples_leaf` trop élevé ou un `ccp_alpha` trop fort. Vérifier la disponibilité de variables discriminantes.

### 2. Bon compromis

![Bon ajustement — bon compromis — decision-tree](../../assets/diagrams/jour-01/ml/decision-tree-bon.svg)

**Diagnostic :** Quelques coupures supplémentaires capturent les principales régions. **Accuracy train : 90.0% ; validation : 88.8%.**

**Correction / décision :** Dans l'exemple, une profondeur 2 obtient 90,0 % / 88,8 %, contre 100,0 % / 85,0 % pour l'arbre libre. Préférer un arbre plus court si les scores validation sont proches.

### 3. Surapprentissage

![Surapprentissage — decision-tree](../../assets/diagrams/jour-01/ml/decision-tree-sur.svg)

**Diagnostic :** Un arbre libre découpe en petites zones pour isoler des cas atypiques. **Accuracy train : 100.0% ; validation : 85.0%.**

**Correction / décision :** Réduire `max_depth`, augmenter `min_samples_leaf` et `min_samples_split`, ou augmenter `ccp_alpha` pour élaguer les branches peu utiles. Éviter les variables identifiantes et vérifier les feuilles de très faible effectif.

## Courbe de validation

![Comparaison des scores en fonction de la complexité](../../assets/diagrams/jour-01/ml/arbre-validation.svg)

| Réglage | Accuracy train | Accuracy validation |
|---|---:|---:|
| 1 | 86.2% | 81.7% |
| 2 | 90.0% | 88.8% |
| libre | 100.0% | 85.0% |

Le bon compromis désigne ici la configuration la mieux placée sur cette validation parmi les candidats comparés, pas un seuil universel. Une erreur élevée se juge aussi face à une baseline, au bruit, à la métrique et au besoin métier. Le test final indépendant reste à constituer dans un véritable projet.

## Diagnostic et remèdes

| Situation | Réglage à essayer |
|---|---|
| Sous-apprentissage | Augmenter max_depth ou autoriser plus de feuilles ; vérifier les features. |
| Surapprentissage | Réduire max_depth, augmenter min_samples_leaf/min_samples_split ou utiliser ccp_alpha pour élaguer. |
| Bon compromis | Confirmer sur un test intact et vérifier les erreurs métier. |

La profondeur est le nombre maximal de décisions sur un chemin racine-feuille. min_samples_leaf impose un minimum d’observations par feuille. ccp_alpha contrôle l’élagage par coût-complexité ; choisir la valeur par validation, pas par profondeur fixe.


## Régler et vérifier le modèle

**Réglages candidats :** `max_depth` dans `[2, 3, 5, 8, None]`, `min_samples_leaf` dans `[1, 5, 10, 20]`, `ccp_alpha` dans `[0, 0.001, 0.01]` (échelle à adapter).

**Comment vérifier que la correction fonctionne ?** Comparer F1 ou MAE train/validation, nombre de feuilles, taille minimale des feuilles et stabilité des règles sur les plis ; inspecter les erreurs métier.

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
    model = DecisionTreeClassifier(max_depth=h, random_state=42)
    model.fit(X, y)
    print(h, model.score(X, y), model.score(V, v))
```

Les valeurs peuvent varier légèrement selon les versions de scikit-learn. Le bruit artificiel sert uniquement à mettre en évidence les différences.

## Vérifier sa compréhension

<form class="ae-quiz"><fieldset><legend>Un arbre très profond a un score train de 100 %. Que tester si sa validation est nettement inférieure ?</legend>
<label><input type="radio" name="arbre-diag" value="0" data-correct="true" data-explanation="Exact : réduire la capacité à isoler les exemples bruités."> Augmenter min_samples_leaf ou réduire la profondeur</label>
<label><input type="radio" name="arbre-diag" value="1" data-explanation="Cela peut aggraver la mémorisation."> Ajouter encore des branches</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>

[Voir la synthèse générale](evaluation.md)
