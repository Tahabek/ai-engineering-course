# 03 · Modèles pré-entraînés

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 03 · B4C9</p>

<p class="de-title">03 · Modèles pré-entraînés</p>

<p class="de-lead">Exploiter des poids déjà appris plutôt que recommencer l'entraînement.</p>

</div>

## 1. Pourquoi partir d'un modèle existant ?

### Rappel du Jour 1

Pour un problème de classification, nous avions besoin d'exemples, d'un algorithme et d'un entraînement. À la fin, le modèle savait produire une prédiction pour une nouvelle entrée. Ses paramètres numériques avaient été ajustés pendant l'apprentissage.

Aujourd'hui, nous pouvons aussi utiliser un modèle que quelqu'un d'autre a déjà entraîné. C'est l'idée d'un **modèle pré-entraîné** : les paramètres sont disponibles et peuvent être chargés par notre programme.

Au Jour 1, nous avons entraîné des modèles à partir d'un dataset ferroviaire. Si nous voulons analyser un avis en français, il serait coûteux de collecter puis d'annoter des millions de phrases. Un modèle pré-entraîné dispose déjà de représentations utiles. Nous devons néanmoins vérifier qu'il correspond au besoin.


![Pré-entraînement, adaptation et inférence](../../assets/diagrams/jour-02/modeles.svg)

*Pré-entraînement, adaptation et inférence — illustration originale, données d'exemple fictives.*

## 2. Trois façons de travailler

Lisez le schéma précédent de gauche à droite : un corpus sert à apprendre des paramètres ; une fois appris, ils permettent de traiter des entrées nouvelles. Le fine-tuning est une branche facultative, pas une étape obligatoire avant chaque utilisation.

**Exemple :** un avis « Mon trajet était agréable » entre dans un classifieur de sentiments. Le modèle renvoie une classe. Cette prédiction s'appelle une inférence. Il n'a pas besoin de revoir son corpus d'entraînement pour chaque avis.

| Approche | Poids du modèle | Exemple |
|---|---|---|
| Inférence | Inchangés | Classer un avis voyageur |
| Fine-tuning | Ajustés sur des exemples ciblés | Adapter un classifieur aux catégories du support |
| Entraînement initial | Appris depuis le début | Construire un modèle sur un grand corpus |

Le transfer learning consiste à réutiliser ce qui a été appris ailleurs. Le fine-tuning en est une modalité. L'inférence seule ne modifie pas les poids. Le RAG apporte un contexte externe sans modifier les poids.

## 3. Parcours
<div class="de-grid" markdown="1">

<div class="de-card" markdown="1">

### 03.1 · Apprendre ou réutiliser ?

Comparer les approches et décider selon le besoin.

[Explorer](neurones.md)

</div>

<div class="de-card" markdown="1">

### 03.2 · Hugging Face

Lire une Model Card et exécuter un pipeline.

[Explorer](hugging-face.md)

</div>

</div>


## Vérifier sa compréhension

??? question "Un modèle qui lit un PDF dans son prompt apprend-il de nouveaux poids ?"
    Non : il utilise un contexte pendant l'inférence. Les paramètres restent inchangés.

[Continuer →](neurones.md){ .md-button .md-button--primary }
