# 05.3 · Structured Outputs

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 05 · B4C9</p>

<p class="de-title">05.3 · Structured Outputs</p>

<p class="de-lead">Passer du texte libre à un contrat exploitable par une application.</p>

</div>

## 1. Pourquoi structurer ?

Un humain comprend facilement une phrase comme « Le RI-42 a vingt minutes de retard ». Une application doit souvent afficher le nombre dans un champ, choisir une couleur d'alerte ou effectuer un calcul. Elle a besoin d'un résultat prévisible.

**JSON** (JavaScript Object Notation) est un format de représentation de données, avec des clés et des valeurs. En Python, on peut lire un objet JSON sous forme de dictionnaire. Un **schéma** fixe ce qui est autorisé : les champs attendus et leurs types.

| Donnée | Type voulu |
|---|---|
| train_id | Texte |
| retard_min | Entier positif ou nul |
| message | Texte à afficher |

L'idée n'est pas d'apprendre toute la syntaxe JSON Schema, mais de comprendre pourquoi le backend a besoin d'un contrat.

Un frontend ne devrait pas extraire un retard en cherchant un nombre dans une phrase. Un objet typé définit les champs, les types, les valeurs admissibles et les cas d'absence.



```json
{"train_id":"RI-42","retard_min":20,"message":"Retard annoncé de 20 minutes."}
```


JSON valide signifie seulement que la syntaxe est correcte. Un JSON Schema définit la structure. Il ne certifie pas la véracité des valeurs.

## 2. Validation locale avec Pydantic

Pydantic est une bibliothèque Python qui vérifie qu'un objet respecte une structure définie. On déclare les champs d'une classe, puis on lui soumet les données reçues. Si les types ou les contraintes ne conviennent pas, une erreur est levée.

Dans l'exemple ci-dessous, le premier objet contient 20 minutes : il est accepté. Le second contient -5 minutes, ce qui contredit notre contrat de retard annoncé : il doit être refusé. Ce test ne nécessite pas de LLM.



```bash
python -m pip install 'pydantic>=2,<3'
```




```python
from pydantic import BaseModel, ConfigDict, Field, ValidationError

# Définir les trois champs que l'application exige.
class Alerte(BaseModel):
    # Refuser les champs inattendus et les conversions implicites.
    model_config = ConfigDict(extra="forbid", strict=True)
    # Exiger un identifiant du type RI-42.
    train_id: str = Field(pattern=r"^RI-\d+$")
    # Imposer un nombre entier positif ou nul.
    retard_min: int = Field(ge=0)
    # Conserver le texte destiné à l'utilisateur.
    message: str

# Préparer un premier exemple conforme au contrat.
valide = '{"train_id":"RI-42","retard_min":20,"message":"Retard annoncé."}'
# Valider le JSON et afficher l'objet obtenu.
print(Alerte.model_validate_json(valide).model_dump())
# Tester volontairement une valeur incompatible avec le contrat.
try:
    Alerte.model_validate_json(
        '{"train_id":"RI-42","retard_min":-5,"message":"Erreur"}'
    )
# Intercepter l'erreur de validation et afficher sa nature.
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

Deux opérations se complètent : le fournisseur guide la génération vers un objet structuré lorsque le modèle le permet ; notre backend vérifie ensuite les règles propres à l'application. Un JSON conforme n'est pas forcément vrai : le modèle peut produire un identifiant valide mais inexistant.

Le code suivant réutilise la classe de validation de la section précédente. Pour l'essayer, exécutez d'abord cette classe puis configurez votre accès API. Le détail des schémas compatibles avec chaque fournisseur relève de l'approfondissement.



```python
import os
from openai import OpenAI
# Un schéma de transport simple, puis validation métier locale.
# Décrire un format de réponse simple, compatible avec la génération structurée.
class AlerteTransport(BaseModel):
    model_config = ConfigDict(extra="forbid")
    train_id: str
    retard_min: int
    message: str

# Demander au modèle d'extraire les données dans ce format.
r = OpenAI().responses.parse(
    model=os.environ["OPENAI_MODEL"],
    input="Extrait uniquement les faits : RI-42, retard annoncé 20 min.",
    # Indiquer la classe utilisée pour analyser la réponse.
    text_format=AlerteTransport
)
# Ne pas utiliser la réponse si aucun objet n'a pu être produit.
if r.output_parsed is None:
    print("Réponse non exploitable : vérifier le statut ou le refus.")
else:
    # Appliquer ensuite les contraintes métier strictes de la classe Alerte.
    alerte = Alerte.model_validate(r.output_parsed.model_dump())
    # Afficher uniquement les données validées.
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

!!! tip "Trois questions à retenir"
    Est-ce que le JSON est lisible ? Est-ce qu'il respecte les types et contraintes ? Est-ce que les valeurs sont exactes par rapport à nos données métier ? Ces vérifications sont différentes.



Validez la syntaxe, les types, les contraintes et les données de référence. Une valeur bien typée peut encore être fausse. Le backend doit vérifier que le train existe et que les faits proviennent d'une source autorisée.

[Documentation Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs)


## Vérifier sa compréhension

??? question "Un JSON bien formé avec un retard de -5 respecte-t-il notre contrat ?"
    Non : retard_min doit être un entier positif ou nul dans ce contrat.

[Continuer →](tools.md){ .md-button .md-button--primary }
