# Partie 0 — Anatomie de l’intelligence artificielle

<div class="course-hero ae-day ae-day-1">
<p class="course-kicker">JOUR 01 · PARTIE 00 · B4C9</p>
<p class="course-heading">Comment une machine apprend-elle ?</p>
<p>Du problème réel aux données, puis des données au modèle.</p>
</div>

!!! info "Objectifs pédagogiques"
    À la fin de cette introduction, vous saurez distinguer une règle programmée d’un modèle appris, situer le Machine Learning dans l’IA, identifier les deux piliers de l’apprentissage, différencier entraînement et inférence, et décrire le pipeline ML.

Aucun prérequis en Machine Learning n’est nécessaire. Nous introduirons les notions à partir d’un exemple concret, puis nous les approfondirons progressivement.

## 1. Peut-on anticiper un retard de train ?

![Illustration d’une gare avec un tableau de départs et des voyageurs](../../assets/images/jour-01/anatomie/gare-illustration.jpg){ width="775" }

*Illustration générée par IA, non documentaire : elle ne représente pas les données ni la gare réelle de notre scénario.*

Imaginez que vous souhaitez prendre un train de Rennes à Paris. Il est 8 h. Votre départ est prévu à 8 h 30 et votre arrivée à 10 h. Vous souhaitez savoir dès maintenant si vous risquez de manquer une correspondance.

![Chronologie de la prédiction, du départ et de l’arrivée prévue](../../assets/diagrams/jour-01/anatomie/chronologie.svg)

**Deux questions, deux types de résultats :**

| Question du voyageur | Sortie attendue | Problème ML |
|---|---|---|
| Le train aura-t-il plus de 10 minutes de retard ? | Oui / Non | Classification |
| Combien de minutes de retard aura-t-il ? | Une valeur, par exemple 15 min | Régression |

Ces deux problèmes utilisent des informations sur les trains, mais ne demandent pas le même type de prédiction. Le seuil de 10 minutes est un choix pédagogique, pas une définition officielle du retard.

!!! question "À vous de jouer"
    Quelles informations pourriez-vous utiliser à 8 h ? Réfléchissez avant de regarder la réponse.

??? success "Proposition de réponse"
    Horaire prévu, gare, nombre d’arrêts, incidents déjà signalés, météo connue à 8 h, retards historiques. L’arrivée réelle du train n’est pas encore connue : elle ne peut pas servir d’entrée à cet instant.

## 2. Programmer des règles ou apprendre ?

Un programme classique suit des instructions explicites. Par exemple, un développeur écrit : « si un incident est signalé, afficher une alerte ». Il définit lui-même la règle.

Dans l’apprentissage supervisé, on fournit à un algorithme des observations historiques et les résultats associés. Il construit un modèle qui exploite les régularités de ces observations.

![Deux voies : règle explicite et apprentissage supervisé](../../assets/diagrams/jour-01/anatomie/regles-apprentissage.svg)

Considérons trois trains fictifs :

| Train | Incident signalé | Retard réel |
|---|---|---:|
| A | Oui | 25 min |
| B | Non | 2 min |
| C | Oui | 18 min |

Un modèle volontairement très simple peut apprendre à estimer le retard moyen de chaque groupe : pour un train avec incident, la moyenne des deux retards observés vaut :

$$
\frac{25+18}{2}=21{,}5\text{ min}
$$

Pour le groupe sans incident, le modèle prédit 2 min. Il réutilise ensuite ces estimations sur un nouveau train. Ce n’est pas une estimation fiable à partir de seulement trois exemples ; c’est une illustration du principe d’apprentissage.

```python
# Règle explicitement programmée
incident = True
alerte = incident

# Estimation construite à partir de retards historiques
retards_avec_incident = [25, 18]
retard_estime = sum(retards_avec_incident) / len(retards_avec_incident)
print(retard_estime)  # 21.5
```

!!! tip "L’idée essentielle"
    L’algorithme d’apprentissage est programmé par des humains. Ce qui change, c’est que certains paramètres ou règles du modèle sont déterminés à partir des données, plutôt qu’écrits manuellement. Un logiciel peut combiner les deux approches.

## 3. Se repérer dans le paysage de l’IA

L’intelligence artificielle (IA) désigne un ensemble de méthodes permettant à des systèmes de réaliser des tâches telles que la perception, la prédiction, le raisonnement ou la génération de contenu.

![Cartographie : IA, Machine Learning, Deep Learning ; génération et architectures agentiques](../../assets/diagrams/jour-01/anatomie/cartographie-ia.svg)

