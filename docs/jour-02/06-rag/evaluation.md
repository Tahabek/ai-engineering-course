# 06.4 · Évaluation et limites d'un RAG

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 06 · B4C9</p>

<p class="de-title">06.4 · Évaluation et limites d'un RAG</p>

<p class="de-lead">Mesurer séparément la recherche et la qualité des réponses.</p>

</div>

## 1. Construire un jeu de questions

### Comment savoir si notre assistant fonctionne ?

Une réponse qui semble correcte ne suffit pas. Nous devons distinguer deux problèmes : la recherche a-t-elle trouvé les passages utiles ? Le modèle a-t-il correctement utilisé ces passages ?

Préparez quelques questions dont vous connaissez déjà la réponse et les documents associés. Ajoutez aussi des questions impossibles à résoudre avec le corpus, par exemple un numéro de téléphone absent de tous les documents fictifs. L'assistant devrait savoir reconnaître cette absence d'information.

Préparez des questions dont les sources pertinentes sont connues, des reformulations et des questions sans réponse. Gardez un ensemble d'évaluation distinct des questions utilisées pour choisir le chunking et k.

## 2. Mesurer le retrieval

Nous reprenons la notion de précision et de rappel étudiée au Jour 1, cette fois appliquée aux documents. Imaginez que seuls A et C contiennent les informations utiles, mais que le moteur renvoie A, B et D.

| Mesure | Question simple | Exemple |
|---|---|---|
| Precision@3 | Parmi les trois résultats, combien sont utiles ? | 1 sur 3 |
| Recall@3 | Parmi les deux sources utiles, combien sont retrouvées ? | 1 sur 2 |
| Hit@3 | Au moins une source utile est-elle retrouvée ? | Oui, donc 1 |

La valeur de k désigne ici le nombre de documents récupérés. Aucune de ces métriques ne mesure à elle seule la qualité du texte généré.

Pour une question avec deux documents pertinents A et C, si le top-3 renvoie A, B, D : un document pertinent est trouvé. Precision@3 = 1/3 ; Recall@3 = 1/2. Hit@3 vaut 1 car au moins un document attendu a été retrouvé. Pour une question sans document pertinent, évaluez l'abstention à part.



```python
# Évaluer la recherche sur une question dont les sources pertinentes sont connues.
def retrieval_metrics(retrieved, relevant, k):
    # Refuser un cas sans source attendue ou un k invalide.
    if not relevant or k <= 0:
        raise ValueError("Question répondable et k positif requis")
    # Retirer les doublons en conservant l'ordre, puis prendre les k premiers.
    top = set(list(dict.fromkeys(retrieved))[:k])
    # Compter les identifiants présents à la fois dans les résultats et les sources attendues.
    hits = len(top & set(relevant))
    # Calculer précision, rappel et présence d'au moins une source pertinente.
    return {"precision_at_k": hits/k,
            "recall_at_k": hits/len(set(relevant)),
            "hit_at_k": int(hits > 0)}

# Tester avec A, B, D retrouvés et A, C attendus.
print(retrieval_metrics(["A","B","D"], {"A","C"}, 3))
```

<div class="j2-console" data-example="metrics">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Sortie attendue · à vérifier à la compilation</span></div>
<pre><code>{'precision_at_k': 0.3333333333333333, 'recall_at_k': 0.5, 'hit_at_k': 1}</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `dict.fromkeys(retrieved)` | Déduplique dans l'ordre initial. |
| `[:k]` | Limite aux k premiers documents uniques. |
| `top & set(relevant)` | Intersection entre sources récupérées et attendues. |
| `hits / k` | Fraction des k places correspondant à des sources pertinentes. |
| `hits / len(set(relevant))` | Proportion des sources pertinentes retrouvées. |
| `int(hits > 0)` | Au moins une source pertinente trouvée. |

**Interprétation.** A est retrouvée, C ne l'est pas. Hit@3 vaut 1 malgré une précision de 1/3 et un rappel de 1/2.



Ce calcul déduplique les identifiants dans l'ordre de recherche avant de prendre les k premiers documents. Les places manquantes comptent comme non pertinentes dans Precision@k. Le TP3 calcule Hit@k par source.

![Calcul visuel de Precision, Recall et Hit](../../assets/diagrams/jour-02/rag-metriques.svg)

*La source A est retrouvée, C est absente et les deux autres résultats ne sont pas pertinents.*

## 3. Évaluer la génération

Après avoir vérifié la recherche, lisez la réponse avec les passages sources à côté. Une réponse peut être bien rédigée, citer un vrai document et pourtant ajouter une information absente du texte. Le tableau suivant propose les vérifications essentielles.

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
