# 04.2 · Embeddings et similarité

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 04 · B4C9</p>

<p class="de-title">04.2 · Embeddings et similarité</p>

<p class="de-lead">Transformer un texte en vecteur et mesurer sa proximité avec un autre.</p>

</div>

## 1. Pourquoi des vecteurs ?

Une recherche exacte peut rater « arrivée tardive » si le document contient « retard ». Un modèle d'embedding transforme des phrases en vecteurs de taille fixe. Des textes proches en sens tendent à être proches selon la distance du modèle. La recherche vectorielle n'est pas un moteur de vérité.


![Projection pédagogique de vecteurs sémantiques](../../assets/diagrams/jour-02/embeddings.svg)

*Projection pédagogique de vecteurs sémantiques — illustration originale, données d'exemple fictives.*

### À quoi ressemble un embedding ?

Imaginez une carte avec des points. Les phrases parlant du train sont plutôt proches les unes des autres ; un texte de cuisine se trouve ailleurs. Un embedding réel comporte souvent beaucoup plus que deux coordonnées. Le graphique précédent est une projection illustrative en deux dimensions, pas une représentation exacte du modèle.

Un vecteur est simplement une liste de nombres. Un encodeur de phrases est le programme qui transforme un texte en cette liste. Nous pouvons ensuite comparer deux listes de nombres.

## 2. Similarité cosinus

Le cosinus répond à une question simple : est-ce que les deux vecteurs pointent dans des directions proches ? Une valeur proche de 1 signifie que les directions se ressemblent ; une valeur proche de 0 signifie qu'elles sont presque perpendiculaires ; une valeur proche de -1 signifie qu'elles sont opposées.

Pour deux vecteurs non nuls, le cosinus est le produit scalaire divisé par le produit de leurs normes. Il varie de -1 à 1. Deux vecteurs parallèles et de même orientation ont une similarité de 1. Un vecteur nul ne permet pas de définir ce cosinus.



```text
A = [1, 0]    B = [0.8, 0.6]
Produit scalaire = 0.8 ; normes = 1 et 1
Similarité = 0.8
```


<div class="j2-lab" data-j2="cosine">
<h3>Manipuler le cosinus</h3>
<p>Vecteur A fixé à (1, 0), vecteur B de norme 1. Modifiez l'angle.</p>
<label>Angle de B : <output data-value>45°</output><input type="range" min="0" max="180" value="45" data-range></label>
<div class="j2-vector"><svg viewBox="0 0 320 180" role="img" aria-label="Deux vecteurs de norme un"><path d="M40 145H280M160 155V15" stroke="#94a3b8" fill="none"/><path d="M160 140L260 140" stroke="#2563eb" stroke-width="5"/><path data-vector d="M160 140L231 69" stroke="#14b8a6" stroke-width="5"/><text x="263" y="136" fill="currentColor">A</text><text data-vector-label x="231" y="64" fill="currentColor">B</text></svg></div>
<p class="j2-result" aria-live="polite" data-result>cos(45°) = 0,707</p>
</div>

### Calcul Python avec deux vecteurs connus

```python
import numpy as np
# Créer deux vecteurs de deux coordonnées pour faciliter le calcul.
A = np.array([1., 0.])
B = np.array([.8, .6])
# Calculer le produit scalaire : somme des produits des coordonnées.
dot = np.dot(A, B)
# Calculer le produit des longueurs des deux vecteurs non nuls.
norms = np.linalg.norm(A) * np.linalg.norm(B)
# Afficher les valeurs intermédiaires et la similarité cosinus.
print(f"Produit scalaire : {dot:.2f}")
print(f"Produit des normes : {norms:.2f}")
print(f"Similarité cosinus : {dot / norms:.2f}")
```

<div class="j2-console" data-example="cosine">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Sortie attendue · à vérifier à la compilation</span></div>
<pre><code>Produit scalaire : 0.80
Produit des normes : 1.00
Similarité cosinus : 0.80</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `np.array` | Représente les deux vecteurs. |
| `np.dot(A, B)` | Calcule la somme des produits des coordonnées. |
| `np.linalg.norm` | Calcule la norme euclidienne. |
| `dot / norms` | Calcule le cosinus si les normes ne sont pas nulles. |

**Interprétation.** Les vecteurs forment un angle d'environ 36,87°. L'indice 0,80 décrit leur orientation et n'est pas une probabilité.


## 3. Des embeddings réels

Après les deux vecteurs de démonstration, nous utilisons un modèle déjà entraîné à représenter des phrases. Le programme fabrique trois vecteurs, puis compare toutes les paires. Chaque case de la matrice correspond à deux phrases : la diagonale compare une phrase avec elle-même. La matrice est symétrique.

!!! tip "L'essentiel"
    Pour rechercher des passages, on encode les textes de référence et la question avec le même modèle. On compare ensuite les vecteurs. Il ne faut pas apprendre par cœur leurs coordonnées.



```bash
python -m pip install sentence-transformers
```




```python
from sentence_transformers import SentenceTransformer
import numpy as np

# Charger le modèle pré-entraîné qui transforme une phrase en vecteur.
encoder = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)
# Préparer deux phrases proches en sens et une phrase sur un autre sujet.
phrases = ["Le train arrive en retard",
           "Le trajet a pris du retard",
           "Le restaurant sert des pâtes"]
# Calculer un vecteur par phrase et normaliser chaque vecteur.
E = encoder.encode(phrases, normalize_embeddings=True)
# Observer le nombre de vecteurs et leurs dimensions.
print("Dimensions :", E.shape)
# Comparer toutes les paires par produit scalaire (cosinus car normalisées).
print("Similarités :", np.round(E @ E.T, 3))
```

<div class="j2-console">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Exemple illustratif · non exécuté</span></div>
<pre><code>Dimensions : (3, 384)
Similarités : [[1.000, 0.850, 0.150],
               [0.850, 1.000, 0.200],
               [0.150, 0.200, 1.000]]</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `SentenceTransformer` | Charge l'encodeur multilingue pré-entraîné. |
| `encoder.encode` | Produit un vecteur par phrase. |
| `normalize_embeddings=True` | Ramène la norme de chaque vecteur à environ 1. |
| `E.shape` | Nombre de phrases et dimension des embeddings. |
| `E @ E.T` | Produit matriciel des vecteurs normalisés : matrice des cosinus. |
| `np.round` | Arrondit uniquement pour l'affichage. |

**Interprétation.** Les valeurs hors diagonale sont fictives et servent à illustrer le format. L'exécution du modèle fournit les similarités effectives.



La multiplication matricielle donne le cosinus lorsque les vecteurs sont normalisés. Les scores ne sont pas des probabilités. Le premier téléchargement peut être volumineux ; préparez le cache en amont.

## 4. Token embedding ou sentence embedding ?

Un embedding de token représente une unité interne du modèle. Un encodeur de phrases produit un vecteur pour une phrase ou un extrait. Les embeddings du RAG sont calculés avec le même encodeur pour les documents et les requêtes. Mélanger deux espaces vectoriels rend la comparaison incohérente.


## Vérifier sa compréhension

??? question "Un score élevé suffit-il à prouver qu'un document contient la bonne réponse ?"
    Non. Il faut vérifier que l'extrait apporte réellement l'information demandée.

[Continuer →](transformers.md){ .md-button .md-button--primary }
