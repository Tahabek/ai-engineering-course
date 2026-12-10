# 10.1 · Serving avec FastAPI

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 03 / PARTIE 10 · B4C9</p>

<p class="de-title">10.1 · Serving avec FastAPI</p>

<p class="de-lead">Exposer une prédiction via une API et vérifier les entrées.</p>

</div>

## 1. Qu'est-ce que le serving ?

Le serving met un modèle à disposition d'un autre programme, par exemple le frontend d'une application. L'API reçoit des données, les valide, appelle la fonction de prédiction et retourne un résultat structuré.

![Architecture du serving](../../assets/diagrams/jour-03/serving.svg)

*FastAPI valide la requête ; le modèle calcule ; la réponse est sérialisée en JSON.*

## 2. Exemple local : contrat et test HTTP

FastAPI est un framework Python pour créer des API. Nous utilisons TestClient pour tester le service sans lancer un serveur réseau. Le calcul ci-dessous est une règle fictive, pas un modèle entraîné ; le TP4 utilise le vrai modèle issu du TP2.

```bash
python -m pip install fastapi httpx
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

# Déclarer le contrat de la requête.
class Entree(BaseModel):
    trafic: float = Field(ge=0, le=1)

app = FastAPI()

# Exposer une opération POST sur le chemin /predict.
@app.post("/predict")
def predict(data: Entree):
    # Règle fictive pour illustrer l'API.
    return {"retard_min": round(10 + 20 * data.trafic, 2)}

# Tester une requête valide puis une entrée hors contrat.
client = TestClient(app)
r = client.post("/predict", json={"trafic": 0.5})
print(r.status_code, r.json())
print(client.post("/predict", json={"trafic": 2}).status_code)
```

<div class="j2-console" data-j3-example="fastapi">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Sortie attendue · à vérifier à la compilation</span></div>
<pre><code>200 {'retard_min': 20.0}
422</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `BaseModel / Field` | Valident les champs du JSON. |
| `@app.post` | Associe une fonction à une route HTTP. |
| `TestClient` | Teste l'API localement sans serveur réseau. |
| `status_code` | 200 : succès ; 422 : entrée invalide. |

**Interprétation.** Le serveur refuse une valeur hors de [0,1] avant d'appeler le calcul. En TP4, le modèle entraîné remplace la règle fictive.

## 3. Du TP2 à l'inférence

Le modèle du TP2 reçoit 47 features transformées, dans un ordre défini. Il faut réutiliser le pipeline du TP1 pour transformer des entrées brutes. Le TP4 travaille d'abord sur des lignes déjà transformées afin d'isoler le serving. Ne normalisez pas une deuxième fois ces lignes.

Un service réel doit aussi gérer les erreurs, les versions, les ressources et les accès. Les étapes de déploiement public ne sont pas nécessaires pour ce laboratoire local.

[Documentation FastAPI : corps des requêtes](https://fastapi.tiangolo.com/tutorial/body/).

## Vérifier sa compréhension

??? question "Pourquoi une entrée avec les bonnes valeurs dans le mauvais ordre peut être problématique ?"
    Le modèle interprète chaque position selon le contrat d'entraînement ; l'ordre des features doit rester cohérent.

[Continuer →](monitoring.md){ .md-button .md-button--primary }
