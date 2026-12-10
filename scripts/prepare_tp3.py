"""Créer le ZIP étudiant à partir des seules ressources publiques et vérifier le TP3."""
from pathlib import Path
import ast, json, zipfile, re
from xml.etree import ElementTree as ET
root=Path(__file__).resolve().parents[1]
folder=root/'docs/assets/downloads/jour-02/tp3'
names=['TP3_Rail_Intelligence.ipynb','corpus.json','questions.json','rail_rag.py',
       'requirements.txt','requirements_optionnel.txt','LISEZ_MOI.txt']
nb=json.loads((folder/names[0]).read_text(encoding='utf-8'))
assert nb['nbformat']==4
cells=[c for c in nb['cells'] if c['cell_type']=='code']
assert sum('raise NotImplementedError' in ''.join(c['source']) for c in cells)==5
for c in cells:
    assert not c['outputs'] and c['execution_count'] is None
    ast.parse(''.join(c['source']))
ast.parse((folder/'rail_rag.py').read_text(encoding='utf-8'))
corpus=json.loads((folder/'corpus.json').read_text(encoding='utf-8'))
questions=json.loads((folder/'questions.json').read_text(encoding='utf-8'))
ids={d['id'] for d in corpus}
assert len(corpus)==len(ids)==8
assert all(set(q['relevant']) <= ids for q in questions)
assert any(not q['relevant'] for q in questions)
for name in ['modeles','llm','embeddings','attention','api','tool','rag','chunking','retrieval']:
    ET.parse(root/'docs/assets/diagrams/jour-02'/f'{name}.svg')
for p in (root/'docs/jour-02').rglob('*.md'):
    text=p.read_text(encoding='utf-8')
    assert 'Plan — à rédiger' not in text and 'Chapitre à rédiger' not in text, p
    for block in re.findall(r'(?ms)^```python\s*\n(.*?)^```", text):
        ast.parse(block)
with zipfile.ZipFile(folder/'TP3_Rail_Intelligence_Etudiant.zip','w',zipfile.ZIP_DEFLATED) as z:
    for name in names:
        z.write(folder/name,name)
print('Jour 2 : cours, SVG, syntaxe Python, notebook et archive TP3 vérifiés.')
