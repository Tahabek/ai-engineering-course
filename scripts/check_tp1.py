"""TP1: vérifier l'intégrité des ressources distribuées et la syntaxe du notebook."""
from pathlib import Path
import hashlib, csv, json, ast
root=Path(__file__).resolve().parents[1]
folder=root/'docs/assets/downloads/jour-01/tp1'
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
