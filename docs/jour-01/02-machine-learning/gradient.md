# Descente de gradient — minimiser le coût

## Intuition : descendre une vallée

Supposons que le coût ne dépende que d'un paramètre : $J(w)=(w-3)^2$. Le minimum est en $w=3$. La dérivée $J'(w)=2(w-3)$ indique la pente locale. Si elle est négative, augmenter w fait localement baisser J ; si elle est positive, diminuer w fait baisser J.

$$w_{t+1}=w_t-\eta J'(w_t)$$

$\eta$ est le taux d'apprentissage. Partons de $w_0=0$, $\eta=0,2$.

| t | w | dérivée | coût |
|---|---:|---:|---:|
| 0 | 0 | −6 | 9 |
| 1 | 1,2 | −3,6 | 3,24 |
| 2 | 1,92 | −2,16 | 1,1664 |
| 3 | 2,352 | −1,296 | 0,419904 |

Au premier pas : $0-0,2(-6)=1,2$. On répète. Sur cette parabole, $0<\eta<1$ assure la convergence. Cette borne ne vaut pas pour tous les problèmes.

![Trajectoire de descente et comparaison de trois taux](../../assets/diagrams/jour-01/ml/gradient.svg)

*Trajectoire de descente et comparaison de trois taux — illustration pédagogique.*

## Deux paramètres : w et b

Pour notre droite, adoptons la convention $J=MSE/2$ pour simplifier les dérivées :

$$J(w,b)=\frac{1}{2n}\sum_{i=1}^n(wx_i+b-y_i)^2$$

Posons $r_i=wx_i+b-y_i$ (opposé du résidu défini précédemment). En dérivant le carré, le facteur 2 annule le 1/2 :

$$\frac{\partial J}{\partial w}=\frac{1}{n}\sum_i r_ix_i,\qquad \frac{\partial J}{\partial b}=\frac{1}{n}\sum_i r_i$$

$$w\leftarrow w-\eta\frac{\partial J}{\partial w},\qquad b\leftarrow b-\eta\frac{\partial J}{\partial b}$$

Les deux gradients sont évalués **avant** de modifier les paramètres. Exemple simplifié : $(x,y)=(0,5),(1,20)$, $w=b=0$. Les gradients valent −10 et −12,5. Avec $\eta=0,1$, on obtient $w=1$, $b=1,25$. Le coût initial est 106,25 ; après le pas il devient 82,28125. Recalculer les prédictions, puis les gradients, et recommencer.

![Lignes de niveau du coût et trajectoire calculée sur les maisons](../../assets/diagrams/jour-01/ml/surface-cout.svg)

## Pourquoi standardiser ou changer l'unité ?

Une surface de 120 m² donne de grands produits $r_ix_i$. Dans le laboratoire immobilier, nous utilisons $u=x/100$, afin de faciliter l'apprentissage ; le coefficient sur u est en k€ par 100 m². La pente sur x vaut $w_u/100$. Un taux trop grand peut osciller ou diverger, trop petit peut être lent. La surface de coût est convexe pour la régression quadratique, mais pas pour tous les modèles.

```python
import numpy as np
x = np.array([0., 1.]); y = np.array([5., 20.])
w = b = 0.; eta = 0.1
for _ in range(500):
    r = w*x + b - y
    dw, db = (r*x).mean(), r.mean()
    w, b = w-eta*dw, b-eta*db
print(w, b)
```

??? note "Approfondissement : batch, SGD, mini-batch"
    Batch utilise toutes les observations par mise à jour. SGD utilise une observation, mini-batch un groupe. Les gradients stochastiques fluctuent ; une époque correspond au passage sur l'ensemble d'entraînement (dans les schémas usuels). Un critère d'arrêt peut être un nombre maximal d'itérations ou une amélioration suffisamment faible.

[Ouvrir la simulation interactive](../../laboratoires/machine-learning.md#regression){ .md-button .md-button--primary }
<form class="ae-quiz"><fieldset><legend>Pourquoi soustraire le gradient ?</legend>
<label><input type="radio" name="mlgrad" value="0" data-explanation="C’est l’addition qui suit la croissance."> Pour avancer dans le sens de croissance locale</label>
<label><input type="radio" name="mlgrad" value="1" data-correct="true" data-explanation="Un pas suffisamment petit réduit localement le coût."> Pour avancer dans le sens opposé à la croissance locale</label>
<label><input type="radio" name="mlgrad" value="2" data-explanation="Aucune garantie générale."> Pour toujours atteindre le minimum en un pas</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>
