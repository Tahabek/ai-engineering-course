# Projet personnel — Concevoir une application intelligente

<div class="de-hero" markdown="1">

<p class="de-kicker">PROJET EN BINÔME · B4C9</p>

<p class="de-title">De l'idée métier à un produit logiciel intelligent</p>

<p class="de-lead">Chaque binôme choisit son sujet, qualifie ses données, construit une fonctionnalité IA, l'intègre dans une application web et présente ses résultats.</p>

<div class="de-hero-steps"><span><b>01</b> Cadrer</span><span><b>02</b> Construire</span><span><b>03</b> Intégrer</span><span><b>04</b> Défendre</span></div>

</div>

!!! info "Deux parcours distincts"
    Rail Intelligence est le support commun des travaux pratiques. Votre projet personnel n'est pas imposé : choisissez un problème réel ou simulé qui vous intéresse. Le projet se construit progressivement pendant le module et se termine par une soutenance.

## 1. Votre mission

Développer une application web fonctionnelle intégrant une fonctionnalité d'intelligence artificielle utile à un utilisateur identifié. Il ne s'agit pas de reproduire un notebook dans une page web : l'utilisateur doit pouvoir effectuer une action, recevoir un résultat du modèle et comprendre ses limites.

## 2. Socle attendu

| Composant | Attendu |
|---|---|
| Besoin métier | Utilisateur, problème, action facilitée |
| Données | Provenance, qualité, contrat, RGPD |
| Machine Learning | Modèle adapté, baseline et mesures de performance |
| Interface | Fonctionnalité IA démontrable et retour compréhensible |
| Backend | Intégration du modèle via un service ou une API |
| Qualité | Tests d'entrée, erreurs et limites |
| Responsabilité | Risques, biais, sécurité, contrôle humain |
| Valeur | Mesure ou estimation argumentée du bénéfice |
| Documentation | Architecture, installation, choix, reproductibilité |

Les LLM, le RAG et les agents IA sont des outils à intégrer lorsque leur usage répond à un besoin réel. Il n'est pas nécessaire de cumuler toutes les technologies pour démontrer la compétence.

## 3. Architecture de référence

```mermaid
graph TD
    U[Utilisateur] --> F[Interface web]
    F --> A[API / backend]
    A --> P[Préparation des entrées]
    P --> M[Modèle IA / ML]
    M --> R[Résultat et explication]
    R --> F
    A --> T[Tests et journalisation]
    D[Données qualifiées] --> M
```

Cette architecture est un exemple, pas un framework imposé. React, Vue, Streamlit ou un autre frontend peuvent convenir. FastAPI constitue un support pertinent pour le backend. Conservez une séparation claire entre l'apprentissage et l'inférence.

## 4. Idées de sujets

<div class="de-grid" markdown="1">

<div class="de-card" markdown="1">

### Sport

Estimer une performance ou classer des événements à partir de données sportives accessibles.

</div>

<div class="de-card" markdown="1">

### Cybersécurité

Détecter des anomalies sur des données de laboratoire et expliquer les alertes.

</div>

<div class="de-card" markdown="1">

### Immobilier

Estimer une valeur immobilière, visualiser l'incertitude et les facteurs importants.

</div>

<div class="de-card" markdown="1">

### Environnement

Prévoir un indicateur de consommation ou détecter des situations atypiques.

</div>

<div class="de-card" markdown="1">

### Éducation

Recommander des ressources pédagogiques à partir de données fictives non identifiantes.

</div>

<div class="de-card" markdown="1">

### Commerce

Prévoir une demande, classifier des produits ou analyser des avis anonymisés.

</div>

</div>

Les exemples sont des pistes : validez le besoin, l'accessibilité des données et la faisabilité avant de commencer.

## 5. Les quatre jalons

| Journée | Jalon du binôme |
|---|---|
| J1 | Cadrer le besoin, choisir les données, préparer le pipeline, expérimenter un premier modèle et définir les métriques |
| J2 | [Définir l'intégration logicielle](integration.md) ; ajouter une brique générative ou un RAG si le besoin le justifie |
| J3 | [Construire l'application](developpement.md) : interface, API, modèle, tests et suivi |
| J4 | Vérifier les risques et les limites, expliquer la valeur métier, finaliser la documentation et présenter le produit |

[Commencer : fiche de cadrage](cadrage.md){ .md-button .md-button--primary }

[Consulter les livrables](livrables.md){ .md-button }
