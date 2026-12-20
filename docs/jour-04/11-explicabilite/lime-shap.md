# Biais, LIME et SHAP

## 1. Diagnostiquer les écarts

Une accuracy globale peut masquer des erreurs sur une population peu représentée. Exemple fictif : un service de prévision de retards dispose de 900 trajets urbains avec 90 % de prédictions correctes et 100 trajets ruraux avec 60 %. L'accuracy globale atteint 87 %, mais la qualité de service diffère.

| Groupe | Cas | Corrects | Accuracy |
|---|---:|---:|---:|
| Urbain | 900 | 810 | 90 % |
| Rural | 100 | 60 | 60 % |
| Ensemble | 1000 | 870 | 87 % |

Il faut examiner les effectifs, les métriques appropriées au besoin et le contexte avant d'interpréter un écart. Un écart ne prouve pas automatiquement une discrimination ; agrégation, incertitude et différence de distribution peuvent aussi intervenir.

## 2. Interprétation globale et locale

```mermaid
flowchart TD
 A[Modèle] --> B[Global : comportement général]
 A --> C[Local : une prédiction]
 B --> D[Permutation importance sur validation]
 C --> E[LIME : approximation locale]
 C --> F[SHAP : attribution de contributions]
 E --> G[Contrôler la stabilité et les limites]
 F --> G
```

- **LIME** perturbe les entrées autour d'un exemple, interroge le modèle et ajuste un modèle simple, pondéré par proximité. Son explication approxime le comportement local et dépend de la génération des perturbations.
- **SHAP** attribue des contributions aux variables à partir de valeurs de Shapley. Dans l'échelle de sortie choisie, la valeur de base plus les contributions reconstitue la prédiction pour les explainers additifs appropriés. Les variables corrélées et le choix du jeu de référence influencent l'interprétation.

## 3. Exemple numérique

Pour une prédiction fictive de retard : base 8 minutes ; météo +4 ; trafic +6 ; créneau −2. Résultat : **16 minutes**. Ces contributions illustrent le principe additif, elles ne sont pas des valeurs SHAP calculées sur un modèle réel.

| Terme | Contribution |
|---|---:|
| Base | 8 |
| Météo | +4 |
| Trafic | +6 |
| Créneau | −2 |
| Total | 16 |

Une contribution positive n'établit pas une causalité. Modifier la météo n'est pas nécessairement une intervention réalisable.

## 4. Diagnostic reproductible

```python
from sklearn.datasets import load_diabetes
from sklearn.ensemble import RandomForestRegressor
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split

X, y = load_diabetes(return_X_y=True)
Xtr, Xte, ytr, yte = train_test_split(X, y, random_state=42)
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(Xtr, ytr)
r = permutation_importance(model, Xte, yte, n_repeats=5,
                           random_state=42, scoring="neg_mean_absolute_error")
print(r.importances_mean)
```

Ce diagnostic global mesure la variation du score après permutation, pas SHAP. Exemple pédagogique sur un dataset de référence, non utilisable pour conseiller un patient.

## À appliquer au projet

Documentez deux prédictions, une erreur, une limite de l'explication et les groupes ou régimes pertinents. Fournissez le nombre de cas et ne publiez pas d'informations personnelles.

Sources techniques : [LIME](https://arxiv.org/abs/1602.04938), [SHAP](https://arxiv.org/abs/1705.07874), [Scikit-learn](https://scikit-learn.org/stable/modules/permutation_importance.html).
