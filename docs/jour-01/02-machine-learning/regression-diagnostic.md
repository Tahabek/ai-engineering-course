# Régression — diagnostiquer et corriger l’ajustement

!!! abstract "Objectifs pédagogiques"
    Reconnaître les trois régimes, comparer les RMSE, choisir la complexité et comprendre la régularisation.

## Trois modèles sur exactement les mêmes maisons

Dans cette expérience indépendante de la régression linéaire précédente, nous simulons les prix de maisons de 50 à 150 m² avec une tendance non linéaire et du bruit (différences de quartier, état du bien, etc.). Les 16 observations d'entraînement sont identiques pour les trois modèles. Les 80 observations de validation sont indépendantes et ne servent pas à ajuster les coefficients.

[Comparer les trois représentations côte à côte ↗](../../assets/diagrams/jour-01/ml/ajustements-compares.svg)

La courbe grise en pointillé est la tendance vraie de la simulation. Dans un projet réel, cette tendance est inconnue. Les points bleus sont les exemples utilisés pour apprendre ; les points gris servent à évaluer.

### 1. Sous-apprentissage — underfitting

![Sous-apprentissage — regression-lineaire](../../assets/diagrams/jour-01/ml/regression-lineaire-sous.svg)

**Diagnostic :** Le modèle de degré 1 ne sait représenter qu'une droite. Même en choisissant les meilleurs coefficients possibles, il ne peut pas reproduire la courbure du phénomène. Les erreurs restent élevées sur les données vues **et** inédites. Le problème est notamment un manque de capacité, mais de mauvaises variables ou un apprentissage insuffisant peuvent produire le même diagnostic.

**Correction / décision :** Passer d'une droite (degré 1) à un polynôme de degré 2 ou 3 si les résidus présentent une courbure ; enrichir les variables (quartier, état, surface) et vérifier la qualité des mesures. Si Ridge/Lasso impose une pénalité trop forte, réduire `alpha`.

### 2. Modèle adapté — bon compromis

![Bon ajustement — bon compromis — regression-lineaire](../../assets/diagrams/jour-01/ml/regression-lineaire-bon.svg)

**Diagnostic :** Le modèle de degré 2 ajoute un terme quadratique. Il capture la tendance sans chercher à passer exactement par chaque observation. Il reste des résidus : une erreur nulle n'est ni nécessaire ni toujours possible, car les données contiennent du bruit.

**Correction / décision :** Conserver le modèle le plus simple qui atteint la tolérance métier. Ici le degré 2 réduit la RMSE validation de 27,7 à 12,0 k€ ; le degré 12 atteint 117,9 k€ malgré 3,1 k€ sur train.

### 3. Surapprentissage — overfitting

![Surapprentissage — regression-lineaire](../../assets/diagrams/jour-01/ml/regression-lineaire-sur.svg)

**Diagnostic :** Le modèle de degré 12 est très flexible. Il s'adapte aux fluctuations des exemples observés, mais oscille fortement entre les points et près des extrémités. Son erreur d'entraînement est plus faible, pourtant ses prédictions sur de nouvelles maisons sont beaucoup moins fiables.

