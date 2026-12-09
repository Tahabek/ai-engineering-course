# Fondements du modèle

## Pourquoi apprendre ?

Une règle écrite à la main dit : « si la surface dépasse 80 m², le prix vaut 200 k€ ». Elle ne s'ajuste pas aux ventes observées. Un modèle appris ajuste sa représentation à des exemples historiques. Il n'est pas garanti que cette représentation soit juste pour de nouvelles maisons.

## Les symboles essentiels

| Symbole | Sens | Exemple |
|---|---|---|
| $x_i$ | Une observation, un vecteur de caractéristiques | surface 80, chambres 3 |
| $X$ | Ensemble des observations | tableau de maisons |
| $y_i$ | Cible connue | prix réel 210 k€ |
| $\hat y_i$ | Prédiction | prix estimé 200 k€ |
| $\theta$ | Paramètres appris | pente, intercept |

$$\hat y=f_\theta(x)$$

La fonction $f$ est la forme du modèle. L'algorithme d'entraînement apprend ses paramètres. Un hyperparamètre est un choix de configuration (profondeur, nombre de voisins, taux d'apprentissage). On le sélectionne sur validation, pas sur test.

![Entraîner puis prédire](../../assets/diagrams/jour-01/ml/apprentissage.svg)

*Entraîner puis prédire — illustration pédagogique.*

## Le cycle d'apprentissage

1. Définir la cible et l'information disponible à la prédiction.
2. Ajuster les paramètres à l'entraînement.
3. Évaluer sur des exemples indépendants.
4. Comparer, sélectionner puis intégrer.

Certains modèles minimisent un coût différentiable ; un arbre cherche des coupures et KNN conserve les exemples. Tous n'utilisent donc pas la descente de gradient.

```python
from sklearn.linear_model import LinearRegression
X = [[40], [60], [80]]
y = [120, 160, 200]
model = LinearRegression().fit(X, y)
print(model.predict([[70]]))  # [180.]
```

`fit` utilise les exemples étiquetés. `predict` ne reçoit que les entrées. Le tableau à deux dimensions est nécessaire pour scikit-learn.

<form class="ae-quiz"><fieldset><legend>Quel élément est un hyperparamètre ?</legend>
<label><input type="radio" name="mlf" value="0" data-explanation="C’est la cible."> Le prix réel</label>
<label><input type="radio" name="mlf" value="1" data-correct="true" data-explanation="On choisit k avant l’ajustement."> Le nombre de voisins k</label>
<label><input type="radio" name="mlf" value="2" data-explanation="C’est la sortie."> Une prédiction</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>
