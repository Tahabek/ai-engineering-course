# 10.2 · Monitoring, drift et maintenance

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 03 / PARTIE 10 · B4C9</p>

<p class="de-title">10.2 · Monitoring, drift et maintenance</p>

<p class="de-lead">Surveiller un modèle et distinguer un changement de données d'une baisse de qualité.</p>

</div>

## 1. Que surveiller ?

| Mesure | Pourquoi ? |
|---|---|
| Latence | Temps de réponse de l'API |
| Taux d'erreurs | Requêtes invalides ou échecs du service |
| Distribution des features | Détecter un changement de données |
| MAE, F1 ou autre métrique | Qualité lorsque les vérités de référence sont disponibles |
| Version du modèle | Relier les résultats à un artefact précis |

Le monitoring est la collecte de mesures et leur suivi. Une alerte signale un problème potentiel, pas forcément une cause.

## 2. Data drift

Le data drift signifie que la distribution des entrées a changé par rapport à une référence. Par exemple, davantage de trajets se déroulent en période de trafic élevé. Le concept drift est un changement de la relation entre les entrées et la cible. Un data drift n'implique pas automatiquement une baisse de qualité.

![Comparaison de deux distributions fictives](../../assets/diagrams/jour-03/drift.svg)

*Les entrées de production se décalent. Il faut ensuite vérifier la qualité lorsque les retards réels sont connus.*

## 3. Exemple local : mesure simple

```python
# Deux petits échantillons fictifs de la même feature.
reference = [1, 2, 2, 3, 2]
production = [3, 4, 4, 5, 4]

# Comparer les moyennes : indicateur simple, pas un test complet.
moyenne_ref = sum(reference) / len(reference)
moyenne_prod = sum(production) / len(production)
ecart = abs(moyenne_prod - moyenne_ref)

print("Référence :", moyenne_ref)
print("Production :", moyenne_prod)
print("Écart :", ecart)
# Seuil fictif pour illustrer une alerte.
print("Alerte :", ecart > 1)
```

<div class="j2-console" data-j3-example="monitoring">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Sortie attendue · à vérifier à la compilation</span></div>
<pre><code>Référence : 2.0
Production : 4.0
Écart : 2.0
Alerte : True</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `reference` | Échantillon de comparaison. |
| `production` | Nouvelles observations. |
| `abs` | Écart absolu entre moyennes. |
| `ecart > 1` | Seuil pédagogique, non calibré. |

**Interprétation.** La moyenne change. Cela justifie d'examiner les distributions, les données manquantes et les performances réelles. Un seuil doit être calibré ; il ne constitue pas un diagnostic complet.

## 4. Que faire après une alerte ?

Vérifier les données, reproduire l'erreur, comparer au modèle de référence, puis décider d'une correction ou d'un réentraînement. Évaluer et valider le nouveau modèle avant de le mettre en service. Prévoir le retour à une version précédente si nécessaire. Éviter les journaux contenant des données personnelles ou des secrets.

## Vérifier sa compréhension

??? question "Peut-on calculer une MAE en production sans connaître les valeurs réelles ?"
    Non. Il faut disposer des vérités de référence ; avant cela on peut surveiller les entrées, les prédictions et le fonctionnement du service.

[Continuer →](../tp4/index.md){ .md-button .md-button--primary }
