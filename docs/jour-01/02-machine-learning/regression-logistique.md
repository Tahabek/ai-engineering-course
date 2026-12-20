# Régression logistique — réussir un examen

<!-- ae-photo:bibliotheque -->

![Livres de bibliothèque](../../assets/images/jour-01/ml/bibliotheque.jpg)

*Illustration du contexte : [Livres de bibliothèque](https://commons.wikimedia.org/wiki/File:Library_books_1.jpg) — Hussy~B, CC0 (Wikimedia Commons). La photo ne représente pas les données simulées.*


## Classification et probabilité

Pour prévoir réussite (1) ou échec (0), on dispose d'heures de révision et de résultats historiques fictifs. Une droite peut sortir −0,3 ou 1,4, valeurs invalides comme probabilités. La sigmoïde transforme le score $z=wx+b$ en nombre entre 0 et 1.

$$p(y=1|x)=\sigma(z)=\frac{1}{1+e^{-z}}$$

![Probabilité de réussite en fonction des heures de révision](../../assets/diagrams/jour-01/ml/sigmoide.svg)

*Probabilité de réussite en fonction des heures de révision — illustration pédagogique.*

Avec $w=1$, $b=-5$, pour 6 heures : $z=1$, $p\approx0,731$. Avec un seuil de 0,5, on prédit réussite. À seuil 0,8, la même probabilité conduit à échec. La probabilité est une estimation, pas une certitude ni une évaluation réelle d'un étudiant.

La frontière de décision à seuil 0,5 satisfait $wx+b=0$ ; à plusieurs dimensions elle est un hyperplan. La sigmoïde est non linéaire, mais la frontière logistique binaire reste linéaire dans les features données.

## Fonction de perte : Binary Cross-Entropy

$$L(y,p)=-[y\ln(p)+(1-y)\ln(1-p)]$$

Si $y=1$, $p=0,8$, la perte vaut $-\ln(0,8)=0,223$. Si $y=1$, $p=0,1$, elle vaut 2,303. Le coût moyen est $J=\frac1n\sum_iL(y_i,p_i)$ (sans pénalité). On cherche à le réduire.

![Log-loss selon la probabilité et la vraie classe](../../assets/diagrams/jour-01/ml/logloss.svg)

*Log-loss selon la probabilité et la vraie classe — illustration pédagogique.*

??? note "Dériver et apprendre"
    La dérivée de la sigmoïde est $p(1-p)$. En combinant avec la dérivée de la log-loss, on obtient $\partial L/\partial z=p-y$. Par chaîne : $\partial J/\partial w=\frac1n\sum_i(p_i-y_i)x_i$ et $\partial J/\partial b=\frac1n\sum_i(p_i-y_i)$. Pour un exemple $x=2,y=1,w=b=0$, $p=0,5$ ; les gradients valent −1 et −0,5. Avec $\eta=0,1$, $w=0,1$, $b=0,05$ et $p=\sigma(0,25)\approx0,562$. Les solveurs de scikit-learn et la régularisation peuvent différer de cette démonstration.

```python
from sklearn.linear_model import LogisticRegression
X = [[1], [2], [3], [4], [6], [7], [8], [9]]
y = [0, 0, 0, 1, 0, 1, 1, 1]
model = LogisticRegression().fit(X, y)
p = model.predict_proba([[6]])[0, 1]
print(p, int(p >= 0.5))
```

`predict_proba` renvoie une probabilité pour chaque classe dans l'ordre `classes_`. Le seuil doit être choisi selon le coût des erreurs sur validation. Pour plusieurs classes, on peut employer une logistique multinomiale (softmax) ou des stratégies un-contre-tous selon l'estimateur.

[Ouvrir la simulation interactive](../../laboratoires/machine-learning.md#seuil){ .md-button .md-button--primary }

**Application ferroviaire :** estimer la probabilité d'un retard supérieur à un seuil métier prédéfini. Les faux négatifs et faux positifs n'ont pas les mêmes conséquences.
<form class="ae-quiz"><fieldset><legend>p = 0,73 et seuil = 0,8 : quelle classe ?</legend>
<label><input type="radio" name="mllog" value="0" data-explanation="0,73 est inférieur au seuil."> 1</label>
<label><input type="radio" name="mllog" value="1" data-correct="true" data-explanation="La prédiction positive exige p ≥ 0,8."> 0</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>


## Sous-apprentissage, bon ajustement et surapprentissage

![Comparaison des trois régimes sur les mêmes données](../../assets/diagrams/jour-01/ml/logistique-trois-regimes.svg)

[Voir le graphique en grand format ↗](../../assets/diagrams/jour-01/ml/logistique-trois-regimes.svg)

| Régime | Comment le reconnaître ? |
|---|---|
| Sous-apprentissage (underfitting) | Frontière trop simple ou régularisation trop forte (C faible). |
| Bon compromis | Interactions limitées et régularisation choisie sur validation. |
| Surapprentissage (overfitting) | Features polynomiales trop nombreuses, régularisation trop faible (C élevé). |

**Comment corriger ?** Introduire des interactions si nécessaire ; simplifier les features ou diminuer C en cas de surapprentissage.

[Étude complète : scores, courbes, code Python et exercice](logistique-diagnostic.md){ .md-button .md-button--primary }
