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


## 3. Demander une sortie structurée au LLM



```python
import os
from openai import OpenAI
# Réutiliser la classe Alerte ci-dessus.
r = OpenAI().responses.parse(
    model=os.environ["OPENAI_MODEL"],
    input="Extrait uniquement les faits : RI-42, retard annoncé 20 min.",
    text_format=Alerte
)
if r.output_parsed is None:
    print("Réponse non exploitable : vérifier le statut ou le refus.")
else:
    print(r.output_parsed.model_dump())
```


Certains mots-clés JSON Schema ou contraintes ne sont pas supportés par tous les fournisseurs. En cas d'incompatibilité, utilisez un schéma de transport simple, puis validez les contraintes métier avec Pydantic. Le code nécessite un modèle compatible et une clé. Ne remplacez pas une valeur inconnue par zéro : prévoyez un champ nullable lorsqu'il est légitime.

## 4. Contrôles supplémentaires

Validez la syntaxe, les types, les contraintes et les données de référence. Une valeur bien typée peut encore être fausse. Le backend doit vérifier que le train existe et que les faits proviennent d'une source autorisée.

[Documentation Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs)


## Vérifier sa compréhension

??? question "Un JSON bien formé avec un retard de -5 respecte-t-il notre contrat ?"
    Non : retard_min doit être un entier positif ou nul dans ce contrat.

[Continuer →](tools.md){ .md-button .md-button--primary }
