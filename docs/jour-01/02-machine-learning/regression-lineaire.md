# Régression linéaire — prédire un prix

<!-- ae-photo:maison -->

![Maison individuelle](../../assets/images/jour-01/ml/maison.jpg)

*Illustration du contexte : [Maison individuelle](https://commons.wikimedia.org/wiki/File:Typical_US_house.jpg) — PxHere, CC0 (Wikimedia Commons). La photo ne représente pas les données simulées.*


## Le problème

On observe les prix de vente de maisons. Pour une maison de 85 m², quel prix peut-on estimer ? Les valeurs sont exprimées en milliers d'euros (k€), les surfaces en m².

![Les points observés, la droite ajustée et les résidus](../../assets/diagrams/jour-01/ml/regression.svg)

*Les points observés, la droite ajustée et les résidus — illustration pédagogique.*

| Surface (m²) | 30 | 40 | 50 | 60 | 70 | 80 | 90 | 100 | 110 | 120 |
|---|---|---|---|---|---|---|---|---|---|---|
| Prix (k€) | 100 | 125 | 135 | 170 | 175 | 210 | 215 | 245 | 255 | 290 |

## La droite

$$\hat y=wx+b$$

- $w$ : pente, variation du prix estimé pour 1 m² de plus (k€/m²).
- $b$ : ordonnée à l'origine, valeur extrapolée à surface nulle ; elle n'a pas forcément de sens économique.
- $x$ : surface ; $\hat y$ : prix estimé.

Avec $w=2$, $b=40$, une maison de 85 m² vaut selon le modèle $2\times85+40=210$ k€. Une observation de 230 k€ donnerait un résidu $e=y-\hat y=20$ k€.

![Pente positive, nulle ou négative ; un pas horizontal de 1](../../assets/diagrams/jour-01/ml/pente.svg)

*Pente positive, nulle ou négative ; un pas horizontal de 1 — illustration pédagogique.*

Pour deux points d'une droite, $w=\frac{y_2-y_1}{x_2-x_1}$. Exemple : (40,120) et (60,160), donc $w=40/20=2$, puis $b=120-2\times40=40$. Avec plusieurs observations bruitées, une droite passant par deux points n'est pas nécessairement la meilleure.

## Moindres carrés

On cherche les coefficients qui minimisent la somme des résidus au carré :

$$\min_{w,b}\sum_{i=1}^{n}(y_i-wx_i-b)^2$$

En régression simple avec intercept et variance de x non nulle, la solution est :

$$w^*=\frac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sum_i(x_i-\bar x)^2},\qquad b^*=\bar y-w^*\bar x$$

Pour (40,120), (60,160), (80,210), les moyennes sont 60 et 163,33. Le numérateur vaut 1800, le dénominateur 800, donc $w^*=2,25$, $b^*=28,33$. La prévision à 70 m² vaut 185,83 k€.

## Plusieurs caractéristiques

$$\hat y=b+w_1x_1+w_2x_2+\cdots+w_dx_d$$

Avec $b=30$, surface $x_1=80$, chambres $x_2=3$, $w_1=2$, $w_2=10$, la prévision vaut 220 k€. La localisation peut être encodée par indicatrices (one-hot). Un coefficient est une association conditionnelle dans ce modèle, pas une preuve de causalité.

```python
from sklearn.linear_model import LinearRegression
X = [[30], [40], [50], [60], [70], [80], [90], [100], [110], [120]]
y = [100, 125, 135, 170, 175, 210, 215, 245, 255, 290]
model = LinearRegression().fit(X, y)
print(model.coef_, model.intercept_)
print(model.predict([[85]]))
```

`LinearRegression` résout le problème des moindres carrés ; ce n'est pas une boucle de gradient obligatoire. Ce code illustre l'ajustement, pas une évaluation indépendante.

