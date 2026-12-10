# 06.4 · Évaluation et limites d'un RAG

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 06 · B4C9</p>

<p class="de-title">06.4 · Évaluation et limites d'un RAG</p>

<p class="de-lead">Mesurer séparément la recherche et la qualité des réponses.</p>

</div>

## 1. Construire un jeu de questions

Préparez des questions dont les sources pertinentes sont connues, des reformulations et des questions sans réponse. Gardez un ensemble d'évaluation distinct des questions utilisées pour choisir le chunking et k.

## 2. Mesurer le retrieval

Pour une question avec deux documents pertinents A et C, si le top-3 renvoie A, B, D : un document pertinent est trouvé. Precision@3 = 1/3 ; Recall@3 = 1/2. Hit@3 vaut 1 car au moins un document attendu a été retrouvé. Pour une question sans document pertinent, évaluez l'abstention à part.



```python
def retrieval_metrics(retrieved, relevant, k):
    if not relevant or k <= 0:
        raise ValueError("Question répondable et k positif requis")
    top = set(retrieved[:k])
    hits = len(top & set(relevant))
    return {"precision_at_k": hits/k,
            "recall_at_k": hits/len(set(relevant)),
            "hit_at_k": int(hits > 0)}

print(retrieval_metrics(["A","B","D"], {"A","C"}, 3))
```


Ce calcul porte sur les documents uniques, pas sur le nombre de chunks répétés. Le TP3 calcule Hit@k par source.

## 3. Évaluer la génération

| Critère | Question |
|---|---|
| Exactitude | La réponse correspond-elle à la vérité de référence ? |
| Fidélité | Les affirmations sont-elles supportées par les extraits ? |
| Citations | Les identifiants renvoient-ils aux bonnes sources ? |
| Abstention | Le système sait-il ne pas répondre sans preuve ? |
| Qualité logicielle | Latence, coût, erreurs et confidentialité |

Une évaluation humaine sur des cas ciblés reste utile. Un LLM évaluateur peut aider à grande échelle, mais doit lui-même être validé.

## 4. Diagnostiquer

Si le bon document n'est pas retrouvé, examinez le corpus, le chunking, l'encodeur et k. Si la source est retrouvée mais que la réponse est fausse, examinez le prompt et le modèle. Si la réponse cite une source inexistante, rejetez-la ou demandez une correction. Aucun seuil universel de similarité n'est fiable.


## Vérifier sa compréhension

??? question "Le RAG a retrouvé la source correcte, mais la réponse est fausse. Quel composant diagnostiquer en premier ?"
    La construction du contexte et la génération : la recherche n'est pas la seule cause possible.

[Continuer →](../tp3/index.md){ .md-button .md-button--primary }
