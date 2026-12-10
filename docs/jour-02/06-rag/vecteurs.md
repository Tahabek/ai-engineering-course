# 06.2 · Vector Databases et recherche

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 06 · B4C9</p>

<p class="de-title">06.2 · Vector Databases et recherche</p>

<p class="de-lead">Indexer des embeddings et récupérer les extraits les plus proches.</p>

</div>

## 1. Une base vectorielle

### De la recherche par mots à la recherche par sens

Dans un moteur de recherche classique, « train en retard » et « arrivée tardive » peuvent ne pas contenir les mêmes mots. Un encodeur sémantique permet de les représenter par des vecteurs dont les directions peuvent être proches. On peut alors retrouver des passages même lorsqu'ils n'emploient pas exactement les mêmes termes.

Une base vectorielle est un système qui conserve ces vecteurs avec les informations associées. Elle permet de retrouver rapidement les passages proches d'une requête.

| Information conservée | Exemple |
|---|---|
| Identifiant | D03-01 |
| Texte | Un extrait sur le remboursement |
| Embedding | Une liste de nombres |
| Métadonnées | Document D03 et sa version |

Le vecteur sert à comparer ; le texte sert à construire la réponse. On ne transmet pas directement la liste de nombres au LLM comme contexte documentaire.

Un index stocke des vecteurs et leurs identifiants, avec texte et métadonnées. À la recherche, la requête est encodée avec le même modèle ; l'index renvoie les voisins les plus proches selon une métrique. Les filtres peuvent limiter à une source ou à une version autorisée.


![Classement Top-k de quatre passages](../../assets/diagrams/jour-02/retrieval.svg)

*Classement Top-k de quatre passages — illustration originale, données d'exemple fictives.*

## 2. Similarité et distance

### Que signifie Top-k ?

La lettre k indique combien de résultats nous souhaitons récupérer. Par exemple, Top-2 signifie les deux résultats les mieux classés. Dans le schéma, les passages A et B ont les deux similarités les plus élevées.

Une similarité élevée correspond à une proximité selon la métrique utilisée. Avec une distance, c'est l'inverse : la plus petite valeur correspond au résultat le plus proche. Cette différence est importante quand on lit la sortie de Chroma.

Le cosinus est une similarité : plus grand signifie plus proche. La distance cosinus utilisée par de nombreuses bases vaut 1 - cosinus : plus petit signifie plus proche. La métrique configurée dans l'index est importante. Top-k fixe le nombre de résultats maximum, pas leur qualité.

## 3. Chroma : un exemple sans téléchargement de modèle

Chroma est la base vectorielle locale utilisée dans le TP. Une **collection** regroupe les passages et leurs vecteurs. Le code ci-dessous stocke trois vecteurs de deux coordonnées, puis recherche les deux plus proches de [1, 0]. Nous utilisons volontairement des vecteurs simples pour comprendre la recherche sans charger un modèle d'embeddings.



```bash
python -m pip install 'chromadb>=1,<2'
```




```python
import chromadb

# Créer une base temporaire en mémoire pour cette démonstration.
client = chromadb.EphemeralClient()
# Créer une collection qui compare les vecteurs par distance cosinus.
col = client.create_collection(
    # Ne pas charger d'encodeur automatique : nous fournissons les vecteurs.
    "demo_rail", embedding_function=None,
    configuration={"hnsw": {"space": "cosine"}}
)
# Vecteurs fictifs : ils servent à isoler le fonctionnement de la base.
# Insérer ensemble les IDs, les vecteurs, les textes et leurs sources.
col.add(
    ids=["A", "B", "C"],
    embeddings=[[1.,0.], [.8,.6], [0.,1.]],
    documents=["Retards", "Correspondances", "Bagages"],
    metadatas=[{"source":"A"},{"source":"B"},{"source":"C"}]
)
# Chercher les deux vecteurs les plus proches du vecteur [1, 0].
r = col.query(query_embeddings=[[1.,0.]], n_results=2,
              include=["documents","metadatas","distances"])
# Parcourir les résultats de la première requête, du plus proche au plus éloigné.
for i, dist in zip(r["ids"][0], r["distances"][0]):
    # Afficher chaque identifiant et sa distance arrondie.
    print(i, round(dist, 2))
```

<div class="j2-console" data-example="chroma">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Sortie attendue · à vérifier à la compilation</span></div>
<pre><code>A 0.0
B 0.2</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `EphemeralClient` | Base locale temporaire. |
| `create_collection` | Crée un index avec la métrique cosinus. |
| `embedding_function=None` | Utilise les vecteurs explicitement fournis. |
| `col.add` | Associe IDs, vecteurs, textes et métadonnées. |
| `col.query` | Recherche les deux vecteurs les plus proches. |
| `ids / distances` | Lit les résultats associés à la première requête. |

**Interprétation.** A a une distance de 0 car son vecteur est identique à la requête. B a une distance de 0,2. Pour Chroma, une distance plus faible indique un résultat plus proche.



Résultat théorique : A distance 0, B distance 0.2 (à l'arrondi près). Une collection réelle utiliserait des embeddings de textes, pas ces vecteurs inventés.

## 4. Chroma ou Pinecone ?

Pinecone est une autre solution de base vectorielle, accessible comme service managé. Les deux solutions permettent de stocker et retrouver des vecteurs. Pour cette initiation, il suffit d'utiliser Chroma ; la comparaison ci-dessous permet de reconnaître l'alternative prévue dans le syllabus.

| | Chroma local | Pinecone |
|---|---|---|
| Mode | Client local ou service | Service vectoriel managé |
| Démarrage | Données locales, pratique en TP | Compte, index et configuration distante |
| Paramètres | Métrique, collection, métadonnées | Dimension, métrique, namespace et métadonnées |
| Contraintes | Stockage, sauvegarde et ressources à gérer | Réseau, coût, contrat et gouvernance |

Pinecone est présenté comme alternative ; il n'est pas nécessaire de créer un compte pour le TP. À grande échelle, évaluez la pertinence, la latence, les coûts et les droits d'accès. Une recherche approximative peut ne pas retrouver exactement tous les voisins.

[Documentation Chroma](https://cookbook.chromadb.dev/core/collections/) · [Documentation Pinecone](https://docs.pinecone.io/)


## Vérifier sa compréhension

??? question "Les deux résultats Top-k sont-ils forcément pertinents ?"
    Non : même des documents sans réponse peuvent être les plus proches. Prévoyez des tests et une stratégie d'abstention.

[Continuer →](orchestration.md){ .md-button .md-button--primary }
