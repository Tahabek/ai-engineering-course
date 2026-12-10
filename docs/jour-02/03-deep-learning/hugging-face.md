# 03.2 · Hugging Face : du Hub au code

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 03 · B4C9</p>

<p class="de-title">03.2 · Hugging Face : du Hub au code</p>

<p class="de-lead">Choisir un modèle, comprendre son contrat et exécuter une première inférence.</p>

</div>

## 1. Découvrir le Hub

[Hugging Face Hub](https://huggingface.co/models) catalogue des modèles, datasets et espaces de démonstration. La Model Card décrit le modèle, sa tâche, ses usages, ses limites et sa licence. Vérifiez aussi l'identité de l'auteur, les fichiers, la révision, le coût mémoire et les langues.

### Comprendre ce que l'on télécharge

Un dépôt de modèle peut contenir les poids, la configuration, les fichiers de tokenisation et une documentation. Le tokenizer transforme les textes en nombres que le modèle accepte ; nous verrons précisément cette opération au chapitre suivant. Le logiciel Transformers réunit ces éléments pour faciliter leur utilisation.

Avant d'exécuter un modèle, posez-vous trois questions : quelle tâche effectue-t-il ? Sur quelle langue et quel domaine a-t-il été entraîné ? Sa licence et ses besoins matériels sont-ils compatibles avec mon application ?

## 2. Un modèle concret

Nous utilisons pour la démonstration [nlptown/bert-base-multilingual-uncased-sentiment](https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment). Il a été adapté à des avis produits en plusieurs langues, dont le français, avec des classes de 1 à 5 étoiles. Les avis ferroviaires constituent un autre domaine : c'est un exemple d'inférence, pas une validation métier.

## 3. Pipeline Transformers

### Ce que fait le programme

1. Il charge le modèle et son tokenizer depuis le dépôt.
2. Il transforme chaque avis en nombres et réalise l'inférence.
3. Il convertit les scores en classes d'étoiles.
4. Il affiche une ligne par avis, avec la classe et le score.

On ne prépare pas de dataset d'entraînement ici : il s'agit d'une utilisation d'un modèle existant. Le premier lancement nécessite Internet pour récupérer ses fichiers. Le score affiché doit être interprété avec prudence.



```bash
python -m pip install transformers torch
```




```python
from transformers import pipeline

# Charger une seule fois le modèle et son tokenizer pour classer les textes.
analyse = pipeline(
    "text-classification",
    model="nlptown/bert-base-multilingual-uncased-sentiment",
    device=-1  # CPU
)
# Préparer deux exemples de textes à analyser (pas de données d'entraînement).
avis = ["Trajet confortable, personnel aimable.",
        "Train supprimé et aucune information."]
# Lancer l'inférence sur les avis, puis associer chaque texte à son résultat.
for texte, sortie in zip(avis, analyse(avis, truncation=True)):
    # Afficher la classe proposée et son score arrondi à trois décimales.
    print(texte, sortie["label"], round(sortie["score"], 3))
```

<div class="j2-console">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Exemple illustratif · non exécuté</span></div>
<pre><code>Trajet confortable, personnel aimable. 5 stars [score calculé]
Train supprimé et aucune information. 1 star [score calculé]</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `pipeline(...)` | Charge tokenizer et modèle adaptés à la classification. |
| `model=` | Identifiant du dépôt Hugging Face : consulter la Model Card. |
| `device=-1` | Force le CPU. |
| `truncation=True` | Limite les textes à une taille compatible. |
| `zip(...)` | Associe chaque avis à sa sortie. |
| `label / score` | Classe proposée et score, pas nécessairement une probabilité calibrée. |

**Interprétation.** Les classes sont des exemples possibles et non des prédictions mesurées. Les scores seront calculés lors de l'inférence réelle. Ce modèle est adapté à des avis produits, pas spécifiquement au ferroviaire.



Au premier lancement, les poids sont téléchargés. Le pipeline tokenize le texte, lance le modèle puis convertit les scores en labels. Les résultats exacts dépendent de la version et du modèle ; exécutez le code pour les observer.

## 4. Tester avant d'intégrer

| Entrée de test | Ce qu'on vérifie |
|---|---|
| « Excellent voyage » | Exemple clairement positif |
| « Très mauvais service » | Exemple clairement négatif |
| « Super, encore deux heures de retard… » | Ironie |
| « Bien mais très cher » | Avis mixte |
| Texte vide | Rejet par l'application |

!!! warning "Précautions"
    Ne chargez pas de code distant non vérifié. Respectez la licence, les droits sur les données et le matériel disponible. Pour une intégration stable, épinglez une révision du modèle après validation. Les données d'un utilisateur ne doivent pas être envoyées à un service externe sans cadre approprié.


## Vérifier sa compréhension

??? question "Le pipeline Hugging Face réentraîne-t-il le modèle à chaque phrase ?"
    Non : il réalise une inférence à partir des poids chargés.

[Continuer →](../04-generative-ai/index.md){ .md-button .md-button--primary }
