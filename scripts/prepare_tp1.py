"""Installe le TP1 guidé 75 min depuis l'archive étudiant exacte, dans la copie de build.
Sans archive, conserve l'ancien TP1 (aucune ressource cassée).
"""
from pathlib import Path
import hashlib, zipfile
root = Path(__file__).resolve().parents[1]
folder = root / 'docs/assets/downloads/jour-01/tp1'
archive = folder / 'TP1_Rail_Intelligence_75min_Etudiant.zip'
if not archive.is_file():
    print('TP1 guidé 75 min : archive absente ; version existante conservée.')
    raise SystemExit(0)
assert hashlib.sha256(archive.read_bytes()).hexdigest() == 'f82ced487488e47aa0a5790ca78daf9c0aadcca5eaa03dc00ccc76e9d3de88f8', 'Archive TP1 non conforme'
mapping = {'TP1_Rail_Intelligence.ipynb':'TP1_Rail_Intelligence.ipynb',
           'railway_raw.csv':'railway_raw.csv', 'autocorrection.py':'autocorrection.py',
           'controles.json':'controles.json','requirements.txt':'requirements.txt',
           'dictionnaire.md':'dictionnaire.txt','LISEZ_MOI.md':'LISEZ_MOI.txt'}
with zipfile.ZipFile(archive) as z:
    assert len(z.namelist()) == len(mapping) and set(z.namelist()) == set(mapping), 'Contenu inattendu dans le ZIP étudiant'
    assert z.testzip() is None, 'Archive corrompue'
    for name, destination in mapping.items():
        (folder/destination).write_bytes(z.read(name))
(root/'docs/jour-01/tp1/index.md').write_bytes((root/'scripts/tp1_v2_page.md').read_bytes())
day = root/'docs/jour-01/index.md'
day.write_text(day.read_text(encoding='utf-8').replace('TP disponible · CSV, notebook, EDA, pipeline et tests','TP disponible · 10 300 lignes · TP guidé 75 min · 11 exercices et 27 contrôles'), encoding='utf-8')
print('TP1 guidé 75 min : archive étudiante vérifiée, ressources et page installées.')
