# 05.3 · Structured Outputs

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 05 · B4C9</p>

<p class="de-title">05.3 · Structured Outputs</p>

<p class="de-lead">Passer du texte libre à un contrat exploitable par une application.</p>

</div>

## 1. Pourquoi structurer ?

Un frontend ne devrait pas extraire un retard en cherchant un nombre dans une phrase. Un objet typé définit les champs, les types, les valeurs admissibles et les cas d'absence.



```json
{"train_id":"RI-42","retard_min":20,"message":"Retard annoncé de 20 minutes."}
```


JSON valide signifie seulement que la syntaxe est correcte. Un JSON Schema définit la structure. Il ne certifie pas la véracité des valeurs.

## 2. Validation locale avec Pydantic



```bash
python -m pip install 'pydantic>=2,<3'
```




```python
from pydantic import BaseModel, ConfigDict, Field, ValidationError

class Alerte(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    train_id: str = Field(pattern=r"^RI-\d+$")
    retard_min: int = Field(ge=0)
    message: str

valide = '{"train_id":"RI-42","retard_min":20,"message":"Retard annoncé."}'
print(Alerte.model_validate_json(valide).model_dump())
try:
    Alerte.model_validate_json(
        '{"train_id":"RI-42","retard_min":-5,"message":"Erreur"}'
    )
except ValidationError as exc:
    print("Rejet :", exc.errors()[0]["type"])
```

<div class="j2-console" data-example="pydantic">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Sortie attendue · à vérifier à la compilation</span></div>
<pre><code>{'train_id': 'RI-42', 'retard_min': 20, 'message': 'Retard annoncé.'}
Rejet : greater_than_equal</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `BaseModel` | Définit les types et champs. |
| `ConfigDict(extra='forbid', strict=True)` | Refuse les champs imprévus et limite les conversions implicites. |
| `Field(pattern=...)` | Contraint le format de l'identifiant. |
| `Field(ge=0)` | Impose un retard annoncé positif ou nul. |
| `model_validate_json` | Analyse la chaîne JSON puis valide les champs. |
| `ValidationError` | Signale la contrainte non respectée. |

**Interprétation.** Le premier objet est valide. Le second est rejeté car -5 ne respecte pas le contrat. Un objet valide peut néanmoins être factuellement faux.




![Étapes de validation d'un JSON](../../assets/diagrams/jour-02/json-validation.svg)

*Illustration : un JSON syntaxiquement valide peut échouer aux contraintes métier.*


## 3. Demander une sortie structurée au LLM



```python
import os
from openai import OpenAI
# Un schéma de transport simple, puis validation métier locale.
class AlerteTransport(BaseModel):
    model_config = ConfigDict(extra="forbid")
    train_id: str
    retard_min: int
    message: str

r = OpenAI().responses.parse(
    model=os.environ["OPENAI_MODEL"],
    input="Extrait uniquement les faits : RI-42, retard annoncé 20 min.",
    text_format=AlerteTransport
)
if r.output_parsed is None:
    print("Réponse non exploitable : vérifier le statut ou le refus.")
else:
    alerte = Alerte.model_validate(r.output_parsed.model_dump())
    print(alerte.model_dump())
```

<div class="j2-console">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Exemple illustratif · non exécuté</span></div>
<pre><code>{'train_id': 'RI-42', 'retard_min': 20, 'message': 'Retard annoncé de 20 minutes.'}</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `AlerteTransport` | Schéma simple envoyé au fournisseur. |
| `responses.parse` | Demande une réponse structurée selon le type Python si le modèle le permet. |
| `output_parsed` | Objet analysé, ou absence de résultat exploitable. |
| `Alerte.model_validate` | Applique les contraintes métier strictes avant de retourner les données. |

**Interprétation.** Sortie possible après validation. Les refus, limites de génération et erreurs de validation doivent être gérés.



Certains mots-clés JSON Schema ou contraintes ne sont pas supportés par tous les fournisseurs. En cas d'incompatibilité, utilisez un schéma de transport simple, puis validez les contraintes métier avec Pydantic. Le code nécessite un modèle compatible et une clé. Ne remplacez pas une valeur inconnue par zéro : prévoyez un champ nullable lorsqu'il est légitime.

## 4. Contrôles supplémentaires

Validez la syntaxe, les types, les contraintes et les données de référence. Une valeur bien typée peut encore être fausse. Le backend doit vérifier que le train existe et que les faits proviennent d'une source autorisée.

[Documentation Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs)


## Vérifier sa compréhension

??? question "Un JSON bien formé avec un retard de -5 respecte-t-il notre contrat ?"
    Non : retard_min doit être un entier positif ou nul dans ce contrat.

[Continuer →](tools.md){ .md-button .md-button--primary }
