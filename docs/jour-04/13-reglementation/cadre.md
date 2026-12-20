# RGPD et AI Act : une démarche de conception

Le RGPD encadre les traitements de données personnelles ; le règlement européen sur l'IA établit des obligations en fonction du rôle et des usages du système. Ils peuvent s'appliquer conjointement. L'analyse dépend du contexte exact ; cette page est une introduction et non une validation juridique.

## Questions à poser avant la collecte

| Point de contrôle | Question |
|---|---|
| Finalité | Pourquoi traiter ces données ? |
| Nécessité | Chaque variable est-elle nécessaire ? |
| Provenance | La source, l'accès et les conditions d'utilisation sont-ils documentés ? |
| Données personnelles | Peut-on identifier directement ou indirectement une personne ? |
| Base juridique | Le traitement est-il fondé sur une base appropriée ? |
| Conservation | Combien de temps et dans quelles conditions ? |
| Protection | Qui accède aux données et comment les sécuriser ? |
| Droits | Comment sont gérés les droits applicables des personnes ? |

Une donnée publiquement accessible n'est pas automatiquement libre de tout usage. Une donnée pseudonymisée peut rester personnelle. Pour le module, privilégiez des sources ouvertes autorisées et des datasets synthétiques sans identifiants réels.

## AI Act : raisonner par usage

```mermaid
flowchart TD
 A[Décrire le système et le rôle de l'organisation] --> B[Identifier le contexte d'usage]
 B --> C{Usage comportant des risques particuliers ?}
 C --> D[Consulter les catégories et obligations officielles]
 C --> E[Documenter limites et transparence pertinentes]
 D --> F[Validation avec les responsables compétents]
 E --> F
```

Le règlement suit une logique de risque, avec notamment des pratiques interdites, des systèmes à haut risque et certaines obligations de transparence. Il prévoit aussi des dispositions propres aux modèles d'IA à usage général. Les obligations exactes et leur calendrier doivent être vérifiés au moment du déploiement.

## Dossier projet

- Décrire la finalité et la provenance des données.
- Éviter les données personnelles non nécessaires.
- Documenter les droits d'accès, la conservation et les limites.
- Identifier les risques liés à l'usage, la supervision et la transparence.
- Ne pas déclarer une conformité juridique complète sans validation adaptée.

Sources officielles : [liste de vérification CNIL](https://www.cnil.fr/sites/default/files/2025-07/ia_liste_de_verification.pdf), [Commission européenne — AI Act](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai). Les ressources doivent être revérifiées avant tout déploiement réel.
