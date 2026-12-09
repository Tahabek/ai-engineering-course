"""Cours M2 — Data Engineering. Données fictives. Exécuter avec le CSV fourni.
Dépendances : pandas, numpy, scikit-learn >= 1.2, matplotlib.
Ce mini-exemple explique les transformations, pas les performances d'un modèle.
"""
from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler, StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer

# 1. Collecte et audit du schéma / qualité (sans apprendre de paramètres)
path = Path(__file__).with_name('railway_raw_cours.csv')
df = pd.read_csv(path)
print('Données brutes :', df.shape)
print(df.dtypes)
print(df.isna().sum())
print('Doublons :', df.duplicated().sum())

# 2. Contrôles déterministes avant séparation
# Ces règles sont propres au scénario simulé.
df['gare'] = df['gare'].str.strip().str.title()
df = df.drop_duplicates().copy()
assert not df.duplicated(['train_id', 'date']).any()
invalid = ~df['temp'].between(-60, 60)
df.loc[invalid, 'temp'] = np.nan
# Un incident confirmé après départ serait indisponible lors de l'inférence.
df = df.drop(columns='incident_futur')

# 3. Séparation chronologique
train = df[df.date < '2026-10-15'].copy()
val = df[df.date == '2026-10-15'].copy()
test = df[df.date >= '2026-10-16'].copy()
assert (len(train), len(val), len(test)) == (6, 1, 1)

# 4. Calculs d'imputation et illustration : train uniquement.
# Les fillna ci-dessous produisent des vues, sans modifier train.
moyenne = train['temp'].mean()
mediane = train['hist'].median()
mode = train['niveau'].mode()[0]
print('Imputation :', moyenne, mediane, mode)
print(train['temp'].fillna(moyenne))
print(train['hist'].fillna(mediane))
print(train['niveau'].fillna(mode))

# Pour aller plus loin : un extrême est un signal, pas une preuve d'erreur.
q1, q3 = train['hist'].quantile([.25, .75])
iqr = q3 - q1
print('Extrêmes supérieurs à la borne IQR :')
print(train[train['hist'] > q3 + 1.5 * iqr])

# 5. Exploration sur train
print(train['retard'].describe())
print('Classe retard > 10 min :', (train['retard'] > 10).value_counts())

# 6. Exemples de transformations (illustrations indépendantes)
enc = OneHotEncoder(handle_unknown='ignore', sparse_output=False)
enc.fit(train[['gare']])
print('Nantes :', enc.transform(pd.DataFrame({'gare': ['Nantes']})))
print('Distance brute :', np.linalg.norm([2, 80]))
mm = MinMaxScaler().fit(train[['temp']].dropna())
print('Min-max 14°C :', mm.transform(pd.DataFrame({'temp': [14]})))
t = train[['temp']].fillna(moyenne)
scaler = StandardScaler().fit(t)
print('Standardisation 14°C :', scaler.transform(pd.DataFrame({'temp': [14]})))

# 7. Feature engineering déterministe, sur chaque ensemble
for part in (train, val, test):
    h = part['heure']
    part['pointe'] = (h.between(7, 9) | h.between(17, 19)).astype(int)

# 8. Pipeline reproductible : les paramètres sont appris sur train.
def num(strategy):
    return Pipeline([('imp', SimpleImputer(strategy=strategy)),
                     ('scale', StandardScaler())])
cat = Pipeline([('imp', SimpleImputer(strategy='most_frequent')),
                ('enc', OneHotEncoder(handle_unknown='ignore', sparse_output=False))])
features = ['temp', 'hist', 'arrets', 'gare', 'niveau', 'pointe']
prep = ColumnTransformer([
    ('temp', num('mean'), ['temp']),
    ('hist', num('median'), ['hist', 'arrets']),
    ('cat', cat, ['gare', 'niveau']),
    ('pointe', 'passthrough', ['pointe'])], verbose_feature_names_out=False)
Xtr = prep.fit_transform(train[features])
Xva = prep.transform(val[features])
Xte = prep.transform(test[features])
y_train, y_val, y_test = (part['retard'].copy() for part in (train, val, test))

# 9. Vérification du résultat exact utilisé dans les slides.
resultat = pd.DataFrame(Xtr, columns=prep.get_feature_names_out(), index=train.train_id)
print(resultat.round(3).to_string())
assert np.allclose(resultat.loc['T03'], [0, -.377, .781, 0, 1, 0, 1, 0, 0, 1], atol=.001)
assert y_train.loc[train.train_id.eq('T03')].iloc[0] == 20
print('Vérifications réussies. X numérique, y séparée.')
