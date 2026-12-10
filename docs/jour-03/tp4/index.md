# TP4 — Rail Intelligence : Serving & Tool Use

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 03 / LABORATOIRE COMMUN · B4C9</p>

<p class="de-title">Du modèle entraîné à un service exploitable</p>

<p class="de-lead">Servir le modèle du TP2, vérifier les requêtes et relier une fonction d'outil au service.</p>

</div>

## 1. Mission

L'application doit obtenir une estimation du retard depuis le modèle entraîné au TP2, sans réentraîner ce dernier. Le service utilise les 47 features déjà transformées du TP1. Pour une application acceptant des données brutes, il faudrait reconstruire le contrat métier et intégrer le pipeline de préparation ; nous isolons ici le serving.

![Modèle, API et outil](../../assets/diagrams/jour-03/tp4.svg)

## 2. Télécharger le TP4

[ Télécharger le TP4 complet (.zip)](../../assets/downloads/jour-03/tp4/TP4_Rail_Intelligence_Etudiant.zip){ .md-button .md-button--primary download="TP4_Rail_Intelligence_Etudiant.zip" }

| Ressource | Utilité |
|---|---|
| [TP4_Rail_Intelligence.ipynb](../../assets/downloads/jour-03/tp4/TP4_Rail_Intelligence.ipynb){ download="TP4_Rail_Intelligence.ipynb" } | Notebook guidé : quatre exercices à compléter |
| [service.py](../../assets/downloads/jour-03/tp4/service.py){ download="service.py" } | Service FastAPI fourni, commenté |
| [client_tool.py](../../assets/downloads/jour-03/tp4/client_tool.py){ download="client_tool.py" } | Fonction outil et simulation déterministe |
| [test_service.py](../../assets/downloads/jour-03/tp4/test_service.py){ download="test_service.py" } | Tests automatiques du service sur une fixture indépendante |
| [requirements.txt](../../assets/downloads/jour-03/tp4/requirements.txt){ download="requirements.txt" } | Dépendances |
| [LISEZ_MOI.txt](../../assets/downloads/jour-03/tp4/LISEZ_MOI.txt){ download="LISEZ_MOI.txt" } | Instructions de démarrage |

## 3. Préparer les fichiers

Copiez les fichiers exportés lors des TP précédents :

```text
TP4/
├── TP4_Rail_Intelligence.ipynb
├── service.py
├── client_tool.py
├── test_service.py
├── requirements.txt
├── LISEZ_MOI.txt
├── artefacts_tp2/
│   ├── regresseur.joblib
│   └── contrat_modele.json
└── data_tp1/
    └── X_test.csv
```

Utilisez l'environnement Python du TP2 ou la version exacte de scikit-learn indiquée dans son contrat. Les artefacts joblib doivent être les vôtres. Ne téléchargez pas de modèles sérialisés inconnus.

```bash
python -m pip install -r requirements.txt
python -m unittest -v test_service
jupyter lab
```

Les tests fournis utilisent un petit modèle entraîné localement pour tester le contrat de l'API et un modèle de fixture à 47 features pour tester le chargement. Ils ne mesurent pas la qualité de votre modèle ferroviaire.

## 4. Parcours des exercices

| Étape | Travail |
|---|---|
| 1 | Charger le modèle et vérifier le contrat |
| 2 | Envoyer une requête JSON à POST /predict |
| 3 | Extraire l'estimation et la version |
| 4 | Vérifier le refus d'une requête invalide |
| 5 | Connecter une fonction outil au service |
| 6 | Observer les compteurs, la latence et la distribution des prédictions |

Le service, les graphiques et les contrôles sont déjà développés. Les étudiants complètent quatre fonctions essentielles. TestClient exécute les requêtes en local sans nécessiter un serveur réseau.

## 5. Pour aller plus loin : serveur local

```bash
python -m uvicorn service:app_factory --factory --host 127.0.0.1 --port 8000
```

Ouvrez [la documentation locale FastAPI](http://127.0.0.1:8000/docs) pendant que votre serveur fonctionne. L'adresse locale ne rend pas le service publiquement accessible. N'utilisez pas ce prototype comme un service de production sans ajouter les contrôles appropriés.

Le notebook montre une simulation déterministe d'appel d'outil, sans LLM. Pour un vrai agent, réutilisez le contrat de Function Calling du Jour 2 et les limites étudiées au Jour 3. Le résultat d'un modèle est une estimation, pas une vérité terrain.

[Passer au projet personnel — Jalon 3](../../projet/developpement.md){ .md-button .md-button--primary }
