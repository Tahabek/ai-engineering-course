# 04.1 · Tokenisation

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 04 · B4C9</p>

<p class="de-title">04.1 · Tokenisation</p>

<p class="de-lead">Un LLM manipule des identifiants de tokens, pas directement des mots.</p>

</div>

## 1. Du texte aux tokens

Un tokenizer transforme une chaîne de caractères en éléments d'un vocabulaire, puis en identifiants entiers. Un token peut être un mot, une partie de mot, un espace associé, un signe ou une autre unité. Les découpages diffèrent selon le modèle.

<div class="j2-token-example"><span>Le</span><span> train</span><span> arrive</span><span> en</span><span> retard</span><span>.</span></div>

*Découpage illustratif, non calculé par un tokenizer réel.*

### Pourquoi découper le texte ?

Un ordinateur ne manipule pas directement le sens d'une phrase. Il faut une représentation numérique. Un vocabulaire associe des unités de texte à des identifiants. Le modèle reçoit une séquence de ces identifiants et non le texte brut.

Un même mot peut être découpé en plusieurs unités, par exemple un mot rare peut être composé de fragments connus. Les IDs sont des indices : 42 ne signifie pas un mot deux fois plus important que 21.

## 2. Une vraie tokenisation en Python

Le programme suivant charge **uniquement le tokenizer**, pas le grand modèle complet. Il affiche les unités, leurs IDs, leur nombre et le décodage. Vous pouvez d'abord lire les sorties et le vocabulaire miniature sans rien installer.



```bash
python -m pip install transformers
```




```python
from transformers import AutoTokenizer

# Charger les règles de découpage et le vocabulaire du modèle GPT-2.
tok = AutoTokenizer.from_pretrained("openai-community/gpt2")
# Choisir une phrase de départ.
phrase = "Le train arrive en retard."
# Convertir la phrase en une liste d'identifiants entiers.
ids = tok.encode(phrase)
# Observer les unités du vocabulaire correspondant aux identifiants.
print("Tokens :", tok.convert_ids_to_tokens(ids))
print("IDs :", ids)
# Compter les tokens, puis reconstruire le texte à partir des identifiants.
print("Nombre :", len(ids))
print("Décodage :", tok.decode(ids))
```

<div class="j2-console">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Format attendu · téléchargement requis</span></div>
<pre><code>Tokens : [unités du vocabulaire GPT-2]
IDs : [identifiants calculés]
Nombre : [nombre de tokens calculé]
Décodage : Le train arrive en retard.</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `AutoTokenizer.from_pretrained(...)` | Charge les règles de segmentation et le vocabulaire. |
| `encode` | Transforme le texte en identifiants entiers. |
| `convert_ids_to_tokens` | Affiche les unités correspondant aux IDs. |
| `len(ids)` | Compte les tokens et non les mots. |
| `decode` | Reconstitue une chaîne de caractères. |

**Interprétation.** Les IDs exacts ne sont pas inventés : ils dépendent du tokenizer chargé.



Le tokenizer GPT-2 sert ici d'exemple reproductible ; un modèle différent peut utiliser d'autres identifiants. Le premier lancement télécharge les fichiers du tokenizer. Le décodage permet de retrouver le texte dans la plupart des usages usuels.

### Exemple local : vocabulaire miniature

Un vocabulaire pédagogique attribue un ID à chaque unité. Il ne reproduit pas GPT-2 ; il montre la correspondance texte ↔ IDs.

```python
# Définir un vocabulaire miniature : chaque token possède son propre identifiant.
vocab = {"Le": 10, "train": 24, "arrive": 31,
         "en": 7, "retard": 42, ".": 3}
# Utiliser des tokens déjà découpés pour isoler la conversion en nombres.
tokens = ["Le", "train", "arrive", "en", "retard", "."]
# Parcourir les tokens et récupérer leur identifiant dans le dictionnaire.
ids = [vocab[token] for token in tokens]
# Inverser le dictionnaire pour retrouver les unités à partir de leurs IDs.
inverse = {value: key for key, value in vocab.items()}
# Afficher les entrées, la représentation numérique et le décodage.
print("Tokens :", tokens)
print("IDs :", ids)
print("Nombre :", len(ids))
print("Unités décodées :", [inverse[i] for i in ids])
```

<div class="j2-console" data-example="tokens-mini">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Sortie attendue · à vérifier à la compilation</span></div>
<pre><code>Tokens : ['Le', 'train', 'arrive', 'en', 'retard', '.']
IDs : [10, 24, 31, 7, 42, 3]
Nombre : 6
Unités décodées : ['Le', 'train', 'arrive', 'en', 'retard', '.']</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `vocab` | Dictionnaire unité → identifiant. |
| `[vocab[token] ...]` | Convertit chaque token en ID. |
| `inverse` | Construit la table ID → unité. |
| `len(ids)` | Compte les unités. |

**Interprétation.** Les IDs ne codent pas directement le sens ou l'ordre alphabétique. Ce sont des indices dans un vocabulaire.



![Correspondance des tokens et identifiants](../../assets/diagrams/jour-02/tokens-ids.svg)

*Schéma de l'exemple local : les six identifiants correspondent au vocabulaire miniature.*


## 3. Fenêtre de contexte et coût

La fenêtre de contexte limite la quantité de tokens traitables selon le modèle. Messages système, historique, extraits RAG et sortie consomment des ressources. Les tarifs et limites dépendent du fournisseur. Une longue requête peut être tronquée ou rejetée ; réservez une marge pour la réponse.

### Ne pas confondre

| Tokenisation | Embedding |
|---|---|
| Découper et obtenir des identifiants | Représenter les unités ou textes par des vecteurs |
| Ex. ID 24 | Ex. [0.2, 0.8, ...] |
| Dépend du vocabulaire | Dépend des paramètres appris |

## 4. Exercice de lecture

Comparez le nombre de tokens pour « train », « ferroviaire » et « 🚆 ». Expliquez pourquoi compter les mots ne suffit pas pour estimer les tokens.


## Vérifier sa compréhension

??? question "Un texte de 100 mots correspond-il toujours à 100 tokens ?"
    Non : la segmentation dépend du vocabulaire et du texte.

[Continuer →](embeddings.md){ .md-button .md-button--primary }
