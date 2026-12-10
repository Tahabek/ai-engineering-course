# 05.4 · Function Calling

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 05 · B4C9</p>

<p class="de-title">05.4 · Function Calling</p>

<p class="de-lead">Permettre au modèle de demander une action contrôlée au backend.</p>

</div>

## 1. Le principe

### Pourquoi une fonction est-elle nécessaire ?

Supposons que le voyageur demande « Quel est le retard du train RI-42 ? ». Le LLM ne connaît pas automatiquement l'état de notre application. En revanche, le backend possède une fonction capable de consulter cette information.

Le **Function Calling** permet au modèle de proposer un appel de fonction sous forme structurée : nom de la fonction et arguments. Le backend garde le contrôle. Il vérifie que la fonction est autorisée, valide les arguments, l'exécute et transmet son résultat au modèle.

### Lire le schéma étape par étape

| Étape | Dans notre exemple |
|---|---|
| Question | Quel est le retard de RI-42 ? |
| Demande du LLM | get_delay avec train_id = RI-42 |
| Backend | Valide le nom et l'identifiant |
| Fonction | Renvoie retard_min = 20 |
| Synthèse | Le LLM reformule la donnée obtenue |

L'appel de fonction ne signifie pas que le LLM a accès directement à la base de données. Le modèle propose ; le backend dispose des accès et décide.

Une sortie structurée sert à produire des données. Le function calling demande l'exécution d'un outil déclaré. Le modèle propose un nom et des arguments ; l'application décide si elle exécute l'outil, puis renvoie le résultat au modèle.


![Boucle d'appel de fonction contrôlée](../../assets/diagrams/jour-02/tool.svg)

*Boucle d'appel de fonction contrôlée — illustration originale, données d'exemple fictives.*

## 2. Exemple local : aucune API nécessaire

Pour comprendre ce mécanisme sans configuration externe, nous simulons seulement la demande que pourrait envoyer le modèle. La fonction Python, elle, est réellement exécutée. Le retard provient d'un dictionnaire de données fictives.

Lisez le code en commençant par get_delay : c'est la fonction métier. La classe Args décrit les arguments ; dispatch vérifie le nom et les arguments avant d'appeler la fonction.



```python
from pydantic import BaseModel, ConfigDict, Field
import json

# Définir les arguments que l'outil accepte.
class Args(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    # Vérifier le format de l'identifiant avant l'appel.
    train_id: str = Field(pattern=r"^RI-\d+$")

# Créer une fonction métier qui consulte les données fictives.
def get_delay(train_id):
    # Donnée fictive et outil en lecture seule.
    return {"RI-42": {"retard_min": 20}}.get(
        train_id, {"error": "Train inconnu"}
    )

# Créer un point d'entrée qui contrôle les demandes d'outil.
def dispatch(name, arguments):
    # Refuser toute fonction qui ne figure pas dans la liste autorisée.
    if name != "get_delay":
        raise ValueError("Outil interdit")
    # Valider le JSON proposé avant de l'utiliser.
    args = Args.model_validate_json(arguments)
    # Exécuter la fonction autorisée avec des arguments validés.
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

La déclaration est une fiche descriptive envoyée au modèle. Elle explique le nom de l'outil, son usage et les arguments acceptés. Elle ne contient pas le code de la fonction Python. Le modèle n'exécute donc pas cette déclaration lui-même.

Pour une initiation, retenez la différence entre le **contrat** (ce que le modèle peut demander) et l'**implémentation** (ce que le backend exécute).



```python
# Décrire l'outil au modèle : ce dictionnaire ne contient pas son implémentation.
tool = {
    "type": "function",
    "name": "get_delay",
    "description": "Consulter un retard annoncé fictif.",
    # Définir le schéma JSON des arguments autorisés.
    "parameters": {
        "type": "object",
        "properties": {"train_id": {"type": "string"}},
        # Exiger la présence de l'identifiant du train.
        "required": ["train_id"],
        # Interdire les arguments supplémentaires.
        "additionalProperties": False
    },
    # Demander au fournisseur de respecter le schéma déclaré.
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

!!! info "Approfondissement pratique"
    Cet exemple montre comment relier les deux appels API et la fonction locale. Il n'est pas nécessaire de mémoriser le protocole. Pour comprendre la notion, le schéma et l'exemple sans API suffisent.

Le premier appel peut renvoyer une demande d'outil. Le backend la traite et ajoute le résultat à l'historique. Le second appel peut produire la réponse finale à partir de ce résultat. Les éléments call_id et function_call_output relient les deux étapes.



```python
import os
from openai import OpenAI
# Créer le client API et charger la configuration du modèle.
client = OpenAI()
model = os.environ["OPENAI_MODEL"]
# Préparer la question de départ.
history = [{"role":"user","content":"Quel est le retard du train RI-42 ?"}]
# Premier appel : le modèle peut demander un outil.
r = client.responses.create(model=model, input=history, tools=[tool])
# Conserver les éléments renvoyés par le modèle pour le prochain appel.
history += r.output
# Sélectionner les demandes d'appel de fonction.
calls = [item for item in r.output if item.type == "function_call"]
# Traiter chaque demande si le modèle a choisi d'utiliser un outil.
if calls:
    for call in calls:
        # Valider puis exécuter l'outil dans le backend.
        try:
            result = dispatch(call.name, call.arguments)
        # Retourner une erreur contrôlée si la demande n'est pas valide.
        except (ValueError, TypeError):
            result = {"error": "Appel invalide"}
        # Associer le résultat de l'outil à l'identifiant exact de la demande.
        history.append({"type":"function_call_output",
                        "call_id":call.call_id,
                        "output":json.dumps(result, ensure_ascii=False)})
    # Second appel : demander une réponse qui tient compte du résultat.
    final = client.responses.create(model=model, input=history)
    print(final.output_text)
# Sans demande d'outil, le premier appel a déjà proposé une réponse.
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
