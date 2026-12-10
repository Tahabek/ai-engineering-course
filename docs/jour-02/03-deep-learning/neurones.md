# 03.1 · Pré-entraînement, adaptation et inférence

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 03 · B4C9</p>

<p class="de-title">03.1 · Pré-entraînement, adaptation et inférence</p>

<p class="de-lead">Distinguer ce que le modèle a appris de ce qu'il reçoit à l'exécution.</p>

</div>

## 1. Une analogie simple

Un développeur qui connaît déjà Python peut apprendre une nouvelle bibliothèque plus facilement qu'un débutant. Le pré-entraînement construit des représentations générales ; l'adaptation exploite ces acquis pour une tâche. L'analogie ne signifie pas que le modèle comprend comme un humain.

## 2. Pré-entraînement

### Trois mots à connaître

| Terme | En langage simple |
|---|---|
| Corpus | Ensemble de textes utilisé comme données |
| Paramètres ou poids | Nombres internes ajustés pendant l'apprentissage |
| Objectif d'apprentissage | Règle qui indique au modèle ce qu'il doit apprendre à prédire |

### Exemple intuitif

On montre au modèle des séquences telles que « Le train arrive en gare ». Pendant l'apprentissage auto-régressif, il doit notamment prédire des unités suivantes à partir de celles qui précèdent. Les erreurs servent à ajuster ses paramètres. À l'inférence, ses poids sont fixés : on lui fournit une nouvelle entrée.

Le modèle ajuste ses paramètres à partir d'un objectif d'apprentissage et d'un grand corpus. Un modèle de langage auto-régressif apprend notamment à prédire les tokens suivants. Les données, l'architecture et l'objectif influencent ses compétences et ses biais. Un modèle pré-entraîné ne garantit ni l'exactitude ni l'actualité.

## 3. Fine-tuning et transfert

Pour classer des tickets, on peut partir d'un modèle de langue puis adapter une tête de classification et éventuellement d'autres paramètres. Il faut un dataset adapté, une séparation rigoureuse et des métriques, exactement comme au Jour 1. Le fine-tuning n'est pas la meilleure solution pour mettre à jour des faits changeants : un RAG est souvent plus approprié.

## 4. Inférence et choix

Le choix dépend du résultat recherché, et non de la popularité du modèle. Un classifieur renvoie une classe prédéfinie ; un modèle génératif construit une sortie plus libre. Le RAG recherche des documents au moment de la question. Nous détaillerons ces notions au fil de la journée.

| Besoin | Premier essai | Pourquoi |
|---|---|---|
| Avis positifs/négatifs | Classifieur pré-entraîné | Sortie bornée, facile à tester |
| Réponse rédigée | LLM | Sortie en langage naturel |
| Documents actualisés | RAG | Sources externes réindexables |
| Classe métier très spécifique | Fine-tuning si justifié | Adapter à une tâche évaluée |

## 5. Exemple de contrat



```json
{"input":"Le trajet était confortable mais en retard.","task":"sentiment","output":{"label":"classe du modèle","score":0.0}}
```


Le score 0.0 ci-dessus est un exemple de format, pas une prédiction. Le score produit par un classifieur n'est pas nécessairement une probabilité calibrée. Vérifiez la langue, les classes, la licence, les limites et la qualité sur vos propres exemples.


## Vérifier sa compréhension

??? question "Pour répondre sur une procédure qui change souvent, faut-il réentraîner à chaque changement ?"
    Pas nécessairement : conserver les documents à jour dans une base de recherche est une alternative plus simple.

[Continuer →](hugging-face.md){ .md-button .md-button--primary }
