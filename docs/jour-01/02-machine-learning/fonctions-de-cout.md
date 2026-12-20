# Mesurer l'erreur : coût et métriques

Pour trois maisons, les prix réels sont 100, 150, 200 k€ et les prédictions 90, 150, 220 k€. Les résidus $e_i=y_i-\widehat{y}_i$ valent 10, 0, −20. Leur moyenne signée peut masquer les erreurs ; on utilise d'autres mesures.

## MAE — Mean Absolute Error

$$\operatorname{MAE} = \frac{1}{n}\sum_{i=1}^n|y_i-\widehat{y}_i|$$

**Application numérique**

$$
\operatorname{MAE}=\frac{10+0+20}{3}=10\ \mathrm{k€}
$$

Elle est lisible dans l'unité d'origine et moins sensible aux grandes erreurs que MSE. Utile si les écarts ont un coût approximativement proportionnel à leur amplitude.

## MSE — Mean Squared Error

$$\operatorname{MSE} = \frac{1}{n}\sum_{i=1}^n(y_i-\widehat{y}_i)^2$$

**Application numérique**

$$
\operatorname{MSE}=\frac{10^2+0^2+(-20)^2}{3}=\frac{500}{3}\approx166{,}67\ \mathrm{(k€)^2}
$$

Le carré amplifie les grands écarts. La dérivée est simple et permet d'optimiser une régression linéaire.

## RMSE — Root Mean Squared Error

$$\operatorname{RMSE} = \sqrt{\operatorname{MSE}}=\sqrt{\frac{500}{3}}\approx12{,}91\ \text{k€}$$

Même unité que la cible, avec une sensibilité aux grosses erreurs. MSE et RMSE classent les modèles dans le même ordre sur un même jeu de données.

![Comparaison des contributions absolue et quadratique](../../assets/diagrams/jour-01/ml/pertes.svg)

*Comparaison des contributions absolue et quadratique — illustration pédagogique.*

## R² — coefficient de détermination

$$R^2=1-\frac{\sum_i(y_i-\widehat{y}_i)^2}{\sum_i(y_i-\bar y)^2}$$

La moyenne réelle vaut 150, la somme des carrés de référence 5000.

**Application numérique**

$$
R^2=1-\frac{500}{5000}=0{,}90
$$

La meilleure valeur est 1 ; 0 correspond au prédicteur constant égal à la moyenne du jeu évalué. Un résultat négatif est possible. Si la cible est constante, le dénominateur est nul (scikit-learn applique par défaut une convention pour les cas non finis).

## MAPE et choix de métrique

$$\operatorname{MAPE} = \frac{100}{n}\sum_i\left|\frac{y_i-\widehat{y}_i}{y_i}\right|$$

**Application numérique**

$$
\operatorname{MAPE}=\frac{100}{3}\left(\frac{10}{100}+\frac{0}{150}+\frac{20}{200}\right)\approx6{,}67\,\%
$$

Éviter cette mesure si les cibles sont nulles ou proches de zéro (cas fréquent des retards). `mean_absolute_percentage_error` renvoie une proportion, à multiplier par 100 pour un pourcentage.

| Mesure | Unité | À privilégier lorsque… |
|---|---|---|
| MAE | k€ | écart moyen facile à expliquer |
| MSE | k€² | grosses erreurs fortement pénalisées |
| RMSE | k€ | grosses erreurs, unité d'origine |
| R² | sans unité | comparaison à une référence constante |
| MAPE | % | erreur relative, cible loin de zéro |

**Perte, coût, métrique :** une perte mesure un exemple, un coût agrège les pertes (éventuellement avec régularisation), une métrique évalue la performance. On peut optimiser MSE et communiquer MAE. R² n'est pas une erreur à minimiser.

```python
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import math
y, pred = [100, 150, 200], [90, 150, 220]
print(mean_absolute_error(y, pred))
print(math.sqrt(mean_squared_error(y, pred)))
print(r2_score(y, pred))
```
<form class="ae-quiz"><fieldset><legend>Quelle métrique pénalise le plus fortement un grand résidu par rapport à un petit ?</legend>
<label><input type="radio" name="mlloss" value="0" data-explanation="Sa contribution croît linéairement."> MAE</label>
<label><input type="radio" name="mlloss" value="1" data-correct="true" data-explanation="Le carré amplifie les écarts."> MSE</label>
<label><input type="radio" name="mlloss" value="2" data-explanation="C’est un score relatif, pas une perte par observation."> R²</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>
