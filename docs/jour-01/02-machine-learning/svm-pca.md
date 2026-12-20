# Approfondissements facultatifs — SVM et PCA

!!! info "Hors parcours obligatoire"
    Le SVM et la PCA sont proposés uniquement pour aller plus loin en autonomie : ils ne sont exigés ni lors des contrôles ni pour le projet fil rouge.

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

### Sous-apprentissage, bon ajustement et surapprentissage (SVM RBF)

![Trois frontières SVM calculées et scores train/validation](../../assets/diagrams/hd/svm-trois-regimes.webp)

[Graphique en grand format ↗](../../assets/diagrams/hd/svm-trois-regimes.webp)

| Régime | C | Gamma | Accuracy train | Accuracy validation |
|---|---:|---:|---:|---:|
| Sous-apprentissage | 0,01 | 0,05 | 51,2 % | 50,0 % |
| Bon compromis | 3 | 1 | 91,2 % | 89,2 % |
| Surapprentissage | 100 | 60 | 100,0 % | 75,4 % |

**Interprétation.** Le premier modèle est trop contraint ; le second trouve une frontière utile ; le troisième isole les points et apprend même les labels bruités. C contrôle la pénalisation des violations de marge, gamma la portée du noyau RBF. Augmenter C ou gamma peut augmenter la flexibilité ; diminuer l'un ou l'autre peut la réduire. Ajustez-les conjointement sur validation, avec standardisation dans le pipeline.

Les points sont les 80 observations synthétiques train (5 labels volontairement inversés). La validation indépendante contient 240 points avec le bruit des caractéristiques, sans inversion volontaire des labels. Les scores ne suffisent donc pas à établir à eux seuls un diagnostic universel. Le test final reste intact dans un véritable projet.

```python
from sklearn.datasets import make_moons
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

X, y = make_moons(n_samples=80, noise=.27, random_state=8)
V, v = make_moons(n_samples=240, noise=.27, random_state=28)
y[[3,12,25,48,66]] = 1 - y[[3,12,25,48,66]]
for C, gamma in [(.01,.05), (3,1), (100,60)]:
    model = make_pipeline(StandardScaler(), SVC(C=C, gamma=gamma))
    model.fit(X, y)
    print(C, gamma, model.score(X, y), model.score(V, v))
```


### Que faire concrètement dans chacun des trois cas ?

| Diagnostic | Actions correctives à tester |
|---|---|
| Sous-apprentissage | Si le modèle est trop contraint, augmenter `C` ou `gamma` progressivement sur une grille ; tester le noyau RBF si une frontière linéaire est insuffisante. Standardiser et vérifier les features. |
| Surapprentissage | Réduire `C` pour tolérer plus de violations de marge, réduire `gamma` pour lisser la frontière, corriger les labels bruités et enlever les variables non pertinentes. Réglages conjoints sur validation. |
| Bon compromis | Dans l'expérience, C=3 et gamma=1 : 91,2 % train / 89,2 % validation, plutôt que C=100 et gamma=60 : 100 % / 75,4 %. Choisir selon le score validation et les coûts métier. |

**Réglages candidats :** `C` dans `[0.01, 0.1, 1, 3, 10, 100]`, `gamma` dans `[0.05, 0.1, 0.5, 1, 5, 'scale']` ; tester des combinaisons progressives.

**Comment vérifier que la correction fonctionne ?** Comparer F1 ou ROC-AUC train/validation avec le même protocole ; inspecter le nombre de vecteurs supports et la frontière sur une expérience 2D ; mesurer la latence.

!!! tip "Ne jamais régler sur le test"
    Comparer les candidats sur la même validation (ou par validation croisée) et ne faire varier qu'un levier à la fois pour comprendre son effet. Une fois la configuration choisie, évaluer sur le jeu de test intact lorsque la tâche le permet. Aucun réglage ne garantit une absence totale de surapprentissage ou de sous-apprentissage.

## PCA — approfondissement facultatif

!!! info "Hors parcours essentiel"
    Cette partie est consultable en autonomie. Elle n'est ni requise pour le contrôle du Jour 1, ni une exigence du projet personnel. Dans le TP2, la projection PCA fournie est uniquement une illustration facultative des clusters.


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

### PCA : sous-représentation et conservation excessive des dimensions

PCA n'est pas un classifieur. Il n'est donc pas correct de diagnostiquer le surapprentissage uniquement avec une accuracy train/test. Le choix du nombre de composantes doit dépendre de l'objectif : compression, visualisation, débruitage ou prédiction en aval.

![Variance expliquée et erreur de reconstruction pour 1 à 6 composantes](../../assets/diagrams/hd/pca-reconstruction.webp)

[Graphique en grand format ↗](../../assets/diagrams/hd/pca-reconstruction.webp)

Sur six variables synthétiques (deux facteurs latents corrélés à des mesures et des variables bruitées), PCA est ajustée uniquement sur 100 observations train, puis évaluée sur 180 observations nouvelles.

| Composantes | Variance expliquée (train) | MSE reconstruction validation | Lecture |
|---:|---:|---:|---|
| 1 | 56,6 % | 0,3384 | Sous-représentation possible |
| 2 | 96,8 % | 0,0216 | Compromis de compression intéressant ici |
| 6 | 100 % | 0,0000 | Aucune réduction ; le bruit est également conservé |

Tout conserver ne prouve pas un surapprentissage : la reconstruction exacte est attendue à dimension complète. En revanche, si la PCA alimente un modèle prédictif, trop de dimensions peuvent accroître sa variance, et trop peu peuvent supprimer un signal utile. Sélectionnez la dimension avec la métrique de la tâche en aval.

[Script reproductible des expériences SVM et PCA](../../assets/downloads/ml/generate_diagnostics.py).

## Diagnostiquer les méthodes complémentaires — facultatif

| Méthode | Capacité insuffisante / regroupement trop large | Complexité excessive / bruit | Remède |
|---|---|---|---|
| Gradient Boosting | Trop peu d'arbres ou arbres trop simples | Trop d'itérations ou arbres trop profonds | Ajuster learning_rate, profondeur, n_estimators ; early stopping sur validation |
| Naive Bayes | Hypothèses d'indépendance trop simplificatrices | Estimation instable sur catégories rares / vocabulaire très vaste | Choisir le lissage alpha et les features ; vérifier les erreurs |
| DBSCAN | eps trop grand : fusion de groupes | eps trop faible : fragmentation ou trop de bruit | Ajuster eps et min_samples, normaliser les échelles, vérifier la stabilité |

DBSCAN et PCA sont non supervisés ; les diagnostics ne se confondent pas avec ceux d'un classifieur.

## Choisir une autre méthode

| Besoin | Méthode | Point de vigilance |
|---|---|---|
| Frontière non linéaire et données de taille modérée | SVM RBF | Coût et standardisation |
| Projection de variables corrélées | PCA | Perte d'interprétation |
| Clusters irréguliers avec bruit | DBSCAN | Sensibilité à eps et aux échelles |
| Classification textuelle simple | Naive Bayes | Hypothèses d'indépendance |
| Prédiction tabulaire | Gradient Boosting | Réglage et surapprentissage |

[Comparer les familles](familles.md) · [Évaluer un modèle](evaluation.md)
