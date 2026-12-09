# Les familles du Machine Learning

Avant de choisir un algorithme, demandons-nous si nous disposons d'une cible et ce que nous voulons obtenir.

![Cartographie des familles et des tâches](../../assets/diagrams/jour-01/ml/familles.svg)

*Cartographie des familles et des tâches — illustration pédagogique.*

![Trois tâches : régression, classification et clustering](../../assets/diagrams/jour-01/ml/trois-taches.svg)

| Famille | Entrée | Sortie | Exemple |
|---|---|---|---|
| Supervisé — régression | X, y numérique | Valeur numérique | Prix d'une maison |
| Supervisé — classification | X, y catégoriel | Classe ou scores | Réussite / échec |
| Non supervisé — clustering | X | Groupes | Profils de clients |
| Non supervisé — réduction | X | Représentation réduite | Visualiser des variables |
| Renforcement | États, actions, récompenses | Politique d'action | Robot |

La régression logistique est une méthode de **classification** malgré son nom. KNN, les arbres et les forêts existent en régression et classification. K-Means est un algorithme de clustering, pas un classifieur supervisé. Semi-supervisé et auto-supervisé seront présentés dans [Autres apprentissages](autres-familles.md).
<form class="ae-quiz"><fieldset><legend>Regrouper des clients sans catégories connues correspond à…</legend>
<label><input type="radio" name="mlfam" value="0" data-explanation="Il manque les étiquettes."> Classification</label>
<label><input type="radio" name="mlfam" value="1" data-correct="true" data-explanation="On cherche des groupes sans cible."> Clustering</label>
<label><input type="radio" name="mlfam" value="2" data-explanation="On ne prédit pas une valeur numérique cible."> Régression</label>
</fieldset><button type="submit">Vérifier</button><button type="reset">Réessayer</button><p class="ae-feedback" role="status" aria-live="polite"></p></form>
