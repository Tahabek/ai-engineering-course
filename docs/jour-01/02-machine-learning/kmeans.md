# K-Means — découvrir des profils de clients

<!-- ae-photo:chariot -->

*Illustration du contexte : [Chariot de courses](https://commons.wikimedia.org/wiki/File:Shopping_cart.jpg) — Guanaco, CC0 (Wikimedia Commons). La photo ne représente pas les données simulées.*


On dispose de revenus et de dépenses, mais pas d'étiquette de segment. On souhaite identifier des groupes de comportements similaires. K-Means minimise la dispersion autour de K centres. Les groupes ne sont pas forcément des catégories « vraies ».

![Initialisation, affectation et mise à jour des centroïdes sur le même nuage](../../assets/diagrams/jour-01/ml/kmeans-etapes.svg)

*Initialisation, affectation et mise à jour des centroïdes sur le même nuage — illustration pédagogique.*

## L'algorithme de Lloyd

1. Choisir K et initialiser K centroïdes (par exemple k-means++).
2. Affecter chaque point au centroïde le plus proche (distance euclidienne).
3. Recalculer chaque centroïde comme moyenne des points affectés.
4. Répéter jusqu'à stabilisation, tolérance ou nombre maximal d'itérations.

$$c_i=\arg\min_k\|x_i-\mu_k\|_2^2,\qquad \mu_k=\frac{1}{|C_k|}\sum_{x_i\in C_k}x_i$$

Exemple : quatre clients (1,1), (2,1), (7,6), (8,6). K=2, centres initiaux (1,1) et (7,6). Pour (2,1), distances 1 et $\sqrt{50}$ : groupe 1. Pour (8,6), distances $\sqrt{74}$ et 1 : groupe 2. Après affectation, centres (1,5 ; 1) et (7,5 ; 6), notation décimale française. En notation Python : (1.5, 1) et (7.5, 6).

## Inertie

$$J=\sum_{k=1}^K\sum_{x_i\in C_k}\|x_i-\mu_k\|_2^2$$

Au départ l'inertie est 2 (deux points à distance 1). Après mise à jour, les quatre distances valent 0,5 ; l'inertie vaut 1. Chaque étape standard d'affectation ou de moyenne ne fait pas augmenter l'objectif. L'optimum final dépend de l'initialisation.

![Inertie mesurée pour plusieurs valeurs de K](../../assets/diagrams/jour-01/ml/coude.svg)

*Inertie mesurée pour plusieurs valeurs de K — illustration pédagogique.*

Le coude est un compromis entre compacité et simplicité. K=n donne souvent une inertie nulle sans être utile. Le score silhouette $s(i)=\frac{b(i)-a(i)}{\max(a(i),b(i))}$ compare la distance moyenne au groupe propre a et au groupe voisin le plus proche b. Près de 1 : séparation favorable ; proche de 0 : frontière ; négatif : affectation potentiellement discutable. La silhouette nécessite entre 2 et n−1 groupes distincts.

```python
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
X = [[1,1],[2,1],[7,6],[8,6]]
X_scaled = StandardScaler().fit_transform(X)
model = KMeans(n_clusters=2, n_init=10, random_state=42).fit(X_scaled)
print(model.labels_, model.inertia_)
```

L'inertie de ce code diffère de l'exemple manuel car les features ont été standardisées. Les identifiants de clusters sont arbitraires. K-Means suppose une distance pertinente et favorise les groupes compacts, souvent difficiles pour les formes non convexes ou les densités très différentes.

[Ouvrir la simulation interactive](../../laboratoires/machine-learning.md#kmeans){ .md-button .md-button--primary }

**Application ferroviaire :** explorer des profils de trajets à partir des retards passés et du nombre d'arrêts. Si le clustering sert à enrichir un modèle prédictif, les centres doivent être appris seulement sur l'entraînement.
<form class="ae-quiz"><fieldset><legend>Que représente K dans K-Means ?</legend>
<label><input type="radio" name="mlkm" value="0" data-explanation="C’est le rôle de k dans KNN."> Le nombre de voisins votants</label>
<label><input type="radio" name="mlkm" value="1" data-correct="true" data-explanation="K fixe le nombre de centres."> Le nombre de groupes demandés</label>
<label><input type="radio" name="mlkm" value="2" data-explanation="Les features sont indépendantes de K."> Le nombre de variables</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>


## Sous-segmentation, segmentation pertinente et sur-segmentation

Même jeu de 150 clients synthétiques ; les couleurs indiquent les groupes attribués, les croix les centroïdes.

### 1. Sous-segmentation

![Sous-segmentation — kmeans](../../assets/diagrams/jour-01/ml/kmeans-sous.svg)

**Diagnostic :** K trop petit : profils différents fusionnés (sous-segmentation).

**Inertie / silhouette :** 133,4 / 0,573.

**Correction à tester :** Si des profils distincts sont fusionnés, augmenter `n_clusters` (2 → 3 → 4), comparer silhouette et inertie, examiner les centroïdes et caractéristiques métier ; vérifier l'échelle des variables.

### 2. Segmentation pertinente

![Segmentation pertinente — kmeans](../../assets/diagrams/jour-01/ml/kmeans-bon.svg)

**Diagnostic :** K pertinent : groupes interprétables, stables et séparés.

**Inertie / silhouette :** 25,7 / 0,759.

**Décision / correction :** Dans l'exemple, K=3 atteint une silhouette de 0,759, contre 0,573 (K=2) et 0,367 (K=7), avec une inertie de 25,7. Retenir une segmentation stable et interprétable, pas seulement le K qui minimise l'inertie.

### 3. Sur-segmentation

![Sur-segmentation — kmeans](../../assets/diagrams/jour-01/ml/kmeans-sur.svg)

**Diagnostic :** K trop grand : groupes fragmentés (sur-segmentation), inertie artificiellement basse.

**Inertie / silhouette :** 13,2 / 0,367.

**Correction à tester :** Si les groupes deviennent petits, fragmentés ou instables, réduire `n_clusters` (7 → 5 → 3), tester plusieurs initialisations (`n_init=20`), examiner les tailles des clusters, retirer les variables bruitées et sonder la stabilité.

[Comparer les trois représentations côte à côte ↗](../../assets/diagrams/jour-01/ml/kmeans-trois-segmentations.svg)

**Réglages candidats :** `n_clusters` dans `[2, 3, 4, 5, 6, 7]`, `n_init` à 10 ou 20 ; standardiser les features et contrôler le choix de distance. Si les groupes ne sont pas compacts, comparer à DBSCAN ou au clustering hiérarchique.

**Comment vérifier que la correction fonctionne ?** Évaluer silhouette, coude, taille des groupes, interprétabilité et stabilité sur plusieurs graines ou rééchantillonnages. Si intégré en prédiction, ajuster scaler et centres sur train ; aucune accuracy sans cible.

!!! tip "Ne jamais régler sur le test"
    Comparer les candidats sur la même validation (ou par validation croisée) et ne faire varier qu'un levier à la fois pour comprendre son effet. Une fois la configuration choisie, évaluer sur le jeu de test intact lorsque la tâche le permet. Aucun réglage ne garantit une absence totale de surapprentissage ou de sous-apprentissage.

[Étude complète : scores, courbes, code Python et exercice](kmeans-diagnostic.md){ .md-button .md-button--primary }
