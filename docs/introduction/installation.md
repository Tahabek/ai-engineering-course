# Préparer son environnement

Les simulations du site fonctionnent dans un navigateur. Les notebooks Python s'exécutent localement ou dans un environnement hébergé. Aucun accès payant à une API n'est requis à cette étape.

## Option A — Python local (recommandé)

Python 3.11 ou 3.12, Git et un éditeur comme VS Code. Sur Ubuntu 24.04, Python 3.12 est généralement disponible.

```bash
sudo apt update
sudo apt install -y python3 python3-venv git
mkdir -p ~/ai-engineering-tp
cd ~/ai-engineering-tp
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pandas numpy matplotlib scikit-learn jupyterlab joblib
```

Sur Windows, après avoir installé Python et Git, ouvrir PowerShell dans un dossier de travail :

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install pandas numpy matplotlib scikit-learn jupyterlab joblib
.venv\Scripts\python.exe -m jupyterlab
```

Sur macOS, avec Python 3.11 ou 3.12 déjà installé, utiliser les commandes de création d'environnement et d'installation d'Ubuntu sans `apt`.

## Vérification

Sous Linux/macOS, avec l'environnement activé :

```bash
python -c "import numpy, pandas, sklearn; print('Environnement OK')"
python -m jupyterlab
```

Sous Windows, utiliser `.venv\Scripts\python.exe` à la place de `python`.

## Option B — Google Colab

[Ouvrir Colab](https://colab.research.google.com/), créer un notebook et exécuter le code de vérification ci-dessus sous forme Python (`import numpy, pandas, sklearn`). Un compte peut être nécessaire. Ne pas déposer de données personnelles, confidentielles ou de clés API dans un notebook partagé.

Les versions exactes des dépendances seront fournies avec les TP après test sur les environnements cibles.
