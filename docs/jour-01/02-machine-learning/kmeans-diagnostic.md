# K-Means — choisir une segmentation utile

!!! abstract "Objectifs pédagogiques"
    Comparer plusieurs nombres de groupes, interpréter l’inertie et la silhouette, vérifier la stabilité et la pertinence métier.

Contrairement à la classification, il n’existe pas ici de classe cible vraie à prédire. On évite donc de transposer mécaniquement l’accuracy train/validation. Nous parlons de sous-segmentation, de segmentation pertinente et de sur-segmentation. Les 150 clients sont simulés avec trois groupes, puis les deux variables sont standardisées.

## Trois découpages des mêmes clients

[Comparer les trois représentations côte à côte ↗](../../assets/diagrams/jour-01/ml/kmeans-trois-segmentations.svg)

### 1. Sous-segmentation

![Sous-segmentation — kmeans](../../assets/diagrams/jour-01/ml/kmeans-sous.svg)

**Diagnostic :** K trop petit : profils différents fusionnés (sous-segmentation). **Inertie / silhouette :** 133,4 / 0,573.

**Correction / décision :** Si des profils distincts sont fusionnés, augmenter `n_clusters` (2 → 3 → 4), comparer silhouette et inertie, examiner les centroïdes et caractéristiques métier ; vérifier l'échelle des variables.

### 2. Segmentation pertinente

![Segmentation pertinente — kmeans](../../assets/diagrams/jour-01/ml/kmeans-bon.svg)

**Diagnostic :** K pertinent : groupes interprétables, stables et séparés. **Inertie / silhouette :** 25,7 / 0,759.

**Correction / décision :** Dans l'exemple, K=3 atteint une silhouette de 0,759, contre 0,573 (K=2) et 0,367 (K=7), avec une inertie de 25,7. Retenir une segmentation stable et interprétable, pas seulement le K qui minimise l'inertie.

### 3. Sur-segmentation

![Sur-segmentation — kmeans](../../assets/diagrams/jour-01/ml/kmeans-sur.svg)

**Diagnostic :** K trop grand : groupes fragmentés (sur-segmentation), inertie artificiellement basse. **Inertie / silhouette :** 13,2 / 0,367.

**Correction / décision :** Si les groupes deviennent petits, fragmentés ou instables, réduire `n_clusters` (7 → 5 → 3), tester plusieurs initialisations (`n_init=20`), examiner les tailles des clusters, retirer les variables bruitées et sonder la stabilité.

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


## Régler et vérifier le modèle

**Réglages candidats :** `n_clusters` dans `[2, 3, 4, 5, 6, 7]`, `n_init` à 10 ou 20 ; standardiser les features et contrôler le choix de distance. Si les groupes ne sont pas compacts, comparer à DBSCAN ou au clustering hiérarchique.

**Comment vérifier que la correction fonctionne ?** Évaluer silhouette, coude, taille des groupes, interprétabilité et stabilité sur plusieurs graines ou rééchantillonnages. Si intégré en prédiction, ajuster scaler et centres sur train ; aucune accuracy sans cible.

!!! tip "Ne jamais régler sur le test"
    Comparer les candidats sur la même validation (ou par validation croisée) et ne faire varier qu'un levier à la fois pour comprendre son effet. Une fois la configuration choisie, évaluer sur le jeu de test intact lorsque la tâche le permet. Aucun réglage ne garantit une absence totale de surapprentissage ou de sous-apprentissage.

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
