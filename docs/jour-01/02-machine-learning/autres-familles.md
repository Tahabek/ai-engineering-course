# Ouverture : autres formes d'apprentissage

Ces méthodes sont présentées pour situer les concepts ; elles ne sont pas approfondies dans cette partie.

## Réduction de dimension — facultatif

PCA cherche des directions orthogonales de variance maximale après centrage. On projette les données de plusieurs variables vers moins de dimensions. On perd éventuellement de l'information ; PCA ne crée pas des étiquettes.

## Semi-supervisé

Un petit nombre d'observations possède des labels, beaucoup n'en ont pas. On exploite les deux, par exemple par pseudo-étiquetage contrôlé. De mauvais pseudo-labels peuvent propager des erreurs.

## Auto-supervisé

Le signal cible est construit à partir des données elles-mêmes : prédire un token masqué ou le prochain token. On peut ensuite adapter les représentations à une tâche supervisée. Ce paradigme est important pour les modèles modernes de langage.

## Renforcement

```mermaid
flowchart LR
    A[Agent] -->|Action| E[Environnement]
    E -->|Etat suivant et recompense| A
```

Un agent choisit une action dans un environnement. Celui-ci retourne un état et une récompense. L'objectif est de maximiser le retour cumulé attendu, et non de simplement prédire une classe déjà connue. Les agents LLM étudiés au Jour 3 n'utilisent pas nécessairement l'apprentissage par renforcement pendant leur exécution.

[SVM, PCA et autres méthodes](svm-pca.md) complète ces notions. Naive Bayes, boosting et réseaux profonds restent des pistes d'approfondissement, et non des prérequis.
