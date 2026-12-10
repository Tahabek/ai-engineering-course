# 06.2 · Vector Databases et recherche

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 06 · B4C9</p>

<p class="de-title">06.2 · Vector Databases et recherche</p>

<p class="de-lead">Indexer des embeddings et récupérer les extraits les plus proches.</p>

</div>

## 1. Une base vectorielle

Un index stocke des vecteurs et leurs identifiants, avec texte et métadonnées. À la recherche, la requête est encodée avec le même modèle ; l'index renvoie les voisins les plus proches selon une métrique. Les filtres peuvent limiter à une source ou à une version autorisée.


![Classement Top-k de quatre passages](../../assets/diagrams/jour-02/retrieval.svg)

*Classement Top-k de quatre passages — illustration originale, données d'exemple fictives.*

## 2. Similarité et distance

Le cosinus est une similarité : plus grand signifie plus proche. La distance cosinus utilisée par de nombreuses bases vaut 1 - cosinus : plus petit signifie plus proche. La métrique configurée dans l'index est importante. Top-k fixe le nombre de résultats maximum, pas leur qualité.

## 3. Chroma : un exemple sans téléchargement de modèle



```bash
python -m pip install 'chromadb>=1,<2'
```




```python
import chromadb

client = chromadb.EphemeralClient()
col = client.create_collection(
    "demo_rail", embedding_function=None,
    configuration={"hnsw": {"space": "cosine"}}
)
# Vecteurs fictifs : ils servent à isoler le fonctionnement de la base.
col.add(
    ids=["A", "B", "C"],
    embeddings=[[1.,0.], [.8,.6], [0.,1.]],
    documents=["Retards", "Correspondances", "Bagages"],
    metadatas=[{"source":"A"},{"source":"B"},{"source":"C"}]
)
r = col.query(query_embeddings=[[1.,0.]], n_results=2,
              include=["documents","metadatas","distances"])
for i, dist in zip(r["ids"][0], r["distances"][0]):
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
