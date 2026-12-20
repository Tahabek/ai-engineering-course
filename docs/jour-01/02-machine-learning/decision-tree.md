# Arbre de décision — organiser un match

<!-- ae-photo:terrain -->

*Illustration du contexte : [Terrain de football](https://commons.wikimedia.org/wiki/File:School_football_pitch.jpg) — NikosLikomitros, CC0 (Wikimedia Commons). La photo ne représente pas les données simulées.*


Un organisateur dispose d'observations de matchs maintenus (1) ou annulés (0) et de la météo. Le modèle apprend une suite de questions, et non une liste de règles saisies à la main.

| Vent (km/h) | 8 | 12 | 16 | 20 | 24 | 30 | 34 | 40 |
|---|---|---|---|---|---|---|---|---|
| Pluie (mm) | 0 | 0 | 2 | 3 | 4 | 5 | 1 | 6 |
| Maintenu | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 |

![Arbre appris par scikit-learn sur les huit observations fictives](../../assets/diagrams/jour-01/ml/arbre.svg)

*Arbre appris par scikit-learn sur les huit observations fictives — illustration pédagogique.*

## Anatomie

La racine contient toutes les observations. Un nœud interne teste une feature et un seuil. Chaque branche correspond au résultat du test. La feuille produit une classe (ou une moyenne numérique pour un arbre de régression).

## Impureté de Gini

$$G=1-\sum_{c=1}^C p_c^2$$

Un nœud pur a G=0. Avec quatre positifs et quatre négatifs, G=0,5. Pour couper au vent ≤ 18, le groupe gauche contient trois maintenus (G=0), le droit un maintenu et quatre annulés (G=0,32). L'impureté après coupure vaut $\frac38 0+\frac58 0,32=0,20$, soit une réduction de 0,30. Une coupure à 22 donne à gauche 3 maintenus et 1 annulé, à droite 1 maintenu et 3 annulés ; chaque G vaut 0,375, réduction 0,125. Parmi ces deux choix, 18 est meilleur ; l'algorithme compare tous les seuils admissibles et variables candidates.

L'entropie est une autre mesure : $H=-\sum_c p_c\log_2(p_c)$, avec $0\log_2(0)=0$. À parts égales, H=1 bit ; pureté H=0. La réduction pondérée d'entropie est le gain d'information.

??? note "Arbre de régression"
    Les feuilles prédisent souvent la moyenne des cibles du groupe (critère squared_error). La coupure réduit l'erreur quadratique intra-groupe. Exemple : valeurs 10, 12, 30, 32, moyenne 21. Les deux groupes {10,12} et {30,32} ont des moyennes 11 et 31 et réduisent fortement la somme des carrés.

```python
from sklearn.tree import DecisionTreeClassifier
X = [[8,0],[12,0],[16,2],[20,3],[24,4],[30,5],[34,1],[40,6]]
y = [1,1,1,0,1,0,0,0]
model = DecisionTreeClassifier(max_depth=2, random_state=0).fit(X,y)
print(model.predict([[15,1]]))
```

`max_depth`, `min_samples_leaf` et le pruning limitent la complexité. Un arbre profond peut mémoriser le bruit. La standardisation n'est généralement pas nécessaire pour les seuils numériques.

[Ouvrir la simulation interactive](../../laboratoires/machine-learning.md#arbre){ .md-button .md-button--primary }

**Application ferroviaire :** expliquer une prédiction de retard par une suite de conditions. Un seuil appris n'est pas automatiquement une règle opérationnelle ou causale.
<form class="ae-quiz"><fieldset><legend>Que vaut Gini pour un nœud contenant uniquement des maintenus ?</legend>
<label><input type="radio" name="mltree" value="0" data-correct="true" data-explanation="Le nœud est pur."> 0</label>
<label><input type="radio" name="mltree" value="1" data-explanation="Cela correspond à deux classes équilibrées."> 0,5</label>
<label><input type="radio" name="mltree" value="2" data-explanation="Ce n’est pas la valeur d’un nœud pur."> 1</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>


## Sous-apprentissage, bon ajustement et surapprentissage

![Comparaison des trois régimes sur les mêmes données](../../assets/diagrams/jour-01/ml/arbre-trois-regimes.svg)

[Voir le graphique en grand format ↗](../../assets/diagrams/jour-01/ml/arbre-trois-regimes.svg)

| Régime | Comment le reconnaître ? |
|---|---|
| Sous-apprentissage (underfitting) | Arbre trop peu profond : règles insuffisantes. |
| Bon compromis | Profondeur intermédiaire : séparation pertinente. |
| Surapprentissage (overfitting) | Arbre profond, petites feuilles : mémorisation et branches isolant le bruit. |

**Comment corriger ?** Ajouter de la profondeur si nécessaire ; sinon limiter max_depth, augmenter min_samples_leaf ou appliquer le pruning.

[Étude complète : scores, courbes, code Python et exercice](arbre-diagnostic.md){ .md-button .md-button--primary }
