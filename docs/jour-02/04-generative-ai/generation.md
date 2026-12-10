# 04.4 · Génération de texte

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 04 · B4C9</p>

<p class="de-title">04.4 · Génération de texte</p>

<p class="de-lead">Comprendre les probabilités et contrôler la diversité de la sortie.</p>

</div>

## 1. Logits et probabilités

Le modèle produit des scores (logits) sur son vocabulaire. Le softmax transforme ces scores en distribution de probabilités. La température T strictement positive divise les logits avant softmax. Une petite température concentre la distribution ; une grande l'aplatit. Certains fournisseurs n'exposent pas tous ces paramètres.

<div class="j2-lab" data-j2="temperature">
<h3>Laboratoire : le prochain token</h3>
<p>« Le train arrive en… » — logits fictifs : 3, 2, 1.3, 0.2.</p>
<label>Température : <output data-value>1.0</output><input type="range" min="0.1" max="2" step="0.1" value="1" data-range></label>
<div class="j2-bar-row"><span>retard</span><div class="j2-bar-track"><div data-bar></div></div><output data-percent>—</output></div>
<div class="j2-bar-row"><span>gare</span><div class="j2-bar-track"><div data-bar></div></div><output data-percent>—</output></div>
<div class="j2-bar-row"><span>avance</span><div class="j2-bar-track"><div data-bar></div></div><output data-percent>—</output></div>
<div class="j2-bar-row"><span>France</span><div class="j2-bar-track"><div data-bar></div></div><output data-percent>—</output></div>
<p class="j2-result" data-result aria-live="polite">Déplacez le curseur pour modifier la distribution.</p>
</div>

## 2. Reproduire le calcul



```python
import numpy as np
z = np.array([3., 2., 1.3, .2])

def softmax_temperature(z, T):
    if T <= 0:
        raise ValueError("T doit être positive")
    a = (z - z.max()) / T
    e = np.exp(a)
    return e / e.sum()

for T in [0.2, 1., 2.]:
    print(T, np.round(softmax_temperature(z, T), 3))
```

<div class="j2-console" data-example="temperature">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Sortie attendue · à vérifier à la compilation</span></div>
<pre><code>0.2 [0.993 0.007 0.000 0.000]
1.0 [0.621 0.228 0.113 0.038]
2.0 [0.438 0.266 0.187 0.108]</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `z` | Quatre logits fictifs. |
| `T` | Température strictement positive. |
| `(z - z.max()) / T` | Centre et redimensionne les scores. |
| `np.exp(a)` | Convertit les scores en quantités positives. |
| `e / e.sum()` | Normalise la somme à 1. |
| `np.round` | Un zéro arrondi n'implique pas une probabilité exactement nulle. |

**Interprétation.** Une faible température favorise le token de logit maximal. Une température élevée étale la distribution. Les valeurs sont calculées sur des logits fictifs.




![Comparaison des probabilités à trois températures](../../assets/diagrams/jour-02/temperature-comparaison.svg)

*Les barres sont calculées à partir des logits et de la formule softmax, sans appel de modèle.*


## 3. Stratégies de décodage

| Stratégie | Principe |
|---|---|
| Greedy | Choisir le token de probabilité maximale |
| Sampling | Tirer un token selon la distribution |
| Top-k | Limiter aux k candidats les plus probables |
| Top-p | Limiter au plus petit ensemble atteignant une masse cumulée p |

Les paramètres et leurs interactions dépendent des API. Une température basse ne garantit pas des réponses justes ; une température nulle, lorsqu'elle est acceptée, ne garantit pas toujours une reproductibilité parfaite.

## 4. Hallucinations et limites

Un LLM peut générer un texte plausible mais faux. Il ne consulte pas automatiquement une base documentaire. Des contraintes, un RAG, des contrôles et des tests aident à réduire les erreurs, sans les éliminer.


## Vérifier sa compréhension

??? question "Diminuer la température garantit-il une réponse factuellement vraie ?"
    Non : cela modifie la distribution de génération, pas la fiabilité des faits.

[Continuer →](../05-llm-engineering/index.md){ .md-button .md-button--primary }
