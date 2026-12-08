# Laboratoire — Régression linéaire

Le modèle prédit un retard à partir d'une seule variable. Notre droite est $\hat y=wx+b$. Modifier $w$ change la pente ; modifier $b$ translate la droite verticalement.

Le coût utilisé pour l'entraînement est la moitié de la MSE. Une itération met à jour simultanément la pente et le biais à partir du gradient calculé sur toutes les observations.

[Ouvrir la simulation plein écran](../assets/labs/regression.html){ .md-button .md-button--primary }

**À tester :** choisir un taux d'apprentissage très faible, puis plus grand ; comparer la convergence. Observer l'erreur résiduelle qui ne disparaît pas entièrement, puisque les observations ne sont pas parfaitement alignées.


!!! tip "Deux expériences à comparer"
    Réinitialisez puis lancez avec η = 0,025 : le coût devrait diminuer. Réinitialisez ensuite, choisissez η = 0,14 et observez l’instabilité. Le seuil dépend des données et de la fonction de coût : ici il vaut environ 0,068.
