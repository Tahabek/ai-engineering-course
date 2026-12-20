# TP2 — Rail Intelligence | Machine Learning

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 01 / LABORATOIRE COMMUN · B4C9</p>

<p class="de-title">Des données préparées aux modèles prédictifs</p>

<p class="de-lead">Entraîner, comparer, évaluer et sauvegarder des modèles à partir des données préparées au TP1.</p>

<div class="de-hero-steps"><span><b>47</b> Features</span><span><b>6</b> Algorithmes</span><span><b>9</b> Exercices à compléter</span><span><b>9</b> Visualisations</span></div>

</div>

!!! info "Mission"
    Vous reprenez le cas ferroviaire synthétique du TP1. Il s'agit d'estimer le retard à l'arrivée, de détecter les retards d'au moins 15 minutes et d'explorer les profils de trajets. Les données ne sont pas issues de la SNCF. Ce TP commun est distinct du projet personnel de votre binôme.

## 1. Télécharger le TP2

[ Télécharger le dossier étudiant complet (.zip)](../../assets/downloads/jour-01/tp2/TP2_Rail_Intelligence_Etudiant.zip){ .md-button .md-button--primary download="TP2_Rail_Intelligence_Etudiant.zip" }

| Ressource | Utilité |
|---|---|
| [TP2_Rail_Intelligence.ipynb](../../assets/downloads/jour-01/tp2/TP2_Rail_Intelligence.ipynb){ download="TP2_Rail_Intelligence.ipynb" } | Notebook guidé, exercices à trous, graphiques et contrôles |
| [requirements.txt](../../assets/downloads/jour-01/tp2/requirements.txt){ download="requirements.txt" } | Dépendances Python |
| [LISEZ_MOI.txt](../../assets/downloads/jour-01/tp2/LISEZ_MOI.txt){ download="LISEZ_MOI.txt" } | Instructions de démarrage |

## 2. Réutiliser les données du TP1

Le dossier étudiant TP2 ne contient pas les matrices préparées : vous les avez produites vous-mêmes au [TP1](../tp1/index.md). Copiez les neuf CSV issus de son dossier `outputs/` dans un dossier `data_tp1/` placé à côté du notebook TP2.

```text
TP2/
├── TP2_Rail_Intelligence.ipynb
├── requirements.txt
├── LISEZ_MOI.txt
└── data_tp1/
    ├── X_train.csv
    ├── y_train.csv
    ├── index_train.csv
    ├── X_validation.csv
    ├── y_validation.csv
    ├── index_validation.csv
    ├── X_test.csv
    ├── y_test.csv
    └── index_test.csv
```

Installez les bibliothèques et ouvrez le notebook.

```bash
python -m pip install -r requirements.txt
jupyter lab
```

Exécutez les cellules dans l'ordre. Seules les cellules « À COMPLÉTER » sont à modifier. Les autres sont fournies, y compris les visualisations et la sauvegarde. Les cellules de contrôle signalent les étapes à corriger. Les dépendances incomplètes sont ignorées ; redémarrez ensuite le noyau et réexécutez le notebook.

## 3. Parcours des exercices

<div class="de-grid" markdown="1">

<div class="de-card" markdown="1">

<p class="de-kicker">01 · DONNÉES</p>

### Vérifier le contrat des entrées

Contrôler X, y, l'index, la chronologie, l'ordre des 47 features et l'absence de valeurs non finies.

</div>

<div class="de-card" markdown="1">

<p class="de-kicker">02 · RÉGRESSION</p>

### Prédire le retard en minutes

Baseline médiane, régression linéaire, KNN, arbre, forêt aléatoire. Calculer MAE et RMSE, comparer sur validation.

</div>

<div class="de-card" markdown="1">

<p class="de-kicker">03 · CLASSIFICATION</p>

### Détecter un retard important

Construire la cible binaire, entraîner la régression logistique, comparer KNN, arbre et forêt. Calculer précision, rappel, F1 et ROC-AUC.

</div>

<div class="de-card" markdown="1">

<p class="de-kicker">04 · CLUSTERING</p>

### Explorer des profils de trajets

K-Means sans cible, inertie et silhouette. Choisir K et interpréter les groupes. La projection PCA fournie est facultative : elle sert uniquement à visualiser des clusters.

</div>

<div class="de-card" markdown="1">

<p class="de-kicker">05 · ÉVALUATION</p>

### Évaluer les modèles retenus

Sélectionner sur validation puis consulter le test. Étudier les erreurs et la matrice de confusion.

</div>

<div class="de-card" markdown="1">

<p class="de-kicker">06 · INTÉGRATION</p>

### Préparer le service intelligent

Exporter les modèles, leurs résultats et leur contrat d'entrée pour une intégration logicielle ultérieure.

</div>

</div>

## 4. Visualisations déjà développées

| Figure | Question à se poser |
|---|---|
| Distribution du retard | La cible présente-t-elle des valeurs rares ? |
| MAE train/validation | Quels modèles généralisent le mieux ? |
| Répartition des classes | Les classes sont-elles déséquilibrées ? |
| Courbes ROC | Comment les modèles classent-ils les alertes ? |
| Précision, rappel et F1 | Quel compromis entre alertes ratées et fausses alertes ? |
| Coude et silhouette | Quelle valeur de K privilégier ? |
| Projection PCA des clusters (facultatif) | Que peut-on voir et que ne montre pas la projection ? |
| Prédictions réelles et résidus | Où le modèle de régression se trompe-t-il ? |
| Matrice de confusion | Quelles erreurs fait le classifieur retenu ? |

## 5. Règles d'évaluation des modèles

```mermaid
graph LR
    A[Train] --> B[Entraîner les candidats]
    B --> C[Validation : sélectionner]
    C --> D[Modèles retenus]
    D --> E[Test : évaluer]
    E --> F[Exporter et documenter]
```

Ne pas ajuster les modèles sur validation ou test. Ne pas sélectionner un modèle à partir des résultats du test. La MAE de validation est le critère annoncé pour la régression ; F1 sur validation pour la classification. ROC-AUC utilise les probabilités. Pour K-Means, la silhouette est évaluée sur un échantillon de train, sans cible. Les choix sont fixés à l'avance pour cette expérience pédagogique.

## 6. Résultats à conserver

Le notebook produit `outputs_tp2/`, avec les graphiques, les tableaux de comparaison, trois modèles sauvegardés et `contrat_modele.json`. Les modèles attendent les features déjà transformées du TP1 : une future API devra réutiliser le préprocesseur d'origine et les mêmes règles de construction des features. Ne chargez jamais un fichier joblib de provenance inconnue.

Complétez la synthèse du notebook : comparaison avec la baseline, erreurs, généralisation, limites des clusters, conditions d'intégration et limites des données synthétiques.

[Revoir le Machine Learning](../02-machine-learning/index.md){ .md-button }

[Passer au projet personnel](../../projet/cadrage.md){ .md-button .md-button--primary }
