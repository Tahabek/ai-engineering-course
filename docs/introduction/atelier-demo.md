# Démonstration des outils pédagogiques

Cette page sert à vérifier l'affichage avant la rédaction des cours. Elle n'est pas un chapitre du Jour 1.

## Une formule lisible

$$
\hat{y} = wx+b
$$

Avec $w=2$, $b=3$ et $x=4$, on obtient $\hat{y}=11$.

## Un schéma

![Les deux piliers](../assets/diagrams/deux-piliers.svg)

```mermaid
graph LR
    A[Entrées] --> B[Modèle]
    B --> C[Prédiction]
```

## Un exemple Python

```python
w, b, x = 2, 3, 4
print(w * x + b)  # 11
```

??? success "Vérifier sa réponse"
    Avec $x=5$, la prédiction vaut 13.

## Une simulation interactive

[Ouvrir le laboratoire de régression](../laboratoires/regression.md){ .md-button .md-button--primary }

Le laboratoire est un prototype pédagogique de manipulation des paramètres, indépendant des cours à rédiger.

## Démonstration des composants

!!! tip "Intuition"
    Une explication simple précède les symboles.

!!! warning "Erreur fréquente"
    Un score obtenu sur les données d’entraînement ne suffit pas pour mesurer la généralisation.

??? note "Approfondissement facultatif"
    Les démonstrations plus longues seront proposées ici, sans casser le parcours principal.

Le code, les diagrammes et les simulations doivent rester compréhensibles avec le clavier et sur petit écran.

## Quiz avec correction immédiate


<form class="ae-quiz">
<fieldset><legend>Mini-quiz — un modèle prédit ŷ = 2x + 3. Que vaut ŷ pour x = 5 ?</legend>
<label><input type="radio" name="q-demo" value="10" data-explanation="Vous avez oublié l’ordonnée à l’origine b = 3."> 10</label>
<label><input type="radio" name="q-demo" value="13" data-correct="true" data-explanation="On multiplie 2 par 5, puis on ajoute 3 : 13."> 13</label>
<label><input type="radio" name="q-demo" value="15" data-explanation="La formule additionne 3 après la multiplication, elle ne multiplie pas par 3."> 15</label>
</fieldset>
<button type="submit">Vérifier</button><button type="reset">Réessayer</button>
<p class="ae-feedback" role="status" aria-live="polite"></p>
</form>

## Mode projection

Le bouton « Mode projection » agrandit le contenu et masque les colonnes latérales. Cliquez de nouveau sur le bouton ou appuyez sur Échap pour revenir à la lecture normale.

## Démonstration du parcours

![Parcours en quatre journées](../assets/diagrams/parcours.svg)
