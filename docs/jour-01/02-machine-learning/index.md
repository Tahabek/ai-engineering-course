# 02 · Machine Learning — des données au modèle

!!! abstract "Objectifs pédagogiques · B4C9"
    Comprendre comment un modèle apprend, choisir une méthode adaptée, mesurer ses erreurs, sélectionner un modèle et l'intégrer à une application.

Dans la partie précédente, nous avons préparé les données. Nous allons maintenant découvrir le deuxième pilier : le **modèle**. Chaque algorithme répond à un type de problème ; nous utiliserons des exemples de la vie quotidienne avant de revenir au ferroviaire. Toutes les observations de démonstration sont fictives, sauf indication contraire.

![Les deux piliers : les données préparées, le modèle à construire](../../assets/diagrams/jour-01/ml/pilier-modele.svg)

![Du jeu de données à la prédiction](../../assets/diagrams/jour-01/ml/apprentissage.svg)

*Du jeu de données à la prédiction — illustration pédagogique.*

## Parcours — apprentissage supervisé

<div class="grid cards ae-ml-cards" markdown>

-   **01 · Régression linéaire — Immobilier**

    ---

    [Comprendre la droite](regression-lineaire.md) · [Mesurer l’erreur](fonctions-de-cout.md) · [Minimiser le coût](gradient.md) · [Diagnostic et remèdes](regression-diagnostic.md)

-   **02 · Régression logistique — Examen**

    ---

    [Probabilités et classification](regression-logistique.md) · [Diagnostic et remèdes](logistique-diagnostic.md)

-   **03 · KNN — Fruits**

    ---

    [Distances et voisinage](knn.md) · [Diagnostic et remèdes](knn-diagnostic.md)

-   **04 · Decision Tree — Football**

    ---

    [Coupures et impuretés](decision-tree.md) · [Diagnostic et remèdes](arbre-diagnostic.md)

-   **05 · Random Forest — Football**

    ---

    [Bagging et agrégation](random-forest.md) · [Diagnostic et remèdes](foret-diagnostic.md)

</div>

### Complément supervisé

[SVM et méthodes complémentaires](svm-pca.md) : frontière à marge maximale, noyaux et choix des paramètres.

## Parcours — apprentissage non supervisé

**06 · K-Means — Clients** : [Centroïdes et inertie](kmeans.md) · [Choix de K et diagnostic](kmeans-diagnostic.md).

**Approfondissement facultatif :** [PCA — projection et variance expliquée](svm-pca.md#pca-approfondissement-facultatif). Non exigée aux contrôles ni au projet.

## Diagnostiquer chaque modèle

Les trois régimes sont illustrés directement à la fin de chaque chapitre : sous-apprentissage, bon compromis et surapprentissage. Chaque modèle précise les réglages à augmenter ou diminuer, leur raison et la méthode de validation. Pour K-Means et PCA, les critères sont adaptés à l'apprentissage non supervisé.

[Comparer les diagnostics et les hyperparamètres](evaluation.md#tableau-de-decision-quel-hyperparametre-changer){ .md-button .md-button--primary }

## Se repérer et consolider

[Manipuler le seuil d'une classification](../../laboratoires/seuil.md) : précision, rappel et coût des erreurs.

- Avant les algorithmes : [Fondements](fondements.md) et [familles du ML](familles.md).
- En complément : [Autres apprentissages](autres-familles.md).
- Après les algorithmes : [Évaluation et généralisation](evaluation.md) et [optimisation et intégration](optimisation.md).

!!! tip "Méthode"
    Observe, formule une hypothèse, calcule, manipule, puis code. Les compléments mathématiques sont intégrés dans les encadrés dépliables. Le TP2 permet d’appliquer ces notions sur les données préparées au TP1.

[Commencer le TP2 — Rail Intelligence](../tp2/index.md){ .md-button .md-button--primary }
