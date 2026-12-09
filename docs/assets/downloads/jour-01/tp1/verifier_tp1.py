"""Vérifie les livrables TP1 (pas une correction). Python >= 3.10."""
from pathlib import Path
import sys
import pandas as pd
import numpy as np

COLUMNS = ['temp','hist','arrets','gare_Laval','gare_Nantes','gare_Rennes',
           'niveau_faible','niveau_fort','niveau_moyen','pointe']

def check(raw_path, out):
    raw = pd.read_csv(raw_path).drop_duplicates().copy()
    raw['date'] = pd.to_datetime(raw['date'], errors='raise')
    raw['gare'] = raw['gare'].str.strip().str.title()
    masks = {'train': raw.date < '2026-03-26',
             'val': raw.date.between('2026-03-26','2026-04-12'),
             'test': raw.date >= '2026-04-13'}
    seen = set()
    for name, mask in masks.items():
        expected = raw.loc[mask].sort_values(['date','train_id']).reset_index(drop=True)
        X = pd.read_csv(out / f'X_{name}.csv')
        y = pd.read_csv(out / f'y_{name}.csv')
        ids = pd.read_csv(out / f'index_{name}.csv')
        assert X.columns.tolist() == COLUMNS, f'{name}: colonnes X incorrectes'
        assert y.columns.tolist() == ['retard'], f'{name}: colonne y incorrecte'
        assert ids.columns.tolist() == ['train_id','date'], f'{name}: index incorrect'
        assert len(X) == len(y) == len(ids) == len(expected), f'{name}: tailles incorrectes'
        assert ids.train_id.tolist() == expected.train_id.tolist(), f'{name}: ordre/identifiants incorrects'
        assert pd.to_datetime(ids.date).tolist() == expected.date.tolist(), f'{name}: dates incorrectes'
        assert not seen.intersection(ids.train_id), 'Trajets partagés entre ensembles'
        seen.update(ids.train_id)
        assert np.array_equal(y.retard.to_numpy(), expected.retard.to_numpy()), f'{name}: cibles incorrectes'
        assert np.isfinite(X.to_numpy(dtype=float)).all(), f'{name}: NaN ou infini'
        cats = X[COLUMNS[3:9]].to_numpy()
        assert np.isin(cats, [0,1]).all(), f'{name}: one-hot non binaire'
        assert (X[COLUMNS[6:9]].sum(axis=1) == 1).all(), f'{name}: niveaux invalides'
        known = expected.gare.isin(['Laval','Nantes','Rennes']).to_numpy()
        assert np.array_equal(X[COLUMNS[3:6]].sum(axis=1).to_numpy(), known.astype(int)), f'{name}: gare inconnue mal gérée'
        h = expected.heure
        assert np.array_equal(X.pointe.to_numpy(), (h.between(7,9)|h.between(17,19)).astype(int).to_numpy()), f'{name}: pointe incorrecte'
        if name == 'train':
            assert np.allclose(X[COLUMNS[:3]].mean(), 0, atol=1e-6), 'train: centrage incorrect'
            assert np.allclose(X[COLUMNS[:3]].std(ddof=0), 1, atol=1e-6), 'train: écart-type incorrect'
        print(f'OK {name}: {X.shape[0]} lignes, {X.shape[1]} features')
    assert len(seen) == 720, 'Nombre de trajets uniques incorrect'
    assert (out/'preprocessor.joblib').is_file(), 'Préprocesseur absent (non chargé par sécurité)'
    assert (out/'eda.png').is_file(), 'Visualisations eda.png absentes'
    print('Contrôles structurels réussis. Vérifier aussi les graphiques et la démarche sans fuite.')

if __name__ == '__main__':
    try:
        check(Path(sys.argv[1]) if len(sys.argv)>1 else Path('railway_tp1_raw.csv'),
              Path(sys.argv[2]) if len(sys.argv)>2 else Path('outputs'))
    except (AssertionError, OSError, ValueError, TypeError, KeyError) as e:
        sys.exit(f'ECHEC : {e}')
