# Livrables du projet personnel

Votre projet doit être utilisable, explicable et reproductible. Les preuves ci-dessous structurent le travail ; elles ne constituent pas un barème officiel.

## 1. Organisation du dépôt

```text
mon-projet/
├── README.md
├── data/           # provenance et contrat, pas de données sensibles
├── notebooks/      # expériences et résultats
├── src/            # features, entraînement, inférence
├── backend/        # API ou service
├── frontend/       # interface utilisateur
├── tests/
├── docs/           # architecture, limites, risques, valeur
└── requirements.txt ou configuration équivalente
```

Cette arborescence est indicative. Adaptez-la à votre stack. Ne commitez ni clés API, ni secrets, ni données personnelles non autorisées. Fournissez des instructions pour accéder aux données lorsque celles-ci ne peuvent pas être redistribuées.

## 2. Traces à conserver

| Jalon | Preuves concrètes |
|---|---|
| J1 — Données et modèles | Fiche de cadrage, provenance, audit, pipeline, baseline, métriques et choix argumenté |
| J2 — Fonctionnalité intelligente | Contrat d'entrée/sortie, scénario utilisateur, prototype de l'intégration ; sources et tests si RAG |
| J3 — Application | Code frontend/backend, modèle connecté, tests, validation des entrées et gestion des erreurs |
| J4 — Finalisation | Résultats, limites, risques, explicabilité adaptée, valeur métier, README et démonstration |

## 3. Contrat de démonstration

Le produit doit permettre de suivre un scénario complet : l'utilisateur saisit ou choisit une entrée, le backend la valide et la prépare, le modèle réalise une inférence, puis l'interface affiche le résultat avec un message interprétable. Prévoir un exemple d'entrée incorrecte et une réponse adaptée. Le pipeline d'inférence doit être cohérent avec celui d'apprentissage.

## 4. Documenter les performances et la valeur

Comparez le modèle à une baseline. Justifiez les métriques. Décrivez le test final, les erreurs, les limites des données et les risques. La valeur métier peut être estimée par le gain de tâches répétitives, la réduction des erreurs ou une meilleure décision, à partir d'hypothèses clairement identifiées ; ne présentez pas une estimation comme un gain observé.

## 5. Préparer la remise

- Code et instructions de lancement.
- Fiche de cadrage et description des données.
- Résultats d'expérimentation et modèles reproductibles.
- Architecture et tests de l'intégration.
- Documentation des risques et des limites.
- Support de soutenance et scénario de démonstration.

Les modalités institutionnelles de remise restent celles communiquées par l'école.

[Préparer la soutenance](soutenance.md){ .md-button .md-button--primary }
