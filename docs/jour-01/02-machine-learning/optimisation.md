# Optimiser, comparer et intégrer

## Commencer par une baseline

Une baseline est une référence simple : moyenne ou médiane pour les prix, classe majoritaire pour un classifieur. Un modèle complexe n'est utile que s'il apporte un gain pertinent. Comparer sur les mêmes données, métriques et protocole.

| Algorithme | Hyperparamètres clés | Sensibilité à l'échelle |
|---|---|---|
| Régression linéaire | représentation, régularisation si Ridge/Lasso | interprétation et optimisation |
| Logistique | C, pénalité selon solveur | souvent importante |
| KNN | k, distance, weights | forte |
| Arbre | max_depth, min_samples_leaf | généralement faible |
| Forêt | n_estimators, max_features, profondeur | généralement faible |
| K-Means | K, initialisation, n_init | forte |

![Régler la complexité selon l’algorithme](../../assets/diagrams/jour-01/ml/diagnostic-algorithmes.svg)

Voir les [trois régimes de généralisation](evaluation.md).

## Régularisation

Pour une régression, Ridge ajoute $\lambda\sum_j w_j^2$ au coût (L2) ; Lasso ajoute $\lambda\sum_j |w_j|$ (L1) et peut produire des coefficients nuls. Un poids de régularisation trop grand peut sous-ajuster. Les conventions exactes du coût varient selon les bibliothèques. Pour la logistique de scikit-learn, C est l'inverse de la force de régularisation.

## Grid search sans fuite

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.metrics import f1_score
from sklearn.dummy import DummyClassifier
X, y = load_iris(return_X_y=True)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=.25, stratify=y, random_state=42)
pipe = make_pipeline(StandardScaler(), KNeighborsClassifier())
search = GridSearchCV(pipe, {'kneighborsclassifier__n_neighbors':[3,5,7]}, cv=5, scoring='f1_macro')
search.fit(Xtr, ytr)
base = DummyClassifier(strategy='most_frequent').fit(Xtr, ytr)
print(search.best_params_, search.best_score_)
print('Test KNN:', f1_score(yte, search.predict(Xte), average='macro'))
print('Test baseline:', f1_score(yte, base.predict(Xte), average='macro'))
```

Iris est un dataset public fourni par scikit-learn ; ce code montre un protocole indépendant des exemples ferroviaires. La recherche teste trois k sur cinq plis. Le test reste à part. F1 macro donne le même poids à chaque classe. Pour les données temporelles, remplacer le découpage aléatoire et les plis par un protocole temporel adapté.

## Sauvegarde et service

![Prétraitement et modèle doivent rester ensemble](../../assets/diagrams/jour-01/ml/integration.svg)

*Prétraitement et modèle doivent rester ensemble — illustration pédagogique.*

```python
import joblib
joblib.dump(search.best_estimator_, 'pipeline.joblib')
loaded = joblib.load('pipeline.joblib')  # uniquement un fichier de confiance
print(loaded.predict(Xte[:1]))
```

Conserver le schéma des entrées, les versions Python et dépendances, la définition de la cible, les métriques et la période d'entraînement. En production, valider les entrées, surveiller latence, qualité et dérive des données. FastAPI sera abordé plus tard. GitHub Pages n'exécute pas un serveur Python.

## Synthèse et transition

- Régression : une valeur numérique ; classification : une catégorie ; clustering : groupes sans étiquette.
- Choisir une fonction d'erreur adaptée, apprendre sur train, régler sur validation et mesurer sur test.
- KNN et K-Means utilisent des distances, mais répondent à des problèmes différents.
- Sauvegarder le pipeline entier et documenter les limites.

Le TP2 permettra de transférer ces connaissances au projet ferroviaire. Il sera construit séparément.

## Références techniques

- [Scikit-learn — modèles linéaires](https://scikit-learn.org/stable/modules/linear_model.html)
- [Scikit-learn — voisins](https://scikit-learn.org/stable/modules/neighbors.html)
- [Scikit-learn — arbres](https://scikit-learn.org/stable/modules/tree.html)
- [Scikit-learn — ensembles](https://scikit-learn.org/stable/modules/ensemble.html)
- [Scikit-learn — clustering](https://scikit-learn.org/stable/modules/clustering.html)
- [Scikit-learn — évaluation](https://scikit-learn.org/stable/modules/model_evaluation.html)
- [Scikit-learn — validation croisée](https://scikit-learn.org/stable/modules/cross_validation.html)
- [Google — Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course)
