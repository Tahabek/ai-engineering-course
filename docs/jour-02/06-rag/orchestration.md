# 06.3 · Orchestration du RAG

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 06 · B4C9</p>

<p class="de-title">06.3 · Orchestration du RAG</p>

<p class="de-lead">Relier recherche, contexte, génération et validation dans un flux lisible.</p>

</div>

## 1. Quatre composants séparables

Le retriever renvoie des extraits. Le constructeur de contexte ajoute leurs identifiants et une limite de taille. Le générateur utilise ces extraits et la question. Le validateur vérifie le contrat de sortie et les références. Garder ces fonctions séparées facilite les tests.


![Indexation et génération dans un RAG](../../assets/diagrams/jour-02/rag.svg)

*Indexation et génération dans un RAG — illustration originale, données d'exemple fictives.*

## 2. LangChain : une chaîne minimaliste



```bash
python -m pip install langchain-core
```




```python
from langchain_core.runnables import RunnableLambda

# Fonctions fictives pour isoler l'orchestration.
def retrieve(question):
    return {"question": question, "sources": [
        {"id":"D01","text":"Retard annoncé : 20 minutes."}
    ]}

def context(data):
    passages = "\n".join(f"[{s['id']}] {s['text']}" for s in data["sources"])
    return {"question":data["question"],"context":passages}

chain = RunnableLambda(retrieve) | RunnableLambda(context)
print(chain.invoke("Quel retard ?"))
```

<div class="j2-console" data-example="orchestration">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Sortie attendue · à vérifier à la compilation</span></div>
<pre><code>{'question': 'Quel retard ?', 'context': '[D01] Retard annoncé : 20 minutes.'}</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `retrieve(question)` | Fournit une source fictive pour isoler l'orchestration. |
| `context(data)` | Construit les extraits avec leurs IDs. |
| `RunnableLambda` | Adapte une fonction au contrat Runnable. |
| `RunnableLambda` | L'opérateur de composition pipe relie les étapes. |
| `chain.invoke` | Exécute la chaîne locale. |

**Interprétation.** Le résultat est un dictionnaire question + contexte. Il est prêt à être envoyé à un générateur ; la chaîne ne produit pas elle-même une réponse LLM.



La sortie contient la question et le contexte sourcé. Ce code ne génère pas une réponse LLM : il prépare l'entrée. Le TP3 remplace le retriever fictif par Chroma et fournit une vraie étape de génération optionnelle.

## 3. Génération et citations

Un prompt doit distinguer question, règles et extraits. Les identifiants de sources permettent d'associer une affirmation à un passage. Validez que les citations existent et que les passages étayent les affirmations. Une citation présente ne suffit pas à démontrer la fidélité.

## 4. LangChain et LlamaIndex

LangChain aide à composer des fonctions et des composants d'application (retrieval, modèles, parseurs). LlamaIndex propose notamment des abstractions pour ingestion, indexation et interrogation de données. Le choix dépend du projet ; nous utilisons LangChain pour comprendre les interfaces, pas pour masquer les étapes.

[Documentation LangChain](https://docs.langchain.com/oss/python/learn) · [Documentation LlamaIndex](https://docs.llamaindex.ai/)


## Vérifier sa compréhension

??? question "Peut-on tester le retriever sans appeler un LLM ?"
    Oui, et c'est recommandé : mesurez d'abord si les sources attendues sont retrouvées.

[Continuer →](evaluation.md){ .md-button .md-button--primary }