**Correction / décision :** Réduire le degré (12 → 2 dans l'expérience), supprimer les variables non disponibles à l'inférence ou redondantes, ajouter Ridge/Lasso avec standardisation dans le pipeline et essayer `alpha` plus élevé. Si possible, collecter davantage d'exemples représentatifs.

| Modèle | RMSE entraînement | RMSE validation | Diagnostic dans cet exemple |
|---|---:|---:|---|
| Degré 1 | 28.7 k€ | 27.7 k€ | Sous-apprentissage |
| Degré 2 | 10.4 k€ | 12.0 k€ | Bon compromis |
| Degré 12 | 3.1 k€ | 117.9 k€ | Surapprentissage |

!!! important "Quand peut-on conclure ?"
    Il n'existe pas de seuil universel. Une erreur élevée se juge par rapport au bruit, à une baseline et à la tolérance métier. Un écart train/validation peut aussi venir d'une fuite de données, d'un changement de distribution ou d'un échantillon de validation peu représentatif. Le diagnostic demande de vérifier ces causes.

![Diagnostic des trois comportements et actions possibles](../../assets/diagrams/jour-01/ml/diagnostic-generalisation.svg)

## Courbe de validation : varier la complexité

On entraîne un modèle par valeur de l'hyperparamètre (ici le degré polynomial). L'axe horizontal représente la complexité ; l'axe vertical représente la RMSE. **Ce n'est pas une courbe d'apprentissage au fil des itérations de gradient.**

![RMSE entraînement et validation pour les degrés 1 à 12](../../assets/diagrams/jour-01/ml/courbe-validation.svg)

Ici l'erreur train diminue, mais la validation atteint son minimum au degré 2, puis se dégrade. Nous préférons ce modèle parmi les candidats comparés, et non le modèle de degré 12 dont l'erreur train est la plus faible. L'axe vertical est logarithmique afin de rendre visibles les fortes erreurs.

[Ouvrir le laboratoire : choisir la complexité](../../laboratoires/machine-learning.md#generalisation){ .md-button .md-button--primary }

## Quels remèdes appliquer ?

| Diagnostic | Action | Pourquoi ? |
|---|---|---|
| Sous-apprentissage | Ajouter des variables pertinentes (quartier, état), introduire un terme quadratique, vérifier la convergence | Une droite ne capture pas toutes les relations. |
| Surapprentissage | Réduire le degré, utiliser Ridge ou Lasso, collecter des données représentatives | Limiter les oscillations et la sensibilité au bruit. |
| Bon compromis | Confirmer sur le test intact et vérifier les erreurs par quartier | Un bon score moyen ne garantit pas une bonne performance partout. |


## Régler et vérifier le modèle

**Réglages candidats :** `degree` de `PolynomialFeatures` dans `[1, 2, 3, 5]`, `alpha` de `Ridge` dans `[0.01, 0.1, 1, 10, 100]` ; comparer MAE ou RMSE sur validation.

**Comment vérifier que la correction fonctionne ?** Comparer les résidus train/validation : absence de tendance systématique, RMSE de validation plus faible que la baseline, écart acceptable, erreurs aux extrémités et par quartier.

!!! tip "Ne jamais régler sur le test"
    Comparer les candidats sur la même validation (ou par validation croisée) et ne faire varier qu'un levier à la fois pour comprendre son effet. Une fois la configuration choisie, évaluer sur le jeu de test intact lorsque la tâche le permet. Aucun réglage ne garantit une absence totale de surapprentissage ou de sous-apprentissage.

## Régulariser sans supprimer le signal

Ridge ajoute une pénalité quadratique (L2) et Lasso une pénalité absolue (L1), appliquées aux coefficients hors intercept. En notation pédagogique :

$$J_{Ridge}=MSE+\lambda\sum_j w_j^2$$

$$J_{Lasso}=MSE+\lambda\sum_j|w_j|$$

Avec des coefficients 3 et 4, la pénalité L2 avant multiplication par lambda vaut 25 ; la pénalité L1 vaut 7. Les objectifs exacts de scikit-learn utilisent des conventions de normalisation différentes. Standardiser les caractéristiques à l’intérieur du pipeline avant de pénaliser. Si lambda est trop fort, le modèle devient trop rigide ; le choisir sur validation.

## Reproduire les courbes en Python

Le programme ci-dessous entraîne les trois modèles du premier exemple. Le degré est un hyperparamètre ; les coefficients sont appris avec `fit`. Les scores sont calculés séparément sur train et validation.

```python
import numpy as np
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_squared_error

rng = np.random.default_rng(42)
x = np.linspace(-.9, .9, 16)
f = lambda z: 220 + 85*z + 95*z*z
y = f(x) + rng.normal(0, 12, len(x))
x_val = rng.uniform(-1, 1, 80)
y_val = f(x_val) + rng.normal(0, 12, len(x_val))
for degree in [1, 2, 12]:
    model = make_pipeline(PolynomialFeatures(degree, include_bias=False),
                          LinearRegression())
    model.fit(x[:, None], y)
    rmse_train = np.sqrt(mean_squared_error(y, model.predict(x[:, None])))
    rmse_val = np.sqrt(mean_squared_error(y_val, model.predict(x_val[:, None])))
    print(degree, round(rmse_train, 1), round(rmse_val, 1))
```

La surface correspond à `100 + 50*x` en m². L'utilisation d'une variable centrée et réduite à cette plage rend l'ajustement polynomial plus stable. Les prix et les résultats sont exclusivement simulés.

<form class="ae-quiz"><fieldset><legend>Le degré 12 réduit la RMSE train mais augmente fortement la RMSE validation. Quel réglage tester ?</legend>
<label><input type="radio" name="reg-diag" value="0" data-explanation="Cela peut amplifier les oscillations."> Augmenter encore le degré</label>
<label><input type="radio" name="reg-diag" value="1" data-correct="true" data-explanation="Oui : choisir sur validation, pas sur train seul."> Réduire le degré ou régulariser</label>
<label><input type="radio" name="reg-diag" value="2" data-explanation="Le score train ne mesure pas la généralisation."> Choisir selon le score train seul</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>

[Retour à la synthèse de généralisation](evaluation.md)
