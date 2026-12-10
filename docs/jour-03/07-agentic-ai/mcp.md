# 07.4 · Introduction à MCP

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 03 / PARTIE 07 · B4C9</p>

<p class="de-title">07.4 · Introduction à MCP</p>

<p class="de-lead">Comprendre comment relier des modèles et des services externes.</p>

</div>

## 1. Pourquoi un protocole ?

Au Jour 2, nous avons déclaré une fonction auprès d'une API LLM. Si une application doit se connecter à de nombreux services, écrire une intégration différente pour chacun peut devenir difficile. MCP (Model Context Protocol) propose un protocole standardisé pour exposer et découvrir des capacités externes.

![Host, client, serveur et service externe](../../assets/diagrams/jour-03/mcp.svg)

*Le host héberge l'expérience IA ; le client maintient la connexion au serveur MCP ; le serveur expose des capacités.*

## 2. Trois types de capacités

| Capacité | Rôle | Exemple |
|---|---|---|
| Tools | Fonctions pouvant être appelées | get_delay |
| Resources | Données consultables | Un document identifié par une URI |
| Prompts | Modèles de messages réutilisables | Une consigne de synthèse |

Le serveur MCP ne décide pas à la place du modèle. Le host conserve ses règles d'autorisation, de validation et de confidentialité. Une API REST peut être utilisée derrière un serveur MCP.

## 3. Exemple de serveur local (extension facultative)

```bash
python -m pip install 'mcp>=1,<2'
```

```python
# Déclarer un petit serveur MCP avec le SDK Python.
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Rail Intelligence Demo")

# Exposer une fonction de lecture comme outil MCP.
@mcp.tool()
def get_delay(train_id: str) -> dict:
    """Consulter un retard fictif."""
    if train_id != "RI-42":
        return {"error": "Train inconnu"}
    return {"retard_min": 20}

# Démarrer le serveur ; un client MCP doit s'y connecter.
if __name__ == "__main__":
    mcp.run(transport="stdio")
```

!!! info "Comportement attendu, non exécuté dans le cours"
    Le serveur attend des messages MCP sur son entrée standard. Il ne produit pas une réponse de chat tout seul. Une invocation de get_delay avec RI-42 renverrait l'objet contenant retard_min = 20 ; ce n'est pas une session MCP mesurée.

| Élément | Rôle |
|---|---|
| FastMCP | Déclare le serveur |
| @mcp.tool() | Rend la fonction découvrable et invocable |
| train_id: str | Décrit l'argument attendu |
| stdio | Transport local par flux d'entrée/sortie |

[Documentation officielle du SDK Python MCP](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Vérifier sa compréhension

??? question "MCP est-il un LLM ou une base vectorielle ?"
    Non, c'est un protocole de connexion entre applications et capacités externes.

[Continuer →](../08-multi-agents/index.md){ .md-button .md-button--primary }
