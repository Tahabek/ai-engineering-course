# Random Forest — plusieurs arbres, une prédiction

<!-- ae-photo:terrain -->

*Illustration du contexte : [Terrain de football](https://commons.wikimedia.org/wiki/File:School_football_pitch.jpg) — NikosLikomitros, CC0 (Wikimedia Commons). La photo ne représente pas les données simulées.*


Un arbre unique peut changer fortement quand quelques matchs changent dans le jeu d'entraînement. Une forêt aléatoire construit plusieurs arbres différents et agrège leurs prédictions.

![Bootstrap, diversité des arbres et agrégation](../../assets/diagrams/jour-01/ml/foret.svg)

*Bootstrap, diversité des arbres et agrégation — illustration pédagogique.*

## Bagging et diversité

Un bootstrap tire n observations avec remise dans n exemples ; certains sont répétés, d'autres absents. Chaque arbre reçoit un tirage différent. À chaque nœud, une sélection aléatoire de variables candidates rend les arbres plus diversifiés. Le modèle combine ainsi des erreurs moins corrélées.

En classification, scikit-learn moyenne les probabilités des classes, puis choisit la classe maximale. Exemple : trois arbres donnent 0,8, 0,6, 0,1 pour « maintenu » ; moyenne 0,5. Un résultat exactement à égalité nécessite une convention. Le vote majoritaire des classes est une intuition d'ensemble, mais peut différer de cette moyenne. En régression, on moyenne les valeurs prédites, par exemple (12+18+15)/3=15 minutes.

??? note "Pourquoi la variance baisse"
    Pour M prédictions de variance identique $\sigma^2$ et de corrélation commune $\rho$, la variance de leur moyenne vaut $\sigma^2[\rho+(1-\rho)/M]$. Lorsque les erreurs sont moins corrélées, la moyenne réduit davantage la variance. Ce modèle simplifié explique l'intérêt de la diversité, sans garantir une amélioration sur tout jeu.

```python
from sklearn.ensemble import RandomForestClassifier
X = [[8,0],[12,0],[16,2],[20,3],[24,4],[30,5],[34,1],[40,6]]
y = [1,1,1,0,1,0,0,0]
model = RandomForestClassifier(n_estimators=100, max_depth=3, random_state=42)
model.fit(X, y)
print(model.predict_proba([[15,1]]))
```

| | Arbre unique | Forêt |
|---|---|---|
| Explication | chemin lisible | agrégation plus complexe |
| Variance | souvent élevée | souvent réduite |
| Coût de calcul | faible | supérieur |
| Réglages | profondeur, feuilles | mêmes + nombre d'arbres, variables candidates |

Le score out-of-bag est une estimation interne possible avec bootstrap, mais ne remplace pas un test chronologique approprié aux séries de trajets.

[Ouvrir la simulation interactive](../../laboratoires/machine-learning.md#foret){ .md-button .md-button--primary }

**Application ferroviaire :** modéliser les interactions entre météo, gare, heure et historique. Comparer à l'arbre et à une baseline sur les mêmes périodes.
<form class="ae-quiz"><fieldset><legend>Pourquoi entraîner des arbres différents ?</legend>
<label><input type="radio" name="mlrf" value="0" data-explanation="Des arbres identiques apportent peu de diversité."> Pour répéter exactement la même erreur</label>
<label><input type="radio" name="mlrf" value="1" data-correct="true" data-explanation="L’agrégation peut stabiliser la prédiction."> Pour réduire la variance lorsque leurs erreurs diffèrent</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>


## Sous-apprentissage, bon ajustement et surapprentissage

Mêmes 80 points d’entraînement synthétiques (dont cinq labels bruités) et 240 points de validation indépendants. Les points sont les observations train ; le fond représente la classe prédite.

### 1. Sous-apprentissage

![Sous-apprentissage — random-forest](../../assets/diagrams/jour-01/ml/random-forest-sous.svg)

**Diagnostic :** Arbres tous trop simples : biais élevé, même si on en agrège beaucoup.

**Accuracy train / validation :** 87,5 % / 83,8 %.

**Correction à tester :** Augmenter la profondeur des arbres, réduire un `min_samples_leaf` trop élevé, revoir `max_features` si les arbres ne rencontrent pas assez de variables informatives. Augmenter `n_estimators` seulement si la moyenne est encore instable.

### 2. Bon ajustement — bon compromis

![Bon ajustement — bon compromis — random-forest](../../assets/diagrams/jour-01/ml/random-forest-bon.svg)

**Diagnostic :** Arbres divers et capacité réglée sur validation.

**Accuracy train / validation :** 90,0 % / 89,6 %.

**Décision / correction :** Dans l'exemple, profondeur 2 : 90,0 % / 89,6 %, contre 100,0 % / 88,3 % pour les arbres libres. Comparer les moyennes et écarts-types sur plusieurs plis, ainsi que le coût de calcul.

### 3. Surapprentissage

![Surapprentissage — random-forest](../../assets/diagrams/jour-01/ml/random-forest-sur.svg)

**Diagnostic :** Arbres très flexibles : bruit appris, malgré l'agrégation.

**Accuracy train / validation :** 100,0 % / 88,3 %.

**Correction à tester :** Limiter la profondeur, augmenter `min_samples_leaf`, ajuster `max_features` pour favoriser la diversité si nécessaire, supprimer les variables à fuite ou les identifiants. Collecter davantage de données fiables.

[Comparer les trois représentations côte à côte ↗](../../assets/diagrams/jour-01/ml/foret-trois-regimes.svg)

**Réglages candidats :** `max_depth` dans `[2, 5, 10, None]`, `min_samples_leaf` dans `[1, 5, 10]`, `max_features` dans `['sqrt', 0.5, 1.0]`, `n_estimators` dans `[100, 200]` ; commencer par un sous-ensemble des combinaisons.

**Comment vérifier que la correction fonctionne ?** Comparer scores validation et dispersion des plis ; inspecter les erreurs par groupe. L'OOB est un contrôle auxiliaire si bootstrap est activé, pas un remplacement du test intact.

!!! tip "Ne jamais régler sur le test"
    Comparer les candidats sur la même validation (ou par validation croisée) et ne faire varier qu'un levier à la fois pour comprendre son effet. Une fois la configuration choisie, évaluer sur le jeu de test intact lorsque la tâche le permet. Aucun réglage ne garantit une absence totale de surapprentissage ou de sous-apprentissage.

[Étude complète : scores, courbes, code Python et exercice](foret-diagnostic.md){ .md-button .md-button--primary }
