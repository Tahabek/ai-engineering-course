"""Outil de lecture pour un agent : appeler une API de prediction autorisee."""
import math

def predict_via_api(client, features):
    # Le client peut etre TestClient ou httpx.Client configure sur notre serveur.
    response = client.post("/predict", json={"features": features})
    response.raise_for_status()
    payload = response.json()
    # Valider les champs minimaux avant de les transmettre a un modele.
    delay = payload["retard_estime_min"]
    if isinstance(delay, bool) or not isinstance(delay, (int, float)):
        raise ValueError("Reponse du service incompatible")
    if not math.isfinite(delay) or delay < 0:
        raise ValueError("Prediction invalide")
    if not isinstance(payload.get("model_version"), str):
        raise ValueError("Version absente")
    return payload

def simulated_agent(client, features):
    """Simulation deterministe d'un appel d'outil ; ce n'est pas un agent LLM."""
    # Une demande de prediction necessite un appel au service, pas une invention.
    result = predict_via_api(client, features)
    return {
        "outil": "predict_delay",
        "observation": result,
        "message": f'Estimation : {result["retard_estime_min"]:.2f} min (donnees synthetiques).'
    }
