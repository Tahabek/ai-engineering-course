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