| Notion | En termes simples | Exemple |
|---|---|---|
| IA | Ensemble de méthodes pour accomplir des tâches dites intelligentes. | Recherche d’itinéraire, raisonnement symbolique. |
| Machine Learning (ML) | Construire un modèle à partir d’observations. | Estimer un retard. |
| Deep Learning (DL) | Famille du ML utilisant des réseaux de neurones profonds. | Reconnaître des objets sur une image. |
| IA générative | Capacité à produire de nouveaux contenus. | Générer une réponse textuelle. |
| IA agentique | Architecture organisant des décisions et des actions avec des outils et des contrôles. | Consulter des horaires et proposer une alternative. |

Le ML appartient à l’IA, et le Deep Learning appartient au ML. L’IA générative et l’IA agentique ne sont pas simplement deux niveaux supplémentaires de cette hiérarchie : l’une désigne une capacité, l’autre une approche de construction des systèmes. Elles peuvent s’appuyer sur des modèles de Deep Learning.

!!! note "Notre parcours"
    Jour 1 : données et ML classique. Jour 2 : Deep Learning, génération et RAG. Jour 3 : agents et MLOps. Jour 4 : explicabilité, sécurité et responsabilité. Nous détaillerons les familles du ML plus tard dans la journée.

## 4. Les deux piliers de l’apprentissage

![Les données et le modèle : deux piliers complémentaires](../../assets/diagrams/jour-01/anatomie/deux-piliers-complets.svg)

### Pilier 1 — Les données (Data)

Les données représentent ce que le système observe. Pour notre train, chaque observation peut décrire un trajet passé : gare, météo, nombre d’arrêts, historique de retard et résultat réellement constaté. La quantité seule ne suffit pas. Les observations doivent être pertinentes, de qualité et représentatives des situations que nous voulons traiter.

Exemple : si l’on entraîne un modèle uniquement sur des trains circulant en été, on ne peut pas supposer qu’il sera aussi performant pendant une période de neige.

### Pilier 2 — Le modèle (Model)

Le modèle est une représentation mathématique ou statistique qui transforme une entrée en sortie. Il peut prendre la forme d’une droite, d’un arbre de décision, d’un réseau de neurones, ou d’une autre structure adaptée au problème. L’apprentissage ajuste cette structure ou ses paramètres pour exploiter les régularités des données.

!!! warning "Erreur fréquente"
    Un modèle sophistiqué ne garantit pas une bonne prédiction. Des données erronées, biaisées ou indisponibles au moment de la prédiction peuvent rendre une solution inutilisable.

## 5. Entraînement et inférence

![Deux phases : apprentissage sur des données historiques, puis application du même modèle à une nouvelle observation](../../assets/diagrams/jour-01/anatomie/entrainement-inference.svg)

**Entraînement (training).** On dispose d’exemples historiques. Dans le cas supervisé, chaque exemple associe des entrées à une cible connue. Un algorithme apprend un modèle. Dans la suite du cours, nous verrons comment certaines méthodes minimisent une fonction de coût et comment d’autres choisissent des règles ou des partitions.

**Inférence (inference).** Le modèle déjà entraîné reçoit une nouvelle observation. Dans notre scénario, on lui fournit les informations connues à 8 h. Il produit une estimation sans connaître encore le véritable retard. L’inférence ordinaire ne réentraîne pas le modèle.

### Une notation que nous utiliserons toute la journée

$$
\hat{y}=f_{\theta}(x)
$$

| Symbole | Signification | Notre cas |
|---|---|---|
| $x$ | Une observation, éventuellement plusieurs variables | Météo, historique, incidents… |
| $f_{\theta}$ | Le modèle avec son état appris | Une relation apprise |
| $\theta$ | Paramètres du modèle, au sens large | Coefficients ou structure apprise |
| $\hat{y}$ | Prédiction (le chapeau indique une estimation) | 15 min estimées |
| $y$ | Valeur réellement observée | 18 min, connues après arrivée |

Si la valeur réelle est 18 min et la prédiction vaut 15 min, le résidu (convention $y-\hat y$) vaut 3 min. Le modèle a sous-estimé le retard. Nous apprendrons à mesurer ces écarts sur plusieurs observations lors de la partie Machine Learning.

<form class="ae-quiz">
<fieldset><legend>Mini-quiz — À 8 h, peut-on utiliser le retard final de ce train comme entrée ?</legend>
<label><input type="radio" name="q-fuite" value="oui" data-explanation="Le retard final n’est pas encore disponible au moment de la prédiction."> Oui, c’est une variable très informative.</label>
<label><input type="radio" name="q-fuite" value="non" data-correct="true" data-explanation="Le retard final est une cible historique utilisable pour apprendre, mais pas une entrée disponible à 8 h."> Non, c’est une information future.</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p>
</form>

