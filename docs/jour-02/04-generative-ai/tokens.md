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

## 2. Une vraie tokenisation en Python



```bash
python -m pip install transformers
```




```python
from transformers import AutoTokenizer

tok = AutoTokenizer.from_pretrained("openai-community/gpt2")
phrase = "Le train arrive en retard."
ids = tok.encode(phrase)
print("Tokens :", tok.convert_ids_to_tokens(ids))
print("IDs :", ids)
print("Nombre :", len(ids))
print("Décodage :", tok.decode(ids))
```


Le tokenizer GPT-2 sert ici d'exemple reproductible ; un modèle différent peut utiliser d'autres identifiants. Le premier lancement télécharge les fichiers du tokenizer. Le décodage permet de retrouver le texte dans la plupart des usages usuels.

## 3. Fenêtre de contexte et coût

La fenêtre de contexte limite la quantité de tokens traitables selon le modèle. Messages système, historique, extraits RAG et sortie consomment des ressources. Les tarifs et limites dépendent du fournisseur. Une longue requête peut être tronquée ou rejetée ; réservez une marge pour la réponse.

## 4. Exercice de lecture

Comparez le nombre de tokens pour « train », « ferroviaire » et « 🚆 ». Expliquez pourquoi compter les mots ne suffit pas pour estimer les tokens.


## Vérifier sa compréhension

??? question "Un texte de 100 mots correspond-il toujours à 100 tokens ?"
    Non : la segmentation dépend du vocabulaire et du texte.

[Continuer →](embeddings.md){ .md-button .md-button--primary }
