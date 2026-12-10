# 05.4 · Function Calling

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 05 · B4C9</p>

<p class="de-title">05.4 · Function Calling</p>

<p class="de-lead">Permettre au modèle de demander une action contrôlée au backend.</p>

</div>

## 1. Le principe

Une sortie structurée sert à produire des données. Le function calling demande l'exécution d'un outil déclaré. Le modèle propose un nom et des arguments ; l'application décide si elle exécute l'outil, puis renvoie le résultat au modèle.


![Boucle d'appel de fonction contrôlée](../../assets/diagrams/jour-02/tool.svg)

*Boucle d'appel de fonction contrôlée — illustration originale, données d'exemple fictives.*

## 2. Exemple local : aucune API nécessaire



```python
from pydantic import BaseModel, ConfigDict, Field
import json

class Args(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    train_id: str = Field(pattern=r"^RI-\d+$")

def get_delay(train_id):
    # Donnée fictive et outil en lecture seule.
    return {"RI-42": {"retard_min": 20}}.get(
        train_id, {"error": "Train inconnu"}
    )

def dispatch(name, arguments):
    if name != "get_delay":
        raise ValueError("Outil interdit")
    args = Args.model_validate_json(arguments)
    return get_delay(args.train_id)

# Exemple de demande qui pourrait provenir du LLM.
print(dispatch("get_delay", '{"train_id":"RI-42"}'))
```


Sortie attendue : un dictionnaire avec retard_min égal à 20. Si le train n'existe pas ou si les arguments sont invalides, une erreur doit être traitée par l'application.

## 3. Déclaration auprès d'une API



```python
tool = {
    "type": "function",
    "name": "get_delay",
    "description": "Consulter un retard annoncé fictif.",
    "parameters": {
        "type": "object",
        "properties": {"train_id": {"type": "string"}},
        "required": ["train_id"],
        "additionalProperties": False
    },
    "strict": True
}
```


### Boucle réelle OpenAI (un tour d'outil)



```python
import os
from openai import OpenAI
client = OpenAI()
model = os.environ["OPENAI_MODEL"]
history = [{"role":"user","content":"Quel est le retard du train RI-42 ?"}]
r = client.responses.create(model=model, input=history, tools=[tool])
history += r.output
calls = [item for item in r.output if item.type == "function_call"]
if calls:
    for call in calls:
        try:
            result = dispatch(call.name, call.arguments)
        except (ValueError, TypeError):
            result = {"error": "Appel invalide"}
        history.append({"type":"function_call_output",
                        "call_id":call.call_id,
                        "output":json.dumps(result, ensure_ascii=False)})
    final = client.responses.create(model=model, input=history)
    print(final.output_text)
else:
    print(r.output_text)
```


Cet exemple limite volontairement la boucle à une demande d'outils. Une application agentique gère des itérations bornées, les autorisations, les erreurs, l'idempotence et les confirmations pour les actions sensibles. Nous reviendrons à ces sujets au Jour 3. Le modèle ne doit jamais pouvoir exécuter arbitrairement du code.

[Documentation Function Calling](https://developers.openai.com/api/docs/guides/function-calling)


## Vérifier sa compréhension

??? question "Le LLM est-il celui qui consulte effectivement la base ?"
    Non : il demande l'outil. Le backend valide, autorise, exécute et transmet le résultat.

[Continuer →](../06-rag/index.md){ .md-button .md-button--primary }
