# Mesurer la valeur métier

## 1. Définir une référence

Sans IA, un opérateur passe 10 minutes à analyser une demande. Avec un prototype, il passe 7 minutes, validation comprise. Hypothèse : 500 demandes mensuelles, coût de travail de 25 €/h.

Gain brut mensuel estimé :

$$G = 500 \times \frac{10-7}{60}\times 25 = 625\ \text{€}$$

Si les coûts récurrents sont de 200 €/mois, le bénéfice net estimé est de 425 €/mois. Avec un investissement initial fictif de 1 800 €, le délai de retour estimé est $1800/425 \approx 4{,}24$ mois.

| Indicateur | Sans IA | Avec IA |
|---|---:|---:|
| Temps par demande | 10 min | 7 min |
| Gain de temps | — | 3 min |
| Gain brut mensuel | — | 625 € |
| Coût récurrent | — | 200 € |
| Bénéfice mensuel estimé | — | 425 € |

Les chiffres sont des hypothèses d'exercice, pas des résultats mesurés. Un gain théorique de temps ne devient pas automatiquement un gain financier.

## 2. ROI sur une période

$$ROI=\frac{\text{gains}-\text{coûts totaux}}{\text{coûts totaux}}\times100$$

Sur 12 mois avec les hypothèses précédentes : gains bruts 7 500 €, coûts 4 200 €, ROI estimé 78,6 %. Inclure l'investissement, les coûts d'exploitation, les tests, les corrections, et les effets négatifs potentiels.

## 3. Liaison technique / métier

| Technique | Indicateur métier |
|---|---|
| MAE du retard | Écart en minutes pour organiser un trajet |
| Rappel des anomalies | Incidents effectivement détectés |
| Latence p95 | Temps de réponse utilisateur |
| Taux d'erreur API | Disponibilité perçue |
| Coût par requête | Coût d'exploitation |

Ne choisissez pas l'accuracy uniquement parce qu'elle est élevée. Le KPI doit correspondre au coût des erreurs et à l'action utilisateur.

## 4. Ministandard du dossier

État initial, métrique technique, KPI métier, méthode de mesure ou estimation, hypothèses, coûts, limites et plan de mesure réel. Un projet académique peut fournir une simulation transparente plutôt que prétendre avoir des clients réels.
