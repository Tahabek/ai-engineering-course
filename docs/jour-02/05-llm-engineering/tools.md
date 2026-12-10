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

<div class="j2-console" data-example="dispatch">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Sortie attendue · à vérifier à la compilation</span></div>
<pre><code>{'retard_min': 20}</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `Args` | Définit les arguments autorisés. |
| `get_delay` | Fonction locale de lecture sur un dictionnaire fictif. |
| `dispatch` | Vérifie le nom de l'outil avant l'exécution. |
| `model_validate_json` | Vérifie types et format. |
| `print(dispatch(...))` | Exécute réellement la fonction locale. |

**Interprétation.** Le retard 20 vient de la donnée métier fictive, pas du LLM. Un nom d'outil inconnu est refusé.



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

<div class="j2-console">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Objet déclaré · représentation JSON</span></div>
<pre><code>{
  &quot;type&quot;: &quot;function&quot;,
  &quot;name&quot;: &quot;get_delay&quot;,
  &quot;description&quot;: &quot;Consulter un retard annoncé fictif.&quot;,
  &quot;parameters&quot;: {
    &quot;type&quot;: &quot;object&quot;,
    &quot;properties&quot;: {&quot;train_id&quot;: {&quot;type&quot;: &quot;string&quot;}},
    &quot;required&quot;: [&quot;train_id&quot;],
    &quot;additionalProperties&quot;: false
  },
  &quot;strict&quot;: true
}</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `type / name` | Identifient la fonction déclarée. |
| `description` | Décrit l'usage de l'outil. |
| `parameters` | Schéma des arguments. |
| `required` | Champs indispensables. |
| `additionalProperties / strict` | Restreignent le contrat ; le backend valide encore. |

**Interprétation.** Le bloc crée un dictionnaire sans l'afficher. Cette représentation JSON n'est ni un appel ni une réponse.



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

<div class="j2-console">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Exemple illustratif · non exécuté</span></div>
<pre><code>Le train RI-42 a un retard annoncé de 20 minutes.</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `history` | Conserve la question et les éléments de réponse. |
| `tools=[tool]` | Transmet le contrat au modèle. |
| `item.type == 'function_call'` | Détecte une demande d'exécution. |
| `call.arguments` | Arguments JSON à valider. |
| `call.call_id` | Relie le résultat à la demande exacte. |
| `function_call_output` | Renvoie le résultat pour synthèse. |
| `final.output_text` | Texte final proposé. |

**Interprétation.** Le modèle peut appeler l'outil ou répondre directement. Si une réponse exige des données métier, imposer l'outil et vérifier le résultat. Cette sortie est illustrative.



Cet exemple limite volontairement la boucle à une demande d'outils. Une application agentique gère des itérations bornées, les autorisations, les erreurs, l'idempotence et les confirmations pour les actions sensibles. Nous reviendrons à ces sujets au Jour 3. Le modèle ne doit jamais pouvoir exécuter arbitrairement du code.

[Documentation Function Calling](https://developers.openai.com/api/docs/guides/function-calling)


## Vérifier sa compréhension

??? question "Le LLM est-il celui qui consulte effectivement la base ?"
    Non : il demande l'outil. Le backend valide, autorise, exécute et transmet le résultat.

[Continuer →](../06-rag/index.md){ .md-button .md-button--primary }
