# 04.3 · Transformers et attention

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 04 · B4C9</p>

<p class="de-title">04.3 · Transformers et attention</p>

<p class="de-lead">Comprendre comment les tokens utilisent leur contexte.</p>

</div>

## 1. Le problème du contexte

Dans « le train a raté sa correspondance car il était retardé », le sens de « il » dépend de ce qui précède. Le mécanisme d'attention permet aux représentations des tokens de combiner des informations pertinentes d'autres tokens.

## 2. Query, Key, Value

Chaque position dispose d'une représentation. Des projections apprises construisent Q (requêtes), K (clés) et V (valeurs). Le produit QKᵀ mesure une compatibilité ; la division par la racine de la dimension des clés stabilise les scores. Après softmax, la somme pondérée des V construit une nouvelle représentation.



```text
Attention(Q,K,V) = softmax(Q @ K.T / sqrt(d_k) + masque) @ V
```



![Exemple fictif de matrice d'attention causale](../../assets/diagrams/jour-02/attention.svg)

*Exemple fictif de matrice d'attention causale — illustration originale, données d'exemple fictives.*

Le masque causal empêche une position de consulter des tokens futurs dans un décodeur auto-régressif. Plusieurs têtes apprennent des combinaisons différentes. Les blocs Transformer contiennent également des transformations non linéaires, des résidus et des normalisations. Les poids d'attention ne sont pas une explication causale complète du modèle.

## 3. Calcul minimal reproductible



```python
import numpy as np

scores = np.array([0.0, 2.0, 1.0])
# Softmax numériquement stable sur trois positions autorisées.
p = np.exp(scores - scores.max())
p /= p.sum()
V = np.array([[1., 0.], [0., 1.], [1., 1.]])
print("Poids :", np.round(p, 3))
print("Valeur agrégée :", np.round(p @ V, 3))
```


Résultat attendu : poids proches de [0.090, 0.665, 0.245] et vecteur agrégé [0.335, 0.910]. Ce calcul n'est pas un entraînement de Transformer : il isole une opération.

## 4. Encoder, decoder et position

Un encodeur peut lire le contexte des deux côtés pour certaines tâches. Un décodeur causal génère token par token. Des informations de position distinguent les séquences ordonnées. Les architectures réelles varient : il n'existe pas une seule implémentation universelle du Transformer.

??? info "Approfondissement : complexité"
    L'attention dense calcule une matrice de taille quadratique en longueur de séquence. Les implémentations optimisées et les variantes d'attention modifient les coûts pratiques. Le cache KV peut réutiliser des clés et valeurs lors du décodage.


## Vérifier sa compréhension

??? question "Pourquoi une position ne peut-elle pas voir la suite pendant la génération causale ?"
    Parce que ces tokens ne sont pas encore générés ; le masque interdit leur utilisation.

[Continuer →](generation.md){ .md-button .md-button--primary }