## 6. Le pipeline du Machine Learning

![Neuf étapes : définir, collecter, explorer, préparer, choisir, entraîner, évaluer, intégrer, surveiller](../../assets/diagrams/jour-01/anatomie/pipeline-ml.svg)

Un modèle ne constitue qu’une partie de la solution. Pour construire une application fiable, nous devons suivre une démarche complète et itérative.

| Étape | Question à se poser | Résultat attendu |
|---|---|---|
| 1. Définir | Quel problème et à quel instant ? | Cible, cas d’usage, critère de réussite |
| 2. Collecter | Quelles sources fiables et autorisées ? | Données identifiées |
| 3. Explorer | Quelles erreurs et distributions ? | Diagnostic de qualité |
| 4. Préparer | Comment transformer sans fuite ? | Jeux séparés et transformations reproductibles |
| 5. Choisir | Quel type de modèle correspond au problème ? | Modèles candidats |
| 6. Entraîner | Comment apprendre à partir du passé ? | Modèle appris |
| 7. Évaluer | Généralise-t-il à des données inédites ? | Métriques, limites, comparaison |
| 8. Intégrer | Comment rendre la prédiction utilisable ? | Application ou API |
| 9. Surveiller | Les performances se dégradent-elles ? | Contrôles et améliorations |

Dans le Jour 1, nous nous concentrons sur les étapes 1 à 7. Les étapes 8 et 9 seront approfondies avec l’intégration et le MLOps. Si les performances sont insuffisantes, nous pouvons revenir aux données, au choix du modèle ou à la définition du problème.

!!! info "Lien avec B4C9"
    Nous travaillons la démarche de collecte et de qualification des données, le choix, l’entraînement et l’évaluation du modèle en vue d’une intégration exploitable. Le respect du RGPD est une contrainte à prendre en compte dès la préparation des données.

## Vérifier sa compréhension

Les questions suivantes sont formatives, sans note. Elles peuvent aussi servir à réviser après le cours.

<form class="ae-quiz"><fieldset><legend>1. Prédire un nombre de minutes est principalement un problème de…</legend>
<label><input type="radio" name="q-reg" value="class" data-explanation="Une classification produit une catégorie, par exemple oui/non."> Classification</label>
<label><input type="radio" name="q-reg" value="reg" data-correct="true" data-explanation="La cible est une quantité numérique."> Régression</label>
<label><input type="radio" name="q-reg" value="clus" data-explanation="Le clustering regroupe les observations sans cible supervisée."> Clustering</label></fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>

<form class="ae-quiz"><fieldset><legend>2. Quel est le rôle de l’inférence ?</legend>
<label><input type="radio" name="q-inf" value="learn" data-explanation="L’ajustement des paramètres a lieu pendant l’entraînement."> Apprendre les paramètres sur l’historique.</label>
<label><input type="radio" name="q-inf" value="predict" data-correct="true" data-explanation="Le modèle déjà appris est appliqué à une nouvelle observation."> Produire une prédiction avec le modèle entraîné.</label></fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>

<form class="ae-quiz"><fieldset><legend>3. Un modèle est excellent sur ses données d’entraînement. Est-ce suffisant ?</legend>
<label><input type="radio" name="q-gen" value="oui" data-explanation="Il pourrait simplement mémoriser les exemples d’entraînement."> Oui, sa performance est garantie.</label>
<label><input type="radio" name="q-gen" value="non" data-correct="true" data-explanation="On doit mesurer ses performances sur des observations inédites, avec un protocole adapté."> Non, il faut vérifier sa généralisation.</label></fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>

!!! success "À retenir"
    Un système d’apprentissage repose sur deux piliers : les données et le modèle. L’entraînement construit le modèle ; l’inférence l’utilise. La performance doit être évaluée avant l’intégration dans une application.

Nous avons maintenant la carte du parcours. Avant de choisir un algorithme, nous allons nous concentrer sur le premier pilier : les données.

[Continuer → Partie 1 — Ingénierie des données](../01-data-engineering/index.md){ .md-button .md-button--primary }

??? note "Références pour approfondir"
    - Support de cours d’introduction, AI Engineering, Jour 1, partie 0 (adaptation web).
    - [Google — Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course).
    - [Scikit-learn — Getting started](https://scikit-learn.org/stable/getting_started.html).
    - Tous les exemples numériques de cette partie sont simulés. Les schémas sont originaux et conçus pour ce cours.
