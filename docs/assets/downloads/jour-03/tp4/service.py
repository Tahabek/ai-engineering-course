"""Service local Rail Intelligence — inference du regresseur TP2.

Les features sont deja transformees par le TP1. Aucun reentrainement,
aucun appel LLM et aucune donnee personnelle dans les journaux.
"""
import json
import math
import logging
from pathlib import Path
from threading import Lock
from time import perf_counter
from typing import Annotated
import os

import joblib
import pandas as pd
import sklearn
from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field

# N'accepter que des valeurs numeriques finies, sans coercition de texte.
Nombre = Annotated[float, Field(strict=True, allow_inf_nan=False)]

class PredictionRequest(BaseModel):
    """Le dictionnaire contient exactement les noms de features du contrat."""
    model_config = ConfigDict(extra="forbid")
    features: dict[str, Nombre]

class PredictionResponse(BaseModel):
    retard_estime_min: Nombre
    model_version: str

def create_app(model, features, version):
    """Creer une API pour un modele deja charge ; utile aussi pour les tests."""
    if not features or len(set(features)) != len(features):
        raise ValueError("Contrat de features invalide")
    names = list(features)
    # Verifier que le contrat correspond aux colonnes apprises par le modele.
    if hasattr(model, "feature_names_in_") and list(model.feature_names_in_) != names:
        raise ValueError("Ordre des features incompatible avec le modele")
    if hasattr(model, "n_features_in_") and model.n_features_in_ != len(names):
        raise ValueError("Nombre de features incompatible avec le modele")

    app = FastAPI(title="Rail Intelligence — TP4", version="1.0")
    stats = {"successful_predictions": 0, "total_latency_ms": 0.0}
    lock = Lock()
    logger = logging.getLogger("rail_intelligence")

    @app.exception_handler(RequestValidationError)
    async def invalid_request(request: Request, exc: RequestValidationError):
        # Ne pas reafficher l'entree brute (notamment NaN/Inf ou donnees sensibles).
        errors = [{"loc": list(e["loc"]), "msg": e["msg"], "type": e["type"]}
                  for e in exc.errors()]
        return JSONResponse(status_code=422, content={"detail": errors})

    @app.get("/health")
    def health():
        # Verifier la disponibilite du service et afficher son contrat.
        return {"status": "ok", "model_version": version, "features": names}

    @app.post("/predict", response_model=PredictionResponse)
    def predict(data: PredictionRequest):
        # Rejeter une colonne absente ou inconnue avant l'inference.
        missing = sorted(set(names) - set(data.features))
        extra = sorted(set(data.features) - set(names))
        if missing or extra:
            raise HTTPException(422, detail={"missing": missing, "extra": extra})
        # Construire une ligne avec l'ordre exact des features d'apprentissage.
        X = pd.DataFrame([[data.features[n] for n in names]], columns=names)
        start = perf_counter()
        try:
            # Appliquer le meme post-traitement que dans le TP2.
            raw = float(model.predict(X)[0])
            if not math.isfinite(raw):
                raise ValueError("Prediction non finie")
            prediction = max(0.0, raw)
        except Exception:
            logger.warning("Echec inference : version=%s", version)
            # Ne pas divulguer les donnees ni les details internes de l'erreur.
            raise HTTPException(503, detail="Modele indisponible") from None
        elapsed = (perf_counter() - start) * 1000
        # Compteur local au processus ; pas un systeme de monitoring complet.
        with lock:
            stats["successful_predictions"] += 1
            stats["total_latency_ms"] += elapsed
        return {"retard_estime_min": prediction, "model_version": version}

    @app.get("/metrics")
    def metrics():
        # Mesurer les succes et la latence moyenne de l'inference uniquement.
        with lock:
            n = stats["successful_predictions"]
            mean = stats["total_latency_ms"] / n if n else 0.0
        return {"successful_predictions": n, "mean_inference_ms": round(mean, 3)}

    return app

def load_app(directory):
    """Charger une seule fois les artefacts exportes par le TP2."""
    folder = Path(directory)
    meta = json.loads((folder / "contrat_modele.json").read_text(encoding="utf-8"))
    # Les artefacts scikit-learn ne sont pas garantis compatibles entre versions.
    if meta["version_sklearn"] != sklearn.__version__:
        raise RuntimeError("Installer la version scikit-learn du contrat TP2")
    names = meta["features"]
    if len(names) != 47:
        raise ValueError("Le contrat TP2 doit contenir 47 features transformees")
    if meta["regression_post_traitement"] != "max(0, prediction)":
        raise ValueError("Post-traitement incompatible")
    # IMPORTANT : charger seulement les fichiers joblib de votre propre TP2.
    model = joblib.load(folder / "regresseur.joblib")
    # Identifier la version technique du fichier, pas seulement la version du SDK.
    from hashlib import sha256
    fingerprint = sha256((folder / "regresseur.joblib").read_bytes()).hexdigest()[:12]
    return create_app(model, names, "tp2-" + fingerprint)

def app_factory():
    """Point d'entree uvicorn : configurez RAIL_ARTIFACTS si besoin."""
    return load_app(os.environ.get("RAIL_ARTIFACTS", "artefacts_tp2"))
