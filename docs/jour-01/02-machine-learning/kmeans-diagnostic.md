# K-Means — choisir une segmentation utile

!!! abstract "Objectifs pédagogiques"
    Comparer plusieurs nombres de groupes, interpréter l’inertie et la silhouette, vérifier la stabilité et la pertinence métier.

Contrairement à la classification, il n’existe pas ici de classe cible vraie à prédire. On évite donc de transposer mécaniquement l’accuracy train/validation. Nous parlons de sous-segmentation, de segmentation pertinente et de sur-segmentation. Les 150 clients sont simulés avec trois groupes, puis les deux variables sont standardisées.

## Trois découpages des mêmes clients

![Trois segmentations K-Means calculées](../../assets/diagrams/jour-01/ml/kmeans-trois-segmentations.svg)

- **K = 2 :** deux profils distincts peuvent être fusionnés. Les besoins métier des deux groupes risquent d’être confondus.
- **K = 3 :** dans cette expérience, trois groupes correspondent à la structure simulée et sont bien séparés.
- **K = 7 :** l’algorithme découpe des profils proches en petits sous-groupes ; l’inertie baisse mais les segments deviennent potentiellement instables ou inutiles.

| K | Inertie | Silhouette |
|---:|---:|---:|
| 2 | 133.4 | 0.573 |
| 3 | 25.7 | 0.759 |
| 7 | 13.2 | 0.367 |

## Choisir K et interpréter les métriques

![Inertie et silhouette pour plusieurs K](../../assets/diagrams/jour-01/ml/kmeans-selection.svg)

L’inertie décroît ou reste égale à l’optimum lorsque K augmente : un centre par observation donne une inertie nulle. Ce n’est pas un bon critère unique. La silhouette évalue la séparation relative des groupes ; elle ne garantit pas leur utilité métier.

## Remèdes et validation

| Situation | Action |
|---|---|
| Trop peu de groupes | Tester K plus grand, comparer inertie et silhouette, regarder les profils fusionnés. |
| Trop de groupes | Réduire K, vérifier la taille et la stabilité des segments. |
| Groupes mal séparés | Standardiser, revoir les variables et les distances, envisager une autre méthode (DBSCAN, clustering hiérarchique). |
| Segmentation pertinente | Comparer plusieurs initialisations et des sous-échantillons ; documenter les caractéristiques métier. |

Si le clustering est intégré dans un système prédictif, entraîner le scaler et les centres sur train seulement. Pour la segmentation exploratoire, une validation de stabilité ou un échantillon indépendant est utile, mais il n’y a pas d’accuracy sans étiquettes de référence.

## Reproduire en Python

```python
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
X, _ = make_blobs(n_samples=150, centers=[(-3,0),(1,3),(3,-2)],
                  cluster_std=[.65,.8,.7], random_state=42)
X = StandardScaler().fit_transform(X)
for k in [2,3,7]:
    m = KMeans(n_clusters=k, n_init=10, random_state=42).fit(X)
    print(k, m.inertia_, silhouette_score(X, m.labels_))
```

## Vérifier sa compréhension

<form class="ae-quiz"><fieldset><legend>Pourquoi ne pas choisir systématiquement le plus grand K ?</legend>
<label><input type="radio" name="km-diag" value="0" data-explanation="L’inertie optimale ne croît pas avec K."> Parce que l’inertie augmente toujours</label>
<label><input type="radio" name="km-diag" value="1" data-correct="true" data-explanation="Exact : interprétabilité, stabilité et séparation comptent aussi."> Parce que la compacité ne suffit pas à garantir des groupes utiles</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>
