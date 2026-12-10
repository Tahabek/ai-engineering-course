# 05.1 · Utiliser une API LLM

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 05 · B4C9</p>

<p class="de-title">05.1 · Utiliser une API LLM</p>

<p class="de-lead">Comprendre la requête, la réponse et la frontière entre frontend et backend.</p>

</div>

## 1. Anatomie d'une requête

### Une conversation entre deux programmes

Le client Python est notre programme ; le serveur du fournisseur héberge le modèle. Le client transmet une demande (requête) et le serveur retourne un résultat (réponse). Le SDK est une bibliothèque qui facilite ces appels depuis Python, sans construire manuellement la requête HTTP.

Une **clé API** identifie et autorise l'accès à un compte ou projet. Elle peut permettre des appels facturés : ne la placez jamais dans le navigateur, dans un notebook partagé ou dans GitHub. Les variables d'environnement permettent de fournir la clé au processus sans l'écrire dans le code.

### Exemple de circulation des données

| Étape | Exemple |
|---|---|
| Donnée métier | RI-42, retard annoncé de 20 minutes |
| Instruction | Reformuler en français sans ajouter de fait |
| Requête au modèle | Modèle choisi + instruction + donnée |
| Réponse attendue | Une phrase qui conserve RI-42 et 20 minutes |
| Backend | Vérification puis transmission au frontend |

Les résultats affichés plus bas sont illustratifs pour les appels externes. Il suffit de comprendre un des trois SDK pour commencer : les autres suivent le même principe général.

Une requête comporte un modèle, une entrée (messages ou texte), éventuellement des instructions et des paramètres. Les trois fournisseurs ne partagent pas nécessairement les mêmes noms d'arguments ni les mêmes limites. Le backend conserve la clé dans une variable d'environnement et renvoie seulement le résultat utile au frontend.

| Élément | Rôle |
|---|---|
| Modèle | Identifiant disponible sur le compte |
| Instructions | Comportement souhaité |
| Entrée | Question ou données autorisées |
| Budget de sortie | Limite de génération selon l'API |
| Réponse | Texte, éléments structurés, appels d'outils et usage |

## 2. OpenAI — Responses API

### Premier exemple à étudier

Avant l'exécution, installez la bibliothèque et configurez localement les variables d'environnement de votre compte. OPENAI_MODEL doit désigner un modèle accessible avec votre clé. Si vous n'avez pas d'accès API, lisez simplement le code et son exemple de sortie.

Dans ce programme, la création du client prépare la communication ; l'appel responses.create effectue la demande ; print affiche le texte retourné. C'est l'ensemble du cycle requête-réponse.



```bash
python -m pip install openai
```




```python
import os
from openai import OpenAI

# Configurer OPENAI_API_KEY et OPENAI_MODEL côté serveur.
# Créer le client avec la clé d'environnement et limiter l'attente.
client = OpenAI(timeout=30.0, max_retries=1)
# Envoyer une instruction et une donnée métier fictive au modèle choisi.
response = client.responses.create(
    # Lire l'identifiant du modèle depuis la configuration du serveur.
    model=os.environ["OPENAI_MODEL"],
    # Préciser le comportement souhaité : reformuler sans inventer.
    instructions="Reformule en français, sans ajouter de fait.",
    # Fournir au modèle le texte à traiter.
    input="Train RI-42 : retard annoncé de 20 minutes.",
    # Limiter la taille de la réponse.
    max_output_tokens=200
)
# Afficher uniquement le texte de la réponse.
print(response.output_text)
```

<div class="j2-console">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Exemple illustratif · non exécuté</span></div>
<pre><code>Le train RI-42 présente un retard annoncé de 20 minutes.</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `OpenAI(...)` | Lit OPENAI_API_KEY dans l'environnement. |
| `timeout / max_retries` | Bornent l'attente et les relances. |
| `responses.create` | Envoie la demande de génération. |
| `instructions / input` | Séparent les consignes du contenu. |
| `max_output_tokens` | Limite le budget de sortie. |
| `output_text` | Récupère le texte produit. |

**Interprétation.** La reformulation doit conserver RI-42 et 20 minutes. Aucun appel facturé n'a été exécuté.



## 3. Anthropic — Messages API

### Alternative : le même besoin avec un autre fournisseur

Observez les différences de noms : system porte les instructions, messages contient l'entrée utilisateur et max_tokens fixe la limite de sortie. L'objectif reste exactement le même. Vous n'avez pas besoin de mettre en place les trois fournisseurs.



