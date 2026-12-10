"""TP1: vérifier l'intégrité des ressources distribuées et la syntaxe du notebook."""
from pathlib import Path
import hashlib, csv, json, ast
root=Path(__file__).resolve().parents[1]
folder=root/'docs/assets/downloads/jour-01/tp1'
# TP1 v2 : vérifier les sept fichiers originaux, le CSV et le notebook.
import zipfile
archive = folder/'TP1_Rail_Intelligence_Etudiant.zip'
if archive.is_file():
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == 'a14eec3cef526750cffe18df0c3b5c997539463ce70af87d0914515bb64d329d'
    with zipfile.ZipFile(archive) as z:
        mapping = {'TP1_Rail_Intelligence.ipynb':'TP1_Rail_Intelligence.ipynb',
                   'railway_raw.csv':'railway_raw.csv','autocorrection.py':'autocorrection.py',
                   'controles.json':'controles.json','requirements.txt':'requirements.txt',
                   'dictionnaire.md':'dictionnaire.txt','LISEZ_MOI.md':'LISEZ_MOI.txt'}
        assert set(z.namelist()) == set(mapping)
        for src, dst in mapping.items():
            assert (folder/dst).read_bytes() == z.read(src), f'Fichier modifié : {dst}'
    raw = folder/'railway_raw.csv'
    assert hashlib.sha256(raw.read_bytes()).hexdigest() == '6ae56d729ca95f72643e16c859abfea24dbfa7c92870627881db14f90c5a9daa'
    with raw.open(newline='',encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 10300 and len(rows[0]) == 25
    assert len({r['trajet_id'] for r in rows}) == 10000
    nb = json.loads((folder/'TP1_Rail_Intelligence.ipynb').read_text(encoding='utf-8'))
    assert nb['nbformat'] == 4 and len(nb['cells']) == 71
    for cell in nb['cells']:
        if cell['cell_type'] == 'code':
            ast.parse(''.join(cell['source']))
    ast.parse((folder/'autocorrection.py').read_text(encoding='utf-8'))
    json.loads((folder/'controles.json').read_text(encoding='utf-8'))
    print('TP1 v2 : 7 fichiers identiques au ZIP, 10 300 lignes, 25 variables et 71 cellules vérifiées.')
    raise SystemExit(0)

raw=folder/'railway_tp1_raw.csv'
assert hashlib.sha256(raw.read_bytes()).hexdigest()=='8a3320191c4a61f082d59b1ed01e554b1a6d98ceb34269a35459d9cfb6ded686', 'CSV TP1 modifié'
with raw.open(newline='',encoding='utf-8') as f:
    rows=list(csv.DictReader(f))
assert len(rows)==732
assert len({r['train_id'] for r in rows})==720
assert len(rows[0])==10
nb=json.loads((folder/'TP1_Rail_Intelligence.ipynb').read_text())
assert nb['nbformat']==4
for cell in nb['cells']:
    if cell['cell_type']=='code':
        ast.parse(''.join(cell['source']))
ast.parse((folder/'verifier_tp1.py').read_text())
for name in ['split.svg','eda.svg','preprocessing.svg']:
    import xml.etree.ElementTree as ET
    ET.parse(root/'docs/assets/diagrams/jour-01/tp1'/name)
print('TP1 : CSV, notebook, vérificateur et 3 SVG valides.')
