"""Décompresse uniquement les ressources publiques du TP2, sans corrigé."""
from pathlib import Path
import hashlib, zipfile, json, ast
root=Path(__file__).resolve().parents[1]
folder=root/'docs/assets/downloads/jour-01/tp2'
archive=folder/'TP2_Rail_Intelligence_Etudiant.zip'
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='47f6979b577c55bfda4e06496a5a39e044a2c18acaeae9214f88df5b0c425a38', 'Archive TP2 non conforme'
expected={'TP2_Rail_Intelligence.ipynb','requirements.txt','LISEZ_MOI.txt'}
with zipfile.ZipFile(archive) as z:
    assert len(z.namelist())==len(expected) and set(z.namelist())==expected
    assert z.testzip() is None
    for name in expected:
        (folder/name).write_bytes(z.read(name))
nb=json.loads((folder/'TP2_Rail_Intelligence.ipynb').read_text(encoding='utf-8'))
assert nb['nbformat']==4 and len(nb['cells'])==41
cells=[c for c in nb['cells'] if c['cell_type']=='code']
assert sum('raise NotImplementedError' in ''.join(c['source']) for c in cells)==9
assert all(not c.get('outputs') and c.get('execution_count') is None for c in cells)
for c in cells:
    ast.parse(''.join(c['source']))
print('TP2 : archive étudiante, notebook guidé et ressources vérifiés.')
