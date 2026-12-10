# 04.3 · Transformers et attention

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 04 · B4C9</p>

<p class="de-title">04.3 · Transformers et attention</p>

<p class="de-lead">Comprendre comment les tokens utilisent leur contexte.</p>

</div>

## 1. Le problème du contexte

Dans « le train a raté sa correspondance car il était retardé », le sens de « il » dépend de ce qui précède. Le mécanisme d'attention permet aux représentations des tokens de combiner des informations pertinentes d'autres tokens.

## 2. Query, Key, Value

### L'idée à retenir d'abord

L'attention est un mécanisme qui combine les informations des autres positions pour enrichir une représentation. Imaginez que, pour interpréter « il », le modèle accorde davantage de poids au mot « train » qu'à d'autres mots du contexte. Dans le schéma, chaque ligne indique comment une position répartit ses poids sur les positions disponibles.

On peut retenir l'analogie suivante : une **Query** (requête) décrit ce que la position cherche ; une **Key** (clé) sert à mesurer sa compatibilité avec une autre position ; une **Value** (valeur) contient les informations à combiner. Ce sont en réalité des vecteurs numériques appris, pas des questions écrites en français.

### Le calcul, pour aller plus loin

Chaque position dispose d'une représentation. Des projections apprises construisent Q (requêtes), K (clés) et V (valeurs). Le produit QKᵀ mesure une compatibilité ; la division par la racine de la dimension des clés stabilise les scores. Après softmax, la somme pondérée des V construit une nouvelle représentation.



```text
Attention(Q,K,V) = softmax(Q @ K.T / sqrt(d_k) + masque) @ V
```



![Exemple fictif de matrice d'attention causale](../../assets/diagrams/jour-02/attention.svg)

*Exemple fictif de matrice d'attention causale — illustration originale, données d'exemple fictives.*

Le masque causal empêche une position de consulter des tokens futurs dans un décodeur auto-régressif. Plusieurs têtes apprennent des combinaisons différentes. Les blocs Transformer contiennent également des transformations non linéaires, des résidus et des normalisations. Les poids d'attention ne sont pas une explication causale complète du modèle.

## 3. Calcul minimal reproductible

**Exemple guidé :** trois positions ont des scores 0, 2 et 1. Le softmax les transforme en poids dont la somme est 1. On multiplie chaque vecteur de valeur par son poids et on additionne le tout. Le deuxième vecteur contribue davantage parce qu'il reçoit le poids le plus élevé.

Le code suivant illustre cette seule opération. Il est facultatif de savoir refaire le calcul à la main : pour la suite, il suffit de comprendre le rôle du contexte.



```python
import numpy as np

# Utiliser trois scores de compatibilité fictifs, un par position autorisée.
scores = np.array([0.0, 2.0, 1.0])
# Softmax numériquement stable sur trois positions autorisées.
p = np.exp(scores - scores.max())
# Diviser chaque poids par leur somme : les poids totalisent maintenant 1.
p /= p.sum()
# Associer à chaque position un vecteur de valeur de dimension 2.
V = np.array([[1., 0.], [0., 1.], [1., 1.]])
# Afficher les poids attribués aux trois positions.
print("Poids :", np.round(p, 3))
# Additionner les valeurs pondérées : résultat de l'attention.
print("Valeur agrégée :", np.round(p @ V, 3))
```

<div class="j2-console" data-example="attention">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Sortie attendue · à vérifier à la compilation</span></div>
<pre><code>Poids : [0.09  0.665 0.245]
Valeur agrégée : [0.335 0.91 ]</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `scores` | Scores fictifs de compatibilité pour trois positions. |
| `scores - scores.max()` | Stabilise numériquement l'exponentielle. |
| `np.exp(...) / somme` | Transforme les scores en poids positifs dont la somme vaut 1. |
| `V` | Trois vecteurs de valeurs de dimension 2. |
| `p @ V` | Somme pondérée des valeurs : un nouveau vecteur. |

**Interprétation.** La deuxième position reçoit environ 66,5 % du poids. Le résultat agrège les valeurs. Il s'agit d'une opération d'attention isolée, pas d'un Transformer complet.



Résultat attendu : poids proches de [0.090, 0.665, 0.245] et vecteur agrégé [0.335, 0.910]. Ce calcul n'est pas un entraînement de Transformer : il isole une opération.


![Poids d'attention calculés pour trois positions](../../assets/diagrams/jour-02/attention-calcul.svg)

*Graphique calculé à partir du code : les longueurs des barres représentent les probabilités.*


## 4. Encoder, decoder et position

Pour notre initiation, retenez surtout deux usages : un encodeur sert notamment à représenter ou classer du texte ; un décodeur auto-régressif produit progressivement du texte. Les architectures peuvent combiner ces composants. La position d'un token compte, puisque les phrases « le train dépasse le bus » et « le bus dépasse le train » ne signifient pas la même chose.

Un encodeur peut lire le contexte des deux côtés pour certaines tâches. Un décodeur causal génère token par token. Des informations de position distinguent les séquences ordonnées. Les architectures réelles varient : il n'existe pas une seule implémentation universelle du Transformer.

??? info "Approfondissement : complexité"
    L'attention dense calcule une matrice de taille quadratique en longueur de séquence. Les implémentations optimisées et les variantes d'attention modifient les coûts pratiques. Le cache KV peut réutiliser des clés et valeurs lors du décodage.


## Vérifier sa compréhension

??? question "Pourquoi une position ne peut-elle pas voir la suite pendant la génération causale ?"
    Parce que ces tokens ne sont pas encore générés ; le masque interdit leur utilisation.

[Continuer →](generation.md){ .md-button .md-button--primary }
