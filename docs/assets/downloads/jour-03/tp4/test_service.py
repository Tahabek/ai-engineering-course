"""Tests fournis : fixture de modele entraine localement, pas le modele du TP2."""
import json
import tempfile
import unittest
from pathlib import Path

import joblib
import pandas as pd
import sklearn
from fastapi.testclient import TestClient
from sklearn.linear_model import LinearRegression

from service import create_app, load_app
from client_tool import predict_via_api, simulated_agent

class ServiceTests(unittest.TestCase):
    def setUp(self):
        # Petit modele reproductible uniquement destine a tester l'integration.
        X = pd.DataFrame({"a": [0.,1.,2.,3.], "b": [0.,1.,0.,1.]})
        model = LinearRegression().fit(X, [10.,15.,14.,19.])
        self.client = TestClient(create_app(model, ["a", "b"], "fixture"))
        self.row = {"a": 2., "b": 1.}

    def test_valid(self):
        r = self.client.post("/predict", json={"features":self.row})
        self.assertEqual(r.status_code, 200)
        self.assertAlmostEqual(r.json()["retard_estime_min"], 17., places=6)
        self.assertEqual(r.json()["model_version"], "fixture")

    def test_order(self):
        r = self.client.post("/predict", json={"features":{"b":1.,"a":2.}})
        self.assertAlmostEqual(r.json()["retard_estime_min"], 17., places=6)

    def test_missing_extra(self):
        for row in ({"a":2.}, {"a":2., "b":1., "c":3.}):
            self.assertEqual(self.client.post("/predict",json={"features":row}).status_code,422)

    def test_bad_types(self):
        for x in ("2", True, None):
            self.assertEqual(self.client.post("/predict",json={"features":{"a":x,"b":1.}}).status_code,422)

    def test_nonfinite(self):
        body='{"features":{"a":1e400,"b":1.0}}'
        self.assertEqual(self.client.post("/predict",content=body,
                         headers={"Content-Type":"application/json"}).status_code,422)

    def test_health_metrics(self):
        self.assertEqual(self.client.get("/health").json()["features"],["a","b"])
        self.assertEqual(self.client.get("/metrics").json()["successful_predictions"],0)
        predict_via_api(self.client,self.row)
        self.assertEqual(self.client.get("/metrics").json()["successful_predictions"],1)

    def test_tool(self):
        result = simulated_agent(self.client,self.row)
        self.assertEqual(result["outil"],"predict_delay")
        self.assertAlmostEqual(result["observation"]["retard_estime_min"],17.,places=6)

    def test_load_47_features(self):
        # Reproduire exactement le contrat d'export TP2 avec un modele de test.
        names=[f"x{i}" for i in range(47)]
        X=pd.DataFrame([[float(i+j) for j in range(47)] for i in range(4)],columns=names)
        model=LinearRegression().fit(X,[10.,12.,14.,16.])
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            joblib.dump(model,p/"regresseur.joblib")
            meta={"features":names,"version_sklearn":sklearn.__version__,
                  "regression_post_traitement":"max(0, prediction)"}
            (p/"contrat_modele.json").write_text(json.dumps(meta),encoding="utf-8")
            client=TestClient(load_app(p))
            response=client.post("/predict",json={"features":X.iloc[1].to_dict()})
            self.assertEqual(response.status_code,200)
            self.assertAlmostEqual(response.json()["retard_estime_min"],12.,places=6)

if __name__ == "__main__":
    unittest.main(verbosity=2)
