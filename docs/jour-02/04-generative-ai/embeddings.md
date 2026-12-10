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

## 2. Similarité cosinus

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

## 3. Des embeddings réels



```bash
python -m pip install sentence-transformers
```




```python
from sentence_transformers import SentenceTransformer
import numpy as np

encoder = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)
phrases = ["Le train arrive en retard",
           "Le trajet a pris du retard",
           "Le restaurant sert des pâtes"]
E = encoder.encode(phrases, normalize_embeddings=True)
print("Dimensions :", E.shape)
print("Similarités :", np.round(E @ E.T, 3))
```


La multiplication matricielle donne le cosinus lorsque les vecteurs sont normalisés. Les scores ne sont pas des probabilités. Le premier téléchargement peut être volumineux ; préparez le cache en amont.

## 4. Token embedding ou sentence embedding ?

Un embedding de token représente une unité interne du modèle. Un encodeur de phrases produit un vecteur pour une phrase ou un extrait. Les embeddings du RAG sont calculés avec le même encodeur pour les documents et les requêtes. Mélanger deux espaces vectoriels rend la comparaison incohérente.


## Vérifier sa compréhension

??? question "Un score élevé suffit-il à prouver qu'un document contient la bonne réponse ?"
    Non. Il faut vérifier que l'extrait apporte réellement l'information demandée.

[Continuer →](transformers.md){ .md-button .md-button--primary }
