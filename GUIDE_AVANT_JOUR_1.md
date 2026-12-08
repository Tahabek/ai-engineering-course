# Guide de clôture — Phase 0 (v0.3.0)

Ce guide concerne la préparation technique et pédagogique, pas la rédaction des cours. Les quatre journées restent à développer. Commencer depuis une copie distincte de toute version antérieure. Ne pas écraser un dépôt qui contient déjà des modifications.

## 1. Installer le socle sur Ubuntu

Extraire le ZIP dans Documents (dans un dossier distinct si besoin). Depuis le dossier `ai-engineering-course` contenant `mkdocs.yml` :

```bash
sudo apt update
sudo apt install -y python3-venv git gh
bash scripts/setup.sh
bash scripts/serve.sh
```

Ouvrir http://localhost:8000. Ctrl+C arrête le serveur. Relancer avec `bash scripts/serve.sh`. Si l'installation échoue, transmettre le message d'erreur complet (sans jetons ni secrets). Si le port est occupé, voir `.venv/bin/zensical serve --help`.

## 2. Vérifier la plateforme

Suivre `PHASE_0_CHECKLIST.md`. Ouvrir la démonstration pédagogique, tester la formule, Mermaid, les corrections, le laboratoire, le mode sombre, la recherche et la navigation mobile. Aucune publication n'est nécessaire pour ces tests.

## 3. Créer le dépôt GitHub privé

Dans un second terminal, à la racine du projet. Si le projet possède déjà un dépôt Git, ne pas refaire l'initialisation ni créer un nouveau remote sans vérifier `git status` et `git remote -v`.

```bash
gh auth login --hostname github.com --git-protocol https --web
gh auth setup-git
gh auth status
git init -b main
git config user.name "Taha Bekbachi"
git config user.email "TON-EMAIL-GITHUB-OU-NOREPLY"
git add .
git status --short
git diff --cached --stat
```

Remplacer l'adresse d'exemple par l'adresse de commit GitHub, idéalement l'adresse noreply visible sous Settings → Emails. Examiner tous les fichiers indexés avant de continuer. Aucun corrigé réservé, document interne ou secret. Ne jamais transmettre de jeton ou code d'authentification.

```bash
git commit -m "Initialiser le socle pedagogique"
gh repo create ai-engineering-course --private --source=. --remote=origin --push
gh repo view --web
```

Cette commande crée un nouveau dépôt et pousse le commit. Si le dépôt existe déjà, arrêter et vérifier son URL et ses fichiers avant de l'associer. Dans l'onglet Actions, vérifier que « Valider le site » réussit. La publication ne se lance pas automatiquement.

## 4. Espace enseignant

Extraire séparément l'archive `AI_Engineering_Enseignant_Prive.zip`, dans un dossier frère du cours et jamais à l'intérieur de celui-ci. Elle contient uniquement une structure, pas de corrigés réels. Dans ce dossier :

```bash
git init -b main
git config user.name "Taha Bekbachi"
git config user.email "TON-EMAIL-GITHUB-OU-NOREPLY"
git add .
git status --short
git commit -m "Initialiser espace enseignant"
gh repo create ai-engineering-instructor --private --source=. --remote=origin --push
```

Ne pas y mettre de données étudiantes ou documents confidentiels sans autorisation et règles de conservation adaptées. Vérifier que les deux dépôts sont privés.

## 5. Publication (seulement si autorisée)

Le dépôt de cours peut rester privé jusqu'à la fin de la rédaction. Sur GitHub Free, Pages est disponible pour les dépôts publics ; la publication depuis un dépôt privé dépend de l'offre. Un dépôt privé ne garantit pas un site privé. Avant toute publication, valider les droits et la confidentialité avec l'école. Consulter `DROITS_ET_PUBLICATION.md`.

Si la publication publique est autorisée : sur le dépôt de cours, Settings → General → Danger Zone → Change repository visibility → Public. Ne jamais faire cela sur le dépôt enseignant. Vérifier l'historique Git, pas uniquement les derniers fichiers. Puis Settings → Pages → Build and deployment → Source → GitHub Actions. Dans Actions → Publier le cours → Run workflow → main. Vérifier le résultat et l'URL dans Settings → Pages. Tester en navigation privée. Ne pas distribuer le lien aux étudiants avant validation du contenu. L'adresse habituelle est `https://PSEUDO.github.io/ai-engineering-course/`.

## 6. Clôturer la phase 0

Quand les vérifications locales et CI sont terminées, compléter la checklist, puis enregistrer les changements (seulement les fichiers relus) :

```bash
git status
git add PHASE_0_CHECKLIST.md
git commit -m "Valider le socle de la formation"
git tag -a v0.3.0 -m "Phase 0 validée"
git push origin main
git push origin v0.3.0
git switch -c cours/jour-01
```

Ne pas poser le tag avant validation. La branche est réservée à la future rédaction. Le cours sera construit page par page en suivant `templates/chapitre.md` et `DESIGN_SYSTEM.md`. Publication manuelle par choix pendant la préparation.

## Documentation officielle

- https://zensical.org/docs/create-your-site/
- https://zensical.org/docs/usage/build/
- https://zensical.org/docs/publish-your-site/
- https://cli.github.com/manual/gh_repo_create
- https://docs.github.com/fr/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
