# AI Engineering — From Data to Intelligent Systems

Socle v0.3.0 pour un module M2 Développement de 28 heures. Les pages préparatoires sont rédigées ; les cours et TP restent à développer. Ne pas diffuser avant autorisation.

**Commencer par [GUIDE_AVANT_JOUR_1.md](GUIDE_AVANT_JOUR_1.md).**

```bash
bash scripts/setup.sh
bash scripts/serve.sh
```

Ouvrir http://localhost:8000. Les scripts installent les dépendances dans `.venv`, contrôlent la structure, compilent le site puis vérifient les fichiers générés. Les versions installées sont enregistrées localement.

## Organisation

- `docs/` : pages étudiantes et sommaire des quatre journées.
- `mkdocs.yml` : configuration Zensical compatible MkDocs.
- `templates/`, `DESIGN_SYSTEM.md` : standards pédagogiques.
- `notebooks/`, `datasets/`, `src/` : futurs travaux pratiques.
- `scripts/`, `.github/workflows/` : vérifications et publication manuelle.
- `PHASE_0_CHECKLIST.md` : critères de validation.
- `DROITS_ET_PUBLICATION.md`, `CREDITS_VISUELS.md` : règles de diffusion.

Site statique : Python et les API s’exécutent ailleurs. Les corrigés réservés restent dans un dépôt privé distinct. Aucune licence publique n’a été choisie sans accord de l’auteur.
