# Évaluation et généralisation

Un modèle qui prédit parfaitement les données déjà vues peut échouer sur de nouveaux exemples. La généralisation est la capacité à fonctionner sur des observations indépendantes représentatives de l'usage.

## Comprendre le problème : apprendre ou mémoriser ?

Imagine un étudiant qui révise un examen. S'il ne maîtrise que quelques règles trop simples, il échoue même aux exercices qu'il connaît. S'il mémorise toutes les réponses du sujet d'entraînement, il réussit ce sujet mais peut échouer devant un nouvel énoncé. Un bon modèle, comme un étudiant qui a compris la méthode, réussit aussi des exercices nouveaux.

La généralisation n'est donc pas la performance sur les données d'entraînement. C'est la capacité à obtenir une performance satisfaisante sur des données inédites, représentatives du contexte réel.

## Retrouver les diagnostics par algorithme

| Algorithme | Levier principal | Étude détaillée |
|---|---|---|
| Régression | degré, pénalité | [Courbes et remèdes](regression-diagnostic.md) |
| Logistique | features, C | [Frontières et remèdes](logistique-diagnostic.md) |
| KNN | k | [Voisinage et remèdes](knn-diagnostic.md) |
| Decision Tree | profondeur, feuilles | [Coupures et remèdes](arbre-diagnostic.md) |
| Random Forest | complexité des arbres | [Forêt et remèdes](foret-diagnostic.md) |
| K-Means | nombre de groupes | [Segmentation et remèdes](kmeans-diagnostic.md) |
| SVM RBF (facultatif) | C et gamma | [Frontières et remèdes](svm-pca.md#sous-apprentissage-bon-ajustement-et-surapprentissage-svm-rbf) |
| PCA (facultatif) | nombre de composantes | [Variance et reconstruction](svm-pca.md#pca-sous-representation-et-conservation-excessive-des-dimensions) |

## Tableau de décision : quel hyperparamètre changer ?

| Modèle | Sous-apprentissage : capacité à augmenter | Surapprentissage : capacité à réduire |
|---|---|---|
| Régression polynomiale | Degré ↑ ; pénalité excessive ↓ | Degré ↓ ; pénalité ↑ |
| Régression logistique | Features pertinentes ; C ↑ si régularisation excessive | Simplifier features ; C ↓ |
| KNN | k ↓ | k ↑ |
| Decision Tree | Profondeur ↑ | Profondeur ↓ ; taille des feuilles ↑ |
| Random Forest | Profondeur ↑ si arbres trop simples | Profondeur ↓ ; taille des feuilles ↑ |
| SVM RBF (facultatif) | C et/ou gamma ↑ si trop contraint | C et/ou gamma ↓ si trop flexible |
| K-Means | K ↑ si groupes fusionnés | K ↓ si groupes fragmentés |
| PCA (facultatif) | Plus de composantes si signal perdu | Moins de composantes si compression ou bruit en aval |

Ces réglages sont des hypothèses à tester, pas des prescriptions universelles. En supervisé, comparez les scores train/validation ; pour K-Means et PCA, utilisez leurs métriques spécifiques. Réservez le test final à une seule évaluation après sélection.

## Protocole anti-sous-apprentissage et anti-surapprentissage

1. **Avant de régler le modèle :** contrôler données, labels, variables disponibles au moment de la prédiction, fuites et distribution. Fixer la baseline, la métrique et le seuil acceptable selon le métier.
2. **Entraîner une configuration simple.** Mesurer train et validation avec la même métrique. En régression, une erreur plus faible est préférable ; en classification, un score plus élevé est généralement préférable.
3. **Sous-apprentissage probable :** scores faibles sur train et validation ; vérifier d'abord l'optimisation, le signal et les données, puis augmenter la capacité ou diminuer une régularisation excessive.
4. **Surapprentissage probable :** train performant, validation nettement moins bonne ; exclure une fuite ou un changement de distribution, puis simplifier ou régulariser et obtenir des données représentatives.
5. **Bon compromis :** score de validation acceptable et écart maîtrisé. Choisir la configuration la plus simple parmi celles dont les scores sont comparables sur plusieurs plis.
6. **Verrouiller les choix**, entraîner le pipeline retenu selon le protocole défini, puis mesurer sur test intact. Ne pas revenir au réglage à partir du test.

Les scores dépendent du bruit et de la tolérance métier : il n'existe pas de seuil universel d'écart train/validation. Une technique peut améliorer un diagnostic et en aggraver un autre. Pour K-Means, vérifier la qualité et la stabilité des groupes ; le SVM et la PCA sont des compléments facultatifs.

[Voir la recherche d'hyperparamètres en Python](optimisation.md#grid-search-sans-fuite).

## Courbes d'apprentissage : varier le nombre d'observations

Une courbe d'apprentissage répond à une autre question : davantage de données aideraient-elles le modèle ? On conserve un modèle et on augmente la taille d'entraînement. Ici les erreurs sont des moyennes obtenues sur cinq plis de validation croisée, avec un autre jeu fictif de 160 observations. Elles ne sont donc pas directement comparables aux valeurs du tableau précédent.

![Trois courbes d’apprentissage en fonction de la taille des données](../../assets/diagrams/jour-01/ml/courbes-apprentissage.svg)

- Si train et validation plafonnent à des erreurs élevées, davantage de données seules peut être insuffisant : revoir les variables et la capacité.
- Si l'erreur train est faible mais la validation élevée, davantage d'exemples représentatifs ou une régularisation peuvent aider.
- Si les deux erreurs sont acceptables et proches, vérifier les performances finales et les limites du modèle.

## Comment corriger ?

| Situation | Solutions à tester |
|---|---|
| Sous-apprentissage | Ajouter des variables pertinentes, augmenter la complexité, diminuer une régularisation excessive, vérifier l'optimisation. |
| Surapprentissage | Réduire la profondeur d'un arbre, augmenter k pour KNN, utiliser une régularisation, collecter davantage de données représentatives, éliminer les variables qui encouragent la mémorisation. |
| Bon compromis | Confirmer sur le jeu de test intact, mesurer la robustesse, surveiller les performances en production. |

<form class="ae-quiz"><fieldset><legend>Le modèle A obtient 98 % en train et 62 % en validation ; le modèle B obtient 91 % et 89 %. Que faire en premier ?</legend>
<label><input type="radio" name="generalisation-q1" value="0" data-explanation="Le score train seul ne suffit pas."> Choisir A car son score train est le plus élevé.</label>
<label><input type="radio" name="generalisation-q1" value="1" data-correct="true" data-explanation="B est mieux placé sur cette validation, sous réserve de données représentatives et de métrique adaptée. Vérifier ensuite sur le test intact."> Privilégier B à ce stade et examiner les causes de l'écart de A.</label>
<label><input type="radio" name="generalisation-q1" value="2" data-explanation="Réutiliser le test pour sélectionner un modèle biaise son évaluation finale."> Choisir le modèle en essayant plusieurs fois le test.</label></fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>

## Découpage et fuite d'information

![Rôles des jeux entraînement, validation et test](../../assets/diagrams/jour-01/ml/train-val-test.svg)


Entraînement : ajuster les paramètres. Validation : choisir modèle, seuil, hyperparamètres. Test : évaluer la configuration finale sur des données non utilisées pour ces choix. Pour les trains, respecter l'ordre chronologique et éventuellement regrouper les observations d'un même trajet pour éviter les fuites. L'ajustement du scaler et de l'imputation doit avoir lieu à l'intérieur de chaque pli.

![Validation croisée chronologique à fenêtres d’entraînement croissantes](../../assets/diagrams/jour-01/ml/cv-temporelle.svg)

*Validation croisée chronologique à fenêtres d’entraînement croissantes — illustration pédagogique.*

Pour des données indépendantes et identiquement distribuées, K-fold fait tourner le pli de validation ; stratification utile en classification déséquilibrée. Pour une série temporelle, `TimeSeriesSplit` évite d'apprendre sur le futur. Si plusieurs événements sont corrélés par trajet, envisager une séparation groupée adaptée au temps.

## Erreurs de classification

On prédit si un train sera en retard. Sur 100 observations fictives : 35 vrais positifs (VP), 50 vrais négatifs (VN), 10 faux positifs (FP), 5 faux négatifs (FN).

![Matrice de confusion : lignes réelles, colonnes prédites](../../assets/diagrams/jour-01/ml/confusion.svg)

*Matrice de confusion : lignes réelles, colonnes prédites — illustration pédagogique.*

$$Accuracy=\frac{VP+VN}{VP+VN+FP+FN}=0,85$$

$$Precision=\frac{VP}{VP+FP}=\frac{35}{45}\approx0,778$$

$$Recall=\frac{VP}{VP+FN}=\frac{35}{40}=0,875$$

$$F1=\frac{2PR}{P+R}=\frac{70}{85}\approx0,824$$

Accuracy : proportion correcte. Precision : parmi les alertes, lesquelles sont justes ? Recall : parmi les vrais retards, combien sont détectés ? F1 : compromis harmonique. Le choix dépend du coût métier des FP/FN. Avec 99 % de trains à l'heure, un modèle toujours négatif peut afficher 99 % d'accuracy tout en ne détectant aucun retard.

## ROC, AUC et Precision–Recall

$$TPR=\frac{VP}{VP+FN},\qquad FPR=\frac{FP}{FP+VN}$$

On change le seuil de classification et mesure TPR et FPR. ROC trace TPR selon FPR. AUC résume la capacité de classement (probabilité qu'un positif tiré au hasard soit mieux scoré qu'un négatif, avec demi-crédit pour égalité). 0,5 correspond à un classement aléatoire en moyenne, 1 parfait ; un score inférieur à 0,5 est possible. Avec des positifs rares, la courbe précision-rappel est souvent particulièrement informative. AUC ne fixe pas le seuil et ne garantit pas la calibration.

![ROC et courbe précision-rappel calculées sur dix scores fictifs](../../assets/diagrams/jour-01/ml/roc-pr.svg)

*ROC et courbe précision-rappel calculées sur dix scores fictifs — illustration pédagogique.*

[Ouvrir la simulation interactive](../../laboratoires/machine-learning.md#seuil){ .md-button .md-button--primary }

```python
from sklearn.metrics import confusion_matrix, precision_score, recall_score, f1_score
actual = [0]*60 + [1]*40
pred = [0]*50 + [1]*10 + [0]*5 + [1]*35
print(confusion_matrix(actual, pred))
print(precision_score(actual, pred), recall_score(actual, pred), f1_score(actual, pred))
```

## Biais et variance : à retenir

Le biais est lié à l'erreur systématique du modèle ; la variance traduit sa sensibilité à un changement de données d'entraînement. Le compromis entre les deux dépend du modèle et du jeu de données. Le bruit irréductible limite également la performance. En pratique, on choisit les hyperparamètres sur validation, puis on évalue une configuration figée sur un test indépendant.

Références : [Scikit-learn — sous-apprentissage et surapprentissage](https://scikit-learn.org/stable/auto_examples/model_selection/plot_underfitting_overfitting.html) ; [Courbes de validation et d'apprentissage](https://scikit-learn.org/stable/modules/learning_curve.html).

<form class="ae-quiz"><fieldset><legend>Pour détecter le maximum de vrais retards, quelle mesure regarder en priorité ?</legend>
<label><input type="radio" name="mleval" value="0" data-explanation="Elle mesure la fiabilité des alertes."> Precision</label>
<label><input type="radio" name="mleval" value="1" data-correct="true" data-explanation="Il mesure la part des retards réellement détectés."> Recall</label>
<label><input type="radio" name="mleval" value="2" data-explanation="C’est une mesure de régression."> R²</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>