[Ouvrir la simulation interactive](../../laboratoires/machine-learning.md#regression){ .md-button .md-button--primary }

!!! warning "Limites"
    Relation non linéaire, valeurs extrêmes, variables omises et extrapolation peuvent dégrader les prédictions. L'erreur sur les données vues ne garantit pas la fiabilité.

**Application ferroviaire :** remplacer la superficie par des informations connues avant le départ (retards historiques, heure, nombre d'arrêts) et la cible par le retard en minutes.
<form class="ae-quiz"><fieldset><legend>Avec w=2 et b=40, quel prix prévoit-on pour 60 m² ?</legend>
<label><input type="radio" name="mlreg" value="0" data-explanation="Il manque l’intercept."> 120 k€</label>
<label><input type="radio" name="mlreg" value="1" data-correct="true" data-explanation="2 × 60 + 40 = 160."> 160 k€</label>
<label><input type="radio" name="mlreg" value="2" data-explanation="Vérifie le calcul."> 200 k€</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>


## Sous-apprentissage, bon ajustement et surapprentissage

Même jeu de maisons simulées : points bleus = entraînement, gris = validation ; courbe = modèle, pointillé gris = tendance simulée.

### 1. Sous-apprentissage

![Sous-apprentissage — regression-lineaire](../../assets/diagrams/jour-01/ml/regression-lineaire-sous.svg)

**Diagnostic :** Degré trop faible : droite incapable de reproduire une relation courbe.

**RMSE train / validation :** 28,7 / 27,7 k€.

**Correction à tester :** Passer d'une droite (degré 1) à un polynôme de degré 2 ou 3 si les résidus présentent une courbure ; enrichir les variables (quartier, état, surface) et vérifier la qualité des mesures. Si Ridge/Lasso impose une pénalité trop forte, réduire `alpha`.

### 2. Bon ajustement — bon compromis

![Bon ajustement — bon compromis — regression-lineaire](../../assets/diagrams/jour-01/ml/regression-lineaire-bon.svg)

**Diagnostic :** Degré adapté : tendance capturée sans suivre le bruit.

**RMSE train / validation :** 10,4 / 12,0 k€.

**Décision / correction :** Conserver le modèle le plus simple qui atteint la tolérance métier. Ici le degré 2 réduit la RMSE validation de 27,7 à 12,0 k€ ; le degré 12 atteint 117,9 k€ malgré 3,1 k€ sur train.

### 3. Surapprentissage

![Surapprentissage — regression-lineaire](../../assets/diagrams/jour-01/ml/regression-lineaire-sur.svg)

**Diagnostic :** Degré excessif : oscillations et faible erreur train, mais erreur validation élevée.

**RMSE train / validation :** 3,1 / 117,9 k€.

**Correction à tester :** Réduire le degré (12 → 2 dans l'expérience), supprimer les variables non disponibles à l'inférence ou redondantes, ajouter Ridge/Lasso avec standardisation dans le pipeline et essayer `alpha` plus élevé. Si possible, collecter davantage d'exemples représentatifs.

[Comparer les trois représentations côte à côte ↗](../../assets/diagrams/jour-01/ml/ajustements-compares.svg)

**Réglages candidats :** `degree` de `PolynomialFeatures` dans `[1, 2, 3, 5]`, `alpha` de `Ridge` dans `[0.01, 0.1, 1, 10, 100]` ; comparer MAE ou RMSE sur validation.

**Comment vérifier que la correction fonctionne ?** Comparer les résidus train/validation : absence de tendance systématique, RMSE de validation plus faible que la baseline, écart acceptable, erreurs aux extrémités et par quartier.

!!! tip "Ne jamais régler sur le test"
    Comparer les candidats sur la même validation (ou par validation croisée) et ne faire varier qu'un levier à la fois pour comprendre son effet. Une fois la configuration choisie, évaluer sur le jeu de test intact lorsque la tâche le permet. Aucun réglage ne garantit une absence totale de surapprentissage ou de sous-apprentissage.

[Étude complète : scores, courbes, code Python et exercice](regression-diagnostic.md){ .md-button .md-button--primary }
