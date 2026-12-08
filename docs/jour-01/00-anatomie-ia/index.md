# Anatomie de l'intelligence artificielle

!!! note "Ébauche conservée — non validée"
    Cette page provient du Starter. La rédaction définitive du Jour 1 commencera après validation du socle.

## Objectif

Distinguer une règle programmée d'un modèle appris, puis situer les données et le modèle dans le pipeline d'apprentissage.

## Notre problème : anticiper un retard

À 8 h, avant le départ d'un train, nous voudrions estimer son retard à l'arrivée. Les informations disponibles sont l'horaire, la météo, la gare et les retards historiques. Le retard réellement observé ne sera connu qu'après l'arrivée.

![Deux piliers : données et modèle](../../assets/diagrams/deux-piliers.svg)

## Deux façons de construire un programme

| Programmation classique | Apprentissage supervisé |
|---|---|
| Le développeur définit des règles explicites. | Un algorithme ajuste un modèle à partir d'exemples. |
| Les règles et les entrées produisent un résultat. | Les entrées et les cibles historiques permettent d'apprendre une relation. |

Un modèle appris représente une relation statistique, non une certitude. Il peut se tromper sur des cas qu'il n'a jamais rencontrés.

## Entraînement puis inférence

```mermaid
graph LR
    A[Données historiques X et y] --> B[Algorithme d’apprentissage]
    B --> C[Modèle entraîné]
    D[Nouvelle observation x] --> C
    C --> E[Prédiction]
```

On représente une prédiction par :

$$
\hat y=f_\theta(x)
$$

- $x$ : les informations disponibles au moment de la prédiction.
- $\theta$ : les paramètres appris.
- $\hat y$ : la sortie estimée, par exemple 12 minutes de retard.

!!! question "Vérifions la compréhension"
    Peut-on utiliser le retard final de ce train comme variable d'entrée à 8 h ?

??? success "Correction"
    Non. Il n'est pas encore connu. L'utiliser comme entrée provoquerait une fuite de données. Il peut en revanche servir de cible historique pour entraîner et évaluer le modèle.

## Le pipeline

Définir le problème → collecter → explorer → préparer → choisir → entraîner → évaluer → intégrer → surveiller.

Nous allons commencer par [l'ingénierie des données](../01-data-engineering/index.md).
