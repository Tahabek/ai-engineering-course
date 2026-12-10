# Soutenance — Présenter son application intelligente

La soutenance conclut le module. Chaque binôme démontre son produit et justifie les décisions prises, de la donnée à l'intégration logicielle. Préparez un support clair, des entrées de démonstration et un scénario de secours au cas où l'environnement d'exécution serait indisponible.

## 1. Fil conducteur

| Séquence | À présenter |
|---|---|
| Problème | Utilisateur, besoin, fonctionnalité intelligente |
| Données | Provenance, qualité, cible et prévention des fuites |
| Modèle | Baseline, choix, validation, métriques et résultats |
| Architecture | Interface, backend, transformations et inférence |
| Démonstration | Scénario utilisateur de bout en bout |
| Limites | Erreurs, risques, biais, sécurité, RGPD et contrôle humain |
| Valeur métier | Indicateur, méthode de mesure ou estimation argumentée |
| Conclusion | Ce qui fonctionne et ce qui reste à améliorer |

## 2. Questions auxquelles vous devez savoir répondre

- Pourquoi ce modèle répond-il au besoin ?
- Comment avez-vous évité les fuites d'information ?
- Quelle erreur est la plus coûteuse dans votre contexte ?
- Comment votre application traite-t-elle une entrée invalide ?
- Que se passe-t-il si les données changent ou si le service est indisponible ?
- Quelles limites empêchent un usage immédiat en production ?
- Comment mesurer la valeur apportée ?

## 3. Vérifier le produit avant de présenter

```text
[ ] Installation reproductible
[ ] Application et API fonctionnelles
[ ] Scénario nominal testé
[ ] Entrée invalide gérée
[ ] Modèle et métriques documentés
[ ] Secrets et données sensibles exclus
[ ] Limites expliquées
[ ] Démonstration de secours préparée
```

Les deux membres du binôme doivent pouvoir expliquer l'ensemble de la chaîne. Le but est de démontrer que l'IA est réellement utilisable dans une application et que ses performances ont été évaluées.

[Retour au projet](index.md){ .md-button }