```bash
python -m pip install anthropic
```




```python
import os
from anthropic import Anthropic

# Créer le client : la clé est lue depuis ANTHROPIC_API_KEY.
client = Anthropic()
# Envoyer une requête avec les instructions et le message utilisateur.
r = client.messages.create(
    model=os.environ["ANTHROPIC_MODEL"],
    max_tokens=200,
    # Définir la consigne générale de reformulation.
    system="Reformule sans ajouter de fait.",
    # Fournir les messages avec leurs rôles.
    messages=[{"role":"user","content":"Train RI-42 : retard de 20 minutes."}]
)
# Réunir les blocs de texte renvoyés par le fournisseur.
print("".join(b.text for b in r.content if b.type == "text"))
```

<div class="j2-console">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Exemple illustratif · non exécuté</span></div>
<pre><code>Le train RI-42 a un retard de 20 minutes.</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `Anthropic()` | Crée un client avec ANTHROPIC_API_KEY. |
| `messages.create` | Appelle l'API Messages. |
| `system` | Donne les instructions globales. |
| `messages` | Transmet les messages et leurs rôles. |
| `r.content` | Contient les blocs de réponse ; on assemble les blocs texte. |

**Interprétation.** Le contrat et les champs varient selon le fournisseur. Ce texte est illustratif.



## 4. Mistral — Chat Completions

### Alternative : une troisième interface

Ici, l'instruction et l'entrée sont représentées comme deux messages de rôles différents. La réponse est accessible dans la liste des choix. Apprenez le principe, pas les noms des méthodes par cœur : les documentations officielles sont les références lorsque vous développez.



```bash
python -m pip install mistralai
```




```python
import os
from mistralai import Mistral

# Créer le client avec la clé conservée dans l'environnement.
client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])
# Envoyer la requête au modèle choisi.
r = client.chat.complete(
    model=os.environ["MISTRAL_MODEL"],
    # Séparer les instructions système de la donnée utilisateur.
    messages=[{"role":"system","content":"Reformule sans ajouter de fait."},
              {"role":"user","content":"Train RI-42 : retard de 20 minutes."}],
    # Limiter la longueur de la génération.
    max_tokens=200
)
# Lire le contenu de la première proposition de réponse.
print(r.choices[0].message.content)
```

<div class="j2-console">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Exemple illustratif · non exécuté</span></div>
<pre><code>Un retard de 20 minutes est annoncé pour le train RI-42.</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `Mistral(api_key=...)` | Lit la clé côté serveur. |
| `client.chat.complete` | Exécute la requête Chat Completions. |
| `messages` | Liste des messages système et utilisateur. |
| `r.choices[0].message.content` | Accède au premier résultat ; vérifier qu'il est présent et exploitable. |

**Interprétation.** La sortie exacte varie avec le modèle et la requête.



Ces appels sont des alternatives, pas des dépendances cumulatives. Choisissez un fournisseur et renseignez un identifiant de modèle accessible. Le texte de sortie varie ; vérifiez qu'il ne transforme pas le fait fourni.

## 5. Erreurs et intégration

Un appel distant peut échouer même si votre code Python est correct. La connexion peut être interrompue, la clé refusée ou la limite du compte atteinte. Pour un utilisateur final, cela doit se traduire par un message compréhensible et non une page bloquée. Les erreurs ci-dessous sont les principaux cas à reconnaître.

| Cas | Traitement |
|---|---|
| 401/403 | Vérifier les droits et la clé côté serveur |
| 429 | Limiter le débit ; retries bornés avec backoff |
| Timeout ou 5xx | Réessayer si approprié, afficher une erreur claire |
| Réponse vide ou incomplète | Ne pas afficher un résultat inventé |

N'affichez pas les clés ni les entrées sensibles dans les journaux. Le streaming améliore l'affichage progressif, mais ne supprime pas les coûts et ne dispense pas de valider la réponse.

## Références officielles

[OpenAI Responses API](https://developers.openai.com/api/reference/python/resources/responses/methods/create) · [Anthropic Messages](https://docs.anthropic.com/en/api/messages) · [Mistral Chat](https://docs.mistral.ai/api/endpoint/chat)


## Vérifier sa compréhension

??? question "Pourquoi ne faut-il pas placer la clé API dans le JavaScript du navigateur ?"
    Le code et ses requêtes sont inspectables par l'utilisateur ; la clé doit rester côté serveur.

[Continuer →](prompts.md){ .md-button .md-button--primary }
