# SVM, PCA et autres méthodes

## SVM — séparer deux classes avec une marge

Une SVM linéaire cherche un hyperplan $w^Tx+b=0$ séparant les classes. La marge géométrique est $2/\lVert w\rVert$ dans la convention où les vecteurs supports se trouvent sur $w^Tx+b=\pm1$. Maximiser cette marge améliore la robustesse, mais une séparation parfaite n'est pas toujours possible. Le paramètre C règle le compromis entre marge et violations.

```mermaid
flowchart LR
 A[Données] --> B[StandardScaler appris sur train]
 B --> C[SVC noyau linéaire ou RBF]
 C --> D[Prédiction sur test]
 D --> E[Précision, rappel, ROC-AUC]
```

Un noyau RBF permet une frontière non linéaire. C et gamma se sélectionnent par validation croisée, pas sur le jeu de test.

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import classification_report, roc_auc_score

X, y = load_breast_cancer(return_X_y=True)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=.25,
                                    stratify=y, random_state=42)
pipe = make_pipeline(StandardScaler(), SVC(C=1, kernel="rbf"))
pipe.fit(Xtr, ytr)
print(classification_report(yte, pipe.predict(Xte)))
print(roc_auc_score(yte, pipe.decision_function(Xte)))
```

Exemple pédagogique, non destiné à une décision médicale. L'algorithme reçoit des données numériques : il ne comprend pas lui-même leur signification métier.

## PCA — projeter sans étiquette

PCA cherche des directions orthogonales maximisant la variance. Pour une matrice centrée $X$, les vecteurs propres de $X^TX/(n-1)$ décrivent les axes principaux. Une projection retire de l'information : les axes ne sont pas forcément des variables faciles à interpréter.

```python
from sklearn.decomposition import PCA
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

project = make_pipeline(StandardScaler(), PCA(n_components=2))
Ztr = project.fit_transform(Xtr)
Zte = project.transform(Xte)
print(project[-1].explained_variance_ratio_)
```

Le scaler et PCA sont ajustés sur train seulement. Une grande variance n'est pas nécessairement prédictive.

## Choisir une autre méthode

| Besoin | Méthode | Point de vigilance |
|---|---|---|
| Frontière non linéaire et données de taille modérée | SVM RBF | Coût et standardisation |
| Projection de variables corrélées | PCA | Perte d'interprétation |
| Clusters irréguliers avec bruit | DBSCAN | Sensibilité à eps et aux échelles |
| Classification textuelle simple | Naive Bayes | Hypothèses d'indépendance |
| Prédiction tabulaire | Gradient Boosting | Réglage et surapprentissage |

[Comparer les familles](familles.md) · [Évaluer un modèle](evaluation.md)
