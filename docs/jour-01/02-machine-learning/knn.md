# KNN — K plus proches voisins

<!-- ae-photo:pomme -->

*Illustration du contexte : [Pomme rouge](https://commons.wikimedia.org/wiki/File:Apple_(1).jpg) — Renee Comet / NCI, domaine public (Wikimedia Commons). La photo ne représente pas les données simulées.*


## Intuition : reconnaître un fruit

Nous avons des fruits de deux catégories A et B, représentés par deux caractéristiques numériques déjà mises sur des échelles comparables : taille et masse. Un fruit inconnu arrive. Au lieu d'apprendre une droite, nous cherchons les observations connues les plus proches et demandons à ces voisins de voter.

![Nouveau fruit et les trois voisins les plus proches](../../assets/diagrams/jour-01/ml/knn-voisins.svg)

*Nouveau fruit et les trois voisins les plus proches — illustration pédagogique.*

KNN est un algorithme **supervisé** : les voisins ont une étiquette connue. Pour une régression, on moyenne leurs cibles numériques. Il ne faut pas le confondre avec K-Means, qui découvre des groupes sans labels.

## La distance

$$d(x,z)=\sqrt{\sum_{j=1}^d(x_j-z_j)^2}$$

Exemple indépendant du graphique : point $Q=(4,3)$, voisins $A_1=(3,3)$, $A_2=(4,5)$, $B_1=(5,3)$, $B_2=(7,5)$. Les distances sont 1, 2, 1, $\sqrt{13}\approx3,61$. Pour k=3, deux A et un B votent : classe A (proportion 2/3). On choisit une règle déterministe en cas d'égalité, et on documente les ex æquo à la frontière du voisinage.

La distance de Manhattan $d_1=\sum_j|x_j-z_j|$ est une autre possibilité. Le choix dépend de la géométrie des données.

![Effet de k sur la généralisation en classification](../../assets/diagrams/jour-01/ml/knn-generalisation.svg)

Pour le diagnostic détaillé et les scores calculés, voir [Évaluation et généralisation](evaluation.md).

## Choisir k

1. Enregistrer les observations étiquetées.
2. Calculer les distances du nouveau point.
3. Trier et retenir les k voisins les plus proches.
4. Agréger leurs étiquettes (vote) ou valeurs (moyenne).

$$\hat y=\arg\max_c\sum_{i\in N_k(x)}\mathbf 1(y_i=c)$$

k=1 peut suivre le bruit local ; k élevé peut effacer les structures. On teste plusieurs valeurs sur validation, pas sur test. Les votes peuvent être pondérés par la distance.

![Influence du nombre de voisins sur les frontières de décision](../../assets/diagrams/jour-01/ml/knn-frontieres.svg)

*Influence du nombre de voisins sur les frontières de décision — illustration pédagogique.*

## KNN ou K-Means ?

| Question | KNN | K-Means |
|---|---|---|
| Labels connus ? | Oui | Non |
| k désigne… | Nombre de voisins | Nombre de groupes |
| Calcul principal | Distances au nouveau point | Distances aux centroïdes |
| Sortie | Classe ou valeur prédite | Identifiant de groupe |
| Apprentissage | Conserve les exemples | Ajuste des centres |

## Pourquoi la mise à l'échelle est importante

Si la masse est en grammes et la taille en mètres, la masse peut dominer artificiellement la distance. Standardiser les variables à partir de l'entraînement rend leur contribution plus comparable. Ce n'est pas une garantie que toutes les variables ont la même importance métier.

```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
X = [[1, 1], [2, 1], [2, 3], [3, 2], [5, 4], [5, 6], [6, 5], [7, 7], [4, 4]]
y = [0, 0, 0, 0, 1, 1, 1, 1, 0]
model = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=3))
model.fit(X, y)
print(model.predict([[4.5, 3.5]]))
```

Le pipeline apprend les moyennes et écarts-types puis mémorise les exemples transformés. Le graphique utilise les coordonnées illustratives sans ce nouveau scaling ; le code montre une bonne pratique générale. `KNeighborsRegressor` effectue une moyenne des cibles des voisins (ou moyenne pondérée).

[Ouvrir la simulation interactive](../../laboratoires/machine-learning.md#knn){ .md-button .md-button--primary }

!!! warning "Limites et coût"
    L'inférence peut être coûteuse (recherche naïve : environ O(nd) par requête, avant sélection des voisins). La mémoire, la pertinence des distances, la dimension élevée et les données déséquilibrées sont des enjeux. Des structures d'index peuvent accélérer certaines recherches.

**Application ferroviaire :** comparer un trajet à des trajets passés similaires et prédire leur classe majoritaire ou le retard moyen. Toutes les features doivent être disponibles au moment de la prédiction.
<form class="ae-quiz"><fieldset><legend>Avec k=5, trois voisins sont A et deux sont B. Quel vote uniforme ?</legend>
<label><input type="radio" name="mlknn" value="0" data-explanation="Deux votes contre trois."> B</label>
<label><input type="radio" name="mlknn" value="1" data-correct="true" data-explanation="La majorité est A."> A</label>
<label><input type="radio" name="mlknn" value="2" data-explanation="Cela correspond plutôt à une étape de K-Means."> On calcule un centroïde</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>


## Sous-apprentissage, bon ajustement et surapprentissage

![Comparaison des trois régimes sur les mêmes données](../../assets/diagrams/jour-01/ml/knn-trois-regimes.svg)

[Voir le graphique en grand format ↗](../../assets/diagrams/jour-01/ml/knn-trois-regimes.svg)

| Régime | Comment le reconnaître ? |
|---|---|
| Sous-apprentissage (underfitting) | k trop grand : le vote lisse les groupes et ignore les particularités. |
| Bon compromis | k intermédiaire : frontière stable et pertinente. |
| Surapprentissage (overfitting) | k très petit, notamment 1 : le modèle suit les observations bruitées. |

**Comment corriger ?** Sélectionner k par validation croisée, standardiser les variables et contrôler les distances.

[Étude complète : scores, courbes, code Python et exercice](knn-diagnostic.md){ .md-button .md-button--primary }
